# Nat

Area `PaperLib.Data.Nat` of DeepMind's PaperLib: 25 modules, 1,276 public theorems, 119 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryProduct` | 28 | Binary Support Bijections and Dyadic Power-Product Regrouping |
| `BoustrophedonPairing` | 71 | Boustrophedon (Serpentine) Pairing and Coprime Rational Enumerations |
| `CantorPairing` | 63 | Cantor Diagonal Pairing, Order Rigidity, and Coordinate Slices |
| `ChooseParity` | 13 | Binary Lucas Parity of Binomial Coefficients and Odd-Binomial Supports |
| `CusickConjecture` | 31 | Binary Carry-Stop Periodicity, Natural Density, and Cusick's Digit-Sum Conjecture |
| `CycleFreq/Basic` | 35 | Cycle-Frequency Parameterization of Integer Partitions |
| `DoubleFactorial` | 35 | Integer Double Factorials, Parity Splittings, and Binomial Quotient Identities |
| `EuclideanSeq` | 92 | Zero-Extended Euclidean Sequences and Rational-Sum Linear Congruences |
| `FibRep` | 51 | Greedy Binary Fibonacci Representations and $\varphi$-Morphisms |
| `FueterPolya` | 7 | The Parabolic Fueter–Pólya Classification Theorem |
| `Hyperfactorial` | 52 | Hyperfactorials, Superfactorial Duality, and Factorial-Deletion Squares |
| `KummerResidues` | 61 | Kummer's Digit-Dominance Criterion, CRT Residue Counts, and Periodic Interval Filters |
| `MultiFactorial` | 21 | Natural-Number Multifactorials and Arithmetic-Progression Products |
| `PadovanPerrin` | 39 | Padovan and Perrin Sequences, the Plastic Constant, and Exponential Growth |
| `Palindrome` | 75 | Base-`b` Palindromes, Half-Word Enumeration, and Symmetric Digit Slices |
| `Popcount` | 67 | Binary Set Codes, Hamming Weight, and Glaisher's Odd-Binomial Theorem |
| `PowGcd` | 21 | Exponential GCD Laws for `a ^ m ± 1` and `a ^ n ± 1` |
| `RadixCarry` | 45 | Base-`b` Carries, Kummer's Digit-Sum Formula, and Radix Array Lenses |
| `RadixLog` | 31 | Base-`b` Logarithms, Positional Digit Fibers, and Binary Comparison Bounds |
| `Repdigit` | 42 | Base-`b` Repunits, Repdigits, and Repeated Digit Blocks |
| `Repunit` | 46 | Base-`b` Repunits, Exponential GCD Laws, and Non-Squareness |
| `SecondUpperFib` | 62 | Krčadinac's Second Upper Fibonacci Sequence, Spectral Root, and Generating Functions |
| `SymmetricPairing` | 68 | Quarter-Square Symmetric Pairing on Natural and Positive Numbers |
| `Tribonacci` | 155 | Tribonacci Numbers, Carlitz–Scoville–Hoggatt Representations, and the Tribonacci Shift |
| `Zeckendorf` | 65 | Companion Lucas Numbers, Determinant Identities, and Zeckendorf Order |

### Binary Support Bijections and Dyadic Power-Product Regrouping

`PaperLib.Data.Nat.BinaryProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/BinaryProduct.lean) · 28 public theorems · 1 definitions · 358 lines

Restricting Mathlib's binary set-code equivalence `Finset.equivBitIndices : ℕ ≃ Finset ℕ` to the dyadic interval `{0, …, 2 ^ n - 1}` yields an explicit finite bijection `Nat.finTwoPowEquivFinset n : Fin (2 ^ n) ≃ Finset (Fin n)` identifying each integer `k < 2 ^ n` with its subset of `1`-bit positions in `Fin n` and each subset `J : Finset (Fin n)` with its dyadic code `∑ i ∈ J, 2 ^ (i : ℕ)`.

**Main declarations**

- `Nat.sum_fin_two_pow_lt`, `Nat.testBit_sum_fin_two_pow`: strict upper bound `< 2 ^ n` and exact bit extraction for `Fin n`-indexed sums of powers of `2`.
- `Nat.finTwoPowEquivFinset`: explicit bijection `Fin (2 ^ n) ≃ Finset (Fin n)` mapping `k` to its set of set-bit positions and `J` to `∑ i ∈ J, 2 ^ (i : ℕ)`, together with its complete API (`finTwoPowEquivFinset_apply`, `mem_finTwoPowEquivFinset_iff`, `finTwoPowEquivFinset_zero`, `finTwoPowEquivFinset_eq_empty_iff`, `finTwoPowEquivFinset_nonempty_iff`, `val_finTwoPowEquivFinset_symm`, `testBit_finTwoPowEquivFinset_symm`, `finTwoPowEquivFinset_symm_empty`, `finTwoPowEquivFinset_symm_singleton`, `finTwoPowEquivFinset_symm_univ`, `finTwoPowEquivFinset_two_pow`, `finTwoPowEquivFinset_two_pow_sub_one`, `map_valEmbedding_finTwoPowEquivFinset`).
- `Nat.equivBitIndices_eq_filter_range`, `Nat.sum_range_ite_testBit_two_pow`, `Nat.sum_univ_ite_testBit_two_pow`: bounded binary support and base-`2` bit-indicator sum identities for integers `k < 2 ^ r`.
- `Nat.prod_pow_eq_prod_range_pow_two_pow_of_lt`, `Nat.prod_pow_eq_prod_range_pow_two_pow`: dyadic power-product regrouping in an arbitrary `CommMonoid`.
- `Nat.prod_fin_pow_two_pow_eq_prod_finTwoPowEquivFinset`, `Nat.prod_fin_pow_two_pow_eq_prod_finset_pow_sum`: equivalence between bit-slice `(2 ^ i)`-th power products over `Fin n` and weighted products over `Fin (2 ^ n)` and `Finset (Fin n)`.

**Literature-linked results**

- *theorem, close match* — Positional binary decomposition equivalences and binary exponentiation / dyadic power-product regrouping over bit supports. (5 declarations; Knuth 1981; Knuth 2011)

**Sources**: Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*; [Stanley 2012](https://www.cambridge.org/9781107602625), *Enumerative combinatorics*; [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*


### Boustrophedon (Serpentine) Pairing and Coprime Rational Enumerations

`PaperLib.Data.Nat.BoustrophedonPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/BoustrophedonPairing.lean) · 71 public theorems · 9 definitions · 860 lines

Cantor's diagonal pairing `Nat.cantorPair` traverses every antidiagonal `x + y = d` in the same direction, causing an unbounded grid jump from `(0, d)` to `(d + 1, 0)` at each diagonal boundary. Reversing the traversal direction on odd antidiagonals yields the *boustrophedon* (serpentine or zig-zag) pairing `Nat.boustrophedonPair : ℕ × ℕ → ℕ`, visiting every lattice point of `ℕ × ℕ` along a continuous unit-Chebyshev-step path while preserving the antidiagonal triangular blocks `[(d + 1).choose 2, (d + 2).choose 2)`.

**Main declarations**

- `Nat.boustrophedonPair`, `Nat.boustrophedonUnpair`, `Nat.boustrophedonEquiv`: serpentine pairing on `ℕ × ℕ`, triangular inverse via `Nat.cantorDiag`, and explicit `ℕ × ℕ ≃ ℕ`.
- `Nat.boustrophedonUnpair_succ_eq`, `Nat.boustrophedonUnpair_succ_step`, `Nat.boustrophedonUnpair_succ_natAbs_le_one`, `Nat.boustrophedonUnpair_succ_chebyshev_eq_one`, `Nat.cantorUnpair_succ_step_gt_one_witness`: exact step recurrence, Chebyshev step-`1` continuity of the serpentine path, and discontinuity contrast for `Nat.cantorUnpair`.
- `Nat.IsCoprimeBoustrophedon`, `Nat.infinite_setOf_isCoprimeBoustrophedon`, `Nat.isCoprimeBoustrophedon_zero`, `Nat.not_isCoprimeBoustrophedon_four`: coprimality predicate on boustrophedon lattice indices with infinitude and positive/negative witnesses.
- `PNat.boustrophedonEquiv`, `PNat.intInterleaveEquiv`: positive-integer boustrophedon bijection `ℕ+ × ℕ+ ≃ ℕ+` and alternating integer enumeration `ℕ+ ≃ ℤ`.
- `Rat.posBoustrophedonEquiv`, `Rat.posBoustrophedonEquiv_initial_values`, `Rat.intEquivOfPosEquiv`, `Rat.boustrophedonEquiv`, `Rat.boustrophedonEquiv_initial_values`: duplicate-skipping coprime enumerations of `{q : ℚ // 0 < q}` and `ℚ` with initial values.

**Sources**: Enderton 1977, *Elements of Set Theory*; [Dauben 1990](https://press.princeton.edu/books/paperback/9780691024479/georg-cantor), *Georg Cantor: His Mathematics and Philosophy of the Infinite*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively Enumerable Sets and Degrees*; [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Cantor Diagonal Pairing, Order Rigidity, and Coordinate Slices

`PaperLib.Data.Nat.CantorPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/CantorPairing.lean) · 63 public theorems · 7 definitions · 548 lines

Cantor's diagonal pairing function `Nat.cantorPair` enumerates `ℕ × ℕ` along successive antidiagonals `x + y = s` (`s = 0, 1, 2, …`) in increasing order of `y`: `cantorPair x y = (x + y + 1).choose 2 + y = (x + y) * (x + y + 1) / 2 + y`.

**Main declarations**

- `Nat.cantorPair`, `Nat.cantorDiag`, `Nat.cantorUnpair`, `Nat.cantorEquiv`: Cantor's diagonal pairing function, closed-form integer-square-root diagonal index, explicit unpairing map, and canonical equivalence `ℕ × ℕ ≃ ℕ`.
- `Nat.choose_succ_two_le_iff_le_cantorDiag`, `Nat.cantorDiag_cantorPair`, `Nat.cantorUnpair_cantorPair`, `Nat.cantorPair_cantorUnpair`, `Nat.bijective_uncurry_cantorPair`, `Nat.cantorAntidiagEquiv`, `Nat.image_uncurry_cantorPair_antidiagonal`, `Nat.card_Ico_choose_succ_two`: Galois inversion, left/right inverse laws, and antidiagonal interval bijection of length `s + 1`.
- `Nat.cantorPair_lt_cantorPair_iff`, `Nat.cantorPair_le_cantorPair_iff`, `Nat.eq_cantorPair_of_bijective_of_antidiag_lt`, `Nat.eq_uncurry_cantorPair_of_bijective_of_antidiag_lt`: antidiagonal-lexicographic order isomorphism and well-order rigidity.
- `Nat.cantorLeftSlice`, `Nat.cantorRightSlice`, `Nat.pairwise_disjoint_cantorLeftSlice`, `Nat.iUnion_cantorLeftSlice`, `Nat.infinite_cantorLeftSlice`, `Nat.cantorLeftSlice_eq_range_cantorPair`, `Nat.pairwise_disjoint_cantorRightSlice`, `Nat.iUnion_cantorRightSlice`, `Nat.infinite_cantorRightSlice`, `Nat.cantorRightSlice_eq_range_cantorPair`: left and right Cantor coordinate slice partitions.

**Literature-linked results**

- *theorem, close match* — Uniqueness of the Cantor pairing function among antidiagonal-order-preserving bijections and pairwise-disjoint infinite slice decompositions. (6 declarations; Lew & Rosenberg 1978; Cégielski & Richard 2001)

**Sources**: Enderton 1977, *Elements of Set Theory*; [Dauben 1990](https://press.princeton.edu/books/paperback/9780691024479/georg-cantor), *Georg Cantor: His Mathematics and Philosophy of the Infinite*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively Enumerable Sets and Degrees*; [Cégielski & Richard 2001](https://doi.org/10.1016/s0304-3975(00)00109-2), *Decidability of the theory of the natural integers with the cantor pairing function and the successor*; [Lisi 2007](https://openalex.org/W1564642430), *Some remarks on the Cantor pairing function*; [Lew & Rosenberg 1978](https://doi.org/10.1016/0022-314x(78)90035-5), *Polynomial indexing of integer lattice-points I. General concepts and quadratic polynomials*


### Binary Lucas Parity of Binomial Coefficients and Odd-Binomial Supports

`PaperLib.Data.Nat.ChooseParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/ChooseParity.lean) · 13 public theorems · 1 definitions · 242 lines

This module develops binary Lucas parity characterizations for binomial coefficients and the structure of the odd-binomial row support `PaperLib.Data.Nat.oddBinomSet t`, defined as the finite set of indices `a ≤ t` for which `t.choose a` is odd. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.Nat.oddBinomSet`: the finite set of column indices `a ≤ t` for which `t.choose a` is odd (whose cardinality `2 ^ t.popcount` follows from `oddBinomSet_def` and `Nat.card_filter_odd_choose`).

**Main results**

- `PaperLib.Data.Nat.mem_oddBinomSet`, `PaperLib.Data.Nat.oddBinomSet_zero`, `PaperLib.Data.Nat.oddBinomSet_one`: membership characterization and initial rows.
- `PaperLib.Data.Nat.odd_choose_two_mul_iff`, `PaperLib.Data.Nat.odd_choose_two_mul_add_one_iff`, `PaperLib.Data.Nat.odd_choose_two_pow_mul_iff`: binary Lucas parity laws for even, odd, and dyadically scaled rows.
- `PaperLib.Data.Nat.oddBinomSet_two_mul`, `PaperLib.Data.Nat.oddBinomSet_two_pow_mul`, `PaperLib.Data.Nat.oddBinomSet_two_pow`, `PaperLib.Data.Nat.oddBinomSet_two_pow_sub_one`: scaling and closed-form row-support identities.
- `PaperLib.Data.Nat.popcount_lt_of_lt_two_pow_sub_one`, `PaperLib.Data.Nat.popcount_le_of_lt_two_pow`: strict binary Hamming-weight bounds below `2 ^ k - 1` and `2 ^ (k + 1)`.

**Literature-linked results**

- *theorem, exact match* — Binary Lucas parity laws for C(2q, a), C(2q+1, a), and C(2^r * k, a). (3 declarations; Lucas 1878; Fine 1947; Graham, Knuth & Patashnik 1994)
- *theorem, close match* — Odd-binomial row supports oddBinomSet, dyadic image scaling, power-of-two and Mersenne row characterizations, and strict Hamming-weight bounds below dyadic thresholds. (7 declarations; Fine 1947; Carlitz 1953; Graham, Knuth & Patashnik 1994)

**Sources**: Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Lucas 1878](https://doi.org/10.2307/2369308), *Théorie des fonctions numériques simplement périodiques*; [Fine 1947](https://doi.org/10.2307/2304500), *Binomial Coefficients Modulo a Prime*; [Carlitz 1953](https://doi.org/10.4153/cjm-1953-035-2), *A Theorem of Glaisher*


### Binary Carry-Stop Periodicity, Natural Density, and Cusick's Digit-Sum Conjecture

`PaperLib.Data.Nat.CusickConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/CusickConjecture.lean) · 31 public theorems · 3 definitions · 448 lines

Flags: states conjecture(s)

For `t : ℕ`, let `Nat.cusickSet t` denote `{n : ℕ | n.popcount ≤ (n + t).popcount}`. Building on `PaperLib.Data.Nat.Popcount`, `AsymptoticDensity`, and `ProgressionDensity`, this module proves carry-stop dyadic periodicity for `Nat.cusickSet t`, establishes existence of its asymptotic natural density `Nat.cusickDensity t` for all `t : ℕ` with `O(t / 2 ^ k)` dyadic prefix convergence, derives closed forms at `0` and `2 ^ k` via dyadic shift invariance, and defines `Nat.CusickConjecture` unconditionally under standard Lean axioms.

**Main definitions**

- `Nat.cusickSet`: the set `{n : ℕ | n.popcount ≤ (n + t).popcount}` of natural numbers whose binary Hamming weight does not decrease upon adding `t`.
- `Nat.cusickDensity`: the asymptotic natural density `c_t` of `Nat.cusickSet t`.
- `Nat.CusickConjecture`: Cusick's conjecture `∀ t : ℕ, 1 / 2 < Nat.cusickDensity t`.

**Main results**

- `Nat.popcount_two_pow_mul_add`, `Nat.mem_cusickSet_of_add_lt_two_pow`: disjoint dyadic block Hamming weight and carry-stop dyadic periodicity.
- `Nat.exists_hasAsymptoticDensity_cusickSet`, `Nat.hasAsymptoticDensity_cusickSet`, `Nat.abs_cusickDensity_sub_natInitialDensity_two_pow_le`: existence of `c_t` (Bésineau, 1972; Drmota, Kauers, and Spiegelhofer, 2016) and dyadic prefix bound `|c_t - D(2 ^ k)| ≤ t / 2 ^ k`.
- `Nat.mem_cusickSet_two_mul`, `Nat.mem_cusickSet_one`, `Nat.cusickSet_one`: doubling pullback and characterization at `t = 1`.
- `Nat.cusickDensity_zero`, `Nat.cusickDensity_two_mul`, `Nat.cusickDensity_two_pow_mul`, `Nat.cusickDensity_one`, `Nat.cusickDensity_two_pow`, `Nat.half_lt_cusickDensity_zero`, `Nat.half_lt_cusickDensity_two_pow`: dyadic scale invariance `c_{2t} = c_t` and closed forms `c_0 = 1` and `c_{2^k} = 3 / 4`.
- `Nat.cusickConjecture_iff_exists_hasAsymptoticDensity`, `Nat.cusickConjecture_iff_odd`, `Nat.CusickConjecture.cusickDensity_pos`, `Nat.CusickConjecture.infinite_cusickSet`, `Nat.CusickConjecture.cusickDensity_compl_lt_half`: odd-shift reduction and conditional density consequences of `Nat.CusickConjecture`.

**Literature-linked results**

- *theorem, close match* — Existence of natural asymptotic density c_t for {n : s_2(n+t) >= s_2(n)} (Bésineau 1972) and base-case inequalities c_{2^k} > 1/2. (7 declarations; Bésineau 1972; Drmota, Kauers & Spiegelhofer 2016)
- *conjecture, exact match* — Cusick's sum-of-digits conjecture: for every t : N, the asymptotic density of {n : s_2(n+t) >= s_2(n)} exceeds 1/2. (3 declarations; Drmota, Kauers & Spiegelhofer 2016)

**Sources**: [Bésineau 1972](https://doi.org/10.4064/aa-20-4-401-416), *Indépendance statistique d'ensembles liés à la fonction "somme des chiffres"*; [Drmota, Kauers & Spiegelhofer 2016](https://doi.org/10.1137/15m1041857), *On a Conjecture of Cusick Concerning the Sum of Digits of $n$ and $n+t$*


### Cycle-Frequency Parameterization of Integer Partitions

`PaperLib.Data.Nat.CycleFreq.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/CycleFreq/Basic.lean) · 35 public theorems · 9 definitions · 610 lines

This module develops the cycle-frequency parameterization `PaperLib.Nat.CycleFreq n` of integer partitions of `n ∈ ℕ` and symmetric-group conjugacy classes on `Fin n`, proved under standard Lean axioms:

1. **Cycle-frequency vectors and active cycle support**: a cycle-frequency vector `ν : PaperLib.Nat.CycleFreq n` assigns to each index `i : Fin n` the multiplicity `ν.freq i` of parts of size `i + 1` subject to `∑ i : Fin n, (i.val + 1) * ν.freq i = n`, with active part-length support `ν.activeCycles = {i : Fin n | 0 < ν.freq i}` and part multiset `ν.parts`.
2. **Bijection with `Nat.Partition n`**: explicit mutually inverse maps `PaperLib.Nat.CycleFreq.toPartition` and `PaperLib.Nat.CycleFreq.ofPartition` bundled as `PaperLib.Nat.CycleFreq.equivPartition : CycleFreq n ≃ Nat.Partition n`, together with canonical representatives (`identity` and `singleCycle`) and finiteness (`instFintypeCycleFreq`).
3. **Conjugate partition row lengths**: for the conjugate partition `ν.toPartition.conjugate`, the `j`-th row length equals the tail sum `∑_{i : Fin n, j ≤ i} ν.freq i` (`PaperLib.Nat.CycleFreq.conjugate_rowLen_eq_sum`), yielding antitone row lengths and the difference recovery law `ν.freq j = λ'_j - λ'_{j+1}` (`PaperLib.Nat.CycleFreq.freq_eq_conjugate_rowLen_sub`).
4. **Centralizer weights and conjugacy class sizes**: exact identification of `TauCeti.zPart` with `∏ i ∈ ν.activeCycles, (i.val + 1) ^ ν.freq i * (ν.freq i)!` (`PaperLib.Nat.CycleFreq.zPart_toPartition_eq_prod_activeCycles`), the symmetric-group conjugacy class size identity `PaperLib.Nat.CycleFreq.card_perm_partition_mul_prod`, and the characteristic-zero inverse-weight normalization `PaperLib.Nat.CycleFreq.sum_inv_prod`.

**Main definitions**

- `PaperLib.Nat.CycleFreq`: cycle-frequency vectors of total weight `n`.
- `PaperLib.Nat.CycleFreq.activeCycles`: active part-length index set `{i : Fin n | 0 < ν.freq i}`.
- `PaperLib.Nat.CycleFreq.parts`: induced multiset of parts.
- `PaperLib.Nat.CycleFreq.toPartition`, `PaperLib.Nat.CycleFreq.ofPartition`, `PaperLib.Nat.CycleFreq.equivPartition`: bijection between `CycleFreq n` and `Nat.Partition n`.
- `PaperLib.Nat.CycleFreq.identity`, `PaperLib.Nat.CycleFreq.singleCycle`: canonical `(1^n)` and `(n^1)` representatives.
- `PaperLib.Nat.CycleFreq.ofPerm`: cycle-frequency vector of a permutation in `Equiv.Perm (Fin n)`.

**Main results**

- `PaperLib.Nat.CycleFreq.count_parts`, `PaperLib.Nat.CycleFreq.mem_parts_iff`, `PaperLib.Nat.CycleFreq.sum_freq_eq_card_parts`, `PaperLib.Nat.CycleFreq.freq_le_div`: part multiplicity characterizations and bounds.
- `PaperLib.Nat.CycleFreq.card_eq`: cardinality identity `Fintype.card (CycleFreq n) = Fintype.card (Nat.Partition n)`.
- `PaperLib.Nat.CycleFreq.conjugate_rowLen_eq_sum`, `PaperLib.Nat.CycleFreq.conjugate_rowLen_antitone`, `PaperLib.Nat.CycleFreq.freq_eq_conjugate_rowLen_sub`: conjugate partition tail-sum, monotonicity, and difference recovery identities.
- `PaperLib.Nat.CycleFreq.zPart_toPartition_eq_prod_activeCycles`, `PaperLib.Nat.CycleFreq.prod_activeCycles_dvd_factorial`, `PaperLib.Nat.CycleFreq.card_perm_partition_mul_prod`, `PaperLib.Nat.CycleFreq.card_perm_partition_eq_factorial_div_prod`, `PaperLib.Nat.CycleFreq.sum_factorial_div_prod`, `PaperLib.Nat.CycleFreq.sum_inv_prod`: centralizer weights and symmetric-group conjugacy class size formulas.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*


### Integer Double Factorials, Parity Splittings, and Binomial Quotient Identities

`PaperLib.Data.Nat.DoubleFactorial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/DoubleFactorial.lean) · 35 public theorems · 1 definitions · 410 lines

Flags: 3 formalization caveats

This module extends `Mathlib.Data.Nat.Factorial.DoubleFactorial` and `PaperLib.Data.Nat.Hyperfactorial` with an integer-indexed extension `Int.doubleFactorial` (returning `1` on negative integers so that `(n + 2)‼ = (n + 2) * n‼` holds from `n ≥ -1`), closed-form product and parity identities for `Nat.doubleFactorial`, and central, even-index, and Chebyshev-II binomial quotient identities over `ℕ`, semirings, and characteristic-zero fields.

**Main declarations**

- `Int.doubleFactorial`, `Int.doubleFactorial_def`, `Int.doubleFactorial_natCast`, `Int.doubleFactorial_zero`, `Int.doubleFactorial_one`, `Int.doubleFactorial_neg_one`, `Int.doubleFactorial_of_lt_zero`, `Int.doubleFactorial_pos`, `Int.doubleFactorial_ne_zero`, `Int.doubleFactorial_add_two`, `Int.cast_doubleFactorial_add_two`, `Int.doubleFactorial_neg_three_witness`: integer-indexed double factorial, recurrence from `-1 ≤ n`, ring-cast recurrence, and negative-boundary separation witness at `n = -3`.
- `Nat.doubleFactorial_two_mul_succ_sub_one`, `Nat.doubleFactorial_two_mul_sub_one_eq_prod`, `Nat.intDoubleFactorial_two_mul_sub_one`, `Nat.factorial_two_mul`, `Nat.factorial_two_mul_eq_intDoubleFactorial`, `Nat.cast_factorial_two_mul`, `Nat.cast_factorial_two_mul_eq_intDoubleFactorial`, `Nat.cast_doubleFactorial_two_mul_sub_one`, `Nat.cast_intDoubleFactorial_two_mul_sub_one`: odd double-factorial product expansions and even-factorial factorizations over `ℕ`, semirings, and characteristic-zero fields.
- `Nat.doubleFactorial_of_even`, `Nat.doubleFactorial_mul_of_odd`, `Nat.cast_doubleFactorial_eq_ite`: even and odd parity formulas for `n‼`.
- `Nat.choose_two_mul_mul_doubleFactorial_two_mul`, `Nat.choose_two_mul_mul_doubleFactorial_two_mul_eq_intDoubleFactorial`, `Nat.cast_choose_two_mul_eq_div`, `Nat.cast_choose_two_mul_eq_intDoubleFactorial_div`, `Nat.choose_two_mul_mul_doubleFactorial`, `Nat.choose_two_mul_mul_intDoubleFactorial`, `Nat.cast_choose_two_mul_div_choose`, `Nat.cast_choose_two_mul_div_choose_eq_intDoubleFactorial`, `Nat.cast_chebyshev_two_norm_mul`: central binomial, even-index binomial, and Chebyshev-II normalization identities.
- `Nat.doubleFactorial_zero_witness`, `Nat.doubleFactorial_two_witness`, `Nat.doubleFactorial_even_two_ne_sub_one_witness`: concrete witnesses and parity-separation non-examples.

**Literature-linked results**

- *theorem, close match* — Integer-indexed double factorial (-1)!! = 1 (with Lean totalization to 1 for n &lt; -1), double-factorial expressions for (2n)! and C(2n,n), and (2n)!!/n! identities. (9 declarations; Gould & Quaintance 2012; Graham, Knuth & Patashnik 1994)

**Sources**: Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Stanley 2012](https://www.cambridge.org/9781107602625), *Enumerative combinatorics*; [Gould & Quaintance 2012](https://doi.org/10.4169/math.mag.85.3.177), *Double Fun with Double Factorials*


### Zero-Extended Euclidean Sequences and Rational-Sum Linear Congruences

`PaperLib.Data.Nat.EuclideanSeq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/EuclideanSeq.lean) · 92 public theorems · 8 definitions · 972 lines

Flags: 2 formalization caveats

Canonical natural-number Euclidean remainder and quotient sequences built on `PaperLib.Computability.euclidSteps` (`PaperLib.Computability.Complexity.AlgorithmicNumberTheory.EuclideanCRT`) and bridged to `Int.minLinearCongruenceSol` (`PaperLib.Data.Int.LinearCongruence`) under standard Lean axioms:

1. Zero-extended remainder & quotient sequences (`Nat.euclidSeq`, `Nat.euclidQuot`), shift law, division identity, strict decrease, common-divisor invariance, and GCD preservation.
2. Direct bridge to `PaperLib.Computability.euclidSteps`, positivity/vanishing equivalences, exact termination at `Nat.gcd k a₀`, `Nat.IsEuclidTerminatingAt`, and nontrivial witnesses.
3. Two-step halving (`Nat.two_mul_euclidSeq_add_two_lt`), golden-ratio and base-`2` logarithmic step bounds, and `Asymptotics.IsBigO` complexity on `⊤` and `Filter.atTop`.
4. Extended Euclidean rational-sum formula (`Nat.euclidRhsSeq`, `Nat.euclidRatSum`, `Nat.euclidLiftSol`, `Nat.euclidStepSol`, `Nat.euclidMinSol`) via well-founded recursion on `a₀`, telescoping quotient products, stage-`ℓ` back-substitution product-sum identity, integrality, and closed-form equality with `Int.minLinearCongruenceSol`.

**Main definitions**

- `Nat.euclidSeq`, `Nat.euclidQuot`: zero-extended Euclidean remainder and quotient sequences.
- `Nat.IsEuclidTerminatingAt`: predicate for positive-index termination at `Nat.gcd k a₀`.
- `Nat.euclidRhsSeq`, `Nat.euclidRatSum`: auxiliary complement sequence and scaled rational Euclidean sum in `ℚ`.
- `Nat.euclidLiftSol`, `Nat.euclidStepSol`, `Nat.euclidMinSol`: well-founded lifted integer solution, stage-`ℓ` back-substitution values, and minimal nonnegative congruence solution.

**Main results**

- `Nat.euclidSeq_shift`, `Nat.euclidSeq_eq_mul_euclidQuot_add`, `Nat.euclidSeq_lt_pred_of_two_le`, `Nat.euclidSeq_lt_pred_of_ne_zero`, `Nat.dvd_euclidSeq`, `Nat.euclidSeq_dvd_of_succ_eq_zero`, `Nat.gcd_euclidSeq_succ`.
- `Nat.euclidSeq_pos_iff_le_euclidSteps`, `Nat.euclidSeq_eq_zero_iff_euclidSteps_lt`, `Nat.one_le_euclidSteps`, `Nat.euclidSeq_euclidSteps`, `Nat.euclidSeq_euclidSteps_add_one`, `Nat.isEuclidTerminatingAt_iff`, `Nat.existsUnique_isEuclidTerminatingAt`, `Nat.existsUnique_euclidSeq_eq_one`.
- `Nat.two_mul_euclidSeq_add_two_lt`, `Nat.euclidSteps_le_log_goldenRatio_min_of_le`, `Nat.euclidSteps_le_log_goldenRatio_min`, `Nat.euclidSteps_le_two_mul_log_min_add_one`, `Nat.isBigO_euclidSteps_log_min`, `Nat.isBigO_atTop_euclidSteps_log_min`.
- `Nat.euclidRhsSeq_add_two_eq_succ`, `Nat.mul_euclidLiftSol_modEq`, `Nat.mul_euclidLiftSol_eq`, `Nat.prod_div_euclidSeq_Ico`, `Nat.prod_div_euclidSeq_range`, `Nat.cast_euclidStepSol_eq_sum_div_mul_prod`, `Nat.cast_euclidLiftSol_eq_euclidRatSum`, `Nat.exists_intCast_eq_euclidRatSum`, `Nat.euclidMinSol_eq_minLinearCongruenceSol`, `Nat.cast_minLinearCongruenceSol_eq_euclidRatSum_sub_floor`, `Nat.minLinearCongruenceSol_eq_floor_euclidRatSum_sub`.

**Literature-linked results**

- *theorem, close match* — Remainder sequence analysis of Euclid's algorithm, Lamé's logarithmic upper bound in base phi, and O(log min(a,b)) step complexity. (7 declarations; Knuth 1981; Dixon 1970; Hensley 1994)
- *theorem, close match* — Extended Euclidean back-substitution sequences, alternating rational partial sums, and exact equality with the minimal nonnegative linear congruence solution. (6 declarations; Cohen 1993; Knuth 1981)

**Sources**: [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*; Knuth 1997, *The Art of Computer Programming. Vol. 1: Fundamental Algorithms*; [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; Khinchin 1997, *Continued Fractions*; [Dixon 1970](https://doi.org/10.1016/0022-314x(70)90044-2), *The number of steps in the Euclidean algorithm*; [Hensley 1994](https://doi.org/10.1006/jnth.1994.1088), *The Number of Steps in the Euclidean Algorithm*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Greedy Binary Fibonacci Representations and $\varphi$-Morphisms

`PaperLib.Data.Nat.FibRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/FibRep.lean) · 51 public theorems · 14 definitions · 1,057 lines

This module develops the greedy binary Zeckendorf representation `PaperLib.Nat.fibRep : ℕ → List Bool` (using `false` for `0` and `true` for `1`, most significant digit first, with `fibRep 0 = []` and weights $F^{\mathrm{rep}}_i = \mathrm{Nat.fib}(i + 2)$), together with Fibonacci-automatic sequences and Cobham-type $\varphi$-morphisms (`PaperLib.FreeMonoid.PhiMorphism`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Nat.fibValStep`, `PaperLib.Nat.fibRepVal`: linear-time `foldl` evaluation of MSD-first binary words under Fibonacci positional weights.
- `PaperLib.Nat.noAdjTrueBool`, `PaperLib.Nat.ValidFibWord`, `PaperLib.Nat.fibRep`: canonical greedy binary Fibonacci words (avoiding adjacent `true` bits) and the canonical binary representation map `ℕ → List Bool`.
- `PaperLib.Nat.IsFibAutomatic`: sequences computed by a finite `TauCeti.DFAO` on `fibRep n`.
- `PaperLib.FreeMonoid.PhiMorphism`, `PaperLib.FreeMonoid.PhiMorphism.morphism`, `PaperLib.FreeMonoid.PhiMorphism.word`, `PaperLib.FreeMonoid.PhiMorphism.toDFAO`: word morphisms compatible with the Fibonacci length coding `{long, short}`, their infinite fixed points, and their associated DFAOs.
- `PaperLib.Nat.fibPhiMorphism`: the binary Fibonacci morphism realized as a `PhiMorphism Bool`.

**Main results**

- `PaperLib.Nat.fibRepVal_fibRep`, `PaperLib.Nat.validFibWord_iff_exists_fibRep`, `PaperLib.Nat.fibRep_eq_iff`, `PaperLib.Nat.fibRep_injective`: bijective correspondence between `ℕ` and valid greedy binary Fibonacci words.
- `PaperLib.Nat.fibRep_fibSuccShift`, `PaperLib.Nat.fibRep_fibSuccShift_add_one`, `PaperLib.Nat.fibRep_getLast?_eq_false_iff`, `PaperLib.Nat.fibRep_eq_append_true_iff`, `PaperLib.Nat.fibRep_getLast?_false_and_eq_append_true_iff`: least-significant bit shift laws relating `fibRep` to the Carlitz–Knuth successor shift `Nat.fibSuccShift`.
- `PaperLib.DFAO.eval_replicate_false_append`, `PaperLib.DFAO.isFibAutomatic`, `PaperLib.Nat.IsFibAutomatic.map`, `PaperLib.Nat.IsFibAutomatic.prodMk`, `PaperLib.Nat.IsFibAutomatic.finite_range`: closure and finiteness properties of Fibonacci-automatic sequences.
- `PaperLib.FreeMonoid.PhiMorphism.toDFAO_eval_fibRep`, `PaperLib.FreeMonoid.PhiMorphism.isFibAutomatic_comp_word`: Cobham's DFAO–morphism correspondence for $\varphi$-morphisms.
- `PaperLib.Nat.fibonacciWord_isFibAutomatic`, `PaperLib.Nat.not_isFibAutomatic_id`: automaticity of the infinite Fibonacci word and non-automaticity of `id : ℕ → ℕ`.

**Literature-linked results**

- *theorem, close match* — Canonical binary Fibonacci representations avoiding adjacent 1s, uniqueness on valid Fibonacci words, and Zeckendorf index shift. (7 declarations; Brown 1964; Carlitz, Scoville & Hoggatt 1972)
- *theorem, close match* — Fibonacci-automatic sequences via DFAOs over canonical Fibonacci representations, fixed points of the Fibonacci morphism phi, and automaticity of the Fibonacci word. (7 declarations; Allouche & Shallit 2003)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Brown 1964](https://doi.org/10.1080/00150517.1964.12431482), *Zeckendorf’s Theorem and Some Applications*; [Carlitz, Scoville & Hoggatt 1972](https://doi.org/10.1080/00150517.1972.12430967), *Fibonacci Representations*


### The Parabolic Fueter–Pólya Classification Theorem

`PaperLib.Data.Nat.FueterPolya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/FueterPolya.lean) · 7 public theorems · 1 definitions · 831 lines

In 1923, Rudolf Fueter and George Pólya proved that Cantor's pairing polynomial `Nat.cantorPair` and its coordinate transpose `Function.swap Nat.cantorPair` are the unique quadratic polynomials in `ℚ[X, Y]` inducing bijections `ℕ × ℕ → ℕ`. While ruling out non-parabolic quadratic forms (`B ^ 2 ≠ 4 * A * C`) invokes Lindemann's transcendence theorem, the parabolic locus `B ^ 2 = 4 * A * C` admits a purely arithmetic classification via discrete differences, modular pigeonhole collisions, weighted antidiagonal counting, and adjacent-antidiagonal rigidity.

**Main definitions**

- `PaperLib.Nat.shiftedCantorPair`: shifted parabolic quadratic pairing `(x, y) ↦ Nat.cantorPair x y + (x + y)`, witnessing that injectivity alone does not force `Nat.cantorPair` or `Function.swap Nat.cantorPair`.

**Main results**

- `PaperLib.Nat.cast_cantorPair_rat`: rational quadratic expansion of `Nat.cantorPair`.
- `PaperLib.Nat.bijective_uncurry_iff_eq_cantorPair_or_swap`, `PaperLib.Nat.bijective_uncurry_iff_forall_eq_cantorPair_or_swap`: complete classification of bijective parabolic rational quadratic polynomials `ℕ × ℕ → ℕ` as `Nat.cantorPair` and `Function.swap Nat.cantorPair`.
- `PaperLib.Nat.shiftedCantorPair_def`, `PaperLib.Nat.cast_shiftedCantorPair_rat`, `PaperLib.Nat.injective_uncurry_shiftedCantorPair`, `PaperLib.Nat.not_surjective_uncurry_shiftedCantorPair`: arithmetic properties and sharpness of `PaperLib.Nat.shiftedCantorPair`.

**Literature-linked results**

- *theorem, exact match* — Parabolic Fueter–Pólya theorem for quadratic pairing polynomials over N: any rational quadratic polynomial bijection N × N -> N with parabolic discriminant B^2 = 4 A C equals Cantor pairing or its argument swap, with an explicit injective non-surjective parabolic witness. (8 declarations; Nathanson 2016; Lew & Rosenberg 1978)

**Sources**: [Nathanson 2016](https://doi.org/10.4169/amer.math.monthly.123.10.1001), *Cantor Polynomials and the Fueter-Pólya Theorem*; [Lew & Rosenberg 1978](https://doi.org/10.1016/0022-314x(78)90035-5), *Polynomial indexing of integer lattice-points I. General concepts and quadratic polynomials*


### Hyperfactorials, Superfactorial Duality, and Factorial-Deletion Squares

`PaperLib.Data.Nat.Hyperfactorial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/Hyperfactorial.lean) · 52 public theorems · 2 definitions · 561 lines

For `n : ℕ`, the *hyperfactorial* `Nat.hyperfactorial n` (`∏ k ∈ Finset.Icc 1 n, k ^ k`) is dual to Mathlib's superfactorial `Nat.superFactorial n` (`∏ k ∈ Finset.Icc 1 n, k !`) in the triangular array of exponents `1, ..., n`. Building on `Mathlib.Data.Nat.Factorial.SuperFactorial`, `Mathlib.Data.Nat.Factorial.DoubleFactorial`, and `Mathlib.LinearAlgebra.Vandermonde`, this module establishes:

1. Recursive and finite-product characterizations, positivity, and strict monotonicity on `Set.Ici 1` for `Nat.hyperfactorial`, together with the multiplicative duality `superFactorial n * hyperfactorial n = (n !) ^ (n + 1)` and the Pascal row-product formula `(∏ k ∈ Finset.range (n + 1), n.choose k) * superFactorial n = hyperfactorial n`.
2. Scaling invariance of Vandermonde determinants over arbitrary commutative rings and the closed formula `d ^ (n + 1).choose 2 * (Nat.superFactorial n : R)` for affine-progression Vandermonde matrices `(a + i * d) ^ j` (specializing at `(a, d) = (0, 1)` to Mathlib's `Matrix.det_vandermonde_id_eq_superFactorial`), alongside unconditional double-factorial identities and prime-factorization formulas for double factorials, superfactorials, and hyperfactorials.
3. The Erdős–Graham / Putnam single-factorial deletion predicate `Nat.HasSquareFactorialDeletion`, the exact square quotient identity for `superFactorial (4 * m) / (2 * m)!`, positive deletion results for `N = 1`, `N = 2`, and `N = 4 * m` (`1 ≤ m`), and explicit non-square obstructions at `N ∈ {0, 3, 5}`.

**Main declarations**

- `Nat.hyperfactorial`: recursive definition of `H(n) = ∏ k ∈ Finset.Icc 1 n, k ^ k`, with `Nat.hyperfactorial_zero`, `Nat.hyperfactorial_one`, `Nat.hyperfactorial_two`, `Nat.hyperfactorial_succ`, `Nat.prod_Icc_pow_self`, `Nat.prod_range_succ_pow_succ`, and `Nat.prod_range_pow_self`.
- `Nat.hyperfactorial_pos`, `Nat.one_le_hyperfactorial`, `Nat.hyperfactorial_lt_hyperfactorial_succ`, `Nat.hyperfactorial_strictMonoOn`: positivity and strict growth of `Nat.hyperfactorial` on `Set.Ici 1`.
- `Nat.superFactorial_mul_hyperfactorial`, `Nat.superFactorial_sub_one_mul_hyperfactorial`: exact multiplicative dualities `superFactorial n * hyperfactorial n = (n !) ^ (n + 1)` and `superFactorial (n - 1) * hyperfactorial n = (n !) ^ n` (`1 ≤ n`).
- `Nat.prod_choose_mul_superFactorial`, `Nat.superFactorial_dvd_hyperfactorial`, `Nat.hyperfactorial_div_superFactorial`, `Nat.superFactorial_le_hyperfactorial`, `Nat.superFactorial_eq_hyperfactorial_iff`, `Nat.superFactorial_lt_hyperfactorial`: Pascal row-product quotient and sharp comparison between `superFactorial` and `hyperfactorial`.
- `Matrix.det_vandermonde_mul_left`, `Matrix.det_vandermonde_mul_right`, `Matrix.det_vandermonde_affine`: scaling law for Vandermonde determinants and determinant of the affine-progression Vandermonde matrix `a + i * d`.
- `Nat.factorial_two_mul_add_one`, `Nat.choose_two_mul_succ_mul_factorial`, `Nat.centralBinom_succ_mul_factorial`, `Nat.superFactorial_two_mul_eq_sq_mul_doubleFactorial`: double-factorial splittings for odd factorials, central binomials, and even superfactorials.
- `Nat.odd_doubleFactorial_two_mul_add_one`, `Nat.factorization_doubleFactorial_two_mul_add_one_two`, `Nat.factorization_doubleFactorial_two_mul_two`, `Nat.factorization_doubleFactorial_two_mul_add_one_add`, `Nat.factorization_superFactorial`, `Nat.factorization_hyperfactorial`: parity and prime-factorization formulas for double factorials, superfactorials, and hyperfactorials.
- `Nat.HasSquareFactorialDeletion`, `Nat.factorial_dvd_superFactorial`, `Nat.factorial_two_mul_dvd_superFactorial_four_mul`, `Nat.superFactorial_four_mul_div_factorial_two_mul`, `Nat.hasSquareFactorialDeletion_four_mul`, `Nat.hasSquareFactorialDeletion_one`, `Nat.hasSquareFactorialDeletion_two`, `Nat.not_hasSquareFactorialDeletion_zero`, `Nat.not_hasSquareFactorialDeletion_three`, `Nat.not_hasSquareFactorialDeletion_five`: single-factorial deletion squares and obstructions.

**Literature-linked results**

- *theorem, close match* — Definitions and prime factorizations of hyperfactorial and superfactorial, Pascal-row binomial product identities, and Vandermonde matrix determinant transformations. (7 declarations; Alt 2014; Stanley 2012)
- *theorem, close match* — Square factorial deletion property for superfactorials sf(n) (deleting one k! leaves a square when 4 | n, Putnam / Erdős–Graham characterization). (6 declarations; Erdős & Graham 1980)

**Sources**: [Stanley 2012](https://www.cambridge.org/9781107602625), *Enumerative combinatorics*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Alt 2014](https://doi.org/10.7153/jca-05-12), *Limits of Lalescu kind sequences with p-hyperfactorial and superfactorial*; [Erdős & Graham 1980](https://openalex.org/W1489006728), *Old and new problems and results in combinatorial number theory*


### Kummer's Digit-Dominance Criterion, CRT Residue Counts, and Periodic Interval Filters

`PaperLib.Data.Nat.KummerResidues` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/KummerResidues.lean) · 61 public theorems · 5 definitions · 814 lines

This module builds on `PaperLib.Data.Nat.RadixCarry` to develop the positional digit-dominance order in an arbitrary radix `b`, derive Kummer's digit-dominance criterion and prime-power periodicity for prime non-divisibility of binomial coefficients, compute exact cardinalities of digit-dominating residue classes modulo `b ^ T` and modulo squarefree-supported prime-power products via the Chinese Remainder Theorem, and establish exact and division-algorithm counting bounds for periodic residue filters on natural-number intervals.

**Main declarations**

- `Nat.IsDigitDominating`, `Nat.IsDigitDominatingUpTo`: pointwise base-`b` digit dominance (over all positions or below a cutoff `T`), with reflexivity, transitivity, antisymmetry for `2 ≤ b`, cutoff equivalence for `k < b ^ T`, modulo-`b ^ T` periodicity, and positive/negative witnesses.
- `Nat.isCarryFree_sub_iff_isDigitDominating`: for `2 ≤ b` and `k ≤ n`, carry-free addition of `(k, n - k)` in base `b` is equivalent to base-`b` digit dominance of `k` by `n`.
- `Nat.Prime.not_dvd_choose_iff_isDigitDominating`, `Nat.Prime.not_dvd_choose_iff_isDigitDominatingUpTo`, `Nat.Prime.not_dvd_choose_iff_mod_pow`, `Nat.Prime.not_dvd_choose_iff_of_modEq`, `Nat.Prime.not_dvd_choose_of_mod_pow_eq`: Kummer's digit-dominance criterion and prime-power periodicity for `¬ p ∣ n.choose k`.
- `Nat.digitDominatingResidues`, `Nat.digitDominatingResidues_succ`, `Nat.card_digitDominatingResidues`: finset of residues in `Finset.range (b ^ T)` dominating `k` on the first `T` base-`b` digits, with exact cardinality `∏ i ∈ range T, (b - k / b ^ i % b)`.
- `Nat.crtDigitDominatingResidues`, `Nat.card_crtDigitDominatingResidues`, `Nat.forall_not_dvd_choose_iff_mod_mem_crtDigitDominatingResidues`: simultaneous digit-dominating residues modulo `∏ p ∈ S, p ^ e p` and their exact CRT product cardinality for finite prime sets.
- `Nat.periodicResidueFilter`, `Nat.card_periodicResidueFilter_period`, `Nat.card_periodicResidueFilter_mul_period`, `Nat.card_periodicResidueFilter_add_eq`, `Nat.mul_card_le_card_periodicResidueFilter`, `Nat.card_periodicResidueFilter_le_succ_mul`, `Nat.card_periodicResidueFilter_le_mul_add`, `Nat.filter_forall_not_dvd_choose_eq_periodicResidueFilter`: periodic residue counting on half-open intervals `[a, b)` and exact division-algorithm bounds.

**Literature-linked results**

- *theorem, close match* — Digit-dominance characterization of p ∤ C(n, k) via Lucas/Kummer carry-freeness and p-adic modular periodicity. (5 declarations; Kummer 1852; Fine 1947; Ireland & Rosen 1990)
- *theorem, close match* — Finite CRT residue systems classifying integers n for which a prime set P has no prime dividing C(n, k), and exact periodic density bounds. (5 declarations; Hardy, Wright, Heath-Brown & Silverman 2008; Ireland & Rosen 1990)

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Kummer 1852](https://doi.org/10.1515/crll.1852.44.93), *Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen*; [Fine 1947](https://doi.org/10.2307/2304500), *Binomial Coefficients Modulo a Prime*


### Natural-Number Multifactorials and Arithmetic-Progression Products

`PaperLib.Data.Nat.MultiFactorial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/MultiFactorial.lean) · 21 public theorems · 1 definitions · 237 lines

Flags: 4 formalization caveats

This module develops the $p$-th multifactorial $m!^{(p)}$ (`Nat.multiFactorial`) for natural numbers $p, m \in \mathbb{N}$ under standard Lean axioms, extending `Mathlib.Data.Nat.Factorial.DoubleFactorial`:

- Recursive definition $0!^{(p)} = 1$ and $(m + 1)!^{(p)} = (m + 1) \cdot (m + 1 - p)!^{(p)}$ for $p > 0$ (with totalized boundary value $m!^{(0)} = \max 1 m$), step-by-$p$ recurrence over $\mathbb{N}$ and arbitrary semirings, strict positivity, and exact agreement with $m!$ ($p = 1$) and $m‼$ ($p = 2$).
- Closed-form finite-product expansions for arithmetic progressions of step $p$, including $(pn + r)!^{(p)} = \prod_{i=0}^{n} (pi + r)$ for $1 \le r \le p$, $(pn - (p - 1))!^{(p)} = \prod_{i=0}^{n-1} (pi + 1)$ for $p > 0$, and the factorial scaling law $(pn)!^{(p)} = p^n \cdot n!$ for $p > 0$.
- Concrete evaluations and a $p = 0$ boundary sharpness witness.

**Main definitions**

- `Nat.multiFactorial`: the $p$-th multifactorial $m!^{(p)}$ on $\mathbb{N}$.

**Main results**

- `Nat.multiFactorial_def`, `Nat.multiFactorial_zero`, `Nat.multiFactorial_succ`, `Nat.multiFactorial_succ_of_pos`, `Nat.multiFactorial_of_pos`, `Nat.multiFactorial_eq_self_of_le`, `Nat.multiFactorial_one`, `Nat.multiFactorial_add_self`, `Nat.multiFactorial_pos`, `Nat.multiFactorial_ne_zero`, `Nat.one_le_multiFactorial`.
- `Nat.multiFactorial_zero_left`, `Nat.multiFactorial_zero_left_succ`, `Nat.multiFactorial_one_left`, `Nat.multiFactorial_two_left`.
- `Nat.multiFactorial_mul_add_eq_prod`, `Nat.multiFactorial_mul_sub_pred_eq_prod`, `Nat.multiFactorial_mul_eq_pow_mul_factorial`, `Nat.cast_multiFactorial_add_self`.
- `Nat.multiFactorial_three_witness`, `Nat.multiFactorial_zero_step_witness`.

**Literature-linked results**

- *theorem, close match* — p-step multifactorials n!^(p) with Lean totalization to 1 at step p = 0, progression products, and factorial scaling p^n * n!. (6 declarations; Gould & Quaintance 2012; Stanley 2012)

**Sources**: Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Stanley 2012](https://www.cambridge.org/9781107602625), *Enumerative combinatorics*; [Gould & Quaintance 2012](https://doi.org/10.4169/math.mag.85.3.177), *Double Fun with Double Factorials*


### Padovan and Perrin Sequences, the Plastic Constant, and Exponential Growth

`PaperLib.Data.Nat.PadovanPerrin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/PadovanPerrin.lean) · 39 public theorems · 1 definitions · 743 lines

This module develops the subtraction recurrences and linear bridge identities for the Padovan sequence `(Nat.padovan n)_{n ∈ ℕ}` (`PaperLib.Combinatorics.Enumerative.Padovan`) and the companion Perrin sequence `(Nat.perrin n)_{n ∈ ℕ}` (`PaperLib.Combinatorics.Enumerative.Perrin`), constructs the plastic constant `Real.plasticNumber` (`ψ ≈ 1.324718...`, the unique real root of `x ^ 3 = x + 1`) via Cardano's formula, establishes Binet formulas for Fibonacci and Lucas numbers, and proves two-sided exponential enclosures and `Asymptotics.IsTheta` growth orders on `Filter.atTop` for all four sequences. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Real.plasticNumber`: Cardano closed form for the plastic constant `ψ`.

**Main results**

- `Nat.padovan_sub_two_add_sub_three`, `Nat.perrin_sub_two_add_sub_three`, `Nat.two_le_perrin`: subtraction recurrences for `3 ≤ n` and the lower bound `2 ≤ perrin n` for `2 ≤ n`.
- `Nat.perrin_add_three_mul_padovan_add_four`, `Nat.perrin_add_three_add_padovan_add_four`, `Nat.perrin_add_three_eq_three_mul_padovan_sub`, `Nat.perrin_add_four_eq_two_mul_padovan_add`: additional linear bridge identities connecting Perrin and Padovan numbers.
- `Real.plasticNumber_def`, `Real.plasticNumber_cube`, `Real.plasticNumber_pow_add_three`, `Real.one_lt_plasticNumber`, `Real.plasticNumber_pos`, `Real.plasticNumber_ne_zero`, `Real.inv_plasticNumber_pos`, `Real.inv_plasticNumber_lt_one`, `Real.plasticNumber_bounds`, `Real.lt_plasticNumber_iff`, `Real.plasticNumber_lt_iff`, `Real.cube_eq_add_one_iff`, `Real.existsUnique_cube_eq_add_one`: defining cubic identity, power recurrence, rational enclosure `(33 / 25, 4 / 3)`, order characterizations, and global uniqueness on `ℝ`.
- `Nat.cast_fib_eq_goldenRatio`, `Nat.cast_lucas_eq_goldenRatio`: Binet formulas for `Nat.fib` and `Nat.lucas`.
- `Nat.cast_fib_le_goldenRatio_pow`, `Nat.cast_fib_le_goldenRatio_pow_self`, `Nat.goldenRatio_pow_le_cast_fib`, `Nat.cast_lucas_le_goldenRatio_pow`, `Nat.goldenRatio_pow_le_cast_lucas`, `Nat.cast_padovan_add_four_le_plasticNumber_pow`, `Nat.cast_padovan_le_plasticNumber_pow`, `Nat.cast_padovan_le_plasticNumber_pow_self`, `Nat.plasticNumber_pow_le_cast_padovan_add_four`, `Nat.plasticNumber_pow_le_cast_padovan`, `Nat.cast_perrin_le_plasticNumber_pow`, `Nat.plasticNumber_pow_le_cast_perrin`: two-sided exponential bounds for Fibonacci, Lucas, Padovan, and Perrin numbers.
- `Nat.isTheta_fib_goldenRatio_pow`, `Nat.isTheta_lucas_goldenRatio_pow`, `Nat.isTheta_padovan_plasticNumber_pow`, `Nat.isTheta_padovan_add_four_plasticNumber_pow`, `Nat.isTheta_perrin_plasticNumber_pow`: exact asymptotic `Asymptotics.IsTheta` growth orders.

**Literature-linked results**

- *theorem, close match* — Padovan (Cordonnier / van der Laan) and Perrin recurrences, the plastic number root of X^3 = X + 1, linear Padovan-Perrin relations, and Theta(rho^n) asymptotics. (8 declarations; Shannon, Anderson & Horadam 2006; Yılmaz & Bozkurt 2011; Halim & Rabago 2018)
- *theorem, exact match* — Binet formulas and Theta(phi^n) exponential growth bounds for Fibonacci and Lucas numbers. (4 declarations; Koshy 2001; Vajda 1989)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Vajda 1989](https://openalex.org/W2004487546), *Fibonacci and Lucas Numbers, and the Golden Section: Theory and Applications*; [Shannon, Anderson & Horadam 2006](https://doi.org/10.1080/00207390600712554), *Properties of Cordonnier, Perrin and Van der Laan numbers*; [Yılmaz & Bozkurt 2011](https://doi.org/10.1016/j.jnt.2011.02.002), *Hessenberg matrices and the Pell and Perrin numbers*; [Halim & Rabago 2018](https://doi.org/10.1515/ms-2017-0130), *On the solutions of a second-order difference equation in terms of generalized Padovan sequences*


### Base-`b` Palindromes, Half-Word Enumeration, and Symmetric Digit Slices

`PaperLib.Data.Nat.Palindrome` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/Palindrome.lean) · 75 public theorems · 10 definitions · 998 lines

This module develops positional base-`b` palindromes in `ℕ`, proves their digit-reflection characterization and leading/trailing nonzero-digit invariants, constructs the explicit half-word bijection counting palindromes of exact digit length `n` together with dyadic/radix prefix bounds, and introduces arbitrary-offset radix-`b` digit slices, fixed-width digit reversal, and palindrome-preserving symmetric block updates.

**Main declarations**

- `Nat.IsBasePalindrome`: predicate asserting `2 ≤ b`, `0 < a`, and `(Nat.digits b a).Palindrome`.
- `Nat.palindrome_digits_iff_forall_div_pow_mod_eq`: positional digit-reflection characterization of `(Nat.digits b a).Palindrome` for `2 ≤ b`.
- `Nat.basePalindromesOfLength`, `Nat.basePalindromesBelow`: `Finset ℕ` of base-`b` palindromes of exact digit length `n`, and of base-`b` palindromes strictly below `X`.
- `Nat.halfWordDigit`, `Nat.basePalindromeHalfWordEquiv`: reflected half-word digit reconstruction and explicit half-word equivalence `{a // a ∈ basePalindromesOfLength b n} ≃ Fin (b - 1) × (Fin ((n - 1) / 2) → Fin b)` for `2 ≤ b` and `1 ≤ n`, with forward/inverse digit and positional-sum evaluation lemmas.
- `Nat.card_basePalindromesOfLength`, `Nat.card_basePalindromesBelow_pow_le`: exact fixed-length palindrome count `(b - 1) * b ^ ((n - 1) / 2)` and prefix bound `≤ 2 * b ^ ((k + 1) / 2)`.
- `Nat.digitSlice`, `Nat.digitRev`, `Nat.setDigitSlice`, `Nat.setSymmetricSlice`: arbitrary-offset width-`w` radix-`b` slice extraction, width-`w` digit reversal, single-block update, and mirrored block update preserving `basePalindromesOfLength b n`.

**Literature-linked results**

- *theorem, close match* — Base-b palindromic integers, canonical half-word bijection, exact count (b-1)*b^{floor((k-1)/2)} of length-k palindromes, and symmetric digit slicing. (10 declarations; Allouche & Shallit 2003; Stanley 2012)

**Sources**: Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Stanley 2012](https://www.cambridge.org/9781107602625), *Enumerative combinatorics*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Binary Set Codes, Hamming Weight, and Glaisher's Odd-Binomial Theorem

`PaperLib.Data.Nat.Popcount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/Popcount.lean) · 67 public theorems · 4 definitions · 597 lines

Every natural number `n : ℕ` corresponds via `Finset.equivBitIndices : ℕ ≃ Finset ℕ` to its finite set of `1`-bit indices, with inverse `s ↦ ∑ i ∈ s, 2 ^ i`. Extending `TauCeti.Data.Nat.BitIndices` (which decodes bitwise inclusive-or, conjunction, and difference to finite-set union, intersection, and set difference), this module completes the binary set-code dictionary with symmetric difference, establishes the unconditional carry-splitting identities relating integer addition to bitwise operations, develops the binary Hamming weight `Nat.popcount` together with Legendre's `2`-adic factorial identity, Kummer's binary binomial valuation formula, and Glaisher's theorem counting odd binomial coefficients in row `n` of Pascal's triangle, and formalizes the binary Hamming metric `Nat.bitHammingDist` alongside the evil/odious Thue–Morse parity partition on dyadic intervals.

**Main declarations**

- `Finset.equivBitIndices_xor`, `Finset.equivBitIndices_two_pow_sub_one`: bitwise exclusive-or decodes under `Finset.equivBitIndices` to finite-set symmetric difference `symmDiff`, and `2 ^ k - 1` decodes to `Finset.range k`.
- `Nat.lor_add_land`, `Nat.xor_add_land`, `Nat.xor_add_two_mul_land`: unconditional identities `(m ||| n) + (m &&& n) = m + n`, `(m ^^^ n) + (m &&& n) = m ||| n`, and `(m ^^^ n) + 2 * (m &&& n) = m + n`.
- `Nat.land_eq_zero_tfae`, `Nat.disjoint_equivBitIndices_iff`, `Nat.add_eq_lor_iff`, `Nat.add_eq_xor_iff`: four-way equivalence between `m &&& n = 0`, disjoint binary supports, `m + n = m ||| n`, and `m + n = m ^^^ n`.
- `Nat.popcount`: binary Hamming weight `(Finset.equivBitIndices n).card`, with list-length, base-`2` digit-sum (`popcount_eq_sum_digits_two`), and bounded-filter representations, binary recurrences, power-of-two characterization `popcount_eq_one_iff`, logarithmic upper bound `popcount_le_log_succ`, and ones'-complement duality `popcount_two_pow_sub_one_sub`.
- `Nat.popcount_lor_add_popcount_land`, `Nat.popcount_xor_add_two_mul_popcount_land`, `Nat.popcount_ldiff_add_popcount_land`: modular valuation and set-difference laws for `popcount`.
- `Nat.factorization_factorial_two_add_popcount`, `Nat.multiplicity_two_factorial_add_popcount`, `Nat.popcount_add_add_factorization_choose_two`, `Nat.popcount_add_add_multiplicity_two_choose`: Legendre's `2`-adic factorial formula and Kummer's binary carry-deficit identity.
- `Nat.popcount_add_eq_tfae`, `Nat.card_filter_odd_choose`, `Nat.card_filter_not_two_dvd_choose`: subadditivity equality characterization and Glaisher's theorem counting odd binomial coefficients in row `n` of Pascal's triangle as `2 ^ n.popcount`.
- `Nat.bitHammingDist`, `Nat.IsEvil`, `Nat.IsOdious`, `Nat.card_filter_isEvil_range_two_pow`, `Nat.card_filter_isOdious_range_two_pow`: exclusive-or invariant binary Hamming metric and exact `2 ^ (k - 1)` Thue–Morse parity equidistribution on `Finset.range (2 ^ k)` for `1 ≤ k`.

**Literature-linked results**

- *theorem, close match* — Bitwise identities for popcount, binary Hamming distance, and Legendre's formula v_2(n!) = n - s_2(n). (7 declarations; Knuth 2011; Graham, Knuth & Patashnik 1994)
- *theorem, exact match* — Kummer's 2-adic valuation of C(a+b,a) via binary carries and Glaisher's theorem counting 2^{s_2(n)} odd binomial coefficients in row n. (4 declarations; Kummer 1852; Fine 1947; Carlitz 1953)

**Sources**: Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Kummer 1852](https://doi.org/10.1515/crll.1852.44.93), *Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen*; [Fine 1947](https://doi.org/10.2307/2304500), *Binomial Coefficients Modulo a Prime*; [Carlitz 1953](https://doi.org/10.4153/cjm-1953-035-2), *A Theorem of Glaisher*


### Exponential GCD Laws for `a ^ m ± 1` and `a ^ n ± 1`

`PaperLib.Data.Nat.PowGcd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/PowGcd.lean) · 21 public theorems · 0 definitions · 437 lines

Flags: 2 formalization caveats

This module complements `Nat.pow_sub_one_gcd_pow_sub_one` from `Mathlib.Data.Nat.GCD.Basic` with complete closed-form greatest common divisor identities for `a ^ m + 1` with `a ^ n + 1` and for `a ^ m - 1` with `a ^ n + 1`, together with odd/even-multiple divisibility and even-base coprimality corollaries.

**Main declarations**

- `Nat.pow_add_one_dvd_pow_add_one_of_odd_mul`, `Nat.pow_add_one_dvd_pow_sub_one_of_even_mul`: divisibility of `a ^ (h * k) + 1` (for `Odd k`) and `a ^ (h * k) - 1` (for `Even k`) by `a ^ h + 1`.
- `Nat.gcd_pow_add_one_pow_add_one_of_odd_of_odd`, `Nat.gcd_pow_add_one_pow_add_one_of_odd_of_even`, `Nat.gcd_pow_add_one_pow_add_one_of_even_of_odd`, `Nat.gcd_pow_add_one_pow_add_one_eq`, `Nat.gcd_pow_add_one_pow_add_one`: closed-form GCD formulas for `a ^ m + 1` and `a ^ n + 1`.
- `Nat.gcd_pow_sub_one_pow_add_one_of_odd_div`, `Nat.gcd_pow_sub_one_pow_add_one_of_odd`, `Nat.gcd_pow_sub_one_pow_add_one_of_even_div`, `Nat.gcd_pow_sub_one_pow_add_one`: closed-form GCD formulas for `a ^ m - 1` and `a ^ n + 1`.
- `Nat.coprime_pow_sub_one_pow_add_one_of_even`, `Nat.coprime_pow_sub_one_pow_add_one_of_even_of_odd`, `Nat.coprime_pow_add_one_pow_add_one_of_even`: even-base coprimality corollaries.
- `Nat.gcd_pow_add_one_two_six_three_witness`, `Nat.gcd_pow_add_one_two_nine_three_witness`, `Nat.gcd_pow_add_one_three_six_three_witness`, `Nat.gcd_pow_sub_one_pow_add_one_two_six_three_witness`, `Nat.gcd_pow_sub_one_pow_add_one_three_three_four_witness`, `Nat.gcd_pow_add_one_zero_exp_sharpness_witness`, `Nat.gcd_pow_sub_one_pow_add_one_zero_base_sharpness_witness`: concrete numerical evaluations and boundary-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Exact formulas for gcd(a^m + 1, a^n + 1) and gcd(a^m - 1, a^n + 1) governed by 2-adic valuations of m and n, with Lean 0^0=1 boundary witnesses. (8 declarations; Carmichael 1913; Lucas 1878; Hardy, Wright, Heath-Brown & Silverman 2008)

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Hua 1982](https://link.springer.com/book/9783642681301), *Introduction to Number Theory*; [Carmichael 1913](https://doi.org/10.2307/1967797), *On the Numerical Factors of the Arithmetic Forms α n ± β n*; [Lucas 1878](https://doi.org/10.2307/2369308), *Théorie des fonctions numériques simplement périodiques*


### Base-`b` Carries, Kummer's Digit-Sum Formula, and Radix Array Lenses

`PaperLib.Data.Nat.RadixCarry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/RadixCarry.lean) · 45 public theorems · 5 definitions · 644 lines

Flags: 3 formalization caveats

This module develops the arithmetic of positional addition carries in an arbitrary radix `b`, proves the unconditional base-`b` digit-sum identity and three-way characterization of carry-free addition, deduces Kummer's closed-form digit-sum theorem for prime valuations of binomial coefficients, and constructs fixed-width radix-`b` array read/write lenses generalizing binary bit-fields (`TauCeti.Data.Nat.BitField`).

**Main declarations**

- `Nat.radixCarry`: total number of positional carries when adding `m` and `n` in base `b`.
- `Nat.sub_one_mul_radixCarry_add_sum_digits_add`: universal base-`b` digit-sum identity `(b - 1) * radixCarry b m n + (digits b (m + n)).sum = (digits b m).sum + (digits b n).sum`.
- `Nat.sum_digits_add_le`: subadditivity of base-`b` digit sums for all `b, m, n : ℕ`.
- `Nat.IsCarryFree`: predicate asserting `2 ≤ b` and `radixCarry b m n = 0`.
- `Nat.isCarryFree_tfae`: three-way equivalence between carry-free addition, digit-sum additivity, and pointwise non-overflowing base-`b` digits.
- `Nat.factorization_choose_add_eq_radixCarry`, `Nat.sub_one_mul_factorization_choose_eq_sum_digits_sub`, `Nat.Prime.not_dvd_choose_iff_isCarryFree`: Kummer's carry and digit-sum formulas for `v_p(choose n k)`.
- `Nat.radixField`, `Nat.setRadixField`: fixed-width radix-`b` digit-block read and point-update operators satisfying all four array-lens axioms (`radixField_setRadixField`, `setRadixField_radixField`, `setRadixField_setRadixField_same`, `setRadixField_comm`) and specializing unconditionally at `b = 2` to `Nat.bitField` and `Nat.setBitField`.
- `Nat.radixFieldEquiv`: explicit bijection `Fin (b ^ (w * k)) ≃ (Fin k → Fin (b ^ w))` for `0 < b`.

**Literature-linked results**

- *theorem, exact match* — Kummer's carry theorem v_p(C(a+b,a)) = carries_p(a,b), Legendre digit-sum identity, carry-free characterization, and Lean totalized clamping for b &lt; 2. (7 declarations; Kummer 1852; Graham, Knuth & Patashnik 1994)

**Sources**: Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Kummer 1852](https://doi.org/10.1515/crll.1852.44.93), *Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen*


### Base-`b` Logarithms, Positional Digit Fibers, and Binary Comparison Bounds

`PaperLib.Data.Nat.RadixLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/RadixLog.lean) · 31 public theorems · 1 definitions · 537 lines

This module bridges integer logarithms `Nat.log b n` with real logarithms `Real.logb b n`, develops finite positional digit-indicator fibers `Nat.radixDigitFiber` on `{1, …, b ^ (p + 1) - 1}` with exact indicator reconstruction and uniqueness, and proves sharp exponential and logarithmic comparison inequalities comparing base `2` with general bases `b > 2`.

**Main declarations**

- `Real.logb_natCast_nonneg`, `Int.floor_logb_natCast`, `Nat.floor_logb_natCast`, `Real.logb_natCast_eq_natLog_add_fract`, `Int.floor_div_logb_eq_natLog`, `Nat.floor_div_logb_eq_natLog`, `Nat.log_eq_iff_pow_le_and_lt_pow`, `Nat.log_le_iff_le_pow_succ_sub_one`: exact bridges between `Nat.log b n`, `Int.floor`, `Nat.floor`, and `Real.logb` on positive natural numbers.
- `Nat.radixDigitFiber`, `Nat.radixDigitFiber_def`, `Nat.mem_radixDigitFiber_iff`, `Nat.radixDigitFiber_subset_Icc`, `Nat.disjoint_radixDigitFiber`, `Nat.pow_mul_mem_radixDigitFiber`, `Nat.radixDigitFiber_nonempty`, `Nat.eq_sum_range_sum_Ico_ite_div_pow_mod`, `Nat.eq_sum_radixDigitFiber_indicator`, `Nat.eq_sum_radixDigitFiber_two`, `Nat.eq_of_mem_radixDigitFiber_iff`, `Nat.radixDigitFiber_injOn`, `Nat.card_image_radixDigitFiber`: finite positional digit-value fibers on `{1, …, b ^ (p + 1) - 1}`, disjointness across nonzero digits, indicator-sum reconstruction, and injectivity of the digit-fiber signature.
- `Nat.le_two_pow_sub_two_of_four_le`, `Nat.lt_two_pow_sub_one_of_three_le`, `Nat.pow_sub_one_lt_two_pow_mul_sub_one`, `Nat.three_pow_succ_lt_two_pow_two_mul_add_one`, `Nat.log_two_add_one_le_mul_log_add_one`, `Nat.log_two_add_one_eq_iff`, `Nat.log_two_add_one_lt_of_ne`, `Nat.pow_div_sub_one_lt_two_pow_sub_one`, `Real.two_pow_sub_one_gt_of_two_lt`, `Real.logb_two_div_sub_one_lt_one`, `Real.two_pow_sub_one_gt_rpow_floor`: sharp comparison bounds between base `2` and bases `b > 2`.

**Literature-linked results**

- *theorem, close match* — Exact equivalence between Nat.log b n and floor(log_b n), digit-length fibers over positional intervals, and bit-length comparison bounds. (6 declarations; Graham, Knuth & Patashnik 1994; Knuth 1997)

**Sources**: Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; Knuth 1997, *The Art of Computer Programming. Vol. 1: Fundamental Algorithms*; [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*


### Base-`b` Repunits, Repdigits, and Repeated Digit Blocks

`PaperLib.Data.Nat.Repdigit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/Repdigit.lean) · 42 public theorems · 2 definitions · 409 lines

Flags: 2 formalization caveats

This module develops the arithmetic, modular, and positional-digit theory of base-`b` repunits `Nat.repunit b i = ∑ j ∈ Finset.range i, b ^ j` and base-`b` repdigits `Nat.IsRepdigit b n`.

**Main declarations**

- `Nat.repunit`, `Nat.repunit_def`: length-`i` base-`b` repunit `∑ j ∈ Finset.range i, b ^ j`.
- `Nat.repunit_zero`, `Nat.repunit_one`, `Nat.repunit_zero_base_succ`, `Nat.repunit_one_base`, `Nat.repunit_succ`, `Nat.repunit_succ'`, `Nat.repunit_add`, `Nat.repunit_mul`, `Nat.repunit_pos`, `Nat.repunit_pos_iff`: boundary evaluations, step recurrences, block concatenation, and positivity.
- `Nat.sub_one_mul_repunit`, `Nat.repunit_eq_pow_sub_one_div`: geometric-sum identities over `ℕ`.
- `Nat.repunit_modEq_one`, `Nat.repunit_mod_base`, `Nat.repunit_modEq_one_add_base`, `Nat.repunit_mod_base_sq`, `Nat.intCast_repunit_modEq_add_one`, `Nat.add_one_dvd_repunit_two_mul`, `Nat.repunit_two_mul_add_one_modEq_one`: modular congruences modulo divisors of `b`, `b ^ 2`, and `b + 1`.
- `Nat.ofDigits_replicate`, `Nat.digits_mul_repunit`, `Nat.ofDigits_pow_replicate`, `Nat.digits_mul_repunit_pow`, `Nat.ofDigits_flatten_replicate`, `Nat.digits_ofDigits_mul_repunit_pow`: positional-digit and repeated digit-block bridges.
- `Nat.IsRepdigit`, `Nat.isRepdigit_def`, `Nat.isRepdigit_iff`, `Nat.IsRepdigit.pos`, `Nat.IsRepdigit.two_le_base`, `Nat.isRepdigit_of_single_digit`, `Nat.isRepdigit_repunit`, `Nat.isRepdigit_iff_exists_digits_eq_replicate`, `Nat.isRepdigit_iff_digits_nonempty_forall_eq`, `Nat.isRepdigit_iff_pos_and_digits_const`: base-`b` repdigit predicate and three-way canonical digit-list characterizations.
- `Nat.isRepdigit_ten_666`, `Nat.not_isRepdigit_ten_12`, `Nat.not_isRepdigit_ten_zero`, `Nat.not_isRepdigit_one_two`, `Nat.exists_isRepdigit`, `Nat.exists_not_isRepdigit`, `Nat.exists_isRepdigit_of_two_le`: concrete positive/negative benchmark witnesses and base-sharpness witnesses.

**Sources**: [Hardy, Wright, Heath-Brown & Silverman 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Yates 1982](https://openalex.org/W614867611), *Repunits and Repetends*


### Base-`b` Repunits, Exponential GCD Laws, and Non-Squareness

`PaperLib.Data.Nat.Repunit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/Repunit.lean) · 46 public theorems · 0 definitions · 863 lines

This module develops the arithmetic theory of base-`b` repunits `Nat.baseRepunit b n` (defined in `PaperLib.Computability.Automata.Substitution` via `baseRepunit b 0 = 0` and `baseRepunit b (n + 1) = 1 + b * baseRepunit b n`). Within PaperLib, all results are proved unconditionally under standard Lean axioms, covering:

- Geometric-sum, closed-form, additive, multiplicative, dyadic-product, and order laws for `Nat.baseRepunit b n`.
- Divisibility and the unconditional greatest common divisor law `Nat.gcd (baseRepunit b m) (baseRepunit b n) = baseRepunit b (Nat.gcd m n)`, together with divisibility and coprimality equivalences and quotient coprimality.
- Modular non-squareness obstructions for `b ^ n - 1` (`Even b`, `0 < b`, `2 ≤ n`), base-`b` repunits with `b % 4 = 2` or `b % 8 = 4`, decimal monodigits `d * baseRepunit 10 n` (`1 ≤ d ≤ 9`, `2 ≤ n`), and products `baseRepunit b m * baseRepunit b n` when `Nat.Coprime m n` or `Nat.gcd m n = 2`.
- Small-length non-squareness for `baseRepunit b 3` (`1 ≤ b`), `baseRepunit b 4` (`2 ≤ b`, `Even b`), and `baseRepunit b 5` (`4 ≤ b`).
- Pell-descent obstruction (`b * u ^ 2 ≠ (b - 1) * v ^ 2 + 1` for `2 ≤ b` and `Even u`), non-squareness of odd-length even-base repunits (`Nat.not_isSquare_baseRepunit_of_even_of_odd`), non-squareness of `10 ^ m + 1` (`1 ≤ m`) and `baseRepunit (10 ^ d) a` (`1 ≤ d`, `2 ≤ a`), and complete unconditional non-squareness of products of distinct decimal repunits `baseRepunit 10 m * baseRepunit 10 n` and `(10 ^ m - 1) * (10 ^ n - 1)` (`1 ≤ m`, `1 ≤ n`, `m ≠ n`), together with concrete evaluations and sharpness witnesses (`baseRepunit 3 5 = 11 ^ 2`, `baseRepunit 7 4 = 20 ^ 2`, and `baseRepunit 2 3 * baseRepunit 2 6 = 21 ^ 2`).

**Main results**

- `Nat.baseRepunit_one`, `Nat.baseRepunit_one_base`, `Nat.baseRepunit_pos`, `Nat.baseRepunit_eq_zero_iff`, `Nat.baseRepunit_eq_geomSum`, `Nat.mul_baseRepunit_eq_pow_sub_one`, `Nat.baseRepunit_eq_pow_sub_one_div`, `Nat.baseRepunit_add`, `Nat.baseRepunit_add_comm`, `Nat.baseRepunit_mul`, `Nat.baseRepunit_two_mul`, `Nat.baseRepunit_two_pow`, `Nat.baseRepunit_strictMono`, `Nat.baseRepunit_lt_pow`, `Nat.pow_pred_le_baseRepunit`: algebraic, geometric-sum, and order laws for `Nat.baseRepunit`.
- `Nat.baseRepunit_dvd_baseRepunit_of_dvd`, `Nat.gcd_baseRepunit`, `Nat.baseRepunit_dvd_baseRepunit_iff`, `Nat.coprime_baseRepunit_iff`, `Nat.coprime_baseRepunit_base`, `Nat.coprime_div_gcd_baseRepunit`: divisibility, exact GCD, and coprimality laws.
- `Nat.not_isSquare_pow_sub_one_of_even`, `Nat.not_isSquare_ten_pow_sub_one`, `Nat.baseRepunit_mod_four_of_mod_four_eq_two`, `Nat.not_isSquare_baseRepunit_of_mod_four`, `Nat.not_isSquare_baseRepunit_ten`, `Nat.not_isSquare_digit_mul_baseRepunit_ten`, `Nat.baseRepunit_mod_eight_of_mod_eight_eq_four`, `Nat.not_isSquare_baseRepunit_of_mod_eight_eq_four`, `Nat.not_isSquare_mul_baseRepunit_of_coprime`, `Nat.not_isSquare_mul_baseRepunit_of_gcd_eq_two`: modular non-squareness laws.
- `Nat.not_isSquare_baseRepunit_three`, `Nat.not_isSquare_baseRepunit_four`, `Nat.not_isSquare_baseRepunit_five`: small-length non-squareness laws.
- `Nat.mul_sq_ne_pred_mul_sq_add_one_of_even`, `Nat.not_isSquare_baseRepunit_of_even_of_odd`, `Nat.not_isSquare_ten_pow_add_one`, `Nat.not_isSquare_baseRepunit_ten_pow`, `Nat.not_isSquare_mul_baseRepunit_ten`, `Nat.not_isSquare_mul_ten_pow_sub_one`: Pell-descent obstruction and unconditional non-squareness of distinct decimal repunit products.
- `Nat.baseRepunit_ten_three_witness`, `Nat.gcd_baseRepunit_ten_six_four_witness`, `Nat.isSquare_baseRepunit_ten_one_sharpness_witness`, `Nat.isSquare_baseRepunit_three_five_sharpness_witness`, `Nat.isSquare_baseRepunit_seven_four_sharpness_witness`, `Nat.isSquare_mul_baseRepunit_two_three_six_sharpness_witness`: concrete evaluations and boundary sharpness witnesses.

**Sources**: [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*


### Krčadinac's Second Upper Fibonacci Sequence, Spectral Root, and Generating Functions

`PaperLib.Data.Nat.SecondUpperFib` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/SecondUpperFib.lean) · 62 public theorems · 3 definitions · 836 lines

Krčadinac's second upper Fibonacci sequence `(Nat.secondUpperFib k)_{k ∈ ℕ}` is the nonnegative linear recurrence defined by `a_0 = 0`, `a_1 = a_2 = a_3 = 1`, and `a_{k + 4} = a_{k + 3} + a_{k + 2} + a_k`, whose shifted entries `a_{m + 2}` enumerate binary strings of length `m` having no isolated `1` bits. Eliminating the spurious root `-1` of its quartic characteristic polynomial `X^4 - X^3 - X^2 - 1 = (X + 1)(X^3 - 2 X^2 + X - 1)` yields the signed third-order recurrence `a_{k + 3} = 2 a_{k + 2} - a_{k + 1} + a_k` over `ℤ` and `ℝ`.

**Main declarations**

- `Nat.secondUpperFib`: Krčadinac's second upper Fibonacci sequence, with initial values `secondUpperFib_zero` through `secondUpperFib_ten`, monotonicity (`secondUpperFib_monotone`), positivity (`secondUpperFib_pos`, `secondUpperFib_pos_iff`, `secondUpperFib_eq_zero_iff`), exponential bound (`secondUpperFib_le_two_pow`), and signed three-step recurrences (`secondUpperFib_add_three_int`, `secondUpperFib_add_three_real`).
- `Real.secondUpperGoldenMean`: explicit Cardano real root `ψ` of `X^3 - 2 X^2 + X - 1 = 0`, with radicand positivity (`secondUpperGoldenMean_radicand_add_pos`, `secondUpperGoldenMean_radicand_sub_pos`), cubic/quartic and reciprocal equations (`secondUpperGoldenMean_cubic`, `secondUpperGoldenMean_quartic`, `inv_secondUpperGoldenMean_cubic`, `inv_secondUpperGoldenMean_quartic`), uniqueness (`eq_secondUpperGoldenMean_of_cubic`), tight numerical enclosures (`secondUpperGoldenMean_gt_17548776`, `secondUpperGoldenMean_lt_17548777`, `secondUpperGoldenMean_gt_17548`, `secondUpperGoldenMean_lt_17549`), and denominator factorization and positivity (`secondUpperGoldenMean_cubic_poly_factor`, `secondUpperGoldenMean_quad_factor_pos`, `secondUpperGoldenMean_cubic_poly_pos`, `secondUpperGoldenMean_quartic_poly_pos`).
- `Real.secondUpperFibAsymptoticConst`: spectral amplitude `c = (ψ - 1) / (3 ψ^2 - 4 ψ + 1)`, with pure-real asymptotic convergence (`tendsto_secondUpperFib_sub_const_mul_pow`, `tendsto_secondUpperFib_div_pow`, `tendsto_secondUpperFib_succ_div`, `tendsto_secondUpperFib_add_div`, `tendsto_secondUpperFib_div_add`) and sharp exponential upper bound (`exists_secondUpperFib_le_const_mul_pow`).
- `Real.summable_secondUpperFib_mul_pow`, `Real.hasSum_secondUpperFib_add_two_mul_pow`, `Real.tsum_secondUpperFib_add_two_mul_pow`, `Real.hasSum_secondUpperFib_mul_pow`, `Real.tsum_secondUpperFib_mul_pow`, `Real.secondUpperFib_gf_eq_quartic`: ordinary generating functions of `Nat.secondUpperFib` on `|z| < ψ⁻¹`.
- `Real.summable_fib_mul_pow`, `Real.hasSum_fib_mul_pow`, `Real.hasSum_fib_add_two_mul_pow`, `Real.tsum_fib_mul_pow`, `Real.tsum_fib_add_two_mul_pow`: ordinary generating functions of `Nat.fib` on `|z| < Real.goldenRatio⁻¹`.

**Literature-linked results**

- *theorem, close match* — Second upper Fibonacci recurrence (order 4 / cubic characteristic X^3 - 2X^2 + X - 1), explicit Cardano real root, rational generating function, and asymptotic ratio limit. (9 declarations; Flajolet & Sedgewick 2009; Stanley 2012)
- *theorem, exact match* — Generating-function convergence and exact rational sums for Fibonacci power series sum F_n x^n. (3 declarations; Koshy 2001; Vajda 1989)

**Sources**: [Stanley 2012](https://www.cambridge.org/9781107602625), *Enumerative combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Vajda 1989](https://openalex.org/W2004487546), *Fibonacci and Lucas Numbers, and the Golden Section: Theory and Applications*


### Quarter-Square Symmetric Pairing on Natural and Positive Numbers

`PaperLib.Data.Nat.SymmetricPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/SymmetricPairing.lean) · 68 public theorems · 13 definitions · 793 lines

Standard pairing functions such as `Nat.pair`, `Nat.cantorPair`, and `Nat.boustrophedonPair` break coordinate symmetry. Ordering pairs modulo transposition (`Sym2 ℕ`, canonically represented by `{p : ℕ × ℕ // p.2 ≤ p.1}`) along successive antidiagonals `x + y = d` in increasing order of `min x y` yields the **quarter-square symmetric pairing** `Nat.symmPair m n = ⌊(m + n + 1)² / 4⌋ + min m n`, equivalently `((m + n + 1)² - (m + n + 1) % 2) / 4 + min m n`, together with its positive-integer shift `PNat.symmPair m n = ⌊(m + n - 1)² / 4⌋ + min m n` on `ℕ+ × ℕ+`.

**Main definitions**

- `Nat.quarterSq`: the quarter-square sequence `⌊k² / 4⌋`.
- `Nat.symmPair`: the quarter-square symmetric pairing on `ℕ × ℕ`.
- `Nat.symmDiag`, `Nat.symmUnpair`: square-root diagonal index and ordered unpairing `ℕ → {p : ℕ × ℕ // p.2 ≤ p.1}`.
- `Nat.symmOrderedEquiv`, `Nat.symmPairEquiv`: explicit bijections `{p : ℕ × ℕ // p.2 ≤ p.1} ≃ ℕ` and `Sym2 ℕ ≃ ℕ`.
- `PNat.symmPair`, `PNat.symmUnpair`, `PNat.symmOrderedEquiv`, `PNat.symmPairEquiv`: shifted positive-integer symmetric pairing `Sym2 ℕ+ ≃ ℕ+`.
- `Equiv.symmEquivOfEquiv`: functorial transfer of `Sym2 α ≃ α` across any equivalence `α ≃ ℕ`.

**Main results**

- `Nat.four_dvd_sq_sub_mod`, `Nat.quarterSq_eq_sub_mod`, `Nat.quarterSq_succ_sub_quarterSq`: exact divisibility `4 ∣ k² - k % 2`, parity-residue representation, and block width `⌊(k + 1) / 2⌋`.
- `Nat.cast_symmPair_rat`, `Nat.symmPair_comm`: exact rational cast without truncation ambiguity and coordinate symmetry.
- `Nat.quarterSq_succ_le_iff_le_symmDiag`, `Nat.symmDiag_symmPair`, `Nat.symmUnpair_symmPair`, `Nat.symmPair_symmUnpair`: Galois equivalence, diagonal recovery, and two-sided inverse laws.
- `Nat.symmPair_eq_iff`, `Nat.image_symmPair_antidiagonal`, `Nat.symmPair_lt_symmPair_iff`: collision characterization by `Sym2 ℕ`, antidiagonal interval images, and antidiagonal-lexicographic order isomorphism.
- `PNat.coe_symmPair`, `PNat.cast_symmPair_rat`, `PNat.symmPair_eq_iff`, `PNat.symmPair_lt_symmPair_iff`, `Equiv.symmEquivOfEquiv_mk`: positive-integer shift laws and countable transfer evaluation.

**Sources**: Enderton 1977, *Elements of Set Theory*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively Enumerable Sets and Degrees*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Lew & Rosenberg 1978](https://doi.org/10.1016/0022-314x(78)90035-5), *Polynomial indexing of integer lattice-points I. General concepts and quadratic polynomials*


### Tribonacci Numbers, Carlitz–Scoville–Hoggatt Representations, and the Tribonacci Shift

`PaperLib.Data.Nat.Tribonacci` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/Tribonacci.lean) · 155 public theorems · 15 definitions · 1,451 lines

This module develops the Tribonacci sequence `(Nat.trib n)_{n ∈ ℕ}` (`T_0 = 0`, `T_1 = T_2 = 1`, `T_{n + 3} = T_{n + 2} + T_{n + 1} + T_n`), the Carlitz–Scoville–Hoggatt (tribonacci) binary representation of natural numbers avoiding three consecutive `1`-bits (`111`), the MSB-first companion-matrix linear-algebra state `List.tribState`, the LSB-first `+1` carry automaton `List.tribCarryLSB`, and the tribonacci shift `Nat.tribShift`.

**Main declarations**

- `Nat.trib`: the Tribonacci sequence `T_0 = 0`, `T_1 = T_2 = 1`, `T_{n + 3} = T_{n + 2} + T_{n + 1} + T_n`, with monotonicity (`trib_mono`), strict monotonicity on `{n | 2 ≤ n}` (`trib_strictMonoOn`), and positivity (`trib_pos`, `trib_pos_iff`).
- `List.leadingOnes`, `List.leadingZeros`, `List.trailingOnes`, `List.trailingZeros`: leading and trailing run lengths of `true` and `false` in binary lists.
- `List.No111`, `List.IsTribRep`, `List.tribVal`: binary words avoiding `111`, canonical nonempty leading-`1` representations, MSB-first weighted value, sharp upper/lower bounds (`tribVal_lt_trib_length_add_two`, `trib_length_add_one_le_tribVal`), and fixed-length and canonical uniqueness (`No111.eq_of_length_eq_of_tribVal_eq`, `IsTribRep.eq_of_tribVal_eq`).
- `List.tribStep`, `List.tribState`: MSB-first companion-matrix state on `ℤ × ℤ × ℤ`, with leading-`0` invariance (`tribState_false_cons`), block append law (`tribState_append`), nonnegativity (`tribState_nonneg`), and linear value formulas (`tribVal_eq_tribState`, `tribVal_append_false_eq_tribState`).
- `List.tribCarryLSB`: LSB-first `+1` carry automaton preserving `No111` (`No111.no111_tribCarryLSB`) and no-trailing-zero (`tribCarryLSB_noTrailingZero`), unified state-delta theorem (`tribState_reverse_tribCarryLSB`), `+1` value increment (`tribVal_reverse_tribCarryLSB`), and trailing-zero modulo-`3` law (`leadingZeros_tribCarryLSB_mod_three`).
- `Nat.tribRep`, `Nat.tribRepEquiv`: canonical tribonacci representation and bijection `ℕ ≃ {w : List Bool // w.IsTribRep}`.
- `Nat.tribShift`: tribonacci successor-bit shift `σ(n) := (n.tribRep ++ [false]).tribVal`, with exact step law `tribShift (m + 1) - tribShift m = if m.tribRep.trailingOnes = 2 then 1 else 2`, strict monotonicity (`tribShift_strictMono`), range characterization (`mem_range_tribShift_iff`), and trailing-zero modulo-`3` theorem (`trailingZeros_tribRep_mod_three`).

**Literature-linked results**

- *theorem, close match* — Canonical Tribonacci (no-111) numeration theorem, carry-propagation LSB normalization transducer, and Tribonacci shift operator characterization. (9 declarations; Carlitz, Scoville & Hoggatt 1972; Carlitz, Scoville & Hoggatt 1972)

**Sources**: [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Feinberg 1963](https://doi.org/10.1080/00150517.1963.12431573), *Fibonacci-Tribonacci*; [Spickerman 1982](https://doi.org/10.1080/00150517.1982.12430006), *Binet’s Formula for the Tribonacci Sequence*; [Tan & Wen 2006](https://doi.org/10.1016/j.ejc.2006.07.007), *Some properties of the Tribonacci sequence*; [Carlitz, Scoville & Hoggatt 1972](https://doi.org/10.1080/00150517.1972.12430969), *Fibonacci Representations of Higher Order*; [Carlitz, Scoville & Hoggatt 1972](https://doi.org/10.1080/00150517.1972.12430967), *Fibonacci Representations*


### Companion Lucas Numbers, Determinant Identities, and Zeckendorf Order

`PaperLib.Data.Nat.Zeckendorf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/Zeckendorf.lean) · 65 public theorems · 3 definitions · 806 lines

Alongside the Fibonacci sequence `(Nat.fib n)_{n ∈ ℕ}`, the companion Lucas sequence `(Nat.lucas n)_{n ∈ ℕ}` (`L_0 = 2`, `L_1 = 1`, `L_{n + 2} = L_n + L_{n + 1}`) encodes the trace of the `n`-th power of the Fibonacci transition matrix, while Zeckendorf's theorem represents every natural number `n` uniquely as `(n.zeckendorf.map Nat.fib).sum` indexed by a strictly decreasing list `n.zeckendorf` of non-consecutive integers at least `2`.

**Main declarations**

- `Nat.lucas`: the companion Lucas sequence `L_0 = 2`, `L_1 = 1`, `L_{n + 2} = L_n + L_{n + 1}`, with strict monotonicity on `{n | 1 ≤ n}` (`lucas_strictMonoOn`), linear and doubling identities (`two_mul_fib_succ`, `lucas_succ_eq_fib_add_fib_add_two`, `lucas_add_two_mul_fib`, `fib_two_mul_eq_fib_mul_lucas`), `ℤ`-valued norm and doubling laws (`lucas_sq_sub_five_mul_fib_sq`, `lucas_two_mul_intCast`), and period-`3` greatest-common-divisor dichotomy (`gcd_fib_lucas`, `coprime_fib_lucas_iff`).
- `Nat.fib_add_two_mul_fib_sub_sq`, `Nat.fib_add_one_mul_fib_sub_one_sub_sq`, `Nat.fib_add_mul_fib_succ_sub`, `Nat.fib_mul_fib_succ_sub`, `Nat.fib_add_sq_sub_fib_add_two_mul`, `Nat.fib_sq_sub_fib_add_mul_fib_sub`: Cassini's, d'Ocagne's, and Catalan's identities in `ℤ`.
- `List.IsZeckendorfRep.two_le_of_mem`, `List.IsZeckendorfRep.pairwise_gt`, `List.IsZeckendorfRep.nodup`, `Nat.zeckendorf_fib`: structural properties of valid Zeckendorf representations and singleton Fibonacci representations.
- `Nat.sum_range_fib_two_mul_add_two`, `Nat.zeckendorf_fib_two_mul_add_one_sub_one`, `Nat.two_mul_length_zeckendorf_le_greatestFib`, `Nat.two_mul_length_zeckendorf_fib_odd_sub_one`: even-indexed Fibonacci sums and sharp extremal length bounds for `Nat.zeckendorf`.
- `List.IsZeckendorfRep.sum_map_fib_lt_iff_lex`, `Nat.zeckendorf_lex_iff_lt`, `Nat.zeckendorf_lt_iff`, `Nat.zeckendorf_le_iff`, `Nat.zeckendorfOrderIso`: lexicographic order characterization of Fibonacci sums and bundled order isomorphism `ℕ ≃o {l : List ℕ // l.IsZeckendorfRep}`.
- `Nat.fibSuccShift`: Carlitz–Knuth Fibonacci successor shift `n ↦ (n.zeckendorf.map fun k ↦ fib (k + 1)).sum`, with Zeckendorf shift law `zeckendorf_fibSuccShift`, strict monotonicity `fibSuccShift_strictMono`, inflation bounds `le_fibSuccShift` and `lt_fibSuccShift`, and range characterization `mem_range_fibSuccShift_iff`.

**Literature-linked results**

- *theorem, exact match* — Lucas numbers L_n and classical Fibonacci–Lucas identities: d'Ocagne's identity, Cassini's identity, Catalan's identity, L_n^2 - 5 F_n^2 = 4(-1)^n, and gcd(F_n, L_n). (7 declarations; Lucas 1878; Koshy 2001; Vajda 1989)
- *theorem, close match* — Order-isomorphism between N and lexicographically ordered non-consecutive Fibonacci representations (Zeckendorf theorem), summand-length bounds, and Fibonacci index shift. (5 declarations; Brown 1964; Carlitz, Scoville & Hoggatt 1972; Grabner, Tichy, Nemes & Pethő 1994)

**Sources**: Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Koshy 2001](https://doi.org/10.1002/9781118033067), *Fibonacci and Lucas Numbers with Applications*; [Vajda 1989](https://openalex.org/W2004487546), *Fibonacci and Lucas Numbers, and the Golden Section: Theory and Applications*; [Lucas 1878](https://doi.org/10.2307/2369308), *Théorie des fonctions numériques simplement périodiques*; [Brown 1964](https://doi.org/10.1080/00150517.1964.12431482), *Zeckendorf’s Theorem and Some Applications*; [Carlitz, Scoville & Hoggatt 1972](https://doi.org/10.1080/00150517.1972.12430967), *Fibonacci Representations*; [Grabner, Tichy, Nemes & Pethő 1994](https://doi.org/10.1016/0893-9659(94)90025-6), *Generalized Zeckendorf expansions*


