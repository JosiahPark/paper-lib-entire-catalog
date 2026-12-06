# Num

Area `PaperLib.Data.Num` of DeepMind's PaperLib: 6 modules, 344 public theorems, 50 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 39 | PosNum Subtraction, Conversions, Binary Logarithm & Monotone Maximum |
| `CalkinWilfSternBrocot/RationalTreeBijection` | 82 | Calkin–Wilf and Stern–Brocot Bijections with Positive Rationals |
| `LinearCongSquarefreeInterop/SquarefreeCongruenceBridge` | 52 | Linear Congruence Floor-Remainders and Squarefree CRT Quadratic Residues |
| `Sqrt` | 23 | Binary Integer Square Roots on `PosNum` |
| `SteinGcd` | 20 | Stein's Binary GCD and Positive-Integer Bézout Identity |
| `ZeckendorfBalancedTernary/ZeckendorfTernaryKaratsuba` | 128 | Zeckendorf, Balanced Ternary, and Binary Karatsuba Foundations |

### PosNum Subtraction, Conversions, Binary Logarithm & Monotone Maximum

`PaperLib.Data.Num.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Num/Basic.lean) · 39 public theorems · 3 definitions · 490 lines

Flags: 2 formalization caveats

This module supplies foundational bridges and binary search primitives for `PosNum` complementing `Mathlib.Data.Num.Lemmas` and `Mathlib.Data.Num.ZNum`:

1. **Subtraction bridges**: totalized `1`-clamping on `a ≤ b` (`PaperLib.PosNum.sub_of_le`, `PaperLib.PosNum.sub_self`), exact natural-number and `AddGroupWithOne` cast laws guarded by `b < a` (`PaperLib.PosNum.sub_to_nat_of_lt`, `PaperLib.PosNum.cast_sub_of_lt`), and order and cancellation laws (`PaperLib.PosNum.sub_lt_self_of_lt`, `PaperLib.PosNum.add_sub_cancel_of_lt`, `PaperLib.PosNum.sub_add_cancel_of_lt`, `PaperLib.PosNum.sub_one_eq_pred`).
2. **`ofNat` / `cast` bridges**: round-trip and monotonicity lemmas for `PosNum.ofNatSucc` and `PosNum.ofNat` (`PaperLib.PosNum.ofNatSucc_to_nat`, `PaperLib.PosNum.ofNat_to_nat`, `PaperLib.PosNum.ofNat_cast`, `PaperLib.PosNum.ofNat_eq_iff`, `PaperLib.PosNum.ofNat_lt_ofNat`, `PaperLib.PosNum.ofNat_le_ofNat`, `PaperLib.PosNum.ofNat_add`, `PaperLib.PosNum.ofNat_mul`).
3. **Binary logarithm and power-of-2 left-shifts**: structural binary logarithm `PaperLib.PosNum.log`, its identification with `Nat.log 2` (`PaperLib.PosNum.log_eq_natLog`) and `PosNum.natSize - 1` (`PaperLib.PosNum.log_add_one_eq_natSize`), sharp power-of-2 bounds (`PaperLib.PosNum.two_pow_log_le`, `PaperLib.PosNum.lt_two_pow_log_succ`), and power-of-2 shift bridges (`PaperLib.PosNum.shiftl_one_to_nat`, `PaperLib.PosNum.one_shiftl_log_le`, `PaperLib.PosNum.lt_one_shiftl_log_succ`).
4. **Monotone binary interval search**: bisection search `PaperLib.PosNum.monMaxAux` and `PaperLib.PosNum.monMax` on `PosNum` for downward-closed Boolean predicates `wf : PosNum → Bool` satisfying `wf 1 = true` and `wf ((1 : PosNum) <<< n) = false`, together with its correctness, maximality, and uniqueness characterization.

**Main definitions**

- `PaperLib.PosNum.log`: structural binary floor logarithm on `PosNum`.
- `PaperLib.PosNum.monMaxAux`, `PaperLib.PosNum.monMax`: monotone binary interval search on `PosNum`.

**Main results**

- `PaperLib.PosNum.sub_of_le`, `PaperLib.PosNum.sub_self`, `PaperLib.PosNum.sub_to_nat_of_lt`, `PaperLib.PosNum.cast_sub_of_lt`, `PaperLib.PosNum.sub_lt_self_of_lt`, `PaperLib.PosNum.add_sub_cancel_of_lt`, `PaperLib.PosNum.sub_add_cancel_of_lt`, `PaperLib.PosNum.sub_one_eq_pred`: subtraction API for `PosNum`.
- `PaperLib.PosNum.ofNatSucc_to_nat`, `PaperLib.PosNum.ofNat_zero`, `PaperLib.PosNum.ofNat_one`, `PaperLib.PosNum.ofNat_to_nat`, `PaperLib.PosNum.ofNat_cast`, `PaperLib.PosNum.ofNat_eq_iff`, `PaperLib.PosNum.ofNat_lt_ofNat`, `PaperLib.PosNum.ofNat_le_ofNat`, `PaperLib.PosNum.ofNat_add`, `PaperLib.PosNum.ofNat_mul`: conversion bridges between `ℕ` and `PosNum`.
- `PaperLib.PosNum.log_def`, `PaperLib.PosNum.log_eq_natLog`, `PaperLib.PosNum.log_add_one_eq_natSize`, `PaperLib.PosNum.two_pow_log_le`, `PaperLib.PosNum.lt_two_pow_log_succ`, `PaperLib.PosNum.shiftl_one_to_nat`, `PaperLib.PosNum.one_shiftl_log_le`, `PaperLib.PosNum.lt_one_shiftl_log_succ`: binary logarithm and left-shift API.
- `PaperLib.PosNum.monMax_def`, `PaperLib.PosNum.monMax_spec`, `PaperLib.PosNum.lt_monMax_false`, `PaperLib.PosNum.eq_monMax_of_spec`: monotone binary interval search correctness and uniqueness.

**Sources**: [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*; Knuth 1997, *The Art of Computer Programming. Vol. 1: Fundamental Algorithms*


### Calkin–Wilf and Stern–Brocot Bijections with Positive Rationals

`PaperLib.Data.Num.CalkinWilfSternBrocot.RationalTreeBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Num/CalkinWilfSternBrocot/RationalTreeBijection.lean) · 82 public theorems · 17 definitions · 1,120 lines

This module develops the unified `SL₂(ℕ)` matrix theory of the Stern–Brocot and Calkin–Wilf binary trees over canonical `PosNum` and `{q : ℚ // 0 < q}` carriers, proving all results unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.Num.CalkinWilfSternBrocot.LRStep`: binary tree step alphabet (`L` and `R`), with equivalence `lrStepEquivBool : LRStep ≃ Bool` and path bijection `posNumEquivPath : PosNum ≃ List LRStep`.
- `PaperLib.Data.Num.CalkinWilfSternBrocot.sl2MatL`, `sl2MatR`, and `sl2PathMatrix`: the monoid homomorphism from `List LRStep` into unimodular `2 × 2` matrices over `ℕ`.
- `PaperLib.Data.Num.CalkinWilfSternBrocot.sternBrocotPair` and `sternBrocotEval`: the mediant numerator-denominator pair and positive rational value of a Stern–Brocot path, together with the in-order path order `lrPathLt`.
- `PaperLib.Data.Num.CalkinWilfSternBrocot.calkinWilfPair` and `calkinWilfEval`: the breadth-first Calkin–Wilf enumeration indexed by `PosNum`.
- `PaperLib.Data.Num.CalkinWilfSternBrocot.euclidDescentPosNum`: explicit Euclidean subtraction descent inverse on coprime positive pairs.

**Main results**

- `PaperLib.Data.Num.CalkinWilfSternBrocot.sternBrocotMediant_coprime_detOne`: every path matrix has integer determinant `1` and yields a strictly positive coprime mediant pair.
- `PaperLib.Data.Num.CalkinWilfSternBrocot.sternBrocotEval_strictMono`: strict in-order monotonicity of the Stern–Brocot tree.
- `PaperLib.Data.Num.CalkinWilfSternBrocot.calkinWilfEval_pathToPosNum`: exact path-reversal duality between Calkin–Wilf and Stern–Brocot at every tree level.
- `PaperLib.Data.Num.CalkinWilfSternBrocot.calkinWilfPosNumPosRatEquiv` and `sternBrocotPathPosRatEquiv`: explicit bijections with `{q : ℚ // 0 < q}`.
- `PaperLib.Data.Num.CalkinWilfSternBrocot.calkinWilfPair_eq_fusc` and `calkinWilfEval_eq_fusc_div`: Stern's diatomic (`PaperLib.Nat.fusc`) ratio representation `PaperLib.Nat.fusc n / PaperLib.Nat.fusc (n + 1)` of the Calkin–Wilf enumeration.
- `PaperLib.Data.Num.CalkinWilfSternBrocot.newmanRecurrence_calkinWilf_nextRat`: Moshe Newman's loopless successor formula `x_{n+1} = (2 ⌊x_n⌋ + 1 - x_n)⁻¹`.

**Sources**: [Calkin & Wilf 2000](https://doi.org/10.1080/00029890.2000.12005205), *Recounting the Rationals*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Stern 1858](https://doi.org/10.1515/crll.1858.55.193), *Ueber eine zahlentheoretische Funktion*


### Linear Congruence Floor-Remainders and Squarefree CRT Quadratic Residues

`PaperLib.Data.Num.LinearCongSquarefreeInterop.SquarefreeCongruenceBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Num/LinearCongSquarefreeInterop/SquarefreeCongruenceBridge.lean) · 52 public theorems · 0 definitions · 1,019 lines

This module builds an interoperability bridge connecting rational floor-remainder canonicalization for integer linear congruences (`PaperLib.Data.Int.LinearCongruence`), signed squarefree decompositions and modular square cancellation (`PaperLib.Data.Int.SquarefreeDecomposition`), and Chinese Remainder Theorem (CRT) prime-power decompositions of `ZMod`. All public results live in `PaperLib.Data.FinsetCRTCoverSqfreeInterop` and are proved under standard Lean axioms.

**Main definitions**

- This module introduces no new definitions; it provides interoperability theorems over `Int.linearCongruenceSolutions`, `Int.minLinearCongruenceSol`, `PaperLib.Int.squarefreeCore`, `PaperLib.Int.squareRootPart`, `PaperLib.Int.IsSquarefreeDecomp`, and `ZMod`.

**Main results**

- ### Floor-Quotient Remainder Canonicalization for Linear Congruences and `ZMod`
- `PaperLib.Data.FinsetCRTCoverSqfreeInterop.sub_mul_floorRatDiv_mem_Ico` and `sub_mul_floorRatDiv_mem_Icc`: canonical interval membership of the rational floor-remainder `x - k * ⌊(x : ℚ) / (k : ℚ)⌋`.
- `PaperLib.Data.FinsetCRTCoverSqfreeInterop.linear_emod_sub_mul_floorRatDiv_eq`, `linearCongruenceSolutions_sub_mul_floorRatDiv`, `minLinearCongruenceSol_sub_mul_floorRatDiv`, and `floorRatDiv_emod_linearCongruence_canon_simp`: invariance and canonical filter simplification for `Int.linearCongruenceSolutions` and `Int.minLinearCongruenceSol`.
- `PaperLib.Data.FinsetCRTCoverSqfreeInterop.minLinearCongruenceSol_eq_sub_mul_floorRatDiv`, `minLinearCongruenceSol_eq_gcdA_sub_mul_floorRatDiv_of_gcd_eq_one`, `minLinearCongruenceSol_eq_mul_sub_floorRatDiv_of_bezout`, and `sub_mul_floorRatDiv_mem_linearCongruenceSolutions_iff`: explicit floor-remainder formulas for minimal nonnegative solutions and solution membership.
- `PaperLib.Data.FinsetCRTCoverSqfreeInterop.zmod_val_eq_sub_mul_floorRatDiv`, `zmod_val_mem_Ico`, and `zmod_intCast_sub_mul_floorRatDiv`: exact bridge between `ZMod.val` of an integer cast and rational floor-remainders in `Finset.Ico`.
- ### General Modulus Square-Class Cancellation and Signed Squarefree-Core Reductions
- `PaperLib.Data.FinsetCRTCoverSqfreeInterop.isSquare_mul_sq_iff_of_isUnit`, `isSquare_intCast_iff_of_mul_sq_eq_of_isUnit`, and `isSquare_intCast_iff_of_mul_sq_eq_of_gcd_eq_one`: unit-square cancellation over arbitrary commutative monoids and arbitrary `ZMod m`.
- `PaperLib.Data.FinsetCRTCoverSqfreeInterop.isSquare_intCast_iff_modEq_sq` and `isSquare_intCast_iff_exists_linear_witness_of_gcd_eq_one`: characterization of modular squares via `Int.ModEq` and constructive linear-congruence inversion via `Int.minLinearCongruenceSol`.
- `PaperLib.Data.FinsetCRTCoverSqfreeInterop.isSquare_intCast_iff_squarefreeCore_of_coprime`, `isSquare_intCast_iff_of_isSquarefreeDecomp`, and `isSquare_intCast_eq_of_squarefree_mul_sq_eq`: signed squarefree-core reduction of quadratic residue classes.
- `PaperLib.Data.FinsetCRTCoverSqfreeInterop.isSquare_intCast_emod_twelve_eq_five_prime_dvd` and `isSquare_neg_three_of_dvd_sq_add_three_mul_sq`: applications to `d % 12 = 5` and coprime binary norms `a ^ 2 + 3 * b ^ 2`.
- ### CRT and Prime-Power Factorization of Square-Class Solvability
- `PaperLib.Data.FinsetCRTCoverSqfreeInterop.isSquare_ringEquiv_prod_iff` and `isSquare_ringEquiv_pi_iff`: transport of `IsSquare` across product and dependent-product ring equivalences.
- `PaperLib.Data.FinsetCRTCoverSqfreeInterop.isSquare_zmod_mul_iff_of_coprime`, `isSquare_intCast_mul_iff_of_coprime`, `isSquare_intCast_prod_iff_of_pairwise_coprime`, `isSquare_intCast_finsetProd_iff_of_pairwise_coprime`, and `isSquare_intCast_iff_forall_primeFactors`: binary, finite-product, `Finset`-product, and prime-power CRT splitting of `IsSquare`.
- `PaperLib.Data.FinsetCRTCoverSqfreeInterop.isSquare_intCast_squarefreeCore_crt_iff`, `squarefreeMulSq_crtQuadraticResidue_split_iff`, `exists_canonical_sq_modEq_of_coprime`, and `isSquare_intCast_iff_forall_primeFactors_of_squarefree_modulus`: unified signed squarefree-core and CRT prime-power quadratic residue splitting, constructive canonical CRT roots in `Finset.Ico 0 (m * n)`, and squarefree-modulus specialization.

**Literature-linked results**

- *theorem, close match* — Rational-floor canonical linear congruence solutions and CRT criteria for quadratic residues modulo products of coprime / squarefree moduli. (5 declarations; Ireland & Rosen 1990; Cohen 1993)

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Binary Integer Square Roots on `PosNum`

`PaperLib.Data.Num.Sqrt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Num/Sqrt.lean) · 23 public theorems · 2 definitions · 341 lines

This module constructs and verifies two binary integer square root algorithms on `PosNum`, complementing `PaperLib.Data.Num.Basic` and `Mathlib.Data.Nat.Sqrt`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.PosNum.sqrt`: bisection integer square root on `PosNum` via `PaperLib.PosNum.monMax`.
- `PaperLib.PosNum.fastSqrt`: two-bit structural recursive integer square root on `PosNum`.

**Main results**

- `PaperLib.PosNum.sqrt_def`, `PaperLib.PosNum.sqrt_one`: definitional expansion and base value of `PaperLib.PosNum.sqrt`.
- `PaperLib.PosNum.sqrt_mul_self_le`, `PaperLib.PosNum.lt_succ_sqrt_mul_self`, `PaperLib.PosNum.sqrt_to_nat_sq_le`, `PaperLib.PosNum.lt_succ_sqrt_to_nat_sq`, `PaperLib.PosNum.le_sqrt_iff_mul_self_le`, `PaperLib.PosNum.nat_le_sqrt_iff_mul_self_le`, `PaperLib.PosNum.lt_mul_self_of_sqrt_lt`, `PaperLib.PosNum.eq_sqrt_of_sq_bounds`, `PaperLib.PosNum.eq_sqrt_of_sq_lt_succ`, `PaperLib.PosNum.eq_sqrt_of_le_iff`, `PaperLib.PosNum.sqrt_to_nat`: specification, Galois adjunction, uniqueness, and `Nat.sqrt` bridge.
- `PaperLib.PosNum.fastSqrt_one`, `PaperLib.PosNum.fastSqrt_bit0_one`, `PaperLib.PosNum.fastSqrt_bit1_one`, `PaperLib.PosNum.fastSqrt_bit_bit`: base and two-bit recurrence equations for `PaperLib.PosNum.fastSqrt`.
- `PaperLib.PosNum.fastSqrt_mul_self_le`, `PaperLib.PosNum.lt_succ_fastSqrt_mul_self`, `PaperLib.PosNum.lt_mul_self_of_fastSqrt_lt`, `PaperLib.PosNum.fastSqrt_eq_sqrt`, `PaperLib.PosNum.fastSqrt_to_nat`, `PaperLib.PosNum.fastSqrt_bit1_lt`: correctness, agreement, and descent theorems.

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Stein's Binary GCD and Positive-Integer Bézout Identity

`PaperLib.Data.Num.SteinGcd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Num/SteinGcd.lean) · 20 public theorems · 2 definitions · 640 lines

This module constructs Josef Stein's division-free binary GCD algorithm directly on `PosNum`, establishes its exact equivalence with `Nat.gcd`, derives its divisibility and characterization laws, and proves a constructive four-way positive-integer Bézout identity inside `PosNum`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.PosNum.steinGcd`: Josef Stein's division-free binary GCD algorithm on `PosNum`.
- `PaperLib.PosNum.steinGcdBezout`: computable four-way positive-integer Bézout witness builder on `PosNum`.

**Main results**

- `PaperLib.PosNum.steinGcd_one_left`, `PaperLib.PosNum.steinGcd_one_right`, `PaperLib.PosNum.steinGcd_def`, `PaperLib.PosNum.steinGcd_bit0_bit0`, `PaperLib.PosNum.steinGcd_bit0_bit1`, `PaperLib.PosNum.steinGcd_bit1_bit0`, `PaperLib.PosNum.steinGcd_bit1_bit1`: equation API for `PaperLib.PosNum.steinGcd`.
- `PaperLib.PosNum.steinGcd_to_nat`, `PaperLib.PosNum.steinGcd_self`, `PaperLib.PosNum.steinGcd_dvd_left`, `PaperLib.PosNum.steinGcd_dvd_right`, `PaperLib.PosNum.dvd_steinGcd`, `PaperLib.PosNum.dvd_steinGcd_iff`, `PaperLib.PosNum.steinGcd_comm`, `PaperLib.PosNum.steinGcd_eq_left_iff_dvd`, `PaperLib.PosNum.steinGcd_eq_right_iff_dvd`, `PaperLib.PosNum.eq_steinGcd_of_dvd`: natural-number agreement, divisibility, and uniqueness laws.
- `PaperLib.PosNum.steinGcd_bezout`, `PaperLib.PosNum.steinGcd_bezout_diff_of_mul_left`, `PaperLib.PosNum.steinGcd_bezout_diff_of_mul_right`: constructive four-way positive-integer Bézout identity and witness extensions.

**Sources**: [Stein 1967](https://doi.org/10.1016/0021-9991(67)90047-2), *Computational problems associated with Racah algebra*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Zeckendorf, Balanced Ternary, and Binary Karatsuba Foundations

`PaperLib.Data.Num.ZeckendorfBalancedTernary.ZeckendorfTernaryKaratsuba` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Num/ZeckendorfBalancedTernary/ZeckendorfTernaryKaratsuba.lean) · 128 public theorems · 26 definitions · 1,369 lines

This module formalizes three discrete arithmetic foundations under standard Lean axioms:

1. **Zeckendorf representation and greedy subtraction** on `ℕ` and `Num`, bridging `Mathlib`'s `Nat.zeckendorf` and `List.IsZeckendorfRep` to existence-uniqueness, greedy subtraction step invariants, ascending-index representations `IsAscendingZeckendorf`, and binary `Num` evaluation.
2. **Canonical balanced ternary** (`{-1, 0, +1}` via `SignType`) in LSB-first order on `ℤ` and `ZNum`, establishing centered modulo-`3` encoding `toBalancedTernary`, digitwise negation, the trailing-nonzero canonicality predicate `IsCanonicalBalancedTernary`, and the equivalence `balancedTernary_signedInt_uniqueBijection`.
3. **Binary Karatsuba multiplication** on `Num` and `PosNum`, defining bit-level limb splitting `numSplit`, the non-clamping three-multiplication step `karatsubaSplitStep`, the full recursive multiplier `karatsubaMul` with width invariant `W(k) = 2^k + 2` (splitting at `2^k + 1`), operation counting `karatsubaMulWithOps`, the exact telescoping recurrence `T(k + 1) = 3 * T(k) + 8 * 2^k ≤ 17 * 3^k`, and the asymptotic `O(n^{\log_2 3})` bound.

**Main definitions**

- `IsAscendingZeckendorf`, `ascendingZeckendorf`, `ascendingZeckendorfEquiv`, `numZeckendorf`
- `balancedTernaryEval`, `IsCanonicalBalancedTernary`, `balancedTernaryNeg`, `toBalancedTernary`, `balancedTernaryEquiv`, `znumToBalancedTernary`, `balancedTernaryToZNum`, `znumBalancedTernaryEquiv`
- `numSplit`, `karatsubaSplitStep`, `karatsubaWidth`, `karatsubaMul`, `karatsubaLevelCost`, `karatsubaMulWithOps`, `karatsubaLevel`, `karatsubaMulOps`

**Main results**

- `zeckendorfRepresentation_existsUnique`, `zeckendorf_greedy_step`, `ascendingZeckendorf_existsUnique`, `numZeckendorf_existsUnique`, `numZeckendorf_lt_iff`
- `balancedTernary_signedInt_uniqueBijection`, `balancedTernary_existsUnique`, `balancedTernary_two_mul_abs_lt_pow`, `balancedTernary_pow_pred_succ_le_of_canonical`
- `karatsubaSplit_threeMuls_exactEval`, `karatsuba_subproblems_lt`, `karatsubaMul_eq_mul`, `karatsubaLevelCost_telescoping`, `karatsubaMulOps_le_const_mul_rpow`, `karatsubaMulOps_asymptotic_bound`

**Literature-linked results**

- *theorem, close match* — Uniqueness and greedy ascending Zeckendorf Fibonacci representations bridged to binary PosNum/Num. (5 declarations; Brown 1964; Carlitz, Scoville & Hoggatt 1972)
- *theorem, close match* — Karatsuba–Ofman divide-and-conquer binary integer multiplication reducing 4 recursive products to 3, with proven O(n^{log_2 3}) operation complexity bound. (7 declarations; Knuth 1981; Cormen, Leiserson, Rivest & Stein 2009)

**Sources**: [Brown 1964](https://doi.org/10.1080/00150517.1964.12431482), *Zeckendorf’s Theorem and Some Applications*; [Carlitz, Scoville & Hoggatt 1972](https://doi.org/10.1080/00150517.1972.12430967), *Fibonacci Representations*; [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*; Cormen, Leiserson, Rivest & Stein 2009, *Introduction to Algorithms*


