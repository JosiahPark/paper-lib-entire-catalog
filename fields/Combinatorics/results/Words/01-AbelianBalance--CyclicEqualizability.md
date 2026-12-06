# Words — AbelianBalance – CyclicEqualizability

Area `PaperLib.Combinatorics.Words` of DeepMind's PaperLib: 167 modules, 8,713 public theorems, 1,435 definitions. This file is part 1 of 3 (38 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianBalance` | 49 | Balanced Infinite Words, Abelian-Complexity Bridges, and Letter Frequencies |
| `AbelianBorder` | 45 | Abelian Borders, Lattice-Path Characterization, and Catalan Enumeration |
| `AbelianComplexity` | 32 | Abelian Complexity and Balance in Infinite Words |
| `AbelianPower` | 142 | Abelian Equivalence, Fractional Abelian Powers, and Repetition Thresholds |
| `AdditiveSquare` | 67 | Additive Powers, Additive Squares, and the Brown–Freedman Conjecture |
| `Antipower/Basic` | 65 | Powers, Antipowers, Antipower Prefix Lengths, and Minimal Non-Antipower Orders |
| `Antipower/DefantAsymptotics` | 18 | Asymptotic Limits and Linearity for Thue–Morse Antipower Functions |
| `Antipower/DefantBounds` | 12 | Sharp Dyadic Bounds on Thue–Morse Minimal Non-Antipower Orders |
| `Antipower/ThueMorseBlock` | 66 | Thue–Morse Equivalence, Dyadic Block Structure, Congruence Rigidity, and Extremal Bounds |
| `Antipower/ThueMorseOverlap` | 43 | Prefix Complementation, Dyadic Arithmetic, and Overlap-Freeness of the Thue–Morse Sequence |
| `Appearance` | 65 | Appearance Functions of One-Sided Infinite Words |
| `AsymptoticCriticalExponent` | 56 | Finite-Word Exponents, Asymptotic Critical Exponents, and Long Fractional Powers |
| `AvoidanceBounds` | 24 | Rubinchik–Shur and Guibas–Odlyzko Bounds for Singleton Factor Avoidance |
| `Balanced` | 77 | Balanced Infinite Words, Letter Densities, and the Altman–Gaujal–Hordijk Conjecture |
| `BalancedFrequency` | 14 | Letter-Frequency Span of 1-Balanced Words |
| `BiInfinitePower` | 56 | Fractional Powers on Infinite Words, Bi-Infinite Quasiperiods, and Uniform Morphisms |
| `Bifix` | 101 | Infinite Words, Finite Factors, Reversals, and Bifix-Free Enumeration |
| `BinaryWeightedLength` | 97 | Binary Weighted Word Length, Adjacent 01-Pairs, and Finset Partitions |
| `BinomialEquiv` | 48 | Binomial Coefficients of Words, $k$-Binomial Equivalence, and $k$-Binomial Complexity |
| `BlockSubstitution` | 76 | Word Morphisms, Block Substitutions, and Conjugated Fixed Points |
| `BlockSubstitution/Basic` | 72 | Block Substitutions, Arithmetic Subsequences, Symmetries, and Critical Exponents |
| `BlockSubstitution/RationalBase` | 88 | Rational Base Numeration Systems, Akiyama–Frougny–Sakarovitch Expansions, and Sesquinary Parity |
| `BlockSubstitution/Sesquinary` | 43 | Rational-Base Block Substitutions, Sesquinary Thue–Morse Properties, and Open Problems |
| `BoundedPeriodFree` | 14 | Bounded-Period-Free Words and the Chee–Gabrys–Kiah–Yaakobi Density Bound |
| `BurrowsWheeler` | 46 | Word Conjugacy, Burrows–Wheeler Transform, and Perfectly Clustering Words |
| `Christoffel` | 77 | Christoffel Words, Central Palindromes, and Mechanical Sturmian Words |
| `ChvatalSankoff` | 34 | Superadditivity of Longest Common Subsequences and the Chvátal–Sankoff Constant |
| `CircularAttractor` | 80 | Circular String Attractors, Circular Subword Complexity, and Factor Coverages |
| `CircularAvoidance` | 34 | Circular Words, Factor Avoidance, Cyclic-Shift Divisibility, and Transfer-Matrix Traces |
| `ClosedWord` | 123 | Closed Words, Repeated Borders, and Closed-Rich Infinite Words |
| `Code` | 39 | Codes in Free Monoids, Free Submonoid Bases, and the Berstel–Perrin Theorem |
| `CommonSubsequence` | 22 | Common Subsequences and Maximal Common Subsequences of Finite Words |
| `CriticalFactorisation` | 73 | Local Periods, Critical Points, and the Critical Factorisation Theorem |
| `CyclicComplexity` | 54 | Cyclic Complexity of Infinite Words |
| `CyclicDeBruijn` | 42 | Cyclic Subwords, Directed Circuits on Cycles, and De Bruijn Circuit–Word Bijection |
| `CyclicEqualizability` | 4 | Cyclic Equalizability of Words and Simultaneous Letter Insertions |
| `CyclicEqualizability/Basic` | 41 | Cyclic Equalizability Foundations and Insertion Invariance |
| `CyclicEqualizability/PeriodicCirculation` | 6 | Periodic Interval Graphs and Positive Circulations |

### Balanced Infinite Words, Abelian-Complexity Bridges, and Letter Frequencies

`PaperLib.Combinatorics.Words.AbelianBalance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/AbelianBalance.lean) · 49 public theorems · 7 definitions · 964 lines

Flags: 1 formalization caveat

This module extends `PaperLib.Combinatorics.Words.AbelianComplexity` with coding monotonicity and length-`1` coincidence for `InfiniteWord.oneSidedAbelianComplexity`, the integer-valued discrete intermediate value theorem, letterwise and global `C`-balancedness of one-sided infinite words `w : ℕ → α`, quantitative bridges between balance constants and abelian complexity, pure periodicity from `oneSidedAbelianComplexity w n = 1`, asymptotic letter frequencies, and rational independence of letter frequencies.

**Main declarations**

- `InfiniteWord.oneSidedAbelianComplexity_one_eq_oneSidedComplexity`, `InfiniteWord.oneSidedAbelianComplexity_comp_le`, `InfiniteWord.oneSidedAbelianComplexity_comp_injective`, `InfiniteWord.abelianVector_infSlice_mem`.
- `InfiniteWord.discrete_ivt_int`, `InfiniteWord.discrete_ivt_int_between`, `InfiniteWord.IsBalancedOnLetter`, `InfiniteWord.IsBalancedWord`, `InfiniteWord.isBalancedOnLetter_of_binary`, `InfiniteWord.isBalancedOnLetter_bool_iff`.
- `InfiniteWord.abs_count_infSlice_succ_sub_le_one`, `InfiniteWord.add_one_le_oneSidedAbelianComplexity_of_count_diff`, `InfiniteWord.count_diff_le_oneSidedAbelianComplexity_sub_one`, `InfiniteWord.isBalancedOnLetter_of_oneSidedAbelianComplexity_le`, `InfiniteWord.isBalancedWord_of_oneSidedAbelianComplexity_le`, `InfiniteWord.oneSidedAbelianComplexity_le_of_isBalancedWord`, `InfiniteWord.isPeriodicOneSided_of_oneSidedAbelianComplexity_eq_one`, `InfiniteWord.oneSidedAbelianComplexity_mul_eq_one_of_period`, `InfiniteWord.oneSidedAbelianComplexity_eq_one_iff_isPeriodicOneSided`.
- `InfiniteWord.HasLetterFrequency`, `InfiniteWord.AdmitsLetterFrequencies`, `InfiniteWord.letterFrequency`, `InfiniteWord.HasRationallyIndependentFrequencies`, `InfiniteWord.exists_rat_letterFrequency_of_isEventuallyPeriodicOneSided`, `InfiniteWord.not_linearIndependent_rat_of_sum_eq_one_of_exists_rat`, `InfiniteWord.not_hasRationallyIndependentFrequencies_of_isEventuallyPeriodicOneSided`.
- `InfiniteWord.altBool_witness_properties`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics*; [Richomme, Saari & Zamboni 2010](https://doi.org/10.1112/jlms/jdq063), *Abelian complexity of minimal subshifts*; [Hubert 2000](https://doi.org/10.1016/s0304-3975(98)00202-3), *Suites équilibrées*; [Vuillon 2003](https://doi.org/10.36045/bbms/1074791332), *Balanced words*; [Currie & Rampersad 2010](https://doi.org/10.1016/j.aam.2010.05.001), *Recurrent words with constant Abelian complexity*


### Abelian Borders, Lattice-Path Characterization, and Catalan Enumeration

`PaperLib.Combinatorics.Words.AbelianBorder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/AbelianBorder.lean) · 45 public theorems · 15 definitions · 1,115 lines

Flags: 1 formalization caveat

This module develops the theory of abelian borders of finite words `List α` over an arbitrary alphabet `α : Type*`, the Rampersad--Rigo--Salimov (2013) lattice-path characterization of abelian borders of binary words on `PaperLib.CylindricPartition.LatticePath`, and the Blanchet-Sadri--Chen--Hawes (2022) Catalan enumeration formula $$D(m, k) = C_{k - 1} \cdot 2^{m - 2k + 1} = \frac{1}{k}\binom{2k - 2}{k - 1} 2^{m - 2k + 1}$$ counting length-`m` binary words whose shortest abelian border has length `k`.

**Main declarations**

- `List.IsAbelianBorder`, `List.HasAbelianBorderLen`, `List.IsAbelianBordered`: nonempty proper abelian borders, border-length predicates with complement symmetry `List.hasAbelianBorderLen_complement_iff` and reversal invariance `List.hasAbelianBorderLen_reverse_iff`, decidability instances, and the half-length characterization `List.isAbelianBordered_iff_exists_le_half`.
- `List.shortestAbelianBorderLen`: computable shortest abelian border length (or `0` for abelian-unbordered words), minimality characterization `List.shortestAbelianBorderLen_eq_iff`, the half-length bound `List.two_mul_shortestAbelianBorderLen_le`, and reversal invariance `List.shortestAbelianBorderLen_reverse`.
- `List.prefix_perm_iff_endPoint_eq`, `List.hasAbelianBorderLen_iff_endPoint_eq`, `List.hasAbelianBorderLen_iff_latticePath_vertex_eq`, `List.shortestAbelianBorderLen_eq_iff_first_meet`: Rampersad--Rigo--Salimov (2013) characterization of abelian borders and shortest abelian borders of binary words as common vertices and first nontrivial intersections of the lattice paths of `w` and `w.reverse`.
- `List.abelianBorderedWords`, `List.abelianBorderedCount`, `List.abelianBorderedCount_eq_zero_of_lt`, `List.abelianBorderedCount_eq_catalan_mul_pow`, `List.abelianBorderedCount_eq_choose_div`, `List.abelianBorderedCount_eq_rat`: Blanchet-Sadri--Chen--Hawes (2022) Catalan enumeration of length-`m` binary words with shortest abelian border length `k`.
- `List.abelianBorderedCount_two_one`, `List.abelianBorderedCount_four_two`, `List.shortestAbelianBorderLen_nine_example`: concrete evaluation examples.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Christodoulakis, Christou, Crochemore & Iliopoulos 2014](https://doi.org/10.1016/j.dam.2014.02.012), *Abelian borders in binary words*; [Rampersad, Rigo & Salimov 2013](https://doi.org/10.1007/978-3-642-38771-5_37), *On the Number of Abelian Bordered Words*; [Blanchet-Sadri, Chen & Hawes 2017](https://doi.org/10.4204/eptcs.252.9), *Dyck Words, Lattice Paths, and Abelian Borders*; [Charlier, Harju, Puzynina & Zamboni 2015](https://doi.org/10.1016/j.ejc.2015.07.003), *Abelian bordered factors and periodicity*


### Abelian Complexity and Balance in Infinite Words

`PaperLib.Combinatorics.Words.AbelianComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/AbelianComplexity.lean) · 32 public theorems · 6 definitions · 783 lines

This module develops abelian (Parikh) vector languages and abelian complexity `InfiniteWord.oneSidedAbelianComplexity` ($\psi_w(n)$) for right-infinite words `w : ℕ → α`, establishing basic finiteness, subword-complexity dominance, alphabet-equivalence invariance, count-function and multiset characterizations, the sliding-window discrete intermediate-value theorem, extremal letter counts `oneSidedMaxLetterCount` and `oneSidedMinLetterCount`, the interval characterization of factor letter counts, the binary abelian complexity formula $\psi_w(n) = M_n - L_n + 1$, and concrete positive and sharpness witnesses.

**Main declarations**

- `InfiniteWord.oneSidedAbelianVectors`, `InfiniteWord.oneSidedAbelianVectors_def`, `InfiniteWord.mem_oneSidedAbelianVectors_iff`, `InfiniteWord.oneSidedAbelianVectors_zero`, `InfiniteWord.oneSidedAbelianVectors_finite`, `InfiniteWord.oneSidedAbelianComplexity`, `InfiniteWord.oneSidedAbelianComplexity_def`, `InfiniteWord.oneSidedAbelianComplexity_zero`, `InfiniteWord.oneSidedAbelianComplexity_pos`, `InfiniteWord.oneSidedAbelianComplexity_le_oneSidedComplexity`, `InfiniteWord.oneSidedAbelianComplexity_comp_equiv`, `InfiniteWord.oneSidedAbelianComplexity_eq_ncard_countFun`, `InfiniteWord.oneSidedAbelianComplexity_eq_ncard_multiset`, `InfiniteWord.oneSidedAbelianComplexity_const`: abelian vector sets, abelian complexity $\psi_w(n)$, elementary bounds, alphabet-bijection invariance, and count-function / multiset bridges.
- `InfiniteWord.discrete_intermediate_value`, `InfiniteWord.count_infSlice_succ_le`, `InfiniteWord.count_infSlice_le_succ`: sliding-window discrete intermediate-value theorem and unit-step letter-count bounds.
- `InfiniteWord.oneSidedMaxLetterCount`, `InfiniteWord.oneSidedMaxLetterCount_def`, `InfiniteWord.oneSidedMinLetterCount`, `InfiniteWord.oneSidedMinLetterCount_def`, `InfiniteWord.isGreatest_oneSidedMaxLetterCount`, `InfiniteWord.isLeast_oneSidedMinLetterCount`, `InfiniteWord.oneSidedMinLetterCount_le_oneSidedMaxLetterCount`, `InfiniteWord.image_count_oneSidedLanguageOfLength_eq_Icc`: maximum and minimum length-`n` letter counts and the closed-interval theorem for factor counts.
- `InfiniteWord.oneSidedAbelianComplexity_eq_max_sub_min_add_one_of_card_eq_two`, `InfiniteWord.oneSidedAbelianComplexity_eq_of_isGreatest_isLeast_of_card_eq_two`, `InfiniteWord.oneSidedAbelianComplexity_finTwo_eq`, `InfiniteWord.oneSidedAbelianComplexity_finTwo_eq_of_isGreatest_isLeast`, `InfiniteWord.oneSidedAbelianComplexity_finTwo_eq_ncard_pairs`, `InfiniteWord.oneSidedAbelianComplexity_bool_eq`: binary abelian complexity formula $\psi_w(n) = M_n - L_n + 1$ over general `2`-letter alphabets, `Fin 2`, and `Bool`.
- `InfiniteWord.oneSidedAbelianComplexity_const_finTwo`, `InfiniteWord.oneSidedAbelianComplexity_alternating_even`, `InfiniteWord.oneSidedAbelianComplexity_alternating_odd`, `InfiniteWord.oneSidedAbelianComplexity_zmod3_two`, `InfiniteWord.not_oneSidedAbelianComplexity_eq_max_sub_min_add_one_zmod3`: concrete evaluation and sharpness witnesses.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Richomme, Saari & Zamboni 2010](https://doi.org/10.1112/jlms/jdq063), *Abelian complexity of minimal subshifts*; [Richomme, Saari & Zamboni 2010](https://doi.org/10.1016/j.aam.2010.01.006), *Balance and Abelian complexity of the Tribonacci word*; [Currie & Rampersad 2010](https://doi.org/10.1016/j.aam.2010.05.001), *Recurrent words with constant Abelian complexity*; [Madill & Rampersad 2013](https://doi.org/10.1016/j.disc.2013.01.005), *The abelian complexity of the paperfolding word*


### Abelian Equivalence, Fractional Abelian Powers, and Repetition Thresholds

`PaperLib.Combinatorics.Words.AbelianPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/AbelianPower.lean) · 142 public theorems · 15 definitions · 1,265 lines

Flags: 7 formalization caveats

This module develops combinatorics on words over arbitrary alphabets `α β : Type*` for Abelian equivalence (anagrams), Abelian squares, two-block and multi-block fractional Abelian exponents, ordinary fractional powers, avoidance on right-infinite words `ℕ → α`, and repetition thresholds `ART(n)` and `RT(n)`:

1. **Abelian equivalence (`List.IsAnagram`)**: equivalence via list permutation (`List.Perm`), bridged to `FreeMonoid.abelianize` and letterwise counts `List.count`, with congruence under concatenation and letterwise maps, commutativity of concatenation, and finite-alphabet count-sum identities (`List.sum_count_eq_length`, `List.sum_int_count_sub_eq_length_sub`).
2. **Abelian powers, fractional exponents, and ordinary fractional powers**: `List.IsAbelianSquare`, `List.IsAbelianFactor`, `List.abelianExponent`, `List.abelianExponentRat`, guarded exponent bounds `1 < abelianExponent x₁ y x₂ ≤ 2` with equality at `2` iff `y = []`, cleared-denominator equivalences, invariance under `List.map`, duplicate-free obstruction `List.Nodup.not_isAbelianFactor`, multi-block ordinary powers (`List.IsPowerFactor`, `List.powerExponent`, `List.multiPowerExponent`, `List.AvoidsPowerAbove`, `List.avoidsPowerAbove_iff_of_lt_two`, `List.repetitiveThreshold`), and multi-block Abelian powers (`List.IsMultiAbelianFactor`, `List.multiAbelianExponent`).
3. **Abelian repetition avoidance and `ART(n)`**: `List.AvoidsAbelianPowerAbove`, `List.AvoidsAbelianPowerGt`, `List.avoidsAbelianPowerAbove_iff_of_lt_two` (equivalence to 2-block avoidance for `r < 2`), `List.abelianRepetitionThreshold`, unconditional `BddBelow` bounds, `Nonempty`-guarded pigeonhole lower bounds `1 + 1 / n ≤ RT(n) ≤ ART(n)`, alphabet-size antitonicity `List.abelianRepetitionThreshold_anti`, non-avoidance over `Fin 1`, and Abelian-square forcing lengths `2`, `4`, and `8` proving `2 ≤ r` for every `w : ℕ → Fin n` (`1 ≤ n ≤ 3`) avoiding Abelian powers above `r`.
4. **Concrete separation and sharpness witnesses**: explicit witnesses separating anagrams, binary `[0, 1, 0]` vs. ternary `[0, 1, 2]`, Abelian squares `[0, 1, 0, 1]` and `[0, 1, 1, 0]` (non-square), injective avoidance `id : ℕ → ℕ`, and maximal Abelian-square-free finite words `[0, 1, 0]` and `[0, 1, 0, 2, 0, 1, 0]`.

**Main declarations**

- `List.IsAnagram`, `List.isAnagram_iff_abelianize`, `List.isAnagram_iff_count`, `List.sum_count_eq_length`, `List.sum_int_count_sub_eq_length_sub`.
- `List.IsAbelianSquare`, `List.IsAbelianFactor`, `List.abelianExponent`, `List.abelianExponentRat`, `List.Nodup.not_isAbelianFactor`, `List.IsPowerFactor`, `List.powerExponent`, `List.multiPowerExponent`, `List.IsMultiAbelianFactor`, `List.multiAbelianExponent`.
- `List.AvoidsAbelianPowerAbove`, `List.avoidsAbelianPowerAbove_iff_of_lt_two`, `List.AvoidsAbelianPowerGt`, `List.AvoidsPowerAbove`, `List.avoidsPowerAbove_iff_of_lt_two`, `List.abelianRepetitionThreshold`, `List.repetitiveThreshold`.
- `List.one_add_inv_le_abelianRepetitionThreshold`, `List.abelianRepetitionThreshold_le_of_avoidsAbelianPowerAbove`, `List.repetitiveThreshold_le_abelianRepetitionThreshold`, `List.abelianRepetitionThreshold_anti`, `List.not_avoidsAbelianPowerAbove_fin_one`, `List.two_le_of_avoidsAbelianPowerAbove_of_le_three`, `List.not_exists_avoidsAbelianPowerAbove_of_le_three_of_lt_two`.

**Sources**: [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Richmond & Shallit 2009](https://doi.org/10.37236/161), *Counting Abelian Squares*; [Keränen 1992](https://doi.org/10.1007/3-540-55719-9_62), *Abelian squares are avoidable on 4 letters*; [Carpi 1998](https://doi.org/10.1016/s0166-218x(97)88002-x), *On the number of Abelian square-free words on four letters*; [Fici, Langiu, Lecroq et al. 2016](https://doi.org/10.1016/j.tcs.2016.04.039), *Abelian powers and repetitions in Sturmian words*; [Rao & Rosenfeld 2015](https://doi.org/10.1090/mcom/3085), *Avoidability of long k-abelian repetitions*


### Additive Powers, Additive Squares, and the Brown–Freedman Conjecture

`PaperLib.Combinatorics.Words.AdditiveSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/AdditiveSquare.lean) · 67 public theorems · 17 definitions · 972 lines

Flags: states conjecture(s)

This module develops additive powers and additive squares in finite words `List M` and right-infinite words `ℕ → M` over an additive commutative monoid `M`, double arithmetic progressions in strictly increasing sequences of positive integers, the ternary abelian-square length bound, and the canonical open Brown–Freedman conjecture:

1. **Additive powers and additive squares on finite words (`List`)**: `List.IsAdditivePower`, `List.IsAdditiveSquare`, `List.IsAdditiveCube`, `List.HasAdditivePowerFactor`, `List.HasAdditiveSquareFactor`, `List.AdditivePowerFree`, and `List.AdditiveSquareFree`, together with block-sum characterizations, `AddMonoidHom` pushforwards, ordinary-power implications, and factor closure.
2. **Ternary length-`8` abelian/additive-square theorem**: every `8`-letter word over a `3`-letter alphabet contains an abelian-square factor (`List.exists_perm_factor_of_length_eight_fin3`) and hence an additive-square factor over any `3`-element subset of any additive commutative monoid (`List.hasAdditiveSquareFactor_of_three`), together with a sharp length-`7` witness `[1, 2, 1, 3, 1, 2, 1]` over `{1, 2, 3}`.
3. **Additive powers on infinite words (`InfiniteWord`)**: `InfiniteWord.HasAdditivePower`, `InfiniteWord.HasAdditiveSquare`, `InfiniteWord.HasAdditiveCube`, and `InfiniteWord.AdditiveSquareFree`, characterized via contiguous slices, `Finset.range` sums, and finite prefixes `List.infPrefix`.
4. **Double arithmetic progressions and the Brown–Freedman conjecture (`Nat`)**: `Nat.HasDoubleArithProg`, `Nat.HasDoubleThreeAP`, exact difference/prefix-sum correspondence between additive `m`-powers in consecutive differences and double `(m + 1)`-term arithmetic progressions (`Nat.hasAdditivePower_diff_iff_hasDoubleArithProg`), the canonical open conjecture predicates `Nat.AdditiveSquareConjecture` and `Nat.BrownFreedmanConjecture` (Brown–Freedman 1987), their equivalence `Nat.additiveSquareConjecture_iff_brownFreedmanConjecture`, the unconditional `K = 1` base case, and non-bounded-gap sharpness witness `n ↦ 2 ^ (n + 1)`.

**Main declarations**

- `List.IsAdditivePower`, `List.IsAdditiveSquare`, `List.IsAdditiveCube`, `List.HasAdditivePowerFactor`, `List.HasAdditiveSquareFactor`, `List.AdditivePowerFree`, `List.AdditiveSquareFree`.
- `List.exists_perm_factor_of_length_eight_fin3`, `List.hasAdditiveSquareFactor_of_three`, `List.additiveSquareFree_seven_witness`.
- `InfiniteWord.HasAdditivePower`, `InfiniteWord.HasAdditiveSquare`, `InfiniteWord.HasAdditiveCube`, `InfiniteWord.AdditiveSquareFree`, `InfiniteWord.hasAdditiveSquare_iff_exists_sum`, `InfiniteWord.hasAdditiveSquare_iff_exists_prefix`.
- `Nat.HasDoubleArithProg`, `Nat.HasDoubleThreeAP`, `Nat.hasDoubleThreeAP_iff_of_strictMono`, `Nat.hasAdditivePower_diff_iff_hasDoubleArithProg`, `Nat.hasAdditiveSquare_diff_iff_hasDoubleThreeAP`, `Nat.AdditiveSquareConjecture`, `Nat.BrownFreedmanConjecture`, `Nat.additiveSquareConjecture_iff_brownFreedmanConjecture`, `Nat.not_hasDoubleThreeAP_pow_two`.

**Sources**: [Landman & Robertson 2003](https://doi.org/10.1090/stml/024), *Ramsey Theory on the Integers*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Brown 2012](https://doi.org/10.1515/integers-2012-0006), *Approximations of Additive Squares in Infinite Words*; [Dekking 1979](https://doi.org/10.1016/0097-3165(79)90044-x), *Strongly non-repetitive sequences and progression-free sets*; [Keränen 1992](https://doi.org/10.1007/3-540-55719-9_62), *Abelian squares are avoidable on 4 letters*


### Powers, Antipowers, Antipower Prefix Lengths, and Minimal Non-Antipower Orders

`PaperLib.Combinatorics.Words.Antipower.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/Antipower/Basic.lean) · 65 public theorems · 6 definitions · 662 lines

Flags: 1 formalization caveat

This module develops the foundational combinatorics on words for finite $k$-powers, finite $k$-antipowers, antipower prefix length sets $\mathrm{AP}(x, k)$, and the minimal non-antipower order $\mathfrak{K}_x(n)$ of a right-infinite word $x : \mathbb{N} \to \alpha$ over an arbitrary alphabet $\alpha$. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.List.wordBlock`, `PaperLib.List.infBlock`: the $i$-th consecutive block of length $n$ in a finite word `w : List α` or a right-infinite word `x : ℕ → α`, together with length, indexing, functoriality, and prefix compatibility lemmas.
- `PaperLib.List.IsWordPower`: finite $k$-powers $w = u^k$, characterized via `List.replicate` and `List.flatten`, with specializations for $k \in \{0, 1, 2, 3\}$ and transfer across injective alphabet maps.
- `PaperLib.List.IsAntipower`: finite $k$-antipowers (words of length $k n$ whose $k$ consecutive length-$n$ blocks are pairwise distinct), with equivalent tuple-decomposition characterization `PaperLib.List.isAntipower_iff_exists_ofFn` and transfer across injective alphabet maps.
- `PaperLib.List.antipowerPrefixLengths`: the set $\mathrm{AP}(x, k)$ of positive block lengths $n$ for which the length-$k n$ prefix of $x$ is a $k$-antipower, with anti-monotonicity in $k$ and alphabet-embedding invariance.
- `PaperLib.List.minNonAntipowerOrder`: the minimal positive order $\mathfrak{K}_x(n)$ for which the length-$k n$ prefix of $x$ fails to be a $k$-antipower, together with the finite-alphabet pigeonhole bound `PaperLib.List.not_isAntipower_card_pow_add_one`, order-theoretic characterization `PaperLib.List.isLeast_minNonAntipowerOrder`, the threshold equivalence `PaperLib.List.mem_antipowerPrefixLengths_iff_lt_minNonAntipowerOrder`, and the repeated-last-block theorem `PaperLib.List.exists_infBlock_eq_sub_one_minNonAntipowerOrder`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Allouche & Shallit 1999](https://doi.org/10.1007/978-1-4471-0551-0_1), *The Ubiquitous Prouhet-Thue-Morse Sequence*; [Brlek 1989](https://doi.org/10.1016/0166-218x(92)90274-e), *Enumeration of factors in the Thue-Morse word*; [Karhumaki, Saarela & Zamboni 2013](https://doi.org/10.1016/j.jcta.2013.08.008), *On a generalization of Abelian equivalence and complexity of infinite words*


### Asymptotic Limits and Linearity for Thue–Morse Antipower Functions

`PaperLib.Combinatorics.Words.Antipower.DefantAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/Antipower/DefantAsymptotics.lean) · 18 public theorems · 0 definitions · 794 lines

This module establishes the asymptotic behavior of the minimal non-antipower order `PaperLib.List.minNonAntipowerOrder thueMorse n` and the extremal odd antipower functions `PaperLib.ThueMorse.thueMorseMinOddAntipower` ($\gamma(k)$) and `PaperLib.ThueMorse.thueMorseMaxOddNonAntipower` ($\Gamma(k)$) of the canonical Thue–Morse sequence `TauCeti.thueMorse : ℕ → Bool`:

1. **Boundedness and coboundedness of ratios**: `Filter.IsBoundedUnder` and `Filter.IsCoboundedUnder` (for both `· ≤ ·` and `· ≥ ·`) of `(thueMorseMinOddAntipower k : ℝ) / k` and `(thueMorseMaxOddNonAntipower k : ℝ) / k` along `Filter.atTop`.
2. **Exact extremal limits for `thueMorseMaxOddNonAntipower`**: $\liminf_{k \to \infty} \Gamma(k) / k = 3 / 2$ and $\limsup_{k \to \infty} \Gamma(k) / k = 3$.
3. **Dyadic lower bound at `2 ^ i + 3` and Defant bounds on `thueMorseMinOddAntipower`**: $2^i < \mathfrak{K}(2^i + 3)$ for $i \ge 3$, together with $1 / 2 \le \liminf_{k \to \infty} \gamma(k) / k \le 9 / 10$ and $1 \le \limsup_{k \to \infty} \gamma(k) / k \le 3 / 2$.
4. **Asymptotic linearity (`Asymptotics.IsTheta`)**: $\gamma(k) = \Theta(k)$, $\Gamma(k) = \Theta(k)$, and $\mathfrak{K}(2 m + 1) = \Theta(2 m + 1)$ along `Filter.atTop`.

**Main declarations**

- `PaperLib.ThueMorse.isBoundedUnder_thueMorseMinOddAntipower_div_le`, `PaperLib.ThueMorse.isCoboundedUnder_thueMorseMinOddAntipower_div_le`, `PaperLib.ThueMorse.isBoundedUnder_thueMorseMinOddAntipower_div_ge`, `PaperLib.ThueMorse.isCoboundedUnder_thueMorseMinOddAntipower_div_ge`, `PaperLib.ThueMorse.isBoundedUnder_thueMorseMaxOddNonAntipower_div_le`, `PaperLib.ThueMorse.isCoboundedUnder_thueMorseMaxOddNonAntipower_div_le`, `PaperLib.ThueMorse.isBoundedUnder_thueMorseMaxOddNonAntipower_div_ge`, `PaperLib.ThueMorse.isCoboundedUnder_thueMorseMaxOddNonAntipower_div_ge`: filter boundedness and coboundedness of the normalized extremal ratios in `ℝ`.
- `PaperLib.ThueMorse.liminf_thueMorseMaxOddNonAntipower_div`, `PaperLib.ThueMorse.limsup_thueMorseMaxOddNonAntipower_div`: exact limit inferior $3 / 2$ and limit superior $3$ of $\Gamma(k) / k$.
- `PaperLib.ThueMorse.two_pow_lt_minNonAntipowerOrder_thueMorse_two_pow_add_three`, `PaperLib.ThueMorse.half_le_liminf_thueMorseMinOddAntipower_div`, `PaperLib.ThueMorse.liminf_thueMorseMinOddAntipower_div_le`, `PaperLib.ThueMorse.one_le_limsup_thueMorseMinOddAntipower_div`, `PaperLib.ThueMorse.limsup_thueMorseMinOddAntipower_div_le`: dyadic lower bound at `2 ^ i + 3` and Defant's asymptotic bounds on $\gamma(k) / k$.
- `PaperLib.ThueMorse.isTheta_thueMorseMinOddAntipower`, `PaperLib.ThueMorse.isTheta_thueMorseMaxOddNonAntipower`, `PaperLib.ThueMorse.isTheta_minNonAntipowerOrder_thueMorse_odd`: asymptotic linearity of $\gamma(k)$, $\Gamma(k)$, and $\mathfrak{K}(2 m + 1)$.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Allouche & Shallit 1999](https://doi.org/10.1007/978-1-4471-0551-0_1), *The Ubiquitous Prouhet-Thue-Morse Sequence*; [Brlek 1989](https://doi.org/10.1016/0166-218x(92)90274-e), *Enumeration of factors in the Thue-Morse word*; [Allouche, Peyrière, Wen & Wen 1998](https://doi.org/10.5802/aif.1609), *Hankel determinants of the Thue-Morse sequence*


### Sharp Dyadic Bounds on Thue–Morse Minimal Non-Antipower Orders

`PaperLib.Combinatorics.Words.Antipower.DefantBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/Antipower/DefantBounds.lean) · 12 public theorems · 0 definitions · 859 lines

This module establishes sharp dyadic upper and lower bounds for the minimal non-antipower order `PaperLib.List.minNonAntipowerOrder thueMorse n` of the canonical Thue–Morse sequence `TauCeti.thueMorse : ℕ → Bool` and the induced asymptotic bounds on the extremal odd antipower functions `PaperLib.ThueMorse.thueMorseMinOddAntipower` and `PaperLib.ThueMorse.thueMorseMaxOddNonAntipower`:

1. **Odd lengths near `3 * 2 ^ m`**: explicit repeated-block constructions at odd lengths `3 * 2 ^ m - 2 ^ (m / 2) + 1` showing that `PaperLib.List.minNonAntipowerOrder thueMorse n` stays within `O(2 ^ (m / 2))` of the dyadic threshold `2 ^ m`, yielding a lower bound on `thueMorseMaxOddNonAntipower`.
2. **Lower bound at `3 * 2 ^ (i - 1) + 1`**: for every `i ≥ 2`, `5 * 2 ^ (2 * i - 1) < (3 * 2 ^ (i - 1) + 1) * K`, where `K = PaperLib.List.minNonAntipowerOrder thueMorse (3 * 2 ^ (i - 1) + 1)`, with its real-division form and the induced upper bound on `thueMorseMinOddAntipower`.
3. **Uniform upper bounds below `2 ^ i`**: explicit `2 ^ i + 10` bounds at `2 ^ i - 1` and `2 ^ i - 3`, the uniform dyadic upper bound `PaperLib.List.minNonAntipowerOrder thueMorse n ≤ 2 ^ i + 2 ^ ((i + 8) / 2) + 15` for odd `n ∈ (2 ^ (i - 1), 2 ^ i)` (`i ≥ 12`), its eventual full-range extension to all odd `n < 2 ^ i`, and the resulting eventual lower bound `2 ^ i < thueMorseMinOddAntipower k` whenever `2 ^ i + 2 ^ ((i + 8) / 2) + 15 ≤ k`.

**Main declarations**

- `PaperLib.ThueMorse.minNonAntipowerOrder_thueMorse_three_mul_two_pow_even_sub_le`, `PaperLib.ThueMorse.minNonAntipowerOrder_thueMorse_three_mul_two_pow_odd_sub_le`, `PaperLib.ThueMorse.exists_odd_near_three_mul_two_pow_minNonAntipowerOrder_le`, `PaperLib.ThueMorse.three_mul_two_pow_sub_add_one_le_thueMorseMaxOddNonAntipower`: upper bounds on `PaperLib.List.minNonAntipowerOrder thueMorse` near `3 * 2 ^ m` and lower bounds on `thueMorseMaxOddNonAntipower`.
- `PaperLib.ThueMorse.five_mul_two_pow_lt_mul_minNonAntipowerOrder_three_mul_two_pow_add_one`, `PaperLib.ThueMorse.div_lt_minNonAntipowerOrder_thueMorse_three_mul_two_pow_add_one`, `PaperLib.ThueMorse.thueMorseMinOddAntipower_le_three_mul_two_pow_add_one`: sharp lower bound on `PaperLib.List.minNonAntipowerOrder thueMorse (3 * 2 ^ (i - 1) + 1)` and upper bound on `thueMorseMinOddAntipower`.
- `PaperLib.ThueMorse.minNonAntipowerOrder_thueMorse_two_pow_sub_one_le`, `PaperLib.ThueMorse.minNonAntipowerOrder_thueMorse_two_pow_sub_three_le`, `PaperLib.ThueMorse.minNonAntipowerOrder_thueMorse_le_two_pow_add_of_odd`, `PaperLib.ThueMorse.eventually_forall_odd_lt_two_pow_minNonAntipowerOrder_le`, `PaperLib.ThueMorse.two_pow_lt_thueMorseMinOddAntipower_eventually`: dyadic upper bounds on `PaperLib.List.minNonAntipowerOrder thueMorse` for odd `n < 2 ^ i` and eventual lower bounds on `thueMorseMinOddAntipower`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2005](https://doi.org/10.1017/cbo9781107341005), *Applied Combinatorics on Words*; [Allouche & Shallit 1999](https://doi.org/10.1007/978-1-4471-0551-0_1), *The Ubiquitous Prouhet-Thue-Morse Sequence*; [Brlek 1989](https://doi.org/10.1016/0166-218x(92)90274-e), *Enumeration of factors in the Thue-Morse word*; [Allouche, Peyrière, Wen & Wen 1998](https://doi.org/10.5802/aif.1609), *Hankel determinants of the Thue-Morse sequence*


### Thue–Morse Equivalence, Dyadic Block Structure, Congruence Rigidity, and Extremal Bounds

`PaperLib.Combinatorics.Words.Antipower.ThueMorseBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/Antipower/ThueMorseBlock.lean) · 66 public theorems · 5 definitions · 825 lines

Flags: 2 formalization caveats

This module develops block-level antipower theory for the canonical Thue–Morse sequence `TauCeti.thueMorse : ℕ → Bool`:

1. **Thue–Morse equivalence**: `ThueMorseEquiv` and its kernel setoid `thueMorseSetoid = Setoid.ker thueMorse`.
2. **Dyadic digit-chopping block equivalence**: equality of length-`n` blocks at indices `c` and `c + d * 2 ^ i` reduced to `thueMorse x = thueMorse (x + d * n)` on `[c * n / 2 ^ i, ((c + 1) * n - 1) / 2 ^ i]`, with repeated-block existence bridges.
3. **Doubling invariance**: invariance of block equality, `PaperLib.List.antipowerPrefixLengths thueMorse k`, and `PaperLib.List.minNonAntipowerOrder thueMorse n` under scaling `n` by `2` and `2 ^ m`.
4. **Dyadic congruence rigidity and lower bounds**: for odd `n` and `3 * 2 ^ i < 2 * n`, equal length-`n` blocks at indices `c` and `c'` satisfy `c ≡ c' [MOD 2 ^ i]`, giving dyadic and logarithmic lower bounds and exact evaluations at `n = 1, 3` for `PaperLib.List.minNonAntipowerOrder thueMorse`.
5. **Odd antipower prefix set and extremal functions**: `thueMorseOddAntipowerSet k`, its least element `thueMorseMinOddAntipower k`, and the greatest odd non-member `thueMorseMaxOddNonAntipower k`, together with order-theoretic API and upper bounds.

**Main declarations**

- `PaperLib.ThueMorse.ThueMorseEquiv`, `PaperLib.ThueMorse.thueMorseEquiv_iff`, `PaperLib.ThueMorse.thueMorseEquiv_iff_digits_sum_modEq`, `PaperLib.ThueMorse.equivalence_thueMorseEquiv`, `PaperLib.ThueMorse.thueMorseSetoid`, `PaperLib.ThueMorse.thueMorseSetoid_def`, `PaperLib.ThueMorse.thueMorseSetoid_r_iff`, `PaperLib.ThueMorse.thueMorseSetoid_eq_ker`, `PaperLib.ThueMorse.thueMorseEquiv_zero_three`, `PaperLib.ThueMorse.not_thueMorseEquiv_zero_one`.
- `PaperLib.ThueMorse.infSlice_thueMorse_eq_add_mul_two_pow_mul_iff`, `PaperLib.ThueMorse.infSlice_thueMorse_eq_add_two_pow_mul_iff`, `PaperLib.ThueMorse.infBlock_thueMorse_eq_add_mul_two_pow_iff`, `PaperLib.ThueMorse.infBlock_thueMorse_eq_add_two_pow_iff`, `PaperLib.ThueMorse.exists_le_infSlice_thueMorse_eq_of_forall_le_two`, `PaperLib.ThueMorse.exists_le_infSlice_thueMorse_eq_of_forall_le_one`.
- `PaperLib.ThueMorse.infSlice_thueMorse_two_mul_eq_iff`, `PaperLib.ThueMorse.infBlock_thueMorse_two_mul_eq_iff`, `PaperLib.ThueMorse.isAntipower_infPrefix_thueMorse_two_mul_iff`, `PaperLib.ThueMorse.two_mul_mem_antipowerPrefixLengths_thueMorse_iff`, `PaperLib.ThueMorse.two_pow_mul_mem_antipowerPrefixLengths_thueMorse_iff`, `PaperLib.ThueMorse.minNonAntipowerOrder_thueMorse_two_mul`, `PaperLib.ThueMorse.minNonAntipowerOrder_thueMorse_two_pow_mul`.
- `PaperLib.ThueMorse.modEq_two_pow_of_infSlice_thueMorse_eq`, `PaperLib.ThueMorse.modEq_two_pow_of_infBlock_thueMorse_eq`, `PaperLib.ThueMorse.two_pow_add_one_le_minNonAntipowerOrder_thueMorse`, `PaperLib.ThueMorse.one_add_two_pow_one_add_log_le_minNonAntipowerOrder_thueMorse`, `PaperLib.ThueMorse.infSlice_thueMorse_zero_ne_self`, `PaperLib.ThueMorse.three_le_minNonAntipowerOrder_thueMorse_of_pos`, `PaperLib.ThueMorse.minNonAntipowerOrder_thueMorse_one`, `PaperLib.ThueMorse.minNonAntipowerOrder_thueMorse_three`.
- `PaperLib.ThueMorse.thueMorseOddAntipowerSet`, `PaperLib.ThueMorse.thueMorseMinOddAntipower`, `PaperLib.ThueMorse.thueMorseMaxOddNonAntipower`, `PaperLib.ThueMorse.mem_thueMorseOddAntipowerSet_of_three_mul_le`, `PaperLib.ThueMorse.isLeast_thueMorseOddAntipowerSet`, `PaperLib.ThueMorse.isGreatest_odd_diff_thueMorseOddAntipowerSet`, `PaperLib.ThueMorse.monotone_thueMorseMinOddAntipower`, `PaperLib.ThueMorse.monotone_thueMorseMaxOddNonAntipower`, `PaperLib.ThueMorse.thueMorseMaxOddNonAntipower_lt_three_mul`, `PaperLib.ThueMorse.thueMorseMaxOddNonAntipower_le_three_mul_two_pow_sub_one`, `PaperLib.ThueMorse.thueMorseMinOddAntipower_le_thueMorseMaxOddNonAntipower_add_two`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Allouche & Shallit 1999](https://doi.org/10.1007/978-1-4471-0551-0_1), *The Ubiquitous Prouhet-Thue-Morse Sequence*; [Brlek 1989](https://doi.org/10.1016/0166-218x(92)90274-e), *Enumeration of factors in the Thue-Morse word*; [Karhumaki, Saarela & Zamboni 2013](https://doi.org/10.1016/j.jcta.2013.08.008), *On a generalization of Abelian equivalence and complexity of infinite words*


### Prefix Complementation, Dyadic Arithmetic, and Overlap-Freeness of the Thue–Morse Sequence

`PaperLib.Combinatorics.Words.Antipower.ThueMorseOverlap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/Antipower/ThueMorseOverlap.lean) · 43 public theorems · 1 definitions · 591 lines

This module develops combinatorial properties of the canonical Thue–Morse sequence `TauCeti.thueMorse : ℕ → Bool` (`PaperLib.Computability.AutomaticSequence.ThueMorse`) and its finite prefixes and factors (`PaperLib.Combinatorics.Words.Bifix`), establishing:

1. **Recursive prefix complementation words**: the family `thueMorsePrefixWord n` defined by `A_0 = [false]` and `A_{n+1} = A_n ++ A_n.map (!·)`, its identification with `List.infPrefix thueMorse (2 ^ n)`, stabilization along `Filter.atTop`, and explicit length-`16` evaluation.
2. **Binary digit-sum and dyadic `xor` arithmetic**: `Nat.digits 2` parity characterizations of `thueMorse`, the dyadic decomposition `thueMorse (2 ^ m * q + r) = xor (thueMorse q) (thueMorse r)` for `r < 2 ^ m`, dyadic shift invariance modulo `2 ^ i`, complementation at `2 ^ m - r`, leading-bit complementation on `[2 ^ i, 2 ^ (i + 1))`, and existence of matching and mismatching pairs at odd and dyadically scaled odd offsets.
3. **Thue's 1912 overlap-freeness and cube-freeness theorems**: `thueMorse` contains no overlaps `a ++ b ++ a ++ b ++ a` (`a ≠ []`) and hence no cubes `u ++ u ++ u` (`u ≠ []`), no three equal consecutive letters, no length-`5` alternating blocks (`[false, true, false, true, false]` or `[true, false, true, false, true]`), and no four consecutive alternating steps starting at an odd index, together with sharpness witnesses showing that squares do occur.

**Main declarations**

- `PaperLib.ThueMorse.thueMorsePrefixWord`, `PaperLib.ThueMorse.thueMorsePrefixWord_def`, `PaperLib.ThueMorse.thueMorsePrefixWord_zero`, `PaperLib.ThueMorse.thueMorsePrefixWord_succ`, `PaperLib.ThueMorse.thueMorsePrefixWord_eq_append_sub_one`, `PaperLib.ThueMorse.length_thueMorsePrefixWord`, `PaperLib.ThueMorse.thueMorsePrefixWord_eq_infPrefix`, `PaperLib.ThueMorse.getElem_thueMorsePrefixWord`, `PaperLib.ThueMorse.getElem?_thueMorsePrefixWord_of_lt`, `PaperLib.ThueMorse.eventually_getElem?_thueMorsePrefixWord`, `PaperLib.ThueMorse.eventually_take_thueMorsePrefixWord_eq_infPrefix`, `PaperLib.ThueMorse.thueMorsePrefixWord_four`, `PaperLib.ThueMorse.infPrefix_thueMorse_sixteen`, `PaperLib.ThueMorse.thueMorsePrefixWord_ne_nil`, `PaperLib.ThueMorse.thueMorsePrefixWord_prefix_of_le`, `PaperLib.ThueMorse.isFactorOfInf_thueMorsePrefixWord`, `PaperLib.ThueMorse.isFactorOfInf_thueMorse_iff_exists_infix_prefixWord`: recursive prefix complementation words and convergence to `thueMorse`.
- `PaperLib.ThueMorse.thueMorse_eq_true_iff`, `PaperLib.ThueMorse.thueMorse_eq_false_iff`, `PaperLib.ThueMorse.toNat_thueMorse`, `PaperLib.ThueMorse.thueMorse_eq_iff_digits_sum_modEq`, `PaperLib.ThueMorse.thueMorse_two_pow_mul_add`, `PaperLib.ThueMorse.thueMorse_mul_two_pow_add`, `PaperLib.ThueMorse.thueMorse_div_two_pow_add_iff`, `PaperLib.ThueMorse.thueMorse_two_pow_sub_one`, `PaperLib.ThueMorse.thueMorse_two_pow_sub`, `PaperLib.ThueMorse.thueMorse_eq_not_sub_two_pow`, `PaperLib.ThueMorse.thueMorse_ne_succ_of_even`, `PaperLib.ThueMorse.thueMorse_two_mul_ne_succ`, `PaperLib.ThueMorse.exists_one_or_two_thueMorse_eq_add`, `PaperLib.ThueMorse.exists_one_or_two_thueMorse_ne_add`, `PaperLib.ThueMorse.exists_le_two_mul_two_pow_thueMorse_eq_add`, `PaperLib.ThueMorse.exists_le_two_mul_two_pow_thueMorse_ne_add`: binary digit-sum and dyadic `xor` laws.
- `PaperLib.ThueMorse.not_thueMorse_overlap`, `PaperLib.ThueMorse.not_isFactorOfInf_overlap_thueMorse`, `PaperLib.ThueMorse.not_isFactorOfInf_cube_thueMorse`, `PaperLib.ThueMorse.not_thueMorse_three_consec`, `PaperLib.ThueMorse.not_thueMorse_alt_five`, `PaperLib.ThueMorse.not_thueMorse_odd_alt_four`, `PaperLib.ThueMorse.not_isFactorOfInf_zero_one_zero_one_zero_thueMorse`, `PaperLib.ThueMorse.not_isFactorOfInf_one_zero_one_zero_one_thueMorse`: Thue's overlap-freeness and cube-freeness theorems, with sharpness witnesses `PaperLib.ThueMorse.isFactorOfInf_zero_zero_thueMorse`, `PaperLib.ThueMorse.isFactorOfInf_one_one_thueMorse`, and `PaperLib.ThueMorse.isFactorOfInf_zero_one_zero_one_thueMorse`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lothaire 2005](https://doi.org/10.1017/cbo9781107341005), *Applied Combinatorics on Words*; [Allouche & Shallit 1999](https://doi.org/10.1007/978-1-4471-0551-0_1), *The Ubiquitous Prouhet-Thue-Morse Sequence*; [Jungers, Protasov & Blondel 2009](https://doi.org/10.1016/j.tcs.2009.04.022), *Overlap-free words and spectra of matrices*; [Berstel & Séébold 1993](https://doi.org/10.1016/0166-218x(93)90107-y), *A characterization of overlap-free morphisms*


### Appearance Functions of One-Sided Infinite Words

`PaperLib.Combinatorics.Words.Appearance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/Appearance.lean) · 65 public theorems · 8 definitions · 771 lines

Flags: 3 formalization caveats

This module develops the start-appearance function `InfiniteWord.startAppearance` ($S_w(n)$) and the prefix-contained appearance function `InfiniteWord.appearance` ($A_w(n)$) for one-sided infinite words $w : \mathbb{N} \to \alpha$ over an arbitrary alphabet $\alpha$:

1. **Definitions and finite-range finiteness**: `startAppearanceENat`, `startAppearance`, `appearanceENat`, `appearance`, `firstOccurrence`, `IsLastFactorAt`, values at `n = 0`, finiteness of `oneSidedLanguageOfLength w n` and of both appearance functions whenever `(Set.range w).Finite` (and in particular whenever `[Finite α]`), and sharp extremal specifications.
2. **Shift identity, last factors, monotonicity, and complexity**: the fundamental identity $A_w(n) = S_w(n) + n - 1$, characterization of `startAppearance w n` via last-appearing length-$n$ factors, monotonicity of `startAppearance` and strict monotonicity of `appearance` for `n ≥ 1`, the complexity lower bounds `oneSidedComplexity w n ≤ startAppearance w n` and `oneSidedComplexity w n + n - 1 ≤ appearance w n`, and invariance under injective alphabet maps.
3. **Concrete witnesses**: evaluations on the constant Boolean word, the alternating period-$2$ word, and a period-$3$ indicator word showing strict growth of `startAppearance`.

**Main declarations**

- `InfiniteWord.startAppearanceENat`, `InfiniteWord.startAppearance`, `InfiniteWord.appearanceENat`, `InfiniteWord.appearance`, `InfiniteWord.firstOccurrence`, `InfiniteWord.IsLastFactorAt`.
- `InfiniteWord.oneSidedLanguageOfLength_finite_of_ne_top`, `InfiniteWord.startAppearanceENat_ne_top_of_finite_range`, `InfiniteWord.appearanceENat_ne_top_of_finite_range`, `InfiniteWord.startAppearance_spec`, `InfiniteWord.appearance_spec`, `InfiniteWord.startAppearance_eq_iff`, `InfiniteWord.appearance_eq_iff`.
- `InfiniteWord.appearanceENat_eq_startAppearanceENat_add_of_pos`, `InfiniteWord.appearance_eq_startAppearance_add_sub_one_of_ne_top`, `InfiniteWord.appearance_eq_startAppearance_add_sub_one`, `InfiniteWord.startAppearance_eq_firstOccurrence_add_one_of_isLastFactorAt`, `InfiniteWord.startAppearance_mono`, `InfiniteWord.appearance_strictMono_of_pos`, `InfiniteWord.oneSidedComplexity_le_startAppearance_of_ne_top`, `InfiniteWord.oneSidedComplexity_le_startAppearance`, `InfiniteWord.oneSidedComplexity_add_sub_one_le_appearance_of_ne_top`, `InfiniteWord.oneSidedComplexity_add_sub_one_le_appearance`, `InfiniteWord.startAppearance_comp_of_injective`, `InfiniteWord.appearance_comp_of_injective`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Bucci, De Luca, Glen & Zamboni 2008](https://doi.org/10.1016/j.aam.2008.03.005), *A connection between palindromic and factor complexity using return words*; [Mignosi 1989](https://doi.org/10.1016/0304-3975(89)90046-7), *Infinite words with linear subword complexity*; [Masáková & Pelantová 2009](https://doi.org/10.1016/j.tcs.2009.04.003), *Relation between powers of factors and the recurrence function characterizing Sturmian words*; [Berthé, Cesaratto, Rotondo et al. 2015](https://doi.org/10.1007/978-3-662-48057-1_9), *Recurrence Function on Sturmian Words: A Probabilistic Study*


### Finite-Word Exponents, Asymptotic Critical Exponents, and Long Fractional Powers

`PaperLib.Combinatorics.Words.AsymptoticCriticalExponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/AsymptoticCriticalExponent.lean) · 56 public theorems · 6 definitions · 888 lines

Flags: 3 formalization caveats

This module develops exact minimal-period exponents of finite words (`List.wordExponentRat`, `List.wordExponent`), bridges them to `PaperLib.InfiniteWord.criticalExponent`, defines the asymptotic critical exponent `InfiniteWord.asymptoticCriticalExponent` (`E*(v)`) of a right-infinite word `v : ℕ → α`, proves the unconditional equality between the period-length `limsup` definition and the factor-length `⨅ m, ⨆_{|w| ≥ m}` characterization, and establishes the exhaustive dichotomy between long `α`-powers and long `α⁺`-powers when `E*(v) = α < ∞`.

**Main declarations**

- `List.wordExponentRat`, `List.wordExponent`: exact ratio `|w| / w.minimalPeriod` in `ℚ` and `ℝ`, lower/upper bounds `1 ≤ w.wordExponent ≤ |w|` on nonempty words, invariance under reversal and injective letter maps, and exact evaluation `(u.wordPow k).wordExponent = k` for primitive `u` and `2 ≤ k` via Fine and Wilf's theorem.
- `InfiniteWord.criticalExponent_eq_iSup_wordExponent`: identifies `PaperLib.InfiniteWord.criticalExponent` with the supremum of `ENNReal.ofReal w.wordExponent` over nonempty factors `w` of `v`.
- `InfiniteWord.periodExponentSup`, `InfiniteWord.asymptoticCriticalExponent`: per-period supremum of fractional power exponents and asymptotic critical exponent `Filter.limsup (periodExponentSup v) Filter.atTop` in `ENNReal`, together with rational-power and bounded-period characterizations and the factor-length identity `InfiniteWord.asymptoticCriticalExponent_eq_iInf_iSup_wordExponent`.
- `InfiniteWord.HasLongPowers`, `InfiniteWord.HasLongPlusPowers`: existence of arbitrarily long factors of exponent `≥ α` (resp. `≥ α + ε` for some `ε > 0`), uniform factor-length bounds under negation, and the exhaustive case split `InfiniteWord.hasLongPowers_dichotomy_of_asymptoticCriticalExponent_eq`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Vandeth 2000](https://doi.org/10.1016/s0304-3975(98)00227-8), *Sturmian words and words with a critical exponent*; [Currie & Rampersad 2010](https://doi.org/10.1090/s0025-5718-2010-02407-x), *A proof of Dejean's conjecture*; [Currie & Rampersad 2008](https://doi.org/10.37236/909), *For each alpha > 2 there is an Infinite Binary Word with Critical Exponent alpha*; [Rampersad, Shallit & Vandomme 2018](https://doi.org/10.1016/j.tcs.2018.10.017), *Critical exponents of infinite balanced words*


### Rubinchik–Shur and Guibas–Odlyzko Bounds for Singleton Factor Avoidance

`PaperLib.Combinatorics.Words.AvoidanceBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/AvoidanceBounds.lean) · 24 public theorems · 3 definitions · 849 lines

This module formalizes the exact recurrence and exponential upper bound of Guibas–Odlyzko and Rubinchik–Shur for the number of length-`n` words avoiding a single nonempty forbidden factor `u` over an arbitrary finite alphabet `α`.

**Main declarations**

- `List.avoidsWordCount`, `List.avoidsWordCount_def`, `List.avoidsWordCount_eq_card_filter_avoidsFactorSet`, `List.avoidsWordCount_of_lt`: number of length-`n` words over `α` avoiding `u` as a factor, its bridge to `AvoidsFactorSet`, and exact evaluation `Fintype.card α ^ n` for `n < u.length`.
- `List.firstTerminatingCount`, `List.firstTerminatingCount_def`, `List.firstTerminatingCount_eq_card_filter_avoidsFactorSet`: number of length-`n` words over `α` whose only infix occurrence of `u` is as their suffix.
- `List.card_mul_avoidsWordCount_eq`, `List.avoidsWordCount_sub_eq_sum_overlap`: the two fundamental exact counting identities relating `avoidsWordCount` and `firstTerminatingCount` via one-letter extension and self-overlap of `u`.
- `List.avoidsWordCount_succ_le_sum`: universal linear-recurrence upper bound on `avoidsWordCount α u (m + 1)` in terms of the preceding `u.length` terms.
- `List.avoidsWordCount_le_rubinchikShur`, `List.maxAvoidsWordCount`, `List.maxAvoidsWordCount_le_rubinchikShur`: the Rubinchik–Shur exponential upper bound on `avoidsWordCount α u n` and its extremal maximum `maxAvoidsWordCount α k n`, together with concrete binary witnesses over `Fin 2`.

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Salomaa & Soittola 1978](https://doi.org/10.1007/978-1-4612-6264-0), *Automata-Theoretic Aspects of Formal Power Series*; [Guibas & Odlyzko 1981](https://doi.org/10.1016/0097-3165(81)90005-4), *String overlaps, pattern matching, and nontransitive games*; [Guibas & Odlyzko 1981](https://doi.org/10.1016/0097-3165(81)90038-8), *Periods in strings*; [Rivals & Rahmann 2003](https://doi.org/10.1016/s0097-3165(03)00123-7), *Combinatorics of periods in strings*; [Bell & Goh 2007](https://doi.org/10.1016/j.ic.2007.02.004), *Exponential lower bounds for the number of words of uniform length avoiding a pattern*


### Balanced Infinite Words, Letter Densities, and the Altman–Gaujal–Hordijk Conjecture

`PaperLib.Combinatorics.Words.Balanced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/Balanced.lean) · 77 public theorems · 12 definitions · 1,176 lines

Flags: 1 formalization caveat · states conjecture(s)

Reusable theory (under standard Lean axioms) of slice letter counts, `C`-balanced right-infinite words (`ℕ → α`) over arbitrary alphabets, asymptotic letter densities and uniform discrepancy bounds, dyadic `(k, 2)`-power densities and palindromic Zimin periodic words, the Altman–Gaujal–Hordijk conjecture (Altman, Gaujal, and Hordijk, *J. ACM* 47 (2000), 752–775), its unconditional `k = 1` base case, and failure of its `k = 2` analogue via `(0, 0, 0, 1)^ω`.

**Main declarations**

- `InfiniteWord.letterSliceCount`, `InfiniteWord.IsBalanced`, `InfiniteWord.IsBalanced.mono`, `InfiniteWord.IsBalanced.shift`, `InfiniteWord.IsBalanced.letterSliceCount_le_of_le`, `InfiniteWord.IsBalanced.one_le_letterSliceCount_of_two_le`.
- `InfiniteWord.HasLetterDensity`, `InfiniteWord.letterDensity`, `InfiniteWord.HasLetterDensity.unique`, `InfiniteWord.hasLetterDensity_shift_iff`, `InfiniteWord.sum_hasLetterDensity_eq_one`, `InfiniteWord.hasLetterDensity_of_periodic`, `InfiniteWord.hasLetterDensity_of_eventually_periodic`, `InfiniteWord.IsBalanced.hasLetterDensity`, `InfiniteWord.IsBalanced.abs_letterSliceCount_sub_mul_letterDensity_le`, `InfiniteWord.IsBalanced.exists_pos_forall_one_le_letterSliceCount`.
- `InfiniteWord.twoPowerDensity`, `InfiniteWord.strictAnti_twoPowerDensity`, `InfiniteWord.sum_twoPowerDensity`, `InfiniteWord.ziminBlock`, `InfiniteWord.ziminPeriod`, `InfiniteWord.palindrome_ziminPeriod`, `InfiniteWord.ziminWord`, `InfiniteWord.isBalanced_ziminWord`, `InfiniteWord.hasLetterDensity_ziminWord`, `InfiniteWord.AltmanGaujalHordijkConjectureAt`, `InfiniteWord.AltmanGaujalHordijkConjecture`, `InfiniteWord.altmanGaujalHordijkConjectureAt_one`.
- `InfiniteWord.counterexampleWordTwo`, `InfiniteWord.counterexampleDensityTwo`, `InfiniteWord.isBalanced_counterexampleWordTwo`, `InfiniteWord.hasLetterDensity_counterexampleWordTwo`, `InfiniteWord.exists_no_gt_between_counterexampleWordTwo`, `InfiniteWord.counterexampleDensityTwo_ne_twoPowerDensity`, `InfiniteWord.not_altmanGaujalHordijkConjectureAt_two`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics*; [Vuillon 2003](https://doi.org/10.36045/bbms/1074791332), *Balanced words*; [Hubert 2000](https://doi.org/10.1016/s0304-3975(98)00202-3), *Suites équilibrées*; [Tijdeman 2000](https://doi.org/10.1515/9783110801958.467), *Exact covers of balanced sequences and Fraenkel's conjecture*; [Sano, Miyoshi & Kataoka 2003](https://doi.org/10.1016/j.tcs.2003.11.021), *m-Balanced words: A generalization of balanced words*


### Letter-Frequency Span of 1-Balanced Words

`PaperLib.Combinatorics.Words.BalancedFrequency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/BalancedFrequency.lean) · 14 public theorems · 1 definitions · 681 lines

This module proves Hubert's lemma on the rational rank of letter frequencies of `1`-balanced one-sided infinite words under standard Lean axioms (Hubert 2000, *Suites équilibrées*, Lemma 4.1): for any alphabet `α` with decidable equality and any globally `1`-balanced word `w : ℕ → α`, the `ℚ`-linear subspace of `ℝ` spanned by `{letterFrequency w a | a : α}` has dimension at most `2`. Consequently, whenever `α` is finite of cardinality at least `3`, no `1`-balanced word over `α` can have `ℚ`-linearly independent (or rationally independent) letter frequencies.

**Main declarations**

- `InfiniteWord.hasLetterFrequency_decide_eq`, `InfiniteWord.admitsLetterFrequencies_decide_eq`, `InfiniteWord.letterFrequency_decide_eq`, `InfiniteWord.letterFrequency_eq_letterFrequency_decide_eq`, `InfiniteWord.isBalancedWord_decide_eq_of_isBalancedOnLetter`: indicator-word reduction for frequencies and `C`-balancedness.
- `InfiniteWord.not_isNonResonantModZ_of_two_isBalancedOnLetter_not_eventually_periodic`, `InfiniteWord.exists_rat_combination_of_two_isBalancedOnLetter_not_eventually_periodic`, `InfiniteWord.letterFrequency_mem_span_one_of_isBalancedOnLetter`: Kronecker non-resonance obstruction and `ℚ`-span containment for two `1`-balanced letters.
- `InfiniteWord.finrank_span_letterFrequency_le_two_of_isBalancedWord`, `InfiniteWord.not_linearIndependent_rat_letterFrequency_of_isBalancedWord`, `InfiniteWord.not_hasRationallyIndependentFrequencies_of_isBalancedWord`: Hubert's rank-`2` theorem and its rational-dependence corollaries for `3 ≤ Fintype.card α`.
- `InfiniteWord.balancedFrequency_binary_sharpness`, `InfiniteWord.balancedFrequency_ternary_sharpness`, `InfiniteWord.balancedFrequency_altBool_finrank`: concrete binary, surjective ternary, and periodic rank-`1` sharpness witnesses.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Hubert 2000](https://doi.org/10.1016/s0304-3975(98)00202-3), *Suites équilibrées*; [Vuillon 2003](https://doi.org/10.36045/bbms/1074791332), *Balanced words*


### Fractional Powers on Infinite Words, Bi-Infinite Quasiperiods, and Uniform Morphisms

`PaperLib.Combinatorics.Words.BiInfinitePower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/BiInfinitePower.lean) · 56 public theorems · 7 definitions · 1,062 lines

This module builds on `PaperLib.Combinatorics.Words.FractionalPower` (`List.IsFractionalPower`, `List.IsPowerFreeWord`, `List.IsStrictPowerFreeWord`) and `PaperLib.Combinatorics.Words.InfiniteWord` to develop repetition avoidance on one-sided (`ℕ → α`) and bi-infinite (`ℤ → α`) words, weak quasiperiods of bi-infinite words, and block slicing and letter-density convergence for uniform morphisms:

1. Small bridges and rational cross-multiplication lemmas on `List` extending `PaperLib.Combinatorics.Words.FractionalPower` (`List.isPowerFreeWord_two_iff_isSquarefreeWord`, `List.IsFractionalPower.take`, `List.isPowerFreeWord_div_iff`, `List.isStrictPowerFreeWord_div_iff`).
2. One-sided and bi-infinite `r`- and `r⁺`-power-freeness over `r : ℝ` (`InfiniteWord.IsPowerFreeOneSided`, `InfiniteWord.IsPlusPowerFreeOneSided`, `InfiniteWord.IsPowerFreeBiInfinite`, `InfiniteWord.IsPlusPowerFreeBiInfinite`), index and slice characterizations, bi-infinite squarefreeness (`InfiniteWord.IsSquarefreeBiInfinite`), threshold monotonicity and boundary negations for `r ≤ 1` / `r < 1`, and weak quasiperiods of bi-infinite words (`InfiniteWord.IsBiQuasiperiod`) with their bounded-gap characterization.
3. Uniform morphisms on bi-infinite words (`InfiniteWord.applyUniformMorph`), aligned block-slice expansions (`biSlice_applyUniformMorph_one`, `biSlice_applyUniformMorph_mul`), and empirical tile letter-count convergence (`InfiniteWord.tendsto_letterFreq_applyUniformMorph`).
4. Concrete binary and bi-infinite witnesses verifying non-vacuity and sharpness.

**Main declarations**

- `List.isPowerFreeWord_two_iff_isSquarefreeWord`, `List.IsFractionalPower.take`, `List.isPowerFreeWord_div_iff`, `List.isStrictPowerFreeWord_div_iff`, `List.isPowerFreeWord_div_iff_bounded`, `List.isStrictPowerFreeWord_div_iff_bounded`.
- `InfiniteWord.IsPowerFreeOneSided`, `InfiniteWord.isPowerFreeOneSided_iff_forall`, `InfiniteWord.isPowerFreeOneSided_iff_forall_of_one_lt`, `InfiniteWord.isPowerFreeOneSided_iff_not_exists_slice`.
- `InfiniteWord.IsPlusPowerFreeOneSided`, `InfiniteWord.isPlusPowerFreeOneSided_iff_forall`, `InfiniteWord.isPlusPowerFreeOneSided_iff_forall_of_one_le`, `InfiniteWord.isPlusPowerFreeOneSided_iff_not_exists_slice`.
- `InfiniteWord.IsPowerFreeBiInfinite`, `InfiniteWord.isPowerFreeBiInfinite_iff_forall`, `InfiniteWord.isPowerFreeBiInfinite_iff_forall_of_one_lt`, `InfiniteWord.isPowerFreeBiInfinite_iff_not_exists_slice`, `InfiniteWord.isPowerFreeBiInfinite_two_iff_isSquarefreeBiInfinite`.
- `InfiniteWord.IsPlusPowerFreeBiInfinite`, `InfiniteWord.isPlusPowerFreeBiInfinite_iff_forall`, `InfiniteWord.isPlusPowerFreeBiInfinite_iff_forall_of_one_le`, `InfiniteWord.isPlusPowerFreeBiInfinite_iff_not_exists_slice`, `InfiniteWord.isPlusPowerFreeBiInfinite_two_iff_no_overlaps`, `InfiniteWord.isPlusPowerFreeBiInfinite_two_iff_isOverlapFreeWord`.
- `InfiniteWord.IsSquarefreeBiInfinite`, `InfiniteWord.isSquarefreeBiInfinite_iff_forall`.
- `InfiniteWord.IsBiQuasiperiod`, `InfiniteWord.isBiQuasiperiod_def`, `InfiniteWord.isBiQuasiperiod_iff`, `InfiniteWord.IsBiQuasiperiod.mem_biLanguage`, `InfiniteWord.isBiQuasiperiod_iff_bounded_gaps`.
- `InfiniteWord.applyUniformMorph`, `InfiniteWord.applyUniformMorph_def`, `InfiniteWord.applyUniformMorph_mul_add`, `InfiniteWord.exists_mul_add_of_pos`, `InfiniteWord.biSlice_applyUniformMorph_one`, `InfiniteWord.biSlice_applyUniformMorph_mul`, `InfiniteWord.tendsto_letterFreq_applyUniformMorph`.

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics*; [Currie & Rampersad 2010](https://doi.org/10.1090/s0025-5718-2010-02407-x), *A proof of Dejean's conjecture*; [Pansiot 1984](https://doi.org/10.1016/0166-218x(84)90006-4), *A propos d'une conjecture de F. Dejean sur les répétitions dans les mots*; [Vandeth 2000](https://doi.org/10.1016/s0304-3975(98)00227-8), *Sturmian words and words with a critical exponent*; [Mohammad-Noori & Currie 2006](https://doi.org/10.1016/j.ejc.2005.11.005), *Dejean's conjecture and Sturmian words*


### Infinite Words, Finite Factors, Reversals, and Bifix-Free Enumeration

`PaperLib.Combinatorics.Words.Bifix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/Bifix.lean) · 101 public theorems · 10 definitions · 960 lines

This module develops finite prefixes, contiguous slices, and finite factors of right-infinite words `ℕ → α`, palindromes and reversible factors in finite and right-infinite words, proper bifixes (nonempty proper borders) and shortest bifix-free border decompositions of finite words `List α`, and Nielsen's central-letter insertion recurrence enumerating bifix-free words of length `ℓ` over a finite alphabet.

**Main declarations**

- `List.infPrefix`, `List.infSlice`, `List.IsFactorOfInf`: length-`n` prefixes, contiguous slices, and finite factors of right-infinite words `w : ℕ → α`.
- `List.IsReversibleFactor`, `List.IsReversibleFactorOfInf`: predicates asserting that both `u` and `u.reverse` occur as factors of a finite or infinite word.
- `List.IsProperBifix`, `List.IsBifixFree`: proper bifixes (`u ≠ []`, `u.length < w.length`, `u <+: w`, `u <:+ w`) and bifix-free words, with unique shortest proper bifix and unique bifix-free border decomposition `w = u ++ m ++ u`.
- `List.wordsOfLength`, `List.bifixFreeWords`, `List.bifixFreeCount`: finite sets of words and bifix-free words of length `ℓ`, recurrence sequence `a_ℓ^(q)`, central insertion `List.isBifixFree_insert_middle_iff`, and exact cardinality recurrences.

**Sources**: [Salomaa & Soittola 1978](https://doi.org/10.1007/978-1-4612-6264-0), *Automata-Theoretic Aspects of Formal Power Series*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Nielsen 1973](https://doi.org/10.1109/tit.1973.1055065), *A note on bifix-free sequences (Corresp.)*; [Schützenberger 1966](https://doi.org/10.1016/s0021-9800(66)80015-7), *On a question concerning certain free submonoids*; [Chee, Kiah, Purkayastha & Chengmin Wang 2013](https://doi.org/10.1109/tit.2013.2252952), *Cross-Bifix-Free Codes Within a Constant Factor of Optimality*


### Binary Weighted Word Length, Adjacent 01-Pairs, and Finset Partitions

`PaperLib.Combinatorics.Words.BinaryWeightedLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/BinaryWeightedLength.lean) · 97 public theorems · 7 definitions · 940 lines

This module develops binary letter multiplicities (`false` representing `0` and `true` representing `1`), the $(2, 1)$-weighted length $2 N_0(\alpha) + N_1(\alpha)$, the adjacent `(0, 1)` subword counter `List.countZeroOnePairs`, and finite enumeration sets of binary words indexed by length, exact letter counts, and weighted length.

**Main declarations**

- `List.binaryZeroCount`, `List.binaryOneCount`, `List.weightedLength`: counts of `false` and `true` letters and the $(2, 1)$-weighted length on `List Bool`, with evaluation, concatenation, reversal, replication, `dropLast`/`getLast`, and rightmost-`false` block decomposition.
- `List.countZeroOnePairs`: count of adjacent `(false, true)` occurrences in a binary word, with recursive unfolding lemmas, append formulas at `[false]` and `[true]`, replicate vanishing, and upper bounds by `binaryZeroCount` and `binaryOneCount`.
- `List.binaryWordsOfLength`: inductive finite set of binary words of length `n`, with membership characterization, cardinality `2 ^ n`, prefix/suffix sum recurrences, and fiber decomposition by letter counts.
- `List.binaryWordsOfCounts`: finite set of binary words with exact counts `(n₀, n₁)`, with membership characterization, binomial cardinality `(n₀ + n₁).choose n₀`, trailing-letter decomposition, trailing-`true` bijection, and rightmost-`false` block sum identity.
- `List.binaryWordsOfWeightedLength`: finite set of binary words of weighted length `k`, with membership characterization, fiber decomposition into `binaryWordsOfCounts`, Fibonacci prefix recurrence, and exact cardinality `Nat.fib (k + 1)`.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Kurmaev 2011](https://doi.org/10.1109/tit.2011.2145490), *Constant-Weight and Constant-Charge Binary Run-Length Limited Codes*; [Apostolico, Landau & Skiena 1999](https://doi.org/10.1006/jcom.1998.0493), *Matching for Run-Length Encoded Strings*; [Ruskey, Sawada & Williams 2012](https://doi.org/10.1137/100808782), *De Bruijn Sequences for Fixed-Weight Binary Strings*; [Richmond & Shallit 2009](https://doi.org/10.37236/161), *Counting Abelian Squares*


### Binomial Coefficients of Words, $k$-Binomial Equivalence, and $k$-Binomial Complexity

`PaperLib.Combinatorics.Words.BinomialEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/BinomialEquiv.lean) · 48 public theorems · 7 definitions · 805 lines

This module develops the scattered-subword binomial coefficient $\binom{u}{v}$ of finite words $u, v \in \alpha^*$, the $k$-binomial equivalence relation $u \sim_k v$ (bridging abelian equivalence at $k = 1$ and word equality at $k = \infty$), the $k$-binomial complexity function $b_{\mathbf{w}, k}(n)$ of a one-sided infinite word $\mathbf{w} : \mathbb{N} \to \alpha$, and the fundamental identities of Rigo and Salimov (2015).

**Main declarations**

- `List.wordBinom`: scattered-subword binomial coefficient $\binom{u}{v}$ defined recursively by $\binom{u}{\varepsilon} = 1$, $\binom{\varepsilon}{a v} = 0$, and $\binom{a u}{b v} = \binom{u}{b v} + \delta_{a,b} \binom{u}{v}$.
- `List.wordBinom_eq_card_subwordEmbedding`: equivalence with the cardinality of `SubwordEmbedding (toSubword v) (toSubword u)`, showing $\binom{u}{v}$ counts strictly increasing index embeddings matching $v$ inside $u$.
- `List.wordBinom_cons_cons`, `List.wordBinom_concat_concat`, `List.wordBinom_append`, `List.wordBinom_singleton`, `List.wordBinom_pair_self`, `List.wordBinom_pair_append`, `List.wordBinom_eq_zero_of_lt`: Pascal recurrences, Vandermonde concatenation convolution, single-letter count identity, and pair formulas.
- `List.BinomialEquiv`, `List.binomialEquivSetoid`: $k$-binomial equivalence $u \sim_k v$ ($\binom{u}{x} = \binom{v}{x}$ for all $x$ with $|x| \le k$), equivalence relation, length preservation, abelian equivalence characterization at $k = 1$, monotonicity in $k$, and concatenation congruence / cancellation (`binomialEquiv_append_right_iff`, `binomialEquiv_append_left_iff`, `not_binomialEquiv_append_of_lt`).
- `List.parikhVector`: Parikh vector $\Psi(u) : \alpha \to \mathbb{N}$ given by letter counts, with `binomialEquiv_one_iff_parikhVector_eq`.
- `List.extendedParikhVector`: extended Parikh vector $\Psi_k(u)$ assigning $\binom{u}{x}$ to every word $x$ of length at most $k$, with `binomialEquiv_iff_extendedParikhVector_eq`.
- `InfiniteWord.binomialComplexity`: $k$-binomial complexity $b_{\mathbf{w}, k}(n) = \#(\mathcal{F}_{\mathbf{w}}(n) / {\sim_k}) = \#\{\Psi_k(u)\}$.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Lejeune, Leroy & Rigo 2019](https://doi.org/10.1007/978-3-030-24886-4_21), *Computing the k-binomial Complexity of the Thue–Morse Word*; [Lejeune, Rigo & Rosenfeld 2020](https://doi.org/10.1142/s0218196720500459), *The binomial equivalence classes of finite words*; [Lejeune, Rigo & Rosenfeld 2019](https://doi.org/10.1016/j.aam.2019.101947), *Templates for the k-binomial complexity of the Tribonacci word*; [Lü, Chen, Wen & Wu 2023](https://doi.org/10.1016/j.tcs.2023.114342), *On the 2-binomial complexity of the generalized Thue–Morse words*


### Word Morphisms, Block Substitutions, and Conjugated Fixed Points

`PaperLib.Combinatorics.Words.BlockSubstitution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/BlockSubstitution.lean) · 76 public theorems · 32 definitions · 1,093 lines

Formal-language symmetry predicates, infinite block-concatenation streams on `ℕ → α`, divisible-length and even-length submonoids of `FreeMonoid α`, prolongable word morphisms and their unique pure morphic fixed points, two-block and `k`-block substitutions, morphism conjugation, the conjugated fixed-point theorem, and binary separation witnesses.

**Main declarations**

- `List.IsReversalInvariant`, `List.IsMapInvariant`: language symmetry predicates.
- `InfiniteWord.ConcatStreamsTo`: infinite block concatenation to `ℕ → α`, uniqueness, non-empty block simplification, and uniform block-length slice characterization.
- `FreeMonoid.multLengthSubmonoid`, `FreeMonoid.evenLengthSubmonoid`, `FreeMonoid.mapsTo_evenLengthSubmonoid_iff`, `FreeMonoid.mapsTo_multLengthSubmonoid_of_mod_eq`, `FreeMonoid.IsInfiniteFixedPoint`, `FreeMonoid.IsProlongableAt`, `FreeMonoid.morphicFixedPoint`.
- `FreeMonoid.BlockSubst`, `FreeMonoid.TwoBlockSubst`, `FreeMonoid.BlockSubst.twoBlockEquiv`: `eval`, `IsStable` / `IsTwoBlockStable`, `restrictStable`, `compStable`, `ofMorphism`, `IsConjugatedTo`, `IsInfiniteFixedPoint`, and `IsConjugatedTo.isInfiniteFixedPoint`.
- `FreeMonoid.TwoBlockSubst.cantorTwoBlockSubst`, `FreeMonoid.TwoBlockSubst.boundedSeedTwoBlockSubst`: non-stable conjugated fixed-point witness and bounded-seed sharpness counterexample on `Fin 2`.

**Sources**: [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems - Spectral Analysis*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Sajo 1984](https://doi.org/10.1016/0166-218x(84)90102-1), *On subword complexity functions*; [Frid 1998](https://doi.org/10.25596/jalc-1998-029), *On the Frequency of Factors in a D0L Word*; [Mignosi 1989](https://doi.org/10.1016/0304-3975(89)90046-7), *Infinite words with linear subword complexity*; [Klouda & Starosta 2015](https://doi.org/10.1016/j.jda.2015.03.006), *An algorithm for enumerating all infinite repetitions in a D0L-system*


### Block Substitutions, Arithmetic Subsequences, Symmetries, and Critical Exponents

`PaperLib.Combinatorics.Words.BlockSubstitution.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/BlockSubstitution/Basic.lean) · 72 public theorems · 16 definitions · 1,096 lines

This module develops the general theory of `p`-`q`-block substitutions over an arbitrary (possibly infinite) alphabet `α`, their truncated finite-word expansions, infinite-sequence actions, fixed points, equivalence at `p = 1` with `TauCeti.UniformMorphism`, letterwise intertwinings, `r`-fold block inflation and `r`-block decimation, and Dekking's theorem that arithmetic subsequences `n ↦ x (r * n)` of fixed points of `p`-`q`-block substitutions are letter-to-letter codings of fixed points of `p`-`q`-block substitutions.

**Main declarations**

- `PaperLib.InfiniteWord.infSlice_eq_list_infSlice`, `PaperLib.InfiniteWord.mem_oneSidedWordFactors_iff_isFactorOfInf`: bridge lemmas identifying `InfiniteWord.infSlice` and `InfiniteWord.oneSidedWordFactors` with `List.infSlice` and `List.IsFactorOfInf`.
- `PaperLib.InfiniteWord.BlockSubst`: `p`-`q`-block substitutions over an alphabet `α`, with `wordRule`, truncated word expansion `expandTrunc`, infinite-sequence action `applySeq`, fixed-point predicate `IsFixedPoint`, and equivalence `oneEquivUniformMorphism` with `TauCeti.UniformMorphism`.
- `PaperLib.InfiniteWord.BlockSubst.Intertwines`, `PaperLib.InfiniteWord.BlockSubst.inflate`, `PaperLib.InfiniteWord.BlockSubst.decimate`, `PaperLib.InfiniteWord.IsBlockSubstCoding`: semiconjugacies, `r`-fold inflation, `r`-block decimation, Dekking's arithmetic subsequence theorem `PaperLib.InfiniteWord.BlockSubst.IsFixedPoint.isBlockSubstCoding_mul`, `p * q`-prefix uniqueness `PaperLib.InfiniteWord.BlockSubst.IsFixedPoint.eq_of_lt_of_infPrefix_eq`, countability `PaperLib.InfiniteWord.countable_setOf_isBlockSubstCoding`, and Cantor non-existence `PaperLib.InfiniteWord.exists_not_isBlockSubstCoding_bool`.
- `PaperLib.InfiniteWord.IsReversalInvariant`, `PaperLib.InfiniteWord.IsMapInvariant`, `PaperLib.InfiniteWord.IsBitComplInvariant`, `PaperLib.InfiniteWord.HasWordFrequency`: infinite-word factor symmetries and limiting factor frequencies, window normalization `PaperLib.InfiniteWord.hasWordFrequency_iff_tendsto_window`, binary right-extension additivity `PaperLib.InfiniteWord.HasWordFrequency.bool_append_add`, and positivity under uniform recurrence `PaperLib.InfiniteWord.HasWordFrequency.pos_of_isUniformlyRecurrentOneSided`.
- `PaperLib.InfiniteWord.HasWordPeriod`, `PaperLib.InfiniteWord.criticalExponent`: finite-word periods and infinite-word critical exponent in `ENNReal`, integer-power bounds, `PaperLib.InfiniteWord.criticalExponent_const`, and `PaperLib.InfiniteWord.criticalExponent_thueMorse`.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Berthé, Ferenczi, Mauduit & Siegel 2002](https://doi.org/10.1007/b13861), *Substitutions in Dynamics, Arithmetics and Combinatorics*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Dekking 1982](https://doi.org/10.1016/0001-8708(82)90066-4), *Recurrent sets*; [Akiyama, Frougny & Sakarovitch 2008](https://doi.org/10.1007/s11856-008-1056-4), *Powers of rationals modulo 1 and rational base number systems*


### Rational Base Numeration Systems, Akiyama–Frougny–Sakarovitch Expansions, and Sesquinary Parity

`PaperLib.Combinatorics.Words.BlockSubstitution.RationalBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/BlockSubstitution/RationalBase.lean) · 88 public theorems · 22 definitions · 1,113 lines

Flags: 2 formalization caveats

For integers $1 \le q < p$, every natural number $n \in \mathbb{N}$ admits a canonical finite expansion in rational base $p / q$ produced by iterating the step map $n \mapsto q \lfloor n / p \rfloor$ (`PaperLib.Nat.ratBaseStep`) and recording remainders $n \bmod p$ over the digit alphabet $\{0, 1, \dots, p - 1\}$ (`PaperLib.Nat.ratBaseDigits` least significant digit first, `PaperLib.Nat.ratBaseWord` most significant digit first). When $\gcd(p, q) = 1$, this expansion is the unique representation of $n$ as a finite or summable power series $\sum_{i \ge 0} d_i (p / q)^i$ with digits $d_i \in \{0, \dots, p - 1\}$ (up to leading zeros in most-significant-first words or vanishing high-order series terms).

**Main declarations**

- **Step map, canonical digits, words, and rational evaluation**: `PaperLib.Nat.ratBaseStep`, `PaperLib.Nat.ratBaseStep_lt`, `PaperLib.Nat.iterate_ratBaseStep_eq_zero_of_le`, `PaperLib.Nat.ratBaseDigits`, `PaperLib.Nat.ratBaseDigits_of_pos`, `PaperLib.Nat.ratBaseDigits_mul_add`, `PaperLib.Nat.lt_of_mem_ratBaseDigits`, `PaperLib.Nat.getLast?_ratBaseDigits_ne_zero`, `PaperLib.Nat.ratBaseDigits_one_right`, `PaperLib.Nat.ratBaseWord`, `PaperLib.Nat.head?_ratBaseWord_ne_zero`, `PaperLib.Nat.ratBaseEval`, `PaperLib.Nat.ratBaseEval_append`, `PaperLib.Nat.ratBaseEval_eq_sum`, `PaperLib.Nat.ratBaseWordEval`, `PaperLib.Nat.ratBaseWordEval_dropWhile_zero`, `PaperLib.Nat.ratBaseWordEval_eq_sum`.
- **Existence, real series form, coprime uniqueness, and AFS expansions**: `PaperLib.Nat.ratBaseEval_ratBaseDigits`, `PaperLib.Nat.ratBaseWordEval_ratBaseWord`, `PaperLib.Nat.ratBaseCoeff`, `PaperLib.Nat.summable_ratBaseCoeff`, `PaperLib.Nat.tsum_ratBaseCoeff`, `PaperLib.Nat.eq_ratBaseDigits_of_ratBaseEval_eq`, `PaperLib.Nat.dropWhile_eq_ratBaseWord_of_ratBaseWordEval_eq`, `PaperLib.Nat.eq_ratBaseCoeff_of_tsum_eq`, `PaperLib.Nat.exists_ne_ratBaseDigits_of_not_coprime_four_two`, `PaperLib.Nat.afsRatBaseDigits`, `PaperLib.Nat.afsRatBaseWord`, `PaperLib.Nat.afsRatBaseEval`, `PaperLib.Nat.afsRatBaseWordEval`, `PaperLib.Nat.afsRatBaseCoeff`, `PaperLib.Nat.afsRatBaseEval_afsRatBaseDigits`, `PaperLib.Nat.afsRatBaseWordEval_afsRatBaseWord`, `PaperLib.Nat.afsRatBaseEval_eq_sum`, `PaperLib.Nat.summable_afsRatBaseCoeff`, `PaperLib.Nat.tsum_afsRatBaseCoeff`, `PaperLib.Nat.eq_afsRatBaseDigits_of_afsRatBaseEval_eq`, `PaperLib.Nat.dropWhile_eq_afsRatBaseWord_of_afsRatBaseWordEval_eq`, `PaperLib.Nat.eq_afsRatBaseCoeff_of_tsum_eq`.
- **Digit sums, shift identity, Thue–Morse parity, and sesquinary dyadic witnesses**: `PaperLib.Nat.ratBaseDigitSum`, `PaperLib.Nat.ratBaseDigitSum_mul_add`, `PaperLib.Nat.ratBaseDigitSum_one_right`, `PaperLib.Nat.ratBaseDigitSum_pow_mul_add`, `PaperLib.Nat.ratBaseThueMorse`, `PaperLib.Nat.ratBaseThueMorse_mul_add`, `PaperLib.Nat.ratBaseThueMorse_two_one`, `PaperLib.Nat.sesquinaryDigits`, `PaperLib.Nat.sesquinaryWord`, `PaperLib.Nat.sesquinaryDigitSum`, `PaperLib.Nat.sesquinaryThueMorse`, `PaperLib.Nat.afsSesquinaryDigits`, `PaperLib.Nat.afsSesquinaryWord`, `PaperLib.Nat.afsSesquinaryDigitSum`, `PaperLib.Nat.afsSesquinaryThueMorse`, `PaperLib.Nat.exists_sesquinaryDigitSum_two_pow_mul_odd`, `PaperLib.Nat.exists_sesquinaryThueMorse_two_pow_mul_true`.

**Sources**: [Berthé, Ferenczi, Mauduit & Siegel 2002](https://doi.org/10.1007/b13861), *Substitutions in Dynamics, Arithmetics and Combinatorics*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Akiyama, Frougny & Sakarovitch 2008](https://doi.org/10.1007/s11856-008-1056-4), *Powers of rationals modulo 1 and rational base number systems*; [Dekking 1982](https://doi.org/10.1016/0001-8708(82)90066-4), *Recurrent sets*


### Rational-Base Block Substitutions, Sesquinary Thue–Morse Properties, and Open Problems

`PaperLib.Combinatorics.Words.BlockSubstitution.Sesquinary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/BlockSubstitution/Sesquinary.lean) · 43 public theorems · 10 definitions · 613 lines

Flags: states conjecture(s)

For integers $1 \le q < p$, the rational-base digit-sum sequence `PaperLib.Nat.ratBaseDigitSum p q` is the unique right-infinite sequence on $\mathbb{N}$ starting at $0$ that is fixed by the $q$-$p$-block substitution `PaperLib.Nat.ratBaseDigitSumSubst p q` sending $(a_0, \dots, a_{q-1})$ to $(a_0, a_0 + 1, \dots, a_0 + p - 1)$. Reducing modulo $2$ intertwines `ratBaseDigitSumSubst p q` with the binary $q$-$p$-block substitution `PaperLib.Nat.ratBaseThueMorseSubst p q`, exhibiting `PaperLib.Nat.ratBaseThueMorse p q` as a binary block-substitution fixed point.

**Main declarations**

- `PaperLib.Nat.ratBaseDigitSumSubst`, `PaperLib.Nat.isFixedPoint_ratBaseDigitSumSubst`, `PaperLib.Nat.eq_ratBaseDigitSum_iff_isFixedPoint`: the $q$-$p$-block substitution on $\mathbb{N}$ and its unique fixed-point characterization of `PaperLib.Nat.ratBaseDigitSum p q`.
- `PaperLib.Nat.ratBaseThueMorseSubst`, `PaperLib.Nat.intertwines_ratBaseDigitSumSubst_ratBaseThueMorseSubst`, `PaperLib.Nat.isFixedPoint_ratBaseThueMorseSubst`: the binary $q$-$p$-block substitution intertwined by parity modulo $2$.
- `PaperLib.Nat.sesquinarySumSubst`, `PaperLib.Nat.sesquinaryThueMorseSubst`, `PaperLib.Nat.eq_sesquinaryDigitSum_iff_isFixedPoint`, `PaperLib.Nat.isFixedPoint_sesquinaryThueMorseSubst`, `PaperLib.Nat.isFixedPoint_sesquinaryThueMorseSubst_iff`: sesquinary $2$-$3$-block substitutions, explicit length-$2$ block evaluations, and complete fixed-point classification.
- `PaperLib.Nat.isBitComplInvariant_sesquinaryThueMorse`, `PaperLib.Nat.infSlice_sesquinaryThueMorse_eighteen_fifteen`, `PaperLib.Nat.isFactorOfInf_replicate_five_sesquinaryThueMorse`, `PaperLib.Nat.five_le_criticalExponent_sesquinaryThueMorse`: mirror invariance of `PaperLib.Nat.sesquinaryThueMorse`, explicit fifth-power factor `(101)^5` at offset $18$, and lower bound $5 \le E(x_{3/2})$.
- `PaperLib.Nat.DekkingSesquinaryReversalConjecture`, `PaperLib.Nat.DekkingSesquinaryUniformRecurrenceConjecture`, `PaperLib.Nat.DekkingSesquinaryFrequencyConjecture`, `PaperLib.Nat.DekkingSesquinaryFrequencyMirrorConjecture`, `PaperLib.Nat.DekkingSesquinaryFrequencyReversalConjecture`, `PaperLib.Nat.ShallitSesquinaryCriticalExponentConjecture`: open conjectures of Dekking and Shallit on `PaperLib.Nat.sesquinaryThueMorse` and their unconditional structural implications.

**Literature-linked results**

- *conjecture, exact match* — Formulates Dekking's open conjecture that the set of finite factors of the sesquinary (base 3/2) Thue-Morse sequence is closed under word reversal. (1 declaration; Dekking 2023; Akiyama, Frougny & Sakarovitch 2008)
- *conjecture, exact match* — Formulates Dekking's open conjecture that the sesquinary (base 3/2) Thue-Morse sequence is uniformly recurrent. (1 declaration; Dekking 2023; Akiyama, Frougny & Sakarovitch 2008)
- *conjecture, exact match* — Formulates Dekking's open conjecture that every finite factor of the sesquinary (base 3/2) Thue-Morse sequence admits a well-defined limiting factor frequency. (1 declaration; Dekking 2023; Akiyama, Frougny & Sakarovitch 2008)
- *conjecture, exact match* — Formulates Dekking's open conjecture that complementary (mirror) factors have equal limiting frequencies in the sesquinary Thue-Morse sequence. (1 declaration; Dekking 2023; Akiyama, Frougny & Sakarovitch 2008)
- *conjecture, exact match* — Formulates Dekking's open conjecture that every finite factor and its reversal share the same limiting frequency in the sesquinary Thue-Morse sequence. (1 declaration; Dekking 2023; Akiyama, Frougny & Sakarovitch 2008)
- *conjecture, close match* — Formulates Shallit's open conjecture on the exact critical exponent of the sesquinary (base 3/2) Thue-Morse sequence. (1 declaration; Dekking 2023; Akiyama, Frougny & Sakarovitch 2008)

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Dekking 2023](https://doi.org/10.48550/arxiv.2301.13563), *The Thue-Morse sequence in base 3/2*; [Akiyama, Frougny & Sakarovitch 2008](https://doi.org/10.1007/s11856-008-1056-4), *Powers of rationals modulo 1 and rational base number systems*


### Bounded-Period-Free Words and the Chee–Gabrys–Kiah–Yaakobi Density Bound

`PaperLib.Combinatorics.Words.BoundedPeriodFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/BoundedPeriodFree.lean) · 14 public theorems · 2 definitions · 288 lines

This module develops $(\ell, t)$-bounded-period-free words (`List.IsBoundedPeriodFree`) and the associated block set $R_\alpha(n, \ell, t)$ (`Set.boundedPeriodFreeSet`), proving basic structural properties (minimal-period characterization, monotonicity, factor closure, and short-word inclusion) together with the Chee–Gabrys–Kiah–Yaakobi upper bound on the complement cardinality and lower bound $|R_\alpha(n, \ell, t)| \ge 2^{n - 1}$ for binary alphabets when $t \ge \lceil \log_2 n \rceil + \ell + 1$.

**Main declarations**

- `List.IsBoundedPeriodFree`, `List.isBoundedPeriodFree_def`, `List.isBoundedPeriodFree_iff`, `List.isBoundedPeriodFree_iff_minimalPeriod`, `List.IsBoundedPeriodFree.mono`, `List.IsBoundedPeriodFree.infix`, `List.isBoundedPeriodFree_of_length_le`, `List.isBoundedPeriodFree_zero`: bounded-period-free words and structural closure.
- `Set.boundedPeriodFreeSet`, `Set.boundedPeriodFreeSet_def`, `Set.mem_boundedPeriodFreeSet_iff`, `Set.boundedPeriodFreeSet_subset_of_le`: length-$n$ bounded-period-free block sets.
- `Set.ncard_boundedPeriodFreeSetCompl_le`, `Set.ncard_boundedPeriodFreeSet_ge`: the Chee–Gabrys–Kiah–Yaakobi complement bound and density bound $|R_\alpha(n, \ell, t)| \ge 2^{n - 1}$.
- `List.isBoundedPeriodFree_bool_witness`, `Set.ncard_boundedPeriodFreeSet_ge_sharpness`: positive, negative, and threshold-sharpness `Bool` witnesses.

**Sources**: [van Lint & van der Geer 1988](https://doi.org/10.1007/978-3-0348-9286-5), *Introduction to Coding Theory and Algebraic Geometry*; [Golomb 2014](https://doi.org/10.1142/9361), *Shift Register Sequences*; [Kurmaev 2011](https://doi.org/10.1109/tit.2011.2145490), *Constant-Weight and Constant-Charge Binary Run-Length Limited Codes*; [Guruswami & Li 2018](https://doi.org/10.1109/tit.2018.2876861), *Polynomial Time Decodable Codes for the Binary Deletion Channel*; [Chee, Kiah, Purkayastha & Chengmin Wang 2013](https://doi.org/10.1109/tit.2013.2252952), *Cross-Bifix-Free Codes Within a Constant Factor of Optimality*


### Word Conjugacy, Burrows–Wheeler Transform, and Perfectly Clustering Words

`PaperLib.Combinatorics.Words.BurrowsWheeler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/BurrowsWheeler.lean) · 46 public theorems · 4 definitions · 819 lines

This module develops rotational $\gcd$ closure, finite cyclic conjugacy classes, conjugacy uniqueness and functoriality for Lyndon words (`List.IsLyndon` from `PaperLib.Combinatorics.Words.Lyndon`), the Burrows–Wheeler matrix and transform, and perfectly clustering words over arbitrary and linearly ordered alphabets (reusing `List.wordPow`, `List.isRotated_iff_exists_append`, and `List.IsPrimitive.isRotated` from `PaperLib.Combinatorics.Words.Primitivity`) under standard Lean axioms.

**Main declarations**

- `List.rotate_gcd_eq_self`: rotational $\gcd$ closure for invariant cyclic shifts.
- `List.conjugacyClass`, `List.mem_conjugacyClass_iff`, `List.conjugacyClass_eq_of_isRotated`, `List.isPrimitive_iff_card_conjugacyClass`: finite conjugacy classes and cardinality characterization $|C(w)| = |w|$ of primitive words.
- `List.IsLyndon.le_of_isRotated`, `List.eq_of_isLyndon_of_isRotated`, `List.existsUnique_isLyndon_of_isPrimitive`, `List.IsLyndon.map_of_strictMono`, `List.isLyndon_map_orderIso_iff`: conjugacy minimality and uniqueness of Lyndon representatives in primitive conjugacy classes, and preservation under strictly monotone maps and order isomorphisms.
- `List.burrowsWheelerMatrix`, `List.burrowsWheeler`, `List.burrowsWheeler_eq_ofFn_sort`, `List.length_burrowsWheeler`, `List.perm_burrowsWheeler`, `List.count_burrowsWheeler`, `List.abelianVector_burrowsWheeler`, `List.mem_burrowsWheeler_iff`, `List.burrowsWheelerMatrix_eq_of_isRotated`, `List.burrowsWheeler_eq_of_isRotated`: Burrows–Wheeler matrix and transform, sorting formula, abelian invariance, and conjugacy invariance.
- `List.IsPerfectlyClustering`, `List.isPerfectlyClustering_iff_burrowsWheeler_eq_reverse_lexNormalForm`, `List.isPerfectlyClustering_iff_forall_rotate_lt`, `List.isPerfectlyClustering_iff_of_isRotated`, `List.burrowsWheeler_map_orderIso`, `List.isPerfectlyClustering_map_orderIso_iff`, `List.burrowsWheeler_map_of_strictAnti`, `List.isPerfectlyClustering_map_iff_of_strictAnti`, `List.IsPerfectlyClustering.le_of_rotate_head_lt`, `List.IsPerfectlyClustering.le_of_infix_pair`, `List.burrowsWheeler_witness_fin3`: perfectly clustering words, reversed-normal-form and pairwise-rotation characterizations, conjugacy invariance, order-preserving and order-reversing alphabet symmetries, cyclic and contiguous $2$-factor anti-inversion, and a concrete ternary witness.

**Sources**: [Navarro 2016](https://doi.org/10.1017/cbo9781316588284), *Compact Data Structures*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Mantaci, Restivo, Rosone & Sciortino 2007](https://doi.org/10.1016/j.tcs.2007.07.014), *An extension of the Burrows–Wheeler Transform*; [Mantaci, Restivo & Sciortino 2003](https://doi.org/10.1016/s0020-0190(02)00512-4), *Burrows–Wheeler transform and Sturmian words*; [Restivo & Rosone 2010](https://doi.org/10.1016/j.tcs.2010.11.040), *Balancing and clustering of words in the Burrows–Wheeler transform*; [Restivo & Rosone 2009](https://doi.org/10.1016/j.tcs.2009.03.008), *Burrows–Wheeler transform and palindromic richness*


### Christoffel Words, Central Palindromes, and Mechanical Sturmian Words

`PaperLib.Combinatorics.Words.Christoffel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/Christoffel.lean) · 77 public theorems · 13 definitions · 985 lines

This module develops the (under standard Lean axioms) combinatorics of binary Christoffel words, central palindromes, cyclic shifts, periodic extensions, prefix surplus series, and mechanical Sturmian words over `Bool` (`false` representing $0$ and `true` representing $1$), following Berstel--Lauve--Reutenauer--Saliola (*Combinatorics on Words: Christoffel Words and Repetitions in Words*, 2009) and Dance--Silander (2019).

**Main declarations**

- `List.countTrue`, `List.cyclicShift`, `List.IsPrimitive`, `List.periodicWord`, `List.prefixCount`: binary word weight $|w|_1$, cyclic shifts, word primitivity, periodic extensions of nonempty words, and finite prefix `1`-counts of infinite binary words.
- `List.lowerChristoffel`, `List.upperChristoffel`, `List.centralWord`: lower and upper Christoffel words of slope $b / a$ (length $a + b$ with $a$ zeros and $b$ ones) and the central word $p$ of length $a + b - 2$.
- `List.length_lowerChristoffel`, `List.countTrue_lowerChristoffel`, `List.lowerChristoffel_eq_false_append_central_append_true`, `List.centralWord_reverse`, `List.palindrome_centralWord`, `List.upperChristoffel_eq_true_append_central_append_false`, `List.isCyclicShift_lowerChristoffel_one_zero_central`, `List.isCyclicShift_lowerChristoffel_zero_one_central`, `List.isPrimitive_of_coprime_length_countTrue`, `List.isPrimitive_lowerChristoffel`, `List.lowerChristoffel_primitive`: structural factorizations, the central palindrome theorem, conjugacy of $10p$ and $01p$, and primitivity for coprime positive $(a, b)$.
- `List.prefixSurplus`, `List.prefixSurplusReal`, `List.prefixSurplus_periodic_one_zero_zero_one`, `List.discounted_prefixSurplusReal_periodic_one_zero_zero_one`, `List.prefixSurplus_one_zero_zero_one_tail`, `List.discounted_prefixSurplusReal_one_zero_zero_one_tail`, `List.prefixSurplus_all_one_zero_all_one`, `List.discounted_prefixSurplusReal_all_one_zero_all_one`: integer and real prefix-surplus functionals and their exact discounted Abelian generating series.
- `List.lowerSturmian`, `List.upperSturmian`, `List.characteristicSturmian`, `List.prefixCount_lowerSturmian`, `List.abs_prefixCount_lowerSturmian_sub_mul_le_one`, `List.lowerSturmian_balance`, `List.lowerSturmian_zero`, `List.upperSturmian_zero`, `List.lowerSturmian_succ_eq_upperSturmian_succ`: lower, upper, and characteristic mechanical Sturmian words, exact prefix count $\lfloor n \alpha \rfloor$, discrepancy bound $\le 1$, factor $1$-balance, and coincidence on positive indices for irrational slopes.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [de Luca 1997](https://doi.org/10.1016/s0304-3975(96)00310-6), *Sturmian words: structure, combinatorics, and their arithmetics*; [de Luca & Mignosi 1994](https://doi.org/10.1016/0304-3975(94)00035-h), *Some combinatorial properties of Sturmian words*; [Berstel & de Luca 1997](https://doi.org/10.1016/s0304-3975(96)00101-6), *Sturmian words, Lyndon words and trees*; [Droubay & Pirillo 1999](https://doi.org/10.1016/s0304-3975(97)00188-6), *Palindromes and Sturmian words*


### Superadditivity of Longest Common Subsequences and the Chvátal–Sankoff Constant

`PaperLib.Combinatorics.Words.ChvatalSankoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/ChvatalSankoff.lean) · 34 public theorems · 2 definitions · 472 lines

Flags: 1 formalization caveat

This module develops the reversal symmetry, suffix dynamic-programming recurrence, one-step increment bounds, and concatenation superadditivity of `List.lcsLength` over an arbitrary alphabet with decidable equality, followed by the uniform expected longest common subsequence length `List.expectedLcsLength` over a finite alphabet and the existence and variational characterization of the Chvátal–Sankoff asymptotic constant `List.chvatalSankoffConstant` via Fekete's subadditive limit lemma (V. Chvátal and D. Sankoff, *J. Appl. Probab.* 12(2), 306–315, 1975; J. M. Steele, *Probability Theory and Combinatorial Optimization*, SIAM, 1997, Chapter 1).

**Main declarations**

- `List.lcsLength_mono`, `List.lcsLength_le_cons_left`, `List.lcsLength_le_cons_right`, `List.lcsLength_cons_left_le_succ`, `List.lcsLength_cons_right_le_succ`: subsequence monotonicity and head-extension bounds for `List.lcsLength`.
- `List.lcsLength_reverse`, `List.lcsLength_append_singleton`, `List.lcsLength_le_append_left`, `List.lcsLength_le_append_right`, `List.lcsLength_append_singleton_left_le_succ`, `List.lcsLength_append_singleton_right_le_succ`, `List.lcsLength_append_left_le_add_length`, `List.lcsLength_append_right_le_add_length`: reversal invariance, suffix dynamic-programming recurrence, and suffix-extension Lipschitz bounds for `List.lcsLength`.
- `List.lcsLength_add_lcsLength_le_append`: concatenation superadditivity $\mathrm{LCS}(u_1, v_1) + \mathrm{LCS}(u_2, v_2) \le \mathrm{LCS}(u_1 ++ u_2, v_1 ++ v_2)$.
- `List.expectedLcsLength`, `List.expectedLcsLength_def`, `List.expectedLcsLength_zero`, `List.expectedLcsLength_nonneg`, `List.expectedLcsLength_le`, `List.expectedLcsLength_one`, `List.expectedLcsLength_add_le`, `List.subadditive_neg_expectedLcsLength`: uniform expected LCS length of two independent length-$n$ words over a finite alphabet, exact value $1 / |\alpha|$ at $n = 1$, and superadditivity in word length.
- `List.chvatalSankoffConstant`, `List.chvatalSankoffConstant_def`, `List.tendsto_expectedLcsLength_div_atTop`, `List.expectedLcsLength_div_le_chvatalSankoffConstant`, `List.chvatalSankoffConstant_eq_iSup`, `List.one_div_card_le_chvatalSankoffConstant`, `List.chvatalSankoffConstant_nonneg`, `List.chvatalSankoffConstant_le_one`: the Chvátal–Sankoff constant $\gamma(\alpha)$, convergence of $\mathbb{E}[\mathrm{LCS}(U, V)] / n \to \gamma(\alpha)$, supremum representation $\gamma(\alpha) = \sup_{n \ge 1} \mathbb{E}[\mathrm{LCS}_n] / n$, and alphabet-size bounds $1 / |\alpha| \le \gamma(\alpha) \le 1$.
- `List.chvatalSankoffConstant_of_subsingleton`, `List.expectedLcsLength_bool_one`, `List.half_le_chvatalSankoffConstant_bool`, `List.expectedLcsLength_bool_two`, `List.nine_sixteenths_le_chvatalSankoffConstant_bool`, `List.half_lt_chvatalSankoffConstant_bool`: exact evaluation $\gamma(\alpha) = 1$ on unary alphabets and strict superadditivity benchmarks over `Bool` ($\gamma(\mathrm{Bool}) \ge 9 / 16 > 1 / 2$).

**Sources**: [Steele 1997](https://doi.org/10.1137/1.9781611970029), *Probability Theory and Combinatorial Optimization*; [Romik 2014](https://doi.org/10.1017/cbo9781139872003), *The Surprising Mathematics of Longest Increasing Subsequences*; [Chvátal & Sankoff 1975](https://doi.org/10.2307/3212444), *Longest common subsequences of two random sequences*; [Alexander 1994](https://doi.org/10.1214/aoap/1177004903), *The Rate of Convergence of the Mean Length of the Longest Common Subsequence*; [Lueker 2009](https://doi.org/10.1145/1516512.1516519), *Improved bounds on the average length of longest common subsequences*; [Dančík & Paterson 1995](https://doi.org/10.1002/rsa.3240060408), *Upper bounds for the expected length of a longest common subsequence of two binary sequences*


### Circular String Attractors, Circular Subword Complexity, and Factor Coverages

`PaperLib.Combinatorics.Words.CircularAttractor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/CircularAttractor.lean) · 80 public theorems · 10 definitions · 1,184 lines

This module develops circular word combinatorics on finite words `w : List α` over an alphabet with `[DecidableEq α]`, extending linear string attractors (`List.IsStringAttractor`), linear subword complexity (`List.subwordComplexity`), and word conjugacy (`List.IsRotated`, `~r`):

1. **Circular subword sets and circular complexity**: `List.circularSubwordSet k u` and `List.circularComplexity k u`, characterizing distinct length-`k` factors across all cyclic rotations `u.rotate r`, proving monotonicity over `List.subwordSet` / `List.subwordComplexity`, cyclic conjugacy invariance, reversal symmetry, and injective letterwise map invariance.
2. **Circular factors and circular occurrence positions**: `List.circularFactors w`, `List.nonemptyCircularFactors w`, and $1$-based circular occurrence starting positions `List.circularOccPositions w x` ($\mathrm{Occ}^{\circ}_w(x) \subseteq [1, |w|]$).
3. **Circular factor coverages**: `List.circularFactorCoverage w x` ($\mathrm{Cov}^{\circ}_w(x) \subseteq [1, |w|]$) wrapping intervals modulo $|w|$, with containment of linear coverages, self-concatenation monotonicity (`x ++ x`), and singleton disjointness.
4. **Circular string attractors**: `List.IsCircularAttractor w Γ`, decidability over `List.nonemptyCircularFactors w`, `List.circularAttractors w`, `List.minCircularAttractorSize w` ($\gamma_{\circ}(w)$), and `List.smallestCircularAttractors w` ($\mathcal{A}_{\circ}(w)$).
5. **Comparison with linear string attractors**: the two-sided doubled-word bounds $\gamma_{\circ}(w) \le \gamma(ww) \le 2\gamma_{\circ}(w)$, together with concrete witnesses showing that circular and linear string attractors are incomparable on `w` itself.
6. **Symmetries and finite witnesses**: injective map invariance, word-reversal reflection, and concrete `List ℕ` witnesses.

**Main declarations**

- `List.circularSubwordSet`, `List.circularComplexity`: distinct length-`k` circular factors and their cardinality.
- `List.circularFactors`, `List.nonemptyCircularFactors`, `List.circularOccPositions`, `List.circularFactorCoverage`: circular factor finsets, $1$-based cyclic starting positions, and modulo-$|w|$ factor coverage intervals.
- `List.IsCircularAttractor`, `List.circularAttractors`, `List.minCircularAttractorSize`, `List.smallestCircularAttractors`: circular string attractor predicate, decidability, minimum circular attractor size, and optimal family.
- `List.minCircularAttractorSize_le_minAttractorSize_append_self`, `List.minAttractorSize_append_self_le_two_mul_minCircularAttractorSize`: two-sided comparison with linear string attractors of `w ++ w`.
- `List.isCircularAttractor_map_of_injective`, `List.isCircularAttractor_reverse_iff`, `List.minCircularAttractorSize_reverse`: letterwise map and word-reversal symmetries.

**Sources**: [Navarro 2016](https://doi.org/10.1017/cbo9781316588284), *Compact Data Structures*; [Golomb 2014](https://doi.org/10.1142/9361), *Shift Register Sequences*; [Kempa & Prezza 2018](https://doi.org/10.1145/3188745.3188814), *At the roots of dictionary compression: string attractors*; [Mantaci, Restivo, Romana et al. 2020](https://doi.org/10.1016/j.tcs.2020.11.006), *A combinatorial view on string attractors*; [Hegedüs & Nagy 2015](https://doi.org/10.1016/j.disc.2015.10.043), *On periodic properties of circular words*


### Circular Words, Factor Avoidance, Cyclic-Shift Divisibility, and Transfer-Matrix Traces

`PaperLib.Combinatorics.Words.CircularAvoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/CircularAvoidance.lean) · 34 public theorems · 8 definitions · 703 lines

This module develops the general combinatorial theory of circular words of length `n` over an alphabet `α` represented as functions `w : ZMod n → α`:

1. **Cyclic rotations, contiguous circular slices, and circular factor avoidance**: cyclic rotation `CircularWord.rotate`, length-`m` circular window extraction `CircularWord.slice`, single-factor and factor-set avoidance (`CircularWord.AvoidsFactor`, `CircularWord.AvoidsFactorSet`), and the finite set `CircularWord.avoidingFinset` of avoiding circular words over a finite alphabet.
2. **Cyclic-shift prime divisibility (Golomb–Vatter–Edlin–Zeilberger principle)**: for any prime `p` and any rotation-invariant family `S : Finset (ZMod p → α)`, `S.card` is congruent modulo `p` to the number of constant circular words in `S` (`CircularWord.card_modEq_card_const_of_rotate_mem`). Immediate corollaries include prime divisibility when no constant words belong to `S` (`CircularWord.prime_dvd_card_of_rotate_mem_of_const_notMem`), Golomb's combinatorial proof of Fermat's Little Theorem (`CircularWord.card_pow_prime_modEq`), and prime congruences and divisibility for circular factor avoidance (`CircularWord.card_avoidingFinset_prime_modEq`, `CircularWord.prime_dvd_card_avoidingFinset`, `CircularWord.prime_dvd_ncard_avoidsFactorSet`).
3. **Transfer-matrix closed-walk counting identity**: for any finite state space `Q` with decidable adjacency relation `adj : Q → Q → Prop`, the number of length-`n` closed directed walks `γ : ZMod n → Q` equals the trace of the `n`-th power of the adjacency matrix (`CircularWord.card_closedWalks_eq_trace_pow`), together with its integer-valued transfer-matrix corollary (`CircularWord.card_closedWalks_int_eq_trace_pow`).
4. **Concrete positive and negative sharpness witnesses**: binary circular words avoiding `{[0, 0, 0], [1, 1]}` have cardinality `3` at prime length `3` (`3 ∣ 3`) and cardinality `2` at composite length `4` (`¬ 4 ∣ 2`).

**Main declarations**

- `CircularWord.rotate`, `CircularWord.slice`, `CircularWord.AvoidsFactor`, `CircularWord.AvoidsFactorSet`, `CircularWord.avoidingFinset`: cyclic shifts, contiguous circular windows, circular factor avoidance, and the finite set of avoiding circular words.
- `CircularWord.card_modEq_card_const_of_rotate_mem`, `CircularWord.prime_dvd_card_of_rotate_mem_of_const_notMem`, `CircularWord.card_pow_prime_modEq`, `CircularWord.prime_dvd_card_pow_sub`, `CircularWord.card_avoidingFinset_prime_modEq`, `CircularWord.prime_dvd_card_avoidingFinset`, `CircularWord.prime_dvd_ncard_avoidsFactorSet`: cyclic-shift prime congruence, Golomb's combinatorial Fermat's Little Theorem, and prime divisibility for circular factor-avoiding words.
- `CircularWord.adjMatrix`, `CircularWord.closedWalks`, `CircularWord.card_closedWalks_eq_trace_pow`, `CircularWord.card_closedWalks_int_eq_trace_pow`: transfer-matrix adjacency matrix, closed directed walks indexed by `ZMod n`, and the exact trace-power counting identity over `ℕ` and `ℤ`.
- `CircularWord.card_avoidingFinset_binary_len_three`, `CircularWord.card_avoidingFinset_binary_len_four`, `CircularWord.not_four_dvd_card_avoidingFinset_binary_len_four`: concrete prime-length divisibility and composite-length sharpness witnesses.

**Sources**: [Golomb 2014](https://doi.org/10.1142/9361), *Shift Register Sequences*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Hegedüs & Nagy 2015](https://doi.org/10.1016/j.disc.2015.10.043), *On periodic properties of circular words*; [Currie & Fitzpatrick 2003](https://doi.org/10.1007/3-540-45005-x_28), *Circular Words Avoiding Patterns*; [Currie 2002](https://doi.org/10.37236/1671), *There Are Ternary Circular Square-Free Words of Length n for n >= 18*; [Shur 2010](https://doi.org/10.37236/412), *On Ternary Square-Free Circular Words*; [Gorbunova 2012](https://doi.org/10.37236/2365), *Repetition Threshold for Circular Words*


### Closed Words, Repeated Borders, and Closed-Rich Infinite Words

`PaperLib.Combinatorics.Words.ClosedWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/ClosedWord.lean) · 123 public theorems · 22 definitions · 1,403 lines

This module develops the combinatorics of finite closed words, internal factor occurrences, longest borders, largest repeated suffixes and prefixes, exact step formulas for counting distinct closed factors under single-letter right and left extensions, and closed-rich constants of right-infinite words.

**Main declarations**

- `List.OccursInternally`: predicate asserting that `u` occurs strictly internally in `w` (`w = x ++ u ++ y` with `x ≠ []` and `y ≠ []`).
- `List.IsBorderedWord`, `List.longestBorder`: bordered words and the longest proper border `w.take (w.length - w.minimalPeriod)` of a finite word `w`.
- `List.IsClosedWord`: finite closed words (`w.length ≤ 1` or admitting a proper bifix without internal occurrences), unique non-internal border characterization via `List.longestBorder`, and reversal/functoriality laws.
- `List.IsRepeatedSuffix`, `List.IsRepeatedPrefix`, `List.largestRepeatedSuffix`, `List.largestRepeatedPrefix`: suffixes (resp. prefixes) occurring at least twice in `w` and their unique longest representatives.
- `List.closedFactors`, `List.longClosedFactors`, `List.shortClosedFactors`, `List.closedFactorsFinset`, `List.closedFactorCount`, `List.longClosedFactorCount`, `List.shortClosedFactorCount`: distinct closed factors of `w` partitioned into length `≥ 2` and length `≤ 1`, computable `Finset` enumeration under `[DecidableEq α]`, monotonicity under infixes, and the exact right- and left-extension step formulas `List.longClosedFactorCount_append_singleton`, `List.closedFactorCount_append_singleton_of_mem`, `List.closedFactorCount_cons_of_mem`, `List.closedFactorCount_append_singleton_of_not_mem`, and `List.closedFactorCount_cons_of_not_mem`.
- `InfiniteWord.closedRichConstant`, `InfiniteWord.IsClosedRich`, `InfiniteWord.closedRichSup`: infimum closed-factor density `C_u` of a right-infinite word `u : ℕ → α`, equivalence with the supremum lower-bound formulation, universal upper bound `C_u ≤ 1`, and alphabet-independent supremum `C_sup` over finite alphabets.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Shallit 2022](https://doi.org/10.1017/9781108775267), *The Logical Approach to Automatic Sequences*; [Badkobeh, Bannai, Goto et al. 2016](https://doi.org/10.1016/j.dam.2016.04.009), *Closed factorization*; [Parshina & Puzynina 2023](https://doi.org/10.1016/j.tcs.2023.114315), *Finite and infinite closed-rich words*; [Parshina & Zamboni 2019](https://doi.org/10.1016/j.aam.2019.02.007), *Open and closed factors in Arnoux-Rauzy words*


### Codes in Free Monoids, Free Submonoid Bases, and the Berstel–Perrin Theorem

`PaperLib.Combinatorics.Words.Code` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/Code.lean) · 39 public theorems · 7 definitions · 422 lines

Variable-length codes in `FreeMonoid α`, free submonoid bases, minimal generating sets, atomic elements, and the Berstel–Perrin theorem (Berstel & Perrin, *Theory of Codes*, Ch. 2).

**Main declarations**

- `FreeMonoid.IsCode`, `isCode_def`, `isCode_iff_list_prod_inj`, `isCode_iff_lift_injective`, `one_notMem_of_isCode`, `isCode_subset`, `isCode_singleton`
- `FreeMonoid.IsFreeSubmonoidBasis`, `isFreeSubmonoidBasis_def`, `mulEquivOfIsCode`, `IsFreeSubmonoidBasis.mulEquiv`, `isFreeSubmonoidBasis_iff_exists_mulEquiv`
- `FreeMonoid.IsMinimalGeneratingSet`, `isMinimalGeneratingSet_def`, `FreeMonoid.IsAtomic`, `isAtomic_def`, `atomic_subset_of_closure_eq`, `closure_atomic_eq`, `minimalGeneratingSet_iff_eq_atomic`
- `FreeMonoid.isCode_tfae`, `IsFreeSubmonoidBasis.eq_atomic`, `IsFreeSubmonoidBasis.unique`, and concrete `Bool` witnesses.

**Sources**: [Salomaa & Soittola 1978](https://doi.org/10.1007/978-1-4612-6264-0), *Automata-Theoretic Aspects of Formal Power Series*; [Almeida, Costa, Kyriakoglou & Perrin 2020](https://doi.org/10.1007/978-3-030-55215-2), *Profinite Semigroups and Symbolic Dynamics*; [Schützenberger 1966](https://doi.org/10.1016/s0021-9800(66)80015-7), *On a question concerning certain free submonoids*; [Tilson 1972](https://doi.org/10.1007/bf02570808), *The intersection of free submonoids of a free monoid is free*; [Barg 1993](https://doi.org/10.1007/bf03025254), *At the Dawn of the Theory of Codes*; [De Felice 1993](https://doi.org/10.1016/0012-365x(93)90291-z), *A partial result about the factorization conjecture for finite variable-length codes*


### Common Subsequences and Maximal Common Subsequences of Finite Words

`PaperLib.Combinatorics.Words.CommonSubsequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/CommonSubsequence.lean) · 22 public theorems · 7 definitions · 513 lines

This module develops the foundational combinatorics of common subsequences and inclusion-maximal common subsequences of finite families of words (`List α`), proved under standard Lean axioms. A word `X` is a subsequence of `T` when `X <+ T` (`List.Sublist`). Given a finite family `S : List (List α)`, `X` is a common subsequence of `S` if `X <+ T` for every `T ∈ S`, and a maximal common subsequence (MCS) if no common subsequence of `S` strictly contains `X` as a subsequence.

**Main definitions**

- `PaperLib.Words.IsCommonSubseq`: `X` is a subsequence of every word in `S`.
- `PaperLib.Words.IsMaximalCommonSubseq`: `X` is an inclusion-maximal common subsequence of `S`.
- `PaperLib.Words.isCommonSubseqBool`, `PaperLib.Words.isMaximalCommonSubseqBool`: executable Boolean decision procedures for common and maximal common subsequences over `[DecidableEq α]`.
- `PaperLib.Words.mcsFinset`: the finite set of all maximal common subsequences of a nonempty word family `S`.
- `PaperLib.Words.commonAlphabet`, `PaperLib.Words.filterCommonAlphabet`: the set of symbols appearing in every word of `S` and the projection of `S` onto that common alphabet.

**Main results**

- `PaperLib.Words.sublist_iff_exists_strictMono`: a word `X` is a subsequence of `T` if and only if there exists a strictly monotone index embedding `Fin X.length → Fin T.length` matching symbols.
- `PaperLib.Words.sublist_iff_drop_sublist_of_take`: prefix-peeling equivalence for subsequences when `T.take j <+ S.take i` but `¬(T.take (j + 1) <+ S.take i)`.
- `PaperLib.Words.strict_sublist_iff_exists_insert`, `PaperLib.Words.isMaximalCommonSubseq_iff_forall_insert`, `PaperLib.Words.isMaximalCommonSubseq_iff_forall_insert_mem`: a common subsequence is maximal if and only if no single-symbol insertion produces a common subsequence.
- `PaperLib.Words.mem_mcsFinset_iff`, `PaperLib.Words.card_mcsFinset_le_two_pow`: exact characterization of `mcsFinset S` for nonempty `S` and the `2 ^ T.length` upper bound for every `T ∈ S`.
- `PaperLib.Words.isCommonSubseq_filterCommonAlphabet_iff`, `PaperLib.Words.isMaximalCommonSubseq_filterCommonAlphabet_iff`: restricting every word in a nonempty family `S` to `commonAlphabet S` preserves both common and maximal common subsequences.

**Sources**: [Sakai 2019](https://doi.org/10.1016/j.tcs.2019.06.020), *Maximal common subsequence algorithms*; [Lothaire 1997](https://doi.org/10.1017/cbo9780511566097), *Combinatorics on Words*; [Maier 1978](https://doi.org/10.1145/322063.322075), *The complexity of some problems on subsequences and supersequences*


### Local Periods, Critical Points, and the Critical Factorisation Theorem

`PaperLib.Combinatorics.Words.CriticalFactorisation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/CriticalFactorisation.lean) · 73 public theorems · 8 definitions · 1,340 lines

Flags: 1 formalization caveat

This module develops local periods, minimal repetition words, critical factorisations, and the Critical Factorisation Theorem of Cesari–Vincent and Duval (with Crochemore–Perrin's maximal-suffix proof) for finite words `w : List α` over an arbitrary alphabet `α : Type*`.

**Main declarations**

- `List.hasBoundedPeriod_iff_exists_prefix_replicate`, `List.isBifixFree_iff_minimalPeriod_eq_length`, `List.minimalPeriod_eq_iff`, `List.hasBoundedPeriod_map_iff_of_injOn`, `List.minimalPeriod_map_of_injOn`, `List.minimalPeriod_map_of_injective`: prefix-replication, unborderedness, minimal-period, and map-invariance bridges with `Period` and `Bifix`.
- `List.IsRepetitionWord`, `List.HasLeftOverflow`, `List.HasRightOverflow`, `List.isRepetitionWord_reverse_iff`: repetition words straddling a cut `p` (`1 ≤ p < w.length`), left/right overflows, and duality under word reversal.
- `List.IsLocalPeriod`, `List.isLocalPeriod_iff_take_drop`, `List.localPeriod`, `List.localPeriod_le_minimalPeriod`, `List.localPeriod_eq_iff`, `List.existsUnique_isRepetitionWord_localPeriod`, `List.isBifixFree_of_isRepetitionWord_localPeriod`: local periods at `p`, decidable `take`/`drop` characterization, uniqueness and unborderedness of the minimal repetition word of length `localPeriod w p`.
- `List.IsCriticalPoint`, `List.criticalPoints`, `List.criticalPointCount`, `List.isCriticalPoint_of_both_overflows`, `List.exists_isCriticalPoint_le_minimalPeriod`: critical points (`localPeriod w p = minimalPeriod w`), overflow criterion, and the Critical Factorisation Theorem asserting a critical point `p ≤ minimalPeriod w` whenever `2 ≤ w.length`.
- Concrete witnesses on `[0, 1, 0]`, `[0, 1, 2]`, `[0, 0]`, and `[0, 0, 1]`.

**Sources**: [Almeida, Costa, Kyriakoglou & Perrin 2020](https://doi.org/10.1007/978-3-030-55215-2), *Profinite Semigroups and Symbolic Dynamics*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Fine & Wilf 1965](https://doi.org/10.1090/s0002-9939-1965-0174934-9), *Uniqueness Theorems for Periodic Functions*; [Harju & Nowotka 2002](https://doi.org/10.1051/ita:2002016), *Density of Critical Factorizations*; [Berstel & Boasson 1999](https://doi.org/10.1016/s0304-3975(98)00255-2), *Partial words and a theorem of Fine and Wilf*; [Mignosi & Restivo 2012](https://doi.org/10.1016/j.tcs.2012.03.012), *Characteristic Sturmian words are extremal for the Critical Factorization Theorem*


### Cyclic Complexity of Infinite Words

`PaperLib.Combinatorics.Words.CyclicComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/CyclicComplexity.lean) · 54 public theorems · 7 definitions · 749 lines

This module defines the length-`n` cyclic factor language `InfiniteWord.cyclicFactorLanguage` and cyclic complexity `InfiniteWord.cyclicComplexity` of a right-infinite word `w : ℕ → α` as the necklace quotient image of its length-`n` contiguous factors in `Necklace α n`, proving the basic quotient/rotation bridges, comparison inequalities against subword complexity and Burnside–Moreau bounds, finite-window/periodic evaluation formulas, the Cassaigne–Fici–Sciortino–Zamboni strict periodicity theorem `cyclicComplexity w n = 1 ↔ ∀ i, w (i + n) = w i`, and non-monotonicity and sharpness witnesses.

**Main declarations**

- `List.exists_rotate_eq_iff_exists_append`, `List.rotate_ofFn_wordRotate`, `List.rotate_ofFn_eq_ofFn_iff`: equivalence between left list rotations and conjugate factorizations and compatibility with `wordRotate`.
- `Necklace.mk_eq_mk_iff_exists_rotate_ofFn`, `Necklace.mk_eq_mk_iff_exists_append_ofFn`, `Necklace.mk_eq_mk_iff_isRotated_ofFn`, `Necklace.map`, `Necklace.map_mk`, `Necklace.map_id`, `Necklace.map_comp`, `Necklace.map_injective`: list-rotation characterizations of necklace equality and functoriality of `Necklace` under alphabet maps.
- `InfiniteWord.tupleSlice`, `InfiniteWord.necklaceOfList`, `InfiniteWord.cyclicFactorLanguage`, `InfiniteWord.cyclicComplexity`, `InfiniteWord.cyclicComplexity_zero`, `InfiniteWord.cyclicComplexity_one`, `InfiniteWord.cyclicComplexity_pos`: tuple slices, necklace projections of fixed-length lists, cyclic factor languages, and cyclic complexity.
- `InfiniteWord.cyclicComplexity_le_oneSidedComplexity`, `InfiniteWord.oneSidedComplexity_le_mul_cyclicComplexity`, `InfiniteWord.cyclicComplexity_le_card_necklace`, `InfiniteWord.mul_cyclicComplexity_le_sum_totient_pow`, `InfiniteWord.cyclicFactorLanguage_comp`, `InfiniteWord.cyclicComplexity_comp_of_injective`: subword-complexity sandwich, Moreau–MacMahon upper bound, and alphabet functoriality.
- `InfiniteWord.cyclicFactorLanguage_eq_image_range_of_subset`, `InfiniteWord.cyclicComplexity_eq_ncard_range_of_subset`, `InfiniteWord.oneSidedLanguageOfLength_subset_of_periodic`, `InfiniteWord.cyclicComplexity_eq_ncard_range_of_periodic`: bounded-window and periodic formulas.
- `InfiniteWord.infSlice_eq_cons`, `InfiniteWord.infSlice_succ_eq_append`, `InfiniteWord.cyclicComplexity_eq_one_iff`, `InfiniteWord.isPeriodicOneSided_iff_exists_cyclicComplexity_eq_one`: the Cassaigne–Fici–Sciortino–Zamboni strict periodicity characterization.
- `InfiniteWord.altBinaryWord`, `InfiniteWord.impulseBinaryWord`: binary witnesses for non-monotonicity, linear-factor sharpness, and separation of strict vs eventual periodicity.

**Sources**: [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics*; [Hegedüs & Nagy 2015](https://doi.org/10.1016/j.disc.2015.10.043), *On periodic properties of circular words*; [Shallit & Zarifi 2019](https://doi.org/10.1051/ita/2018008), *Circular critical exponents for Thue–Morse factors*; [Mignosi 1989](https://doi.org/10.1016/0304-3975(89)90046-7), *Infinite words with linear subword complexity*


### Cyclic Subwords, Directed Circuits on Cycles, and De Bruijn Circuit–Word Bijection

`PaperLib.Combinatorics.Words.CyclicDeBruijn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/CyclicDeBruijn.lean) · 42 public theorems · 12 definitions · 1,094 lines

This module connects Mathlib's cyclic word carrier `Cycle α` with directed circuits and simple cycles in `Digraph V` and with the `k`-dimensional de Bruijn digraph `deBruijnDigraph α k`:

1. **Consecutive pairs on `Cycle` and closed-walk projection**: `Cycle.pairs` associates to any cyclic sequence `c : Cycle α` its cyclic sequence of consecutive pairs `(u, v)`, characterizing `c.Chain R` via pair membership (`Cycle.chain_iff_forall_pairs`), while `Digraph.closedWalkToCycle` projects any closed `TauCeti.ArrowWalk` to `Cycle V` with consecutive pairs matching `p.arrows`.
2. **Directed circuits, simple cycles, and line-graph lifting**: `Digraph.IsCircuit`, `Digraph.IsSimpleCycle`, `Digraph.HasEulerianCircuit`, arc counts and neighbor bijections on `deBruijnDigraph α k`, and line-graph circuit-to-cycle lifting (`Digraph.IsCircuit.deBruijnLift`) via `Digraph.deBruijnPairToVertex`.
3. **Cyclic sliding subwords and the circuit–word equivalence**: `List.cyclicVertexList`, `Cycle.cyclicWordToVertices`, `Cycle.cyclicSubwords`, and the canonical bijection `Digraph.cyclicDeBruijnCircuitEquivWord` between length-`n` directed circuits in `deBruijnDigraph α (l - 1)` (`l ≥ 2`, `n > 0`) and length-`n` cyclic words in `Cycle α` whose length-`l` cyclic subwords each occur with multiplicity at most `1`.

**Main declarations**

- `Cycle.pairs`, `Cycle.pairs_nil`, `Cycle.pairs_coe`, `Cycle.length_pairs`, `Cycle.map_fst_pairs`, `Cycle.map_snd_pairs`, `Cycle.chain_iff_forall_pairs`: consecutive cyclic pairs on `Cycle α` and chain characterization.
- `Digraph.closedWalkToCycle`, `Digraph.pairs_closedWalkToCycle`, `Digraph.nodup_arrows_iff_nodup_pairs_closedWalkToCycle`, `Digraph.chain_closedWalkToCycle`: projection of closed directed walks to `Cycle V`.
- `Digraph.IsCircuit`, `Digraph.IsSimpleCycle`, `Digraph.IsSimpleCycle.isCircuit`, `Digraph.HasEulerianCircuit`, `Digraph.arcCount_deBruijnDigraph`, `Digraph.hasEulerianCircuit_deBruijnDigraph`: directed circuits, simple cycles, and Eulerian circuit existence on `deBruijnDigraph α k`.
- `Digraph.deBruijnOutNeighborEquiv`, `Digraph.deBruijnInNeighborEquiv`, `Digraph.deBruijnPairToVertex`, `Digraph.getElem_last_deBruijnPairToVertex`, `Digraph.IsCircuit.deBruijnLift`: out- and in-neighbor alphabet equivalences and circuit-to-simple-cycle lifting from `deBruijnDigraph α k` to `deBruijnDigraph α (k + 1)`.
- `List.cyclicFactor_rotate`, `List.cyclicVertexList`, `Cycle.cyclicWordToVertices`, `Cycle.cyclicSubwords`, `Cycle.card_cyclicSubwords`, `Cycle.cyclicSubwords_one_map`, `Cycle.map_head_cyclicWordToVertices`: cyclic sliding vertex lists and subword multisets over `Cycle α`.
- `Digraph.cyclicDeBruijnCircuitEquivWord`, `Digraph.cyclicDeBruijnCircuitEquivWord_toMultiset`, `Digraph.exists_fin_two_cyclicDeBruijn_witnesses`: canonical bijection between directed circuits of length `n` in `deBruijnDigraph α (l - 1)` and multiplicity-`≤ 1` cyclic words of length `n`, together with binary witnesses.

**Sources**: [Golomb 2014](https://doi.org/10.1142/9361), *Shift Register Sequences*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Fredricksen & Maiorana 1978](https://doi.org/10.1016/0012-365x(78)90002-x), *Necklaces of beads in k colors and k-ary de Bruijn sequences*; [Chung, Diaconis & Graham 1992](https://doi.org/10.1016/0012-365x(92)90699-g), *Universal cycles for combinatorial structures*; [Mykkeltveit 1972](https://doi.org/10.1016/0095-8956(72)90006-8), *A proof of Golomb's conjecture for the de Bruijn graph*


### Cyclic Equalizability of Words and Simultaneous Letter Insertions

`PaperLib.Combinatorics.Words.CyclicEqualizability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/CyclicEqualizability.lean) · 4 public theorems · 2 definitions · 1,311 lines

This module re-exports the general theory of cyclic equality, simultaneous `Δ`-insertions, and insertion invariance from `PaperLib.Combinatorics.Words.CyclicEqualizability.Basic`, and establishes the exact Hamming-weight characterization of `{true}`-cyclic equalizability for pairs of binary words of equal length, together with concrete positive and negative witnesses.

**Main declarations**

- `List.two_binary_words_isCyclicallyEqualizable_iff`, `List.two_binary_words_isCyclicallyEqualizable_iff'`: necessary and sufficient Hamming-weight criterion for `{true}`-cyclic equalizability of two binary words (`countTrue w₁ = countTrue w₂`).
- `List.witness_binary_cyclic_equalizable`, `List.witness_binary_not_cyclic_equalizable`: concrete non-trivial positive and negative witnesses demonstrating sharpness.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Bóna 2022](https://doi.org/10.1201/9780429274107), *Combinatorics of Permutations*; [Hegedüs & Nagy 2015](https://doi.org/10.1016/j.disc.2015.10.043), *On periodic properties of circular words*; [Sawada & Williams 2012](https://doi.org/10.1016/j.tcs.2012.01.013), *A Gray code for fixed-density necklaces and Lyndon words in constant amortized time*


### Cyclic Equalizability Foundations and Insertion Invariance

`PaperLib.Combinatorics.Words.CyclicEqualizability.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/CyclicEqualizability/Basic.lean) · 41 public theorems · 8 definitions · 1,229 lines

This module develops cyclic equality of families of finite words, cyclic-orbit cardinality bounds, simultaneous `Δ`-insertions, and insertion invariance of `Δ`-cyclic equalizability.

**Main declarations**

- `List.isRotated_iff_exists_int_getElem`, `List.IsRotated.flatMap`: integer-shift indexing characterization of `List.IsRotated` and preservation under `List.flatMap`.
- `List.IsCyclicallyEqual`, `List.isCyclicallyEqual_def`, `List.isCyclicallyEqual_iff`, `List.IsCyclicallyEqual.refl`, `List.IsCyclicallyEqual.rotate_const`, `List.IsCyclicallyEqual.flatMap`, `List.IsCyclicallyEqual.insertConst`, `List.instDecidableIsCyclicallyEqual`: pairwise cyclic equality for finite-word families, closure under constant rotations and symbol expansions, and decidability over finite index types.
- `List.card_le_length_of_injective_isRotated`, `List.card_le_length_of_injective_isRotated_of_two_le`: upper bounds on the cardinality of an injective family of cyclically equal words.
- `List.insertAtGaps`, `List.insertAtGaps_def`, `List.insertAtGaps_zero`, `List.insertAtGaps_nil`, `List.length_insertAtGaps`, `List.count_insertAtGaps`, `List.countTrue_insertAtGaps`: gap-wise simultaneous insertion into a fixed-length word and its length and letter counts.
- `List.IsSimInsert`, `List.SingleColInsert`, `List.isSimInsert_iff_reflTransGen_singleColInsert`, `List.IsSimInsert.trans`, `List.IsSimInsert.append`: simultaneous `Δ`-insertions, decomposition into single-column insertions, transitivity, and concatenation closure.
- `List.IsCyclicallyEqualizable`, `List.isCyclicallyEqualizable_rotate_iff`, `List.isCyclicallyEqualizable_iff_head_nil`, `List.isCyclicallyEqualizable_iff_of_isSimInsert`: `Δ`-cyclic equalizability, rotation invariance, initial-gap normalization, and full invariance under simultaneous `Δ`-insertions.

**Sources**: [Lothaire 1997](https://doi.org/10.1017/cbo9780511566097), *Combinatorics on Words*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Fine & Wilf 1965](https://doi.org/10.1090/s0002-9939-1965-0174934-9), *Uniqueness Theorems for Periodic Functions*; [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*


### Periodic Interval Graphs and Positive Circulations

`PaperLib.Combinatorics.Words.CyclicEqualizability.PeriodicCirculation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Words/CyclicEqualizability/PeriodicCirculation.lean) · 6 public theorems · 5 definitions · 655 lines

This module proves that for any two periodic monotone integer step-sequences `(A, B)` of period `m ≥ 1` with `A t ≤ B t` and `A (t + 1) - B t ∈ {0, 1}`, there exists a cyclic shift `s : Fin m` for which the induced interval digraph on `Fin m` is strongly connected, and consequently admits a positive integer circulation supported on all edges.

**Main declarations**

- `List.CyclicEq.IsPeriodicIntervalSeq`, `List.CyclicEq.isPeriodicIntervalSeq_def`, `List.CyclicEq.isPeriodicIntervalSeq_iff`, `List.CyclicEq.intervalEdge`, `List.CyclicEq.intervalEdge_def`, `List.CyclicEq.intervalEdge_iff`: periodic monotone interval sequences of period `m` and their shifted directed graph on `Fin m`.
- `List.CyclicEq.periodic_exists_shift_stronglyConnected`: existence of a shift `s : Fin m` making the interval digraph strongly connected.
- `List.CyclicEq.exists_pos_circulation_of_stronglyConnected`: existence of a positive integer edge weighting balancing in-flow and out-flow at every vertex of a strongly connected finite multigraph.

**Sources**: [Bazaraa, Jarvis & Sherali 2009](https://doi.org/10.1002/9780471703778), *Linear Programming and Network Flows*; [Lothaire 1997](https://doi.org/10.1017/cbo9780511566097), *Combinatorics on Words*; [Shinagawa & Nuida 2026](https://doi.org/10.1007/978-3-032-04700-7_30), *Cyclic Equalizability of Words and Its Application to Card-Based Cryptography*; [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*; [Fine & Wilf 1965](https://doi.org/10.1090/s0002-9939-1965-0174934-9), *Uniqueness Theorems for Periodic Functions*


