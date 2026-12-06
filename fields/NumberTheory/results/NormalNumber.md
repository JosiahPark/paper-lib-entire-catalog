# Normal Number

Area `PaperLib.NumberTheory.NormalNumber` of DeepMind's PaperLib: 7 modules, 305 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 64 | Simple Normality, Base-`r` Normality, Word Frequencies, and Rational Obstructions |
| `BorelWallChampernowne/BorelWallChampernowne` | 69 | Borel's Measure-One Normality Theorem, Pillai's Criterion, Wall's Theorem, and Champernowne |
| `Champernowne` | 19 | Pillai's Equivalence and Base-`b` Champernowne Constants |
| `ChampernowneSeq` | 63 | Base-$b$ Normality of Sequences and Champernowne's Sequence |
| `Cylinders` | 35 | Radix Block Grouping, Prefix Cylinders, and Lebesgue Cylinder Measures |
| `Disjunctive` | 29 | Base-`b` Disjunctive and Absolutely Disjunctive Real Numbers |
| `WallWeylChampernowneCope/WallBorelChampernowne` | 26 | Wall's Equidistribution Criterion, Piatetski-Shapiro, Borel's Theorem, and Champernowne |

### Simple Normality, Base-`r` Normality, Word Frequencies, and Rational Obstructions

`PaperLib.NumberTheory.NormalNumber.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NormalNumber/Basic.lean) · 64 public theorems · 5 definitions · 973 lines

This module builds on `PaperLib.NumberTheory.NormalNumber.Cylinders` to formalize asymptotic digit and finite-word occurrence frequencies in positional base-`r` expansions on `ℝ`:

1. **Digit and finite-word counts (`Real`)**: `Real.digitCount` counts post-radix occurrences of a digit `b : ℕ` among the first `N` greedy base-`r` digits of `Int.fract α`, and `Real.wordCount` counts occurrences of a length-`n` word `w : Fin n → Fin r` starting before horizon `N`, bridging directly to `Real.digits` whenever `[NeZero r]`.
2. **Normality predicates (`Real`)**: `Real.IsSimplyNormal`, `Real.IsNormalInBase`, and `Real.IsAbsolutelyNormal`.
3. **Structural invariance and bounded-shift reduction (`Real`)**: invariance of simple normality and base-`r` normality under integer translation, base-power scaling `α ↦ r ^ k * α`, negation, and absolute value, non-normality of terminating expansions and `r`-adic rationals, and bounded-shift characterization `0 ≤ m < n`.
4. **Word equidistribution (`Real`)**: `Real.IsNormalInBase.tendsto_wordCount_div` proves that normality in base `r > 1` implies asymptotic frequency `1 / r ^ n` for every word `w : Fin n → Fin r`.
5. **Rational obstruction and separation witnesses (`Real`, `Rat`)**: no rational number is normal in any base `r > 1`, while `1 / 3` is simply normal in base `2` yet fails simple normality in bases `4` and `10` (and hence is not normal in base `2`).

**Main declarations**

- `Real.digitCount`, `Real.wordCount`, `Real.digitCount_eq_card_digits`, `Real.wordCount_eq_card_digits`.
- `Real.IsSimplyNormal`, `Real.IsNormalInBase`, `Real.IsAbsolutelyNormal`.
- `Real.isSimplyNormal_add_intCast_iff`, `Real.isNormalInBase_add_intCast_iff`, `Real.isSimplyNormal_pow_mul_iff`, `Real.isNormalInBase_pow_mul_iff`, `Real.not_isSimplyNormal_of_isTerminatingDigits`, `Real.not_isSimplyNormal_intCast_div_pow`, `Real.isSimplyNormal_neg_iff`, `Real.isNormalInBase_neg_iff`, `Real.isSimplyNormal_abs_iff`, `Real.isNormalInBase_abs_iff`, `Real.isNormalInBase_iff_lt`.
- `Real.wordCount_eq_sum_digitCount`, `Real.IsNormalInBase.tendsto_wordCount_div`.
- `Real.not_isNormalInBase_of_rat`, `Rat.not_isNormalInBase`, `Rat.not_isAbsolutelyNormal`, `Real.isSimplyNormal_two_one_third`, `Real.not_isSimplyNormal_four_one_third`, `Real.not_isSimplyNormal_ten_one_third`, `Real.not_isNormalInBase_two_one_third`.

**Literature-linked results**

- *theorem, close match* — Proves integer-shift and b-power-scaling invariance of normality, non-normality of rationals, and the classic counterexample 1/3 (simply normal in base 2, not normal in base 2). (6 declarations; Borel 1909; Niven & Zuckerman 1951; Cassels 1959)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Harman 1998](https://doi.org/10.1093/oso/9780198500834.001.0001), *Metric Number Theory*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Borel 1909](https://doi.org/10.1007/bf03019651), *Les probabilités dénombrables et leurs applications arithmétiques*; [Niven & Zuckerman 1951](https://doi.org/10.2140/pjm.1951.1.103), *On the definition of normal numbers*; [Schmidt 1960](https://doi.org/10.2140/pjm.1960.10.661), *On normal numbers*; [Cassels 1959](https://doi.org/10.4064/cm-7-1-95-101), *On a problem of Steinhaus about normal numbers*


### Borel's Measure-One Normality Theorem, Pillai's Criterion, Wall's Theorem, and Champernowne

`PaperLib.NumberTheory.NormalNumber.BorelWallChampernowne.BorelWallChampernowne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NormalNumber/BorelWallChampernowne/BorelWallChampernowne.lean) · 69 public theorems · 5 definitions · 1,414 lines

Unconditional formalization under standard Lean axioms extending `Real.IsSimplyNormal`, `Real.IsNormalInBase`, `Real.wordCount`, `Real.IsEquidistributedModOne`, and `CircleMethod.stdExp`:

1. **Predicates & invariances**: `IsSimplyNormalBase`, `IsBorelNormalBase`, shift/scale/negation invariances, rational obstructions, and `isBorelAbsolutelyNormal_iff`.
2. **Fourth-moment bound & block bridge**: `sum_digitDeviation_pow_four_le`, `hoeffding_fourthMoment_bound`, and block-frequency normality bridge.
3. **Pillai's criterion**: `pillai_isBorelNormalBase_iff` and `isBorelNormalBase_iff_wordCount`.
4. **Borel's measure-one theorem**: `volume_Ico_digitCount_deviation_le`, `borel_almostEveryReal_normalAllBases`, and `borel_almostEveryReal_normalAllBases_univ`.
5. **Wall & Weyl**: `wallTheorem_normal_iff_bPowX_equidistributed` and `wallTheorem_normal_iff_weylSum_tendsto`.
6. **Champernowne & witnesses**: `champernowneConstant`, `champernowneConstant_isNormalBase`, `champernowneConstant_irrational`, prefix digits, and `1 / 3` separation witnesses.

**Main declarations**

- `PaperLib.NumberTheory.NormalMoreauKakutani.IsSimplyNormalBase`, `IsBorelNormalBase`
- `PaperLib.NumberTheory.NormalMoreauKakutani.pillai_isBorelNormalBase_iff`, `isBorelNormalBase_iff_wordCount`
- `PaperLib.NumberTheory.NormalMoreauKakutani.borel_almostEveryReal_normalAllBases`, `borel_almostEveryReal_normalAllBases_univ`
- `PaperLib.NumberTheory.NormalMoreauKakutani.wallTheorem_normal_iff_bPowX_equidistributed`, `wallTheorem_normal_iff_weylSum_tendsto`
- `PaperLib.NumberTheory.NormalMoreauKakutani.champernowneConstant`, `champernowneConstant_isNormalBase`

**Literature-linked results**

- *theorem, exact match* — Proves Pillai's characterization of Borel normality, Borel's theorem that Lebesgue-almost every real number is absolutely normal, and Wall's characterization via equidistribution of b^n x mod 1. (6 declarations; Borel 1909; Weyl 1916; Pillai 1940; Niven & Zuckerman 1951)

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Harman 1998](https://doi.org/10.1093/oso/9780198500834.001.0001), *Metric Number Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Borel 1909](https://doi.org/10.1007/bf03019651), *Les probabilités dénombrables et leurs applications arithmétiques*; [Champernowne 1933](https://doi.org/10.1112/jlms/s1-8.4.254), *The Construction of Decimals Normal in the Scale of Ten*; [Pillai 1940](https://doi.org/10.1007/bf03173913), *On normal numbers*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Niven & Zuckerman 1951](https://doi.org/10.2140/pjm.1951.1.103), *On the definition of normal numbers*; [Maxfield 1952](https://doi.org/10.2140/pjm.1952.2.23), *A short proof of Pillai’s theorem on normal numbers*


### Pillai's Equivalence and Base-`b` Champernowne Constants

`PaperLib.NumberTheory.NormalNumber.Champernowne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NormalNumber/Champernowne.lean) · 19 public theorems · 2 definitions · 810 lines

This module proves Pillai's word-frequency equivalence between Borel normality on `ℕ → Fin b` (`InfiniteWord.IsNormal`, `PaperLib.Nat.IsNormalWordSeq`) and real base-`b` normality (`Real.IsNormalInBase` applied to greedy fractional digits), and constructs Champernowne's real constant `PaperLib.Real.champernowneConst b hb` for every integer base `b ≥ 2` from the canonical digit stream `PaperLib.Nat.champernowneSeq b hb` (`PaperLib.NumberTheory.NormalNumber.ChampernowneSeq`), proving that `PaperLib.Real.champernowneConst b hb` is normal in base `b` and irrational.

**Main definitions**

- `PaperLib.Real.champernowneConst`: the base-`b` Champernowne real constant for `b ≥ 2`.

**Main results**

- `PaperLib.InfiniteWord.subwordCount_eq_wordOccurrenceCount_infPrefix`, `PaperLib.InfiniteWord.isNormal_iff_isNormalWordSeq`: equivalence of `InfiniteWord.IsNormal` and `PaperLib.Nat.IsNormalWordSeq` on `ℕ → Fin b`.
- `PaperLib.Real.IsNormalInBase.isNormal_digits_fract`, `PaperLib.Real.IsNormalInBase.isNormalWordSeq_digits_fract`, `PaperLib.Real.isNormalInBase_of_isNormalWordSeq`, `PaperLib.Real.isNormalInBase_iff_isNormalWordSeq`, `PaperLib.Real.isNormalInBase_iff_isNormal_digits_fract`: Pillai's characterization of `Real.IsNormalInBase` by finite-word asymptotic frequencies of `Real.digits (Int.fract α) b`.
- `PaperLib.Real.champernowneConst_def`, `PaperLib.Real.isProperDigits_champernowneSeq`, `PaperLib.Real.champernowneConst_pos`, `PaperLib.Real.champernowneConst_lt_one`, `PaperLib.Real.champernowneConst_mem_Ico`, `PaperLib.Real.digits_champernowneConst`, `PaperLib.Real.digits_fract_champernowneConst`: properness of `PaperLib.Nat.champernowneSeq`, `(0, 1)` bounds, and greedy digit recovery.
- `PaperLib.InfiniteWord.isNormal_champernowneSeq`, `PaperLib.Real.isNormalInBase_champernowneConst`, `PaperLib.Real.isNormalInBase_champernowneConst_ten`, `PaperLib.Real.irrational_champernowneConst`, `PaperLib.Real.champernowneSeq_ten_prefix_thirteen`: normality and irrationality of `PaperLib.Real.champernowneConst` for all `b ≥ 2` and concrete decimal prefix check.

**Literature-linked results**

- *theorem, exact match* — Proves Champernowne's theorem that the Champernowne constant is normal in every integer base b >= 2 (in particular base 10) and consequently irrational. (6 declarations; Champernowne 1933; Copeland & Erdős 1946; Davenport & Erdös 1952)

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Champernowne 1933](https://doi.org/10.1112/jlms/s1-8.4.254), *The Construction of Decimals Normal in the Scale of Ten*; [Copeland & Erdős 1946](https://doi.org/10.1090/s0002-9904-1946-08657-7), *Note on normal numbers*; [Davenport & Erdös 1952](https://doi.org/10.4153/cjm-1952-005-3), *Note on Normal Decimals*


### Base-$b$ Normality of Sequences and Champernowne's Sequence

`PaperLib.NumberTheory.NormalNumber.ChampernowneSeq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NormalNumber/ChampernowneSeq.lean) · 63 public theorems · 8 definitions · 1,384 lines

This module develops subword occurrence counts, base-$b$ normality for infinite digit sequences `ℕ → Fin b`, finite-shift and eventual-equality invariance, a lower-bound normality criterion, and the base-$b$ Champernowne sequence obtained by concatenating the canonical most-significant-digit-first base-$b$ representations of the positive integers $1, 2, 3, \dots$ (together with its $0$-prefixed variant), proving Champernowne's normality theorem unconditionally for every integer base $b \ge 2$.

**Main definitions**

- `PaperLib.Nat.subwordCount`: starting indices $i < N$ at which $w : \mathrm{Fin}\ n \to \alpha$ appears.
- `PaperLib.Nat.IsNormalWordSeq`: base-$b$ normality for infinite digit sequences `ℕ → Fin b`.
- `PaperLib.Nat.msbDigits`, `PaperLib.Nat.champernownePrefix`, `PaperLib.Nat.champernowneSeq`, `PaperLib.Nat.champernowneZeroSeq`: canonical MSB-first base-$b$ digits, finite prefixes, Champernowne's sequence, and its $0$-prefixed variant.
- `PaperLib.Nat.champBlockLen`, `PaperLib.Nat.champBlockStart`: block length and starting offset of $k$-digit blocks.

**Main results**

- `PaperLib.Nat.isNormalWordSeq_shift`, `PaperLib.Nat.isNormalWordSeq_of_eq_eventually`, `PaperLib.Nat.isNormalWordSeq_of_lower_bound`: finite-shift and eventual-equality invariance, and the lower-bound normality criterion.
- `PaperLib.Nat.isNormalWordSeq_champernowneSeq`, `PaperLib.Nat.isNormalWordSeq_champernowneZeroSeq`, `PaperLib.Nat.exists_ge_subword_champernowneSeq`, `PaperLib.Nat.exists_mem_subword_champernowneSeq`: Champernowne's theorem for every base $b \ge 2$, $0$-prefixed normality, and word occurrence.
- `PaperLib.Nat.isNormalWordSeq_champernowneSeq_two`, `PaperLib.Nat.isNormalWordSeq_champernowneSeq_ten`, `PaperLib.Nat.champernowneSeq_two_values`, `PaperLib.Nat.champernowneSeq_ten_values`, `PaperLib.Nat.not_isNormalWordSeq_const`, `PaperLib.Nat.not_isNormalWordSeq_zero`, `PaperLib.Nat.isNormalWordSeq_finOne`: concrete instances and base-$1$ sharpness.

**Literature-linked results**

- *theorem, close match* — Proves shift invariance, the lower-density sufficiency criterion, and word-normality of the base-b Champernowne sequences (specializing to bases 2 and 10). (6 declarations; Champernowne 1933; Besicovitch 1935; Davenport & Erdös 1952)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Champernowne 1933](https://doi.org/10.1112/jlms/s1-8.4.254), *The Construction of Decimals Normal in the Scale of Ten*; [Besicovitch 1935](https://doi.org/10.1007/bf01201350), *The asymptotic distribution of the numerals in the decimal representation of the squares of the natural numbers*; [Copeland & Erdős 1946](https://doi.org/10.1090/s0002-9904-1946-08657-7), *Note on normal numbers*; [Davenport & Erdös 1952](https://doi.org/10.4153/cjm-1952-005-3), *Note on Normal Decimals*


### Radix Block Grouping, Prefix Cylinders, and Lebesgue Cylinder Measures

`PaperLib.NumberTheory.NormalNumber.Cylinders` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NormalNumber/Cylinders.lean) · 35 public theorems · 5 definitions · 677 lines

This module develops the finite-block encoding, digit-grouping identities, and Lebesgue measure formulas for prefix cylinders in base-`r` positional expansions on `[0, 1)`:

1. **Big-endian block encoding (`Fin`)**: `Fin.radixBlockToNat` evaluates length-`k` digit tuples `w : Fin k → Fin r` in big-endian base-`r` order, yielding an explicit bijection `Fin.radixBlockEquiv r k : (Fin k → Fin r) ≃ Fin (r ^ k)` for `[NeZero r]`, together with the exact binomial cardinality formula `Fin.card_filter_count_eq` for length-`n` words with `p` occurrences of a digit `b`.
2. **Block grouping and shifted greedy digits (`Real`)**: `Real.blockDigits` groups base-`r` streams into base-`r ^ k` digits, preserving `Real.ofDigits` (`Real.ofDigits_blockDigits`) and `Real.IsProperDigits` (`Real.IsProperDigits.blockDigits`) and identifying the base-`r ^ k` greedy digits of `Int.fract ((r : ℝ) ^ m * α)` with shifted `k`-blocks of `digits (Int.fract α) r` (`Real.digits_fract_pow_mul`, `Real.digits_fract_pow_mul_pow`).
3. **Radix prefix cylinders and Lebesgue measures (`Real`)**: `Real.radixCylinder` isolates the `r`-adic half-open subinterval `[Fin.radixBlockToNat w / r ^ n, (Fin.radixBlockToNat w + 1) / r ^ n)` (`Real.radixCylinder_eq_Ico`), establishing Borel measurability, pairwise disjointness, partition of `[0, 1)`, cylinder measure `r⁻ⁿ`, and the exact binomial Lebesgue measure `Real.volume_Ico_digit_count_eq` of digit-count level sets.

**Main declarations**

- `Fin.radixBlockToNat`, `Fin.radixBlockToNat_lt`, `Fin.radixBlockToNat_injective`, `Fin.radixBlockEquiv`, `Fin.card_filter_count_eq`.
- `Real.blockDigits`, `Real.blockDigits_shift`, `Real.ofDigits_blockDigits`, `Real.IsProperDigits.blockDigits`, `Real.digits_fract_pow_mul`, `Real.digits_fract_pow_mul_pow`.
- `Real.radixCylinder`, `Real.radixCylinder_eq_Ico`, `Real.measurableSet_radixCylinder`, `Real.pairwiseDisjoint_radixCylinder`, `Real.iUnion_radixCylinder_eq_Ico`, `Real.volume_radixCylinder`, `Real.measurableSet_Ico_digit_count_eq`, `Real.volume_Ico_digit_count_eq`.

**Literature-linked results**

- *theorem, close match* — Proves that radix cylinders partition [0, 1) with Lebesgue measure b^(-k) and computes the exact binomial Lebesgue measure of digit-count level sets. (4 declarations; Borel 1909; Besicovitch 1935)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Harman 1998](https://doi.org/10.1093/oso/9780198500834.001.0001), *Metric Number Theory*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Borel 1909](https://doi.org/10.1007/bf03019651), *Les probabilités dénombrables et leurs applications arithmétiques*; [Besicovitch 1935](https://doi.org/10.1007/bf01201350), *The asymptotic distribution of the numerals in the decimal representation of the squares of the natural numbers*


### Base-`b` Disjunctive and Absolutely Disjunctive Real Numbers

`PaperLib.NumberTheory.NormalNumber.Disjunctive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NormalNumber/Disjunctive.lean) · 29 public theorems · 2 definitions · 518 lines

This module builds on `PaperLib.Combinatorics.Words.Bifix` and `PaperLib.NumberTheory.NormalNumber.Basic` to develop the theory of base-`b` disjunctive (also called rich or lexicon) real numbers and absolutely disjunctive real numbers, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Predicates and characterizations (`PaperLib.Real`)**: `PaperLib.Real.IsDisjunctiveInBase` asserts that `2 ≤ b` and every finite base-`b` word `w : Fin n → Fin b` occurs in the post-radix greedy base-`b` expansion of `Int.fract x`, with equivalent formulations via `Real.digits`, `List.IsFactorOfInf`, and positive `Real.wordCount`; `PaperLib.Real.IsDisjunctive` requires base-`b` disjunctiveness in every integer base `b ≥ 2`.
2. **Translation invariance and infinitely many disjoint occurrences**: integer translation invariance for both predicates, arbitrarily late occurrences (`PaperLib.Real.IsDisjunctiveInBase.exists_ge_occurrence`), and an infinite sequence of pairwise disjoint occurrences (`PaperLib.Real.IsDisjunctiveInBase.exists_disjoint_occurrences`) of every finite word.
3. **Normality implies disjunctiveness**: every base-`b` normal real number is base-`b` disjunctive (`PaperLib.Real.IsNormalInBase.isDisjunctiveInBase`), and every absolutely normal real number is disjunctive in all bases (`PaperLib.Real.IsAbsolutelyNormal.isDisjunctive`).
4. **Full Lebesgue measure**: using the exact binomial digit-count measure formula from `PaperLib.NumberTheory.NormalNumber.Cylinders` and base-power block grouping, Lebesgue almost every real number is disjunctive in any fixed base `b ≥ 2` and indeed disjunctive in every integer base `b ≥ 2` (`PaperLib.Real.ae_isDisjunctiveInBase`, `PaperLib.Real.ae_isDisjunctive`).
5. **Rational obstructions and non-vacuity**: no real number with an eventually periodic base-`b` expansion—in particular no rational number—is disjunctive in any base (`PaperLib.Real.not_isDisjunctiveInBase_of_isEventuallyPeriodicDigits`, `PaperLib.Real.not_isDisjunctiveInBase_of_rat`, `PaperLib.Real.not_isDisjunctive_of_rat`, `PaperLib.Real.not_isDisjunctive_zero`), whereas absolutely disjunctive real numbers exist (`PaperLib.Real.exists_isDisjunctive`).

**Main definitions**

- `PaperLib.Real.IsDisjunctiveInBase`: base-`b` disjunctiveness predicate for real numbers.
- `PaperLib.Real.IsDisjunctive`: absolute disjunctiveness predicate across all bases `b ≥ 2`.

**Main results**

- `PaperLib.Real.isDisjunctiveInBase_def`, `PaperLib.Real.isDisjunctiveInBase_iff`, `PaperLib.Real.IsDisjunctiveInBase.two_le`, `PaperLib.Real.not_isDisjunctiveInBase_of_lt_two`, `PaperLib.Real.isDisjunctiveInBase_iff_exists_wordCount_pos`, `PaperLib.Real.isDisjunctiveInBase_iff_digits`, `PaperLib.Real.isDisjunctiveInBase_iff_isFactorOfInf`, `PaperLib.Real.isDisjunctive_def`, `PaperLib.Real.isDisjunctive_iff`, `PaperLib.Real.IsDisjunctive.isDisjunctiveInBase`: characterizations and basic structural consequences of disjunctiveness.
- `PaperLib.Real.isDisjunctiveInBase_add_intCast_iff`, `PaperLib.Real.isDisjunctiveInBase_intCast_add_iff`, `PaperLib.Real.isDisjunctive_add_intCast_iff`, `PaperLib.Real.isDisjunctive_intCast_add_iff`, `PaperLib.Real.IsDisjunctiveInBase.exists_ge_occurrence`, `PaperLib.Real.IsDisjunctiveInBase.exists_disjoint_occurrences`: integer translation invariance, arbitrarily late occurrences, and pairwise disjoint occurrences.
- `PaperLib.Real.IsNormalInBase.isDisjunctiveInBase`, `PaperLib.Real.IsAbsolutelyNormal.isDisjunctive`: normality implies disjunctiveness.
- `PaperLib.Real.volume_Ico_forall_digits_ne_eq_zero`, `PaperLib.Real.volume_Ico_not_isDisjunctiveInBase_eq_zero`, `PaperLib.Real.volume_not_isDisjunctiveInBase_eq_zero`, `PaperLib.Real.ae_isDisjunctiveInBase`, `PaperLib.Real.volume_not_isDisjunctive_eq_zero`, `PaperLib.Real.ae_isDisjunctive`: zero-measure exceptional sets and full Lebesgue measure.
- `PaperLib.Real.not_isDisjunctiveInBase_of_isEventuallyPeriodicDigits`, `PaperLib.Real.not_isDisjunctiveInBase_of_rat`, `PaperLib.Real.not_isDisjunctive_of_rat`, `PaperLib.Real.not_isDisjunctive_zero`, `PaperLib.Real.exists_isDisjunctive`: eventual-periodicity and rational obstructions together with existence of absolutely disjunctive reals.

**Literature-linked results**

- *theorem, close match* — Proves that normal numbers are disjunctive, Lebesgue-almost every real number is absolutely disjunctive, and rational (eventually periodic) numbers fail disjunctivity. (7 declarations; Borel 1909; Champernowne 1933; Copeland & Erdős 1946)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Harman 1998](https://doi.org/10.1093/oso/9780198500834.001.0001), *Metric Number Theory*; [Borel 1909](https://doi.org/10.1007/bf03019651), *Les probabilités dénombrables et leurs applications arithmétiques*; [Champernowne 1933](https://doi.org/10.1112/jlms/s1-8.4.254), *The Construction of Decimals Normal in the Scale of Ten*; [Schmidt 1960](https://doi.org/10.2140/pjm.1960.10.661), *On normal numbers*; [Copeland & Erdős 1946](https://doi.org/10.1090/s0002-9904-1946-08657-7), *Note on normal numbers*


### Wall's Equidistribution Criterion, Piatetski-Shapiro, Borel's Theorem, and Champernowne

`PaperLib.NumberTheory.NormalNumber.WallWeylChampernowneCope.WallBorelChampernowne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NormalNumber/WallWeylChampernowneCope/WallBorelChampernowne.lean) · 26 public theorems · 2 definitions · 1,486 lines

This module develops five pillars of the metric and analytic theory of normal numbers under standard Lean axioms:

1. **Piatetski-Shapiro's normality criterion**: combinatorial Chebyshev variance proof of Piatetski-Shapiro's upper-density normality criterion (`PaperLib.Real.piatetskiShapiro_isNormalInBase`).
2. **Wall's theorem and Weyl's exponential-sum criterion**: equivalence between base-`b` normality of a real number `x` and equidistribution modulo one of the geometric orbit `n ↦ b ^ n * x` (`PaperLib.NumberTheory.KneserKubiliusChamper.wallTheorem_baseBNormal_iff_bPowX_equidist`), together with the integer and positive-natural Weyl exponential-sum characterizations (`PaperLib.Real.isNormalInBase_iff_tendsto_stdExp_int`, `PaperLib.Real.isNormalInBase_iff_tendsto_stdExp_nat`).
3. **Base-power invariance and full rational affine invariance**: base-power invariance `IsNormalInBase (b ^ r) x ↔ IsNormalInBase b x` (`PaperLib.Real.isNormalInBase_pow_iff`), multiplicatively dependent base equivalence (`PaperLib.Real.isNormalInBase_iff_of_pow_eq_pow`), rational translation invariance (`PaperLib.Real.isNormalInBase_add_ratCast_iff`), and full nonzero rational affine invariance (`PaperLib.Real.isNormalInBase_ratCast_mul_add_iff`, `PaperLib.Real.isAbsolutelyNormal_ratCast_mul_add_iff`).
4. **Émile Borel's normal number theorem**: elementary fourth-moment Borel–Cantelli proof that Lebesgue almost every real number is normal in every integer base `b > 1` (`PaperLib.Real.ae_isNormalInBase`, `PaperLib.NumberTheory.KneserKubiliusChamper.borelTheorem_aeReal_absolutelyNormalAllBases`), measure zero of the exceptional set (`PaperLib.Real.volume_not_isAbsolutelyNormal`), and existence in every nonempty open interval (`PaperLib.Real.exists_isAbsolutelyNormal`, `PaperLib.Real.exists_isAbsolutelyNormal_in_Ioo`).
5. **Champernowne's theorem and concrete witnesses**: base-`b` normality, geometric-orbit equidistribution, Weyl cancellation, and affine/power-base normality of `Real.ofDigits (PaperLib.Nat.champernowneSeq b hb)` (`PaperLib.NumberTheory.KneserKubiliusChamper.champernowneConstant_isNormalInBase_b`), internal binary Champernowne 15-bit prefix and block-frequency verification, and the negative equidistribution witness for `n ↦ 2 ^ n * (1 / 3)` (`PaperLib.Real.not_isEquidistributedModOne_pow_two_mul_one_third`).

**Main definitions**

- No new public definitions are introduced; all results are stated over upstream `Real.IsNormalInBase`, `Real.IsAbsolutelyNormal`, `Real.IsEquidistributedModOne`, `Real.ofDigits`, and `PaperLib.Nat.champernowneSeq`.

**Main results**

- `PaperLib.Real.piatetskiShapiro_isNormalInBase`: Piatetski-Shapiro's upper-density normality criterion.
- `PaperLib.NumberTheory.KneserKubiliusChamper.wallTheorem_baseBNormal_iff_bPowX_equidist`: Wall's equivalence between base-`b` normality of `x` and equidistribution mod 1 of `n ↦ b ^ n * x`.
- `PaperLib.Real.isNormalInBase_iff_tendsto_stdExp_int`, `PaperLib.Real.isNormalInBase_iff_tendsto_stdExp_nat`: Weyl exponential-sum criteria.
- `PaperLib.Real.isNormalInBase_pow_iff`, `PaperLib.Real.isNormalInBase_iff_of_pow_eq_pow`: base-power invariance and multiplicatively dependent base equivalence.
- `PaperLib.Real.isNormalInBase_add_ratCast_iff`, `PaperLib.Real.isNormalInBase_ratCast_mul_iff`, `PaperLib.Real.isNormalInBase_ratCast_mul_add_iff`, `PaperLib.Real.isAbsolutelyNormal_ratCast_mul_add_iff`: rational translation, scaling, and full rational affine invariance.
- `PaperLib.Real.ae_isNormalInBase`, `PaperLib.NumberTheory.KneserKubiliusChamper.borelTheorem_aeReal_absolutelyNormalAllBases`, `PaperLib.Real.volume_not_isAbsolutelyNormal`, `PaperLib.Real.exists_isAbsolutelyNormal_in_Ioo`, `PaperLib.Real.exists_isAbsolutelyNormal`: Borel's normal number theorem and density/existence.
- `PaperLib.NumberTheory.KneserKubiliusChamper.champernowneConstant_isNormalInBase_b`, `PaperLib.Real.champernowneConstant_pow_mul_isEquidistributedModOne`, `PaperLib.Real.champernowneConstant_tendsto_stdExp_int`, `PaperLib.Real.champernowneConstant_isNormalInBase_pow`, `PaperLib.Real.champernowneConstant_ratCast_mul_add_isNormalInBase`, `PaperLib.Real.not_isEquidistributedModOne_pow_two_mul_one_third`: Champernowne normality, consequences, and dyadic `1 / 3` non-equidistribution.

**Literature-linked results**

- *theorem, exact match* — Proves the Piatetski-Shapiro criterion, Wall's and Weyl's characterizations of normality, equivalence across multiplicatively dependent bases, rational affine invariance, Borel's theorem, and Champernowne normality. (8 declarations; Weyl 1916; Borel 1909; Champernowne 1933; Schmidt 1960)

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Harman 1998](https://doi.org/10.1093/oso/9780198500834.001.0001), *Metric Number Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Weyl 1916](https://doi.org/10.1007/bf01475864), *Über die Gleichverteilung von Zahlen mod. Eins*; [Borel 1909](https://doi.org/10.1007/bf03019651), *Les probabilités dénombrables et leurs applications arithmétiques*; [Champernowne 1933](https://doi.org/10.1112/jlms/s1-8.4.254), *The Construction of Decimals Normal in the Scale of Ten*; [Schmidt 1960](https://doi.org/10.2140/pjm.1960.10.661), *On normal numbers*; [Pillai 1939](https://doi.org/10.1007/bf03170534), *On normal numbers*


