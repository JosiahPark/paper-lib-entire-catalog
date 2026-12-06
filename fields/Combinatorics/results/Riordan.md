# Riordan

Area `PaperLib.Combinatorics.Riordan` of DeepMind's PaperLib: 13 modules, 911 public theorems, 151 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostRiordan` | 68 | Almost-Riordan Arrays, the Almost-Riordan Group, and Production Sequences |
| `Basic` | 94 | Riordan Arrays and the Riordan Group |
| `Exponential` | 68 | Exponential Riordan Arrays and Modified Bessel Generating Series |
| `ExponentialProduction` | 34 | Exponential Riordan Production Matrices and Exponential AZ Matrices |
| `LowerTriangular` | 143 | Infinite Lower-Triangular Matrix Rings |
| `MultipleArray` | 76 | Multiple, Double, and Triple Riordan Arrays |
| `MultipleGroup` | 59 | The Multiple Riordan Group and Its Subgroups |
| `Production` | 50 | Infinite Finitely-Supported Matrix Products and Riordan Production Matrices |
| `QuasiRiordan` | 103 | Quasi-Riordan Arrays and Production Matrices |
| `Sequence` | 52 | A-Sequence and Z-Sequence Characterizations of Riordan Arrays |
| `Sheffer` | 45 | Exponential Riordan Arrays, Sheffer Sequences, and Roman's Monomiality Principle |
| `Subgroups` | 96 | Classical Subgroups and Semidirect Decomposition of the Riordan Group |
| `TotalPositivity` | 23 | Total Positivity of Riordan Arrays and Pólya Frequency Sequences |

### Almost-Riordan Arrays, the Almost-Riordan Group, and Production Sequences

`PaperLib.Combinatorics.Riordan.AlmostRiordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/AlmostRiordan.lean) · 68 public theorems · 19 definitions · 1,352 lines

This module develops the algebraic theory of almost-Riordan matrices `(d | g, f)`, the First Fundamental Theorem and group structure of proper quasi-Riordan arrays `QuasiRiordanArray R`, proper almost-Riordan arrays `AlmostRiordanArray R` and their group and normal-subgroup structure over arbitrary commutative rings, semidirect matrix factorizations, and the `(A, Z, W)`-sequence production-matrix characterization. All results are proved under standard Lean axioms.

**Main declarations**

- **Raw Riordan and almost-Riordan matrices (`Combinatorics`)**: `Combinatorics.riordanMatrix`, `Combinatorics.almostRiordanMatrix`, `Combinatorics.almostRiordanMatrix_zero_zero`, `Combinatorics.almostRiordanMatrix_zero_succ`, `Combinatorics.almostRiordanMatrix_succ_zero`, `Combinatorics.almostRiordanMatrix_succ_succ`, `Combinatorics.almostRiordanMatrix_one_left`, `Combinatorics.almostRiordanMatrix_eq_quasiRiordanMatrix_X`, `Combinatorics.quasiRiordanMatrix_eq_almostRiordanMatrix`, `Combinatorics.almostRiordanMatrix_self_X`, `Combinatorics.isLowerTriangular_almostRiordanMatrix`, `Combinatorics.almostRiordanMatrix_eq_quasiRiordanMatrix_ltMul_one`, `Combinatorics.leadPrincipal_almostRiordanMatrix_eq_mul`, `Combinatorics.almostRiordanMatrix_ltMulVec_mk`.
- **Quasi-Riordan group and FFTQRA (`Combinatorics.QuasiRiordanArray`)**: `Combinatorics.quasiRiordanMatrix_ltMulVec_mk`, `Combinatorics.QuasiRiordanArray.instMul`, `Combinatorics.QuasiRiordanArray.instInv`, `Combinatorics.QuasiRiordanArray.instGroup`, `Combinatorics.QuasiRiordanArray.toMatrix_mul`, `Combinatorics.QuasiRiordanArray.normalizedSubgroup`.
- **Almost-Riordan arrays, group, and normal quasi-Riordan subgroup (`Combinatorics`)**: `Combinatorics.AlmostRiordanArray`, `Combinatorics.AlmostRiordanArray.IsUnitFirst`, `Combinatorics.AlmostRiordanArray.IsNormalized`, `Combinatorics.AlmostRiordanArray.toMatrix`, `Combinatorics.AlmostRiordanArray.toRiordanArray`, `Combinatorics.AlmostRiordanArray.instGroup`, `Combinatorics.AlmostRiordanArray.toMatrix_mul`, `Combinatorics.AlmostRiordanArray.mul_d_of_constantCoeff_eq_one`, `Combinatorics.AlmostRiordanArray.unitFirstSubgroup`, `Combinatorics.AlmostRiordanArray.normalizedSubgroup`, `Combinatorics.AlmostRiordanArray.mem_normalizedSubgroup_iff`, `Combinatorics.AlmostRiordanArray.ofQuasiRiordanHom`, `Combinatorics.AlmostRiordanArray.ofQuasiRiordanHom_d`, `Combinatorics.AlmostRiordanArray.ofQuasiRiordanHom_g`, `Combinatorics.AlmostRiordanArray.ofQuasiRiordanHom_f`, `Combinatorics.AlmostRiordanArray.quasiRiordanSubgroup`, `Combinatorics.AlmostRiordanArray.quasiRiordanSubgroup_normal`.
- **`(A, Z, W)`-sequence characterization and production matrices (`Combinatorics`)**: `Combinatorics.almostRiordanMatrix_ltMul_productionMatrix_eq_shiftRow`, `Combinatorics.leadPrincipal_almostRiordanMatrix_mul_productionMatrix_eq_shiftRow`, `Combinatorics.AlmostRiordanArray.aSeries`, `Combinatorics.AlmostRiordanArray.zSeries`, `Combinatorics.AlmostRiordanArray.wSeries`, `Combinatorics.AlmostRiordanArray.aSeq`, `Combinatorics.AlmostRiordanArray.zSeq`, `Combinatorics.AlmostRiordanArray.wSeq`, `Combinatorics.AlmostRiordanArray.toMatrix_ltMul_productionMatrix`, `Combinatorics.AlmostRiordanArray.pascal_almost_witness`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Barry & Pantelidis 2020](https://doi.org/10.1007/s10801-020-00993-w), *On pseudo-involutions, involutions and quasi-involutions in the group of almost Riordan arrays*; [Alp & Kocer 2023](https://doi.org/10.1016/j.laa.2023.01.012), *Sequence characterization of almost-Riordan arrays*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*


### Riordan Arrays and the Riordan Group

`PaperLib.Combinatorics.Riordan.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/Basic.lean) · 94 public theorems · 13 definitions · 1,131 lines

This module develops the algebraic theory of infinite lower-triangular matrices over semirings, the formal power-series shift operator, proper Riordan arrays `(g, f)` over arbitrary commutative rings, the Fundamental Theorem of Riordan Arrays (FTRA), the Riordan group structure, and canonical combinatorial examples including Pascal's triangle, Raney $m$-Fuss–Catalan arrays, and the Catalan triangle.

**Main declarations**

- **Infinite lower-triangular matrices (`Matrix`)**: `Matrix.ltMul`, `Matrix.ltMulVec`, `Matrix.leadPrincipal`, `Matrix.IsLowerTriangular.ltMul`, `Matrix.IsLowerTriangular.ltMul_assoc`, `Matrix.IsLowerTriangular.one_ltMul`, `Matrix.IsLowerTriangular.ltMul_one`, `Matrix.IsLowerTriangular.ltMulVec_one`, `Matrix.IsLowerTriangular.ltMulVec_ltMul`, `Matrix.IsLowerTriangular.leadPrincipal_ltMul`, `Matrix.leadPrincipal_one`, `Matrix.IsLowerTriangular.leadPrincipal_isLowerTriangular`.
- **Power series shift (`PowerSeries`)**: `PowerSeries.shift`, `PowerSeries.coeff_shift`, `PowerSeries.X_mul_shift_add_C`, `PowerSeries.X_mul_shift_of_constantCoeff_zero`, `PowerSeries.shift_X_mul`, `PowerSeries.shift_mul_of_constantCoeff_zero`, `PowerSeries.isUnit_shift_iff`, `PowerSeries.map_shift`.
- **Riordan arrays and the Riordan group (`Combinatorics`)**: `Combinatorics.RiordanArray`, `Combinatorics.RiordanArray.IsNormalized`, `Combinatorics.RiordanArray.hasSubst_f`, `Combinatorics.RiordanArray.isUnit_g`, `Combinatorics.RiordanArray.isUnit_shift_f`, `Combinatorics.RiordanArray.entry`, `Combinatorics.RiordanArray.toMatrix`, `Combinatorics.RiordanArray.leadPrincipal`, `Combinatorics.RiordanArray.toMatrix_injective`, `Combinatorics.RiordanArray.ltMulVec_toMatrix`, `Combinatorics.RiordanArray.mk_ltMulVec_toMatrix`, `Combinatorics.RiordanArray.instGroup`, `Combinatorics.RiordanArray.toMatrix_one`, `Combinatorics.RiordanArray.toMatrix_mul`, `Combinatorics.RiordanArray.inv_f`, `Combinatorics.RiordanArray.inv_g`, `Combinatorics.RiordanArray.toMatrix_mul_inv`, `Combinatorics.RiordanArray.toMatrix_inv_mul`, `Combinatorics.RiordanArray.isNormalized_one`, `Combinatorics.RiordanArray.IsNormalized.mul`, `Combinatorics.RiordanArray.IsNormalized.inv`.
- **Canonical examples and witnesses (`Combinatorics`)**: `Combinatorics.invOneSubX`, `Combinatorics.RiordanArray.pascal`, `Combinatorics.RiordanArray.pascal_entry`, `Combinatorics.RiordanArray.inv_pascal_g`, `Combinatorics.RiordanArray.inv_pascal_f`, `Combinatorics.RiordanArray.inv_pascal_entry`, `Combinatorics.RiordanArray.fussCatalan`, `Combinatorics.RiordanArray.fussCatalan_entry`, `Combinatorics.RiordanArray.catalan`, `Combinatorics.RiordanArray.pascal_int_four_two`, `Combinatorics.RiordanArray.exists_mul_ne_mul_int`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*; [Sprugnoli 1994](https://doi.org/10.1016/0012-365x(92)00570-h), *Riordan arrays and combinatorial sums*; [Rogers 1978](https://doi.org/10.1016/0012-365x(78)90063-8), *Pascal triangles, Catalan numbers and renewal arrays*


### Exponential Riordan Arrays and Modified Bessel Generating Series

`PaperLib.Combinatorics.Riordan.Exponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/Exponential.lean) · 68 public theorems · 10 definitions · 734 lines

Theory of **exponential Riordan arrays** `[g, f]` over commutative `ℚ`-algebras, the Exponential Fundamental Theorem of Riordan Arrays (FTRA), the exponential Riordan group `ExpRiordanArray R`, Pascal's exponential array `[exp R, X]`, the modified Bessel exponential Riordan arrays `I₀` and `I₁ / x`, concrete `ℚ`-witnesses, and the `HasSum` bridge to `Complex.besselI`.

**Public declarations** (extracted from source; the module docstring lists none)

`expRiordanEntry`, `expRiordanEntry_def`, `expRiordanEntry_eq_zero_of_lt`, `expRiordanEntry_diag`, `expRiordanEntry_zero_right`, `expRiordanEntry_exp_X`, `sum_expRiordanEntry_mul_coeff`, `sum_expRiordanEntry_mul`, `besselI0EvenSeries`, `besselI0EvenSeries_def`, `coeff_besselI0EvenSeries`, `coeff_besselI0EvenSeries_two_mul`, `coeff_besselI0EvenSeries_odd`, `constantCoeff_besselI0EvenSeries`, `isUnit_constantCoeff_besselI0EvenSeries`, `besselI1DivEvenSeries`, `besselI1DivEvenSeries_def`, `coeff_besselI1DivEvenSeries`, `coeff_besselI1DivEvenSeries_two_mul`, `coeff_besselI1DivEvenSeries_odd`, `constantCoeff_besselI1DivEvenSeries`, `isUnit_constantCoeff_besselI1DivEvenSeries`, `expRiordanEntry_besselI0EvenSeries_smul_X`, `expRiordanEntry_besselI1DivEvenSeries_smul_X`, `ExpRiordanArray`, `hasSubst_f`, `isUnit_g`, `isUnit_shift_f`, `entry`, `entry_def`, `entry_eq_expRiordanEntry`, `entry_eq_zero_of_lt`, `entry_diag`, `entry_zero_col`, `isUnit_entry_diag`, `toMatrix`, `toMatrix_def`, `toMatrix_apply`, `isLowerTriangular_toMatrix`, `toMatrix_injective` …

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Wilf 1990](https://doi.org/10.1016/c2013-0-11714-x), *Generatingfunctionology*; [Wang & Wang 2008](https://doi.org/10.1016/j.disc.2007.12.037), *Generalized Riordan arrays*; [Deutsch, Ferrari & Rinaldi 2009](https://doi.org/10.1007/s00026-009-0013-1), *Production Matrices and Riordan Arrays*; [He, Hsu & Shiue 2007](https://doi.org/10.1016/j.dam.2007.04.006), *The Sheffer group and the Riordan group*


### Exponential Riordan Production Matrices and Exponential AZ Matrices

`PaperLib.Combinatorics.Riordan.ExponentialProduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/ExponentialProduction.lean) · 34 public theorems · 6 definitions · 1,021 lines

Flags: 1 formalization caveat

General exponential Riordan matrices `PowerSeries.expRiordanMatrix F G` over commutative `ℚ`-algebras (without unit restrictions on `F(0)` or `[X¹] G`), the Exponential Fundamental Theorem of Riordan Arrays (FTERA), general composition of exponential Riordan arrays, the binomial row-generating formula, exponential AZ matrices `Matrix.expAZMatrix a z` over arbitrary commutative rings, formal ODE existence and uniqueness, the production-matrix characterization of exponential Riordan arrays, and binomial conjugation of exponential AZ matrices.

**Main declarations**

- General exponential Riordan matrices: `PowerSeries.expRiordanMatrix`, `PowerSeries.expRiordanMatrix_weightedBinomial`, `PowerSeries.expRiordanMatrix_finMulVec_apply`, `PowerSeries.expRiordanMatrix_finMulVec_egf`, `PowerSeries.expRiordanMatrix_finMul`, `PowerSeries.expRiordanMatrix_finMul_weightedBinomial`.
- Exponential AZ matrices: `Matrix.expAZMatrix`, `Matrix.isLowerHessenbergInf_expAZMatrix`, `Matrix.expAZMatrix_add`, `Matrix.map_expAZMatrix`, `Matrix.expAZMatrix_eq_diag_toeplitz`, `PowerSeries.expAZSeries`.
- Formal ODEs and production-matrix characterization: `PowerSeries.existsUnique_deriv_eq_subst`, `PowerSeries.existsUnique_deriv_eq_mul`, `PowerSeries.existsUnique_deriv_eq_mul_subst`, `PowerSeries.shiftUp_finMul_expRiordanMatrix_iff`, `PowerSeries.deriv_eq_subst_iff_eq_subst_substInvOfIsUnit`, `PowerSeries.expRiordanMatrix_prodMatrix_eq_expAZ_iff`, `PowerSeries.isExpRiordan_iff_prodMatrix_eq_expAZ`.
- Binomial conjugation of exponential AZ matrices: `Matrix.weightedBinomial_neg_finMul_expAZMatrix_finMul`, `Matrix.ltInv_weightedBinomial_finMul_expAZMatrix_finMul`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Wilf 1990](https://doi.org/10.1016/c2013-0-11714-x), *Generatingfunctionology*; [Deutsch, Ferrari & Rinaldi 2009](https://doi.org/10.1007/s00026-009-0013-1), *Production Matrices and Riordan Arrays*; [Deutsch, Ferrari & Rinaldi 2004](https://doi.org/10.1016/j.aam.2004.05.002), *Production matrices*; [He 2014](https://doi.org/10.1016/j.laa.2014.09.008), *Matrix characterizations of Riordan arrays*


### Infinite Lower-Triangular Matrix Rings

`PaperLib.Combinatorics.Riordan.LowerTriangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/LowerTriangular.lean) · 143 public theorems · 27 definitions · 1,144 lines

Flags: 2 formalization caveats

Infinite lower-triangular `ℕ × ℕ` matrices, their ring and algebra structures, diagonal and scalar subrings, principal `n × n` truncations and Banachiewicz–Bolt block formulas, unit and zero-divisor characterizations, power/diagonal scaling transforms, Toeplitz and binomial-Toeplitz subalgebras, checkerboard even-index submatrices, and bivariate formal power series generating functions.

**Main declarations**

- `Combinatorics.LowerTriangularMatrix`, `of`, `ext_of_le`, `instSemiring`, `instRing`, `instAlgebra`, `mapRingHom`, `exists_mul_ne_comm`: ring, algebra, and functoriality structures.
- `diag`, `diagRingHom`, `IsDiag`, `diagSubring`, `scalar`, `scalarRingHom`: diagonal and scalar subrings and left/right diagonal scaling rules.
- `principal`, `principalRingHom`, `principalRow`, `principalCorner`, `principal_succ_submatrix_finSumFinEquiv`, `principalRow_mul`, `fromBlocks_principal_inv`: principal `n × n` truncations and `2 × 2` Banachiewicz–Bolt block identities.
- `isUnit_iff_forall_diag_isUnit`, `isUnit_iff_forall_diag_ne_zero`, `instInv`, `principalRow_inv`, `IsUnitriangular`, `unitriangularSubgroup`, `eq_zero_of_mul_eq_zero_left`, `eq_zero_of_mul_eq_zero_right`, `exists_topLeft_ne_zero_mul_eq_zero`, `scalePow`, `conjDiag`: units, block inversion, unitriangularity, zero divisors, and scaling/conjugation transforms.
- `toeplitz`, `toeplitzPowerSeriesRingHom`, `toeplitzInvSeq`, `binomToeplitz`, `IsEvenSupported`, `evenSubmatrix`, `columnGF`, `bivariateGF`: Toeplitz, binomial-Toeplitz, checkerboard, and bivariate formal power series interfaces.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*; [He 2014](https://doi.org/10.1016/j.laa.2014.09.008), *Matrix characterizations of Riordan arrays*; [Sprugnoli 1994](https://doi.org/10.1016/0012-365x(92)00570-h), *Riordan arrays and combinatorial sums*


### Multiple, Double, and Triple Riordan Arrays

`PaperLib.Combinatorics.Riordan.MultipleArray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/MultipleArray.lean) · 76 public theorems · 15 definitions · 837 lines

Flags: 1 formalization caveat

This module develops $k$-multiple Riordan arrays `(g; f₀, ..., f_{k-1})` over a commutative ring `R` (`k ≥ 1`), specializing to double (`k = 2`) and triple (`k = 3`) arrays under standard Lean axioms.

**Main declarations**

- Carriers: `Combinatorics.MultipleRiordanArray`, `DoubleRiordanArray`, `TripleRiordanArray`, `DoubleRiordanArray.{mk₂, ext₂, isEven_g, isOdd_f}`, `TripleRiordanArray.{mk₃, ext₃}`.
- Contractions, products, and matrices: `MultipleRiordanArray.{contractG, contractF, prodF, contractProdF, prefixProdF, colGen, entry, toMatrix, leadPrincipal, isLowerTriangular_toMatrix, entry_diag, isUnit_entry_diag, toMatrix_injective}`.
- FTMRA & FTDRA: `MultipleRiordanArray.{ltMulVec_toMatrix_of_isModSupported, ltMulVec_toMatrix, ltMulVec_toMatrix_of_isSupportedOnDvd, exists_root_prodF}`, `DoubleRiordanArray.{ltMulVec_toMatrix_even, h_mul_mk_ltMulVec_toMatrix_odd, sqrtRatio, sqrtRatio_sq_mul, mk_ltMulVec_toMatrix_odd_of_isUnit_coeff_one}`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Davenport, Shapiro & Woodson 2012](https://doi.org/10.37236/2034), *The Double Riordan Group*; [He 2018](https://doi.org/10.1016/j.laa.2018.03.029), *Sequence characterizations of double Riordan arrays and their compressions*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*


### The Multiple Riordan Group and Its Subgroups

`PaperLib.Combinatorics.Riordan.MultipleGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/MultipleGroup.lean) · 59 public theorems · 8 definitions · 950 lines

This module equips `Combinatorics.MultipleRiordanArray R k` over any commutative ring `R` (`k ≥ 1`) with its root-free group structure under standard Lean axioms, relates group operations to `Matrix.ltMul` and leading principal submatrices, establishes the formal $k$-th root product and inverse formulas, constructs `MultipleRiordanArray R 1 ≃* RiordanArray R` and `RiordanArray.checkerboardSubgroup R →* DoubleRiordanArray R`, defines the normal Appell subgroup `DoubleRiordanArray.appellSubgroup R`, and provides non-commutativity, inverse, and separation witnesses over `ℤ`.

**Main declarations**

- **Identity, multiplication, inverse, and group structure**: `Combinatorics.MultipleRiordanArray.instOne`, `Combinatorics.MultipleRiordanArray.instMul`, `Combinatorics.MultipleRiordanArray.invContractProdF`, `Combinatorics.MultipleRiordanArray.invG`, `Combinatorics.MultipleRiordanArray.invF`, `Combinatorics.MultipleRiordanArray.instInv`, `Combinatorics.MultipleRiordanArray.instGroup`, `Combinatorics.MultipleRiordanArray.toMatrix_one`, `Combinatorics.MultipleRiordanArray.toMatrix_mul`, `Combinatorics.MultipleRiordanArray.toMatrix_mul_inv`, `Combinatorics.MultipleRiordanArray.toMatrix_inv_mul`, `Combinatorics.MultipleRiordanArray.leadPrincipalHom`.
- **Formal $k$-th root group formulas**: `Combinatorics.MultipleRiordanArray.mul_g_of_pow_eq`, `Combinatorics.MultipleRiordanArray.h_mul_mul_f_of_pow_eq`, `Combinatorics.MultipleRiordanArray.mul_f_of_pow_eq_of_isUnit`, `Combinatorics.MultipleRiordanArray.inv_g_of_pow_eq`, `Combinatorics.MultipleRiordanArray.inv_f_mul_subst_of_pow_eq`.
- **Isomorphisms, embeddings, and Appell subgroup**: `Combinatorics.MultipleRiordanArray.oneEquivRiordan`, `Combinatorics.MultipleRiordanArray.checkerboardEmb`, `Combinatorics.MultipleRiordanArray.checkerboardEmb_injective`, `Combinatorics.DoubleRiordanArray.appellSubgroup`, `Combinatorics.DoubleRiordanArray.appellSubgroup_normal`.
- **Witnesses over `ℤ`**: `Combinatorics.exists_doubleRiordan_mul_ne_mul_int`, `Combinatorics.doubleRiordan_inv_witness_int`, `Combinatorics.doubleRiordan_not_in_checkerboard_int`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Davenport, Shapiro & Woodson 2012](https://doi.org/10.37236/2034), *The Double Riordan Group*; [He 2018](https://doi.org/10.1016/j.laa.2018.03.029), *Sequence characterizations of double Riordan arrays and their compressions*; [Jean-Louis & Nkwanta 2012](https://doi.org/10.1016/j.laa.2012.10.027), *Some algebraic structure of the Riordan group*


### Infinite Finitely-Supported Matrix Products and Riordan Production Matrices

`PaperLib.Combinatorics.Riordan.Production` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/Production.lean) · 50 public theorems · 6 definitions · 684 lines

This module develops general infinite matrix multiplication `Matrix.finsumMul` via finitely supported sums, mixed row/column-finite triple-product associativity, compatibility with `n × n` leading principal submatrices and first-row deletion on `ℕ × ℕ` matrices, symmetry of powers in the canonical row-finite matrix ring `Matrix.RowFinite I R` (imported from `PaperLib.LinearAlgebra.ColFiniteMatrix.LowerToeplitz`), and the production (Stieltjes) matrix `Combinatorics.RiordanArray.productionMatrix` of a proper Riordan array over a commutative ring `R`.

**Main declarations**

- **Infinite matrix multiplication and submatrix compatibility (`Matrix`)**: `Matrix.finsumMul`, `Matrix.finsumMul_def`, `Matrix.finsumMul_apply`, `Matrix.finsumMul_apply_eq_sum_finset_left`, `Matrix.finsumMul_apply_eq_sum_finset_right`, `Matrix.one_finsumMul`, `Matrix.finsumMul_one`, `Matrix.transpose_finsumMul`, `Matrix.finsumMul_assoc_of_isRowFinite_isColFinite`, `Matrix.IsRowFinite.finsumMul`, `Matrix.IsLowerTriangular.isRowFinite`, `Matrix.IsLowerTriangular.transpose_isColFinite`, `Matrix.IsLowerTriangular.finsumMul_eq_ltMul`, `Matrix.leadPrincipalSubmatrix`, `Matrix.leadPrincipalSubmatrix_def`, `Matrix.leadPrincipalSubmatrix_apply`, `Matrix.leadPrincipalSubmatrix_one`, `Matrix.leadPrincipalSubmatrix_transpose`, `Matrix.leadPrincipalSubmatrix_succ_eq_leadPrincipal`, `Matrix.IsLowerTriangular.leadPrincipalSubmatrix_finsumMul`, `Matrix.IsLowerTriangular.finsumMul_transpose_leadPrincipalSubmatrix`, `Matrix.IsLowerTriangular.leadPrincipalSubmatrix_finsumMul_transpose`, `Matrix.IsLowerTriangular.det_leadPrincipalSubmatrix`, `Matrix.deleteFirstRow`, `Matrix.deleteFirstRow_def`, `Matrix.deleteFirstRow_apply`, `Matrix.IsRowFinite.deleteFirstRow`, `Matrix.deleteFirstRow_finsumMul`.
- **Row-finite matrix product and symmetry bridge (`Matrix.RowFinite`)**: `Matrix.RowFinite.val_one`, `Matrix.RowFinite.val_mul`, `Matrix.RowFinite.val_pow_transpose_eq_self`.
- **Riordan row-finite embedding and production matrices (`Combinatorics.RiordanArray`)**: `Combinatorics.RiordanArray.toRowFinite`, `Combinatorics.RiordanArray.toRowFinite_def`, `Combinatorics.RiordanArray.toRowFinite_val`, `Combinatorics.RiordanArray.toRowFinite_val_apply`, `Combinatorics.RiordanArray.toRowFinite_one`, `Combinatorics.RiordanArray.toRowFinite_mul`, `Combinatorics.RiordanArray.toRowFinite_mul_inv`, `Combinatorics.RiordanArray.toRowFinite_inv_mul`, `Combinatorics.RiordanArray.productionMatrix`, `Combinatorics.RiordanArray.productionMatrix_def`, `Combinatorics.RiordanArray.toRowFinite_mul_productionMatrix`, `Combinatorics.RiordanArray.toMatrix_finsumMul_productionMatrix`, `Combinatorics.RiordanArray.toMatrix_ltMul_productionMatrix`, `Combinatorics.RiordanArray.eq_productionMatrix_of_toMatrix_finsumMul_eq`, `Combinatorics.RiordanArray.productionMatrix_val_apply_zero`, `Combinatorics.RiordanArray.productionMatrix_val_apply_succ`, `Combinatorics.RiordanArray.toRowFinite_mul_productionMatrix_pow_val_apply`, `Combinatorics.RiordanArray.entry_eq_constantCoeff_mul_productionMatrix_pow`, `Combinatorics.RiordanArray.entry_eq_productionMatrix_pow`, `Combinatorics.RiordanArray.productionMatrix_mul`, `Combinatorics.RiordanArray.productionMatrix_mul_pow`, `Combinatorics.RiordanArray.productionMatrix_pascal_val_apply`, `Combinatorics.RiordanArray.productionMatrix_catalan_val_apply`, `Combinatorics.RiordanArray.productionMatrix_catalan_int_two_zero_ne_zero_two`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Wilf 1990](https://doi.org/10.1016/c2013-0-11714-x), *Generatingfunctionology*; [Deutsch, Ferrari & Rinaldi 2004](https://doi.org/10.1016/j.aam.2004.05.002), *Production matrices*; [Deutsch, Ferrari & Rinaldi 2009](https://doi.org/10.1007/s00026-009-0013-1), *Production Matrices and Riordan Arrays*; [Merlini, Rogers, Sprugnoli & Verri 1997](https://doi.org/10.4153/cjm-1997-015-x), *On Some Alternative Characterizations of Riordan Arrays*


### Quasi-Riordan Arrays and Production Matrices

`PaperLib.Combinatorics.Riordan.QuasiRiordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/QuasiRiordan.lean) · 103 public theorems · 17 definitions · 1,198 lines

Flags: 1 formalization caveat

This module develops the algebraic theory of quasi-Riordan matrices `[g, f]` and proper quasi-Riordan arrays over commutative rings, their recursive block factorization of proper Riordan arrays, their upper-Hessenberg production matrices and row-shift characterizations, and the rational generating-series solution associated with two-term production sequences. All results are proved under standard Lean axioms.

**Main declarations**

- **Quasi-Riordan matrices (`Combinatorics`)**: `Combinatorics.quasiRiordanMatrix`, `Combinatorics.quasiRiordanMatrix_def`, `Combinatorics.quasiRiordanMatrix_apply_zero`, `Combinatorics.quasiRiordanMatrix_apply_succ`, `Combinatorics.quasiRiordanMatrix_eq_zero_of_lt`, `Combinatorics.isLowerTriangular_quasiRiordanMatrix`, `Combinatorics.quasiRiordanMatrix_zero_zero`, `Combinatorics.quasiRiordanMatrix_zero_succ`, `Combinatorics.quasiRiordanMatrix_succ_zero`, `Combinatorics.quasiRiordanMatrix_succ_diag`, `Combinatorics.quasiRiordanMatrix_succ_succ`, `Combinatorics.quasiRiordanMatrix_succ_succ_appellOf`, `Combinatorics.quasiRiordanMatrix_self_X_mul`.
- **Proper quasi-Riordan arrays (`Combinatorics`)**: `Combinatorics.QuasiRiordanArray`, `Combinatorics.QuasiRiordanArray.IsNormalized`, `Combinatorics.QuasiRiordanArray.toMatrix`, `Combinatorics.QuasiRiordanArray.leadPrincipal`, `Combinatorics.QuasiRiordanArray.toRiordanArray`, `Combinatorics.QuasiRiordanArray.ofRiordanArray`, `Combinatorics.QuasiRiordanArray.toMatrix_injective`.
- **Block direct-sum matrices and Riordan factorization (`Combinatorics`)**: `Combinatorics.blockOneMatrix`, `Combinatorics.finBlockOneMatrix`, `Combinatorics.leadPrincipal_blockOneMatrix_succ`, `Combinatorics.RiordanArray.toMatrix_eq_quasiRiordanMatrix_ltMul_blockOne`, `Combinatorics.RiordanArray.leadPrincipal_succ_eq_quasiRiordan_mul_finBlockOne`.
- **Quasi-Riordan production matrices and rational generating series (`Combinatorics`)**: `Combinatorics.quasiRiordanProductionMatrix`, `Combinatorics.shiftRowMatrix`, `Combinatorics.quasiRiordanMatrix_ltMul_productionMatrix_eq_shiftRow_iff`, `Combinatorics.quasiRiordanMatrix_ltMul_productionMatrix_eq_shiftRow`, `Combinatorics.leadPrincipal_quasiRiordanMatrix_mul_productionMatrix_eq_shiftRow`, `Combinatorics.twoTermSeq`, `Combinatorics.twoTermQuasiDenom`, `Combinatorics.twoTermQuasiDenomInv`, `Combinatorics.twoTermQuasiG`, `Combinatorics.twoTermQuasiF`, `Combinatorics.twoTermQuasiRiordanArray`, `Combinatorics.quasiRiordanMatrix_twoTermQuasi_ltMul_productionMatrix`, `Combinatorics.leadPrincipal_quasiRiordanMatrix_twoTermQuasi_mul_productionMatrix`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [He 2014](https://doi.org/10.1016/j.laa.2014.09.008), *Matrix characterizations of Riordan arrays*; [Barry & Pantelidis 2020](https://doi.org/10.1007/s10801-020-00993-w), *On pseudo-involutions, involutions and quasi-involutions in the group of almost Riordan arrays*; [Deutsch, Ferrari & Rinaldi 2009](https://doi.org/10.1007/s00026-009-0013-1), *Production Matrices and Riordan Arrays*


### A-Sequence and Z-Sequence Characterizations of Riordan Arrays

`PaperLib.Combinatorics.Riordan.Sequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/Sequence.lean) · 52 public theorems · 4 definitions · 734 lines

This module develops the $A$-sequence and $Z$-sequence theory of proper Riordan arrays over arbitrary commutative rings, including the Second Fundamental Theorem of Riordan Matrices (SFTRA), horizontal recurrence characterizations and unique reconstruction theorems, and concrete specializations to Pascal's triangle, the Catalan triangle, and Raney $m$-Fuss–Catalan arrays.

**Main declarations**

- **The $A$-sequence and SFTRA**: `Combinatorics.RiordanArray.aSeries`, `Combinatorics.RiordanArray.aSeq`, `Combinatorics.RiordanArray.aSeries_def`, `Combinatorics.RiordanArray.aSeq_def`, `Combinatorics.RiordanArray.coeff_aSeries`, `Combinatorics.RiordanArray.constantCoeff_aSeries`, `Combinatorics.RiordanArray.isUnit_constantCoeff_aSeries`, `Combinatorics.RiordanArray.f_eq_X_mul_subst_aSeries`, `Combinatorics.RiordanArray.inv_f_mul_aSeries_eq_X`, `Combinatorics.RiordanArray.f_eq_lagrangeSeries_aSeries`, `Combinatorics.RiordanArray.eq_aSeries_of_f_eq_X_mul_subst`, `Combinatorics.RiordanArray.entry_succ_succ_eq_sum_aSeq`, `Combinatorics.RiordanArray.existsUnique_riordanArray_of_aSeq_recurrence`.
- **The $Z$-sequence and joint $(A, Z)$-characterization**: `Combinatorics.RiordanArray.zSeries`, `Combinatorics.RiordanArray.zSeq`, `Combinatorics.RiordanArray.zSeries_def`, `Combinatorics.RiordanArray.zSeq_def`, `Combinatorics.RiordanArray.coeff_zSeries`, `Combinatorics.RiordanArray.g_mul_one_sub_X_mul_subst_zSeries`, `Combinatorics.RiordanArray.one_sub_X_mul_subst_zSeries_mul_g`, `Combinatorics.RiordanArray.zSeries_eq_shift_mul_inv`, `Combinatorics.RiordanArray.entry_succ_zero_eq_sum_zSeq`, `Combinatorics.RiordanArray.existsUnique_normalized_of_aSeq_zSeq`, `Combinatorics.RiordanArray.existsUnique_normalized_of_aSeq_zSeq_recurrence`.
- **Canonical specializations and witnesses**: `Combinatorics.RiordanArray.aSeries_pascal`, `Combinatorics.RiordanArray.aSeq_pascal`, `Combinatorics.RiordanArray.zSeries_pascal`, `Combinatorics.RiordanArray.zSeq_pascal`, `Combinatorics.RiordanArray.aSeries_fussCatalan`, `Combinatorics.RiordanArray.zSeries_fussCatalan`, `Combinatorics.RiordanArray.aSeries_catalan`, `Combinatorics.RiordanArray.aSeq_catalan`, `Combinatorics.RiordanArray.zSeries_catalan`, `Combinatorics.RiordanArray.zSeq_catalan`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Merlini, Rogers, Sprugnoli & Verri 1997](https://doi.org/10.4153/cjm-1997-015-x), *On Some Alternative Characterizations of Riordan Arrays*; [He & Sprugnoli 2008](https://doi.org/10.1016/j.disc.2008.11.021), *Sequence characterization of Riordan arrays*; [Rogers 1978](https://doi.org/10.1016/0012-365x(78)90063-8), *Pascal triangles, Catalan numbers and renewal arrays*


### Exponential Riordan Arrays, Sheffer Sequences, and Roman's Monomiality Principle

`PaperLib.Combinatorics.Riordan.Sheffer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/Sheffer.lean) · 45 public theorems · 7 definitions · 852 lines

This module bridges proper exponential Riordan arrays `Combinatorics.ExpRiordanArray` (`PaperLib.Combinatorics.Riordan.Exponential`) with ordinary Riordan arrays `Combinatorics.RiordanArray` (`PaperLib.Combinatorics.Riordan.Basic`) and formal umbral calculus (`PaperLib.Combinatorics.Enumerative.UmbralCalculus.Sheffer`), establishing:

- the bridge `toRiordanArray` and entry proportionality $(n! / k!)$,
- matrix multiplication and inverse orthogonality on `Combinatorics.ExpRiordanArray`,
- row polynomials `rowPoly`, bivariate exponential generating series `egfSeries`, and the Fundamental Theorem in `PowerSeries.egf` form,
- exact identification of `(D⁻¹).rowPoly` and `(D⁻¹).egfSeries` with `PaperLib.Polynomial.shefferSeq` / `PaperLib.Polynomial.shefferGen` / `PaperLib.Polynomial.IsShefferSequence`,
- Roman's monomiality raising operator `shefferRaisingOp`, Weyl commutation `[P, M] = 1` with lowering `PaperLib.PowerSeries.umbralOp D.f`, umbral orthogonality, and `egf_pow_shefferRaisingOp_one`,
- concrete realizations by Touchard--Stirling (`touchard`) and probabilists' Hermite (`hermitePair`) arrays, including sharpness of $P = f(D)$ versus $g(D)$.

**Public declarations** (extracted from source; the module docstring lists none)

`umbralOp_mul_mulLeft_X_sub`, `umbralAct_apply_one`, `coeff_zero_umbralAct_X_pow`, `toRiordanArray`, `toRiordanArray_g`, `toRiordanArray_f`, `entry_eq_mul_riordanArray_entry`, `isDeltaSeries_f`, `subst_inv_f`, `inv_f_subst`, `subst_mul_inv_g`, `inv_g_eq_ring_inverse`, `entry_one`, `entry_mul`, `entry_mul_eq_sum_Icc`, `sum_entry_mul_inv_entry`, `sum_inv_entry_mul_entry`, `rowPoly`, `rowPoly_def`, `coeff_rowPoly`, `rowPoly_zero`, `natDegree_rowPoly`, `egfSeries`, `egfSeries_def`, `egf_rowPoly`, `egf_mulVec`, `inv_egfSeries_eq_shefferGen`, `inv_rowPoly_eq_shefferSeq`, `isShefferSequence_inv_rowPoly`, `umbralAct_f_inv_rowPoly`, `coeff_zero_umbralAct_inv_rowPoly`, `egf_coeff_zero_umbralAct_inv_rowPoly`, `shefferRaisingOp`, `shefferRaisingOp_def`, `umbralOp_f_mul_shefferRaisingOp_sub`, `shefferRaisingOp_inv_rowPoly`, `pow_shefferRaisingOp_one`, `egf_pow_shefferRaisingOp_one`, `touchard`, `touchard_g` …

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Wilf 1990](https://doi.org/10.1016/c2013-0-11714-x), *Generatingfunctionology*; [He, Hsu & Shiue 2007](https://doi.org/10.1016/j.dam.2007.04.006), *The Sheffer group and the Riordan group*; [Roman 1978](https://doi.org/10.1007/978-0-387-72831-5_19), *The Umbral Calculus*; [Rota & Taylor 1994](https://doi.org/10.1137/s0036141093245616), *The Classical Umbral Calculus*


### Classical Subgroups and Semidirect Decomposition of the Riordan Group

`PaperLib.Combinatorics.Riordan.Subgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/Subgroups.lean) · 96 public theorems · 19 definitions · 1,223 lines

This module develops the six classical subgroups of the Riordan group `Combinatorics.RiordanArray R` over an arbitrary commutative ring `R`, together with the internal and external semidirect product decomposition `RiordanArray R ≃* Appell ⋊ Lagrange`, division-free subgroup closure proofs via the power-series chain rule and parity calculus, and explicit non-vacuity and separation witnesses over `ℤ`.

**Main declarations**

- **Power-series parity and derivative helpers**: `PowerSeries.IsOdd.pow_of_even`, `PowerSeries.IsOdd.pow_of_odd`, `PowerSeries.IsEven.subst_isOdd`, `PowerSeries.IsOdd.subst_isOdd`, `PowerSeries.IsOdd.substInvOfIsUnit`, `PowerSeries.IsEven.invOfUnit`, `Combinatorics.derivative_invOneSubX`, `Combinatorics.derivative_X_mul_invOneSubX`.
- **Appell and Lagrange subgroups**: `Combinatorics.RiordanArray.appellSubgroup`, `Combinatorics.RiordanArray.appellSubgroup_normal`, `Combinatorics.RiordanArray.appellOf`, `Combinatorics.RiordanArray.appellOf_mul`, `Combinatorics.RiordanArray.appellEquiv`, `Combinatorics.RiordanArray.lagrangeSubgroup`, `Combinatorics.RiordanArray.lagrangeOf`, `Combinatorics.RiordanArray.lagrangeOf_mul`.
- **Semidirect product decomposition**: `Combinatorics.RiordanArray.appellPart`, `Combinatorics.RiordanArray.lagrangePart`, `Combinatorics.RiordanArray.lagrangePartHom`, `Combinatorics.RiordanArray.eq_appellPart_mul_lagrangePart`, `Combinatorics.RiordanArray.appellSubgroup_inf_lagrangeSubgroup`, `Combinatorics.RiordanArray.appellSubgroup_sup_lagrangeSubgroup`, `Combinatorics.RiordanArray.appellSubgroup_isComplement'`, `Combinatorics.RiordanArray.lagrangeConjAct`, `Combinatorics.RiordanArray.lagrangeConjAct_g`, `Combinatorics.RiordanArray.appellSemidirectEquiv`, `Combinatorics.RiordanArray.quotientAppellMulEquiv`.
- **$k$-Bell, hitting-time, derivative, and checkerboard subgroups**: `Combinatorics.RiordanArray.kBellSubgroup`, `Combinatorics.RiordanArray.kBellOf`, `Combinatorics.RiordanArray.kBellSubgroup_zero`, `Combinatorics.RiordanArray.bellSubgroup`, `Combinatorics.RiordanArray.hittingTimeSubgroup`, `Combinatorics.RiordanArray.derivativeSubgroup`, `Combinatorics.RiordanArray.derivativeOf`, `Combinatorics.RiordanArray.checkerboardSubgroup`, `Combinatorics.RiordanArray.checkerboardOf`.
- **Canonical memberships and `ℤ`-witnesses**: `Combinatorics.RiordanArray.pascal_mem_bellSubgroup`, `Combinatorics.RiordanArray.fussCatalan_mem_bellSubgroup`, `Combinatorics.RiordanArray.pascal_mem_hittingTimeSubgroup`, `Combinatorics.RiordanArray.mk_invOneSubX_sq_mem_derivativeSubgroup`, `Combinatorics.RiordanArray.not_normal_lagrangeSubgroup_int`, and separation theorems over `ℤ`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*; [Jean-Louis & Nkwanta 2012](https://doi.org/10.1016/j.laa.2012.10.027), *Some algebraic structure of the Riordan group*; [Sprugnoli 1994](https://doi.org/10.1016/0012-365x(92)00570-h), *Riordan arrays and combinatorial sums*


### Total Positivity of Riordan Arrays and Pólya Frequency Sequences

`PaperLib.Combinatorics.Riordan.TotalPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Riordan/TotalPositivity.lean) · 23 public theorems · 0 definitions · 782 lines

This module develops total nonnegativity criteria for infinite matrices via leading principal submatrices and structured row/column borderings, bridges Pólya frequency sequences of infinite order (`IsPolyaFreq`) with Appell and shifted-Appell Riordan arrays over `ℝ`, and establishes sufficient Pólya frequency conditions for total nonnegativity of Lagrange and general proper Riordan arrays, together with canonical examples and counterexamples showing sharpness.

**Main declarations**

- **Infinite-matrix and bordering total nonnegativity (`Matrix`)**: `Matrix.isTotallyNonneg_iff_forall_leadPrincipal`, `Matrix.IsTotallyNonneg.shiftRow`, `Matrix.IsTotallyNonnegRect.prependUnitRow`, `Matrix.IsTotallyNonnegRect.appendBottomCol`, `Matrix.IsTotallyNonneg.blockOne`.
- **Pólya frequency sequences and Appell / Toeplitz Riordan arrays (`Combinatorics`)**: `Combinatorics.isPolyaFreq_iff_isTotallyNonneg_lowerToeplitz`, `Combinatorics.RiordanArray.appellOf_entry`, `Combinatorics.RiordanArray.isTotallyNonneg_appellOf_iff`, `Combinatorics.RiordanArray.isTotallyNonneg_appellOf_shift_iff`.
- **Lagrange, $A$-sequence, and general Riordan total nonnegativity (`Combinatorics`)**: `Combinatorics.RiordanArray.isTotallyNonneg_of_lagrange_isPolyaFreq`, `Combinatorics.RiordanArray.isTotallyNonneg_lagrangeOf_of_isPolyaFreq`, `Combinatorics.RiordanArray.isTotallyNonneg_of_isPolyaFreq`, `Combinatorics.RiordanArray.isTotallyNonneg_of_lagrange_isPolyaFreq_aSeq`.
- **Canonical witnesses and sharpness counterexamples (`Combinatorics`)**: `Combinatorics.isPolyaFreq_const_one`, `Combinatorics.isTotallyNonneg_appellOf_invOneSubX`, `Combinatorics.RiordanArray.isTotallyNonneg_pascal`, `Combinatorics.RiordanArray.isTotallyNonneg_catalan_lagrangePart`, `Combinatorics.RiordanArray.isTotallyNonneg_catalan`, `Combinatorics.RiordanArray.not_isPolyaFreq_coeff_f_catalan_lagrangePart`, `Combinatorics.RiordanArray.exists_lagrange_isTotallyNonneg_not_isPolyaFreq_coeff_f`, `Combinatorics.not_isPolyaFreq_coeff_one_add_X_sq`.

**Sources**: [Pinkus 2009](https://doi.org/10.1017/cbo9780511691713), *Totally Positive Matrices*; [Gasca & Micchelli 1996](https://doi.org/10.1007/978-94-015-8674-0), *Total Positivity and Its Applications*; [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Chen, Liang & Wang 2014](https://doi.org/10.1016/j.ejc.2014.11.009), *Total positivity of Riordan arrays*; [Chen, Liang & Wang 2015](https://doi.org/10.1016/j.laa.2015.01.009), *Total positivity of recursive matrices*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*


