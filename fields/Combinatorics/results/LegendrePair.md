# Legendre Pair

Area `PaperLib.Combinatorics.LegendrePair` of DeepMind's PaperLib: 8 modules, 598 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Autocorrelation` | 79 | Periodic Autocorrelation, Spectral Duality, Compression, and Supplementary Difference Families |
| `Defs` | 80 | Quaternary Legendre Pairs, Periodic Correlations, and the Gray Map |
| `FinCompression` | 53 | Sequence Compression, Constant-PAF Predicate, and Cubic Cyclotomic Evaluation |
| `FinSeq` | 139 | Periodic Autocorrelation, Dihedral/Multiplier Symmetries, and Legendre Pairs on `Fin ℓ` |
| `FinSpectral` | 68 | Discrete Fourier Transform, Power Spectral Density, and Wiener--Khinchin |
| `Hadamard` | 43 | Binary and Quaternary Hadamard Matrices, Turyn Doubling, and Kotsireas–Winterhof Construction |
| `Quaternary` | 95 | Quaternary Legendre Pairs, Normalization, Spectral Characterization, and the Gray Reduction |
| `TwoCirculantHadamard` | 41 | Two-Circulant-Core Hadamard Matrices from Legendre Pairs |

### Periodic Autocorrelation, Spectral Duality, Compression, and Supplementary Difference Families

`PaperLib.Combinatorics.LegendrePair.Autocorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LegendrePair/Autocorrelation.lean) · 79 public theorems · 11 definitions · 948 lines

Algebraic, Fourier-analytic, and combinatorial theory of periodic cross-correlation and periodic autocorrelation on finite additive abelian groups and cyclic groups `ZMod ℓ`:

1. **Periodic cross-correlation and periodic autocorrelation** (`Function.periodicCrossCorr`, `Function.periodicAutocorr`): zero-shift evaluation and unitary identity, `⋆`-ring homomorphism transport, Hermitian shift symmetry, double-sum factorization, translation, unitary scaling, conjugation, conjugate-reversal, and `AddEquiv` invariances, plus even-function reflection symmetry under trivial involution.
2. **Positive-frequency cyclic DFT, power spectral density, midpoint evaluation, and divisor compression** (`ZMod.posDFT`, `ZMod.powerSpectralDensity`, `ZMod.evenIndexSum`, `ZMod.oddIndexSum`, `ZMod.halfCompress`, `ZMod.halfIntCompress`): bridge to `ZMod.dft`, Wiener–Khinchin duality, Parseval energy identity, midpoint alternating-sum formula on `ZMod (2 * m)`, coset-folding commutation of `Function.periodicAutocorr` with `ZMod.cyclicPeriodize`, and half-scaled rational and integer binary compressions.
3. **Supplementary difference families and signed binary indicator sequences** (`Finset.IsSupplementaryDifferenceFamily`, `Finset.signedIndicatorSeq`, `Finset.negSupportFinset`): double-counting parameter law, independent block translation and `AddEquiv` invariance, bijection between `Finset G` and `{1, -1}`-valued integer sequences, negation-closure characterization, exact periodic autocorrelation formula via `Finset.addDiffCount`, and concrete positive and negative witnesses on `ZMod 5`.

**Main declarations**

- `Function.periodicCrossCorr`, `Function.periodicAutocorr`, `Function.periodicAutocorr_zero_of_mem_unitary`, `Function.periodicCrossCorr_neg`, `Function.sum_periodicCrossCorr`, `Function.periodicAutocorr_translate`, `Function.periodicAutocorr_mul_left_of_mem_unitary`, `Function.periodicAutocorr_star_neg`, `Function.periodicCrossCorr_comp_addEquiv`, `Function.Even.periodicCrossCorr_comm`
- `ZMod.posDFT`, `ZMod.powerSpectralDensity`, `ZMod.dft_periodicAutocorr`, `ZMod.invDFT_powerSpectralDensity`, `ZMod.sum_powerSpectralDensity`
- `ZMod.evenIndexSum`, `ZMod.oddIndexSum`, `ZMod.evenIndexSum_add_oddIndexSum`, `ZMod.posDFT_midpoint`
- `ZMod.even_cyclicPeriodize`, `ZMod.periodicCrossCorr_cyclicPeriodize`, `ZMod.periodicAutocorr_cyclicPeriodize`, `ZMod.halfCompress`, `ZMod.halfIntCompress`, `ZMod.four_mul_periodicAutocorr_halfCompress`, `ZMod.cast_halfIntCompress_eq_halfCompress`, `ZMod.abs_halfIntCompress_le`, `ZMod.periodicAutocorr_halfIntCompress_cast`
- `Finset.IsSupplementaryDifferenceFamily`, `Finset.IsSupplementaryDifferenceFamily.sum_mul_sub_one_eq`, `Finset.signedIndicatorSeq`, `Finset.negSupportFinset`, `Finset.periodicAutocorr_signedIndicatorSeq`, `Finset.isSupplementaryDifferenceFamily_zmod_five`, `Finset.not_isSupplementaryDifferenceFamily_repeated_zmod_five`

**Literature-linked results**

- *theorem, close match* — Spectral duality identities, compression preservation of constant autocorrelation, and supplementary difference bridges. (79 declarations; Đoković & Kotsireas 2013; Wallis 1972; Cooper & Wallis 1972)

**Sources**: [Wallis, Wallis & Street 1972](https://doi.org/10.1007/bfb0069907), *Combinatorics: Room Squares, Sum-Free Sets, Hadamard Matrices*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Đoković & Kotsireas 2013](https://doi.org/10.1007/s10623-013-9862-z), *Compression of periodic complementary sequences and applications*; [Wallis 1972](https://doi.org/10.1007/bf01844498), *On supplementary difference sets*; [Cooper & Wallis 1972](https://doi.org/10.1017/s0004972700045019), *A construction for Hadamard arrays*


### Quaternary Legendre Pairs, Periodic Correlations, and the Gray Map

`PaperLib.Combinatorics.LegendrePair.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LegendrePair/Defs.lean) · 80 public theorems · 12 definitions · 978 lines

Flags: states conjecture(s)

This module develops sequence alphabets, reflection symmetry, periodic cross-correlations and autocorrelations, complementary and Legendre sequence pairs, amicable binary sets, Gaussian norm-sum obstructions, the Krone–Sarwate Gray map correspondence, computable `GaussianInt` and `ℤ` cast bridges, and the Kotsireas–Winterhof conjecture on even-length quaternary Legendre pairs:

1. **Sequence alphabets (`IsBinarySeq`, `IsTernarySeq`, `IsQuaternarySeq`)**: `{+1, -1}`, `{+1, 0, -1}`, and `{+1, i, -1, -i}` sequences, conjugation/unitary norms, phase scaling, and imaginary-entry characterizations (`im_ne_zero_iff`, `not_mem_one_neg_one_iff_im_ne_zero`).
2. **Symmetry and periodic correlations (`IsSymmetricSeq`, `periodicCrossCorr`, `periodicAutocorr`)**: shift negation $R_{a, b}(-u) = \overline{R_{b, a}(u)}$, zero-shift norms, bilinearity, symmetry $R_{w, x}(u) = R_{x, w}(u)$, total-sum factorization, and ring pushforwards.
3. **Pair predicates (`IsComplementaryPair`, `IsLegendrePair`, `IsAmicableSet`)**: length-agnostic `u.val ≠ 0` formulations on `Fin N`, unit-phase invariance, and symmetric amicability.
4. **Gaussian norm-sum obstructions (`normSq_sum_add_of_isLegendrePair`)**: $|\sum a_k|^2 + |\sum b_k|^2 = 2$, odd-length necessity for binary Legendre pairs, and row-sum normalizations.
5. **Gray map and Krone–Sarwate identity (`grayPairSeq`, `periodicAutocorr_grayPairSeq`, `isLegendrePair_grayPairSeq_iff`)**: bijection with binary pairs and Legendre pair criterion.
6. **Computable bridges, conjecture, and witnesses**: `IsGaussianQuaternarySeq`, `GaussianInt`/`ℤ` cast equivalences, `KotsireasWinterhofConjecture`, and length-$2$ existence/sharpness witnesses.

**Main declarations**

- `IsBinarySeq`, `IsTernarySeq`, `IsQuaternarySeq`, `IsBinarySeq.isTernarySeq`, `IsBinarySeq.isQuaternarySeq`, `IsBinarySeq.star_eq`, `IsTernarySeq.star_eq`, `IsBinarySeq.mul_self_eq_one`, `IsQuaternarySeq.mul_star_self`, `IsQuaternarySeq.mem_unitary`, `IsBinarySeq.const_mul`, `IsQuaternarySeq.const_mul`, `IsQuaternarySeq.not_mem_one_neg_one_iff_im_ne_zero`, `IsQuaternarySeq.im_ne_zero_iff`.
- `IsSymmetricSeq`, `isSymmetricSeq_iff_forall`, `isSymmetricSeq_iff_nat`, `periodicCrossCorr`, `periodicAutocorr`, `periodicCrossCorr_neg`, `periodicAutocorr_neg`, `periodicAutocorr_zero_of_isBinarySeq`, `periodicAutocorr_zero_of_isQuaternarySeq`, `periodicCrossCorr_const_mul_left`, `periodicCrossCorr_const_mul_right`, `periodicAutocorr_const_mul`, `periodicCrossCorr_eq_self_of_isSymmetricSeq`, `sum_periodicCrossCorr_eq_sum_mul_star_sum`, `periodicCrossCorr_comp_ringHom`.
- `IsComplementaryPair`, `IsLegendrePair`, `IsAmicableSet`, `IsLegendrePair.const_mul_left`, `IsLegendrePair.const_mul_right`, `isAmicableSet_of_isSymmetricSeq`, `isAmicableSet_self_right_of_isSymmetricSeq`.
- `normSq_sum_add_of_isLegendrePair`, `odd_of_isLegendrePair_of_isBinarySeq`, `exists_phase_sum_eq_of_isLegendrePair_even`, `exists_phase_sum_eq_one_of_isLegendrePair_odd`.
- `grayPairSeq`, `grayPairSeq_self`, `isQuaternarySeq_grayPairSeq`, `exists_grayPairSeq_eq_of_isQuaternarySeq`, `periodicAutocorr_grayPairSeq`, `isLegendrePair_grayPairSeq_iff`.
- `IsGaussianQuaternarySeq`, `isLegendrePair_comp_gaussianIntToComplex`, `isBinarySeq_comp_intCast`, `isComplementaryPair_comp_intCast`, `isAmicableSet_comp_intCast`.
- `KotsireasWinterhofConjecture`, `exists_isLegendrePair_two`, `not_exists_isLegendrePair_isBinarySeq_two`.

**Literature-linked results**

- *conjecture, exact match* — Open Kotsireas-Winterhof conjecture asserting the existence of quaternary Legendre pairs for every positive odd length. (1 declaration; Đoković & Kotsireas 2013; Tang & Ding 2010)
- *theorem, close match* — Autocorrelation identities, Gaussian norm obstructions, Krone-Sarwate Gray map correspondences, and small-length witnesses. (80 declarations; Đoković & Kotsireas 2013; Tang & Ding 2010; Schmidt 2009)

**Sources**: [Wallis, Wallis & Street 1972](https://doi.org/10.1007/bfb0069907), *Combinatorics: Room Squares, Sum-Free Sets, Hadamard Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Đoković & Kotsireas 2013](https://doi.org/10.1007/s10623-013-9862-z), *Compression of periodic complementary sequences and applications*; [Tang & Ding 2010](https://doi.org/10.1109/tit.2010.2081170), *New Classes of Balanced Quaternary and Almost Balanced Binary Sequences With Optimal Autocorrelation Value*; [Schmidt 2009](https://doi.org/10.1109/tit.2009.2032818), *Z4-Valued Quadratic Forms and Quaternary Sequence Families*


### Sequence Compression, Constant-PAF Predicate, and Cubic Cyclotomic Evaluation

`PaperLib.Combinatorics.LegendrePair.FinCompression` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LegendrePair/FinCompression.lean) · 53 public theorems · 5 definitions · 760 lines

This module develops sequence `m`-compression (`PeriodicSeq.compress` and `PeriodicSeq.compressOfEq`), the constant off-zero periodic autocorrelation predicate (`PeriodicSeq.IsConstPAF`), degree-`3` cyclotomic DFT/PSD evaluation at composite length `ℓ = 3 * m`, and upstream bridges to `ZMod.cyclicPeriodize` and `PaperLib.ZMod.psd`:

1. Compression invariance for first power sums (`p₁`), folded periodic autocorrelation (`paf`), compressed Legendre pairs (`paf a' s + paf b' s = -2 * m`), and decimated DFT/PSD (`dft a (m * s) = dft (compress a) s` and `psd a (m * s) = psd (compress a) s`).
2. Exact cubic cyclotomic DFT and PSD evaluation at length `ℓ = 3 * m` (`primitiveRoot 3`, `dft a m`, `psd a m = powerSumTwo 𝒜 - elemSymmTwo 𝒜`, `cubicPsdNat`), together with positive and negative length-`3` benchmarks.
3. Upstream bridges (`PeriodicSeq.compress_eq_cyclicPeriodize`, `PeriodicSeq.compressOfEq_eq_cyclicPeriodize`, and `PeriodicSeq.psd_eq_zmod_psd_cyclicPeriodize`) transporting finite-index sequence compression and decimated PSD to `ZMod.cyclicPeriodize` and `PaperLib.ZMod.psd` along `ZMod.finEquiv`.

**Main declarations**

- `PeriodicSeq.compress`, `PeriodicSeq.compressOfEq`, `PeriodicSeq.compress_def`, `PeriodicSeq.compress_apply`, `PeriodicSeq.compressOfEq_def`, `PeriodicSeq.compressOfEq_apply`, `PeriodicSeq.compressOfEq_rfl`, `PeriodicSeq.compressOfEq_eq_compress_cast`, `PeriodicSeq.compress_map`, `PeriodicSeq.compressOfEq_map`.
- `PeriodicSeq.IsConstPAF`, `PeriodicSeq.isConstPAF_def`, `PeriodicSeq.isConstPAF_iff`, `PeriodicSeq.isConstPAF_iff_le_half`, `PeriodicSeq.isConstPAF_iff_odd_le_half`, `PeriodicSeq.IsConstPAF.paf_of_not_dvd`.
- `PeriodicSeq.powerSumOne_compress`, `PeriodicSeq.powerSumOne_compressOfEq`, `PeriodicSeq.IsSignSeq.odd_compress`, `PeriodicSeq.IsSignSeq.odd_compressOfEq`, `PeriodicSeq.IsSignSeq.abs_compress_le`, `PeriodicSeq.IsSignSeq.abs_compressOfEq_le`, `PeriodicSeq.paf_compress_eq_sum`, `PeriodicSeq.paf_compressOfEq_eq_sum`, `PeriodicSeq.IsLegendrePair.odd_left_of_mul`, `PeriodicSeq.IsLegendrePair.odd_right_of_mul`, `PeriodicSeq.IsLegendrePair.pos_left_of_mul`, `PeriodicSeq.IsLegendrePair.pos_right_of_mul`, `PeriodicSeq.IsLegendrePair.odd_compressOfEq_left`, `PeriodicSeq.IsLegendrePair.odd_compressOfEq_right`, `PeriodicSeq.IsLegendrePair.powerSumOne_compressOfEq_sq_left`, `PeriodicSeq.IsLegendrePair.powerSumOne_compressOfEq_sq_right`, `PeriodicSeq.IsLegendrePair.powerSumOne_compressOfEq_eq_one_or_neg_one_left`, `PeriodicSeq.IsLegendrePair.powerSumOne_compressOfEq_eq_one_or_neg_one_right`, `PeriodicSeq.IsLegendrePair.paf_compressOfEq_add_eq_of_not_dvd`, `PeriodicSeq.IsLegendrePair.paf_compressOfEq_add_eq_of_lt`, `PeriodicSeq.IsLegendrePair.paf_compressOfEq_add_eq`, `PeriodicSeq.complexDft_mul_eq`, `PeriodicSeq.complexPsd_mul_eq`, `PeriodicSeq.dft_mul_eq_dft_compress`, `PeriodicSeq.psd_mul_eq_psd_compress`, `PeriodicSeq.dft_mul_eq_dft_compressOfEq`, `PeriodicSeq.psd_mul_eq_psd_compressOfEq`.
- `PeriodicSeq.primitiveRoot_three`, `PeriodicSeq.primitiveRoot_three_sq`, `PeriodicSeq.dft_eq_cubic_compress`, `PeriodicSeq.psd_eq_cubic_compress`, `PeriodicSeq.psd_eq_powerSumTwo_sub_elemSymmTwo_compress`, `PeriodicSeq.cubicPsdNat`, `PeriodicSeq.cubicPsdNat_def`, `PeriodicSeq.cast_cubicPsdNat_eq`, `PeriodicSeq.psd_div_three_eq_cubicPsdNat`, `PeriodicSeq.cubic_psd_fin_three_witness`, `PeriodicSeq.cubic_psd_all_ones_fin_three`.
- `PeriodicSeq.compress_eq_cyclicPeriodize`, `PeriodicSeq.compressOfEq_eq_cyclicPeriodize`, `PeriodicSeq.psd_eq_zmod_psd_cyclicPeriodize`.

**Literature-linked results**

- *theorem, close match* — Cubic cyclotomic DFT and PSD evaluation identities and preservation of constant periodic autocorrelation under compression. (53 declarations; Đoković & Kotsireas 2013; Kotsireas & Koutschan 2021; Leung & Schmidt 2011)

**Sources**: [Wallis, Wallis & Street 1972](https://doi.org/10.1007/bfb0069907), *Combinatorics: Room Squares, Sum-Free Sets, Hadamard Matrices*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Đoković & Kotsireas 2013](https://doi.org/10.1007/s10623-013-9862-z), *Compression of periodic complementary sequences and applications*; [Kotsireas & Koutschan 2021](https://doi.org/10.1002/jcd.21806), *Legendre pairs of lengths ℓ ≡ 0 (mod 3)*; [Leung & Schmidt 2011](https://doi.org/10.1007/s10623-011-9493-1), *New restrictions on possible orders of circulant Hadamard matrices*


### Periodic Autocorrelation, Dihedral/Multiplier Symmetries, and Legendre Pairs on `Fin ℓ`

`PaperLib.Combinatorics.LegendrePair.FinSeq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LegendrePair/FinSeq.lean) · 139 public theorems · 22 definitions · 1,119 lines

This module develops finite `Fin ℓ → R` periodic sequences, dihedral and `ZMod ℓ` multiplier symmetries, and Legendre pairs of odd length `ℓ`, bridged canonically to `Combinatorics.IsBinarySeq`, `Combinatorics.periodicAutocorr`, `Combinatorics.IsLegendrePair`, `PaperLib.ZMod.paf`, and `PaperLib.ZMod.IsLegendrePair`:

1. **Multipliers (`Finset.IsZModMultiplier`)**: closure under `1`, `*`, `⁻¹`, and complement.
2. **Autocorrelation & power sums (`PeriodicSeq.paf`, `powerSumOne`, `powerSumTwo`, `elemSymmTwo`)**: modular periodicity, reflection symmetry, Newton's identity, and ring homs.
3. **Dihedral symmetries (`PeriodicSeq.shift`, `shiftInt`, `reverse`)**: invariance of `paf`, `powerSumOne`, and `powerSumTwo`, plus inner products of shifted copies.
4. **Sign sequences, orbits, and Legendre pairs (`PeriodicSeq.IsSignSeq`, `seqOfZModSupport`, `orbitUnion`, `PeriodicSeq.IsLegendrePair`)**: automatic balance `p₁(a)^2 = 1`, symmetry closure, sum-one normalization, concrete witnesses, and upstream `Combinatorics`/`ZMod` bridges.

**Main declarations**

- `Finset.IsZModMultiplier`, `Finset.isZModMultiplier_iff_forall_mem`, `Finset.IsZModMultiplier.one`, `.mul`, `.inv`, `.compl`.
- `PeriodicSeq.cyclicAdd`, `PeriodicSeq.cyclicAddEquiv`, `PeriodicSeq.paf`, `PeriodicSeq.powerSumOne`, `PeriodicSeq.powerSumTwo`, `PeriodicSeq.elemSymmTwo`, `PeriodicSeq.paf_sub_self`, `PeriodicSeq.sum_paf_eq_powerSumOne_sq`, `PeriodicSeq.two_mul_elemSymmTwo_eq`, `PeriodicSeq.elemSymmTwo_eq_div`.
- `PeriodicSeq.shift`, `PeriodicSeq.shiftInt`, `PeriodicSeq.reverse`, `PeriodicSeq.paf_shift`, `PeriodicSeq.paf_shiftInt`, `PeriodicSeq.paf_reverse`, `PeriodicSeq.paf_neg`.
- `PeriodicSeq.IsSignSeq`, `PeriodicSeq.normalizeSumOne`, `PeriodicSeq.oneBasedZMod`, `PeriodicSeq.oneBasedZModEquiv`, `PeriodicSeq.supportPos`, `PeriodicSeq.supportNeg`, `PeriodicSeq.IsSeqMultiplier`, `PeriodicSeq.orbitUnion`, `PeriodicSeq.seqOfZModSupport`, `PeriodicSeq.isSeqMultiplier_seqOfZModSupport_orbitUnion`, `PeriodicSeq.IsSeqMultiplier.paf_*`.
- `PeriodicSeq.IsLegendrePair`, `PeriodicSeq.IsLegendrePair.paf_add_eq_of_lt`, `PeriodicSeq.IsLegendrePair.powerSumOne_sq_add_sq`, `PeriodicSeq.isLegendrePair_iff_abs_sum_eq_one`, `PeriodicSeq.IsLegendrePair.normalizeSumOne`, `PeriodicSeq.isSignSeq_iff_combinatorics`, `PeriodicSeq.periodicAutocorr_eq_paf`, `PeriodicSeq.isLegendrePair_iff_combinatorics`, `PeriodicSeq.paf_eq_zmod_paf`, `PeriodicSeq.isLegendrePair_iff_zmod`.

**Literature-linked results**

- *theorem, close match* — Invariance of periodic autocorrelation under dihedral and multiplier symmetries and canonical cyclic-group bridges. (139 declarations; Høholdt & Justesen 1983; Golomb 1992; Đoković & Kotsireas 2013)

**Sources**: [Wallis, Wallis & Street 1972](https://doi.org/10.1007/bfb0069907), *Combinatorics: Room Squares, Sum-Free Sets, Hadamard Matrices*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; [Høholdt & Justesen 1983](https://doi.org/10.1109/tit.1983.1056707), *Ternary sequences with perfect periodic autocorrelation (Corresp.)*; [Golomb 1992](https://doi.org/10.1109/7.144563), *Two-valued sequences with perfect periodic autocorrelation*; [Đoković & Kotsireas 2013](https://doi.org/10.1007/s10623-013-9862-z), *Compression of periodic complementary sequences and applications*


### Discrete Fourier Transform, Power Spectral Density, and Wiener--Khinchin

`PaperLib.Combinatorics.LegendrePair.FinSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LegendrePair/FinSpectral.lean) · 68 public theorems · 6 definitions · 921 lines

Flags: 1 formalization caveat

This module develops the discrete Fourier transform (`PeriodicSeq.complexDft`, `PeriodicSeq.dft`) and power spectral density (`PeriodicSeq.complexPsd`, `PeriodicSeq.psd`) of finite periodic sequences relative to the canonical primitive root of unity `PeriodicSeq.primitiveRoot ℓ`, together with the Wiener--Khinchin, Parseval, multiplier constancy, Fletcher--Gysin--Seberry spectral characterization, and upstream `ZMod` bridge theorems:

1. Basic spectral properties (nonnegativity, periodicity modulo `ℓ`, zero-frequency evaluation, conjugate reflection symmetry `s ↔ ℓ - s`, and invariance under shifts, reversals, and negation).
2. The Wiener--Khinchin theorem identifying `psd a s` with `dft (fun r ↦ paf a r.val) s` and with its real cosine expansion.
3. Parseval's identity and Fourier inversion recovering `paf a r` from `psd a s`.
4. Spectral constancy of `psd` on `ZMod ℓ` multiplier orbits.
5. The Fletcher--Gysin--Seberry characterization of Legendre pairs via `psd a s + psd b s = 2 * ℓ + 2` for `1 ≤ s ≤ (ℓ - 1) / 2` and the resulting PSD filtering exclusion bound.
6. Upstream bridges `PeriodicSeq.psd_eq_zmod_psd` and `PeriodicSeq.isLegendrePair_iff_zmod_psd` transporting `PeriodicSeq.psd` and `PeriodicSeq.IsLegendrePair` to `PaperLib.ZMod.psd` along `ZMod.finEquiv ℓ`.

**Main declarations**

- `PeriodicSeq.primitiveRoot`, `PeriodicSeq.primitiveRoot_def`, `PeriodicSeq.primitiveRoot_zero`, `PeriodicSeq.primitiveRoot_ne_zero`, `PeriodicSeq.primitiveRoot_eq_cos_add_sin_mul_I`, `PeriodicSeq.norm_primitiveRoot`, `PeriodicSeq.normSq_primitiveRoot`, `PeriodicSeq.star_primitiveRoot`, `PeriodicSeq.star_primitiveRoot_pow`, `PeriodicSeq.isPrimitiveRoot_primitiveRoot`, `PeriodicSeq.primitiveRoot_pow_self`, `PeriodicSeq.primitiveRoot_pow_eq_one_iff`, `PeriodicSeq.primitiveRoot_pow_mod`, `PeriodicSeq.primitiveRoot_pow_add_length`, `PeriodicSeq.primitiveRoot_pow_eq_of_modeq`, `PeriodicSeq.primitiveRoot_pow_inv_eq_sub`, `PeriodicSeq.sum_primitiveRoot_pow`, `PeriodicSeq.sum_filter_ne_zero_primitiveRoot_pow`.
- `PeriodicSeq.complexDft`, `PeriodicSeq.complexDft_def`, `PeriodicSeq.complexPsd`, `PeriodicSeq.complexPsd_def`, `PeriodicSeq.dft`, `PeriodicSeq.dft_def`, `PeriodicSeq.psd`, `PeriodicSeq.psd_def`, `PeriodicSeq.dft_eq_complexDft`, `PeriodicSeq.psd_eq_complexPsd`, `PeriodicSeq.complexPsd_eq_norm_sq`, `PeriodicSeq.psd_eq_norm_sq`, `PeriodicSeq.complexPsd_eq_re_sq_add_im_sq`, `PeriodicSeq.psd_eq_re_sq_add_im_sq`, `PeriodicSeq.dft_int_eq`, `PeriodicSeq.dft_real_eq`, `PeriodicSeq.dft_eq_dft_real`, `PeriodicSeq.psd_eq_psd_real`.
- `PeriodicSeq.complexPsd_nonneg`, `PeriodicSeq.psd_nonneg`, `PeriodicSeq.complexDft_mod`, `PeriodicSeq.complexPsd_mod`, `PeriodicSeq.complexDft_add_length`, `PeriodicSeq.complexPsd_add_length`, `PeriodicSeq.dft_mod`, `PeriodicSeq.psd_mod`, `PeriodicSeq.dft_add_length`, `PeriodicSeq.psd_add_length`, `PeriodicSeq.dft_eq_of_modeq`, `PeriodicSeq.psd_eq_of_modeq`, `PeriodicSeq.dft_zero`, `PeriodicSeq.psd_zero`, `PeriodicSeq.star_dft_sub_self`, `PeriodicSeq.psd_sub_self`, `PeriodicSeq.dft_shift`, `PeriodicSeq.psd_shift`, `PeriodicSeq.psd_shiftInt`, `PeriodicSeq.psd_reverse`, `PeriodicSeq.dft_neg`, `PeriodicSeq.psd_neg`.
- `PeriodicSeq.dft_paf_eq_psd`, `PeriodicSeq.psd_eq_sum_paf_mul_primitiveRoot`, `PeriodicSeq.psd_eq_sum_paf_mul_cos`.
- `PeriodicSeq.sum_psd_eq`, `PeriodicSeq.paf_eq_inv_length_mul_sum_psd`.
- `PeriodicSeq.IsSeqMultiplier.psd_val_mul`, `PeriodicSeq.IsSeqMultiplier.psd_inv_val_mul`.
- `PeriodicSeq.IsLegendrePair.psd_add_psd_eq_of_not_dvd`, `PeriodicSeq.IsLegendrePair.psd_add_psd_eq`, `PeriodicSeq.IsLegendrePair.psd_le_left`, `PeriodicSeq.IsLegendrePair.psd_le_right`, `PeriodicSeq.not_exists_isLegendrePair_of_lt_psd`, `PeriodicSeq.isLegendrePair_iff_psd_add_psd_eq`.
- `PeriodicSeq.psd_eq_zmod_psd`, `PeriodicSeq.isLegendrePair_iff_zmod_psd`.

**Literature-linked results**

- *theorem, close match* — Discrete Wiener-Khinchin theorem, Parseval identity, and spectral characterizations of constant autocorrelation. (68 declarations; Đoković & Kotsireas 2013; Wei-Wen Hu, Sen-Hung Wang & Chih-Peng Li 2012; Kotsireas & Koutschan 2021)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Wallis, Wallis & Street 1972](https://doi.org/10.1007/bfb0069907), *Combinatorics: Room Squares, Sum-Free Sets, Hadamard Matrices*; [Đoković & Kotsireas 2013](https://doi.org/10.1007/s10623-013-9862-z), *Compression of periodic complementary sequences and applications*; [Wei-Wen Hu, Sen-Hung Wang & Chih-Peng Li 2012](https://doi.org/10.1109/tsp.2012.2210550), *Gaussian Integer Sequences With Ideal Periodic Autocorrelation Functions*; [Kotsireas & Koutschan 2021](https://doi.org/10.1002/jcd.21806), *Legendre pairs of lengths ℓ ≡ 0 (mod 3)*


### Binary and Quaternary Hadamard Matrices, Turyn Doubling, and Kotsireas–Winterhof Construction

`PaperLib.Combinatorics.LegendrePair.Hadamard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LegendrePair/Hadamard.lean) · 43 public theorems · 8 definitions · 910 lines

Flags: states conjecture(s)

This module develops binary (`{+1, -1}`) and quaternary (`{+1, i, -1, -i}`) Hadamard matrices, their order obstructions, Turyn's quaternary-to-binary doubling and Kronecker constructions, the Kotsireas–Winterhof bordered circulant construction from quaternary Legendre pairs, and the resulting conditional implications from the Kotsireas–Winterhof conjecture to Turyn's quaternary Hadamard conjecture and Paley's Hadamard conjecture:

1. **Binary and quaternary Hadamard predicates (`Combinatorics.IsBinaryHadamard`, `Combinatorics.IsQuaternaryHadamard`)**: one-sided row-orthogonality criteria over characteristic-zero commutative `*`-rings and `ℂ`, integer/real specializations, integer lifting, reindexing, and the divisibility obstruction `Fintype.card n = 1 ∨ Fintype.card n = 2 ∨ 4 ∣ Fintype.card n`.
2. **Turyn's constructions (1970)**: quaternary-to-binary order doubling `M ↦ 2M` via real/imaginary block decomposition on `n ⊕ n` and `Fin (2 * M)`, the quaternary order parity obstruction `Fintype.card n = 1 ∨ Even (Fintype.card n)`, and Kronecker doubling `M ↦ 2^r * M` via the order-`2` Sylvester matrix.
3. **Kotsireas–Winterhof construction (`M ↦ 2M + 2`, 2024)**: bordered two-circulant construction producing a quaternary Hadamard matrix of order `2 * M + 2` from any quaternary Legendre pair of length `M` (handling `M = 0`, positive even `M`, and odd `M`).
4. **Hadamard conjectures and conditional implications (`Combinatorics.TurynHadamardConjecture`, `Combinatorics.PaleyHadamardConjecture`)**: `KotsireasWinterhofConjecture` implies `TurynHadamardConjecture`, which in turn implies `PaleyHadamardConjecture`, together with existence and sharpness witnesses at orders `2`, `3`, `4`, and `6` under standard Lean axioms.

**Main declarations**

- `Combinatorics.IsBinaryHadamard`, `Combinatorics.isBinaryHadamard_iff_mul_conjTranspose`, `Combinatorics.isBinaryHadamard_int_iff`, `Combinatorics.isBinaryHadamard_real_iff`, `Combinatorics.IsBinaryHadamard.map_intCast`, `Combinatorics.IsBinaryHadamard.exists_int_map_eq`, `Combinatorics.IsBinaryHadamard.reindex`, `Combinatorics.IsBinaryHadamard.card_eq_one_or_two_or_four_dvd`.
- `Combinatorics.IsQuaternaryHadamard`, `Combinatorics.isQuaternaryHadamard_iff_mul_conjTranspose`, `Combinatorics.IsBinaryHadamard.isQuaternaryHadamard`, `Combinatorics.IsQuaternaryHadamard.reindex`, `Combinatorics.IsQuaternaryHadamard.kronecker`, `Combinatorics.IsQuaternaryHadamard.exists_isBinaryHadamard_sum`, `Combinatorics.IsQuaternaryHadamard.exists_isBinaryHadamard_int_sum`, `Combinatorics.IsQuaternaryHadamard.card_eq_one_or_even`.
- `Combinatorics.exists_isBinaryHadamard_two_mul_of_isQuaternaryHadamard`, `Combinatorics.sylvesterTwo`, `Combinatorics.isBinaryHadamard_sylvesterTwo`, `Combinatorics.isQuaternaryHadamard_sylvesterTwo`, `Combinatorics.exists_isQuaternaryHadamard_two_mul`, `Combinatorics.exists_isQuaternaryHadamard_two_pow_mul`.
- `Combinatorics.exists_isQuaternaryHadamard_two_mul_add_two_of_isLegendrePair`.
- `Combinatorics.TurynHadamardConjecture`, `Combinatorics.PaleyHadamardConjecture`, `Combinatorics.paleyHadamardConjecture_iff_int`, `Combinatorics.TurynHadamardConjecture.paleyHadamardConjecture`, `Combinatorics.KotsireasWinterhofConjecture.turynHadamardConjecture`, `Combinatorics.KotsireasWinterhofConjecture.paleyHadamardConjecture`, `Combinatorics.KotsireasWinterhofConjecture.turyn_and_paley`.
- `Combinatorics.exists_isQuaternaryHadamard_two`, `Combinatorics.exists_isBinaryHadamard_four`, `Combinatorics.exists_isQuaternaryHadamard_six`, `Combinatorics.not_exists_isQuaternaryHadamard_three`, `Combinatorics.not_exists_isBinaryHadamard_six`.

**Literature-linked results**

- *conjecture, exact match* — Open Turyn quaternary Hadamard conjecture asserting that quaternary Hadamard matrices exist in every even order. (1 declaration; Turyn 1974; Butson 1962)
- *conjecture, exact match* — Classical Hadamard conjecture asserting that real Hadamard matrices exist at order one, order two, and every positive multiple of four. (1 declaration; Paley 1933; Turyn 1974)
- *theorem, close match* — Order divisibility obstructions, Turyn's doubling construction, Kotsireas-Winterhof construction, and conjecture implications. (43 declarations; Paley 1933; Turyn 1974; Butson 1962; Wallis 1973)

**Sources**: [Wallis, Wallis & Street 1972](https://doi.org/10.1007/bfb0069907), *Combinatorics: Room Squares, Sum-Free Sets, Hadamard Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Turyn 1974](https://doi.org/10.1016/0097-3165(74)90056-9), *Hadamard matrices, Baumert-Hall units, four-symbol sequences, pulse compression, and surface wave encodings*; [Butson 1962](https://doi.org/10.1090/s0002-9939-1962-0142557-0), *Generalized Hadamard Matrices*; [Paley 1933](https://doi.org/10.1002/sapm1933121311), *On Orthogonal Matrices*; [Wallis 1973](https://doi.org/10.1080/03081087308817024), *Complex Hadamard matrices*; [Leung & Schmidt 2011](https://doi.org/10.1007/s10623-011-9493-1), *New restrictions on possible orders of circulant Hadamard matrices*


### Quaternary Legendre Pairs, Normalization, Spectral Characterization, and the Gray Reduction

`PaperLib.Combinatorics.LegendrePair.Quaternary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LegendrePair/Quaternary.lean) · 95 public theorems · 13 definitions · 1,411 lines

Algebraic, Fourier-analytic, and combinatorial theory of quaternary Legendre pairs over `GaussianInt` (`ℤ[i]`) on finite cyclic groups `ZMod ℓ`:

1. **Fourth roots of unity, quaternary digits, norm-`2` associates, and the pointwise Gray map** (`GaussianInt.ofQuatDigit`, `GaussianInt.ofSignPair`, `GaussianInt.graySignPos`, `GaussianInt.graySignNeg`): characterization of `unitary GaussianInt` as `{1, i, -1, -i}`, coordinate-sum parity, complex `w ^ 4 = 1` bridge, associate reduction of norm-`2` elements to `1 + i`, `ZMod 4` digit bijection, and the pointwise Gray bijection on `{1, -1} × {1, -1}`.
2. **Quaternary Legendre pairs, equivalences, normalization, spectral characterization, and midpoint equation** (`ZMod.IsQuaternaryLegendrePair`, `ZMod.QLPEquiv`): complex bridge, equivalence invariance, zero-shift and sum-norm identities, Kotsireas–Winterhof even-length and odd-length normalizations, Wiener–Khinchin spectral characterization with zero-frequency sharpness, and the midpoint quadratic Diophantine equation on `ZMod (2 * m)`.
3. **Sequence Gray map, supplementary difference equivalence, and four-row compression** (`ZMod.ofSignPairSeq`, `ZMod.grayRowPos`, `ZMod.grayRowNeg`, `ZMod.qlpTwoA`, `ZMod.qlpTwoB`): Gray autocorrelation expansion, binary quadruple criterion with an asymmetric `ZMod 3` witness, symmetric four-row reduction, equivalence with reversible supplementary difference families, even/odd index Gray row sums, four-row divisor compression, and the length-`2` witness.

**Main declarations**

- `GaussianInt.mem_unitary_iff_norm_eq_one`, `GaussianInt.mem_unitary_iff`, `GaussianInt.toComplex_pow_four_eq_one_iff`, `Complex.pow_four_eq_one_iff_exists_gaussianInt`, `GaussianInt.norm_eq_two_iff`, `GaussianInt.exists_mul_eq_one_add_I_of_norm_eq_two`, `GaussianInt.ofQuatDigit`, `GaussianInt.surjective_ofQuatDigit`, `GaussianInt.ofSignPair`, `GaussianInt.graySignPos`, `GaussianInt.graySignNeg`
- `ZMod.IsQuaternaryLegendrePair`, `ZMod.exists_isQuaternaryLegendrePair_iff_complex`, `ZMod.QLPEquiv`, `ZMod.QLPEquiv.equivalence`, `ZMod.QLPEquiv.isQuaternaryLegendrePair_iff`, `ZMod.IsQuaternaryLegendrePair.norm_sum_add_norm_sum`, `ZMod.IsQuaternaryLegendrePair.exists_qlpEquiv_normalized_even`, `ZMod.IsQuaternaryLegendrePair.exists_qlpEquiv_normalized_odd`
- `ZMod.periodicAutocorr_add_eq_neg_two_iff_powerSpectralDensity`, `ZMod.exists_complex_psd_eq_without_paf_eq`, `ZMod.isQuaternaryLegendrePair_iff_powerSpectralDensity`, `ZMod.IsQuaternaryLegendrePair.midpoint_diophantine_eq`
- `ZMod.ofSignPairSeq`, `ZMod.grayRowPos`, `ZMod.grayRowNeg`, `ZMod.toComplex_periodicAutocorr_ofSignPairSeq`, `ZMod.isQuaternaryLegendrePair_ofSignPairSeq_iff`, `ZMod.exists_asymmetric_four_row_paf_not_qlp`, `ZMod.isQuaternaryLegendrePair_ofSignPairSeq_iff_of_even`, `ZMod.isQuaternaryLegendrePair_normalized_iff_isSupplementaryDifferenceFamily`, `ZMod.sum_periodicAutocorr_halfCompress_eq_neg_div`, `ZMod.sum_sq_halfCompress_eq`, `ZMod.qlpTwoA`, `ZMod.qlpTwoB`, `ZMod.isQuaternaryLegendrePair_two`

**Literature-linked results**

- *theorem, close match* — Spectral characterization and Gray-map reduction relating quaternary and binary Legendre pairs. (95 declarations; Wei-Wen Hu, Sen-Hung Wang & Chih-Peng Li 2012; Gibson & Jedwab 2010; Tang & Ding 2010)

**Sources**: [Wallis, Wallis & Street 1972](https://doi.org/10.1007/bfb0069907), *Combinatorics: Room Squares, Sum-Free Sets, Hadamard Matrices*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Wei-Wen Hu, Sen-Hung Wang & Chih-Peng Li 2012](https://doi.org/10.1109/tsp.2012.2210550), *Gaussian Integer Sequences With Ideal Periodic Autocorrelation Functions*; [Gibson & Jedwab 2010](https://doi.org/10.1007/s10623-010-9471-z), *Quaternary Golay sequence pairs I: even length*; [Tang & Ding 2010](https://doi.org/10.1109/tit.2010.2081170), *New Classes of Balanced Quaternary and Almost Balanced Binary Sequences With Optimal Autocorrelation Value*


### Two-Circulant-Core Hadamard Matrices from Legendre Pairs

`PaperLib.Combinatorics.LegendrePair.TwoCirculantHadamard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LegendrePair/TwoCirculantHadamard.lean) · 41 public theorems · 3 definitions · 664 lines

This module develops `PeriodicSeq` bridges for `Matrix.rowCirculant` (imported from `PaperLib.LinearAlgebra.Matrix.CirculantSpectral`) and the Fletcher--Gysin--Seberry bordered `(2 * ℓ + 2) × (2 * ℓ + 2)` two-circulant-core Hadamard matrix construction from any Legendre pair of length `ℓ`, together with canonical bridges to `Combinatorics.IsBinaryHadamard`.

**Main declarations**

- `PeriodicSeq.rowCirculant_apply_eq_shift`, `PeriodicSeq.reindex_transpose_rowCirculant_zmod`, `PeriodicSeq.reindex_rowCirculant_zmod`, `PeriodicSeq.sum_rowCirculant_row`, `PeriodicSeq.sum_rowCirculant_col`, `PeriodicSeq.rowCirculant_mulVec_one`, `PeriodicSeq.transpose_rowCirculant_mulVec_one`, `PeriodicSeq.one_vecMul_rowCirculant`, `PeriodicSeq.one_vecMul_transpose_rowCirculant`, `PeriodicSeq.rowCirculant_mul_transpose_apply`, `PeriodicSeq.transpose_rowCirculant_mul_apply`, `PeriodicSeq.IsLegendrePair.rowCirculant_mul_transpose_add`, `PeriodicSeq.IsLegendrePair.transpose_rowCirculant_mul_add`.
- `PeriodicSeq.twoCirculantBlock`, `PeriodicSeq.twoCirculantBlock_def`, `PeriodicSeq.twoCirculantBlock_apply₁₁`, `PeriodicSeq.twoCirculantBlock_apply₁₂`, `PeriodicSeq.twoCirculantBlock_apply₂₁`, `PeriodicSeq.twoCirculantBlock_apply₂₂`, `PeriodicSeq.finTwoAddTwoMulEquiv`, `PeriodicSeq.finTwoAddTwoMulEquiv_zero`, `PeriodicSeq.finTwoAddTwoMulEquiv_one`, `PeriodicSeq.finTwoAddTwoMulEquiv_two_add`, `PeriodicSeq.finTwoAddTwoMulEquiv_two_add_length_add`, `PeriodicSeq.finTwoAddTwoMulEquiv_symm_inl_inl`, `PeriodicSeq.finTwoAddTwoMulEquiv_symm_inl_inr`, `PeriodicSeq.finTwoAddTwoMulEquiv_symm_inr_inl`, `PeriodicSeq.finTwoAddTwoMulEquiv_symm_inr_inr`, `PeriodicSeq.twoCirculantHadamard`, `PeriodicSeq.twoCirculantHadamard_def`, `PeriodicSeq.twoCirculantHadamard_apply`.
- `PeriodicSeq.IsLegendrePair.twoCirculantHadamard_apply_eq_one_or_neg_one`, `PeriodicSeq.IsLegendrePair.twoCirculantHadamard_mul_transpose`, `PeriodicSeq.IsLegendrePair.transpose_mul_twoCirculantHadamard`, `PeriodicSeq.IsLegendrePair.isHadamard_twoCirculantBlock`, `PeriodicSeq.IsLegendrePair.isHadamard_twoCirculantHadamard`, `PeriodicSeq.IsLegendrePair.isBinaryHadamard_twoCirculantHadamard`, `PeriodicSeq.IsLegendrePair.isBinaryHadamard_twoCirculantHadamard_map`, `PeriodicSeq.IsLegendrePair.isHadamard_twoCirculantHadamard_map`, `PeriodicSeq.IsLegendrePair.exists_isHadamard`.
- `PeriodicSeq.isHadamard_twoCirculantHadamard_fin_one`, `PeriodicSeq.isHadamard_twoCirculantHadamard_fin_three`, `PeriodicSeq.not_isHadamard_twoCirculantHadamard_all_ones_fin_three`, `PeriodicSeq.not_isHadamard_twoCirculantHadamard_fin_five`.

**Literature-linked results**

- *theorem, close match* — Verification that the Fletcher-Gysin-Seberry two-circulant construction yields a binary Hadamard matrix. (41 declarations; Cooper & Wallis 1972; Đoković & Kotsireas 2013; Turner, Kotsireas, Bulutoglu & Geyer 2021; Kotsireas, Koutschan, Bulutoglu et al. 2023)

**Sources**: [Wallis, Wallis & Street 1972](https://doi.org/10.1007/bfb0069907), *Combinatorics: Room Squares, Sum-Free Sets, Hadamard Matrices*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Cooper & Wallis 1972](https://doi.org/10.1017/s0004972700045019), *A construction for Hadamard arrays*; [Đoković & Kotsireas 2013](https://doi.org/10.1007/s10623-013-9862-z), *Compression of periodic complementary sequences and applications*; [Turner, Kotsireas, Bulutoglu & Geyer 2021](https://doi.org/10.1007/s10623-021-00862-y), *A Legendre pair of length 77 using complementary binary matrices with fixed marginals*; [Kotsireas, Koutschan, Bulutoglu et al. 2023](https://doi.org/10.1515/spma-2023-0105), *Legendre pairs of lengths ℓ ≡ 0 (mod 5)*


