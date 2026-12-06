# Bit Vec

Area `PaperLib.Data.BitVec` of DeepMind's PaperLib: 5 modules, 305 public theorems, 71 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryDeBruijn` | 25 | Binary De Bruijn Cycles and Flye Sainte-Marie–de Bruijn / BEST Enumeration |
| `CarryGrayPopcount` | 89 | Bit-Vector Two's-Complement Carry Algebra, Gray Codes, and Kernighan Popcount |
| `CarrylessHenselInverse` | 81 | Carry-Less Multiplication, CRC Burst Error Detection, and 2-Adic Newton Inversion |
| `GrayPopcountWalsh` | 65 | Binary-Reflected Gray Code, Bit-Vector Popcount, and Boolean Walsh–Hadamard Transform |
| `SignedOverflowSwar` | 45 | Two's-Complement Signed Overflow, Kernighan/SWAR Bit-Tricks, and Barrett Division |

### Binary De Bruijn Cycles and Flye Sainte-Marie–de Bruijn / BEST Enumeration

`PaperLib.Data.BitVec.BinaryDeBruijn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/BitVec/BinaryDeBruijn.lean) · 25 public theorems · 14 definitions · 1,492 lines

This module develops the theory and exact enumeration of binary de Bruijn cycles under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.BitVec.BinaryDeBruijn.deBruijnWindow`: cyclic length-`n` sliding window of a cyclic binary sequence `Fin (2 ^ n) → Bool`.
- `PaperLib.Data.BitVec.BinaryDeBruijn.IsBinaryDeBruijnCycle`: predicate asserting that the sliding-window map is bijective.
- `PaperLib.Data.BitVec.BinaryDeBruijn.deBruijnWindowEquiv`: induced equivalence `Fin (2 ^ n) ≃ BitVec n`.
- `PaperLib.Data.BitVec.BinaryDeBruijn.rotateDeBruijnSeq` and `PaperLib.Data.BitVec.BinaryDeBruijn.deBruijnCycleEquivRootedProdFin`: cyclic rotation and canonical rooted-phase product decomposition.

**Main results**

- `PaperLib.Data.BitVec.BinaryDeBruijn.deBruijnCycle_binaryWindow_exactBijection`: exact sliding-window bijection criterion, together with cyclic-rotation invariance and unique `0#n`-rooting (`PaperLib.Data.BitVec.BinaryDeBruijn.existsUnique_rotateDeBruijnSeq_window_zero`).
- `PaperLib.Data.BitVec.BinaryDeBruijn.flySpeckBest_eulerianDeBruijn_count`: Flye Sainte-Marie–de Bruijn / BEST exact count `2 ^ (2 ^ (n - 1) - n)` of `0#n`-rooted binary de Bruijn cycles of order `n ≥ 1`, proved via the spectral Laplacian of the de Bruijn digraph, the directed Matrix-Tree theorem, and the BEST correspondence with spanning in-trees (arborescences).
- `PaperLib.Data.BitVec.BinaryDeBruijn.card_isBinaryDeBruijnCycle`: total count `2 ^ (2 ^ (n - 1))` of phase-labelled binary de Bruijn cycles of order `n ≥ 1`.
- `PaperLib.Data.BitVec.BinaryDeBruijn.exists_isBinaryDeBruijnCycle_rooted` and `PaperLib.Data.BitVec.BinaryDeBruijn.exists_isBinaryDeBruijnCycle`: existence for every order.

**Sources**: [van Aardenne-Ehrenfest & de Bruijn 2009](https://doi.org/10.1007/978-0-8176-4842-8_12), *Circuits and Trees in Oriented Linear Graphs*; [Fredricksen & Maiorana 1978](https://doi.org/10.1016/0012-365x(78)90002-x), *Necklaces of beads in k colors and k-ary de Bruijn sequences*; Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*


### Bit-Vector Two's-Complement Carry Algebra, Gray Codes, and Kernighan Popcount

`PaperLib.Data.BitVec.CarryGrayPopcount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/BitVec/CarryGrayPopcount.lean) · 89 public theorems · 10 definitions · 1,300 lines

This module formalizes foundational bit-vector identities from Warren's *Hacker's Delight* over `BitVec w` for arbitrary bit-width `w : ℕ`, using standard Lean axioms and reusing `PaperLib.Data.Nat.Popcount` for natural-number binary Hamming weight and Hamming distance.

**Main definitions**

- `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecAvgFloor`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecAvgCeil`: overflow-free floor and ceiling averages on `BitVec w`.
- `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecPopcount`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecHammingDist`: population count and Hamming distance on `BitVec w`.
- `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecToGray`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecGrayPrefixXor`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecFromGray`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecGrayEquiv`: binary-reflected Gray code encoder, log-depth prefix-XOR decoder, and equivalence on `BitVec w`.
- `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecClearLowest`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecLowestSetBit`: Kernighan lowest-set-bit clearing and isolation operators.

**Main results**

- Carry-save, borrow-save, overflow-free averages, and complement identities: `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_addEqXorPlusDoubleCarry_identity`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_add_eq_or_add_and`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_or_eq_xor_add_and`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_sub_eq_xor_sub_doubleBorrow`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecAvgFloor_toNat`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecAvgCeil_toNat`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_add_not_eq_allOnes`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_xor_not_eq_allOnes`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_neg_eq_not_add_one`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_allOnes_add_one`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_allOnes_eq_neg_one`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_sub_one_eq_add_allOnes`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_not_neg`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_neg_not`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_not_sub_one_eq_neg`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_sub_eq_add_not_add_one`, and `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_xor_eq_sub_sub_double_and`.
- Exact unsigned and signed addition-overflow characterizations (`w > 0`): `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_uaddOverflow_tfae` and `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_saddOverflow_tfae` together with individual equivalences relating `BitVec.uaddOverflow` / `BitVec.saddOverflow` to arithmetic range bounds, wrap-around order, MSB sign comparison, and pure bitwise MSB carry/overflow formulas.
- Population count, Hamming distance, and binary-reflected Gray code theorems: `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecPopcount_eq_toNat_popcount`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecPopcount_eq_card_filter_fin`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecPopcount_not`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecPopcount_xor_add_two_mul_and`, and `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_binaryToGray_bijective_hammingOne`.
- Kernighan's lowest-set-bit recurrence and power-of-two classification: `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_popcount_kernighanClearLowest_rec`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVecPopcount_lowestSetBit_of_ne_zero`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_isPowerOfTwo_iff_clearLowest_eq_zero`, `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_isPowerOfTwo_iff_lowestSetBit_eq_self`, and `PaperLib.Data.BitVec.CarryGrayPopcount.bitVec_isPowerOfTwo_iff_popcount_eq_one`.

**Sources**: [Bitner, Ehrlich & Reingold 1976](https://doi.org/10.1145/360336.360343), *Efficient generation of the binary reflected gray code and its applications*; Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*


### Carry-Less Multiplication, CRC Burst Error Detection, and 2-Adic Newton Inversion

`PaperLib.Data.BitVec.CarrylessHenselInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/BitVec/CarrylessHenselInverse.lean) · 81 public theorems · 23 definitions · 1,407 lines

This module formalizes three foundational algorithms for binary arithmetic over `BitVec w` and `Polynomial (ZMod 2)` under standard Lean axioms:

1. **Carry-less multiplication and the $\mathbb{F}_2[X]$ quotient ring isomorphism**: the canonical bijection `bitVecToPoly` / `polyToBitVec`, full carry-less multiplication `clmulFull`, truncated carry-less multiplication `clmul`, modular carry-less multiplication `clmulMod`, the ring wrappers `ClBitVecMod` and `ClBitVec`, and the ring isomorphisms `carrylessMul_gf2Poly_ringIso` and `carrylessMulTruncRingIso`.
2. **Cyclic redundancy check (CRC) error detection**: `crcRemainder`, `crcEncode`, `crcSyndrome`, Hamming weight `polyHammingWeight`, burst error predicates `IsBurstError`, single-bit/odd-weight/burst detection in `crcRemainder_burstError_detection`, burst-length sharpness, and concrete CRC-3 / CRC-4 witnesses.
3. **Dumas--Hensel 2-adic Newton--Raphson inversion on `BitVec w`**: `newtonInvStep`, `newtonInvIter`, parity characterization `odd_toNat_iff_getLsbD_zero`, quadratic precision doubling and uniqueness in `oddBitVec_henselNewton_quadraticInvert`, and concrete `BitVec 8` and `GF(16)` witnesses.

**Main definitions**

- `PaperLib.Data.BitVec.CarrylessHenselInverse.bitVecToPoly`, `PaperLib.Data.BitVec.CarrylessHenselInverse.polyToBitVec`: canonical correspondence between `BitVec w` and degree-`< w` polynomials in `Polynomial (ZMod 2)`.
- `PaperLib.Data.BitVec.CarrylessHenselInverse.clmulFull`, `PaperLib.Data.BitVec.CarrylessHenselInverse.clmul`, `PaperLib.Data.BitVec.CarrylessHenselInverse.clmulMod`: full, truncated, and modular carry-less multiplication on `BitVec w`.
- `PaperLib.Data.BitVec.CarrylessHenselInverse.ClBitVecMod`, `PaperLib.Data.BitVec.CarrylessHenselInverse.ClBitVec`: commutative ring wrappers for modular and truncated carry-less multiplication.
- `PaperLib.Data.BitVec.CarrylessHenselInverse.crcRemainder`, `PaperLib.Data.BitVec.CarrylessHenselInverse.crcEncode`, `PaperLib.Data.BitVec.CarrylessHenselInverse.crcSyndrome`, `PaperLib.Data.BitVec.CarrylessHenselInverse.IsBurstError`: CRC encoding, syndrome, and contiguous burst error predicates.
- `PaperLib.Data.BitVec.CarrylessHenselInverse.newtonInvStep`, `PaperLib.Data.BitVec.CarrylessHenselInverse.newtonInvIter`: 2-adic Newton--Raphson inversion iteration on `BitVec w`.

**Main results**

- `PaperLib.Data.BitVec.CarrylessHenselInverse.carrylessMul_gf2Poly_ringIso`
- `PaperLib.Data.BitVec.CarrylessHenselInverse.carrylessMulTruncRingIso`
- `PaperLib.Data.BitVec.CarrylessHenselInverse.crcRemainder_burstError_detection`
- `PaperLib.Data.BitVec.CarrylessHenselInverse.crcSyndrome_burstError_sharpness`
- `PaperLib.Data.BitVec.CarrylessHenselInverse.oddBitVec_henselNewton_quadraticInvert`

**Sources**: [Dumas 2013](https://doi.org/10.1109/tc.2013.94), *On Newton–Raphson Iteration for Multiplicative Inverses Modulo Prime Powers*; [Knuth 1981](https://openalex.org/W3021014091), *The Art of Computer Programming, Vol. 2: Seminumerical Algorithms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Binary-Reflected Gray Code, Bit-Vector Popcount, and Boolean Walsh–Hadamard Transform

`PaperLib.Data.BitVec.GrayPopcountWalsh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/BitVec/GrayPopcountWalsh.lean) · 65 public theorems · 14 definitions · 1,299 lines

This module formalizes the binary-reflected Gray code bijection on `BitVec w`, the bit-vector Hamming weight and Hamming metric with their carry-parity and cyclic hypercube Hamiltonian cycle properties, and the normalized Boolean Walsh–Hadamard transform, Parseval identity, XOR convolution, and bent equidistribution law, all under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.BitVec.GrayPopcountWalsh.toGrayCode`, `PaperLib.Data.BitVec.GrayPopcountWalsh.ofGrayCode`, `PaperLib.Data.BitVec.GrayPopcountWalsh.grayCodeEquiv`: binary-reflected Gray code encoder, decoder, and equivalence on `BitVec w`.
- `PaperLib.Data.BitVec.GrayPopcountWalsh.hammingWeight`, `PaperLib.Data.BitVec.GrayPopcountWalsh.hammingDist`: bit-vector Hamming weight and Hamming metric.
- `PaperLib.Data.BitVec.GrayPopcountWalsh.grayCycle`: cyclic Gray-code enumeration of `BitVec w`.
- `PaperLib.Data.BitVec.GrayPopcountWalsh.bitVecInner`, `PaperLib.Data.BitVec.GrayPopcountWalsh.walshCharacter`, `PaperLib.Data.BitVec.GrayPopcountWalsh.booleanWalshTransform`, `PaperLib.Data.BitVec.GrayPopcountWalsh.booleanWalshConvolution`: Walsh–Hadamard transform and XOR convolution on `BitVec w → ℝ`.
- `PaperLib.Data.BitVec.GrayPopcountWalsh.IsBooleanBent`: predicate for bent Boolean functions on `BitVec w`.

**Main results**

- `PaperLib.Data.BitVec.GrayPopcountWalsh.popcount_xor_parity_identity`: XOR–AND parity identity for bit-vector Hamming weight.
- `PaperLib.Data.BitVec.GrayPopcountWalsh.hammingDist_toGray_succ_eq_one`, `PaperLib.Data.BitVec.GrayPopcountWalsh.grayCycle_bijective`, `PaperLib.Data.BitVec.GrayPopcountWalsh.hammingDist_grayCycle_succ`: unit cyclic Hamming distance of Gray code increments and Hamiltonian cycle on the $w$-cube.
- `PaperLib.Data.BitVec.GrayPopcountWalsh.booleanWalshTransform_involutive`, `PaperLib.Data.BitVec.GrayPopcountWalsh.booleanWalshTransform_plancherel`, `PaperLib.Data.BitVec.GrayPopcountWalsh.booleanWalshTransform_parseval`, `PaperLib.Data.BitVec.GrayPopcountWalsh.booleanWalshTransform_convolution`: Walsh–Hadamard involution, Plancherel, Parseval, and XOR-convolution theorems on `BitVec w → ℝ`.
- `PaperLib.Data.BitVec.GrayPopcountWalsh.bent_equidistribution`, `PaperLib.Data.BitVec.GrayPopcountWalsh.exists_isBooleanBent_two`, `PaperLib.Data.BitVec.GrayPopcountWalsh.exists_not_isBooleanBent_two`, `PaperLib.Data.BitVec.GrayPopcountWalsh.not_isBooleanBent_const`: Rothaus–Dillon Hamming weight equidistribution for bent Boolean functions and positive/negative witnesses.

**Sources**: [Bitner, Ehrlich & Reingold 1976](https://doi.org/10.1145/360336.360343), *Efficient generation of the binary reflected gray code and its applications*; [Rothaus 1976](https://doi.org/10.1016/0097-3165(76)90024-8), *On “bent” functions*; Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*; [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*


### Two's-Complement Signed Overflow, Kernighan/SWAR Bit-Tricks, and Barrett Division

`PaperLib.Data.BitVec.SignedOverflowSwar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/BitVec/SignedOverflowSwar.lean) · 45 public theorems · 10 definitions · 963 lines

This module develops fixed-width bit-vector arithmetic identities and tree-parallel algorithms under standard Lean axioms:

1. **Two's-complement signed overflow**: Warren's sign-xor criteria for signed addition and subtraction overflow (`PaperLib.BitVec.twosComplement_signedOverflow_carryXor_iff` and `PaperLib.BitVec.twosComplement_signedSubOverflow_carryXor_iff`), bridged to `BitVec.saddOverflow` and `BitVec.ssubOverflow`.
2. **Population count and Kernighan lowest-bit tricks**: computable bit-vector population count `PaperLib.BitVec.bitVecPopcount` with complement, modular valuation, and reversal identities, Kernighan's lowest-set-bit clearing recurrence (`PaperLib.BitVec.kernighanLowestBit_clear_popcountPred_simp`), power-of-two characterization, and lowest-set-bit isolation (`x &&& -x`) decomposition.
3. **Tree-parallel SWAR popcount and bit-reversal**: function-to-bitvector constructor `PaperLib.BitVec.bitVecOfFn`, power-of-two mask hierarchy `PaperLib.BitVec.swarMask`, tree-parallel `PaperLib.BitVec.swarPopcount` proved equal to `bitVecPopcount` via non-overflowing lane sums, tree-parallel `PaperLib.BitVec.swarBitRev` proved equal to `BitVec.reverse`, and Warren's five 32-bit magic masks (`PaperLib.BitVec.warren32_swarMask_eq`).
4. **Barrett / Granlund–Montgomery unsigned division by constant**: exact division theorem `PaperLib.BitVec.granlundMontgomery_magicDiv_eq`, remainder identity `PaperLib.BitVec.granlundMontgomery_magicRem_eq`, wide-multiply `BitVec` realization `PaperLib.BitVec.granlundMontgomery_wideMul_eq`, and universal parameter existence `PaperLib.BitVec.exists_granlundMontgomery_magicParams` for every `d > 0`.

**Main definitions**

- `PaperLib.BitVec.bitVecPopcount`: Hamming weight of a `w`-bit vector `x : BitVec w`.
- `PaperLib.BitVec.bitVecOfFn`: constructs `BitVec w` from a Boolean index function `Fin w → Bool`.
- `PaperLib.BitVec.swarMask`: stage-`j` tree-parallel SWAR mask on `2 ^ k` bits.
- `PaperLib.BitVec.swarPopcountStep`, `PaperLib.BitVec.swarPopcount`: single reduction stage and full log-depth SWAR population count on `BitVec (2 ^ k)`.
- `PaperLib.BitVec.swarBitRevStep`, `PaperLib.BitVec.swarBitRev`: single butterfly stage and full log-depth SWAR bit-reversal on `BitVec (2 ^ k)`.

**Main results**

- `PaperLib.BitVec.twosComplement_signedOverflow_saddOverflow_iff`, `PaperLib.BitVec.twosComplement_signedOverflow_carryXor_iff`, `PaperLib.BitVec.twosComplement_toInt_add_eq_iff`: two's-complement addition wrap-around and Warren's sign-xor criterion.
- `PaperLib.BitVec.twosComplement_signedSubOverflow_ssubOverflow_iff`, `PaperLib.BitVec.twosComplement_signedSubOverflow_carryXor_iff`, `PaperLib.BitVec.twosComplement_toInt_sub_eq_iff`: two's-complement subtraction wrap-around and Warren's sign-xor criterion.
- `PaperLib.BitVec.bitVecPopcount_or_of_and_eq_zero`, `PaperLib.BitVec.bitVecPopcount_reverse`: disjoint-or additivity and reversal invariance for `bitVecPopcount`.
- `PaperLib.BitVec.kernighanLowestBit_clear_popcount_add_one`, `PaperLib.BitVec.kernighanLowestBit_clear_popcountPred_simp`, `PaperLib.BitVec.kernighanLowestBit_clear_eq_zero_iff_popcount_le_one`, `PaperLib.BitVec.isolateLowestBit_popcount_eq_one`, `PaperLib.BitVec.kernighan_isolateLowestBit_add_eq`: Kernighan lowest-bit clearing and isolation.
- `PaperLib.BitVec.swarPopcount_toNat_eq_bitVecPopcount`, `PaperLib.BitVec.swarBitRev_eq_reverse`, `PaperLib.BitVec.swarBitRev_involutive`, `PaperLib.BitVec.bitVecPopcount_swarBitRev`, `PaperLib.BitVec.warren32_swarMask_eq`: correctness of tree-parallel SWAR population count and bit-reversal.
- `PaperLib.BitVec.granlundMontgomery_magicDiv_eq`, `PaperLib.BitVec.granlundMontgomery_magicRem_eq`, `PaperLib.BitVec.granlundMontgomery_wideMul_eq`, `PaperLib.BitVec.exists_granlundMontgomery_magicParams`: Granlund–Montgomery / Barrett magic multiplication theorems and existence of magic parameters.

**Sources**: Knuth 2011, *The Art of Computer Programming, Volume 4A: Combinatorial Algorithms, Part 1*


