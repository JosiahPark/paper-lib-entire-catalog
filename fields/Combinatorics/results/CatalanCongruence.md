# Catalan Congruence

Area `PaperLib.Combinatorics.CatalanCongruence` of DeepMind's PaperLib: 2 modules, 55 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DyadicValuation` | 29 | Dyadic Valuations and Binary-Weight Congruences for Catalan Numbers |
| `ModThree` | 26 | Catalan Numbers Modulo 3 and Shifted Ternary Expansions |

### Dyadic Valuations and Binary-Weight Congruences for Catalan Numbers

`PaperLib.Combinatorics.CatalanCongruence.DyadicValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CatalanCongruence/DyadicValuation.lean) · 29 public theorems · 2 definitions · 400 lines

This module develops base-`b` digit occurrence counts `Nat.digitCount`, the exact binomial count of integers below `2 ^ t` of fixed binary Hamming weight, the supremum characterization of `padicValNat`, the dyadic odd-part parameter `Nat.dyadicOddHalfPred n = (ordCompl[2] (n + 1) - 1) / 2`, and the classical dyadic valuation and `2`-power congruence formulas for the Catalan numbers `catalan n` (Kummer, Alter–Kubota, and Liu–Yeh).

**Main declarations**

- `Nat.digitCount`, `Nat.digitCount_def`, `Nat.digitCount_zero`, `Nat.digitCount_mul_add`, `Nat.digitCount_mul_of_ne_zero`, `Nat.digitCount_two_one_eq_popcount`, `Nat.digitCount_two_one_eq_sum_digits`, `Nat.digitCount_eq_card_filter_fin`: base-`b` digit occurrence count and its identification at `(b, d) = (2, 1)` with `Nat.popcount` and binary digit sums.
- `Nat.card_filter_popcount_eq`: the number of integers `n < 2 ^ t` with `n.popcount = k` equals `t.choose k`.
- `Nat.padicValNat_eq_sSup`: supremum characterization `padicValNat p n = sSup {a | p ^ a ∣ n}` for prime `p` and `0 < n`.
- `Nat.dyadicOddHalfPred`, `Nat.dyadicOddHalfPred_def`, `Nat.dyadicOddHalfPred_eq_div_pow_padicValNat`, `Nat.dyadicOddHalfPred_zero`, `Nat.dyadicOddHalfPred_two_mul`, `Nat.dyadicOddHalfPred_two_mul_add_one`, `Nat.dyadicOddHalfPred_of_eq_two_pow_mul`, `Nat.two_pow_padicValNat_mul_two_mul_dyadicOddHalfPred_add_one`, `Nat.popcount_eq_popcount_dyadicOddHalfPred_add_padicValNat`, `Nat.popcount_dyadicOddHalfPred_eq_zero_iff`: the dyadic odd-part parameter `α(n)` with `n + 1 = 2 ^ v_2(n + 1) * (2 * α(n) + 1)` and binary Hamming-weight decomposition `n.popcount = (α(n)).popcount + v_2(n + 1)`.
- `Nat.factorization_centralBinom_two`, `Nat.padicValNat_two_catalan_add`, `Nat.padicValNat_two_catalan`, `Nat.padicValNat_two_catalan_eq_popcount_dyadicOddHalfPred`: dyadic valuation formulas for central binomial coefficients and Catalan numbers.
- `Nat.odd_catalan_iff`, `Nat.catalan_modEq_zero_two_pow_iff`, `Nat.catalan_modEq_two_pow_succ_iff`, `Nat.catalan_modEq_two_pow_pred_iff`: parity characterization (`catalan n` is odd iff `n = 2 ^ s - 1`) and exact modulo-`2 ^ k` congruence characterizations for Catalan numbers.
- `Nat.dyadicOddHalfPred_six`, `Nat.exists_odd_catalan_ne_zero`, `Nat.exists_even_catalan`: concrete evaluation and nontrivial parity witnesses.

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Alter & Kubota 1973](https://doi.org/10.1016/0097-3165(73)90072-1), *Prime and prime power divisibility of Catalan numbers*; [Davis & Webb 1990](https://doi.org/10.1016/s0195-6698(13)80122-9), *Lucas' Theorem for Prime Powers*; [Eu, Liu & Yeh 2007](https://doi.org/10.1016/j.ejc.2007.06.019), *Catalan and Motzkin numbers modulo 4 and 8*; [Hu & Sun 2001](https://doi.org/10.1090/s0002-9939-01-06234-7), *An extension of Lucas' theorem*


### Catalan Numbers Modulo 3 and Shifted Ternary Expansions

`PaperLib.Combinatorics.CatalanCongruence.ModThree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CatalanCongruence/ModThree.lean) · 26 public theorems · 3 definitions · 551 lines

This module develops the mod-3 arithmetic of central binomial coefficients and Catalan numbers, establishing the Deutsch--Sagan characterization of `catalan n` modulo `3` in terms of the base-`3` expansion of `n + 1`, together with exact prefix counts and logarithmic upper bounds for the set of natural numbers whose non-unit base-`3` digits lie in `{0, 1}`.

**Main declarations**

- `Nat.digits_tail`: dropping the least significant base-`b` digit corresponds to dividing by `b`.
- `Nat.IsShiftedTernaryZeroOne`: predicate stating that every base-`3` digit of `n` above the units place lies in `{0, 1}`, together with `Nat.shiftedTernaryZeroOneSet` and `Nat.shiftedTernaryOneCount`.
- `Nat.card_filter_range_three_pow_isShiftedTernaryZeroOne`, `Nat.card_filter_Iic_isShiftedTernaryZeroOne_le`, `Nat.card_filter_Icc_isShiftedTernaryZeroOne_le`: exact count `3 * 2 ^ k` below `3 ^ (k + 1)` and resulting `3 * 2 ^ Nat.log 3 N` upper bounds on `[0, N]` and `[1, N]`.
- `Nat.catalan_add_choose_succ`: the additive identity `catalan n + (2 * n).choose (n + 1) = (2 * n).choose n`.
- `Nat.centralBinom_cast_zmod_three`: Lucas characterization of `q.centralBinom` in `ZMod 3`.
- `Nat.catalan_cast_zmod_three_eq_centralBinom_div_three`: universal reduction `(catalan n : ZMod 3) = (((n + 1) / 3).centralBinom : ZMod 3)`.
- `Nat.catalan_cast_zmod_three_eq_ite`, `Nat.catalan_int_modEq_three_ite`, `Nat.three_dvd_catalan_iff`, `Nat.catalan_modEq_three_zero_iff`: full Deutsch--Sagan determination of `catalan n` modulo `3` and exact divisibility criterion `3 ∣ catalan n`.

**Sources**: [Koshy 2008](https://doi.org/10.1093/acprof:oso/9780195334548.001.0001), *Catalan Numbers with Applications*; [Deutsch & Sagan 2005](https://doi.org/10.1016/j.jnt.2005.06.005), *Congruences for Catalan and Motzkin numbers and related sequences*; [Alter & Kubota 1973](https://doi.org/10.1016/0097-3165(73)90072-1), *Prime and prime power divisibility of Catalan numbers*


