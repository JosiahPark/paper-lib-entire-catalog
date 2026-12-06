# Quantum Code

Area `PaperLib.InformationTheory.QuantumCode` of DeepMind's PaperLib: 11 modules, 790 public theorems, 139 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CSS` | 58 | Calderbank--Shor--Steane Quantum Error-Correcting Codes |
| `CSSCode` | 58 | Calderbank–Shor–Steane (CSS) Quantum Codes |
| `CirculantLifting` | 78 | Cyclic Polynomial Quotient Rings, Conjugation, and Circulant Lifting |
| `ErrorBasis` | 102 | Unitary Bases, Nice Error Bases, and Multi-Site Operator Products |
| `GeneralizedPauli` | 110 | Generalized Weyl–Pauli Operators, Nice Error Bases on `ZMod q`, and Single-Qubit Pauli Bridge |
| `HypergraphProduct` | 19 | Tillich–Zémor Hypergraph Product (HGP) Quantum Codes |
| `LiftedProduct` | 78 | Polynomial-Domain Lifted-Product QLDPC Check Matrices and CSS Orthogonality |
| `PauliStabilizer` | 104 | Multi-Qubit Pauli Operators, Symplectic Algebra, and Quantum Stabilizer Codes |
| `Stabilizer` | 64 | Binary Quantum Stabilizer Codes, Logical Operators, and the Pauli Stabilizer Bridge |
| `StabilizerCheck` | 31 | Binary Symplectic Parity-Check Matrices for General Stabilizer Codes |
| `SymplecticBinary` | 88 | Binary Symplectic Space, Symplectic Duality, Pauli Weight, and the Pauli Group Bridge |

### Calderbank--Shor--Steane Quantum Error-Correcting Codes

`PaperLib.InformationTheory.QuantumCode.CSS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumCode/CSS.lean) · 58 public theorems · 12 definitions · 538 lines

Flags: 3 formalization caveats

Calderbank--Shor--Steane (CSS) quantum stabilizer codes construct quantum error-correcting codes from a pair of classical linear parity-check matrices `(HX, HZ)` over a commutative ring `R` satisfying the orthogonality relation `HX * HZᵀ = 0`. Over a field `F` on `N = Fintype.card ι` physical qubits, this matrix equation is equivalent to `HX.generatedBy ≤ HZ.checkedBy` (and symmetrically `HZ.generatedBy ≤ HX.checkedBy`), expressing that X-stabilizers commute with all Z-checks and Z-stabilizers commute with all X-checks.

**Main declarations**

- `TauCeti.IsCSSPair`: matrix commutation predicate `HX * HZᵀ = 0`, with symmetry `TauCeti.isCSSPair_comm`, subspace characterizations `TauCeti.isCSSPair_iff_generatedBy_le_checkedBy`, `TauCeti.isCSSPair_iff_generatedBy_le_checkedBy_and`, `TauCeti.isCSSPair_iff_range_transpose_le_ker`, and rank bound `TauCeti.rank_add_rank_le_of_isCSSPair`.
- `TauCeti.CSSCode`: structure bundling `checkX`, `checkZ`, and `comm : checkX * checkZᵀ = 0`, with dual code `TauCeti.CSSCode.dual`, subspaces `TauCeti.CSSCode.codeX`, `TauCeti.CSSCode.codeZ`, `TauCeti.CSSCode.stabX`, `TauCeti.CSSCode.stabZ`, logical qubit count `TauCeti.CSSCode.logicalQubits`, quotient dimensions `TauCeti.CSSCode.finrank_logicalX_quotient` and `TauCeti.CSSCode.finrank_logicalZ_quotient`, and distances `TauCeti.CSSCode.distX`, `TauCeti.CSSCode.distZ`, `TauCeti.CSSCode.minDist`.
- `TauCeti.fourQubitCSSCode` and `TauCeti.exists_not_isCSSPair_zmod_two`: concrete binary `[[4, 2, 2]]` CSS code witness and non-commuting pair witness over `ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — CSS orthogonality pairs, CSS codes, dual codes, X/Z stabilizer/normalizer codes, logical qubit count, distances, and [[4, 2, 2]] witness. (12 declarations; Calderbank & Shor 1996; Steane 1996)
- *theorem, exact match* — CSS rank bound, quotient-space logical dimension formulas, distance positivity when k > 0, and [[4, 2, 2]] CSS verification. (10 declarations; Calderbank & Shor 1996; Steane 1996; Steane 1999)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Calderbank & Shor 1996](https://doi.org/10.1103/physreva.54.1098), *Good quantum error-correcting codes exist*; [Steane 1996](https://doi.org/10.1098/rspa.1996.0136), *Multiple-particle interference and quantum error correction*; [Steane 1999](https://doi.org/10.1109/18.796388), *Enlargement of Calderbank-Shor-Steane quantum codes*


### Calderbank–Shor–Steane (CSS) Quantum Codes

`PaperLib.InformationTheory.QuantumCode.CSSCode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumCode/CSSCode.lean) · 58 public theorems · 12 definitions · 1,287 lines

Flags: 4 formalization caveats

This module formalizes binary Calderbank–Shor–Steane (CSS) quantum error-correcting codes over `ZMod 2` in both parity-check matrix and linear-code pair presentations, together with the bridge identifying them:

1. **Matrix CSS codes (`PaperLib.QuantumCode`)**: defines `PaperLib.QuantumCode.IsCSSPair` ($H_X H_Z^\top = 0$), the symplectic block check matrix `PaperLib.QuantumCode.cssCheckMatrix`, the syndrome map `PaperLib.QuantumCode.cssSyndrome`, the stabilizer subgroup `PaperLib.QuantumCode.cssStabilizerSubgroup` in `Matrix.pauliGroup ι`, the codespace dimension formula $2^{\dim \ker(H_X) + \dim \ker(H_Z) - \lvert \iota \rvert}$, and the $X$/$Z$ minimum distances `PaperLib.QuantumCode.cssDistX`, `PaperLib.QuantumCode.cssDistZ`, and `PaperLib.QuantumCode.cssMinDist`.
2. **Linear-code CSS pairs (`PaperLib.QuantumCode.LinearCSS`)**: defines `PaperLib.QuantumCode.LinearCSS.IsCSSPair C_X C_Z` ($C_X^\perp \le C_Z$) for binary linear codes `C_X C_Z : LinearCode (ZMod 2) ι`, logical dimension via quotient codes `PaperLib.QuantumCode.LinearCSS.cssLogicalDim`, logical words `PaperLib.QuantumCode.LinearCSS.cssLogicalWords`, weight-based and pairwise logical distances (`PaperLib.QuantumCode.LinearCSS.cssWeightMinDist` and `PaperLib.QuantumCode.LinearCSS.cssMinDist`), general distance bounds, and explicit finite counterexamples.
3. **Bridge theorems (`PaperLib.QuantumCode`)**: connects `(HX, HZ)` with `(HX.checkedBy, HZ.checkedBy)` across CSS orthogonality, stabilizer codespace dimension, and weight-based CSS minimum distance.

**Main definitions**

- `PaperLib.QuantumCode.IsCSSPair`, `PaperLib.QuantumCode.cssCheckMatrix`, `PaperLib.QuantumCode.cssSyndrome`, `PaperLib.QuantumCode.cssStabilizerSubgroup`, `PaperLib.QuantumCode.cssDistX`, `PaperLib.QuantumCode.cssDistZ`, `PaperLib.QuantumCode.cssMinDist`
- `PaperLib.QuantumCode.LinearCSS.IsCSSPair`, `PaperLib.QuantumCode.LinearCSS.cssLogicalDim`, `PaperLib.QuantumCode.LinearCSS.cssLogicalWords`, `PaperLib.QuantumCode.LinearCSS.cssMinDist`, `PaperLib.QuantumCode.LinearCSS.cssWeightMinDist`

**Main results**

- `PaperLib.QuantumCode.isStabilizerSubgroup_cssStabilizerSubgroup`, `PaperLib.QuantumCode.natCard_cssStabilizerSubgroup`, `PaperLib.QuantumCode.finrank_stabilizerCodespace_cssStabilizerSubgroup`, `PaperLib.QuantumCode.stabilizerMinDist_cssStabilizerSubgroup_eq_cssMinDist`
- `PaperLib.QuantumCode.LinearCSS.isCSSPair_iff_dotProduct`, `PaperLib.QuantumCode.LinearCSS.isCSSPair_checkedBy_iff`, `PaperLib.QuantumCode.LinearCSS.cssLogicalDim_eq_finrank_quotient`, `PaperLib.QuantumCode.LinearCSS.cssLogicalDim_checkedBy`, `PaperLib.QuantumCode.LinearCSS.min_hammingMinDist_le_cssWeightMinDist`, `PaperLib.QuantumCode.LinearCSS.cssMinDist_le_hammingMinDist_euclideanDual`, `PaperLib.QuantumCode.LinearCSS.cssMinDist_eq_hammingMinDist_euclideanDual_of_dim_one`, `PaperLib.QuantumCode.LinearCSS.not_min_hammingMinDist_le_cssMinDist`, `PaperLib.QuantumCode.LinearCSS.not_min_hammingMinDist_dual_le_cssMinDist`
- `PaperLib.QuantumCode.isCSSPair_checkedBy_iff_isCSSPair`, `PaperLib.QuantumCode.finrank_stabilizerCodespace_cssStabilizerSubgroup_eq_two_pow_cssLogicalDim`, `PaperLib.QuantumCode.cssWeightMinDist_checkedBy_eq_cssMinDist`

**Literature-linked results**

- *theorem, exact match* — Binary CSS pairs (both matrix and linear-code presentations), block symplectic check matrix, stabilizer subgroup in Matrix.pauliGroup, logical dimension, logical words, and minimum distances. (12 declarations; Calderbank & Shor 1996; Steane 1996; Gottesman 1997; Calderbank, Rains, Shor & Sloane 1998)
- *theorem, exact match* — CSS stabilizer subgroup validity, exact codespace dimension 2^{n - rk(HX) - rk(HZ)}, quotient logical dimension, classical-to-quantum distance bounds, and parity-check bridge theorems. (12 declarations; Calderbank & Shor 1996; Steane 1996; Gottesman 1997)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Calderbank & Shor 1996](https://doi.org/10.1103/physreva.54.1098), *Good quantum error-correcting codes exist*; [Steane 1996](https://doi.org/10.1098/rspa.1996.0136), *Multiple-particle interference and quantum error correction*; [Gottesman 1997](https://openalex.org/W1839785972), *Stabilizer Codes and Quantum Error Correction*; [Calderbank, Rains, Shor & Sloane 1998](https://doi.org/10.1109/18.681315), *Quantum error correction via codes over GF(4)*


### Cyclic Polynomial Quotient Rings, Conjugation, and Circulant Lifting

`PaperLib.InformationTheory.QuantumCode.CirculantLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumCode/CirculantLifting.lean) · 78 public theorems · 13 definitions · 985 lines

Algebraic infrastructure for cyclic binary polynomial quotient rings `R_L = F_2[D] / (D^L + 1)`, polynomial conjugation, matrix conjugate transpose, circulant permutation matrices, and conjugate-compatible block-circulant and flattened matrix lifting:

1. **Binary cyclic polynomial quotient ring**: `TauCeti.BinaryCyclicRing L`, canonical generator `TauCeti.binaryCyclicGen L`, characteristic-two identity `TauCeti.binaryCyclicRing_add_self`, generator order `TauCeti.binaryCyclicGen_pow_self`, invertibility for `L ≠ 0` (`TauCeti.binaryCyclicGen_mul_pow_sub_one`, `TauCeti.isUnit_binaryCyclicGen`), ideal identification `TauCeti.ideal_span_X_pow_add_one_eq`, and coordinate isomorphism `TauCeti.binaryCyclicRingEquivFin L : BinaryCyclicRing L ≃ₗ[ZMod 2] (Fin L → ZMod 2)`.
2. **Polynomial conjugation**: `TauCeti.polyConj L` sending `D ↦ D ^ (L - 1)`, generator and sum formulas (`TauCeti.polyConj_gen`, `TauCeti.polyConj_gen_pow`, `TauCeti.polyConj_sum_fin`), involutivity `TauCeti.polyConj_involutive`, and ring automorphism `TauCeti.polyConjRingEquiv L`.
3. **Matrix conjugate transpose**: `TauCeti.matConjTranspose B` (`B^*`) with algebraic laws for zero, identity, addition, multiplication, involution, column/row concatenation, and Kronecker products.
4. **Circulant permutation matrices**: `TauCeti.circPermMatrix L s` (`Circ_L(s)`), equivalence with `Matrix.circulant`, monoid identities (`circPermMatrix_zero`, `circPermMatrix_add`, `circPermMatrix_pow`, `circPermMatrix_self`), and transpose formula `TauCeti.circPermMatrix_transpose`.
5. **Circulant lifting and conjugate compatibility**: algebra homomorphism `TauCeti.circLift L`, injectivity `TauCeti.circLift_injective`, predicate `TauCeti.IsConjugateCompatible`, and `TauCeti.isConjugateCompatible_circLift`.
6. **Block-circulant and flattened matrix lifting**: `TauCeti.liftBlockMatrixWith`, `TauCeti.circLiftBlockMatrix`, `TauCeti.liftMatrixWith`, and `TauCeti.circLiftMatrix` with compatibility lemmas for zero, identity, addition, multiplication, conjugate transpose, and column/row block concatenation.
7. **Concrete witnesses**: positive conjugate-compatibility witness on `BinaryCyclicRing 4` at `1 + D` (`TauCeti.circLift_polyConj_one_add_gen_four`) and negative witness on `BinaryCyclicRing 3` (`TauCeti.exists_ringHom_not_isConjugateCompatible`).

**Main declarations**

- `TauCeti.BinaryCyclicRing`, `TauCeti.binaryCyclicGen`, `TauCeti.binaryCyclicRing_add_self`, `TauCeti.binaryCyclicGen_pow_self`, `TauCeti.binaryCyclicGen_mul_pow_sub_one`, `TauCeti.isUnit_binaryCyclicGen`, `TauCeti.ideal_span_X_pow_add_one_eq`, `TauCeti.binaryCyclicRingEquivFin`.
- `TauCeti.polyConj`, `TauCeti.polyConj_gen`, `TauCeti.polyConj_involutive`, `TauCeti.polyConjRingEquiv`, `TauCeti.polyConj_gen_pow`, `TauCeti.polyConj_sum_fin`.
- `TauCeti.matConjTranspose`, `TauCeti.matConjTranspose_def`, `TauCeti.matConjTranspose_apply`, `TauCeti.matConjTranspose_zero`, `TauCeti.matConjTranspose_one`, `TauCeti.matConjTranspose_add`, `TauCeti.matConjTranspose_mul`, `TauCeti.matConjTranspose_involutive`, `TauCeti.matConjTranspose_fromCols`, `TauCeti.matConjTranspose_fromRows`, `TauCeti.matConjTranspose_kronecker`.
- `TauCeti.circPermMatrix`, `TauCeti.circPermMatrix_eq_circulant`, `TauCeti.circPermMatrix_zero`, `TauCeti.circPermMatrix_add`, `TauCeti.circPermMatrix_pow`, `TauCeti.circPermMatrix_self`, `TauCeti.circPermMatrix_transpose`.
- `TauCeti.circLift`, `TauCeti.circLift_gen`, `TauCeti.circLift_gen_pow`, `TauCeti.circLift_sum_fin`, `TauCeti.circLift_injective`, `TauCeti.IsConjugateCompatible`, `TauCeti.isConjugateCompatible_circLift`.
- `TauCeti.liftBlockMatrixWith`, `TauCeti.circLiftBlockMatrix`, `TauCeti.liftMatrixWith`, `TauCeti.circLiftMatrix` and their `_zero`, `_one`, `_add`, `_mul`, `_matConjTranspose`, `_fromCols`, and `_fromRows` compatibility theorems.
- `TauCeti.polyConj_one_add_gen_four`, `TauCeti.circLift_polyConj_one_add_gen_four`, `TauCeti.exists_ringHom_not_isConjugateCompatible`.

**Literature-linked results**

- *theorem, exact match* — Quotient ring F_2[D]/(D^L + 1), antipodal polynomial involution, circulant permutation matrices, and conjugate-compatible matrix lifting. (13 declarations; Panteleev & Kalachev 2021; Panteleev & Kalachev 2021; Kovalev & Pryadko 2012)
- *theorem, exact match* — Algebraic homomorphism and adjoint-transpose compatibility of circulant lifting, with counterexample without conjugate compatibility. (10 declarations; Panteleev & Kalachev 2021; Panteleev & Kalachev 2021; Breuckmann & Eberhardt 2021)

**Sources**: [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Panteleev & Kalachev 2021](https://doi.org/10.22331/q-2021-11-22-585), *Degenerate Quantum LDPC Codes With Good Finite Length Performance*; [Panteleev & Kalachev 2021](https://doi.org/10.1109/tit.2021.3119384), *Quantum LDPC Codes With Almost Linear Minimum Distance*; [Kovalev & Pryadko 2012](https://doi.org/10.1109/isit.2012.6284206), *Improved quantum hypergraph-product LDPC codes*; [Breuckmann & Eberhardt 2021](https://doi.org/10.1103/prxquantum.2.040101), *Quantum Low-Density Parity-Check Codes*


### Unitary Bases, Nice Error Bases, and Multi-Site Operator Products

`PaperLib.InformationTheory.QuantumCode.ErrorBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumCode/ErrorBasis.lean) · 102 public theorems · 15 definitions · 1,127 lines

This module develops unitary operator bases (`IsUnitaryBasis`), nice error bases (`IsErrorBasis`), multi-site/product/reindexed operator bases (`multiOp`, `prodOp`, `reindexOp`), and concrete qubit witnesses (`pauliFinTwoOp`, `exists_isUnitaryBasis_not_isErrorBasis`) on `Matrix α α ℂ` under standard Lean axioms.

**Main declarations**

- **Unitary bases**: `IsUnitaryBasis`, `isUnitaryBasis_iff`, `IsUnitaryBasis.conjTranspose`, `IsUnitaryBasis.toBasis`, `IsUnitaryBasis.toBasis_repr_apply`, `IsUnitaryBasis.matrix_eq_sum_trace`, `IsUnitaryBasis.matrix_eq_inv_card_smul_sum_trace`, `IsUnitaryBasis.matrix_eq_inv_card_smul_sum_trace_conjTranspose`, `IsUnitaryBasis.entry_completeness`, `IsUnitaryBasis.sum_conj_eq_trace_smul_one`, `IsUnitaryBasis.sum_op_mul_conjTranspose_eq_trace_smul_one`.
- **Nice error bases**: `IsErrorBasis`, `isErrorBasis_iff`, `IsErrorBasis.commPhase_mul_symm`, `IsErrorBasis.exists_commPhase_ne_one_of_ne_idIdx`, `IsErrorBasis.sum_commPhase_eq_zero_of_ne_idIdx`, `IsErrorBasis.existsUnique_conjTranspose_eq_smul`, `IsErrorBasis.conjIdx`, `IsErrorBasis.conjScalar`, `IsErrorBasis.op_conjTranspose_eq_smul`, `IsErrorBasis.conjTranspose_op_conjIdx`.
- **Products and reindexing**: `multiOp`, `multiCommPhase`, `isUnitaryBasis_multiOp`, `isErrorBasis_multiOp`, `prodOp`, `prodCommPhase`, `isUnitaryBasis_prodOp`, `isErrorBasis_prodOp`, `reindexOp`, `reindexCommPhase`, `isUnitaryBasis_reindexOp`, `isErrorBasis_reindexOp`.
- **Witnesses**: `pauliFinTwoOp`, `pauliFinTwoCommPhase`, `isUnitaryBasis_pauliFinTwo`, `isErrorBasis_pauliFinTwo`, `exists_isErrorBasis_fin_two`, `exists_not_isUnitaryBasis_fin_two`, `exists_isUnitaryBasis_not_isErrorBasis`.

**Literature-linked results**

- *theorem, exact match* — Unitary operator bases (Schwinger 1960), nice error bases with projective group structure (Knill 1996; Klappenecker–Roetteler 2000), and tensor products. (13 declarations; Schwinger 1960; Knill 1996; Klappenecker & Roetteler 2000)
- *theorem, exact match* — Trace orthogonality, character-sum identities, multi-site error-basis closure, and witness separating unitary bases from nice error bases. (9 declarations; Knill 1996; Klappenecker & Roetteler 2000; Howe 2005; Higgs 2008)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Schwinger 1960](https://doi.org/10.1073/pnas.46.4.570), *Unitary Operator Bases*; [Knill 1996](https://doi.org/10.2172/373768), *Non-binary unitary error bases and quantum codes*; [Klappenecker & Roetteler 2000](https://doi.org/10.48550/arxiv.quant-ph/0010082), *Beyond Stabilizer Codes I: Nice Error Bases*; [Howe 2005](https://doi.org/10.1016/s0019-3577(05)80040-0), *Nice error bases, mutually unbiased bases, induced representations, the Heisenberg group and finite geometries*; [Higgs 2008](https://doi.org/10.1109/tit.2008.928283), *Nice Error Bases and Sylow Subgroups*


### Generalized Weyl–Pauli Operators, Nice Error Bases on `ZMod q`, and Single-Qubit Pauli Bridge

`PaperLib.InformationTheory.QuantumCode.GeneralizedPauli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumCode/GeneralizedPauli.lean) · 110 public theorems · 9 definitions · 1,012 lines

This module constructs the generalized Weyl shift and clock matrices (`weylXPow`, `weylX`, `weylZPow`, `weylZ`) and the generalized Weyl–Pauli error basis (`weylPauliMat`, `weylCommPhase`) on `ZMod q`, proves that `(weylPauliMat q, (0, 0), weylCommPhase q, q)` forms a nice error basis for every `[NeZero q]`, builds the Hermitian single-qubit Pauli basis `qubitPauliMat` directly from `pauliXMat`, `pauliZMat`, and `pauliYMat` together with exact phase and `ZMod 2` reindexing bridges to `pauliFinTwoOp`, and provides concrete `q = 2` and `q = 3` separation witnesses.

**Main declarations**

- **Weyl shift and clock operators**: `weylXPow`, `weylX`, `weylZPow`, `weylZ`, `weylXPow_mul`, `weylXPow_mem_unitaryGroup`, `weylX_trace`, `weylX_pow`, `weylZPow_mul`, `weylZPow_mem_unitaryGroup`, `weylZ_trace`, `weylZ_pow`, `weylZPow_mul_weylXPow`, `weylXPow_mul_weylZPow`, `weylZ_mul_weylX`, `weylX_mul_weylZ`, `sum_stdPrimitiveRoot_pow_val_mul`.
- **Generalized Weyl–Pauli error basis**: `weylPauliMat`, `weylCommPhase`, `weylCommPhase_eq_mul_inv`, `weylPauliMat_mul`, `weylPauliMat_conjTranspose`, `weylPauliMat_transpose`, `weylPauliMat_map_star`, `weylPauliMat_trace`, `weylPauliMat_comm_mul`, `isUnitaryBasis_weylPauliMat`, `isErrorBasis_weylPauliMat`, `conjIdx_weylPauliMat`, `conjScalar_weylPauliMat`, `sum_weylCommPhase_eq_zero_of_ne`, `sum_weylCommPhase`.
- **Hermitian single-qubit Pauli basis and bridges**: `qubitPauliMat`, `qubitPhase`, `finTwoEquivZModTwo`, `qubitPauliMat_isHermitian`, `qubitPauliMat_conjTranspose`, `qubitPauliMat_mul_self`, `qubitPauliMat_transpose`, `qubitPauliMat_map_star`, `qubitPauliMat_trace`, `qubitPauliMat_det`, `qubitPhase_smul_pauliFinTwoOp`, `isUnitaryBasis_qubitPauliMat`, `isErrorBasis_qubitPauliMat`, `conjIdx_qubitPauliMat`, `conjScalar_qubitPauliMat`, `reindexOp_weylPauliMat_two`, `reindexCommPhase_weylCommPhase_two`.
- **Concrete `q = 2` and `q = 3` witnesses**: `stdPrimitiveRoot_two`, `weylX_two_isHermitian`, `weylZ_two_isHermitian`, `weylX_two_mul_weylZ_two`, `weylX_three_mul_weylZ_three_ne`, `not_isHermitian_weylX_three`, `not_isHermitian_weylZ_three`, `weylPauliMat_three_one_one_map_star`, `weylPauliMat_three_one_one_map_star_ne`, `conjIdx_weylPauliMat_three_one_one`.

**Literature-linked results**

- *theorem, exact match* — Cyclic shift X_q^a and clock Z_q^b unitary matrices, generalized Weyl–Pauli error basis on ZMod q, and single-qubit Hermitian bridge. (9 declarations; Schwinger 1960; Knill 1996; Thas 2009)
- *theorem, exact match* — Weyl commutation relations Z_q^b X_q^a = ζ_q^{ab} X_q^a Z_q^b, error-basis proof for all q ≥ 1, and q=3 non-Hermiticity witness. (7 declarations; Schwinger 1960; Howe 2005; Thas 2009; Jaming, Matolcsi, Móra et al. 2009)

**Sources**: [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Holevo 2012, *Quantum Systems, Channels, Information: A Mathematical Introduction*; [Schwinger 1960](https://doi.org/10.1073/pnas.46.4.570), *Unitary Operator Bases*; [Knill 1996](https://doi.org/10.2172/373768), *Non-binary unitary error bases and quantum codes*; [Thas 2009](https://doi.org/10.1209/0295-5075/86/60005), *The geometry of generalized Pauli operators of N-qudit Hilbert space, and an application to MUBs*; [Howe 2005](https://doi.org/10.1016/s0019-3577(05)80040-0), *Nice error bases, mutually unbiased bases, induced representations, the Heisenberg group and finite geometries*; [Jaming, Matolcsi, Móra et al. 2009](https://doi.org/10.1088/1751-8113/42/24/245305), *A generalized Pauli problem and an infinite family of MUB-triplets in dimension 6*; [Ashikhmin & Knill 2001](https://doi.org/10.1109/18.959288), *Nonbinary quantum stabilizer codes*


### Tillich–Zémor Hypergraph Product (HGP) Quantum Codes

`PaperLib.InformationTheory.QuantumCode.HypergraphProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumCode/HypergraphProduct.lean) · 19 public theorems · 2 definitions · 270 lines

This module formalizes the Tillich–Zémor hypergraph product construction $\mathrm{HGP}(H_1, H_2)$ from two binary parity-check matrices $H_1 \in \mathbb{F}_2^{C_1 \times V_1}$ and $H_2 \in \mathbb{F}_2^{C_2 \times V_2}$ on qubit set $(V_1 \times V_2) \sqcup (C_1 \times C_2)$, with $X$-stabilizer generators indexed by $C_1 \times V_2$ and $Z$-stabilizer generators indexed by $V_1 \times C_2$:

- CSS orthogonality $H_X H_Z^T = 0$,
- Explicit 4-partite Tanner graph neighborhood decompositions for variable and check nodes,
- Logical qubit dimension lower bound $k \ge (\lvert V_1 \rvert - \lvert C_1 \rvert)(\lvert V_2 \rvert - \lvert C_2 \rvert)$,
- Quantum LDPC row-weight and column-weight bounds for biregular inputs.

**Main declarations**

- `QuantumCode.hgpMatrixX`, `QuantumCode.hgpMatrixZ`, `QuantumCode.isCSSPair_hgpMatrix`
- `QuantumCode.checkNeighbors_hgpMatrixX`, `QuantumCode.checkNeighbors_hgpMatrixZ`, `QuantumCode.varNeighbors_hgpMatrixX_inl`, `QuantumCode.varNeighbors_hgpMatrixX_inr`, `QuantumCode.varNeighbors_hgpMatrixZ_inl`, `QuantumCode.varNeighbors_hgpMatrixZ_inr`
- `QuantumCode.card_checkNeighbors_hgpMatrixX`, `QuantumCode.card_checkNeighbors_hgpMatrixZ`, `QuantumCode.card_varNeighbors_hgpMatrixZ_le`
- `QuantumCode.logicalQubits_hgp_ge`, `QuantumCode.logicalQubits_hgp_self_ge`

**Literature-linked results**

- *theorem, exact match* — Hypergraph product CSS check matrices H_X and H_Z over (V_1 × V_2) ⊕ (C_1 × C_2). (2 declarations; Tillich & Zémor 2014)
- *theorem, exact match* — CSS orthogonality, Tanner-graph degree/LDPC sparsity bounds for biregular inputs, and logical qubit dimension lower bound. (9 declarations; Tillich & Zémor 2014; Kovalev & Pryadko 2012; Zeng & Pryadko 2019; Grospellier, Grouès, Krishna & Leverrier 2021)

**Sources**: [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Tillich & Zémor 2014](https://doi.org/10.1109/tit.2013.2292061), *Quantum LDPC Codes With Positive Rate and Minimum Distance Proportional to the Square Root of the Blocklength*; [Kovalev & Pryadko 2012](https://doi.org/10.1109/isit.2012.6284206), *Improved quantum hypergraph-product LDPC codes*; [Zeng & Pryadko 2019](https://doi.org/10.1103/physrevlett.122.230501), *Higher-Dimensional Quantum Hypergraph-Product Codes with Finite Rates*; [Grospellier, Grouès, Krishna & Leverrier 2021](https://doi.org/10.22331/q-2021-04-15-432), *Combining hard and soft decoders for hypergraph product codes*; [Breuckmann & Eberhardt 2021](https://doi.org/10.1103/prxquantum.2.040101), *Quantum Low-Density Parity-Check Codes*


### Polynomial-Domain Lifted-Product QLDPC Check Matrices and CSS Orthogonality

`PaperLib.InformationTheory.QuantumCode.LiftedProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumCode/LiftedProduct.lean) · 78 public theorems · 17 definitions · 1,294 lines

This module constructs the polynomial-domain and lifted binary parity-check matrices of asymmetric and symmetric lifted-product quantum low-density parity-check (QLDPC) codes over the binary cyclic polynomial quotient ring `BinaryCyclicRing L = F_2[D] / (D^L + 1)`, proves CSS orthogonality both conditionally for arbitrary conjugate-compatible lifting homomorphisms and unconditionally for standard circulant lifting, and exhibits concrete asymmetric and non-conjugate-compatible sharpness witnesses.

**Main declarations**

- `TauCeti.lpBlockCheckX`, `TauCeti.lpBlockCheckZ`, `TauCeti.lpCheckX`, `TauCeti.lpCheckZ` and their `_def`, `_apply`, and `fromCols` + `PaperLib.Matrix.kroneckerReindex` decomposition lemmas.
- `TauCeti.lpBinaryBlockCheckXWith`, `TauCeti.lpBinaryBlockCheckZWith`, `TauCeti.lpBinaryBlockCheckX`, `TauCeti.lpBinaryBlockCheckZ`, `TauCeti.lpBinaryCheckXWith`, `TauCeti.lpBinaryCheckZWith`, `TauCeti.lpBinaryCheckX`, `TauCeti.lpBinaryCheckZ`.
- `TauCeti.lpBlockCheckX_mul_matConjTranspose_lpBlockCheckZ`, `TauCeti.lpCheckX_mul_matConjTranspose_lpCheckZ`, `TauCeti.lpBinaryCheckXWith_mul_transpose_eq_zero`, `TauCeti.isCSSPair_lpBinaryCheckWith`, `TauCeti.lpCSSCodeWith`, `TauCeti.lpBinaryCheckX_mul_transpose_eq_zero`, `TauCeti.isCSSPair_lpBinaryCheck`, `TauCeti.lpCSSCode`.
- `TauCeti.asymmetricLPWitnessB₁`, `TauCeti.asymmetricLPWitnessB₂`, `TauCeti.asymmetricLPWitnessCSSCode`, `TauCeti.asymmetricLPWitnessCSSCode_logicalQubits_pos`, `TauCeti.exists_ringHom_lpBinaryCheck_mul_transpose_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Polynomial-domain and circulant-lifted binary check matrices of asymmetric and symmetric lifted-product QLDPC codes. (17 declarations; Panteleev & Kalachev 2021; Panteleev & Kalachev 2021; Breuckmann & Eberhardt 2021)
- *theorem, exact match* — Unconditional CSS orthogonality under circulant lifting, conditional orthogonality under conjugate compatibility, and [[12, 4, d]] witness. (8 declarations; Panteleev & Kalachev 2021; Panteleev & Kalachev 2021; Breuckmann & Eberhardt 2021)

**Sources**: [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Panteleev & Kalachev 2021](https://doi.org/10.1109/tit.2021.3119384), *Quantum LDPC Codes With Almost Linear Minimum Distance*; [Panteleev & Kalachev 2021](https://doi.org/10.22331/q-2021-11-22-585), *Degenerate Quantum LDPC Codes With Good Finite Length Performance*; [Breuckmann & Eberhardt 2021](https://doi.org/10.1109/tit.2021.3097347), *Balanced Product Quantum Codes*; [Breuckmann & Eberhardt 2021](https://doi.org/10.1103/prxquantum.2.040101), *Quantum Low-Density Parity-Check Codes*


### Multi-Qubit Pauli Operators, Symplectic Algebra, and Quantum Stabilizer Codes

`PaperLib.InformationTheory.QuantumCode.PauliStabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumCode/PauliStabilizer.lean) · 104 public theorems · 22 definitions · 1,182 lines

Flags: 2 formalization caveats

Canonical $n$-qubit (`ι`-qubit) Pauli matrices and operators built from `Matrix.weylHeisenberg` (`p = 2`) and `Matrix.piKronecker`, together with the binary symplectic pairing, the `n`-qubit Pauli group `Matrix.pauliGroup`, Pauli weights, stabilizer subgroups, stabilizer codespaces and projectors, normalizers, Knill–Laflamme error-detection orthogonality, stabilizer minimum distance, and the concrete `[[3, 1, 1]]` bit-flip stabilizer code witness.

**Public declarations** (extracted from source; the module docstring lists none)

`rootOfUnity_zmod_two_one`, `rootOfUnity_zmod_two`, `pauliI`, `pauliX`, `pauliZ`, `pauliY`, `pauliI_eq_one`, `pauliY_def`, `pauliY_eq_I_smul_weylHeisenberg`, `pauliI_apply`, `pauliX_apply`, `pauliZ_apply`, `pauliY_apply`, `pauliI_entries`, `pauliX_entries`, `pauliZ_entries`, `pauliY_entries`, `pauliX_mul_self`, `pauliZ_mul_self`, `pauliZ_mul_pauliX`, `pauliY_mul_self`, `pauliHermSingle`, `pauliHermSingle_zero_zero`, `pauliHermSingle_one_zero`, `pauliHermSingle_zero_one`, `pauliHermSingle_one_one`, `pauliHermSingle_mul_self`, `pauliHermSingle_eq_one_iff`, `symplecticPairing`, `symplecticPairing_def`, `symplecticPairing_zero_left`, `symplecticPairing_zero_right`, `symplecticPairing_self`, `symplecticPairing_comm`, `symplecticPairing_eq_card_support_inter`, `symplecticPairing_nondegenerate`, `pauliSymplecticWeight`, `pauliSymplecticWeight_def`, `pauliSymplecticWeight_zero_zero`, `pauliSymplecticWeight_eq_zero_iff` …

**Literature-linked results**

- *theorem, exact match* — Multi-qubit Pauli group P_n, binary symplectic pairing, abelian stabilizer subgroups, codespaces, projectors, and minimum distance. (22 declarations; Gottesman 1997; Gottesman 1996; Calderbank, Rains, Shor & Sloane 1998)
- *theorem, exact match* — Symplectic commutation iff, codespace dimension |S| · dim C(S) = 2^n, Knill–Laflamme error detection, and [[3, 1, 1]] bit-flip witness. (8 declarations; Gottesman 1997; Calderbank, Rains, Shor & Sloane 1998; Knill, Laflamme & Viola 2000; Knill & Laflamme 1996)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Watrous 2018](https://doi.org/10.1017/9781316848142), *The Theory of Quantum Information*; Wilde 2017, *Quantum Information Theory*; [Gottesman 1997](https://openalex.org/W1839785972), *Stabilizer Codes and Quantum Error Correction*; [Gottesman 1996](https://doi.org/10.1103/physreva.54.1862), *Class of quantum error-correcting codes saturating the quantum Hamming bound*; [Calderbank, Rains, Shor & Sloane 1998](https://doi.org/10.1109/18.681315), *Quantum error correction via codes over GF(4)*; [Knill, Laflamme & Viola 2000](https://doi.org/10.1103/physrevlett.84.2525), *Theory of Quantum Error Correction for General Noise*; [Knill & Laflamme 1996](https://doi.org/10.48550/arxiv.quant-ph/9604034), *A Theory of Quantum Error-Correcting Codes*


### Binary Quantum Stabilizer Codes, Logical Operators, and the Pauli Stabilizer Bridge

`PaperLib.InformationTheory.QuantumCode.Stabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumCode/Stabilizer.lean) · 64 public theorems · 17 definitions · 951 lines

Flags: 1 formalization caveat

This module formalizes binary quantum stabilizer codes in the binary symplectic formalism over `ZMod 2` (Gottesman 1997; Calderbank--Rains--Shor--Sloane 1998; Nielsen--Chuang 2000), together with the canonical embedding from Calderbank--Shor--Steane (CSS) codes, the Hilbert-space Pauli stabilizer subgroup bridge on `QuantumInformation.QubitSpace n`, and a verification of the `[[5, 1, 3]]` five-qubit perfect stabilizer code. All results are proved under standard Lean axioms.

**Main declarations**

- `QuantumCode.StabilizerCode`: binary stabilizer code carrier with check matrix `checkMatrix : Matrix ρ (ι ⊕ ι) (ZMod 2)` satisfying `checkMatrix * Matrix.J ι (ZMod 2) * checkMatrixᵀ = 0`, together with `syndromeMatrix`, `syndrome`, `stabilizerSpace`, `normalizerSpace`, `logicalQubits`, `minDist`, `IsLogicalMatrix`, `IsDegenerate`, and `ofCSSCode`.
- `QuantumCode.PauliStabilizerGroup`: abelian subgroup of `QuantumInformation.pauliQubitGroup n` excluding `-I`, with `codeSpace`, `sq_eq_one_of_mem`, `pauliToBinary_injective_on`, `degenerate_action_eq_on_codeSpace`, `binarySubspace`, and `normalizerSubgroup`.
- `QuantumCode.fiveQubitCode`, `QuantumCode.fiveQubitLogicalMatrix`: the `[[5, 1, 3]]` five-qubit perfect stabilizer code with verified rank `4`, `1` logical qubit, logical matrix, and minimum distance `3`.

**Literature-linked results**

- *theorem, exact match* — Binary symplectic stabilizer codes, CSS-to-stabilizer embedding, logical bases, degeneracy, and [[5, 1, 3]] code construction. (17 declarations; Gottesman 1997; Calderbank, Rains, Shor & Sloane 1998; Laflamme, Miquel, Paz & Zurek 1996)
- *theorem, exact match* — Symplectic duality S^⊥_s = N(S), logical quotient dimension k = n - rk(H), logical operator existence, and [[5, 1, 3]] distance verification. (10 declarations; Gottesman 1997; Calderbank, Rains, Shor & Sloane 1998; Laflamme, Miquel, Paz & Zurek 1996; Bennett, DiVincenzo, Smolin & Wootters 1996)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Gottesman 1997](https://openalex.org/W1839785972), *Stabilizer Codes and Quantum Error Correction*; [Calderbank, Rains, Shor & Sloane 1998](https://doi.org/10.1109/18.681315), *Quantum error correction via codes over GF(4)*; [Laflamme, Miquel, Paz & Zurek 1996](https://doi.org/10.48550/arxiv.quant-ph/9602019), *Perfect Quantum Error Correction Code*; [Bennett, DiVincenzo, Smolin & Wootters 1996](https://doi.org/10.1103/physreva.54.3824), *Mixed-state entanglement and quantum error correction*


### Binary Symplectic Parity-Check Matrices for General Stabilizer Codes

`PaperLib.InformationTheory.QuantumCode.StabilizerCheck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumCode/StabilizerCheck.lean) · 31 public theorems · 10 definitions · 739 lines

This module formalizes general (not necessarily CSS) binary stabilizer parity-check matrices $H = [H_X \mid H_Z]$ with $H_X, H_Z \in \mathbb{F}_2^{r \times \iota}$:

1. The symplectic orthogonality condition `QuantumCode.IsSymplecticCheckPair` ($H_X H_Z^{\mathsf{T}} + H_Z H_X^{\mathsf{T}} = 0$) and the binary syndrome map `QuantumCode.checkPairSyndrome` ($\mathbf{e}_X, \mathbf{e}_Z \mapsto H_Z \mathbf{e}_X + H_X \mathbf{e}_Z$).
2. Hermitian Pauli unitaries `QuantumCode.pauliHermUnitary` in `Matrix.pauliGroup ι` and the check-matrix stabilizer subgroup `QuantumCode.checkStabilizerSubgroup`.
3. Under symplectic orthogonality and linear independence of the rows $(H_{X,i}, H_{Z,i}) \in \mathbb{F}_2^\iota \times \mathbb{F}_2^\iota$: validity as a stabilizer subgroup (`QuantumCode.isStabilizerSubgroup_checkStabilizerSubgroup`), exact cardinality $2^{|r|}$, codespace dimension $2^{|\iota| - |r|}$, normalizer and coset characterizations, and binary characterization of `QuantumCode.stabilizerMinDist`.

**Main declarations**

- `QuantumCode.IsSymplecticCheckPair`, `QuantumCode.isSymplecticCheckPair_iff_symplecticPairing`, `QuantumCode.IsCSSPair.isSymplecticCheckPair_fromRows`
- `QuantumCode.checkPairSyndrome`, `QuantumCode.checkPairSyndrome_apply_eq_symplecticPairing`, `QuantumCode.singleErrorSyndromeX`, `QuantumCode.singleErrorSyndromeZ`, `QuantumCode.singleErrorSyndromeY`
- `QuantumCode.pauliHermUnitary`, `QuantumCode.checkStabilizerSubgroup`, `QuantumCode.isStabilizerSubgroup_checkStabilizerSubgroup`, `QuantumCode.natCard_checkStabilizerSubgroup`, `QuantumCode.finrank_stabilizerCodespace_checkStabilizerSubgroup`
- `QuantumCode.mem_normalizer_checkStabilizerSubgroup_iff`, `QuantumCode.mem_center_sup_checkStabilizerSubgroup_iff`, `QuantumCode.le_stabilizerMinDist_checkStabilizerSubgroup_iff`

**Literature-linked results**

- *theorem, exact match* — Binary symplectic check pairs H_X H_Zᵀ + H_Z H_Xᵀ = 0, binary syndrome map, Hermitian Pauli generators, and check stabilizer subgroup. (8 declarations; Gottesman 1997; Calderbank, Rains, Shor & Sloane 1998; Aaronson & Gottesman 2004)
- *theorem, exact match* — Symplectic commutation characterization of [H_X | H_Z], stabilizer subgroup construction, and distance lower bound criterion. (6 declarations; Gottesman 1997; Calderbank, Rains, Shor & Sloane 1998; Aaronson & Gottesman 2004)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Gottesman 1997](https://openalex.org/W1839785972), *Stabilizer Codes and Quantum Error Correction*; [Calderbank, Rains, Shor & Sloane 1998](https://doi.org/10.1109/18.681315), *Quantum error correction via codes over GF(4)*; [Aaronson & Gottesman 2004](https://doi.org/10.1103/physreva.70.052328), *Improved simulation of stabilizer circuits*


### Binary Symplectic Space, Symplectic Duality, Pauli Weight, and the Pauli Group Bridge

`PaperLib.InformationTheory.QuantumCode.SymplecticBinary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/QuantumCode/SymplecticBinary.lean) · 88 public theorems · 10 definitions · 942 lines

This module formalizes the binary symplectic representation of multi-qubit Pauli operators over `ZMod 2`. For any finite index type `ι`, the binary symplectic form on `ι ⊕ ι → ZMod 2` is governed by the standard symplectic matrix `Matrix.J ι (ZMod 2)`, which over `ZMod 2` is symmetric and involutive. The resulting alternating nondegenerate bilinear form `symplecticInner` induces the symplectic dual `symplecticDual` on binary linear codes `TauCeti.LinearCode (ZMod 2) (ι ⊕ ι)`, satisfying dimension complementarity, biduality, parity-check duality, and the matrix characterization `H * Matrix.J ι (ZMod 2) * Hᵀ = 0` of symplectic self-orthogonality.

**Main declarations**

- `QuantumCode.symplecticMatrix`, `QuantumCode.symplecticInner`, `QuantumCode.symplecticEquiv`: the binary symplectic matrix `Matrix.J ι (ZMod 2)`, the alternating nondegenerate symplectic inner product, and the induced linear involution on `ι ⊕ ι → ZMod 2`.
- `QuantumCode.symplecticDual`, `QuantumCode.IsSymplecticSelfOrthogonal`: the symplectic dual of a binary linear code, its relation to `Submodule.euclideanDual`, dimension identity `finrank_add_finrank_symplecticDual`, biduality `symplecticDual_symplecticDual`, matrix check characterization `symplecticDual_generatedBy_eq_checkedBy_mul_J`, and self-orthogonality criterion `isSymplecticSelfOrthogonal_generatedBy_iff`.
- `QuantumCode.symplecticWeight`: Pauli weight on `ι ⊕ ι → ZMod 2`, subadditivity, coordinate reindexing invariance, and the comparison bounds `symplecticWeight_le_hammingNorm`, `hammingNorm_le_two_mul_symplecticWeight`, and `symplecticWeight_eq_hammingNorm_of_disjoint`.
- `QuantumCode.boolToZMod2`, `QuantumCode.zmod2ToBool`, `QuantumCode.pauliToBinary`, `QuantumCode.pauliNUnitary_mul_swap_phase`, `QuantumCode.pauliNUnitary_commute_iff`, `QuantumCode.commute_pauliQubitGroup_iff_symplecticInner_eq_zero`, `QuantumCode.pauliGroupWeight`: the binary symplectic representation and weight of elements of `QuantumInformation.pauliQubitGroup n`.

**Literature-linked results**

- *theorem, exact match* — Standard binary symplectic form J_ι, symplectic dual code C^⊥_s, Pauli symplectic weight, and pauliToBinary projection. (10 declarations; Calderbank, Rains, Shor & Sloane 1998; Gottesman 1997; Aaronson & Gottesman 2004)
- *theorem, exact match* — Symplectic dimension complementarity, biduality, H J Hᵀ = 0 self-orthogonality iff, and Pauli commutation iff symplectic orthogonality. (9 declarations; Calderbank, Rains, Shor & Sloane 1998; Gottesman 1997; Rains, Hardin, Shor & Sloane 1997)

**Sources**: Nielsen & Chuang 2010, *Quantum Computation and Quantum Information*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Huffman & Pless 2003](https://doi.org/10.1017/cbo9780511807077), *Fundamentals of Error-Correcting Codes*; [Calderbank, Rains, Shor & Sloane 1998](https://doi.org/10.1109/18.681315), *Quantum error correction via codes over GF(4)*; [Gottesman 1997](https://openalex.org/W1839785972), *Stabilizer Codes and Quantum Error Correction*; [Aaronson & Gottesman 2004](https://doi.org/10.1103/physreva.70.052328), *Improved simulation of stabilizer circuits*; [Rains, Hardin, Shor & Sloane 1997](https://doi.org/10.1103/physrevlett.79.953), *A Nonadditive Quantum Code*


