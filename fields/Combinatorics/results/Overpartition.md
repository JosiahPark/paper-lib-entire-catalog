# Overpartition

Area `PaperLib.Combinatorics.Overpartition` of DeepMind's PaperLib: 8 modules, 419 public theorems, 71 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlmostRegular` | 35 | Almost $k$-Regular Overpartitions and Ballantine--Merca Congruences |
| `Analytic` | 54 | Analytic Convergence, $q$-Pochhammer Products, and Square-Theta Reciprocity for Overpartitions |
| `Basic` | 76 | Overpartitions and Parity-Restricted Partitions |
| `EvenParts` | 22 | Integer Partitions into Even Parts |
| `GeneratingSeries` | 94 | Generating Series and Infinite Products for Overpartitions |
| `MultiOverpartition` | 65 | Multi-Overpartitions, Infinite Theta Products, and Mod-4 Congruences |
| `Regular` | 33 | $\ell$-Regular Partitions, Pentagonal Reciprocity, and Analytic Generating Functions |
| `Tuples` | 40 | Overpartition $t$-Tuples and Odd-Part Overpartition $t$-Tuples |

### Almost $k$-Regular Overpartitions and Ballantine--Merca Congruences

`PaperLib.Combinatorics.Overpartition.AlmostRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Overpartition/AlmostRegular.lean) · 35 public theorems · 8 definitions · 673 lines

Enumerative theory, generating functions, pentagonal bridges, and modulo-$2$ / modulo-$4$ arithmetic congruences for almost $k$-regular overpartitions (`\overline{B}_k(n)`), i.e., overpartitions `(p, S)` in which only parts not divisible by `k` may be overlined (`S`).

**Main declarations**

- `Nat.Partition.IsAlmostRegularOverpartition`, `Nat.Partition.almostRegularOverpartitions`, `Nat.Partition.almostRegularOverpartitionCount`, `Nat.Partition.almostRegularOverpartitionSeries`: predicate, finite set, counting function `\overline{B}_k(n)`, and ordinary generating series in `R⟦X⟧`.
- `Nat.Partition.notDvdDistincts`, `Nat.Partition.notDvdDistinctsSeries`, `Nat.Partition.almostRegularOverpartitionsEquiv`, `Nat.Partition.almostRegularOverpartitionCount_eq_sum_antidiagonal`, `Nat.Partition.almostRegularOverpartitionCount_eq_sum_two_pow`, `Nat.Partition.almostRegularOverpartitionSeries_eq_notDvdDistinctsSeries_mul_partitionSeries`: Cauchy-convolution decomposition into distinct parts not divisible by `k` and unrestricted partitions, together with the fiberwise sum formula.
- `Nat.Partition.notDvdDistinctsSeries_mul_expand_distinctsSeries`, `Nat.Partition.almostRegularOverpartitionSeries_mul_expand_distinctsSeries`, `Nat.Partition.almostRegularOverpartitionSeries_mul_pentagonal_bridge`, `Nat.Partition.almostRegularOverpartitionSeries_three_mul_expand_six`: generating-series factorizations and denominator-free pentagonal bridges for `k ≠ 0` and `k = 3`.
- `Nat.Partition.almostRegularOverpartitionCount_zero`, `Nat.Partition.almostRegularOverpartitionCount_three_one`, `Nat.Partition.almostRegularOverpartitionCount_three_two`, `Nat.Partition.almostRegularOverpartitionCount_three_three`, `Nat.Partition.exists_isAlmostRegularOverpartition_and_not_three`: small exact evaluations of `\overline{B}_3(n)` and non-vacuity / non-tautology witnesses.
- `Nat.Partition.overpartitionSeries_mul_rescale_neg_one_ramanujanPhi`, `Nat.Partition.almostRegularOverpartitionCount_three_mod_two`, `Nat.Partition.almostRegularOverpartitionCount_three_mod_four`: Gauss–overpartition reciprocity `\overline{P}(X) \varphi(-X) = 1` and the Ballantine–Merca congruences `\overline{B}_3(3k + 1) ≡ 0 (mod 2)`, `\overline{B}_3(3k + 2) ≡ 0 (mod 2)`, and `\overline{B}_3(3k + 2) ≡ 0 (mod 4)`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.AlmostRegular (Almost k-Regular Overpartitions and Ballantine-Merca Congruences). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.AlmostRegular (Almost k-Regular Overpartitions and Ballantine-Merca Congruences). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.AlmostRegular (Almost k-Regular Overpartitions and Ballantine-Merca Congruences). (5 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Hirschhorn & Sellers 2006](https://doi.org/10.1007/s00026-006-0293-7), *Arithmetic Properties of Overpartitions into Odd Parts*; [Cui & Gu 2013](https://doi.org/10.1016/j.aam.2013.06.002), *Arithmetic properties of l-regular partitions*; [Ballantine & Merca 2016](https://doi.org/10.1186/s13660-015-0952-5), *Padovan numbers as sums over partitions into odd parts*


### Analytic Convergence, $q$-Pochhammer Products, and Square-Theta Reciprocity for Overpartitions

`PaperLib.Combinatorics.Overpartition.Analytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Overpartition/Analytic.lean) · 54 public theorems · 1 definitions · 642 lines

Unit-disc analytic convergence, infinite-product and $q$-Pochhammer evaluations, and alternating square-theta reciprocity for the overpartition generating function $\sum_{n = 0}^\infty \overline{p}(n) q^n$ on $\lVert q \rVert < 1$ over any complete normed field $\mathbb{k}$, specialized to $\mathbb{R}$ ($|q| < 1$) and $\mathbb{C}$ ($\lVert q \rVert < 1$).

**Main declarations**

- **Parity-weight bridge & small values (`Nat.Partition`)**: `overpartitionWeight`, `overpartitionWeight_def`, `overpartitionWeight_apply`, `overpartitionWeight_zero`, `overpartitionWeight_one`, `overpartitionWeight_two_mul`, `overpartitionWeight_two_mul_add_one`, `overpartitionWeight_le_two`, `one_le_overpartitionWeight`, `hasPolyWeightGrowth_overpartitionWeight`, `overpartitionCount_eq_weightedPartitionCount`, `overpartitionSeries_eq_weightedPartitionSeries`, `overpartitionCount_four`, `overpartitionCount_five`.
- **Alternating square-theta identity (`QSeries`)**: `summable_norm_neg_one_zpow_mul_pow_natAbs_sq`, `summable_neg_one_zpow_mul_pow_natAbs_sq`, `summable_norm_neg_one_pow_mul_pow_succ_sq`, `summable_neg_one_pow_mul_pow_succ_sq`, `tsum_neg_one_zpow_mul_pow_natAbs_sq_eq_qPochhammerInf`, `one_add_two_mul_tsum_neg_one_pow_mul_pow_succ_sq_eq_qPochhammerInf`, `qPochhammerInf_even_mul_odd_sq_ne_zero`, `tsum_neg_one_zpow_mul_pow_natAbs_sq_ne_zero`.
- **Unit-disc convergence, products & theta reciprocity (`Nat.Partition`)**: `summable_norm_overpartitionCount_mul_pow`, `summable_overpartitionCount_mul_pow`, `hasProd_overpartition_inv_one_sub_mul_one_add`, `tsum_overpartitionCount_eq_tprod`, `hasSum_overpartitionCount_qPochhammerInf_div`, `tsum_overpartitionCount_eq_qPochhammerInf_div`, `tsum_overpartitionCount_eq_inv_qPochhammerInf_even_mul_odd_sq`, `tsum_overpartitionCount_eq_one_div_qPochhammerInf_even_mul_odd_sq`, `tsum_overpartitionCount_mul_tsum_neg_one_zpow_sq_eq_one`, `tsum_overpartitionCount_eq_inv_tsum_neg_one_zpow_sq`, `qPochhammerInf_real_self_pos`, `qPochhammerInf_real_neg_self_pos`, `tsum_real_overpartitionCount_*`, `tsum_complex_overpartitionCount_*`, `tsum_real_overpartitionCount_pos`, `not_summable_real_overpartitionCount_of_one_le_abs`, `not_summable_complex_overpartitionCount_of_one_le_norm`, `summable_real_overpartitionCount_half`, `one_lt_tsum_real_overpartitionCount_half`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Analytic (Analytic Convergence, q-Pochhammer Products, and Square-Theta Reciprocity for Overpartitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Hardy & Ramanujan 1918)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Analytic (Analytic Convergence, q-Pochhammer Products, and Square-Theta Reciprocity for Overpartitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Hardy & Ramanujan 1918)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Analytic (Analytic Convergence, q-Pochhammer Products, and Square-Theta Reciprocity for Overpartitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Hardy & Ramanujan 1918)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Analytic (Analytic Convergence, q-Pochhammer Products, and Square-Theta Reciprocity for Overpartitions). (9 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Hardy & Ramanujan 1918)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Hirschhorn & Sellers 2006](https://doi.org/10.1007/s00026-006-0293-7), *Arithmetic Properties of Overpartitions into Odd Parts*; [Cui & Gu 2013](https://doi.org/10.1016/j.aam.2013.06.002), *Arithmetic properties of l-regular partitions*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulaae in Combinatory Analysis*


### Overpartitions and Parity-Restricted Partitions

`PaperLib.Combinatorics.Overpartition.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Overpartition/Basic.lean) · 76 public theorems · 22 definitions · 965 lines

Enumerative foundations of overpartitions (`\overline{p}(n)`), overpartitions into odd parts (`\overline{p}_o(n)`), partitions with odd or even parts distinct (`\mathrm{pod}(n)`, `\mathrm{ped}(n)`), partitions with parts `≢ 2 (mod 4)` (`P_2(n)`), and bipartitions into distinct parts (`\overline{q}(n)`) directly on Mathlib's canonical `Nat.Partition n`.

**Main declarations**

- `Nat.Partition.IsOverpartition`, `Nat.Partition.overpartitions`, `Nat.Partition.overpartitionCount`, `Nat.Partition.overpartitionsEquiv`, `Nat.Partition.overpartitionCount_eq_sum_distincts_mul_partition`, `Nat.Partition.overpartitionCount_eq_sum_antidiagonal`, `Nat.Partition.overpartitionCount_eq_sum_two_pow`, `Nat.Partition.even_overpartitionCount_of_pos`
- `Nat.Partition.IsOddOverpartition`, `Nat.Partition.oddOverpartitions`, `Nat.Partition.oddOverpartitionCount`, `Nat.Partition.oddOverpartitionsEquiv`, `Nat.Partition.oddOverpartitionCount_eq_sum_oddDistincts_mul_odds`, `Nat.Partition.oddOverpartitionCount_eq_sum_distincts_mul_oddDistincts`, `Nat.Partition.oddOverpartitionCount_eq_sum_antidiagonal`, `Nat.Partition.oddOverpartitionCount_eq_sum_antidiagonal_distincts`, `Nat.Partition.oddOverpartitionCount_eq_sum_two_pow`, `Nat.Partition.even_oddOverpartitionCount_of_pos`, `Nat.Partition.oddOverpartitionCount_mod_two_of_pos`
- `Nat.Partition.IsOddDistinctPart`, `Nat.Partition.oddDistinctParts`, `Nat.Partition.podCount`, `Nat.Partition.oddDistinctPartsEquiv`, `Nat.Partition.podCount_eq_sum_antidiagonal`
- `Nat.Partition.IsEvenDistinctPart`, `Nat.Partition.evenDistinctParts`, `Nat.Partition.pedCount`, `Nat.Partition.evenDistinctPartsEquiv`, `Nat.Partition.pedCount_eq_sum_antidiagonal`
- `Nat.Partition.notTwoModFour`, `Nat.Partition.notTwoModFourCount`, `Nat.Partition.distinctBipartitions`, `Nat.Partition.distinctBipartitionCount`, `Nat.Partition.distinctBipartitionCount_eq_sum_range`, `Nat.Partition.distinctBipartitionCount_eq_sum_antidiagonal`, `Nat.Partition.card_partition_five`

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Basic (Overpartitions and Parity-Restricted Partitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Basic (Overpartitions and Parity-Restricted Partitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Basic (Overpartitions and Parity-Restricted Partitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Basic (Overpartitions and Parity-Restricted Partitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Basic (Overpartitions and Parity-Restricted Partitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Basic (Overpartitions and Parity-Restricted Partitions). (1 declaration; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Hirschhorn & Sellers 2006](https://doi.org/10.1007/s00026-006-0293-7), *Arithmetic Properties of Overpartitions into Odd Parts*; [Cui & Gu 2013](https://doi.org/10.1016/j.aam.2013.06.002), *Arithmetic properties of l-regular partitions*; [Ballantine & Merca 2016](https://doi.org/10.1186/s13660-015-0952-5), *Padovan numbers as sums over partitions into odd parts*


### Integer Partitions into Even Parts

`PaperLib.Combinatorics.Overpartition.EvenParts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Overpartition/EvenParts.lean) · 22 public theorems · 5 definitions · 381 lines

Enumerative foundations, halving bijection, ordinary generating formal power series, infinite product representation, and analytic unit-disc generating-function evaluation for integer partitions into even parts (`Nat.Partition.evenParts`) on `Nat.Partition`.

**Main declarations**

- `Nat.Partition.evenParts`, `Nat.Partition.evenParts_def`, `Nat.Partition.mem_evenParts`: the finite set of partitions of `n` into even parts and its membership characterization.
- `Nat.Partition.evenPartitionCount`, `Nat.Partition.evenPartitionCount_def`, `Nat.Partition.evenPartitionCount_zero`, `Nat.Partition.evenPartitionCount_of_odd`: the counting function of partitions into even parts, its evaluation at `0`, and vanishing at odd integers.
- `Nat.Partition.evenPartsEquiv`, `Nat.Partition.evenPartsEquiv_apply_parts`, `Nat.Partition.evenPartsEquiv_symm_apply_parts`, `Nat.Partition.evenPartitionCount_two_mul`: the canonical halving equivalence `{p // p ∈ evenParts (2 * m)} ≃ Nat.Partition m` and the identity `evenPartitionCount (2 * m) = Fintype.card (Nat.Partition m)`.
- `Nat.Partition.evenPartitionSeries`, `Nat.Partition.evenPartitionSeries_def`, `Nat.Partition.coeff_evenPartitionSeries`, `Nat.Partition.constantCoeff_evenPartitionSeries`, `Nat.Partition.map_evenPartitionSeries`, `Nat.Partition.evenPartitionSeries_eq_expand_two_partitionSeries`: the ordinary generating series in `R⟦X⟧` and its `2`-expansion identity in terms of `Nat.Partition.partitionSeries`.
- `Nat.Partition.hasProd_evenPartitionSeries`, `Nat.Partition.evenPartitionSeries_eq_tprod`: infinite product representation $\prod_{n \ge 0} (1 - X^{2(n + 1)})^{-1}$ in `PowerSeries.WithPiTopology`.
- `Nat.Partition.summable_norm_evenPartitionCount_mul_pow`, `Nat.Partition.hasSum_evenPartitionSeries_eval`, `Nat.Partition.tsum_evenPartitionCount_eq_one_div_qPochhammerInf`: absolute convergence and analytic evaluation $(q^2; q^2)_\infty^{-1}$ on `‖q‖ < 1` over any complete normed field.
- `Nat.Partition.evenPartitionCount_one`, `Nat.Partition.evenPartitionCount_two`, `Nat.Partition.evenPartitionCount_four`, `Nat.Partition.exists_mem_evenParts_and_not_two`: small exact evaluations and explicit membership and non-membership examples at `n = 2`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.EvenParts (Integer Partitions into Even Parts). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.EvenParts (Integer Partitions into Even Parts). (7 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Hirschhorn & Sellers 2006](https://doi.org/10.1007/s00026-006-0293-7), *Arithmetic Properties of Overpartitions into Odd Parts*; [Cui & Gu 2013](https://doi.org/10.1016/j.aam.2013.06.002), *Arithmetic properties of l-regular partitions*; [Ballantine & Merca 2016](https://doi.org/10.1186/s13660-015-0952-5), *Padovan numbers as sums over partitions into odd parts*


### Generating Series and Infinite Products for Overpartitions

`PaperLib.Combinatorics.Overpartition.GeneratingSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Overpartition/GeneratingSeries.lean) · 94 public theorems · 9 definitions · 969 lines

Formal power series generating functions, Cauchy-convolution factorizations, infinite product expansions in `PowerSeries.WithPiTopology`, Euler pentagonal relations, equinumerosity of `\mathrm{pod}(n)` and `P_2(n)`, and `2`-dissection bridges for overpartitions and parity-restricted partitions over arbitrary commutative semirings and rings.

**Main declarations**

- `Nat.Partition.distinctsSeries`, `Nat.Partition.oddsSeries`, `Nat.Partition.oddDistinctsSeries`, `Nat.Partition.overpartitionSeries`, `Nat.Partition.oddOverpartitionSeries`, `Nat.Partition.podSeries`, `Nat.Partition.pedSeries`, `Nat.Partition.notTwoModFourSeries`, `Nat.Partition.distinctBipartitionSeries`: canonical ordinary generating series in `R⟦X⟧`.
- `Nat.Partition.oddsSeries_eq_distinctsSeries`, `Nat.Partition.overpartitionSeries_eq_distinctsSeries_mul_partitionSeries`, `Nat.Partition.oddOverpartitionSeries_eq_oddDistinctsSeries_mul_oddsSeries`, `Nat.Partition.oddOverpartitionSeries_eq_oddDistinctsSeries_mul_distinctsSeries`, `Nat.Partition.podSeries_eq_oddDistinctsSeries_mul_expand_partitionSeries`, `Nat.Partition.pedSeries_eq_oddsSeries_mul_expand_distinctsSeries`, `Nat.Partition.distinctBipartitionSeries_eq_distinctsSeries_sq`: Cauchy-convolution identities.
- `Nat.Partition.hasProd_distinctsSeries`, `Nat.Partition.hasProd_oddDistinctsSeries`, `Nat.Partition.hasProd_oddsSeries`, `Nat.Partition.hasProd_overpartitionSeries`, `Nat.Partition.hasProd_oddOverpartitionSeries`, `Nat.Partition.hasProd_podSeries`, `Nat.Partition.hasProd_pedSeries`, `Nat.Partition.hasProd_notTwoModFourSeries`, `Nat.Partition.distinctBipartitionSeries_eq_tprod`: infinite product representations.
- `Nat.Partition.distinctsSeries_mul_pentagonalSeries`, `Nat.Partition.overpartitionSeries_mul_pentagonalSeries_sq`, `Nat.Partition.oddOverpartitionSeries_mul_pentagonalSeries`, `Nat.Partition.podSeries_mul_expand_two_pentagonalSeries`, `Nat.Partition.pedSeries_mul_pentagonalSeries`, `Nat.Partition.notTwoModFourCount_eq_podCount`, `Nat.Partition.notTwoModFourSeries_eq_podSeries`, `Nat.Partition.oddOverpartitionSeries_mul_expand_two_distinctsSeries`, `Nat.Partition.oddOverpartitionSeries_eq_expand_two_overpartitionSeries_mul`: pentagonal relations, equinumerosity `P_2(n) = \mathrm{pod}(n)`, and generating-series bridges.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.GeneratingSeries (Generating Series and Infinite Products for Overpartitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Hardy & Ramanujan 1918)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.GeneratingSeries (Generating Series and Infinite Products for Overpartitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Hardy & Ramanujan 1918)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.GeneratingSeries (Generating Series and Infinite Products for Overpartitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Hardy & Ramanujan 1918)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.GeneratingSeries (Generating Series and Infinite Products for Overpartitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Hardy & Ramanujan 1918)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.GeneratingSeries (Generating Series and Infinite Products for Overpartitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Hardy & Ramanujan 1918)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.GeneratingSeries (Generating Series and Infinite Products for Overpartitions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Hardy & Ramanujan 1918)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.GeneratingSeries (Generating Series and Infinite Products for Overpartitions). (4 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Hardy & Ramanujan 1918)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Hirschhorn & Sellers 2006](https://doi.org/10.1007/s00026-006-0293-7), *Arithmetic Properties of Overpartitions into Odd Parts*; [Cui & Gu 2013](https://doi.org/10.1016/j.aam.2013.06.002), *Arithmetic properties of l-regular partitions*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulaae in Combinatory Analysis*


### Multi-Overpartitions, Infinite Theta Products, and Mod-4 Congruences

`PaperLib.Combinatorics.Overpartition.MultiOverpartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Overpartition/MultiOverpartition.lean) · 65 public theorems · 13 definitions · 1,092 lines

Enumerative foundations and generating-series identities for `k`-component overpartitions (`MultiOverpartition k n`) and odd overpartitions (`OddMultiOverpartition k n`), together with the Hirschhorn–Sellers theta-function product factorization for `oddOverpartitionSeries` and the complete unconditional modulo-`4` characterization of `oddOverpartitionCount n`.

**Main declarations**

- `Nat.Partition.MultiOverpartition`, `Nat.Partition.OddMultiOverpartition`, `Nat.Partition.overpartitionMultiCount`, `Nat.Partition.oddOverpartitionMultiCount`, `Nat.Partition.multiOverpartitionZeroEquiv`, `Nat.Partition.multiOverpartitionOneEquiv`, `Nat.Partition.multiOverpartitionSuccEquiv`, `Nat.Partition.oddMultiOverpartitionZeroEquiv`, `Nat.Partition.oddMultiOverpartitionOneEquiv`, `Nat.Partition.oddMultiOverpartitionSuccEquiv`, and exact recurrences (`*_zero_left`, `*_one_left`, `*_succ_left`, `*_zero_right`).
- `Nat.Partition.exampleOddMultiOverpartitionThreeFifteen`, `Nat.Partition.oddOverpartitionMultiCount_zero_three`, `Nat.Partition.oddOverpartitionMultiCount_one_three`, `Nat.Partition.oddOverpartitionMultiCount_two_four`, `Nat.Partition.oddOverpartitionMultiCount_four_one`.
- `Nat.Partition.overpartitionMultiSeries`, `Nat.Partition.oddOverpartitionMultiSeries`, `Nat.Partition.overpartitionMultiSeries_eq_pow`, `Nat.Partition.oddOverpartitionMultiSeries_eq_pow`, `Nat.Partition.oddOverpartitionSeries_mul_pentagonal_sq_expand_four`, `Nat.Partition.overpartitionMultiSeries_mul_pentagonalSeries_pow`, `Nat.Partition.oddOverpartitionMultiSeries_mul_pentagonalSeries_pow`, `Nat.Partition.hasProd_overpartitionMultiSeries`, `Nat.Partition.overpartitionMultiSeries_eq_tprod`, `Nat.Partition.hasProd_oddOverpartitionMultiSeries`, `Nat.Partition.oddOverpartitionMultiSeries_eq_tprod`.
- `Nat.Partition.overpartitionSeries_eq_ramanujanPhi_mul_expand_two_overpartitionSeries_sq`, `Nat.Partition.oddOverpartitionSeries_eq_ramanujanPhi_mul_expand_two_overpartitionSeries`, `Nat.Partition.hasProd_oddOverpartitionSeries_ramanujanPhi`, `Nat.Partition.oddOverpartitionSeries_eq_ramanujanPhi_mul_tprod`, `Nat.Partition.oddOverpartitionSeries_mul_expand_two_rescale_neg_one_ramanujanPhi`, `Nat.Partition.oddOverpartitionCount_mod_four`, `Nat.Partition.oddOverpartitionCount_mod_four_eq_zero_iff`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.MultiOverpartition (Multi-Overpartitions, Infinite Theta Products, and Mod-4 Congruences). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.MultiOverpartition (Multi-Overpartitions, Infinite Theta Products, and Mod-4 Congruences). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.MultiOverpartition (Multi-Overpartitions, Infinite Theta Products, and Mod-4 Congruences). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.MultiOverpartition (Multi-Overpartitions, Infinite Theta Products, and Mod-4 Congruences). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.MultiOverpartition (Multi-Overpartitions, Infinite Theta Products, and Mod-4 Congruences). (5 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Hirschhorn & Sellers 2006](https://doi.org/10.1007/s00026-006-0293-7), *Arithmetic Properties of Overpartitions into Odd Parts*; [Cui & Gu 2013](https://doi.org/10.1016/j.aam.2013.06.002), *Arithmetic properties of l-regular partitions*; [Ballantine & Merca 2016](https://doi.org/10.1186/s13660-015-0952-5), *Padovan numbers as sums over partitions into odd parts*


### $\ell$-Regular Partitions, Pentagonal Reciprocity, and Analytic Generating Functions

`PaperLib.Combinatorics.Overpartition.Regular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Overpartition/Regular.lean) · 33 public theorems · 4 definitions · 750 lines

Enumerative foundations and generating functions for $\ell$-regular partitions ($b_\ell(n)$, partitions with no part divisible by $\ell$) on `Nat.Partition`, formal infinite products and pentagonal reciprocity in `PowerSeries.WithPiTopology`, and analytic unit-disc evaluations in terms of `TauCeti.qPochhammerInf` for `partitionSeries`, `regularPartitionSeries`, `podSeries`, `distinctsSeries`, and `overpartitionSeries`.

**Main declarations**

- `Nat.Partition.regularPartitions`, `Nat.Partition.regularPartitionCount`, `Nat.Partition.regularPartitionSeries` (with API and general non-vacuity witness for `2 ≤ l`).
- `Nat.Partition.hasProd_regularPartitionSeries`, `Nat.Partition.hasProd_regularPartitionSeries_of_ne_zero`, `Nat.Partition.regularPartitionSeries_mul_pentagonalSeries`, `Nat.Partition.regularPartitionSeries_eq_expand_mul_partitionSeries`, `Nat.Partition.regularPartitionSeries_eq_tprod`, `Nat.Partition.regularPartitionSeries_eq_tprod_inv`, `Nat.Partition.sum_Icc_pentagonal_regularPartitionCount`.
- `Nat.Partition.hasSum_restricted_eval`, `Nat.Partition.summable_norm_restricted_eval`, `Nat.Partition.hasSum_restricted_eval_norm_lt_one`, `Nat.Partition.hasSum_partitionSeries_eval`, `Nat.Partition.hasSum_regularPartitionSeries_eval`, `Nat.Partition.hasSum_podSeries_eval`, `Nat.Partition.hasSum_distinctsSeries_eval`, `Nat.Partition.hasSum_overpartitionSeries_eval`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Regular (ell-Regular Partitions, Pentagonal Reciprocity, and Analytic Generating Functions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Regular (ell-Regular Partitions, Pentagonal Reciprocity, and Analytic Generating Functions). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Regular (ell-Regular Partitions, Pentagonal Reciprocity, and Analytic Generating Functions). (3 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Hirschhorn & Sellers 2006](https://doi.org/10.1007/s00026-006-0293-7), *Arithmetic Properties of Overpartitions into Odd Parts*; [Cui & Gu 2013](https://doi.org/10.1016/j.aam.2013.06.002), *Arithmetic properties of l-regular partitions*; [Ballantine & Merca 2016](https://doi.org/10.1186/s13660-015-0952-5), *Padovan numbers as sums over partitions into odd parts*


### Overpartition $t$-Tuples and Odd-Part Overpartition $t$-Tuples

`PaperLib.Combinatorics.Overpartition.Tuples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Overpartition/Tuples.lean) · 40 public theorems · 9 definitions · 658 lines

Enumerative definitions, cardinality recurrences, canonical equivalences, generating series as `t`-th powers, and denominator-free `q`-Pochhammer / Euler pentagonal relations for overpartition `t`-tuples (`\overline{p}_t(n)`) and overpartition `t`-tuples into odd parts (`\overline{OPT}_t(n)`), directly on `Nat.Partition.overpartitions` and `Nat.Partition.oddOverpartitions`.

**Main declarations**

- `Nat.Partition.overpartitionTuples`, `Nat.Partition.overpartitionTupleCount`, `Nat.Partition.oddOverpartitionTuples`, `Nat.Partition.oddOverpartitionTupleCount`: canonical finite sets of `t`-tuples of overpartitions (respectively odd-part overpartitions) summing to `n`, together with their counts, `@[simp]` membership/initial evaluations, `t = 1` equivalences, and antidiagonal convolution recurrences (`*_succ`).
- `Nat.Partition.overpartitionTupleSeries`, `Nat.Partition.oddOverpartitionTupleSeries`: ordinary generating series in `R⟦X⟧`, proved equal to `overpartitionSeries R ^ t` and `oddOverpartitionSeries R ^ t`.
- `Nat.Partition.overpartitionTupleSeries_mul_pentagonalSeries_pow`, `Nat.Partition.overpartitionTupleSeries_eq_expand_mul_ringInverse`, `Nat.Partition.oddOverpartitionSeries_mul_pentagonalSeries_sq_mul_expand_four`, `Nat.Partition.oddOverpartitionTupleSeries_mul_pentagonalSeries_pow`, `Nat.Partition.oddOverpartitionTupleSeries_eq_expand_mul_ringInverse`: denominator-free and `Ring.inverse` generating-function identities `(X^2; X^2)_\infty^t / (X; X)_\infty^{2t}` and `(X^2; X^2)_\infty^{3t} / ((X; X)_\infty^{2t} (X^4; X^4)_\infty^t)`.
- `Nat.Partition.overpartitionTupleCount_two_one`, `Nat.Partition.oddOverpartitionTupleCount_two_two`, `Nat.Partition.exists_overpartitionTuples_and_not`: exact non-triviality and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Tuples (Overpartition t-Tuples and Odd-Part Overpartition t-Tuples). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Tuples (Overpartition t-Tuples and Odd-Part Overpartition t-Tuples). (15 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in Overpartition.Tuples (Overpartition t-Tuples and Odd-Part Overpartition t-Tuples). (10 declarations; Hirschhorn & Sellers 2006; Cui & Gu 2013; Ballantine & Merca 2016)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Hirschhorn & Sellers 2006](https://doi.org/10.1007/s00026-006-0293-7), *Arithmetic Properties of Overpartitions into Odd Parts*; [Cui & Gu 2013](https://doi.org/10.1016/j.aam.2013.06.002), *Arithmetic properties of l-regular partitions*; [Ballantine & Merca 2016](https://doi.org/10.1186/s13660-015-0952-5), *Padovan numbers as sums over partitions into odd parts*


