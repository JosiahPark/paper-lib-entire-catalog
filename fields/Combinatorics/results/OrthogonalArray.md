# Orthogonal Array

Area `PaperLib.Combinatorics.OrthogonalArray` of DeepMind's PaperLib: 7 modules, 416 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 36 | Orthogonal Arrays and Proper Orthogonal Arrays |
| `FactorialDesign` | 68 | Row-Column Factorial Designs and the Binary Strength-Two Hadamard Conjecture |
| `Hadamard` | 65 | Hadamard Equivalences, Extremal Strength-Three Parity Rigidity, and Paley Matrices |
| `HadamardSubarray` | 26 | Hadamard Column-Deletion Subarrays, Orthogonal Column-Sum Pairs, and Paley Witnesses |
| `Linear` | 68 | `t`-Wise Linear Independence, Bose's Rowspace Duality, and Parity Orthogonal Arrays |
| `RaoBound` | 48 | Rao's Orthogonal-Polynomial Lower Bounds at Strengths Two and Three |
| `Strength` | 105 | Orthogonal Arrays, Closure Operations, Bush Products, and MOLS Bridges |

### Orthogonal Arrays and Proper Orthogonal Arrays

`PaperLib.Combinatorics.OrthogonalArray.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrthogonalArray/Basic.lean) · 36 public theorems · 5 definitions · 766 lines

Foundational combinatorics and algebra of finite orthogonal arrays and proper orthogonal arrays: the strength-`t`, index-`lam` orthogonal array predicate `OrthogonalArray.IsOrthogonalArray`, equivalence transport (`OrthogonalArray.IsOrthogonalArray.reindex`), row-count identity `|ρ| = lam * |α| ^ t`, strength reduction (`OrthogonalArray.IsOrthogonalArray.of_le`), row distinctness at index `1`, the bridge `OrthogonalArray.isOrthogonalArray_two_one_iff_isOrthogonalArray3` to `LatinSquare.IsOrthogonalArray3`, proper orthogonal arrays `OrthogonalArray.IsProperOA` with constant row sums over an additive commutative monoid, the canonical `q ^ (m - 1) × m` constant-row-sum construction `OrthogonalArray.constSumPOA` over `ZMod q`, row-equivalence and hyperplane classification (`OrthogonalArray.IsProperOA.equiv_constSumPOA`, `OrthogonalArray.IsProperOA.range_eq_range_constSumPOA`), and concrete `[Nontrivial]` binary and ternary witnesses.

**Main declarations**

- `OrthogonalArray.IsOrthogonalArray`, `OrthogonalArray.isOrthogonalArray_def`, `OrthogonalArray.isOrthogonalArray_iff`, `OrthogonalArray.IsOrthogonalArray.card_filter_eq`, `OrthogonalArray.IsOrthogonalArray.reindex`, `OrthogonalArray.isOrthogonalArray_reindex_iff`, `OrthogonalArray.IsOrthogonalArray.card_rows_eq`, `OrthogonalArray.IsOrthogonalArray.of_le`, `OrthogonalArray.IsOrthogonalArray.injective_of_index_one`, `OrthogonalArray.isOrthogonalArray_two_one_iff_isOrthogonalArray3`, `OrthogonalArray.isOrthogonalArray_two_one_iff_of_injective`, `OrthogonalArray.isOrthogonalArray_subtype_two_one_iff_isOrthogonalArray3`, `LatinSquare.isOrthogonalArray_tripleSet`: orthogonal array predicate, structural laws, and `LatinSquare.IsOrthogonalArray3` bridge.
- `OrthogonalArray.IsProperOA`, `OrthogonalArray.isProperOA_def`, `OrthogonalArray.isProperOA_iff`, `OrthogonalArray.IsProperOA.isOrthogonalArray`, `OrthogonalArray.IsProperOA.exists_rowSum_eq`, `OrthogonalArray.IsProperOA.injective`, `OrthogonalArray.IsProperOA.card_rows_eq`, `OrthogonalArray.IsProperOA.reindex`: proper orthogonal arrays and basic structural properties.
- `OrthogonalArray.constSumPOA`, `OrthogonalArray.constSumPOA_def`, `OrthogonalArray.sum_constSumPOA_row`, `OrthogonalArray.constSumPOA_injective`, `OrthogonalArray.range_constSumPOA`, `OrthogonalArray.existsUnique_constSumPOA_eq`, `OrthogonalArray.isOrthogonalArray_constSumPOA`, `OrthogonalArray.isProperOA_constSumPOA`, `OrthogonalArray.exists_isProperOA`, `OrthogonalArray.IsProperOA.equiv_constSumPOA`, `OrthogonalArray.IsProperOA.range_eq_range_constSumPOA`, `OrthogonalArray.IsProperOA.exists_range_eq_range_constSumPOA`: canonical constant-row-sum POA construction and uniqueness up to row equivalence.
- `OrthogonalArray.oaThreeTwoTwo`, `OrthogonalArray.rowSum_oaThreeTwoTwo`, `OrthogonalArray.isOrthogonalArray_oaThreeTwoTwo`, `OrthogonalArray.isProperOA_oaThreeTwoTwo`, `OrthogonalArray.oaThreeThreeTwo`, `OrthogonalArray.isOrthogonalArray_oaThreeThreeTwo`, `OrthogonalArray.not_isProperOA_oaThreeThreeTwo`, `OrthogonalArray.exists_isProperOA_and_isOrthogonalArray_not_isProperOA`: concrete binary `POA(3, 2, 2)` and ternary non-proper `OA(3, 3, 2)` separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Basic (Orthogonal Arrays and Proper Orthogonal Arrays). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Basic (Orthogonal Arrays and Proper Orthogonal Arrays). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Basic (Orthogonal Arrays and Proper Orthogonal Arrays). (6 declarations; Rao 1947; Bush 1952; Paley 1933)

**Sources**: [Hedayat, Sloane & Stufken 1999](https://doi.org/10.1007/978-1-4612-1478-6), *Orthogonal Arrays*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Rao 1947](https://doi.org/10.2307/2983576), *Factorial Experiments Derivable from Combinatorial Arrangements of Arrays*; [Bush 1952](https://doi.org/10.1214/aoms/1177729387), *Orthogonal Arrays of Index Unity*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


### Row-Column Factorial Designs and the Binary Strength-Two Hadamard Conjecture

`PaperLib.Combinatorics.OrthogonalArray.FactorialDesign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrthogonalArray/FactorialDesign.lean) · 68 public theorems · 7 definitions · 576 lines

Flags: 2 formalization caveats · states conjecture(s)

Canonical theory of row-column full-factorial designs and strength-`t` row-column factorial designs $I_k(|R|, |C|, |\alpha|, t)$ on arbitrary finite run, column, and alphabet carriers `(R C α : Type*) [Fintype R] [Fintype C] [Fintype α]`: cell fiber multiplicities without `DecidableEq` constraints, multiplicative full-factorial balance and replication index, row/column `IsStrengthOA t` conditions, coordinatewise isotopism and carrier transfer, row-column transposition symmetry, and the binary strength-`2` Hadamard design conjecture of F. Rahim and N. J. Cavenagh (*Linear Algebra Appl.* 667 (2023), 244–269), together with an unconditional $I_2(4, 4, 2, 2)$ construction and factor-count sharpness at $I_1(8, 8, 2, 2)$ under standard Lean axioms.

**Main declarations**

- `OrthogonalArray.cellFiberCount`, `OrthogonalArray.sum_cellFiberCount`, `OrthogonalArray.IsRowColFactorialDesign`, `OrthogonalArray.IsRowColFactorialDesign.replicationIndex`, `OrthogonalArray.isRowColFactorialDesign_iff_exists_pos_forall_cellFiberCount_eq`, `OrthogonalArray.isRowColFactorialDesign_of_bijective`.
- `OrthogonalArray.IsRCFD`, `OrthogonalArray.IsRCFD.le_degree`, `OrthogonalArray.ExistsRCFD`, `OrthogonalArray.ExistsRCFD.le_degree`, `OrthogonalArray.existsRCFD_iff_of_card_eq`, `OrthogonalArray.IsRCFD.existsRCFD`, `OrthogonalArray.IsRCFD.existsRCFD_of_card_eq`.
- `OrthogonalArray.isRowColFactorialDesign_isotopism_iff_of_card_eq`, `OrthogonalArray.isRCFD_isotopism_iff_of_card_eq`, `OrthogonalArray.isRCFD_isotopism_iff`, `OrthogonalArray.isRCFD_map_equiv_iff`, `OrthogonalArray.IsRCFD.map_equiv`, `OrthogonalArray.rcfdTranspose`, `OrthogonalArray.isRCFD_rcfdTranspose_iff`, `OrthogonalArray.IsRCFD.transpose`, `OrthogonalArray.ExistsRCFD.symm`, `OrthogonalArray.existsRCFD_comm`.
- `OrthogonalArray.BinaryStrengthTwoHadamardConjecture`, `OrthogonalArray.BinaryStrengthTwoHadamardConjecture.existsRCFD`, `OrthogonalArray.existsRCFD_two_four_four_two_two`, `OrthogonalArray.not_existsRCFD_of_lt`, `OrthogonalArray.not_existsRCFD_one_eight_eight_two_two`.

**Literature-linked results**

- *conjecture, close match* — Open Rahim-Cavenagh binary strength-2 Hadamard row-column factorial design conjecture asserting existence of an RCFD of type I_k(4m, 4n, 2, 2) whenever 1 &lt;= m &lt;= n, 2 &lt;= k &lt;= 4m - 1, a Hadamard matrix of order 4m exists, 2^k divides 16mn, and not (m = 1 and n odd). (1 declaration; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.FactorialDesign (Row-Column Factorial Designs and the Binary Strength-Two Hadamard Conjecture). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.FactorialDesign (Row-Column Factorial Designs and the Binary Strength-Two Hadamard Conjecture). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.FactorialDesign (Row-Column Factorial Designs and the Binary Strength-Two Hadamard Conjecture). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.FactorialDesign (Row-Column Factorial Designs and the Binary Strength-Two Hadamard Conjecture). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.FactorialDesign (Row-Column Factorial Designs and the Binary Strength-Two Hadamard Conjecture). (7 declarations; Rao 1947; Bush 1952; Paley 1933)

**Sources**: [Hedayat, Sloane & Stufken 1999](https://doi.org/10.1007/978-1-4612-1478-6), *Orthogonal Arrays*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Rao 1947](https://doi.org/10.2307/2983576), *Factorial Experiments Derivable from Combinatorial Arrangements of Arrays*; [Bush 1952](https://doi.org/10.1214/aoms/1177729387), *Orthogonal Arrays of Index Unity*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


### Hadamard Equivalences, Extremal Strength-Three Parity Rigidity, and Paley Matrices

`PaperLib.Combinatorics.OrthogonalArray.Hadamard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrthogonalArray/Hadamard.lean) · 65 public theorems · 7 definitions · 1,028 lines

Combinatorial and linear-algebraic bridges between integer Hadamard matrices (`Matrix.IsHadamard`, `ExistsHadamardMatrix`, `Matrix.HadamardConjecture`), saturated binary orthogonal arrays of strengths `2` and `3`, extremal binary `OA(2n, n, 2, 3)` and linear `OA(2^M, 2^(M-1), 2, 3)` arrays, and Sylvester / Paley quadratic-residue Hadamard constructions at small orders.

**Main declarations**

- `Matrix.isHadamard_iff_mul_transpose`, `Matrix.isHadamard_iff_transpose_mul`, `Matrix.isHadamard_reindex_iff`, `Matrix.IsHadamard.mul_row_sign`, `Matrix.IsHadamard.mul_col_sign`, `ExistsHadamardMatrix`, `ExistsHadamardMatrix.mul`.
- `IsStrengthOA.derived`, `ExistsOA.derived`, `ExistsOA.existsHadamardMatrix_of_pred`, `existsHadamardMatrix_four_mul_iff_existsOA_two`, `existsHadamardMatrix_four_mul_iff_existsOA_three`, `existsOA_two_iff_existsOA_three_four_mul`.
- `OrthogonalArray.sylvesterHalfspaceOA`, `OrthogonalArray.isStrengthOA_sylvesterHalfspaceOA`, `OrthogonalArray.sylvesterOAGenerator`, `existsOA_two_pow_three`.
- `IsStrengthOA.hammingDist_mem_of_card_rows_eq_two_mul`, `IsStrengthOA.rowWeight_mod_two_eq`, `IsStrengthOA.rowWeight_zmod_two_mod_two_eq`, `IsStrengthOA.rowWeight_mod_two_eq_two_pow`, `exists_even_and_odd_rowWeight_oa_fin_eight`, `sum_row_eq_zero_of_isStrengthOA_three`, `sum_transpose_eq_zero_of_isStrengthOA_three`, `exists_linearMap_range_transpose_eq_of_isStrengthOA_three`.
- `Matrix.paleyMatrix`, `Matrix.isHadamard_paleyMatrix`, `existsHadamardMatrix_card_add_one_of_mod_four_eq_three`, `existsHadamardMatrix_four_mul_of_le_five`, `existsOA_two_and_three_of_mem_one_to_five`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Hadamard (Hadamard Equivalences, Extremal Strength-Three Parity Rigidity, and Paley Matrices). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Hadamard (Hadamard Equivalences, Extremal Strength-Three Parity Rigidity, and Paley Matrices). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Hadamard (Hadamard Equivalences, Extremal Strength-Three Parity Rigidity, and Paley Matrices). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Hadamard (Hadamard Equivalences, Extremal Strength-Three Parity Rigidity, and Paley Matrices). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Hadamard (Hadamard Equivalences, Extremal Strength-Three Parity Rigidity, and Paley Matrices). (5 declarations; Rao 1947; Bush 1952; Paley 1933)

**Sources**: [Hedayat, Sloane & Stufken 1999](https://doi.org/10.1007/978-1-4612-1478-6), *Orthogonal Arrays*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Rao 1947](https://doi.org/10.2307/2983576), *Factorial Experiments Derivable from Combinatorial Arrangements of Arrays*; [Bush 1952](https://doi.org/10.1214/aoms/1177729387), *Orthogonal Arrays of Index Unity*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


### Hadamard Column-Deletion Subarrays, Orthogonal Column-Sum Pairs, and Paley Witnesses

`PaperLib.Combinatorics.OrthogonalArray.HadamardSubarray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrthogonalArray/HadamardSubarray.lean) · 26 public theorems · 11 definitions · 587 lines

Flags: states conjecture(s)

Normalized Hadamard column-deletion binary orthogonal arrays over `ZMod 2`, combinatorially orthogonal pairs of binary column sums, subarray extension along factor embeddings, unconditional Paley quadratic-residue witnesses at orders `12` (`ZMod 11`) and `20` (`ZMod 19`), and the Hadamard orthogonal-subarray conjecture of F. Rahim and N. J. Cavenagh (*Linear Algebra Appl.* 667 (2023), 244–269) proved unconditionally at `m = 3` and `m = 5` under standard Lean axioms.

**Main declarations**

- `Matrix.hadamardSubarrayOA`, `Matrix.IsHadamard.isStrengthOA_hadamardSubarrayOA`, `Matrix.paleyBinaryOA`, `Matrix.isStrengthOA_paleyBinaryOA`.
- `OrthogonalArray.AreOrthogonalBinaryCols`, `OrthogonalArray.AreOrthogonalBinaryCols.symm`, `OrthogonalArray.areOrthogonalBinaryCols_iff_card_filter`.
- `OrthogonalArray.HasOrthogonalColSumPair`, `OrthogonalArray.HasOrthogonalColSumPair.symm`, `OrthogonalArray.HasOrthogonalColSumPair.comp_row_equiv`, `OrthogonalArray.HasOrthogonalColSumPair.map_emb`, `OrthogonalArray.exists_subarray_hasOrthogonalColSumPair_of_le`.
- `OrthogonalArray.hasOrthogonalColSumPair_paley12`, `OrthogonalArray.hasOrthogonalColSumPair_paley20`, `OrthogonalArray.exists_oa_twelve_hasOrthogonalColSumPair`, `OrthogonalArray.exists_oa_twenty_hasOrthogonalColSumPair`.
- `OrthogonalArray.HadamardOrthogonalSubarrayConjecture`, `OrthogonalArray.exists_hadamardOrthogonalSubarray_three`, `OrthogonalArray.exists_hadamardOrthogonalSubarray_five`, `OrthogonalArray.not_existsOA_four_eight_two_two`, `OrthogonalArray.HadamardOrthogonalSubarrayConjecture.exists_oa_hasOrthogonalColSumPair`.

**Literature-linked results**

- *conjecture, close match* — Open Rahim-Cavenagh Hadamard orthogonal-subarray conjecture asserting that for every odd m >= 3, there exists a normalized Hadamard matrix of order 4m whose deleted 8-column binary subarray admits an orthogonal column-sum pair. (1 declaration; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.HadamardSubarray (Hadamard Column-Deletion Subarrays, Orthogonal Column-Sum Pairs, and Paley Witnesses). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.HadamardSubarray (Hadamard Column-Deletion Subarrays, Orthogonal Column-Sum Pairs, and Paley Witnesses). (11 declarations; Rao 1947; Bush 1952; Paley 1933)

**Sources**: [Hedayat, Sloane & Stufken 1999](https://doi.org/10.1007/978-1-4612-1478-6), *Orthogonal Arrays*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Rao 1947](https://doi.org/10.2307/2983576), *Factorial Experiments Derivable from Combinatorial Arrangements of Arrays*; [Bush 1952](https://doi.org/10.1214/aoms/1177729387), *Orthogonal Arrays of Index Unity*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


### `t`-Wise Linear Independence, Bose's Rowspace Duality, and Parity Orthogonal Arrays

`PaperLib.Combinatorics.OrthogonalArray.Linear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrthogonalArray/Linear.lean) · 68 public theorems · 7 definitions · 997 lines

Algebraic theory of linear orthogonal arrays over finite fields: `t`-wise linear independence of indexed vector families `IsTIndependent` with monotonicity, equivalence transport, and explicit characterizations at strengths `0, 1, 2, 3`; rowspace evaluation arrays `Matrix.rowspaceEval` and Bose's duality equivalence between `IsStrengthOA t G.rowspaceEval` and `t`-wise linear independence of `G.col`; full-row-rank codewords, projective Vandermonde `OA(q^m, n, q, t)` arrays, and projective-ray `2`-independent extension and `OA(q^M, k, q, 2)` existence; and systematic generators `[I_m | K]`, orthogonal-complement check partners `[-Kᵀ | I_r]`, odd-weight `3`-independent binary families, and even/odd-parity `OA(2^(n-1), n, 2, 3)` arrays.

**Main declarations**

- `IsTIndependent`, `isTIndependent_iff`, `isTIndependent_iff_card`, `IsTIndependent.mono`, `IsTIndependent.comp_embedding`, `IsTIndependent.map_linearEquiv`, `isTIndependent_zero`, `isTIndependent_one_iff`, `isTIndependent_two_iff`, `isTIndependent_three_zmod_two_iff`.
- `Matrix.rowspaceEval`, `Matrix.isStrengthOA_rowspaceEval_iff_isTIndependent_col`, `Matrix.linearIndependent_row_iff_rank_eq_card`, `Matrix.rowspaceEquiv`, `Matrix.isStrengthOA_range_vecMulLinear_iff`, `IsTIndependent.existsOA_pow`, `existsOA_pow_of_isPrimePow_of_le_succ`.
- `OrthogonalArray.exists_isTIndependent_two_extension_of_ne_zero`, `IsTIndependent.exists_extension_two`, `OrthogonalArray.exists_isTIndependent_two_projectiveRays`, `existsOA_pow_two_of_field`, `existsOA_pow_two_of_isPrimePow`.
- `OrthogonalArray.systematicGen`, `OrthogonalArray.systematicCheck`, `OrthogonalArray.isStrengthOA_two_rowspaceEval_systematicGen_iff`, `OrthogonalArray.isStrengthOA_two_rowspaceEval_systematicGen_zmod_two_iff`, `OrthogonalArray.exists_vecMul_systematicGen_iff_mulVec_systematicCheck_eq_zero`, `OrthogonalArray.isStrengthOA_two_rowspaceEval_systematicCheck_iff`.
- `IsTIndependent.of_linearMap_eq_one_zmod_two`, `OrthogonalArray.isTIndependent_three_of_odd_weight`, `OrthogonalArray.isStrengthOA_three_evenWeight`, `OrthogonalArray.isStrengthOA_three_oddWeight`, `existsOA_two_pow_pred_three_iff`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Linear (t-Wise Linear Independence, Bose's Rowspace Duality, and Parity Orthogonal Arrays). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Linear (t-Wise Linear Independence, Bose's Rowspace Duality, and Parity Orthogonal Arrays). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Linear (t-Wise Linear Independence, Bose's Rowspace Duality, and Parity Orthogonal Arrays). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Linear (t-Wise Linear Independence, Bose's Rowspace Duality, and Parity Orthogonal Arrays). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Linear (t-Wise Linear Independence, Bose's Rowspace Duality, and Parity Orthogonal Arrays). (8 declarations; Rao 1947; Bush 1952; Paley 1933)

**Sources**: [Hedayat, Sloane & Stufken 1999](https://doi.org/10.1007/978-1-4612-1478-6), *Orthogonal Arrays*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Rao 1947](https://doi.org/10.2307/2983576), *Factorial Experiments Derivable from Combinatorial Arrangements of Arrays*; [Bush 1952](https://doi.org/10.1214/aoms/1177729387), *Orthogonal Arrays of Index Unity*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


### Rao's Orthogonal-Polynomial Lower Bounds at Strengths Two and Three

`PaperLib.Combinatorics.OrthogonalArray.RaoBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrthogonalArray/RaoBound.lean) · 48 public theorems · 6 definitions · 613 lines

Universal run-size lower bounds due to C. R. Rao (1947) for orthogonal arrays `A : R → C → α` at strengths `2` and `3`, proved via linear independence of centered contrast and Walsh–Rademacher `{+1, -1}` character systems on `R`:

1. **Strength-`2` bound**: `Fintype.card C * (Fintype.card α - 1) + 1 ≤ Fintype.card R` (`IsStrengthOA.rao_bound_two`, `ExistsOA.rao_bound_two`), guarded quotient bounds for `2 ≤ Fintype.card α`, binary Plackett–Burman bounds, higher-strength inheritance (`2 ≤ t`), and affine-plane / `OA(4, 3, 2, 2)` equality and guard-sharpness witnesses.
2. **Binary Walsh system and strength-`3` bound**: for `e : α ≃ Fin 2` and `c₀ : C`, the `2 * Fintype.card C` `{+1, -1}`-vectors `OrthogonalArray.raoBinaryVec K e c₀ A` (`1`, `χ c`, and `χ c₀ * χ c` for `c ≠ c₀`) have diagonal inner product `Fintype.card R`, off-diagonal inner product `0`, and linear independence over characteristic-zero domains, yielding `2 * Fintype.card C ≤ Fintype.card R` (`IsStrengthOA.rao_bound_three_binary`, `ExistsOA.rao_bound_three_binary`), attained by `OrthogonalArray.evenParityOAFinEight`.

**Main declarations**

- `IsStrengthOA.rao_bound_two`, `IsStrengthOA.rao_bound_two_of_le`, `IsStrengthOA.card_cols_le_div_of_two`, `IsStrengthOA.card_cols_add_one_le_of_two_binary`, `ExistsOA.rao_bound_two`, `ExistsOA.degree_le_div_two`, `ExistsOA.degree_add_one_le_of_binary_two`.
- `OrthogonalArray.binaryChar`, `IsStrengthOA.sum_prod_binaryChar_eq_zero`, `OrthogonalArray.raoBinaryVec`, `OrthogonalArray.sum_raoBinaryVec_mul_self`, `IsStrengthOA.sum_raoBinaryVec_mul_eq_zero`, `IsStrengthOA.linearIndependent_raoBinaryVec`, `OrthogonalArray.natCard_raoBinaryIndex`.
- `IsStrengthOA.rao_bound_three_binary`, `IsStrengthOA.card_cols_le_div_two_of_three_binary`, `ExistsOA.rao_bound_three_binary`, `OrthogonalArray.evenParityOAFinEight`, `OrthogonalArray.isStrengthOA_evenParityOAFinEight`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.RaoBound (Rao's Orthogonal-Polynomial Lower Bounds at Strengths Two and Three). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.RaoBound (Rao's Orthogonal-Polynomial Lower Bounds at Strengths Two and Three). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.RaoBound (Rao's Orthogonal-Polynomial Lower Bounds at Strengths Two and Three). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.RaoBound (Rao's Orthogonal-Polynomial Lower Bounds at Strengths Two and Three). (3 declarations; Rao 1947; Bush 1952; Paley 1933)

**Sources**: [Hedayat, Sloane & Stufken 1999](https://doi.org/10.1007/978-1-4612-1478-6), *Orthogonal Arrays*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Rao 1947](https://doi.org/10.2307/2983576), *Factorial Experiments Derivable from Combinatorial Arrangements of Arrays*; [Bush 1952](https://doi.org/10.1214/aoms/1177729387), *Orthogonal Arrays of Index Unity*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


### Orthogonal Arrays, Closure Operations, Bush Products, and MOLS Bridges

`PaperLib.Combinatorics.OrthogonalArray.Strength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrthogonalArray/Strength.lean) · 105 public theorems · 9 definitions · 1,011 lines

Flags: 2 formalization caveats

Foundational combinatorics of orthogonal arrays on finite run, factor, and alphabet carriers `(R C α : Type*) [Fintype R] [Fintype C] [Fintype α]`: subtuple fiber counts without `DecidableEq` constraints, multiplicative balance and divisibility (`IsStrengthOA`), bridge equivalences with fixed-index subset-fiber orthogonal arrays (`IsOrthogonalArray`), isotopism and additive-group translation invariance, column projection, downward strength reduction, vertical concatenation, Bush's Kronecker product, full-factorial / trivial-alphabet / mutually orthogonal Latin-square constructions, and non-degenerate `Fin 4 → Fin 3 → Fin 2` witnesses.

**Main declarations**

- `OrthogonalArray.subtupleFiberCount`, `OrthogonalArray.sum_subtupleFiberCount`, `IsStrengthOA`, `IsStrengthOA.index`, `ExistsOA`, `existsOA_iff_of_card_eq`, `isStrengthOA_iff_exists_pos_forall_subtupleFiberCount_eq`.
- `IsStrengthOA.isOrthogonalArray`, `IsOrthogonalArray.isStrengthOA`, `isStrengthOA_iff_exists_isOrthogonalArray`, `isStrengthOA_iff_isOrthogonalArray_of_card_eq`.
- `isStrengthOA_isotopism_iff_of_card_eq`, `isStrengthOA_isotopism_iff`, `isStrengthOA_isotopism_perm_iff`, `isStrengthOA_map_equiv_iff`, `isStrengthOA_add_right_iff`, `isStrengthOA_add_left_iff`.
- `IsStrengthOA.comp_col`, `ExistsOA.mono_degree`, `IsStrengthOA.mono`, `ExistsOA.mono_strength`, `isStrengthOA_zero_iff`, `IsStrengthOA.card_filter_col_mul_eq`, `IsStrengthOA.card_filter_pair_mul_eq`, `IsStrengthOA.card_filter_triple_mul_eq`.
- `IsStrengthOA.sumElim`, `ExistsOA.add_rows`, `ExistsOA.mul_rows`, `ExistsOA.rows_mul`, `OrthogonalArray.bushProd`, `IsStrengthOA.bushProd`, `ExistsOA.mul`.
- `OrthogonalArray.fullFactorialArray`, `OrthogonalArray.isStrengthOA_fullFactorialArray`, `existsOA_pow_self`, `isStrengthOA_of_card_sym_eq_one`, `existsOA_levels_one`, `OrthogonalArray.molsArray`, `OrthogonalArray.isStrengthOA_molsArray`, `LatinSquare.AreMutuallyOrthogonal.existsOA`, `existsOA_sq_succ_of_field`, `OrthogonalArray.evenParityOAFinFour`, `OrthogonalArray.repeatedRowArrayFinFour`, `exists_isStrengthOA_two_and_not_finFour`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Strength (Orthogonal Arrays, Closure Operations, Bush Products, and MOLS Bridges). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Strength (Orthogonal Arrays, Closure Operations, Bush Products, and MOLS Bridges). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Strength (Orthogonal Arrays, Closure Operations, Bush Products, and MOLS Bridges). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Strength (Orthogonal Arrays, Closure Operations, Bush Products, and MOLS Bridges). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Strength (Orthogonal Arrays, Closure Operations, Bush Products, and MOLS Bridges). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Strength (Orthogonal Arrays, Closure Operations, Bush Products, and MOLS Bridges). (15 declarations; Rao 1947; Bush 1952; Paley 1933)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrthogonalArray.Strength (Orthogonal Arrays, Closure Operations, Bush Products, and MOLS Bridges). (15 declarations; Rao 1947; Bush 1952; Paley 1933)

**Sources**: [Hedayat, Sloane & Stufken 1999](https://doi.org/10.1007/978-1-4612-1478-6), *Orthogonal Arrays*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Rao 1947](https://doi.org/10.2307/2983576), *Factorial Experiments Derivable from Combinatorial Arrangements of Arrays*; [Bush 1952](https://doi.org/10.1214/aoms/1177729387), *Orthogonal Arrays of Index Unity*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


