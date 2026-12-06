# Type B Stirling

Area `PaperLib.Combinatorics.TypeBStirling` of DeepMind's PaperLib: 7 modules, 240 public theorems, 30 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 67 | Type B Stirling Numbers, Type B Pochhammer Polynomials, and Stirling Inversion |
| `Generating` | 40 | Exponential Generating Series for Type B Stirling Numbers |
| `QStirling` | 49 | Type B $q$-Stirling Numbers of the Second Kind and $q$-Double Factorials |
| `SignedBell` | 25 | Type D Stirling Numbers and Type B Bell Numbers |
| `SignedEnumeration` | 8 | Enumeration of Signed Set Partitions and Zaslavsky's Identity |
| `SignedExtension` | 14 | Inductive Extension and Restriction of Signed Partitions |
| `SignedPartition` | 37 | Signed and Type D Finite Set Partitions |

### Type B Stirling Numbers, Type B Pochhammer Polynomials, and Stirling Inversion

`PaperLib.Combinatorics.TypeBStirling.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TypeBStirling/Basic.lean) · 67 public theorems · 7 definitions · 988 lines

This module develops the algebraic and enumerative theory of type B Stirling numbers of the second kind $S_B(n, k)$ (OEIS A039755), signless and signed type B Stirling numbers of the first kind $c_B(n, k)$ (OEIS A039758) and $s_B(n, k) = (-1)^{n - k} c_B(n, k)$, type B falling and rising Pochhammer polynomials $(X)_n^B$ and $[X]_n^B$, their polynomial basis expansions over arbitrary semirings and rings, two-sided type B Stirling orthogonality, bidirectional type B Stirling inversion over arbitrary additive commutative groups, and explicit `Module.Basis ℕ R R[X]` structures.

**Main declarations**

- `Nat.stirlingSecondB`: type B Stirling numbers of the second kind $S_B(n, k)$ with boundary, diagonal, and upper-triangular vanishing identities.
- `Nat.stirlingFirstB`, `Nat.signedStirlingFirstB`: signless and signed type B Stirling numbers of the first kind $c_B(n, k)$ and $s_B(n, k)$ with triangular recurrences and odd double-factorial column-zero evaluations.
- `descPochhammerB`, `ascPochhammerB`: type B falling and rising Pochhammer polynomials with monicity, degree, functoriality, and $X \mapsto -X$ sign-flip identities.
- `ascPochhammerB_eq_sum_stirlingFirstB`, `coeff_ascPochhammerB`, `descPochhammerB_eq_sum_signedStirlingFirstB`, `coeff_descPochhammerB`, `X_pow_eq_sum_stirlingSecondB_descPochhammerB`, `pow_eq_sum_stirlingSecondB_mul_descPochhammerB_eval`, `X_pow_eq_sum_stirlingSecondB_signed_ascPochhammerB`: polynomial basis transitions over general semirings and rings.
- `Nat.sum_stirlingSecondB_mul_signedStirlingFirstB`, `Nat.sum_signedStirlingFirstB_mul_stirlingSecondB`, `Nat.stirlingB_inversion_iff`: two-sided orthogonality and bidirectional linear inversion over any `AddCommGroup`.
- `Polynomial.descPochhammerBBasis`, `Polynomial.ascPochhammerBBasis`: `Module.Basis ℕ R R[X]` for the type B falling and rising Pochhammer polynomials over any ring $R$.
- `exists_stirlingB_inversion_witness_int`: concrete non-vacuity witness on `ℤ`.

**Literature-linked results**

- *theorem, close match* — Establishes type B Stirling recurrences, orthogonality and Stirling inversion relations, polynomial basis expansions, and closed-form boundary evaluations. (67 declarations; Reiner 1997; Armstrong 2009; Hsu & Shiue 1998; Benoumhani 1996)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Reiner 1997](https://doi.org/10.1016/s0012-365x(96)00365-2), *Non-crossing partitions for classical reflection groups*; [Armstrong 2009](https://doi.org/10.1090/s0065-9266-09-00565-1), *Generalized noncrossing partitions and combinatorics of Coxeter groups*; [Benoumhani 1996](https://doi.org/10.1016/0012-365x(95)00095-e), *On Whitney numbers of Dowling lattices*; [Hsu & Shiue 1998](https://doi.org/10.1006/aama.1998.0586), *A Unified Approach to Generalized Stirling Numbers*


### Exponential Generating Series for Type B Stirling Numbers

`PaperLib.Combinatorics.TypeBStirling.Generating` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TypeBStirling/Generating.lean) · 40 public theorems · 5 definitions · 620 lines

This module develops formal exponential generating series for signless type B Stirling numbers of the first kind $c_B(n, k)$ and type B Stirling numbers of the second kind $S_B(n, k)$ over arbitrary commutative $\mathbb{Q}$-algebras, establishes the radical and logarithmic series $(1 - 2X)^{1/2}$, $(1 - 2X)^{-1/2}$, and $-\frac{1}{2}\log(1 - 2X)$, and proves Sagan--Swanson Theorem 4.1(c) together with the companion exponential generating series formula for $S_B(n, k)$ via formal ODE uniqueness.

**Main declarations**

- `PowerSeries.stirlingFirstBPow`, `PowerSeries.stirlingSecondBPow`: formal exponential generating series $\sum_{n=0}^{\infty} \frac{c_B(n, k)}{n!} X^n$ and $\sum_{n=0}^{\infty} \frac{S_B(n, k)}{n!} X^n$.
- `PowerSeries.sqrtOneSubTwoX`, `PowerSeries.sqrtOneSubTwoX_sq`, `PowerSeries.sqrtOneSubTwoX_eq_posSqrt`: the formal binomial square root $(1 - 2X)^{1/2}$ and its identification with `PowerSeries.posSqrt (1 - 2 * X)`.
- `PowerSeries.invSqrtOneSubTwoX`, `PowerSeries.invSqrtOneSubTwoX_mul_sqrtOneSubTwoX`, `PowerSeries.one_sub_two_mul_X_mul_derivative_invSqrtOneSubTwoX`: the reciprocal square root $(1 - 2X)^{-1/2}$ and its first-order ODE.
- `PowerSeries.negHalfLogOneSubTwoX`, `PowerSeries.one_sub_two_mul_X_mul_derivative_negHalfLogOneSubTwoX`, `PowerSeries.subst_exp_negHalfLogOneSubTwoX`, `PowerSeries.subst_exp_neg_negHalfLogOneSubTwoX`: the series $-\frac{1}{2}\log(1 - 2X)$, its derivative identity, and exponential identities.
- `PowerSeries.one_sub_two_mul_X_mul_derivative_stirlingFirstBPow_zero`, `PowerSeries.one_sub_two_mul_X_mul_derivative_stirlingFirstBPow_succ`, `PowerSeries.stirlingFirstBPow_eq_inv_factorial_smul`, `PowerSeries.factorial_smul_stirlingFirstBPow`: formal ODEs and Sagan--Swanson Theorem 4.1(c), $\sum_{n=0}^{\infty} \frac{c_B(n, k)}{n!} X^n = \frac{1}{k!\sqrt{1 - 2X}} \left(-\frac{1}{2}\log(1 - 2X)\right)^k$.
- `PowerSeries.derivative_stirlingSecondBPow_succ`, `PowerSeries.stirlingSecondBPow_eq_inv_factorial_smul`, `PowerSeries.factorial_smul_stirlingSecondBPow`: formal ODE and exponential generating series $\sum_{n=0}^{\infty} \frac{S_B(n, k)}{n!} X^n = \frac{1}{k!} e^X \left(\frac{e^{2X} - 1}{2}\right)^k$.
- `PowerSeries.exists_stirlingB_generating_witness`: non-vacuity witness on `ℚ⟦X⟧`.

**Literature-linked results**

- *theorem, close match* — Proves power-series compositional identities, derivative recurrences, and explicit exponential generating function formulas for type B Stirling numbers. (40 declarations; Hsu & Shiue 1998; Sagan & Swanson 2024)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Hsu & Shiue 1998](https://doi.org/10.1006/aama.1998.0586), *A Unified Approach to Generalized Stirling Numbers*; [Sagan & Swanson 2024](https://doi.org/10.1016/j.ejc.2023.103899), *q-Stirling numbers in type B*


### Type B $q$-Stirling Numbers of the Second Kind and $q$-Double Factorials

`PaperLib.Combinatorics.TypeBStirling.QStirling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TypeBStirling/QStirling.lean) · 49 public theorems · 5 definitions · 509 lines

This module develops the ordered classical type B Stirling numbers of the second kind $S_B^o(n, k) = (2k)!!\, S_B(n, k)$, characteristic-free $q$-double factorials $[m]_q!!$ over arbitrary semirings, the Sagan--Swanson type B $q$-Stirling numbers of the second kind $S_B[n, k]$ and their ordered counterparts $S_B^o[n, k] = [2k]_q!!\, S_B[n, k]$, universal polynomials $S_{B, X}[n, k] \in A[X]$ and integer coefficient nonnegativity, specializations at $q = 1$ and $q = 0$, and the Sagan--Swanson odd $q$-integer power expansion over commutative rings.

**Main declarations**

- `Nat.orderedStirlingSecondB`: ordered type B Stirling numbers of the second kind $S_B^o(n, k) = (2k)!!\, S_B(n, k) = 2^k k!\, S_B(n, k)$, with boundary, diagonal, vanishing, and triangular recurrence identities.
- `QAnalogue.qDoubleFactorial`: characteristic-free $q$-double factorials $[m]_q!!$ over any semiring, with two-step recurrence, homomorphism preservation, and $q = 1$ specialization to `Nat.doubleFactorial`.
- `QAnalogue.qStirlingSecondB`, `QAnalogue.polyQStirlingSecondB`: Sagan--Swanson type B $q$-Stirling numbers of the second kind $S_B[n, k]$ over any semiring and their universal polynomials $S_{B, X}[n, k] \in A[X]$, with specializations at $q = 1$ (`Nat.stirlingSecondB`) and $q = 0$ (`Nat.choose`) and integer coefficient nonnegativity `QAnalogue.coeff_polyQStirlingSecondB_nonneg`.
- `QAnalogue.orderedQStirlingSecondB`: ordered type B $q$-Stirling numbers of the second kind $S_B^o[n, k] = [2k]_q!!\, S_B[n, k]$, with $q = 1$ specialization and triangular $q$-recurrence `QAnalogue.orderedQStirlingSecondB_succ_succ`.
- `QAnalogue.pow_eq_sum_qStirlingSecondB`, `QAnalogue.qInt_two_mul_add_one_pow_eq_sum_qStirlingSecondB`: Sagan--Swanson odd $q$-integer power expansions over any commutative ring.

**Literature-linked results**

- *theorem, close match* — Establishes recurrences, q=1 specializations, odd q-integer power expansion identities, and separation witnesses between type B q-Stirling variants. (49 declarations; Gould 1961; Wachs & White 1991; Sagan & Swanson 2024)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Gould 1961](https://doi.org/10.1215/s0012-7094-61-02826-5), *The q-Stirling numbers of first and second kinds*; [Wachs & White 1991](https://doi.org/10.1016/0097-3165(91)90020-h), *p, q-Stirling numbers and set partition statistics*; [Sagan & Swanson 2024](https://doi.org/10.1016/j.ejc.2023.103899), *q-Stirling numbers in type B*


### Type D Stirling Numbers and Type B Bell Numbers

`PaperLib.Combinatorics.TypeBStirling.SignedBell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TypeBStirling/SignedBell.lean) · 25 public theorems · 4 definitions · 859 lines

This module develops the type D Stirling numbers of the second kind `Nat.stirlingSecondD`, proves Suter's identity $S_D(n, k) + n \cdot 2^{n - 1 - k} S(n - 1, k) = S_B(n, k)$ together with its exponential generating series, introduces the type B Bell (Dowling) numbers `Nat.bellB`, proves Dowling's binomial recurrence, derives both the formal and convergent exponential generating series for $B_n^B$ and its Dobiński-type series representation, and establishes a concrete non-vacuity witness on $\{-2, -1, 0, 1, 2\}$.

**Main declarations**

- `Nat.stirlingSecondD`, `Nat.stirlingSecondD_add_eq_stirlingSecondB`, `Nat.cast_stirlingSecondD_int`: type D Stirling numbers of the second kind $S_D(n, k)$ and Suter's identity.
- `PowerSeries.stirlingSecondDPow`, `PowerSeries.stirlingSecondDPow_eq_inv_factorial_smul`: formal exponential generating series of $S_D(n, k)$ over any commutative $\mathbb{Q}$-algebra.
- `Nat.bellB`, `Nat.bellB_eq_sum_stirlingSecondB`, `Nat.bellB_succ`: type B Bell numbers $B_n^B$ and Dowling's binomial recurrence.
- `PowerSeries.egf_bellB`, `Complex.hasSum_bellB_div_factorial`, `Real.hasSum_bellB_div_factorial`, `Real.hasSum_bellB_dobinski`, `Real.bellB_eq_exp_neg_half_tsum`: formal and analytic exponential generating series and Dobiński formula for $B_n^B$.
- `Finpartition.exists_signed_and_typeD_witness`: concrete non-vacuity and separation witness on $\{-2, -1, 0, 1, 2\}$.

**Literature-linked results**

- *theorem, close match* — Proves Suter's identity relating type B and type D Stirling numbers, exponential generating functions, and Dobinski-type infinite series formulas for type B Bell numbers. (25 declarations; Zaslavsky 1982; Benoumhani 1996; Cheon & Jung 2012; Milne 1978)

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Benoumhani 1996](https://doi.org/10.1016/0012-365x(95)00095-e), *On Whitney numbers of Dowling lattices*; [Milne 1978](https://doi.org/10.2307/1998858), *A q-Analog of Restricted Growth Functions, Dobinski's Equality, and Charlier Polynomials*; [Cheon & Jung 2012](https://doi.org/10.1016/j.disc.2012.04.001), *r-Whitney numbers of Dowling lattices*


### Enumeration of Signed Set Partitions and Zaslavsky's Identity

`PaperLib.Combinatorics.TypeBStirling.SignedEnumeration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TypeBStirling/SignedEnumeration.lean) · 8 public theorems · 0 definitions · 612 lines

This module establishes the bijective enumeration of signed finite set partitions on the symmetric integer intervals $\{-n, \dots, n\} \subseteq \mathbb{Z}$ by type B Stirling numbers of the second kind $S_B(n, k)$, stratifies them by their positive zero-block `Finpartition.posZeroBlock`, and deduces Zaslavsky's binomial identity expressing $S_B(n, k)$ in terms of classical Stirling numbers of the second kind $S(i, k)$.

**Main declarations**

- `Finpartition.card_isSigned_pairedBlockCount_eq`, `Finpartition.card_isSigned_card_parts_eq`: enumeration of signed partitions of `Finset.signedIcc n` with $k$ opposite block pairs (equivalently $2k + 1$ total blocks) by $S_B(n, k)$.
- `Finpartition.card_isSigned_posZeroBlock_eq`, `Finpartition.card_isSigned_posZeroBlock_empty`: enumeration of signed partitions with prescribed positive zero-block $I \subseteq \{1, \dots, n\}$ by $2^{n - |I| - k} S(n - |I|, k)$.
- `Finpartition.card_isSigned_posZeroBlock_card_one`, `Finpartition.card_isSigned_posZeroBlock_card_one_total`: count of signed partitions whose zero-block contains a unique positive element.
- `Nat.stirlingSecondB_eq_sum_range_choose_stirlingSecond`, `Nat.stirlingSecondB_eq_sum_Icc_choose_stirlingSecond`: Zaslavsky's binomial expansion of $S_B(n, k)$ in terms of classical Stirling numbers of the second kind.

**Literature-linked results**

- *theorem, close match* — Establishes bijective cardinality formulas enumerating signed set partitions by zero-block and paired-block counts, proving Zaslavsky's identity expressing type B Stirling numbers via classical Stirling numbers. (8 declarations; Zaslavsky 1981; Zaslavsky 1982; Benoumhani 1996)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Zaslavsky 1981](https://doi.org/10.1080/00029890.1981.11995201), *The Geometry of Root Systems and Signed Graphs*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Benoumhani 1996](https://doi.org/10.1016/0012-365x(95)00095-e), *On Whitney numbers of Dowling lattices*


### Inductive Extension and Restriction of Signed Partitions

`PaperLib.Combinatorics.TypeBStirling.SignedExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TypeBStirling/SignedExtension.lean) · 14 public theorems · 3 definitions · 775 lines

This module defines the two canonical inductive operations extending a signed partition of `Finset.signedIcc n` to `Finset.signedIcc (n + 1)` — adjoining the singleton pair $\{\{n + 1\}, \{-(n + 1)\}\}$ (`Finpartition.extendSignedPair`) or inserting $n + 1$ into a chosen block $C$ and $-(n + 1)$ into $-C$ (`Finpartition.extendSignedBlock`) — and proves the filtered inductive cardinality decomposition `Finpartition.card_isSigned_succ_filter`.

**Main declarations**

- `Finpartition.extendSignedPair`, `Finpartition.parts_extendSignedPair`, `Finpartition.isSigned_extendSignedPair`, `Finpartition.restrict_extendSignedPair`, `Finpartition.pairedBlockCount_extendSignedPair`, `Finpartition.posZeroBlock_extendSignedPair`: adjoining the opposite singleton pair $\{\{n + 1\}, \{-(n + 1)\}\}$ to a signed partition.
- `Finpartition.extendSignedBlock`, `Finpartition.isSigned_extendSignedBlock`, `Finpartition.restrict_extendSignedBlock`, `Finpartition.pairedBlockCount_extendSignedBlock`, `Finpartition.posZeroBlock_extendSignedBlock_part_zero`, `Finpartition.posZeroBlock_extendSignedBlock_of_ne`: inserting $n + 1$ and $-(n + 1)$ into a pair of blocks $\{C, -C\}$ of a signed partition.
- `Finpartition.isSigned_restrict_signedIcc`: closure of signed partitions under restriction from `Finset.signedIcc (n + 1)` to `Finset.signedIcc n`.
- `Finpartition.card_isSigned_succ_filter`: filtered cardinality splitting of signed partitions of `Finset.signedIcc (n + 1)` into singleton-pair extensions and block insertions.

**Literature-linked results**

- *theorem, close match* — Proves preservation of signed partition invariants, restriction inversions, and cardinality recurrences matching type B Stirling numbers. (14 declarations; Zaslavsky 1982; Reiner 1997)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Reiner 1997](https://doi.org/10.1016/s0012-365x(96)00365-2), *Non-crossing partitions for classical reflection groups*


### Signed and Type D Finite Set Partitions

`PaperLib.Combinatorics.TypeBStirling.SignedPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TypeBStirling/SignedPartition.lean) · 37 public theorems · 6 definitions · 377 lines

This module develops the combinatorial carrier of signed (type B) and type D finite set partitions on finite sets equipped with an involutive negation and a distinguished zero element, together with the symmetric integer interval $\{-n, \dots, n\} \subseteq \mathbb{Z}$.

**Main declarations**

- `Finset.negMap`, `Finset.signedIcc`: elementwise negation of finite sets under an involutive negation and the symmetric integer interval $\{-n, \dots, n\} \subseteq \mathbb{Z}$.
- `Finpartition.IsSigned`, `Finpartition.pairedBlockCount`, `Finpartition.posZeroBlock`, `Finpartition.IsTypeD`: universe-polymorphic predicates and block statistics for signed (type B) and type D finite set partitions.
- `Finpartition.IsSigned.card_parts_eq_two_mul_pairedBlockCount_add_one`, `Finpartition.IsSigned.pairedBlockCount_eq_iff`: parity and total-block-count formulas for signed finite set partitions.
- `Finpartition.posZeroBlock_subset_Icc`: inclusion of the positive zero-block of a partition of `Finset.signedIcc n` into $\{1, \dots, n\}$.

**Literature-linked results**

- *theorem, close match* — Establishes involutive block pairing properties, zero-block invariance, and inclusion of type D partitions within signed type B partitions. (37 declarations; Zaslavsky 1982; Zaslavsky 1981; Cheon & Jung 2012)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Zaslavsky 1981](https://doi.org/10.1080/00029890.1981.11995201), *The Geometry of Root Systems and Signed Graphs*; [Reiner 1997](https://doi.org/10.1016/s0012-365x(96)00365-2), *Non-crossing partitions for classical reflection groups*; [Cheon & Jung 2012](https://doi.org/10.1016/j.disc.2012.04.001), *r-Whitney numbers of Dowling lattices*


