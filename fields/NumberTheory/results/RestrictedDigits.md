# Restricted Digits

Area `PaperLib.NumberTheory.RestrictedDigits` of DeepMind's PaperLib: 8 modules, 220 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 29 | Base-`b` Digit Omission, Thin-Set Counting, and Congruence Obstructions |
| `DigitAlmostPrimes` | 18 | Unconditional Type I Equidistribution and Almost-Primes with Restricted Decimal Digits |
| `DigitFourierProduct` | 35 | Missing-Digit Discrete Fourier Product, Parseval Identities, and Minor-Arc Saving |
| `DigitHarmanSieve` | 57 | Coprime Decimal Blocks, Almost-Prime Sieving, and Harman Comparison Reduction |
| `DigitMarkovBound` | 29 | Missing-Digit Transfer Operator and Sub-Half Decimal $L^1$ Fourier Bound |
| `GallagherCongruence` | 31 | Mod-`q` Missing-Digit Fourier Discrepancy and 1D `L^1` Gallagher–Sobolev Inequality |
| `Maynard` | 8 | Maynard's Theorem on Primes with Restricted Decimal Digits |
| `TypeICongruence` | 13 | Maynard Proposition 4.1: Type I Congruence Equidistribution Beyond the Square-Root Barrier |

### Base-`b` Digit Omission, Thin-Set Counting, and Congruence Obstructions

`PaperLib.NumberTheory.RestrictedDigits.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RestrictedDigits/Basic.lean) · 29 public theorems · 1 definitions · 588 lines

This module develops the foundational arithmetic and combinatorics of natural numbers omitting a prescribed base-`b` digit under standard Lean axioms:

- **Base-`b` digit omission (`Nat.OmitsDigit`)**: canonical definition `d ∉ Nat.digits b n` without leading zeros, computable `DecidablePred` instance, trivial omission for `n = 0` and `b ≤ d`, recursive Euclidean characterization for `0 < n`, and uniform `b * q + r` characterizations for both `1 ≤ d` and `d = 0`;
- **Exact power-of-`b` counting**: bijective proofs that `#{0 ≤ n < b ^ k : OmitsDigit b d n}` equals `(b - 1) ^ k` when `1 ≤ d < b` (and `9 ^ k` in base `10`) and equals `∑ i ∈ Finset.range (k + 1), (b - 1) ^ i` when `d = 0`;
- **Thin-set power upper bound and decimal saving exponent**: global bound `#{0 ≤ n ≤ N : OmitsDigit b d n} ≤ (b - 1) * N ^ (Real.log (b - 1) / Real.log b)` for `2 ≤ b`, `1 ≤ d < b`, and `1 ≤ N`, together with the sharp two-sided enclosure `0.045 < 1 - Real.log 9 / Real.log 10 < 0.046`;
- **Base-`2` Mersenne characterization**: `OmitsDigit 2 1 n ↔ n = 0`, binary repunit characterization `OmitsDigit 2 0 n ↔ ∃ k, n = 2 ^ k - 1`, and prime specialization identifying primes omitting `0` in base `2` with Mersenne primes `2 ^ k - 1` (`2 ≤ k`);
- **Unconditional base cases and sharpness obstructions**: infinitude of primes omitting `d` when `2 ≤ b ≤ d`, infinitude of integers coprime to `10` omitting any decimal digit `d < 10`, and explicit finite prime sets under congruence or exhaustion obstructions (`b = 2, d = 1` gives `∅`; `b = 3, d = 1` forces `2 ∣ n` and gives `{2}`; omitting `{1, 3, 7, 9}` in base `10` gives `{2, 5}`).

**Main declarations**

- `Nat.OmitsDigit`, `Nat.omitsDigit_def`, `Nat.omitsDigit_iff`, `Nat.instDecidablePredOmitsDigit`, `Nat.omitsDigit_zero`, `Nat.omitsDigit_of_base_le`, `Nat.omitsDigit_iff_mod_and_div`, `Nat.omitsDigit_mul_add_iff`, `Nat.omitsDigit_zero_mul_add_iff`, `Nat.not_omitsDigit_zero_mul_of_pos`, `Nat.omitsDigit_of_lt`, `Nat.omitsDigit_ofDigits_iff`.
- `Nat.card_filter_omitsDigit_range_pow`, `Nat.card_filter_omitsDigit_ten_range_pow`, `Nat.card_filter_omitsDigit_zero_range_pow`.
- `Nat.card_filter_omitsDigit_Iic_le_rpow`, `Nat.card_filter_omitsDigit_ten_Iic_le_rpow`, `Nat.decimal_missing_digit_exponent_bounds`.
- `Nat.omitsDigit_two_one_iff`, `Nat.digits_two_pow_sub_one`, `Nat.omitsDigit_two_zero_iff_exists_pow_sub_one`, `Nat.prime_and_omitsDigit_two_zero_iff_mersenne`.
- `Nat.infinite_primes_omitsDigit_of_base_le`, `Nat.infinite_coprime_ten_omitsDigit`.
- `Nat.setOf_prime_omitsDigit_two_one_eq_empty`, `Nat.finite_primes_omitsDigit_two_one`, `Nat.dvd_two_of_omitsDigit_three_one`, `Nat.setOf_prime_omitsDigit_three_one_eq_singleton`, `Nat.finite_primes_omitsDigit_three_one`, `Nat.setOf_prime_omitsAllCoprimeDecimalDigits_eq`, `Nat.finite_primes_omitsAllCoprimeDecimalDigits`.

**Sources**: [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2019](https://doi.org/10.1007/s00222-019-00865-6), *Primes with restricted digits*; [Mauduit & Rivat 2010](https://doi.org/10.4007/annals.2010.171.1591), *Sur un problème de Gelfond : la somme des chiffres des nombres premiers*; [Bourgain 2012](https://doi.org/10.1007/s11856-012-0104-2), *Prescribing the binary digits of primes*


### Unconditional Type I Equidistribution and Almost-Primes with Restricted Decimal Digits

`PaperLib.NumberTheory.RestrictedDigits.DigitAlmostPrimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RestrictedDigits/DigitAlmostPrimes.lean) · 18 public theorems · 1 definitions · 280 lines

This module synthesizes the discrete Fourier product analysis, the sub-`9√10` decimal transfer operator bound (`digitTransferProfile 10 d t ≤ 28 < 9√10`), the one-dimensional `L^1` Gallagher–Sobolev Type I congruence estimates up to `⌊(10 ^ k) ^ (502 / 1000)⌋₊`, and the Rosser–Iwaniec / Harman coprime-block sieve to establish unconditionally (under standard Lean axioms `[propext, Classical.choice, Quot.sound]` alone, with zero custom axioms or megatheorems):

- **Maynard (2019), Proposition 4.1 (`Invent. Math.` 217, p. 139)**: unconditional Type I Bombieri–Vinogradov equidistribution of missing-digit integers across all moduli `1 ≤ q ≤ Q` with `q.Coprime 10` up to `Q = ⌊(10 ^ k) ^ (502 / 1000)⌋₊ > (10 ^ k) ^ (1 / 2)`, both with stretched-exponential `O(9 ^ k * exp (-c * √k))` and arbitrary `O_A(9 ^ k / k ^ A)` saving over the full coprime range and with `(10 ^ k) ^ (-η)` power saving over large-conductor moduli, covering both nonzero digits `1 ≤ d < 10` and strict `k`-digit zero-free integers (`d = 0`);
- **Unconditional infinitude of bounded-factor almost-primes omitting any decimal digit**: for every `d < 10` (and with a single uniform prime-factor bound `R₀ ≥ 1` simultaneously valid for all ten digits `0 ≤ d < 10`, including `d = 7` and `d = 0`), infinitely many integers `n ≥ 2` with `n.primeFactorsList.length ≤ R₀` omit `d` in base `10`;
- **Exact Harman Type II comparison reduction**: packaging the unconditional sub-`9√10` transfer bound, unconditional level-`0.502` core equidistribution, unconditional almost-prime infinitude, and the exact implication `HasMaynardTypeIIHarmanBalance d → {p | p.Prime ∧ d ∉ digits 10 p}` isolating Maynard's Type II geometry-of-numbers bilinear sieve as the sole remaining input for rational primes omitting `d`.

**Main declarations**

- `Nat.RestrictedDigits.AlmostPrimes.IsBoundedAlmostPrimeOmittingDigit`, `Nat.RestrictedDigits.AlmostPrimes.isBoundedAlmostPrimeOmittingDigit_iff`, `Nat.RestrictedDigits.AlmostPrimes.not_isBoundedAlmostPrimeOmittingDigit_zero`, `Nat.RestrictedDigits.AlmostPrimes.not_isBoundedAlmostPrimeOmittingDigit_one`.
- `Nat.RestrictedDigits.AlmostPrimes.singleDigitSum_eq_digitTrigFactor`, `Nat.RestrictedDigits.AlmostPrimes.gallagherSingleDigitSum_eq_digitTrigFactor`, `Nat.RestrictedDigits.AlmostPrimes.hasSubCriticalDecimalTransfer_twentyEight`.
- `Nat.RestrictedDigits.AlmostPrimes.omitsDigitModError_bombieri_vinogradov_unconditional`, `Nat.RestrictedDigits.AlmostPrimes.strictZeroFreeModError_bombieri_vinogradov_unconditional`, `Nat.RestrictedDigits.AlmostPrimes.omitsDigitModError_log_pow_unconditional`, `Nat.RestrictedDigits.AlmostPrimes.strictZeroFreeModError_log_pow_unconditional`, `Nat.RestrictedDigits.AlmostPrimes.omitsDigitModError_large_conductor_unconditional`, `Nat.RestrictedDigits.AlmostPrimes.strictZeroFreeModError_large_conductor_unconditional`.
- `Nat.RestrictedDigits.AlmostPrimes.hasCoprimeCoreEquidistribution_maynardTypeI`, `Nat.RestrictedDigits.AlmostPrimes.infinite_almostPrimes_omitsDigit_ten`, `Nat.RestrictedDigits.AlmostPrimes.exists_uniform_almostPrime_rank_omitsDigit_ten`, `Nat.RestrictedDigits.AlmostPrimes.infinite_almostPrimes_omitsDigit_seven`, `Nat.RestrictedDigits.AlmostPrimes.infinite_almostPrimes_omitsDigit_zero`, `Nat.RestrictedDigits.AlmostPrimes.maynard_typeI_and_harman_reduction`.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2019](https://doi.org/10.1007/s00222-019-00865-6), *Primes with restricted digits*; [Bourgain 2012](https://doi.org/10.1007/s11856-012-0104-2), *Prescribing the binary digits of primes*; [Bourgain 2014](https://doi.org/10.1007/s11856-014-1129-5), *Prescribing the binary digits of primes, II*


### Missing-Digit Discrete Fourier Product, Parseval Identities, and Minor-Arc Saving

`PaperLib.NumberTheory.RestrictedDigits.DigitFourierProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RestrictedDigits/DigitFourierProduct.lean) · 35 public theorems · 4 definitions · 940 lines

This module develops the discrete Fourier analysis of base-`b` and base-`10` restricted-digit sets following J. Maynard, *Primes with restricted digits*, Invent. Math. **217** (2019), 127–218 (§4.1 and §9.1), under standard Lean axioms (`[propext, Classical.choice, Quot.sound]`):

- **Single-digit and multi-digit missing-digit exponential sums**: `digitTrigFactor`, `omitsDigitExpSum`, `strictZeroFreeFinset`, and `strictZeroFreeExpSum`, together with `@[scoped simp]` zero-frequency evaluations, unit periodicity, continuity, cardinality and subset properties of `strictZeroFreeFinset`, and sharp triangle bounds;
- **Exact `k`-fold product factorization**: `omitsDigitExpSum_eq_prod` (and decimal `omitsDigitExpSum_ten_eq_prod`) for nonzero digits `1 ≤ d` on `Finset.range (b ^ k)`, `strictZeroFreeExpSum_eq_prod` for `d = 0` on strict `k`-digit integers `strictZeroFreeFinset b k` (`1 ≤ k`), and the hypothesis-sharpness witness `omitsDigitExpSum_three_zero_two_zero_ne_pow` (`7 ≠ 4` at `b = 3, d = 0, k = 2, t = 0`);
- **Orthogonality, shifted & modular Parseval identities, and discrete Fourier inversion**: `sum_range_stdExp_div_eq`, shifted `1`-step Parseval `sum_range_norm_sq_digitTrigFactor_shift`, full `b ^ k`-point Parseval identities `sum_range_norm_sq_omitsDigitExpSum` and `sum_range_norm_sq_strictZeroFreeExpSum`, and discrete Fourier inversion modulo `b ^ k` in both exponential-sum and factored-product forms (`fourierInversion_omitsDigitExpSum`, `fourierInversion_prod_digitTrigFactor`, `fourierInversion_strictZeroFreeExpSum`, `fourierInversion_prod_digitTrigFactor_zero`);
- **Digit-reversal symmetry and base-`10` adjacent-digit minor-arc saving**: frequency-reflection norm invariance `norm_digitTrigFactor_neg`, phase-conjugated digit-reversal identity `digitTrigFactor_reflect` and norm symmetry `norm_digitTrigFactor_reflect`, consecutive-phase cosine identity `norm_one_add_stdExp`, the base-`10` bound `norm_digitTrigFactor_ten_le` (`≤ 7 + 2 * |cos (π * t)|`), strict saving `< 9` away from integers `norm_digitTrigFactor_ten_lt_nine`, and concrete `b = 10, d = 7` witnesses `digitTrigFactor_ten_seven_eval`.

**Main declarations**

- `Nat.RestrictedDigits.FourierProduct.digitTrigFactor`, `Nat.RestrictedDigits.FourierProduct.digitTrigFactor_def`, `Nat.RestrictedDigits.FourierProduct.omitsDigitExpSum`, `Nat.RestrictedDigits.FourierProduct.omitsDigitExpSum_def`, `Nat.RestrictedDigits.FourierProduct.strictZeroFreeFinset`, `Nat.RestrictedDigits.FourierProduct.strictZeroFreeFinset_def`, `Nat.RestrictedDigits.FourierProduct.strictZeroFreeExpSum`, `Nat.RestrictedDigits.FourierProduct.strictZeroFreeExpSum_def`.
- `Nat.RestrictedDigits.FourierProduct.digitTrigFactor_zero`, `Nat.RestrictedDigits.FourierProduct.omitsDigitExpSum_zero_right`, `Nat.RestrictedDigits.FourierProduct.strictZeroFreeFinset_subset_filter_range`, `Nat.RestrictedDigits.FourierProduct.card_strictZeroFreeFinset`, `Nat.RestrictedDigits.FourierProduct.strictZeroFreeExpSum_zero_right`, `Nat.RestrictedDigits.FourierProduct.digitTrigFactor_add_one`, `Nat.RestrictedDigits.FourierProduct.omitsDigitExpSum_add_one`, `Nat.RestrictedDigits.FourierProduct.strictZeroFreeExpSum_add_one`, `Nat.RestrictedDigits.FourierProduct.continuous_digitTrigFactor`, `Nat.RestrictedDigits.FourierProduct.continuous_omitsDigitExpSum`, `Nat.RestrictedDigits.FourierProduct.norm_digitTrigFactor_le`, `Nat.RestrictedDigits.FourierProduct.norm_omitsDigitExpSum_le`.
- `Nat.RestrictedDigits.FourierProduct.omitsDigitExpSum_eq_prod`, `Nat.RestrictedDigits.FourierProduct.omitsDigitExpSum_ten_eq_prod`, `Nat.RestrictedDigits.FourierProduct.strictZeroFreeExpSum_eq_prod`, `Nat.RestrictedDigits.FourierProduct.omitsDigitExpSum_three_zero_two_zero_ne_pow`.
- `Nat.RestrictedDigits.FourierProduct.sum_range_stdExp_div_eq`, `Nat.RestrictedDigits.FourierProduct.sum_range_norm_sq_digitTrigFactor_shift`, `Nat.RestrictedDigits.FourierProduct.sum_range_norm_sq_omitsDigitExpSum`, `Nat.RestrictedDigits.FourierProduct.sum_range_norm_sq_strictZeroFreeExpSum`, `Nat.RestrictedDigits.FourierProduct.fourierInversion_omitsDigitExpSum`, `Nat.RestrictedDigits.FourierProduct.fourierInversion_prod_digitTrigFactor`, `Nat.RestrictedDigits.FourierProduct.fourierInversion_strictZeroFreeExpSum`, `Nat.RestrictedDigits.FourierProduct.fourierInversion_prod_digitTrigFactor_zero`.
- `Nat.RestrictedDigits.FourierProduct.norm_digitTrigFactor_neg`, `Nat.RestrictedDigits.FourierProduct.digitTrigFactor_reflect`, `Nat.RestrictedDigits.FourierProduct.norm_digitTrigFactor_reflect`, `Nat.RestrictedDigits.FourierProduct.norm_one_add_stdExp`, `Nat.RestrictedDigits.FourierProduct.norm_digitTrigFactor_ten_le`, `Nat.RestrictedDigits.FourierProduct.norm_digitTrigFactor_ten_lt_nine`, `Nat.RestrictedDigits.FourierProduct.digitTrigFactor_ten_seven_witness`.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Maynard 2019](https://doi.org/10.1007/s00222-019-00865-6), *Primes with restricted digits*; [Mauduit & Rivat 2010](https://doi.org/10.4007/annals.2010.171.1591), *Sur un problème de Gelfond : la somme des chiffres des nombres premiers*; [Bourgain 2012](https://doi.org/10.1007/s11856-012-0104-2), *Prescribing the binary digits of primes*


### Coprime Decimal Blocks, Almost-Prime Sieving, and Harman Comparison Reduction

`PaperLib.NumberTheory.RestrictedDigits.DigitHarmanSieve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RestrictedDigits/DigitHarmanSieve.lean) · 57 public theorems · 11 definitions · 1,453 lines

Flags: 2 formalization caveats

This module develops the coprime-units decimal block decomposition, Type I beta-sieve almost-prime extraction, and Harman's comparison sieve reduction for primes omitting a decimal digit:

- **Coprime-units decimal blocks**: `coprimeUnitsDigits d`, `restrictedCoreFinset d k`, and `restrictedCoprimeBlock d k` (`d < 10`, `1 ≤ k`), with cardinality, coprimality, digit omission, non-coprime modulus vanishing, and factor-`4` progression error transfer.
- **Type I almost-prime extraction**: prime-factor bounds from `Nat.primorialLt z`, sieve dimension and Mertens bounds for `coprimeTenLocalDensity`, and infinitude of almost-primes omitting `d < 10` under `HasCoprimeCoreEquidistribution` (including `θ = 502 / 1000`).
- **Reference block and Harman reduction**: `referenceCoprimeBlock d k`, its unconditional `≫ 10 ^ k / k` prime count, Buchstab decompositions, and `infinite_primes_omitsDigit_ten_of_harmanBalance`.

**Public declarations** (extracted from source; the module docstring lists none)

`coprimeUnitsDigits`, `mem_coprimeUnitsDigits`, `three_le_card_coprimeUnitsDigits`, `card_coprimeUnitsDigits_le_four`, `one_le_of_mem_coprimeUnitsDigits`, `lt_ten_of_mem_coprimeUnitsDigits`, `ne_of_mem_coprimeUnitsDigits`, `coprime_ten_of_mem_coprimeUnitsDigits`, `restrictedCoreFinset`, `lt_ten_pow_of_mem_restrictedCoreFinset`, `omitsDigit_of_mem_restrictedCoreFinset`, `card_restrictedCoreFinset`, `restrictedCoprimeBlock`, `injOn_decimalAppend`, `card_restrictedCoprimeBlock_eq_mul`, `card_restrictedCoprimeBlock`, `three_mul_nine_pow_le_card_restrictedCoprimeBlock`, `card_restrictedCoprimeBlock_le_four_mul_nine_pow`, `one_le_of_mem_restrictedCoprimeBlock`, `lt_ten_pow_succ_of_mem_restrictedCoprimeBlock`, `coprime_ten_of_mem_restrictedCoprimeBlock`, `omitsDigit_of_mem_restrictedCoprimeBlock`, `notMem_digits_of_mem_restrictedCoprimeBlock`, `filter_dvd_restrictedCoprimeBlock_eq_empty`, `card_filter_dvd_two_restrictedCoprimeBlock`, `card_filter_dvd_five_restrictedCoprimeBlock`, `card_filter_dvd_restrictedCoprimeBlock_eq_sum`, `exists_mod_iff_of_coprime_ten`, `abs_card_filter_dvd_restrictedCoprimeBlock_sub_le`, `length_primeFactorsList_le_of_coprime_primorialLt`, `length_primeFactorsList_le_of_mem_restrictedCoprimeBlock`, `length_primeFactorsList_le_three_of_mem_coprimeBlock`, `prime_of_mem_restrictedCoprimeBlock_of_sqrt_le`, `coprimeTenSieveNu`, `coprimeTenLocalDensity`, `coprimeTenSieveNu_one`, `coprimeTenLocalDensity_of_not_coprime`, `coprimeTenLocalDensity_of_coprime`, `isMultiplicativeOnDivisors_coprimeTenLocalDensity`, `exists_isKoukoulopoulosSieveDensity_coprimeTenSieveNu` …

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Maynard 2019](https://doi.org/10.1007/s00222-019-00865-6), *Primes with restricted digits*; [Gallagher 1967](https://doi.org/10.1112/s0025579300007968), *The large sieve*; [Bourgain 2014](https://doi.org/10.1007/s11856-014-1129-5), *Prescribing the binary digits of primes, II*


### Missing-Digit Transfer Operator and Sub-Half Decimal $L^1$ Fourier Bound

`PaperLib.NumberTheory.RestrictedDigits.DigitMarkovBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RestrictedDigits/DigitMarkovBound.lean) · 29 public theorems · 16 definitions · 1,432 lines

Formalizes the missing-digit transfer operator, shifted $L^1$ iteration, continuous $L^1$ and derivative $L^1$ Fourier bounds, and $\sup_t (\mathcal{T}_{10,d}\mathbf{1})(t) \le 28 < 9\sqrt{10}$ from J. Maynard, *Primes with restricted digits*, Invent. Math. 217 (2019), 127–218 (§§9–10).

**Main declarations**

- `Nat.RestrictedDigits.MarkovBound.singleDigitSum`, `digitProductTrig`, `sum_filter_omitsDigit_stdExp_eq_digitProductTrig`, `sum_filter_omitsDigit_zero_stdExp_eq_sum_digitProductTrig`.
- `Nat.RestrictedDigits.MarkovBound.digitTransferOp`, `digitTransferProfile`, `sum_range_norm_sq_singleDigitSum_shift`, `sum_range_pow_norm_digitProductTrig_shift`, `integral_norm_digitProductTrig_le`, `integral_norm_deriv_digitProductTrig_le`.
- `Nat.RestrictedDigits.MarkovBound.digitTransferProfile_ten_le_twentyEight`, `twentyEight_lt_nine_mul_sqrt_ten`, `decimal_l1_fourier_exponent_lt`, `half_lt_maynard_typeI_exponent`, `integral_norm_digitProductTrig_ten_le`, `nine_le_digitTransferProfile_ten`.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Maynard 2019](https://doi.org/10.1007/s00222-019-00865-6), *Primes with restricted digits*; [Bourgain 2012](https://doi.org/10.1007/s11856-012-0104-2), *Prescribing the binary digits of primes*; [Bourgain 2014](https://doi.org/10.1007/s11856-014-1129-5), *Prescribing the binary digits of primes, II*


### Mod-`q` Missing-Digit Fourier Discrepancy and 1D `L^1` Gallagher–Sobolev Inequality

`PaperLib.NumberTheory.RestrictedDigits.GallagherCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RestrictedDigits/GallagherCongruence.lean) · 31 public theorems · 6 definitions · 1,100 lines

Flags: 2 formalization caveats

This module establishes the foundational congruence-to-Fourier reduction, the one-dimensional `L^1` Gallagher–Sobolev inequality on well-spaced Farey fractions, and the pointwise minor-arc exponential saving for small coprime moduli underlying Sub-Pillar 3 of J. Maynard (2019), §5, Proposition 4.1.

**Main Definitions and Results**

- **Missing-Digit Congruence Counts and Exact Mod-`q` Fourier Discrepancy**:
- `omitsDigitModFinset`, `strictZeroFreeModFinset`, `omitsDigitModError`, `strictZeroFreeModError`, `singleDigitSum`, `digitFourierProd`.
- `omitsDigitModError_le_fourier_sum`, `strictZeroFreeModError_le_fourier_sum`: exact mod-`q` Fourier discrepancy upper bounds via finite character orthogonality and digit factorization.
- `not_coprime_ten_modError_obstruction`, `strictZeroFree_not_coprime_ten_obstruction`: sharpness of the coprimality hypothesis `q.Coprime 10` at `q = 10`.
- **1D `L^1` Gallagher–Sobolev Inequality on Well-Spaced Farey Points**:
- `l1_gallagher_sobolev`, `l1_gallagher_farey_dyadic`.
- **Small Coprime Modulus Pointwise Exponential Saving**:
- `exists_pow_ten_mul_div_distInt_ge`, `seven_add_two_mul_cos_pi_div_twenty_lt`, `norm_singleDigitSum_ten_le_cos`, `norm_digitFourierProd_ten_le_geom`, `norm_digitFourierProd_ten_le_of_le`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Gallagher 1967](https://doi.org/10.1112/s0025579300007968), *The large sieve*; [Maynard 2019](https://doi.org/10.1007/s00222-019-00865-6), *Primes with restricted digits*


### Maynard's Theorem on Primes with Restricted Decimal Digits

`PaperLib.NumberTheory.RestrictedDigits.Maynard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RestrictedDigits/Maynard.lean) · 8 public theorems · 0 definitions · 118 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module states Maynard's restricted decimal digits theorem (`Nat.maynard_infinite_primes_omitting_decimal_digit`; J. Maynard, *Primes with restricted digits*, Invent. Math. 217 (2019), no. 1, 127–218, Theorem 1.1) as a canonical `PaperLib` `megatheorem` on `Nat.Prime` and `Nat.digits`, and derives its `@[megatheorem_corollary]` consequences:

- **Unrestricted-digit infinitude (`Nat.infinite_primes_omitsDigit_ten`, `Nat.infinite_primes_notMem_digits_ten`)**: combining Maynard's theorem for `d < 10` with the trivial-digit theorem `Nat.infinite_primes_omitsDigit_of_base_le` for `10 ≤ d` shows that for *every* `d : ℕ`, infinitely many primes omit `d` in base `10`;
- **Cofinal / `Filter.atTop` forms (`Nat.frequently_prime_and_notMem_digits_ten`, `Nat.frequently_prime_and_omitsDigit_ten`, `Nat.exists_prime_ge_notMem_digits_ten`, `Nat.exists_prime_gt_notMem_digits_ten`)**: arbitrarily large primes omit any prescribed `d` in base `10`;
- **Concrete decimal benchmarks (`Nat.infinite_primes_notMem_digits_ten_seven`, `Nat.infinite_primes_notMem_digits_ten_zero`)**: infinitude of primes omitting `7` (or `0`) in their canonical decimal expansion.

**Megatheorems (literature results taken as axioms)**

- `maynard_infinite_primes_omitting_decimal_digit` — Maynard's Restricted Decimal Digits Theorem [Maynard 2019]

**Main declarations**

- `Nat.maynard_infinite_primes_omitting_decimal_digit`: canonical Maynard (2019) restricted decimal digits `megatheorem`.
- `Nat.infinite_primes_omitsDigit_ten`, `Nat.infinite_primes_notMem_digits_ten`: infinitude of primes omitting an arbitrary `d : ℕ` in base `10`.
- `Nat.frequently_prime_and_notMem_digits_ten`, `Nat.frequently_prime_and_omitsDigit_ten`: `Filter.atTop` frequency formulations.
- `Nat.exists_prime_ge_notMem_digits_ten`, `Nat.exists_prime_gt_notMem_digits_ten`: existence of arbitrarily large primes omitting `d` in base `10`.
- `Nat.infinite_primes_notMem_digits_ten_seven`, `Nat.infinite_primes_notMem_digits_ten_zero`: specializations to digits `7` and `0`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem stating Maynard's theorem on infinitely many primes omitting any given decimal digit. (1 declaration; Maynard 2019)

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Maynard 2019](https://doi.org/10.1007/s00222-019-00865-6), *Primes with restricted digits*; [Mauduit & Rivat 2010](https://doi.org/10.4007/annals.2010.171.1591), *Sur un problème de Gelfond : la somme des chiffres des nombres premiers*


### Maynard Proposition 4.1: Type I Congruence Equidistribution Beyond the Square-Root Barrier

`PaperLib.NumberTheory.RestrictedDigits.TypeICongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RestrictedDigits/TypeICongruence.lean) · 13 public theorems · 2 definitions · 1,384 lines

This module formalizes Sub-Pillar 3 of J. Maynard (2019), §5, Proposition 4.1: Bombieri–Vinogradov Type I equidistribution of base-`10` missing-digit integers across arithmetic progressions of modulus `q` coprime to `10` strictly beyond `(10 ^ k) ^ (1 / 2)`, up to the explicit level `Q = ⌊((10 ^ k : ℕ) : ℝ) ^ (502 / 1000 : ℝ)⌋₊` (`θ = 502 / 1000 > 1 / 2`) whenever the 1-step missing-digit Markov transfer bound satisfies `M ≤ 28 < 9 * √10`.

**Main Definitions and Results**

- **Sub-Critical Transfer Predicate and Markov Deduction**:
- `HasSubCriticalDecimalTransfer`, `hasSubCriticalDecimalTransfer_iff`, `decimalTypeICutoff`, `decimalTypeICutoff_zero`, `decimal_subcritical_power_bounds`.
- `hasSubCriticalDecimalTransfer_of_markov`: derives `HasSubCriticalDecimalTransfer d 28` for every `d < 10` directly from the 1-step `10`-point average bound `≤ 28`.
- **Full-Range Stretched-Exponential and Log-Power Bombieri–Vinogradov Equidistribution**:
- `omitsDigitModError_bombieri_vinogradov`, `strictZeroFreeModError_bombieri_vinogradov`: full-range level-`0.502` equidistribution with saving `C * 9 ^ k * exp(-c * √k)`.
- `omitsDigit_harman_typeI_equidistribution`, `strictZeroFree_harman_typeI_equidistribution`: uniform residue-map `a : ℕ → ℕ` Type I sieve input forms for `1 ≤ d < 10` and `d = 0`.
- `omitsDigitModError_bombieri_vinogradov_log_pow`, `strictZeroFreeModError_bombieri_vinogradov_log_pow`: arbitrary `k ^ (-A)` saving.
- **Large-Conductor Power-Saving Equidistribution**:
- `omitsDigitModError_large_conductor_power_saving`, `strictZeroFreeModError_large_conductor_power_saving`: pure power saving `(10 ^ k) ^ (-1/1000)` over coprime moduli without nontrivial divisors `≤ 10 ^ (k / 4)`.

**Sources**: [Friedlander & Iwaniec 2010](https://doi.org/10.1090/coll/057), *Opera de Cribro*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Maynard 2019](https://doi.org/10.1007/s00222-019-00865-6), *Primes with restricted digits*; [Gallagher 1967](https://doi.org/10.1112/s0025579300007968), *The large sieve*; [Bourgain 2012](https://doi.org/10.1007/s11856-012-0104-2), *Prescribing the binary digits of primes*


