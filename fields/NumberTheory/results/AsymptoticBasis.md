# Asymptotic Basis

Area `PaperLib.NumberTheory.AsymptoticBasis` of DeepMind's PaperLib: 7 modules, 228 public theorems, 24 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 50 | Asymptotic Additive Bases, Counting Functions, and Essential Sumsets |
| `BinaryPowerBasis` | 39 | Binary Power Bases and Nathanson's Binary Partition Basis Theorem |
| `BinarySupport` | 25 | Binary Bit Supports, Power Partitions, and Binary Carries |
| `DigitLifting` | 32 | Interval Digit Lifting and Constructive Logarithmic-Stage Tail Propagation |
| `Gadic` | 14 | Growth Bounds and Sumset Completeness of g-Adic Partition Bases |
| `HardyLittlewood` | 34 | The Hardy–Littlewood Goldbach Asymptotic Conjecture and Singular Series |
| `Radix` | 34 | Radix Digits, Multi-Summand Carries, and g-Adic Digit-Support Sets |

### Asymptotic Additive Bases, Counting Functions, and Essential Sumsets

`PaperLib.NumberTheory.AsymptoticBasis.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AsymptoticBasis/Basic.lean) · 50 public theorems · 8 definitions · 776 lines

Flags: 1 formalization caveat

This module develops the foundational theory of positive counting functions on subsets of `ℕ`, unordered `h`-fold additive representation counts, essential sumsets, and asymptotic additive bases of order `h` (including minimal, thin, and strongly minimal asymptotic bases).

**Main declarations**

- `Set.posNatCount`, `Set.posNatCount_def`, `Set.posNatCount_empty`, `Set.posNatCount_zero`, `Set.posNatCount_univ`, `Set.posNatCount_mono`, `Set.posNatCount_subset_le`, `Set.posNatCount_le_self`, `Set.posNatCount_sub_eq_ncard_Ico`, `Set.posNatCount_eq_ncard_Iio_of_zero_notMem`, `Set.posNatCount_add_ncard_compl_Icc`, `Set.tendsto_posNatCount_atTop_of_infinite`, `Set.infinite_iff_tendsto_posNatCount_atTop`: discrete positive counting function `|A ∩ [1, n]|` and its monotonicity, interval-difference, complement, and divergence properties.
- `Set.posRealCount`, `Set.posRealCount_def`, `Set.posRealCount_empty`, `Set.posRealCount_of_lt_one`, `Set.posRealCount_eq_posNatCount_floor`, `Set.posRealCount_natCast`, `Set.posRealCount_mono`, `Set.posRealCount_subset_le`, `Set.posRealCount_le_natFloor`, `Set.posRealCount_disjoint_iUnion`, `Set.tendsto_posRealCount_atTop_of_infinite`, `Set.infinite_iff_tendsto_posRealCount_atTop`, `Set.isBigO_posRealCount_sub_iff_posNatCount_sub`: real-argument positive counting function `A(x) = |{a ∈ A : 1 ≤ a ≤ x}|`, finite disjoint additivity, and equivalence of bounded linear-error asymptotics along `ℝ` and `ℕ`.
- `Set.unorderedAddRepCount`, `Set.unorderedAddRepCount_def`, `Set.mem_nsmul_iff_exists_fin_sum`, `Set.unorderedAddRepCount_pos_iff_mem_nsmul`, `Set.unorderedAddRepCount_eq_one_of_perm_unique`: unordered `h`-fold additive representation count `|{a : Fin h → ℕ | (∀ p, a p ∈ A) ∧ Monotone a ∧ ∑ p, a p = n}|` and uniqueness up to coordinate permutation.
- `Set.essentialSumset`, `Set.essentialSumset_def`, `Set.mem_essentialSumset_iff`, `Set.essentialSumset_eq_empty_of_notMem`, `Set.mem_essentialSumset_of_perm_unique`: essential sumset `(h • A) \ (h • (A \ {a}))` of an element `a` in `h • A`.
- `Set.IsAsymptoticAddBasisOfOrder`, `Set.isAsymptoticAddBasisOfOrder_def`, `Set.isAsymptoticAddBasisOfOrder_iff_eventually`, `Set.IsAsymptoticAddBasisOfOrder.mono`, `Set.IsAsymptoticAddBasisOfOrder.infinite`: asymptotic additive bases of order `h`.
- `Set.IsMinimalAsymptoticAddBasisOfOrder`, `Set.isMinimalAsymptoticAddBasisOfOrder_def`, `Set.IsMinimalAsymptoticAddBasisOfOrder.isAsymptoticAddBasisOfOrder`, `Set.isMinimalAsymptoticAddBasisOfOrder_iff_infinite_essentialSumset`: minimal asymptotic additive bases of order `h` and their characterization via infinite essential sumsets.
- `Set.IsThinAsymptoticAddBasisOfOrder`, `Set.isThinAsymptoticAddBasisOfOrder_def`, `Set.IsThinAsymptoticAddBasisOfOrder.isAsymptoticAddBasisOfOrder`, `Set.IsThinAsymptoticAddBasisOfOrder.of_eventually_le`: thin asymptotic additive bases of order `h`.
- `Set.IsStronglyMinimalAsymptoticAddBasisOfOrder`, `Set.isStronglyMinimalAsymptoticAddBasisOfOrder_def`, `Set.IsStronglyMinimalAsymptoticAddBasisOfOrder.isAsymptoticAddBasisOfOrder`, `Set.IsStronglyMinimalAsymptoticAddBasisOfOrder.of_eventually_le`, `Set.IsStronglyMinimalAsymptoticAddBasisOfOrder.isMinimalAsymptoticAddBasisOfOrder`: strongly minimal asymptotic additive bases of order `h` and the implication to minimality for `h ≥ 2`.
- `Set.isAsymptoticAddBasisOfOrder_univ`, `Set.isAsymptoticAddBasisOfOrder_Ici`, `Set.not_isMinimalAsymptoticAddBasisOfOrder_univ`, `Set.not_isAsymptoticAddBasisOfOrder_even`: positive and negative witnesses for asymptotic bases and minimality.

**Literature-linked results**

- *theorem, close match* — Positive integer and real-threshold counting functions on subsets of N and basic monotonicity and density identities. (24 declarations; Nathanson 1996; Halberstam & Roth 1983)
- *theorem, exact match* — Unordered h-fold additive representation counts, essential sumsets, and asymptotic, minimal, thin, and strongly minimal additive bases of order h. (26 declarations; Nathanson 1996; Stöhr 1955; Nathanson 1974; Erdős & Nathanson 1975)

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Halberstam & Roth 1983](https://doi.org/10.1007/978-1-4613-8227-0), *Sequences*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Stöhr 1955](https://doi.org/10.1515/crll.1955.194.40), *Gelöste und ungelöste Fragen über Basen der natürlichen Zahlenreihe. I.*; [Nathanson 1974](https://doi.org/10.1016/0022-314x(74)90028-6), *Minimal bases and maximal nonbases in additive number theory*; [Erdős & Nathanson 1975](https://doi.org/10.1090/s0002-9939-1975-0384739-8), *Oscillations of bases for the natural numbers*; [Erdös & Turán 1941](https://doi.org/10.1112/jlms/s1-16.4.212), *On a Problem of Sidon in Additive Number Theory, and on some Related Problems*


### Binary Power Bases and Nathanson's Binary Partition Basis Theorem

`PaperLib.NumberTheory.AsymptoticBasis.BinaryPowerBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AsymptoticBasis/BinaryPowerBasis.lean) · 39 public theorems · 2 definitions · 748 lines

This module develops discrete equivalences for minimal and strongly minimal asymptotic additive bases together with the theory of binary power bases `W.binaryPowerBasis` (and zero-augmented bases `W.binaryPowerBasisZero`) associated with subsets `W ⊆ ℕ`, following Nathanson (1988):

1. **Sumset, minimality, and strong-minimality bridges**: Finset-filter formula `Set.posNatCount_eq_card_filter`, `Fintype` sumset membership (`Set.sum_mem_nsmul`, `Set.sum_fintype_mem_nsmul`), impossibility of order-`0` bases, single-element deletion characterization of minimality, unconditional equivalence of strict (`<`) and non-strict (`≤`) real and discrete strong-minimality thresholds, and `h = 1` sharpness witnesses on `Set.Ici 1`.
2. **Binary power bases (`Set.binaryPowerBasis`, `Set.binaryPowerBasisZero`)**: definitions, characterization as nonempty finite sums of powers `2 ^ w` (`w ∈ W`), exact coincidence `W.binaryPowerBasis = Nat.gadicSet 2 W` (`Set.binaryPowerBasis_eq_gadicSet_two`), monotonicity, nonemptiness and infinitude equivalences, disjointness from disjoint index sets, and exact prefix-counting formulas on `[1, 2 ^ m - 1]` for a single base and for pairwise disjoint unions.
3. **Sub-support sum decomposition (`Set.exists_binaryPowerBasisZero_sum_of_bitSupport_subset`)**: lifting `n'.bitSupport ⊆ (∑ l, b l).bitSupport` for `b l ∈ (W (j l)).binaryPowerBasisZero` to summands `b' l ∈ (W (j l)).binaryPowerBasisZero` with `∑ l, b' l = n'` and `(b' l).bitSupport ⊆ (b l).bitSupport`.
4. **Nathanson's binary partition basis theorem (`Set.mem_nsmul_iUnion_binaryPowerBasis_of_le`, `Set.isAsymptoticAddBasisOfOrder_iUnion_binaryPowerBasis`)**: for `2 ≤ h` and any cover `⋃ i : Fin h, W i = Set.univ`, every integer `n ≥ h` lies in `h • (⋃ i, (W i).binaryPowerBasis)`, so `⋃ i, (W i).binaryPowerBasis` is an asymptotic additive basis of order `h`.

**Main declarations**

- `Set.posNatCount_eq_card_filter`, `Set.sum_mem_nsmul`, `Set.sum_fintype_mem_nsmul`, `Set.not_isAsymptoticAddBasisOfOrder_zero`, `Set.isMinimalAsymptoticAddBasisOfOrder_iff_erase`, `Set.infinite_essentialSumset_iff_not_isAsymptoticAddBasisOfOrder_erase`, `Set.isStronglyMinimalAsymptoticAddBasisOfOrder_iff_eventually_le`, `Set.isStronglyMinimalAsymptoticAddBasisOfOrder_iff_nat_le`, `Set.isStronglyMinimalAsymptoticAddBasisOfOrder_one_Ici`, `Set.not_isMinimalAsymptoticAddBasisOfOrder_one_Ici`: counting, deletion, discrete strong minimality, and `h = 1` sharpness lemmas.
- `Set.binaryPowerBasis`, `Set.binaryPowerBasis_def`, `Set.mem_binaryPowerBasis_iff`, `Set.binaryPowerBasis_eq_finset_sum`, `Set.binaryPowerBasis_eq_gadicSet_two`, `Set.binaryPowerBasisZero`, `Set.binaryPowerBasisZero_def`, `Set.mem_binaryPowerBasisZero_iff`, `Set.zero_notMem_binaryPowerBasis`, `Set.zero_mem_binaryPowerBasisZero`, `Set.subset_binaryPowerBasisZero`, `Set.mem_binaryPowerBasis_iff_mem_binaryPowerBasisZero_and_ne_zero`, `Set.bitSupport_nonempty_of_mem_binaryPowerBasis`, `Set.bitSupport_subset_of_mem_binaryPowerBasis`, `Set.pos_of_mem_binaryPowerBasis`, `Set.two_pow_mem_binaryPowerBasis`, `Set.two_pow_mem_binaryPowerBasis_iff`, `Set.sum_two_pow_mem_binaryPowerBasis`, `Set.sum_two_pow_mem_binaryPowerBasisZero`, `Set.binaryPowerBasis_mono`, `Set.binaryPowerBasisZero_mono`, `Set.binaryPowerBasis_empty`, `Set.binaryPowerBasis_nonempty_iff`, `Set.infinite_binaryPowerBasis_iff`, `Set.disjoint_binaryPowerBasis`, `Set.binaryPowerBasisZero_inter_eq_singleton_zero`, `Set.posNatCount_binaryPowerBasis_two_pow_sub_one`, `Set.posNatCount_iUnion_binaryPowerBasis_two_pow_sub_one`: binary power bases, coincidence with `Nat.gadicSet 2`, disjointness, and dyadic prefix counting.
- `Set.exists_binaryPowerBasisZero_sum_of_bitSupport_subset`: sub-support inheritance inside binary power bases.
- `Set.mem_nsmul_iUnion_binaryPowerBasis_of_le`, `Set.isAsymptoticAddBasisOfOrder_iUnion_binaryPowerBasis`: Nathanson's binary partition basis theorem.

**Literature-linked results**

- *theorem, exact match* — Binary power bases, zero-augmented variants, discrete minimality and strong-minimality characterizations, and Nathanson's binary partition theorem. (39 declarations; Nathanson 1988; Jia & Nathanson 1989; Nathanson 1974; Erdös & Nathanson 1979)

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Halberstam & Roth 1983](https://doi.org/10.1007/978-1-4613-8227-0), *Sequences*; [Nathanson 1988](https://doi.org/10.4064/aa-49-5-525-532), *Minimal bases and powers of 2*; [Jia & Nathanson 1989](https://doi.org/10.4064/aa-52-2-95-101), *A simple construction of minimal asymptotic bases*; [Nathanson 1974](https://doi.org/10.1016/0022-314x(74)90028-6), *Minimal bases and maximal nonbases in additive number theory*; [Erdös & Nathanson 1979](https://doi.org/10.1007/bfb0062704), *Systems of distinct representatives and minimal bases in additive number theory*


### Binary Bit Supports, Power Partitions, and Binary Carries

`PaperLib.NumberTheory.AsymptoticBasis.BinarySupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AsymptoticBasis/BinarySupport.lean) · 25 public theorems · 2 definitions · 790 lines

This module develops the finite binary-support infrastructure on `ℕ` used in additive number theory and asymptotic basis theory (following Nathanson, 1988):

1. **Binary bit support (`Nat.bitSupport`)**: the finite set of bit positions `t` where `n.testBit t = true`, with uniqueness (`Nat.bitSupport_inj`), binary reconstruction (`Nat.sum_two_pow_bitSupport`, `Nat.bitSupport_sum_two_pow`), disjoint additivity, subset subtraction, dyadic prefix bounds (`Nat.sum_two_pow_lt_two_pow`, `Nat.lt_two_pow_iff_bitSupport_subset_range`), modular truncation (`Nat.sum_two_pow_mod_two_pow`), and maximum bit position (`Nat.max'_bitSupport_eq_log_two`, `Nat.max'_bitSupport_lt_iff`).
2. **Nathanson's binary power partition lemma (`Nat.exists_partition_two_pow_sum`)**: decomposing a sum of powers of `2` equal to a strictly increasing sum `∑ r, 2 ^ (y r)` into a disjoint partition of index sets whose sub-sums equal each `2 ^ (y r)`.
3. **Sub-support sum decomposition (`Nat.exists_bitSupport_subset_sum`)**: lifting a subset `n'.bitSupport ⊆ (∑ l, b l).bitSupport` to summands `b' l` with `∑ l, b' l = n'` and `(b' l).bitSupport ⊆ (b l).bitSupport`.
4. **Bounded-digit binary representation criterion (`Nat.exists_bounded_two_pow_sum_iff`)**: characterizing when `n < 2 ^ M` admits a base-`2` expansion `∑ t < M, d t * 2 ^ t` with `d t ≤ q t` via prefix remainder bounds `n % 2 ^ r ≤ ∑ t < r, q t * 2 ^ t`.
5. **Binary carry sequence (`Nat.binaryCarry`)**: the carry sequence `(∑ u < t, d u * 2 ^ u) / 2 ^ t`, its base-`2` bit recurrence (`Nat.binaryCarry_rec`), and the sharp carry bound `Nat.binaryCarry d t ≤ h - 1` when `0 ≤ d t ≤ h`.

**Main declarations**

- `Nat.bitSupport`, `Nat.bitSupport_def`, `Nat.mem_bitSupport_iff`, `Nat.bitSupport_zero`, `Nat.bitSupport_eq_empty_iff`, `Nat.bitSupport_nonempty_iff`, `Nat.bitSupport_inj`, `Nat.sum_two_pow_bitSupport`, `Nat.bitSupport_sum_two_pow`, `Nat.bitSupport_two_pow`, `Nat.bitSupport_add_of_disjoint`, `Nat.bitSupport_finset_sum_of_pairwiseDisjoint`, `Nat.sum_two_pow_le_of_subset_bitSupport`, `Nat.bitSupport_sub_sum_two_pow`, `Nat.sum_two_pow_lt_two_pow`, `Nat.lt_two_pow_iff_bitSupport_subset_range`, `Nat.sum_two_pow_mod_two_pow`, `Nat.max'_bitSupport_eq_log_two`, `Nat.max'_bitSupport_lt_iff`: binary bit support and dyadic support arithmetic on `ℕ`.
- `Nat.exists_partition_two_pow_sum`: Nathanson's binary power partition lemma.
- `Nat.exists_bitSupport_subset_sum`: sub-support inheritance under finite sums.
- `Nat.exists_bounded_two_pow_sum_iff`: bounded-digit base-`2` representation criterion.
- `Nat.binaryCarry`, `Nat.binaryCarry_def`, `Nat.binaryCarry_zero`, `Nat.binaryCarry_rec`, `Nat.binaryCarry_le`: binary carry sequence, bit recurrence, and sharp upper bound.

**Literature-linked results**

- *theorem, close match* — Binary bit supports, unique binary reconstruction, disjoint power partitions, and binary carry arithmetic. (25 declarations; Nathanson 1988; Nathanson 1996; Halberstam & Roth 1983)

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Halberstam & Roth 1983](https://doi.org/10.1007/978-1-4613-8227-0), *Sequences*; [Nathanson 1988](https://doi.org/10.4064/aa-49-5-525-532), *Minimal bases and powers of 2*


### Interval Digit Lifting and Constructive Logarithmic-Stage Tail Propagation

`PaperLib.NumberTheory.AsymptoticBasis.DigitLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AsymptoticBasis/DigitLifting.lean) · 32 public theorems · 4 definitions · 811 lines

Flags: 1 formalization caveat

This module formalizes interval digit lifting for iterated sumsets, base-`b` and base-`4` tail propagation from bounded seed intervals, a computable recursive tail-representation algorithm `Nat.digitLiftingTailRep` with logarithmic stage complexity `Nat.digitLiftingStages`, and concrete positive and sharpness witnesses in base `4`.

**Main declarations**

- `Set.Icc_add_mul_subset_nsmul_int`, `Set.Icc_add_mul_subset_nsmul_nat`: interval digit lifting for `ℤ` and `ℕ`.
- `Set.digitClosureTwo_iff_forall`, `Set.Icc_four_mul_subset_nsmul_nat`, `Set.Icc_four_mul_subset_nsmul_int`: two-digit closure and base-`4` interval digit lifting.
- `Set.Ici_subset_nsmul_of_Icc_subset`, `Set.Ici_subset_nsmul_four_of_Icc_subset`, `Set.Ici_subset_nsmul_four_of_Icc_subset_int`: base-`b` and base-`4` tail propagation.
- `Nat.digitLiftingTailRep`: computable recursive tail-representation algorithm on `[M, ∞)`.
- `Nat.digitLiftingStages`, `Nat.digitLiftingStages_def`, `Nat.digitLiftingStages_zero`, `Nat.digitLiftingStages_of_le`, `Nat.digitLiftingStages_of_ge`, `Nat.pow_mul_le_of_digitLiftingStages`, `Nat.digitLiftingStages_le_log`, `Nat.one_add_digitLiftingStages_le_real`, `Nat.isBigO_one_add_digitLiftingStages`, `Nat.isBigO_mul_one_add_digitLiftingStages`: stage count, geometric lower bound, logarithmic upper bounds, and `O(log (n / M))` / `O(k * log (n / M))` complexity bounds.
- `Set.digitLiftingWitnessSet`, `Set.mem_digitLiftingWitnessSet_iff`, `Set.digitLiftingWitnessSet_closure`, `Set.four_notMem_three_nsmul_digitLiftingWitnessSet`, `Set.not_Ici_three_subset_three_nsmul_digitLiftingWitnessSet`, `Set.Ici_six_subset_three_nsmul_digitLiftingWitnessSet`, `Set.three_notMem_two_nsmul_digitLiftingWitnessSet`, `Set.eleven_mem_two_nsmul_digitLiftingWitnessSet`, `Set.fifteen_notMem_two_nsmul_digitLiftingWitnessSet`, `Set.eleven_mem_two_nsmul_of_closure_of_Icc`, `Set.digitLiftingSharpSet`, `Set.mem_digitLiftingSharpSet_iff`, `Set.digitLiftingSharpSet_closure`, `Set.Ici_three_subset_three_nsmul_digitLiftingSharpSet`, `Set.Icc_two_nine_subset_two_nsmul_digitLiftingSharpSet`, `Set.twentyOne_notMem_two_nsmul_digitLiftingSharpSet`, `Set.pow_add_five_notMem_two_nsmul_digitLiftingSharpSet`: concrete base-`4` positive and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Interval digit lifting, logarithmic-stage tail propagation from bounded seed intervals, and explicit base-4 witnesses. (32 declarations; Nathanson 1996; Stöhr 1955; Cassels 1957; Tao & Vu 2006)

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Stöhr 1955](https://doi.org/10.1515/crll.1955.194.40), *Gelöste und ungelöste Fragen über Basen der natürlichen Zahlenreihe. I.*; [Cassels 1957](https://doi.org/10.1007/bf02941936), *Über basen der natürlichen zahlenreihe*


### Growth Bounds and Sumset Completeness of g-Adic Partition Bases

`PaperLib.NumberTheory.AsymptoticBasis.Gadic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AsymptoticBasis/Gadic.lean) · 14 public theorems · 0 definitions · 844 lines

This module establishes the counting formulas, asymptotic growth bounds, and `h`-fold sumset completeness theorems of Lee (1993) for `g`-adic digit-support sets `Nat.gadicSet g W` associated with subsets and finite partitions of `ℕ`, together with thinness of balanced and periodic `g`-adic partition bases and the finite-part non-minimality counterexample.

**Main declarations**

- `Nat.posNatCount_gadicSet_pow_sub_one`: exact power-threshold counting identity `(gadicSet g W).posNatCount (g ^ m - 1) = g ^ (W ∩ Set.Iio m).ncard - 1` for `g ≥ 2`.
- `Nat.le_one_of_isBigO_posRealCount_sub`, `Nat.exists_posRealCount_gadicSet_bounds_of_isBigO`: density upper bound `θ ≤ 1` and two-sided power-law growth `c₁ x ^ θ ≤ A_g(W)(x) ≤ c₂ x ^ θ` whenever `W(x) = θ x + O(1)` with `θ > 0`.
- `Nat.nsmul_iUnion_gadicSet_eq_Ici`, `Nat.isAsymptoticAddBasisOfOrder_iUnion_gadicSet`: exact `h`-fold sumset formula `h • (⋃ i, gadicSet g (W i)) = Set.Ici h` and the asymptotic additive basis property of order `h` whenever `⋃ i, W i = Set.univ` (`g ≥ 2`, `h ≥ 1`).
- `Nat.exists_posRealCount_iUnion_gadicSet_bounds_of_isBigO`, `Nat.isThinAsymptoticAddBasisOfOrder_iUnion_gadicSet_of_isBigO`, `Nat.isBigO_posNatCount_mod_sub`, `Nat.isThinAsymptoticAddBasisOfOrder_iUnion_gadicSet_mod`: two-sided `x ^ (1 / h)` growth and thinness for balanced pairwise disjoint `g`-adic partition bases, specialized in particular to the periodic residue-class partition modulo `h`.
- `Nat.gadicSet_two_singleton_zero`, `Nat.gadicSet_two_Ici_one`, `Nat.essentialSumset_two_gadicSet_two_union`, `Nat.not_isMinimalAsymptoticAddBasisOfOrder_gadicSet_two_union`, `Nat.exists_not_isMinimalAsymptoticAddBasisOfOrder_iUnion_gadicSet`: explicit evaluation of the dyadic partition `ℕ = {0} ⊔ [1, ∞)`, its finite essential sumset `{3, 4, 6}` at `2`, and non-minimality of the resulting order-`2` asymptotic basis.

**Literature-linked results**

- *theorem, exact match* — Lee's counting identities, asymptotic growth bounds, h-fold sumset completeness, and thinness for g-adic partition bases. (14 declarations; Lee 1993; Jia & Nathanson 1989; Sun & Tao 2019; Chen & Chen 2011)

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Halberstam & Roth 1983](https://doi.org/10.1007/978-1-4613-8227-0), *Sequences*; [Lee 1993](https://doi.org/10.1007/bf01875975), *A construction of minimal asymptotic bases*; [Jia & Nathanson 1989](https://doi.org/10.4064/aa-52-2-95-101), *A simple construction of minimal asymptotic bases*; [Sun & Tao 2019](https://doi.org/10.1142/s1793042119500209), *On g-adic minimal asymptotic bases of order h*; [Chen & Chen 2011](https://doi.org/10.1016/j.ejc.2011.06.002), *On minimal asymptotic bases*


### The Hardy–Littlewood Goldbach Asymptotic Conjecture and Singular Series

`PaperLib.NumberTheory.AsymptoticBasis.HardyLittlewood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AsymptoticBasis/HardyLittlewood.lean) · 34 public theorems · 5 definitions · 611 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops the counting function for ordered odd-prime Goldbach representations, the twin-prime / Hardy–Littlewood singular-series Euler product, the canonical open-conjecture predicate `Nat.HardyLittlewoodGoldbachConjecture`, and unconditional Euler-totient monotonicity identities.

**Main declarations**

- `Nat.goldbachPrimePairCount`, `Nat.goldbachPrimePairCount_def`, `Nat.goldbachPrimePairCount_eq_sum`, `Nat.goldbachPrimePairCount_eq_sum_primes`, `Nat.goldbachPrimePairCount_eq_ncard`, `Nat.goldbachPrimePairCount_eq_card_upper`, `Nat.goldbachPrimePairCount_eq_zero_of_lt`, `Nat.goldbachPrimePairCount_eq_zero_of_odd`, `Nat.goldbachPrimePairCount_zero`, `Nat.goldbachPrimePairCount_four`, `Nat.goldbachPrimePairCount_five`, `Nat.goldbachPrimePairCount_six`, `Nat.goldbachPrimePairCount_eight`, `Nat.goldbachPrimePairCount_ten`: ordered odd-prime Goldbach pair count $R_{\mathrm{odd}}(N)$, sum and cardinality identities, parity/small-argument vanishing, and concrete evaluation witnesses.
- `Real.twinPrimeConstant`, `Real.twinPrimeConstant_def`, `Real.multipliable_twinPrimeFactor`, `Real.twinPrimeConstant_pos`, `Real.twinPrimeConstant_le_one`: the twin-prime constant $C_2 = \prod_{p \ge 3} (1 - (p - 1)^{-2}) \in (0, 1]$.
- `Nat.goldbachCoprimeEulerProd`, `Nat.goldbachCoprimeEulerProd_def`, `Nat.goldbachCoprimeEulerProd_zero`, `Nat.goldbachCoprimeEulerProd_two`, `Nat.goldbachCoprimeEulerProd_eq_zero_of_odd`, `Nat.multipliable_goldbachCoprimeEulerFactor`, `Nat.twinPrimeConstant_le_goldbachCoprimeEulerProd`, `Nat.goldbachCoprimeEulerProd_pos_of_even`, `Nat.goldbachCoprimeEulerProd_le_one`, `Nat.goldbachAsymptoticModel`, `Nat.goldbachAsymptoticModel_def`, `Nat.goldbachAsymptoticModel_pos`: the coprime Euler product $\prod_{p \nmid N} (1 - (p - 1)^{-2})$ and Hardy–Littlewood asymptotic main term.
- `Nat.HardyLittlewoodGoldbachConjecture`, `Nat.hardyLittlewoodGoldbachConjecture_def`, `Nat.hardyLittlewoodGoldbachConjecture_iff`, `Nat.hardyLittlewoodGoldbachConjecture_iff_tendsto_even`, `Nat.hardyLittlewoodGoldbachConjecture_iff_forall_eps`, `Nat.HardyLittlewoodGoldbachConjecture.eventually_half_le`: canonical open-conjecture `Prop` predicate (Hardy and Littlewood, *Acta Math.* **44** (1923), Conjecture A) and filter / $\varepsilon$-asymptotic characterizations.
- `Nat.div_totient_le_div_totient_mul`, `Nat.div_totient_two_mul_of_odd`: multiplicative monotonicity and odd-doubling identity for Euler's totient ratio $n / \varphi(n)$.

**Literature-linked results**

- *conjecture, exact match* — Hardy-Littlewood Goldbach asymptotic conjecture (Conjecture A): asymptotic formula for ordered odd-prime representations of large even integers via the singular series. (1 declaration; Hardy & Littlewood 1923; Vaughan 1997; Nathanson 1996)
- *theorem, exact match* — Ordered odd-prime Goldbach pair counts, twin-prime constant convergence, coprime singular-series Euler product, and asymptotic model bounds. (34 declarations; Hardy & Littlewood 1923; Vaughan 1997; Nathanson 1996; Montgomery & Vaughan 2006)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hardy & Littlewood 1923](https://doi.org/10.1007/bf02403921), *Some problems of 'Partitio numerorum'; III: On the expression of a number as a sum of primes*


### Radix Digits, Multi-Summand Carries, and g-Adic Digit-Support Sets

`PaperLib.NumberTheory.AsymptoticBasis.Radix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AsymptoticBasis/Radix.lean) · 34 public theorems · 3 definitions · 752 lines

Flags: 2 formalization caveats

This module develops the positional base-`g` digit extraction API `Nat.radixDigit`, the multi-summand base-`g` carry sequence `Nat.multiRadixCarry`, and the `g`-adic digit-support set `Nat.gadicSet` associated with a set of digit positions `W ⊆ ℕ`.

**Main declarations**

- `Nat.radixDigit`, `Nat.radixDigit_def`, `Nat.radixDigit_zero`, `Nat.radixDigit_lt`, `Nat.radixDigit_le_pred`, `Nat.radixDigit_of_lt_pow`: positional base-`g` digit extraction `(z / g ^ r) % g` and elementary bounds.
- `Nat.mod_pow_eq_sum_radixDigit`, `Nat.eq_sum_radixDigit_of_lt_pow`, `Nat.sum_radixDigit_mul_pow_lt`, `Nat.radixDigit_sum_range`, `Nat.radixDigit_sum_finset`, `Nat.sum_finset_lt_pow_of_lt`, `Nat.eq_of_forall_radixDigit_eq`, `Nat.radixDigit_mul_pow`, `Nat.exists_min_max_radixDigit_pos`: uniqueness, finite-sum inversion, and extremal nonzero digit positions for base-`g` expansions.
- `Nat.ncard_lt_pow_radixDigit_eq_zero_off`, `Nat.ncard_lt_pow_radixDigit_ne`: exact cardinality formulas for intervals `[0, g ^ m)` under digit-support and digit-avoidance constraints.
- `Nat.multiRadixCarry`, `Nat.multiRadixCarry_def`, `Nat.multiRadixCarry_zero`, `Nat.multiRadixCarry_succ`, `Nat.multiRadixCarry_le`, `Nat.sum_radixDigit_add_multiRadixCarry`, `Nat.multiRadixCarry_eq_zero_of_sum_lt`, `Nat.radixDigit_fin_sum_of_sum_lt`: multi-summand base-`g` carry sequence, sharp `h - 1` upper bound, exact carry recurrence, and carry-free digit additivity.
- `Nat.gadicSet`, `Nat.gadicSet_def`, `Nat.gadicSet_empty`, `Nat.zero_notMem_gadicSet`, `Nat.pos_of_mem_gadicSet`, `Nat.mem_gadicSet_iff`, `Nat.radixDigit_eq_zero_of_mem_gadicSet`, `Nat.gadicSet_mono`, `Nat.mul_pow_mem_gadicSet`, `Nat.disjoint_gadicSet_of_disjoint`, `Nat.existsUnique_mem_gadicSet_of_mem_iUnion`, `Nat.gadicSet_biUnion_Ico_eq_gadicSet_pow`: `g`-adic digit-support sets `A_g(W)`, digit-support characterization, disjointness from disjoint supports, and block-base reindexing `A_g(⋃_{m ∈ V} [m t, (m + 1) t)) = A_{g ^ t}(V)`.

**Literature-linked results**

- *theorem, close match* — Base-g positional digits, multi-summand carry recurrences, and g-adic digit-support sets associated with subsets of N. (34 declarations; Lee 1993; Nathanson 1996; Hardy & Wright 2008; Halberstam & Roth 1983)

**Sources**: [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Halberstam & Roth 1983](https://doi.org/10.1007/978-1-4613-8227-0), *Sequences*; [Lee 1993](https://doi.org/10.1007/bf01875975), *A construction of minimal asymptotic bases*


