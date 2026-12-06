# Hadamard Matrix

Area `PaperLib.Combinatorics.HadamardMatrix` of DeepMind's PaperLib: 15 modules, 901 public theorems, 105 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BackCirculant` | 98 | Back-Circulant Matrices, Exchange Twist, and Circulant Gram Eigenvalues |
| `Basic` | 58 | Real Hadamard Matrices, Regularity, Bush Type, and Sylvester Construction |
| `BentSequence` | 112 | Hadamard Bent Sequences, Self-Duality, Walsh–Sylvester Bridge, and Covering Radius |
| `CrnkovicRegular` | 42 | Crnković's Regular Hadamard Matrices of Order $4p^2$ |
| `Equivalence` | 46 | Monomial Hadamard Equivalence |
| `Generalized` | 11 | Generalized Hadamard Matrices over Finite Groups |
| `GoethalsSeidel` | 103 | Goethals–Seidel Difference Families, Plug-In Arrays, and Skew-Hadamard Matrices |
| `HigherDim` | 66 | Higher-Dimensional Hadamard Arrays and Proper Layers |
| `Paley` | 53 | Paley Conference, Type I, and Type II Hadamard Matrices |
| `PlugIn` | 86 | Hadamard Plug-In Constructions: Williamson-Type and Turyn Quaternary Arrays |
| `QuadrupleProfile` | 33 | Quadruple Dot Profiles and Hadamard Equivalence Obstructions |
| `SkewEquivalence` | 56 | Skew Hadamard Equivalence and Integer Signed Permutation Matrices |
| `SupplementaryDifferenceSet` | 46 | Supplementary Difference Sets, Szekeres Hadamard Matrices, and Quartic Cyclotomy |
| `TypeII` | 51 | Type-II Matrix Equivalence, Generalized Tensor Products, and Association-Scheme Constructions |
| `WeighingMatrix` | 40 | Weighing Matrices and Skew-Hadamard Matrices |

### Back-Circulant Matrices, Exchange Twist, and Circulant Gram Eigenvalues

`PaperLib.Combinatorics.HadamardMatrix.BackCirculant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/BackCirculant.lean) · 98 public theorems · 9 definitions · 961 lines

This module develops the algebraic and spectral infrastructure for row-circulant and back-circulant matrices over `Fin n`: entrywise characterizations, symmetry and convolution closure, exchange-matrix involution and additive automorphism twists, complex Fourier roots and eigenvectors, cosine formulas for row-circulant Gram eigenvalues, and the modulo-`4` row-sum congruence for odd-order symmetric `(±1)`-circulant matrices.

**Main declarations**

- **Row-circulant predicate, back-circulant matrices, and exchange-matrix bridge**:
- `Matrix.IsRowCirculant`: predicate characterizing matrices of the form `Matrix.rowCirculant a`, with `Matrix.isRowCirculant_iff_apply_eq_zero_sub` and `Matrix.rowCirculant_row_zero_eq_self`.
- `Matrix.backCirculant` and `Matrix.IsBackCirculant`: back-circulant matrices `(i, j) ↦ v (i + j)` and their existence predicate, with `Matrix.isBackCirculant_iff_apply_eq_zero_add` and `Matrix.backCirculant_row_zero_eq_self`.
- `Matrix.exchangeMatrix_eq_backCirculant`, `Matrix.exchangeMatrix_apply_eq_ite_add_eq_neg_one`, `Matrix.exchangeMatrix_row_zero_last`, `Matrix.exchangeMatrix_row_zero_of_lt`, and `Matrix.map_exchangeMatrix`: back-circulant representation of `Matrix.exchangeMatrix`.
- **Circulant and back-circulant algebra**:
- `Matrix.eq_of_isRowCirculant_of_row_zero_eq` and `Matrix.eq_of_isBackCirculant_of_row_zero_eq`: first-row uniqueness.
- `Matrix.isSymm_rowCirculant_iff`, `Matrix.IsRowCirculant.isSymm_iff`, `Matrix.isSymm_backCirculant`, and `Matrix.IsBackCirculant.isSymm`.
- `Matrix.rowCirculant_mul_rowCirculant`, `Matrix.IsRowCirculant.mul`, `Matrix.IsRowCirculant.mul_comm`, `Matrix.rowCirculant_mul_backCirculant`, `Matrix.IsRowCirculant.mul_isBackCirculant`, `Matrix.rowCirculant_mul_backCirculant_eq_mul_transpose`, `Matrix.IsRowCirculant.mul_eq_mul_transpose_of_isBackCirculant`, `Matrix.IsRowCirculant.commute_of_isSymm_of_isBackCirculant`, and sharpness witness `Matrix.exists_isRowCirculant_not_commute_exchangeMatrix`.
- **Exchange involution and additive automorphism twist**:
- `Matrix.isBackCirculant_exchangeMatrix`, `Matrix.isSymm_exchangeMatrix`, `Matrix.exchangeMatrix_mul_transpose`, `Matrix.mul_exchangeMatrix_mul_transpose_self`, `Matrix.isBackCirculant_mul_exchangeMatrix`, and `Matrix.isSymm_mul_exchangeMatrix_of_isRowCirculant`.
- `Matrix.addAutSubmatrix` and `Matrix.zmodAddAutEquivFin`: simultaneous row-and-column reindexing by `AddAut (Fin n)` preserving row-circulant, back-circulant, symmetric, and ring structures, together with the canonical `AddAut (ZMod n) ≃+ AddAut (Fin n)` isomorphism.
- **Cosine Gram eigenvalues and odd-order row-sum congruence**:
- `Matrix.circulantAutocorr`: periodic row autocorrelation `(X * Xᵀ) 0 k`.
- `Matrix.fourierRoot` and `Matrix.fourierVec`: complex Fourier roots and common Vandermonde eigenbasis of `Fin n → ℂ` (`Matrix.linearIndependent_fourierVec`, `Matrix.span_fourierVec_eq_top`).
- `Matrix.circulantGramEigenvalue`: cosine formula for the eigenvalues of `X * Xᵀ`, with `Matrix.circulantGramEigenvalue_rowCirculant_eq_normSq`, `Matrix.rowCirculant_mul_transpose_mulVec_fourierVec`, `Matrix.circulantGramEigenvalue_rowCirculant_nonneg`, and `Matrix.circulantGramEigenvalue_rowCirculant_zero`.
- `Matrix.rowSum_rowCirculant_int_modEq_four_of_isSymm`: for odd `n`, a symmetric `(±1)` row-circulant matrix normalized by `b 0 = 1` satisfies `(∑ k, b k) ≡ n [ZMOD 4]`.

**Literature-linked results**

- *theorem, close match* — Develops row-circulant and back-circulant matrices, exchange-matrix involutions, additive automorphism twists, complex Fourier eigenbases, cosine formulas for circulant Gram eigenvalues, and odd-order row-sum congruences. (98 declarations; Goethals & Seidel 1970; Williamson 1944)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Goethals & Seidel 1970](https://doi.org/10.4153/cjm-1970-067-9), *Strongly Regular Graphs Derived from Combinatorial Designs*; [Williamson 1944](https://doi.org/10.1215/s0012-7094-44-01108-7), *Hadamard's determinant theorem and the sum of four squares*


### Real Hadamard Matrices, Regularity, Bush Type, and Sylvester Construction

`PaperLib.Combinatorics.HadamardMatrix.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/Basic.lean) · 58 public theorems · 7 definitions · 804 lines

This module develops the foundational theory of real Hadamard matrices on top of `Mathlib.LinearAlgebra.Matrix.HadamardMatrix`, `PaperLib.LinearAlgebra.Matrix.HadamardMatrix.Conjecture`, `Matrix.sylvesterMatrix`, and `BooleanFunction.walshHadamardTransform`:

1. **Real Hadamard entry and orthogonality API**: `±1` entry dichotomy (`Matrix.IsHadamard.apply_eq_one_or_neg_one_of_trivialStar`), entrywise unit-square identity (`Matrix.IsHadamard.entry_sq_eq_one`), real orthogonality $H H^{\top} = |n| I$ and $H^{\top} H = |n| I$ (`Matrix.IsHadamard.mul_transpose`, `Matrix.IsHadamard.transpose_mul`), and invertibility (`Matrix.IsHadamard.det_ne_zero_real`), complementing `PaperLib.Matrix.IsHadamard.four_dvd_card_of_real`.
2. **Normalized Hadamard matrices**: `Matrix.IsNormalizedRealHadamard` on pointed finite index types, transpose invariance, orthogonality vanishing of nonzero row/column sums, and non-regularity for order $> 1$.
3. **Regular Hadamard matrices**: `Matrix.IsRegularHadamard` with constant line sum $\sigma$, closure under negation, transposition, reindexing, and Kronecker products, the order-square identity $|n| = \sigma^2$, the all-ones eigenvector property, and the $4u^2$ / $\pm 2u$ classification (`Matrix.IsRegularHadamard.exists_sq_eq`) for order $> 2$.
4. **Bush-type Hadamard matrices**: `Matrix.IsBushTypeHadamard` of order $4u^2$, transposition, regularity with line sum $2u$, and the block-constant $2u$-eigenvector property (`Matrix.IsBushTypeHadamard.mulVec_blockConst`).
5. **Sylvester Hadamard matrices on $\mathrm{Fin}\,h \to \mathrm{ZMod}\,2$**: `Matrix.sylvesterZMod2`, symmetry, normalization, the recursive binary enumeration equivalence `Matrix.zmodTwoFunEquivFin` identifying `Matrix.sylvesterZMod2 h` with `Matrix.sylvesterMatrix h`, and the matrix-vector bridge `Matrix.sylvesterZMod2_mulVec_boolSign` to `BooleanFunction.walshHadamardTransform`.
6. **Concrete nontrivial witnesses**: the $4 \times 4$ and $16 \times 16$ regular Hadamard matrices `Matrix.hadamardFourRegular` and `Matrix.hadamardSixteenRegular`, a Bush-type witness of order $4$, and non-regularity of `Matrix.sylvesterMatrix 2`.

**Main declarations**

- `Matrix.IsHadamard.apply_eq_one_or_neg_one_of_trivialStar`, `Matrix.IsHadamard.entry_sq_eq_one`, `Matrix.IsHadamard.mul_transpose`, `Matrix.IsHadamard.transpose_mul`, `Matrix.IsHadamard.det_ne_zero_real`: basic real Hadamard properties.
- `Matrix.IsNormalizedRealHadamard`, `Matrix.IsNormalizedRealHadamard.not_isRegularHadamard`: normalized Hadamard matrices and non-regularity for order $> 1$.
- `Matrix.IsRegularHadamard`, `Matrix.IsRegularHadamard.card_eq_sq`, `Matrix.IsRegularHadamard.mulVec_const_one`, `Matrix.IsRegularHadamard.exists_sq_eq`, `Matrix.IsRegularHadamard.kronecker`: regular Hadamard matrices, order classification, and closures.
- `Matrix.IsBushTypeHadamard`, `Matrix.IsBushTypeHadamard.isRegularHadamard`, `Matrix.IsBushTypeHadamard.mulVec_blockConst`: Bush-type Hadamard matrices and block-constant eigenvectors.
- `Matrix.sylvesterZMod2`, `Matrix.zmodTwoFunEquivFin`, `Matrix.sylvesterZMod2_reindex_eq_sylvesterMatrix`, `Matrix.sylvesterZMod2_mulVec_boolSign`: Sylvester Hadamard matrix over $\mathbb{F}_2^h$, equivalence with `Matrix.sylvesterMatrix h`, and Walsh–Hadamard transform bridge.
- `Matrix.hadamardFourRegular`, `Matrix.isBushTypeHadamard_hadamardFourRegular`, `Matrix.hadamardSixteenRegular`, `Matrix.isRegularHadamard_hadamardSixteenRegular`, `Matrix.not_isRegularHadamard_sylvesterMatrix_two`: concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes real Hadamard orthogonality and entry properties, normalized, regular, and Bush-type Hadamard matrices, order-square and block-constant eigenvector identities, binary Sylvester Hadamard matrices, and regular witnesses of orders four and sixteen. (58 declarations; Paley 1933; Muzychuk & Xiang 2006; Ionin 1997)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*; [Muzychuk & Xiang 2006](https://doi.org/10.1090/s0002-9939-06-08229-3), *Symmetric Bush-type Hadamard matrices of order 4m4 exist for all odd m*; [Ionin 1997](https://doi.org/10.37236/1339), *New symmetric designs from regular Hadamard matrices*


### Hadamard Bent Sequences, Self-Duality, Walsh–Sylvester Bridge, and Covering Radius

`PaperLib.Combinatorics.HadamardMatrix.BentSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/BentSequence.lean) · 112 public theorems · 11 definitions · 1,393 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops real Hadamard bent sequences, self-dual bent sequences, their bridge to bent Boolean functions and Hadamard code covering radii, and canonical existence conjectures on top of `PaperLib.Combinatorics.HadamardMatrix.Basic`, `PaperLib.Combinatorics.Discrepancy.Basic`, and `PaperLib.InformationTheory.Coding.SpherePacking`:

1. **Sign vectors and Boolean bridge**: `Discrepancy.IsSignVector` dot-product/Hamming identities and the Hamming-isometric equivalence `Matrix.boolToSignVec` / `Matrix.boolToSignVecEquiv` via `CommunicationComplexity.boolSign`.
2. **Hadamard bent and self-dual bent sequences**: `Matrix.dualBentSeq`, `Matrix.IsBentSeq`, `Matrix.IsSelfDualBentSeq`, closures under negation, reindexing, Kronecker products, and transposition, and the square / $4u^2$ order conditions.
3. **Regular and Bush-type constructions**: all-ones self-dual bent sequences for regular Hadamard matrices of nonnegative line sum and the $2^{2u}$ block-constant self-dual family for Bush-type Hadamard matrices.
4. **Sylvester–Walsh bridge**: identification of `Matrix.dualBentSeq` on `Matrix.sylvesterZMod2 h` with `BooleanFunction.walshHadamardTransform`, equivalence with `BooleanFunction.IsBentFunction`, and the even-arity theorem `BooleanFunction.IsBentFunction.even`.
5. **Hadamard codes and covering radius**: `Matrix.hadamardColCode`, `Matrix.hadamardRowCode`, Hamming distance identities, universal covering upper bound $(|n| - s)/2$, and exact covering-radius characterizations.
6. **Open conjectures and concrete witnesses**: `Matrix.KharaghaniBushConjecture`, `Matrix.SelfDualBentConjecture`, `Matrix.selfDualBentConjecture_of_kharaghaniBushConjecture`, positive witnesses on `hadamardFourRegular`, `hadamardSixteenRegular`, `sylvesterZMod2 2`, and `sylvesterMatrix 2`, plus sharpness witnesses `hadamardFourSkew` and `hadamardFourDiagFlip`.

**Main declarations**

- `Discrepancy.IsSignVector.mul`, `Discrepancy.IsSignVector.dotProduct_self_eq_card`, `Discrepancy.IsSignVector.dotProduct_eq_card_sub_two_mul_hammingDist`, `Matrix.boolToSignVec`, `Matrix.boolToSignVecEquiv`, `Matrix.hammingDist_boolToSignVec`: sign-vector dot-product identities and Hamming-preserving Boolean bridge.
- `Matrix.dualBentSeq`, `Matrix.IsBentSeq`, `Matrix.IsSelfDualBentSeq`, `Matrix.IsBentSeq.isSquare_card`, `Matrix.IsBentSeq.exists_four_mul_sq`: bent and self-dual bent sequences, duality, closures, and order conditions.
- `Matrix.IsRegularHadamard.isSelfDualBentSeq_const_one`, `Matrix.IsBushTypeHadamard.isSelfDualBentSeq_blockConst`, `Matrix.IsBushTypeHadamard.two_pow_le_card_selfDualBentSeq`: regular and Bush-type constructions.
- `Matrix.dualBentSeq_sylvesterZMod2_eq`, `Matrix.isBentSeq_sylvesterZMod2_iff`, `Matrix.isSelfDualBentSeq_sylvesterZMod2_iff`, `BooleanFunction.IsBentFunction.even`: Sylvester–Walsh bridge and even-arity theorem.
- `Matrix.hadamardColCode`, `Matrix.hadamardRowCode`, `Matrix.IsHadamard.isBentSeq_transpose_iff_hammingDistInf_hadamardColCode_eq`, `Matrix.IsHadamard.coveringRadius_hadamardColCode_eq_iff`, `Matrix.IsHadamard.isBentSeq_iff_hammingDistInf_hadamardRowCode_eq`, `Matrix.IsHadamard.coveringRadius_hadamardRowCode_eq_iff`: Hadamard codes and covering radius.
- `Matrix.KharaghaniBushConjecture`, `Matrix.SelfDualBentConjecture`, `Matrix.selfDualBentConjecture_of_kharaghaniBushConjecture`: open conjectures and implication.

**Literature-linked results**

- *conjecture, exact match* — Formalizes the open Kharaghani conjecture asserting the existence of a Bush-type Hadamard matrix of every even-square order four times u squared. (1 declaration; Muzychuk & Xiang 2006; Ionin 1997)
- *conjecture, exact match* — Formalizes the open self-dual Hadamard bent sequence conjecture asserting that every Hadamard matrix of even-square order admits a self-dual bent sequence. (1 declaration; Carlet, Danielsen, Parker & Solé 2010; Çeşmelioğlu, Meidl & Pott 2013)
- *theorem, close match* — Develops bent and self-dual bent sequences attached to real Hadamard matrices, dual involutions, regular and Bush-type constructions, Sylvester Walsh-Hadamard bent equivalences, and covering-radius characterizations of Hadamard row and column codes. (112 declarations; Rothaus 1976; Carlet, Danielsen, Parker & Solé 2010; Çeşmelioğlu, Meidl & Pott 2013; Muzychuk & Xiang 2006)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Muzychuk & Xiang 2006](https://doi.org/10.1090/s0002-9939-06-08229-3), *Symmetric Bush-type Hadamard matrices of order 4m4 exist for all odd m*; [Ionin 1997](https://doi.org/10.37236/1339), *New symmetric designs from regular Hadamard matrices*; [Carlet, Danielsen, Parker & Solé 2010](https://doi.org/10.1504/ijicot.2010.032864), *Self-dual bent functions*; [Çeşmelioğlu, Meidl & Pott 2013](https://doi.org/10.3934/amc.2013.7.425), *On the dual of (non)-weakly regular bent functions and self-dual bent functions*; [Rothaus 1976](https://doi.org/10.1016/0097-3165(76)90024-8), *On bent functions*


### Crnković's Regular Hadamard Matrices of Order $4p^2$

`PaperLib.Combinatorics.HadamardMatrix.CrnkovicRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/CrnkovicRegular.lean) · 42 public theorems · 3 definitions · 1,443 lines

This module formalizes Crnković's (2006) explicit construction of regular Hadamard matrices of order $4p^2$ and line sum $2p$ when $p, 2p - 1$ are prime powers with $p \equiv 3 \pmod 4$:

1. **Auxiliary skew-symmetric matrix (`Matrix.crnkovicAuxSkew`)**: for a finite field $F_p$ of order $p \equiv 3 \pmod 4$, the $(2p + 1) \times (2p + 1)$ matrix $T$ on `Option Fp ⊕ Fp` built from `Matrix.paleySkewConferenceMatrix Fp`, $I_p + Q_p$, $-(I_p + Q_p)^\top$, $\pm 1$ border vectors, and $-Q_p$ (where $Q_p(x, y) = \chi_{F_p}(y - x)$) satisfies $T^\top = -T$, zero diagonal, $\pm 1$ off-diagonal entries, zero line sums, and $T T^\top = (2p + 1) I - J$.
2. **Crnković regular Hadamard matrix (`Matrix.crnkovicHadamard`)**: combining `Matrix.crnkovicSign` with $T$ and the symmetric Paley matrix $Q_q$ over a finite field $F_q$ of order $q = 2p - 1$ (so $q \equiv 1 \pmod 4$ and $\chi_{F_q}(-1) = 1$) yields a regular Hadamard matrix of order $4p^2$ and line sum $2p$ on `Unit ⊕ ((Option Fp ⊕ Fp) × Fq)`.
3. **Prime-power existence (`Matrix.exists_isRegularHadamard_four_mul_sq_of_isPrimePow`)**: instantiating $F_p$ and $F_q$ with `GaloisField` produces a regular Hadamard matrix in `Matrix (Fin (4 * p ^ 2)) (Fin (4 * p ^ 2)) ℝ` with line sum $2p$.
4. **Concrete witnesses and sharpness**: positive instantiation at $p = 3$ ($q = 5$, order $36$, line sum $6$) together with negative sharpness witnesses when $p \equiv 1 \pmod 4$ or $|F_q| \ne 2|F_p| - 1$.

**Public declarations** (extracted from source; the module docstring lists none)

`crnkovicAuxSkew`, `crnkovicAuxSkew_def`, `crnkovicAuxSkew_inl_inl`, `crnkovicAuxSkew_inl_none_inr`, `crnkovicAuxSkew_inl_some_inr`, `crnkovicAuxSkew_inr_inl_none`, `crnkovicAuxSkew_inr_inl_some`, `crnkovicAuxSkew_inr_inr`, `crnkovicAuxSkew_transpose`, `crnkovicAuxSkew_diag`, `crnkovicAuxSkew_offDiag`, `crnkovicAuxSkew_row_sum`, `crnkovicAuxSkew_col_sum`, `crnkovicAuxSkew_mul_transpose_apply`, `crnkovicAuxSkew_mul_transpose`, `crnkovicAuxSkew_transpose_mul`, `crnkovicSign`, `crnkovicSign_def`, `crnkovicSign_inl`, `crnkovicSign_inr`, `crnkovicSign_sq_one`, `sum_crnkovicSign`, `crnkovicHadamard`, `crnkovicHadamard_def`, `crnkovicHadamard_inl_inl`, `crnkovicHadamard_inl_inr`, `crnkovicHadamard_inr_inl`, `crnkovicHadamard_inr_inr_same`, `crnkovicHadamard_inr_inr_ne`, `crnkovicHadamard_entry_dichotomy`, `crnkovicHadamard_entry_sq_one`, `crnkovicHadamard_row_sum`, `crnkovicHadamard_col_sum`, `crnkovicHadamard_mul_transpose`, `isHadamard_crnkovicHadamard`, `crnkovicHadamard_transpose_mul`, `isRegularHadamard_crnkovicHadamard`, `exists_isRegularHadamard_four_mul_sq_of_isPrimePow`, `isRegularHadamard_crnkovicHadamard_zmod_three_five`, `exists_isRegularHadamard_thirtySix` …

**Literature-linked results**

- *theorem, exact match* — Formalizes Crnković's explicit construction of regular Hadamard matrices of order four times p squared with line sum two p from twin prime-power Paley conference components. (42 declarations; Crnković 2006; Paley 1933; Ionin 1997)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Crnković 2006](https://doi.org/10.1007/s10623-005-3634-3), *A Series of Regular Hadamard Matrices*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*; [Ionin 1997](https://doi.org/10.37236/1339), *New symmetric designs from regular Hadamard matrices*


### Monomial Hadamard Equivalence

`PaperLib.Combinatorics.HadamardMatrix.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/Equivalence.lean) · 46 public theorems · 2 definitions · 530 lines

This module formalizes unitary monomial equivalence (Hadamard equivalence) between matrices over a `*`-semiring and proves that it forms an equivalence relation preserving `Matrix.IsHadamard` on square matrices.

**Main declarations**

- `Matrix.IsHadamardEquiv`: unitary monomial equivalence between `A : Matrix m₁ n₁ R` and `B : Matrix m₂ n₂ R`, with definitional boundary lemmas `Matrix.isHadamardEquiv_def`, `Matrix.isHadamardEquiv_iff`, `Matrix.isHadamardEquiv_trivialStar_iff`, and `Matrix.isHadamardEquiv_int_iff`.
- `Matrix.IsHadamardEquiv.refl`, `Matrix.IsHadamardEquiv.symm`, `Matrix.IsHadamardEquiv.trans`, `Matrix.equivalence_isHadamardEquiv`: reflexivity, symmetry, and transitivity over arbitrary `*`-semirings.
- `Matrix.IsHadamardEquiv.of_reindex`, `Matrix.IsHadamardEquiv.of_submatrix_equiv`, `Matrix.IsHadamardEquiv.submatrix_equiv_left_iff`, `Matrix.IsHadamardEquiv.submatrix_equiv_right_iff`, `Matrix.IsHadamardEquiv.of_mul_mul_star`, `Matrix.IsHadamardEquiv.of_mul_mul`, `Matrix.IsHadamardEquiv.of_mul_left`, `Matrix.IsHadamardEquiv.of_mul_right`, `Matrix.IsHadamardEquiv.diagonal_mul_diagonal_conjTranspose`, `Matrix.IsHadamardEquiv.diagonal_mul_diagonal`, `Matrix.IsHadamardEquiv.diagonal_mul`, `Matrix.IsHadamardEquiv.mul_diagonal`, `Matrix.IsHadamardEquiv.neg`, `Matrix.IsHadamardEquiv.conjTranspose`, `Matrix.IsHadamardEquiv.transpose`, `Matrix.IsHadamardEquiv.map`, `Matrix.IsHadamardEquiv.kronecker`, `Matrix.IsHadamardEquiv.nonempty_equiv`, `Matrix.IsHadamardEquiv.card_eq_and_card_eq`, `Matrix.IsHadamardEquiv.card_eq`: structural closure under reindexing, entrywise and diagonal unitary scaling, negation, conjugate transpose, transpose, `*`-ring homomorphisms, Kronecker products, and index-type bijections/cardinalities.
- `Matrix.IsHadamardEquiv.isHadamard`, `Matrix.IsHadamardEquiv.isHadamard_iff`: invariance of `Matrix.IsHadamard` under Hadamard equivalence over arbitrary `*`-semirings.
- `Matrix.sylvesterTwoInt`, `Matrix.isHadamard_sylvesterTwoInt`, `Matrix.isHadamardEquiv_ite_zero_sylvesterTwoInt`, `Matrix.isHadamard_ite_zero_fin_two`, `Matrix.isHadamardEquiv_ite_one_zero_sylvesterTwoInt`, `Matrix.not_isHadamard_ones_fin_two`, `Matrix.not_isHadamardEquiv_ones_sylvesterTwoInt`: order-`2` integer Sylvester Hadamard matrix and positive and negative Hadamard/equivalence witnesses.

**Literature-linked results**

- *theorem, close match* — Formalizes unitary monomial Hadamard equivalence over star-semirings, proving equivalence-relation laws, closure under reindexing, diagonal scaling, transposition, and Kronecker products, and invariance of the Hadamard property. (46 declarations; Tadej & Życzkowski 2006; Paley 1933)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Tadej & Życzkowski 2006](https://doi.org/10.1007/s11080-006-8220-2), *A Concise Guide to Complex Hadamard Matrices*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


### Generalized Hadamard Matrices over Finite Groups

`PaperLib.Combinatorics.HadamardMatrix.Generalized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/Generalized.lean) · 11 public theorems · 1 definitions · 229 lines

This module formalizes generalized Hadamard matrices $GH(q, \lambda)$ over a finite multiplicative or additive group $G$ of order $q$, following Horadam (2007, Definition 4.32) and Drake (1979).

**Main declarations**

- `Matrix.IsGeneralizedHadamard`: predicate asserting that `H : Matrix ι ι G` is a generalized Hadamard matrix `GH(q, lam)` over `[Group G] [Fintype G] [DecidableEq G]`.
- `Matrix.isGeneralizedHadamard_def`, `Matrix.isGeneralizedHadamard_iff`: definitional expansion and equivalence characterization.
- `Matrix.IsGeneralizedHadamard.card_index_eq`, `Matrix.IsGeneralizedHadamard.card_group_eq`, `Matrix.IsGeneralizedHadamard.count_mul_inv_eq`: basic parameter and row-difference count API.
- `Matrix.IsGeneralizedHadamard.count_mul_eq_same_mul`: shifted-row equality count for distinct rows (`g₁ * H i₁ j = g₂ * H i₂ j` holds at exactly `lam` columns).
- `Matrix.IsGeneralizedHadamard.hammingDist_const_mul_row`: exact Hamming distance between shifted rows (`q * lam` for same row and distinct shifts, `(q - 1) * lam` for distinct rows).
- `Matrix.IsGeneralizedHadamard.ge_hammingDist_const_mul_row`: lower bound `(q - 1) * lam ≤ hammingDist (fun j ↦ g₁ * H i₁ j) (fun j ↦ g₂ * H i₂ j)` for distinct `(i₁, g₁) ≠ (i₂, g₂)`.
- `Matrix.isGeneralizedHadamard_fieldMul`, `Matrix.isGeneralizedHadamard_zmod_three`, and `Matrix.not_isGeneralizedHadamard_const_one`: generalized Hadamard matrix `GH(q, 1)` from the multiplication table `(x, y) ↦ x * y` of a finite field `F` (together with an explicit `ZMod 3` witness) and a negative constant-matrix witness.

**Literature-linked results**

- *theorem, exact match* — Defines generalized Hadamard matrices over finite groups, proves shifted-row Hamming-distance identities and minimum-distance bounds, and constructs generalized Hadamard matrices from finite-field multiplication tables. (11 declarations; Drake 1979; Butson 1962; Brock 1988)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Drake 1979](https://doi.org/10.4153/cjm-1979-062-1), *Partial λ-Geometries and Generalized Hadamard Matrices Over Groups*; [Butson 1962](https://doi.org/10.1090/s0002-9939-1962-0142557-0), *Generalized Hadamard Matrices*; [Brock 1988](https://doi.org/10.1016/0097-3165(88)90054-4), *Hermitian congruence and the existence and completion of generalized Hadamard matrices*


### Goethals–Seidel Difference Families, Plug-In Arrays, and Skew-Hadamard Matrices

`PaperLib.Combinatorics.HadamardMatrix.GoethalsSeidel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/GoethalsSeidel.lean) · 103 public theorems · 15 definitions · 1,388 lines

Flags: states conjecture(s)

Combinatorial and matrix-theoretic framework of Goethals and Seidel (1970) (see also Seberry and Yamada 1992; Craigen and Kharaghani 2007) under standard Lean axioms, connecting supplementary difference families over finite groups to `4 × 4` plug-in arrays, Hadamard and skew-Hadamard matrices, and `Matrix.HadamardConjecture`:

1. **Supplementary difference families, block complementation, and family order**: `Finset.IsDifferenceFamily`, `Finset.addDiffCount_sdiff_univ`, `Finset.IsDifferenceFamily.compl_update`, and `Finset.differenceFamilyOrder`.
2. **Goethals–Seidel parameter sets, Lagrange's four-square theorem, and skew subsets**: `Finset.IsGoethalsSeidelParamSet`, `Finset.exists_isGoethalsSeidelParamSet_le_half`, `Finset.exists_isGoethalsSeidelParamSet`, `Finset.IsGoethalsSeidelDifferenceFamily`, and `Finset.IsSkewSubset`.
3. **Goethals–Seidel `4 × 4` plug-in array and row-circulant specialization**: `Matrix.goethalsSeidelBlock`, `Matrix.goethalsSeidelArray`, `Matrix.goethalsSeidelMatrix`, `Matrix.isHadamard_goethalsSeidelArray`, `Matrix.isSkewHadamard_goethalsSeidelArray`, `Matrix.isHadamard_goethalsSeidelMatrix`, and `Matrix.isSkewHadamard_goethalsSeidelMatrix`.
4. **Abelian group development, cyclic `ZMod v` blocks, conjectures, and benchmarks**: `Matrix.negationPermMatrix`, `Finset.gsIncidenceMatrix`, `Finset.cyclicGSBlock`, `Finset.GoethalsSeidelConjecture`, `Finset.CyclicGoethalsSeidelConjecture`, unconditional implications for `Matrix.HadamardConjecture`, and order-`28` skew-Hadamard and sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`addDiffCount_sdiff_univ`, `IsDifferenceFamily`, `isDifferenceFamily_def`, `isDifferenceFamily_iff`, `IsDifferenceFamily.card_group`, `IsDifferenceFamily.card_block`, `IsDifferenceFamily.sum_addDiffCount_eq`, `IsDifferenceFamily.card_block_le`, `IsDifferenceFamily.sum_mul_sub_one_eq`, `IsDifferenceFamily.two_mul_le_add`, `IsDifferenceFamily.compl_update`, `isDifferenceFamily_unique_iff_isDifferenceSet`, `differenceFamilyOrder`, `differenceFamilyOrder_def`, `differenceFamilyOrder_apply`, `differenceFamilyOrder_eq_natCast_iff`, `isDifferenceFamily_map_iff`, `isDifferenceFamily_comp_iff`, `IsGoethalsSeidelParamSet`, `isGoethalsSeidelParamSet_def`, `isGoethalsSeidelParamSet_iff`, `IsGoethalsSeidelParamSet.pos`, `IsGoethalsSeidelParamSet.le_card`, `IsGoethalsSeidelParamSet.sum_eq_add`, `IsGoethalsSeidelParamSet.sum_sub_two_mul_sq_eq`, `isGoethalsSeidelParamSet_iff_sum_sub_two_mul_sq_eq`, `isGoethalsSeidelParamSet_of_sum_sub_two_mul_sq_eq`, `exists_isGoethalsSeidelParamSet_le_half`, `exists_isGoethalsSeidelParamSet`, `IsGoethalsSeidelDifferenceFamily`, `isGoethalsSeidelDifferenceFamily_def`, `isGoethalsSeidelDifferenceFamily_iff`, `IsGoethalsSeidelDifferenceFamily.isDifferenceFamily`, `IsGoethalsSeidelDifferenceFamily.order_eq`, `IsGoethalsSeidelDifferenceFamily.isGoethalsSeidelParamSet`, `IsGoethalsSeidelDifferenceFamily.compl_update`, `IsGoethalsSeidelDifferenceFamily.exists_le_half`, `IsSkewSubset`, `isSkewSubset_def`, `isSkewSubset_iff` …

**Literature-linked results**

- *conjecture, exact match* — Formalizes the open Goethals-Seidel conjecture asserting that every finite order admits a Goethals-Seidel difference family over some finite additive group. (1 declaration; Goethals & Seidel 1970; Goethals & Seidel 1967)
- *conjecture, exact match* — Formalizes the open cyclic Goethals-Seidel conjecture asserting the existence of cyclic Goethals-Seidel difference families over ZMod v for every positive integer v. (1 declaration; Goethals & Seidel 1970; Koukouvinos & Seberry 1997)
- *theorem, exact match* — Develops supplementary difference families, Goethals-Seidel parameter sets via Lagrange's four-square theorem, skew subsets, the four-by-four Goethals-Seidel plug-in array, cyclic group blocks, and implications for the Hadamard conjecture. (103 declarations; Goethals & Seidel 1970; Goethals & Seidel 1967; Wallis 1972)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Goethals & Seidel 1970](https://doi.org/10.4153/cjm-1970-067-9), *Strongly Regular Graphs Derived from Combinatorial Designs*; [Goethals & Seidel 1967](https://doi.org/10.4153/cjm-1967-091-8), *Orthogonal Matrices with Zero Diagonal*; [Koukouvinos & Seberry 1997](https://doi.org/10.1016/s0378-3758(96)00172-3), *Weighing matrices and their applications*; [Wallis 1972](https://doi.org/10.1007/bf01844498), *On supplementary difference sets*


### Higher-Dimensional Hadamard Arrays and Proper Layers

`PaperLib.Combinatorics.HadamardMatrix.HigherDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/HigherDim.lean) · 66 public theorems · 13 definitions · 898 lines

This module develops reusable infrastructure for $n$-dimensional Hadamard matrices over $\mathbb{Z}$ (Schlichta 1971/1979, Yang 1986, Yang–Niu–Xu 2010) on top of `Matrix.IsHadamard` in `namespace Matrix`:

- **Coordinate insertion, hyperplane slices, and layers**: `Matrix.insertCoord` and its bundled splitting equivalence `Matrix.insertCoordEquiv`, `(n - 1)`-dimensional hyperplane slices `Matrix.hyperplaneSlice`, general $k$-dimensional layers `Matrix.arrayLayer` along an embedding `Fin k ↪ Fin n`, and `2`-dimensional matrix layers `Matrix.twoDimLayer` with transpose-swap and explicit `Fin 3` evaluations (`Matrix.twoDimLayer_fin_three_01` through `_21`).
- **$n$-dimensional and proper $n$-dimensional Hadamard arrays**: `Matrix.IsHadamardArray` (defined without `[DecidableEq ι]`), entry unitarity and Kronecker-delta orthogonality (`Matrix.IsHadamardArray.sum_insertCoord_mul`, `Matrix.isHadamardArray_iff_kronecker`), and proper $n$-dimensional Hadamard arrays `Matrix.IsProperHadamardArray`.
- **Low-dimensional criteria, symmetries, and obstructions**: bridges in dimension `2` to `Matrix.IsHadamard` (`Matrix.isHadamardArray_fin_two_iff`, `Matrix.isProperHadamardArray_fin_two_iff`), explicit `Fin 3` coordinate and cyclic-invariance criteria (`Matrix.isHadamardArray_fin_three_iff`, `Matrix.isHadamardArray_fin_three_of_cyclic`), coordinate-permutation, index-equivalence, and negation symmetries, `1`-dimensional nonexistence (`Matrix.not_isHadamardArray_fin_one`), and the even-order and multiple-of-four divisibility obstructions (`Matrix.IsHadamardArray.even_card`, `Matrix.IsProperHadamardArray.four_dvd_card`).
- **Propriety sufficiency, order-$v^2$ reshaping, and concrete `Fin 2` witnesses**: sufficiency of `2`-dimensional layer Hadamardness for `2 ≤ n` (`Matrix.isProperHadamardArray_of_twoDimLayer`, `Matrix.isProperHadamardArray_iff_lt`) with `n = 1` sharpness on `Fin 2`, reshaping a Hadamard matrix of square order `v²` into a `4`-dimensional Hadamard array of order `v` (`Matrix.fourDimOfSqOrder`, `Matrix.isHadamardArray_fourDimOfSqOrder`), and an explicit proper `3`-dimensional Hadamard array of order `2` (`Matrix.properThreeDimFinTwo`).

**Main declarations**

- `Matrix.insertCoord`, `Matrix.insertCoordEquiv`, `Matrix.hyperplaneSlice`, `Matrix.arrayLayer`, `Matrix.twoDimLayer`, `Matrix.twoDimLayer_swap`
- `Matrix.IsHadamardArray`, `Matrix.IsHadamardArray.sum_insertCoord_mul`, `Matrix.isHadamardArray_iff_kronecker`, `Matrix.IsProperHadamardArray`
- `Matrix.isHadamardArray_fin_two_iff`, `Matrix.isProperHadamardArray_fin_two_iff`, `Matrix.isHadamardArray_fin_three_iff`, `Matrix.isHadamardArray_fin_three_of_cyclic`
- `Matrix.IsHadamardArray.comp_perm`, `Matrix.IsProperHadamardArray.comp_perm`, `Matrix.IsHadamardArray.comp_pi_equiv`, `Matrix.IsProperHadamardArray.comp_pi_equiv`, `Matrix.IsHadamardArray.comp_equiv`, `Matrix.IsProperHadamardArray.comp_equiv`, `Matrix.IsHadamardArray.neg`, `Matrix.IsProperHadamardArray.neg`
- `Matrix.not_isHadamardArray_fin_one`, `Matrix.IsHadamardArray.even_card`, `Matrix.IsProperHadamardArray.four_dvd_card`
- `Matrix.isProperHadamardArray_of_twoDimLayer`, `Matrix.isProperHadamardArray_iff_lt`, `Matrix.fourDimOfSqOrder`, `Matrix.isHadamardArray_fourDimOfSqOrder`, `Matrix.isHadamardArray_fourDimOfSqOrder_submatrix`, `Matrix.isHadamardArray_fourDimOfEquiv`, `Matrix.twoDimLayer_isHadamard_and_not_isHadamardArray_fin_one`, `Matrix.properThreeDimFinTwo`, `Matrix.isProperHadamardArray_properThreeDimFinTwo`

**Literature-linked results**

- *theorem, close match* — Develops coordinate insertion, hyperplane slices, k-dimensional layers, n-dimensional and proper n-dimensional integer Hadamard arrays, order divisibility obstructions, two-dimensional layer sufficiency, and square-order reshaping into four-dimensional Hadamard arrays. (66 declarations; Paley 1933; Williamson 1944)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*; [Williamson 1944](https://doi.org/10.1215/s0012-7094-44-01108-7), *Hadamard's determinant theorem and the sum of four squares*


### Paley Conference, Type I, and Type II Hadamard Matrices

`PaperLib.Combinatorics.HadamardMatrix.Paley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/Paley.lean) · 53 public theorems · 7 definitions · 904 lines

For a finite field `F` of cardinality $q$, this module develops combinatorial infrastructure on the projective line `OnePoint F` ($\mathrm{PG}(1, F) = \{\infty\} \cup F$) and constructs the classical Paley (1933) conference, Type I, and Type II matrices over $\mathbb{Z}$:

1. **Combinatorial infrastructure on `OnePoint`**: computable `DecidableEq (OnePoint X)`, exact cardinality `Fintype.card (OnePoint X) = Fintype.card X + 1`, sum decomposition over `OnePoint X`, and the coordinate-negation involution `OnePoint.negEquiv`.
2. **Paley conference, Type I, and Type II matrices**: `FiniteField.paleyConfMatrix`, `FiniteField.paleyTypeIMatrix`, and `FiniteField.paleyTypeIIMatrix`, together with their entrywise evaluation lemmas, ring-isomorphism invariance, and `{1, -1}` (`unitary ℤ`) entry membership.
3. **Conference identities and transpose negation-permutation**: off-diagonal quadratic-character correlation in $\mathbb{Z}$, the odd-characteristic Gram identities $C C^{\mathsf{T}} = C^{\mathsf{T}} C = q I$, symmetry and $C^2 = q I$ for $q \equiv 1 \pmod{4}$, and transpose equivalence via coordinate negation `OnePoint.negEquiv` on `OnePoint F`.
4. **Paley Type I and Type II Hadamard theorems, sharpness, and concrete witnesses**: `(paleyTypeIMatrix F).IsHadamard` iff $q \equiv 3 \pmod{4}$ (with explicit sharpness for $q \equiv 1 \pmod{4}$ and $\mathrm{char}(F) = 2$), symmetry and `(paleyTypeIIMatrix F).IsHadamard` iff $q \equiv 1 \pmod{4}$, and concrete witnesses on `ZMod 3` (order $4$), `ZMod 5` (order $12$), and `ZMod 241` yielding Hadamard matrices on `Fin 484` and `Fin 22 × Fin 22` ($484 = 22^2$).

**Main declarations**

- `OnePoint.instDecidableEq`, `OnePoint.card_onePoint`, `OnePoint.sum_onePoint`, `OnePoint.negEquiv`, `OnePoint.negEquiv_def`, `OnePoint.negEquiv_infty`, `OnePoint.negEquiv_coe`, `OnePoint.negEquiv_symm`, `OnePoint.negEquiv_negEquiv`: decidable equality, cardinality, sum splitting, and coordinate-negation involution on `OnePoint`.
- `FiniteField.paleyConfMatrix`, `FiniteField.paleyConfMatrix_def`, `FiniteField.paleyConfMatrix_infty_infty`, `FiniteField.paleyConfMatrix_infty_coe`, `FiniteField.paleyConfMatrix_coe_infty`, `FiniteField.paleyConfMatrix_coe_coe`, `FiniteField.paleyConfMatrix_diag`, `FiniteField.paleyConfMatrix_ringEquiv`, `FiniteField.paleyConfMatrix_offDiag_mem_unitary`, `FiniteField.paleyTypeIMatrix`, `FiniteField.paleyTypeIMatrix_def`, `FiniteField.paleyTypeIMatrix_infty_infty`, `FiniteField.paleyTypeIMatrix_infty_coe`, `FiniteField.paleyTypeIMatrix_coe_infty`, `FiniteField.paleyTypeIMatrix_coe_coe`, `FiniteField.paleyTypeIMatrix_coe_self`, `FiniteField.paleyTypeIMatrix_coe_ne`, `FiniteField.paleyTypeIMatrix_ringEquiv`, `FiniteField.paleyTypeIMatrix_apply_mem_unitary`, `FiniteField.paleyTypeIIMatrix`, `FiniteField.paleyTypeIIMatrix_def`, `FiniteField.paleyTypeIIMatrix_false_false`, `FiniteField.paleyTypeIIMatrix_false_true`, `FiniteField.paleyTypeIIMatrix_true_false`, `FiniteField.paleyTypeIIMatrix_true_true`, `FiniteField.paleyTypeIIMatrix_apply_mem_unitary`: Paley conference, Type I, and Type II matrices and their entrywise API.
- `FiniteField.sum_quadraticChar_sub_mul_quadraticChar_sub`, `FiniteField.paleyConfMatrix_transpose_eq_submatrix`, `FiniteField.paleyConfMatrix_mul_transpose`, `FiniteField.paleyConfMatrix_transpose_mul`, `FiniteField.isSymm_paleyConfMatrix`, `FiniteField.paleyConfMatrix_mul_self`, `FiniteField.paleyTypeIMatrix_transpose_eq_submatrix`, `FiniteField.isHadamardEquiv_transpose_paleyTypeIMatrix`: character correlation, conference identities, and transpose reindexing/equivalence under coordinate negation.
- `FiniteField.isHadamard_paleyTypeIMatrix`, `FiniteField.not_isHadamard_paleyTypeIMatrix_of_card_mod_four_eq_one`, `FiniteField.not_isHadamard_paleyTypeIMatrix_of_char_two`, `FiniteField.isHadamard_paleyTypeIMatrix_iff`, `FiniteField.isSymm_paleyTypeIIMatrix`, `FiniteField.isHadamard_paleyTypeIIMatrix`, `FiniteField.not_isHadamard_paleyTypeIIMatrix_of_card_mod_four_eq_three`, `FiniteField.not_isHadamard_paleyTypeIIMatrix_of_char_two`, `FiniteField.isHadamard_paleyTypeIIMatrix_iff`, `FiniteField.isHadamard_paleyTypeIMatrix_zmod_three`, `FiniteField.not_isHadamard_paleyTypeIMatrix_zmod_five`, `FiniteField.isHadamard_paleyTypeIIMatrix_zmod_five`, `FiniteField.isHadamard_paleyTypeIIMatrix_zmod_241`, `FiniteField.exists_isHadamard_fin_484`, `FiniteField.exists_isHadamard_prod_fin_22`: Paley Type I and Type II Hadamard characterizations, sharpness, and concrete witnesses of orders $4$, $12$, and $484$.

**Literature-linked results**

- *theorem, exact match* — Constructs the projective-line carrier OnePoint F and the Paley conference, Type I, and Type II integer matrices over finite fields, proving exact congruence criteria modulo four for the Hadamard property. (53 declarations; Paley 1933; Goethals & Seidel 1967)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*; [Goethals & Seidel 1967](https://doi.org/10.4153/cjm-1967-091-8), *Orthogonal Matrices with Zero Diagonal*


### Hadamard Plug-In Constructions: Williamson-Type and Turyn Quaternary Arrays

`PaperLib.Combinatorics.HadamardMatrix.PlugIn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/PlugIn.lean) · 86 public theorems · 14 definitions · 1,087 lines

Flags: states conjecture(s)

This module develops reusable combinatorics and matrix theory for classical `±1` Hadamard matrices, quaternary Hadamard matrices over `{-i, -1, 1, i} ⊆ ℂ`, amicable and Williamson-type quadruples, and the Williamson (`4n`) and Turyn (`2n`) plug-in constructions on top of `Matrix.IsHadamard`:

1. **`±1`-matrices, Hadamard characterizations, Paley's order theorem, and Hadamard's Conjecture**: `Matrix.IsPmOne`, equivalence of `Matrix.IsHadamard` over `ℤ` and `ℝ` with one-sided row orthogonality `H * Hᵀ = card m • 1` (`Matrix.isHadamard_int_iff_isPmOne`, `Matrix.isHadamard_real_iff_isPmOne`, `Matrix.IsHadamard.map_intCast_real`), `Matrix.hadamardConjecture_iff_forall_four_dvd_int` (bridging `Matrix.HadamardConjecture` from `PaperLib.Combinatorics.BlockDesign.Hadamard`), Paley's unconditional order obstruction `Matrix.IsHadamard.card_eq_one_or_two_or_four_dvd_of_int`, and explicit positive/negative witnesses in orders `1, 2, 3, 4, 6`.
2. **Quaternary Hadamard matrices, Wallis's order theorem, and the Quaternary Hadamard Conjecture**: `Matrix.IsQuaternaryEntry`, `Matrix.IsQuaternaryHadamard`, embedding into `Matrix.IsHadamard` (`Matrix.IsQuaternaryHadamard.isHadamard`), `Matrix.QuaternaryHadamardConjecture`, Wallis's parity obstruction `Matrix.IsQuaternaryHadamard.card_eq_one_or_two_dvd`, and explicit witnesses in orders `1, 2, 3`.
3. **Amicable matrices, Williamson-type quadruples, and the Williamson & Turyn plug-in arrays**: `Matrix.AreAmicable`, `Matrix.IsWilliamsonType`, Williamson's `4 × 4` block plug-in array (`Matrix.williamsonBlock`, `Matrix.williamsonArray`, `Matrix.williamsonMatrix`, `Matrix.IsWilliamsonType.isHadamard_williamsonArray`, `Matrix.IsWilliamsonType.isHadamard_williamsonMatrix`), Turyn's `2 × 2` quaternary block plug-in array (`Matrix.turynQuaternaryBlock`, `Matrix.turynQuaternaryArray`, `Matrix.turynQuaternaryMatrix`, `Matrix.IsWilliamsonType.isQuaternaryHadamard_turynQuaternaryArray`, `Matrix.IsWilliamsonType.isQuaternaryHadamard_turynQuaternaryMatrix`), column-sum and row-sum four-squares identities (`Matrix.colSum_sq_add_eq_four_mul_of_gram_sum`, `Matrix.rowSum_sq_add_eq_four_mul_of_gram_sum`, `Matrix.IsWilliamsonType.transpose_gram_sum`, `Matrix.IsWilliamsonType.rowSum_sq_add_eq_four_mul`), concrete order-`1` and order-`3` Williamson-type witnesses yielding Hadamard matrices of orders `4` and `12` and quaternary Hadamard matrices of orders `2` and `6`, and `Fin 2` sharpness counterexamples when amicability is omitted (`Matrix.exists_gram_sum_not_isHadamard_williamsonArray`, `Matrix.exists_gram_sum_rowSum_sq_ne_four_mul`).

**Main declarations**

- `Matrix.IsPmOne`, `Matrix.isHadamard_int_iff_isPmOne`, `Matrix.isHadamard_real_iff_isPmOne`, `Matrix.IsHadamard.map_intCast_real`, `Matrix.hadamardConjecture_iff_forall_four_dvd_int`, `Matrix.IsHadamard.card_eq_one_or_two_or_four_dvd_of_int`, `Matrix.HadamardConjecture.exists_isHadamard_int_iff`.
- `Matrix.IsQuaternaryEntry`, `Matrix.IsQuaternaryHadamard`, `Matrix.IsQuaternaryHadamard.isHadamard`, `Matrix.QuaternaryHadamardConjecture`, `Matrix.IsQuaternaryHadamard.card_eq_one_or_two_dvd`, `Matrix.QuaternaryHadamardConjecture.exists_isQuaternaryHadamard_iff`.
- `Matrix.AreAmicable`, `Matrix.IsWilliamsonType`, `Matrix.williamsonBlock`, `Matrix.williamsonArray`, `Matrix.williamsonMatrix`, `Matrix.IsWilliamsonType.isHadamard_williamsonArray`, `Matrix.IsWilliamsonType.isHadamard_williamsonMatrix`.
- `Matrix.turynQuaternaryBlock`, `Matrix.turynQuaternaryArray`, `Matrix.turynQuaternaryMatrix`, `Matrix.IsWilliamsonType.isQuaternaryHadamard_turynQuaternaryArray`, `Matrix.IsWilliamsonType.isQuaternaryHadamard_turynQuaternaryMatrix`.
- `Matrix.colSum_sq_add_eq_four_mul_of_gram_sum`, `Matrix.rowSum_sq_add_eq_four_mul_of_gram_sum`, `Matrix.IsWilliamsonType.transpose_gram_sum`, `Matrix.IsWilliamsonType.rowSum_sq_add_eq_four_mul`, `Matrix.exists_gram_sum_not_isHadamard_williamsonArray`, `Matrix.exists_gram_sum_rowSum_sq_ne_four_mul`.

**Literature-linked results**

- *conjecture, exact match* — Formalizes the open quaternary Hadamard conjecture asserting the existence of a quaternary Hadamard matrix over the fourth roots of unity in every even order. (1 declaration; Wallis 1973; Chung & Yang 2008)
- *theorem, close match* — Establishes integer and real plus-minus-one Hadamard characterizations, Paley and Wallis order divisibility theorems, amicable and Williamson-type matrices, and the Williamson and Turyn quaternary block plug-in constructions. (86 declarations; Williamson 1944; Wallis 1973; Chung & Yang 2008; Paley 1933)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Wallis 1973](https://doi.org/10.1080/03081087308817024), *Complex Hadamard matrices*; [Chung & Yang 2008](https://doi.org/10.1109/tit.2008.926406), *New Design of Quaternary Low-Correlation Zone Sequence Sets and Quaternary Hadamard Matrices*; [Williamson 1944](https://doi.org/10.1215/s0012-7094-44-01108-7), *Hadamard's determinant theorem and the sum of four squares*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


### Quadruple Dot Profiles and Hadamard Equivalence Obstructions

`PaperLib.Combinatorics.HadamardMatrix.QuadrupleProfile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/QuadrupleProfile.lean) · 33 public theorems · 5 definitions · 526 lines

This module defines the four-row quadruple dot product `Matrix.quadrupleDot` over arbitrary semiring-like entry types and develops its Hadamard-equivalence invariance and obstruction theory under standard Lean axioms:

1. **Quadruple dot product (`Matrix.quadrupleDot`)**: the sum `∑ j, H i₁ j * H i₂ j * H i₃ j * H i₄ j` of entrywise products across four rows `i₁, i₂, i₃, i₄`, together with submatrix and reindexing transport, row-negation formulas, row-permutation symmetry over commutative semirings, multiplicativity under Kronecker products, and the four-row order-`4` determinant-like reduction `Matrix.quadrupleDot_eq_sum_prod_of_card_four`.
2. **Hadamard-equivalence invariance and obstructions**: over any commutative `*`-semiring with trivial involution (`TrivialStar R`), Hadamard equivalence `Matrix.IsHadamardEquiv` preserves quadruple dot products up to row-unitary factors `u i₁ * u i₂ * u i₃ * u i₄` (`Matrix.IsHadamardEquiv.exists_quadrupleDot_eq_mul`). Over `ℤ`, the absolute quadruple dot profile `(H.quadrupleDot i₁ i₂ i₃ i₄).natAbs` on pairwise distinct rows is a complete invariant up to row bijection (`Matrix.IsHadamardEquiv.exists_quadrupleDot_natAbs_eq`), yielding both upper-bound (`Matrix.not_isHadamardEquiv_of_exists_quadrupleDot_natAbs_gt`) and support-set (`Matrix.not_isHadamardEquiv_of_exists_quadrupleDot_natAbs_notMem`) non-equivalence criteria.
3. **Positive and negative witnesses**:
- The `4 × 4` Sylvester matrix `Matrix.sylvesterFour` (`sylvesterTwoInt ⊗ₖ sylvesterTwoInt`) is Hadamard, attains `quadrupleDot (0, 0) (0, 1) (1, 0) (1, 1) = 4`, and is Hadamard equivalent to `Matrix.skewHadamardFour` (`Matrix.isHadamardEquiv_sylvesterFour_skewHadamardFour`).
- A `4 × 4` `±1`-matrix `Matrix.nonSylvesterPmOneFour` with vanishing quadruple dot on all distinct `4`-tuples is separated from `Matrix.sylvesterFour` via `Matrix.not_isHadamardEquiv_of_exists_quadrupleDot_natAbs_gt`.
- Two genuine `16 × 16` integer Hadamard matrices—the Sylvester matrix `Matrix.sylvesterSixteen` (whose quadruple dot magnitudes lie in `{0, 16}`) and the Williamson Hadamard matrix `Matrix.williamsonSixteen` (attaining magnitude `8`)—are proved non-equivalent via `Matrix.not_isHadamardEquiv_of_exists_quadrupleDot_natAbs_notMem`.

**Main declarations**

- `Matrix.quadrupleDot`, `Matrix.quadrupleDot_def`, `Matrix.quadrupleDot_apply`, `Matrix.quadrupleDot_submatrix`, `Matrix.quadrupleDot_reindex`, `Matrix.quadrupleDot_neg`, `Matrix.quadrupleDot_neg_row`, `Matrix.quadrupleDot_swap₁₂`, `Matrix.quadrupleDot_swap₂₃`, `Matrix.quadrupleDot_swap₃₄`, `Matrix.quadrupleDot_kronecker`, `Matrix.quadrupleDot_eq_sum_prod_of_card_four`.
- `Matrix.IsHadamardEquiv.exists_quadrupleDot_eq_mul`, `Matrix.IsHadamardEquiv.exists_quadrupleDot_natAbs_eq`, `Matrix.not_isHadamardEquiv_of_exists_quadrupleDot_natAbs_gt`, `Matrix.not_isHadamardEquiv_of_exists_quadrupleDot_natAbs_notMem`.
- `Matrix.sylvesterFour`, `Matrix.isHadamard_sylvesterFour`, `Matrix.quadrupleDot_sylvesterFour`, `Matrix.isHadamardEquiv_sylvesterFour_skewHadamardFour`, `Matrix.nonSylvesterPmOneFour`, `Matrix.isPmOne_nonSylvesterPmOneFour`, `Matrix.not_isHadamardEquiv_sylvesterFour_nonSylvesterPmOneFour`, `Matrix.sylvesterSixteen`, `Matrix.isHadamard_sylvesterSixteen`, `Matrix.quadrupleDot_sylvesterSixteen_natAbs_mem`, `Matrix.williamsonSixteen`, `Matrix.isHadamard_williamsonSixteen`, `Matrix.quadrupleDot_williamsonSixteen_witness`, `Matrix.not_isHadamardEquiv_williamsonSixteen_sylvesterSixteen`.

**Literature-linked results**

- *theorem, close match* — Defines the four-row quadruple dot product, proves invariance of absolute quadruple dot profiles under monomial Hadamard equivalence, and separates the order-sixteen Sylvester and Williamson Hadamard matrices. (33 declarations; Williamson 1944; Tadej & Życzkowski 2006)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Williamson 1944](https://doi.org/10.1215/s0012-7094-44-01108-7), *Hadamard's determinant theorem and the sum of four squares*; [Tadej & Życzkowski 2006](https://doi.org/10.1007/s11080-006-8220-2), *A Concise Guide to Complex Hadamard Matrices*


### Skew Hadamard Equivalence and Integer Signed Permutation Matrices

`PaperLib.Combinatorics.HadamardMatrix.SkewEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/SkewEquivalence.lean) · 56 public theorems · 5 definitions · 703 lines

Foundational algebra and equivalence theory (under standard Lean axioms) extending `Matrix.IsSkewHadamard`, `Matrix.IsHadamardEquiv`, and `Matrix.IsPermMatrix`: structural and quadratic identities for skew Hadamard matrices, complex Hermitian companions $\mathrm{i}(I - H)$, signed permutation matrices (the integer orthogonal group $O_n(\mathbb{Z})$), skew-Hadamard ($\mathsf{SH}$-) equivalence, and explicit small-order witnesses separating $\mathsf{H}$- and $\mathsf{SH}$-equivalence at order $2$.

**Main declarations**

- `Matrix.IsSkewHadamard.mul_transpose`, `Matrix.IsSkewHadamard.transpose_mul`, `Matrix.IsSkewHadamard.isPmOne`, `Matrix.IsSkewHadamard.apply_eq_one_or_neg_one`, `Matrix.IsSkewHadamard.isPMOneMatrix`, `Matrix.IsSkewHadamard.transpose_eq_two_smul_sub`, `Matrix.IsSkewHadamard.one_sub_sq`, `Matrix.IsSkewHadamard.card_eq_one_or_two_or_four_dvd`, `Matrix.IsSkewHadamard.transpose`, `Matrix.isSkewHadamard_transpose_iff`, `Matrix.IsSkewHadamard.submatrix_equiv`, `Matrix.isSkewHadamard_submatrix_equiv_self_iff`: algebraic identities, order obstruction, and closure properties extending `Matrix.IsSkewHadamard`.
- `Matrix.skewHermitianCompanion`, `Matrix.isHermitian_skewHermitianCompanion`, `Matrix.skewHermitianCompanion_sq`: complex Hermitian companion $\mathrm{i}(I - H)$ and its quadratic identity $A^2 = (n - 1)I$.
- `Matrix.IsPermMatrix.mul_transpose`, `Matrix.IsPermMatrix.transpose_mul`, `Matrix.isPermMatrix_iff_unique_nonzero`: orthogonality and unique-nonzero characterization for `Matrix.IsPermMatrix`.
- `Matrix.IsSignedPermMatrix`, `Matrix.IsPermMatrix.isSignedPermMatrix`, `Matrix.isSignedPermMatrix_iff_exists_diagonal_mul_permMatrix`, `Matrix.isSignedPermMatrix_iff_mul_transpose_eq_one`, `Matrix.isSignedPermMatrix_iff_mem_orthogonalGroup`, `Matrix.finite_setOf_isSignedPermMatrix`: signed permutation matrices, identification with $O_n(\mathbb{Z})$ and $\mathrm{diag}(\varepsilon) P_\sigma$, group closure, and finiteness.
- `Matrix.isHadamardEquiv_int_iff_exists_signedPermMatrix`, `Matrix.isHadamardEquiv_int_iff_isSignedPermEquiv`, `Matrix.IsHadamardEquiv.isPMOneMatrix_iff`, `Matrix.IsSHEquiv`, `Matrix.equivalence_isSHEquiv`, `Matrix.IsSHEquiv.isHadamardEquiv`, `Matrix.isSHEquiv_iff_exists_perm_sign`, `Matrix.IsSHEquiv.transpose`, `Matrix.isSHEquiv_transpose_iff`, `Matrix.IsSHEquiv.isSkewHadamard_iff`: integer signed permutation characterizations of `Matrix.IsHadamardEquiv`, skew-Hadamard equivalence `Matrix.IsSHEquiv`, and invariance of `Matrix.IsSkewHadamard`.
- `Matrix.skewHadamardOne`, `Matrix.skewHadamardTwo`, `Matrix.isSkewHadamard_skewHadamardOne`, `Matrix.isSkewHadamard_skewHadamardTwo`, `Matrix.not_isSkewHadamard_sylvesterTwoInt`, `Matrix.isHadamardEquiv_sylvesterTwoInt_skewHadamardTwo`, `Matrix.not_isSHEquiv_sylvesterTwoInt_skewHadamardTwo`: explicit witnesses of orders $1, 2$ and strict separation of `Matrix.IsSHEquiv` from `Matrix.IsHadamardEquiv` on `Matrix.sylvesterTwoInt`.

**Literature-linked results**

- *theorem, close match* — Develops skew-Hermitian companion matrices, integer signed permutation matrices, and signed-permutation skew-Hadamard equivalence preserving both Hadamard and skew-Hadamard structure. (56 declarations; Goethals & Seidel 1970; Koukouvinos & Seberry 1997; Brock 1988)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Goethals & Seidel 1970](https://doi.org/10.4153/cjm-1970-067-9), *Strongly Regular Graphs Derived from Combinatorial Designs*; [Koukouvinos & Seberry 1997](https://doi.org/10.1016/s0378-3758(96)00172-3), *Weighing matrices and their applications*; [Brock 1988](https://doi.org/10.1016/0097-3165(88)90054-4), *Hermitian congruence and the existence and completion of generalized Hadamard matrices*


### Supplementary Difference Sets, Szekeres Hadamard Matrices, and Quartic Cyclotomy

`PaperLib.Combinatorics.HadamardMatrix.SupplementaryDifferenceSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/SupplementaryDifferenceSet.lean) · 46 public theorems · 3 definitions · 1,143 lines

This module develops Type-$1$ incidence matrices of finite group subsets, the Wallis–Whiteman / Szekeres supplementary difference set (SDS) bordered Hadamard construction on `Bool × OnePoint G`, quartic cyclotomic cosets in finite fields of order $q \equiv 5 \pmod{8}$, and Szekeres's (1969) $2$-$\{q;\, (q-1)/2;\, (q-3)/2\}$ supplementary difference family theorem yielding Hadamard matrices of order $2(q + 1)$ under standard Lean axioms:

1. **Type-$1$ incidence matrices (`Finset.typeOneMatrix`)**: the $(1, -1)$ incidence matrix `typeOneMatrix D i j = if j - i ∈ D then 1 else -1`, its negation relation `typeOneMatrix D = -gsIncidenceMatrix D`, `±1` entry property, commutativity over finite abelian groups, and autocorrelation identities `typeOneMatrix_mul_transpose_apply` and `typeOneMatrix_mul_transpose_eq_ite`.
2. **SDS Hadamard construction (`Matrix.sdsHadamardMatrix`)**: the bordered block matrix on `Bool × OnePoint G`, full entrywise `@[simp, grind =]` API, pair-difference-family bridge `Finset.isDifferenceFamily_pair_iff`, and Hadamard theorems `Matrix.isHadamard_sdsHadamardMatrix` and `Finset.IsDifferenceFamily.isHadamard_sdsHadamardMatrix` for `2 * (2 * m + 2)` (including $m = 0$).
3. **Quartic cyclotomic cosets and Szekeres (1969) SDS theorem (`FiniteField.quarticCoset`)**: partition of $F^\times$ into four cosets of size $(q - 1)/4$ when $q \equiv 5 \pmod{8}$, multiplicative coset action, negation shift $-C_i = C_{i+2}$, Euler's quartic criterion, square characterization `C_0 ∪ C_2`, Szekeres's SDS theorem `FiniteField.isDifferenceFamily_quarticCoset_union`, and the resulting Hadamard matrix `FiniteField.isHadamard_sdsHadamardMatrix_quarticCoset`.
4. **Base-case and sharpness witnesses**: order-$4$ empty witness on `ZMod 1` ($m = 0$), order-$12$ Szekeres witness on `ZMod 5` with `ω = 2`, and a negative sharpness witness on `ZMod 5` where blocks of size $2$ violate the SDS condition and fail `Matrix.IsHadamard`.

**Main declarations**

- `Finset.typeOneMatrix`, `Finset.typeOneMatrix_def`, `Finset.typeOneMatrix_apply`, `Finset.typeOneMatrix_eq_neg_gsIncidenceMatrix`, `Finset.isPmOne_typeOneMatrix`, `Finset.typeOneMatrix_commute`, `Finset.typeOneMatrix_mul_transpose_apply`, `Finset.typeOneMatrix_mul_transpose_eq_ite`, `Finset.isDifferenceFamily_pair_iff`: Type-$1$ group-developed incidence matrices and pair SDS bridge.
- `Matrix.sdsHadamardMatrix`, `Matrix.sdsHadamardMatrix_def`, `Matrix.isPmOne_sdsHadamardMatrix`, `Matrix.isHadamard_sdsHadamardMatrix`, `Finset.IsDifferenceFamily.isHadamard_sdsHadamardMatrix`: the Szekeres/SDS bordered Hadamard construction and sufficiency theorem.
- `FiniteField.quarticCoset`, `FiniteField.quarticCoset_def`, `FiniteField.mem_quarticCoset_iff`, `FiniteField.zero_notMem_quarticCoset`, `FiniteField.card_quarticCoset`, `FiniteField.disjoint_quarticCoset`, `FiniteField.biUnion_quarticCoset`, `FiniteField.mul_quarticCoset_eq`, `FiniteField.neg_one_mem_quarticCoset_two`, `FiniteField.neg_mem_quarticCoset_iff`, `FiniteField.mem_quarticCoset_iff_pow_eq_one`, `FiniteField.quarticCoset_zero_eq_filter_pow`, `FiniteField.quarticCoset_two_eq_filter_pow`, `FiniteField.isSquare_iff_mem_quarticCoset_zero_or_two`, `FiniteField.isDifferenceFamily_quarticCoset_union`, `FiniteField.isHadamard_sdsHadamardMatrix_quarticCoset`: quartic cyclotomic cosets and Szekeres's (1969) SDS and Hadamard construction for $q \equiv 5 \pmod{8}$.
- `Matrix.isHadamard_sdsHadamardMatrix_empty_zmod_one`, `FiniteField.isHadamard_sdsHadamardMatrix_zmod_five`, `Matrix.not_isHadamard_sdsHadamardMatrix_non_sds`: order-$4$, order-$12$, and negative sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Develops type-one group incidence matrices, two-set supplementary difference families, bordered Hadamard constructions, and Szekeres quartic-residue supplementary difference sets. (46 declarations; Wallis 1972; Goethals & Seidel 1970; Paley 1933)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Wallis 1972](https://doi.org/10.1007/bf01844498), *On supplementary difference sets*; [Goethals & Seidel 1970](https://doi.org/10.4153/cjm-1970-067-9), *Strongly Regular Graphs Derived from Combinatorial Designs*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*


### Type-II Matrix Equivalence, Generalized Tensor Products, and Association-Scheme Constructions

`PaperLib.Combinatorics.HadamardMatrix.TypeII` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/TypeII.lean) · 51 public theorems · 6 definitions · 984 lines

Flags: 1 formalization caveat

This module develops Type-II and complex Hadamard matrix constructions under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Type-II transpose and monomial equivalence**: `Matrix.IsTypeII.schurInv_transpose_mul`, `Matrix.IsTypeII.transpose`, and `Matrix.IsTypeIIEquiv` (equivalence relation, comparison with `Matrix.IsHadamardEquiv`, and invariance of `IsTypeII` and transpose).
2. **Generalized tensor products**: `Matrix.genTensorProd` and `Matrix.genTensorProdLeft` on `I × Λ`, Kronecker specialization, transpose duality, and closure of `Matrix.IsTypeII` and `Matrix.IsHadamard`.
3. **Pairwise-ratio polynomials and reconstruction**: `Matrix.pairRatioSum`, `Matrix.triRatioPoly`, `Matrix.quadRatioPoly` (`Matrix.quadRatioPoly_eq_det`), vanishing laws, rational reconstruction (`Matrix.pairRatioSum_iff_ratioFormula` and `Matrix.pairRatioSum_iff_ratioFormula_of_lt`), and `Matrix.norm_eq_of_pairRatioSum`.
4. **Bose–Mesner criteria and witnesses**: `typeII_sum_adj_iff`, `isHadamard_of_typeII_sum_adj_of_norm_eq_one`, and `exists_smul_isHadamard_of_typeII_sum_adj` in `IsSymmAssociationScheme.IsPrimitiveIdempotentBasis`, plus concrete witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTypeII.schurInv_transpose_mul_of_ne_zero`, `IsTypeII.schurInv_transpose_mul`, `IsTypeII.transpose_of_ne_zero`, `IsTypeII.transpose`, `isTypeII_transpose_iff_of_ne_zero`, `isTypeII_transpose_iff`, `IsTypeIIEquiv`, `isTypeIIEquiv_def`, `isTypeIIEquiv_iff`, `IsTypeIIEquiv.refl`, `IsTypeIIEquiv.symm`, `IsTypeIIEquiv.trans`, `equivalence_isTypeIIEquiv`, `IsHadamardEquiv.isTypeIIEquiv`, `IsTypeIIEquiv.isTypeII`, `IsTypeIIEquiv.isTypeII_iff`, `IsTypeIIEquiv.transpose`, `isTypeIIEquiv_transpose_iff`, `genTensorProd`, `genTensorProd_def`, `genTensorProd_apply`, `genTensorProd_const`, `genTensorProdLeft`, `genTensorProdLeft_def`, `genTensorProdLeft_apply`, `genTensorProdLeft_const`, `genTensorProdLeft_transpose`, `genTensorProd_transpose`, `IsTypeII.genTensorProd`, `IsTypeII.genTensorProdLeft`, `IsHadamard.genTensorProd`, `IsHadamard.genTensorProdLeft`, `pairRatioSum`, `pairRatioSum_def`, `pairRatioSum_apply`, `pairRatioSum_comm`, `pairRatioSum_self`, `pairRatioSum_smul`, `triRatioPoly`, `triRatioPoly_def` …

**Literature-linked results**

- *theorem, exact match* — Develops Type-II matrix monomial equivalence, generalized tensor products, pairwise-ratio polynomials and rational reconstruction, and Bose-Mesner idempotent criteria for Type-II and complex Hadamard matrices. (51 declarations; Chan & Godsil 2010; Tadej & Życzkowski 2006)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Chan & Godsil 2010](https://doi.org/10.1007/s00493-010-2329-1), *Type-II matrices and combinatorial structures*; [Tadej & Życzkowski 2006](https://doi.org/10.1007/s11080-006-8220-2), *A Concise Guide to Complex Hadamard Matrices*


### Weighing Matrices and Skew-Hadamard Matrices

`PaperLib.Combinatorics.HadamardMatrix.WeighingMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/HadamardMatrix/WeighingMatrix.lean) · 40 public theorems · 4 definitions · 643 lines

This module defines real/ring-valued weighing matrices `Matrix.IsWeighingMatrix` of weight `k` over a finite index type `n` and skew-Hadamard matrices `Matrix.IsSkewHadamard`, and establishes their foundational structural theory:

1. **Weighing matrices (`Matrix.IsWeighingMatrix`)**: a square matrix `W : Matrix n n R` over a ring `R` has weight `k : ℕ` if every entry belongs to `{-1, 0, 1}` and `W * Wᵀ = (k : R) • 1`. Basic closure under negation, reindexing, submatrix equivalences, block-diagonal direct sums (`Matrix.fromBlocks`), Kronecker products (`Matrix.kronecker`), integer ring casts, and characterizations of the `1 × 1`, `0 × 0`, and Sylvester `2 × 2` weighing matrices.
2. **Characteristic-zero domain properties**: column orthogonality `Wᵀ * W = (k : R) • 1`, transpose closure, row and column squared-sum identities `∑ j, (W i j)^2 = k`, row/column support cardinality, weight bound `k ≤ Fintype.card n`, and the exact equivalence between weight-`card n` weighing matrices and Hadamard matrices (`Matrix.IsHadamard`).
3. **Skew-Hadamard matrices (`Matrix.IsSkewHadamard`) and doubling**: Hadamard matrices satisfying `H + Hᵀ = 2 • 1`, diagonal `1` and off-diagonal skew-symmetry, passing to weight-`(n - 1)` weighing matrices `H - 1`, construction from skew-conference matrices `1 + S`, and the order-doubling construction `H' = [[H, H], [-Hᵀ, Hᵀ]]`.
4. **Sharpness and concrete witnesses**: concrete order-`4` skew-Hadamard and `W(4, 3)` witnesses together with negative witnesses showing failure of orthogonality and skew-symmetry.

**Main declarations**

- `Matrix.IsWeighingMatrix`, `Matrix.isWeighingMatrix_def`, `Matrix.isWeighingMatrix_iff`, `Matrix.IsWeighingMatrix.apply_mem`, `Matrix.IsWeighingMatrix.mul_transpose`, `Matrix.IsWeighingMatrix.apply_sq_eq_zero_or_one`, `Matrix.IsWeighingMatrix.neg`, `Matrix.IsWeighingMatrix.reindex`, `Matrix.isWeighingMatrix_submatrix_equiv_iff`, `Matrix.isWeighingMatrix_one`, `Matrix.isWeighingMatrix_zero`, `Matrix.IsWeighingMatrix.fromBlocks_zero`, `Matrix.IsWeighingMatrix.map_intCast`, `Matrix.IsWeighingMatrix.kronecker`: definition and ring/semiring API for weighing matrices.
- `Matrix.IsWeighingMatrix.transpose_mul`, `Matrix.IsWeighingMatrix.transpose`, `Matrix.isWeighingMatrix_transpose_iff`, `Matrix.IsWeighingMatrix.row_sq_sum_eq`, `Matrix.IsWeighingMatrix.col_sq_sum_eq`, `Matrix.IsWeighingMatrix.weight_le_card`, `Matrix.isWeighingMatrix_card_iff_isHadamard`, `Matrix.isWeighingMatrix_sylvesterTwoMatrix`: characteristic-zero orthogonality, weight bounds, and Hadamard equivalence.
- `Matrix.IsSkewHadamard`, `Matrix.isSkewHadamard_def`, `Matrix.isSkewHadamard_iff`, `Matrix.IsSkewHadamard.isHadamard`, `Matrix.IsSkewHadamard.skew_sum`, `Matrix.IsSkewHadamard.diag_eq_one`, `Matrix.IsSkewHadamard.offDiag_skew`, `Matrix.IsSkewHadamard.sub_one_isWeighingMatrix`, `Matrix.skewHadamardDouble`, `Matrix.skewHadamardDouble_def`, `Matrix.IsSkewHadamard.skewHadamardDouble`, `Matrix.isSkewHadamard_one_add_of_skew`: skew-Hadamard API, `H - 1` weighing matrices, and doubling.
- `Matrix.skewHadamardFour`, `Matrix.isSkewHadamard_skewHadamardFour`, `Matrix.isWeighingMatrix_skewHadamardFour_sub_one`, `Matrix.not_isWeighingMatrix_ones_fin_four`, `Matrix.not_isSkewHadamard_hadamardFour`: concrete positive and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Defines weighing matrices and skew-Hadamard matrices, establishing algebraic closure properties, characteristic-zero column orthogonality and weight bounds, passing from skew-Hadamard to weighing matrices, and skew-Hadamard order doubling. (40 declarations; Koukouvinos & Seberry 1997; Goethals & Seidel 1967)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Koukouvinos & Seberry 1997](https://doi.org/10.1016/s0378-3758(96)00172-3), *Weighing matrices and their applications*; [Goethals & Seidel 1967](https://doi.org/10.4153/cjm-1967-091-8), *Orthogonal Matrices with Zero Diagonal*


