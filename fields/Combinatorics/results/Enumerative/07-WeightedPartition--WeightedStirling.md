# Enumerative — WeightedPartition – WeightedStirling

Area `PaperLib.Combinatorics.Enumerative` of DeepMind's PaperLib: 460 modules, 19,898 public theorems, 3,691 definitions. This file is part 7 of 7 (5 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `WeightedPartition` | 69 | Sequence-Weighted Colored Partitions, Euler Products, and Kostant's Formula |
| `WeightedPartitionAnalytic` | 71 | Analytic Convergence and Infinite Products for Weighted Partition Generating Functions |
| `WeightedSet` | 25 | Finite-Type Weighted Sets and Ordinary Generating Series |
| `WeightedSimplex` | 18 | Discrete and Continuous Weighted Simplices, Packing Bounds, and Coordinate Sums |
| `WeightedStirling` | 18 | Carlitz's Weighted Stirling Numbers and Rahmani's Stirling-First Connection |

### Sequence-Weighted Colored Partitions, Euler Products, and Kostant's Formula

`PaperLib.Combinatorics.Enumerative.WeightedPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Enumerative/WeightedPartition.lean) · 69 public theorems · 8 definitions · 954 lines

Sequence-weighted colored integer partitions $p_\alpha(n)$, weighted divisor sums $\sigma_\alpha(m) := \sum_{d \mid m} d\,\alpha(d)$, formal generating series and Euler infinite products, plethystic exponential bridges, Euler's divisor-sum recurrence, Kostant's ordered-composition formula, a fast quadratic-time dynamic-programming evaluator, and canonical bridges to ordinary integer partitions and plane partitions.

**Main declarations**

- `Combinatorics.weightedDivisorSum`, `Combinatorics.weightedDivisorSum_pow_pred`: weighted divisor sum $\sigma_\alpha(m)$ and bridge to `ArithmeticFunction.sigma`.
- `Combinatorics.weightedPartitionCount`, `Combinatorics.weightedPartitionCountOn`: colored partition counts (canonically via `Finset.weightedFinsuppAntidiag`, so `α 0` is never read) and subset-restricted counts via `Set.indicator` (no `[DecidablePred]`).
- `PowerSeries.weightedPartitionSeries`, `PowerSeries.coeff_weightedPartitionSeries_eq_coeff_prod`, `PowerSeries.hasProd_weightedPartitionSeries`, `PowerSeries.weightedPartitionSeries_eq_tprod`, `PowerSeries.weightedPartitionSeries_eq_plethysticExp`, `PowerSeries.map_weightedPartitionSeries`, `PowerSeries.logOf_weightedPartitionSeries`, `PowerSeries.derivative_weightedPartitionSeries`: formal generating series, Euler infinite product, base change, and plethystic exponential bridge.
- `Combinatorics.mul_weightedPartitionCount_eq_sum_Icc`, `Combinatorics.weightedPartitionCount_two`: Euler's divisor-sum recurrence and degree-2 formula.
- `Combinatorics.natCast_weightedPartitionCount_eq_sum_range`, `Combinatorics.natCast_weightedPartitionCount_eq_sum_Icc`, `Combinatorics.weightedPartitionCount_eq_sum_range`, `Combinatorics.weightedPartitionCount_eq_sum_Icc`: Kostant's ordered-composition formula over commutative $\mathbb{Q}$-algebras and fields containing $\mathbb{Q}$.
- `Combinatorics.weightedPartitionCompute`, `Combinatorics.weightedPartitionCompute_eq`: fast pure-`Nat` quadratic-time dynamic-programming evaluator.
- `Combinatorics.weightedPartitionCount_const_one`, `Combinatorics.weightedPartitionCount_id`, `PowerSeries.weightedPartitionSeries_const_one`, `PowerSeries.weightedPartitionSeries_id`, `Combinatorics.weightedPartitionCount_const_one_le_two_pow_sub_one`, `Combinatorics.weightedPartitionCount_const_one_le_two_pow`: bridges to `Nat.Partition`, `PlanePartition`, and exponential upper bounds.
- `Combinatorics.exists_distinct_weightedPartitionCount_witness`, `PowerSeries.weightedPartitionSeries_id_ne_const_one`: non-vacuity and separation witnesses.

**Literature-linked results**

- *theorem, close match* — Formal Euler infinite-product and plethystic-exponential identities, Euler's weighted divisor-sum recurrence, Kostant's composition formula, and plane-partition specialization. (69 declarations; Meinardus 1953; Kostant 1959; Stanley 1971)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Meinardus 1953](https://doi.org/10.1007/bf01180268), *Asymptotische Aussagen über Partitionen*; [Kostant 1959](https://doi.org/10.1090/s0002-9947-1959-0109192-6), *A formula for the multiplicity of a weight*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley 1971](https://doi.org/10.1002/sapm1971502167), *Theory and Application of Plane Partitions: Part 1*


### Analytic Convergence and Infinite Products for Weighted Partition Generating Functions

`PaperLib.Combinatorics.Enumerative.WeightedPartitionAnalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Enumerative/WeightedPartitionAnalytic.lean) · 71 public theorems · 2 definitions · 975 lines

Analytic unit-disc convergence ($|q| < 1$ over $\mathbb{R}$, $\lVert q \rVert < 1$ over $\mathbb{C}$, and uniformly over every complete normed field $\mathbb{k}$) for the sequence-weighted colored partition generating functions $\sum_{n = 0}^\infty p_\alpha(n) q^n$ of `PaperLib.Combinatorics.Enumerative.WeightedPartition`.

**Main declarations**

- Growth predicate: `HasPolyWeightGrowth`, `hasPolyWeightGrowth_def`, `hasPolyWeightGrowth_iff`, `hasPolyWeightGrowth_congr`, `HasPolyWeightGrowth.mono`, `hasPolyWeightGrowth_{const,id,pow, pow_pred,add,mul,const_mul,indicator,const_one,sq}`, `not_hasPolyWeightGrowth_two_pow`, `weightedDivisorSum_le_of_le`, `HasPolyWeightGrowth.summable_{succ_,}mul_pow`.
- Lower bounds: `weightedPartitionCount_single_eq_ite_dvd`, `le_weightedPartitionCount`, `one_le_weightedPartitionCount_mul`.
- Complete normed field core (`_of_summable` and `HasPolyWeightGrowth`): `summable_norm_weightedPartitionCount_mul_pow*`, `summable_weightedPartitionCount_mul_pow*`, `multipliable_inv_one_sub_pow*`, `tprod_inv_one_sub_pow_ne_zero*`, `hasProd_weightedPartitionCount*`, `hasSum_weightedPartitionCount_mul_pow_tprod`, `tsum_weightedPartitionCount_eq_tprod*`, `one_add_tsum_pnat_weightedPartitionCount_eq_tprod`, `tsum_weightedPartitionCountOn_eq_tprod*`, `one_add_tsum_pnat_weightedPartitionCountOn_eq_tprod`.
- Real (`|q| < 1`) & complex (`‖q‖ < 1`) specializations: `summable_norm_real_*`, `summable_real_*`, `multipliable_real_*`, `hasProd_real_*`, `hasSum_real_*`, `tsum_real_weightedPartitionCount_eq_tprod`, `tsum_real_weightedPartitionCount_pos`, `one_add_tsum_pnat_real_*`, `tsum_real_weightedPartitionCountOn_eq_tprod`, `summable_norm_complex_*`, `summable_complex_*`, `multipliable_complex_*`, `hasProd_complex_*`, `hasSum_complex_*`, `tsum_complex_weightedPartitionCount_eq_tprod`, `one_add_tsum_pnat_complex_*`, `tsum_complex_weightedPartitionCountOn_eq_tprod`.
- Euler, MacMahon, sharpness & witnesses: `tsum_{real,complex}_weightedPartitionCount_pow_pred_eq_tprod`, `tsum_{real,complex}_card_partition_eq_tprod`, `tsum_{real,complex}_natCard_planePartition_eq_tprod`, `not_summable_real_weightedPartitionCount_of_one_le_abs`, `not_summable_complex_weightedPartitionCount_of_one_le_norm`, `not_summable_real_weightedPartitionCount_two_pow_half`, `tsum_weightedPartitionCount_zero_eval`, `tprod_inv_one_sub_zero_pow`, `summable_real_weightedPartitionCount_const_one_half`, `one_lt_tsum_real_weightedPartitionCount_const_one_half`, `tsum_real_weightedPartitionCount_const_one_half_lt_id_half`.

**Literature-linked results**

- *theorem, close match* — Absolute unit-disc summability, unconditional Euler product convergence and nonvanishing, exact radius of convergence one, and analytic Euler and MacMahon identities. (71 declarations; Meinardus 1953; Brigham 1950; Hardy & Ramanujan 1918)

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Meinardus 1953](https://doi.org/10.1007/bf01180268), *Asymptotische Aussagen über Partitionen*; [Brigham 1950](https://doi.org/10.1090/s0002-9939-1950-0034409-3), *A General Asymptotic Formula for Partition Functions*; [Hardy & Ramanujan 1918](https://doi.org/10.1112/plms/s2-17.1.75), *Asymptotic Formulaae in Combinatory Analysis*


### Finite-Type Weighted Sets and Ordinary Generating Series

`PaperLib.Combinatorics.Enumerative.WeightedSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Enumerative/WeightedSet.lean) · 25 public theorems · 21 definitions · 572 lines

This module develops the combinatorial algebra of $\mathbb{N}$-weighted types (`Combinatorics.WeightedSet`), weight-preserving equivalences (`Combinatorics.WeightedEquiv`), and their ordinary generating series in `PowerSeries R`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Weighted sets and finite-type fibers (`WeightedSet`, `IsFiniteType`, `fiberCount`, `genSeries`)**: An $\mathbb{N}$-weighted type `A` has weight fibers `A.fiber n := {a | w a = n}`, finite-type predicate `A.IsFiniteType := ∀ n, (A.fiber n).Finite`, fiber cardinalities `A.fiberCount n := Nat.card (A.fiber n)`, and ordinary generating series `A.genSeries R := PowerSeries.mk fun n ↦ (A.fiberCount n : R)`.
2. **Weight-preserving equivalences (`WeightedEquiv`)**: Bijections commuting with weights preserve `IsFiniteType`, every `fiberCount n`, and `genSeries R`.
3. **Disjoint union, Cartesian product, and finite powers (`sum`, `prod`, `piFin`)**: Finite-type weighted sets are closed under disjoint union `A ⊕ B`, additive Cartesian product `A × B`, and $k$-tuples `Fin k → A`, with generating series `A.genSeries R + B.genSeries R`, `A.genSeries R * B.genSeries R`, and `(A.genSeries R) ^ k`.
4. **Positive-weight sequences (`posSeq`)**: When every element of a finite-type weighted set `A` has strictly positive weight, `List A` weighted by list sum is also of finite type and satisfies `(1 - A.genSeries R) * (posSeq A).genSeries R = 1` over any commutative ring `R`, illustrated by binary-string enumeration `binaryString_fiberCount`.

**Main definitions**

- `Combinatorics.WeightedSet`, `Combinatorics.WeightedSet.instCoeSort`, `Combinatorics.WeightedSet.fiber`, `Combinatorics.WeightedSet.IsFiniteType`, `Combinatorics.WeightedSet.fiberCount`, `Combinatorics.WeightedSet.genSeries`: weighted sets, weight fibers, finite-type condition, fiber counts, and ordinary generating series.
- `Combinatorics.WeightedEquiv`, `Combinatorics.WeightedEquiv.refl`, `Combinatorics.WeightedEquiv.symm`, `Combinatorics.WeightedEquiv.trans`, `Combinatorics.WeightedEquiv.fiberEquiv`: weight-preserving equivalences and fiber bijections.
- `Combinatorics.WeightedSet.sum`, `Combinatorics.WeightedSet.fiberSumEquiv`, `Combinatorics.WeightedSet.prod`, `Combinatorics.WeightedSet.fiberProdEquiv`, `Combinatorics.WeightedSet.unitZero`, `Combinatorics.WeightedSet.piFin`, `Combinatorics.WeightedSet.piFinZeroEquiv`, `Combinatorics.WeightedSet.piFinSuccEquiv`: disjoint union, additive Cartesian product, weight-`0` singleton unit, and finite tuple powers.
- `Combinatorics.WeightedSet.posSeq`, `Combinatorics.WeightedSet.fiberPosSeqEquiv`, `Combinatorics.WeightedSet.posSeqUnfoldEquiv`: finite lists weighted by entry sum and their length/recursive decompositions.

**Main results**

- `Combinatorics.WeightedSet.fiber_def`, `Combinatorics.WeightedSet.mem_fiber_iff`, `Combinatorics.WeightedSet.isFiniteType_def`, `Combinatorics.WeightedSet.fiberCount_def`, `Combinatorics.WeightedSet.genSeries_def`, `Combinatorics.WeightedSet.coeff_genSeries`, `Combinatorics.WeightedSet.constantCoeff_genSeries`: definitional, membership, and coefficient API.
- `Combinatorics.WeightedEquiv.isFiniteType_iff`, `Combinatorics.WeightedEquiv.fiberCount_eq`, `Combinatorics.WeightedEquiv.genSeries_eq`: invariance under weight-preserving equivalences.
- `Combinatorics.WeightedSet.IsFiniteType.sum`, `Combinatorics.WeightedSet.fiberCount_sum`, `Combinatorics.WeightedSet.genSeries_sum`, `Combinatorics.WeightedSet.IsFiniteType.prod`, `Combinatorics.WeightedSet.fiberCount_prod`, `Combinatorics.WeightedSet.genSeries_prod`, `Combinatorics.WeightedSet.isFiniteType_unitZero`, `Combinatorics.WeightedSet.fiberCount_unitZero`, `Combinatorics.WeightedSet.genSeries_unitZero`, `Combinatorics.WeightedSet.IsFiniteType.piFin`, `Combinatorics.WeightedSet.genSeries_piFin`: finite-type closure and generating-series homomorphisms.
- `Combinatorics.WeightedSet.length_le_weight_of_pos`, `Combinatorics.WeightedSet.IsFiniteType.posSeq`, `Combinatorics.WeightedSet.one_sub_mul_genSeries_posSeq`, `Combinatorics.WeightedSet.binaryString_fiberCount`: positive-weight sequence finiteness, geometric generating-series identity, and binary-string enumeration witness.

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Discrete and Continuous Weighted Simplices, Packing Bounds, and Coordinate Sums

`PaperLib.Combinatorics.Enumerative.WeightedSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Enumerative/WeightedSimplex.lean) · 18 public theorems · 8 definitions · 690 lines

Geometric and enumerative theory of `d`-dimensional weighted simplices with linear coordinate weights `1, 2, …, d` in `Combinatorics`: Lebesgue volume `W ^ d / (d!) ^ 2`, unit-cube and Euclidean block-packing binomial bounds, non-asymptotic exponential shift ratios, and two-sided coordinate-sum and total `ℓ₁`-sum bounds in terms of Mathlib's `(harmonic d : ℝ)`.

**Main declarations**

- `Combinatorics.weightedSimplex`, `Combinatorics.mem_weightedSimplex`, `Combinatorics.realWeightedSimplex`, `Combinatorics.volume_realWeightedSimplex`, `Combinatorics.volume_realWeightedSimplex_le_card_weightedSimplex`, `Combinatorics.card_weightedSimplex_le_volume_realWeightedSimplex`.
- `Combinatorics.card_weightedSimplex_lower`, `Combinatorics.card_weightedSimplex_upper`, `Combinatorics.card_weightedSimplex_add_mul_le`.
- `Combinatorics.le_sum_weightedSimplex_coord`, `Combinatorics.sum_weightedSimplex_coord_le`, `Combinatorics.le_sum_weightedSimplex_sum`, `Combinatorics.sum_weightedSimplex_sum_le`.

**Literature-linked results**

- *theorem, close match* — Exact Lebesgue volume formula, unit-cube and block-packing binomial bounds, exponential shift ratios, and harmonic coordinate-sum inequalities for weighted simplices. (22 declarations; Beck, Gessel & Komatsu 2001; Barvinok 2006)

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Beck, Gessel & Komatsu 2001](https://doi.org/10.37236/1592), *The Polynomial Part of a Restricted Partition Function Related to the Frobenius Problem*; [Barvinok 2006](https://doi.org/10.1090/s0025-5718-06-01836-9), *Computing the Ehrhart quasi-polynomial of a rational simplex*


### Carlitz's Weighted Stirling Numbers and Rahmani's Stirling-First Connection

`PaperLib.Combinatorics.Enumerative.WeightedStirling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Enumerative/WeightedStirling.lean) · 18 public theorems · 3 definitions · 777 lines

This module develops Carlitz's weighted Stirling polynomials and numbers of the second kind $S(n, i, x)$ over general semirings, commutative rings, and characteristic-zero fields, their specialization to Broder's $r$-Stirling numbers $\genfrac{\{}{\}}{0pt}{}{n + r}{i + r}_r$ at natural-number weights, their falling-Pochhammer, iterated forward-difference, and alternating-sum characterizations, Rahmani's signed Stirling-first connection identities, alternating factorial-binomial Stirling sums, and formal and complex exponential generating series.

**Main declarations**

- `Polynomial.weightedStirlingSecond`, `weightedStirlingSecond`, `weightedStirlingSecond_succ_left`, `weightedStirlingSecond_add`, `Nat.rStirlingSecond_add_eq_sum_choose`, `weightedStirlingSecond_natCast_eq_rStirlingSecond`, `add_pow_eq_sum_weightedStirlingSecond`, `add_natCast_pow_eq_sum_weightedStirlingSecond`: Carlitz's weighted Stirling polynomials and numbers of the second kind, triangular recurrence, binomial addition, $r$-Stirling bridge, and falling Pochhammer expansions.
- `factorial_mul_weightedStirlingSecond_eq_alternating_sum`, `factorial_mul_weightedStirlingSecond_eq_fwdDiff_iter`, `weightedStirlingSecond_eq_alternating_sum`, `weightedStirlingSecond_eq_fwdDiff_iter`: Carlitz's alternating-sum and iterated forward-difference characterizations.
- `Nat.sum_signedStirlingFirst_mul_stirlingSecond_of_lt`, `Nat.sum_signedStirlingFirst_mul_stirlingSecond_add`, `Nat.sum_neg_one_pow_factorial_mul_choose_mul_stirlingSecond`: Rahmani's connection identity and the alternating factorial-binomial Stirling sum.
- `PowerSeries.weightedStirlingSecondSeries`, `PowerSeries.weightedStirlingSecondSeries_eq`, `Complex.hasSum_weightedStirlingSecond_div_factorial`, `Complex.hasSum_weightedStirlingSecond_add_div_factorial`, `Real.hasSum_weightedStirlingSecond_div_factorial`: formal, complex, and real exponential generating series.

**Literature-linked results**

- *theorem, close match* — Triangular recurrences, r-Stirling specialization, iterated forward-difference formulas, signed Stirling-first connection identities, and exponential generating series. (34 declarations; Carlitz 1980; Carlitz 1980; Broder 1984)

**Sources**: [Comtet 1974](https://doi.org/10.1007/978-94-010-2196-8), *Advanced Combinatorics*; [Charalambides 2005](https://doi.org/10.1002/0471733180), *Combinatorial Methods in Discrete Distributions*; [Carlitz 1980](https://doi.org/10.1080/00150517.1980.12430168), *Weighted Stirling Numbers of the First and Second Kind - I*; [Carlitz 1980](https://doi.org/10.1080/00150517.1980.12430154), *Weighted Stirling Numbers of the First and Second Kind - II*; [Broder 1984](https://doi.org/10.1016/0012-365x(84)90161-4), *The r-Stirling numbers*


