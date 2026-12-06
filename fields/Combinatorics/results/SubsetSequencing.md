# Subset Sequencing

Area `PaperLib.Combinatorics.SubsetSequencing` of DeepMind's PaperLib: 2 modules, 98 public theorems, 18 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 81 | Subset Orderings, Partial-Sum Sequencings, Graham's Conjecture, and Splitting |
| `Rectification` | 17 | Multiplicative Rectification in Cyclic Groups via Additive Dimension |

### Subset Orderings, Partial-Sum Sequencings, Graham's Conjecture, and Splitting

`PaperLib.Combinatorics.SubsetSequencing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubsetSequencing/Basic.lean) · 81 public theorems · 18 definitions · 1,342 lines

Flags: states conjecture(s)

Foundational infrastructure for subset partial-sum sequencing in additive groups, Graham's conjecture on cyclic groups of prime order, and balanced 4-partition anti-concentration for additively dissociated sets, bridging `Finset` orderings and `t`-weak sequencings with the canonical set-level predicates in `PaperLib.GroupTheory.Sequenceable.Subset`:

1. **Subset orderings (`Finset.IsOrdering`)**: injective enumerations `a : Fin #A → G` of a finite subset `A : Finset G`, together with range, image, sum, existence, and `Set.range`-equivalence lemmas (`Finset.isOrdering_iff_injective_range`).
2. **Partial-sum sequencing predicates (`SubsetSequencing.*` and `Finset.*`)**: sequence-level predicates `SubsetSequencing.HasDistinctPartialSums` (distinctness of `partialSum a` without requiring injectivity of `a`, contrasted with `HasDistinctPartialSum`), `SubsetSequencing.IsPartialSumSequencing`, `SubsetSequencing.IsWeakPartialSumSequencing`, and `SubsetSequencing.IsStrictWeakPartialSumSequencing`, together with subset-level predicates `Finset.IsDistinctPartialSumOrdering`, `Finset.HasDistinctPartialSumOrdering`, `Finset.IsSequencing`, `Finset.IsSequenceable`, `Finset.IsWeakSequencing`, `Finset.IsWeakSequenceable`, `Finset.IsStrictWeakSequencing`, and `Finset.IsStrictWeakSequenceable`, and equivalence bridges to `IsAddSubsetSequencing` and `IsAddSubsetSequenceable`.
3. **Subinterval sum API and invariance**: telescoping identities expressing partial sums and their differences as contiguous subinterval sums, subinterval-nonvanishing characterizations (`SubsetSequencing.isWeakPartialSumSequencing_iff_forall_subinterval`, `SubsetSequencing.isPartialSumSequencing_iff_forall_subinterval`, and `Finset.Icc` delegation `SubsetSequencing.isPartialSumSequencing_iff_forall_Icc`), window-width monotonicity, base cases for `t ≤ 1` or `#A ≤ 1`, a strict-`1`-weak non-sequenceability counterexample on nonzero residues modulo an odd prime `p` (`ZMod.not_isStrictWeakSequenceable_one_erase_zero`), and transport under `AddEquiv` and `(ZMod k)ˣ` dilations.
4. **Graham's conjecture**: canonical valid-ordering formulation `ZMod.GrahamConjectureAt` and `ZMod.GrahamConjecture`, bridges from `GrahamSubsetConjectureFor` and `GrahamPrimeSubsetConjecture`, the zero-sum equivalence between valid orderings and classical sequencings, and the base case `p = 2`.
5. **Dissociated 4-splitting anti-concentration**: `Finset.balancedQuadPartitions`, nonemptiness when `4 ∣ #D`, the uniform anti-concentration bound `Finset.addDissociated_splitting_prob_le` (and its quarter-size specialization), and `ProbabilityTheory.uniformOn` measure versions.

**Main declarations**

- `Finset.IsOrdering`, `Finset.isOrdering_iff_injective_range`: injective enumerations of finite sets and their range characterization.
- `SubsetSequencing.HasDistinctPartialSums`, `SubsetSequencing.hasDistinctPartialSum_iff_injective_and_hasDistinctPartialSums`, `SubsetSequencing.IsPartialSumSequencing`, `SubsetSequencing.IsWeakPartialSumSequencing`, `SubsetSequencing.IsStrictWeakPartialSumSequencing`: sequence-level partial-sum conditions.
- `Finset.IsDistinctPartialSumOrdering`, `Finset.HasDistinctPartialSumOrdering`, `Finset.IsSequencing`, `Finset.IsSequenceable`, `Finset.isSequencing_iff_isAddSubsetSequencing`, `Finset.isSequenceable_iff_isAddSubsetSequenceable`, `Finset.isDistinctPartialSumOrdering_iff_isSequencing_of_sum_eq_zero`, `Finset.IsWeakSequencing`, `Finset.IsWeakSequenceable`, `Finset.IsStrictWeakSequencing`, `Finset.IsStrictWeakSequenceable`: subset-level sequencing predicates and `Sequenceable.Subset` bridges.
- `SubsetSequencing.partialSum_eq_sum_filter`, `SubsetSequencing.partialSum_sub_partialSum_eq`, `SubsetSequencing.isPartialSumSequencing_iff_forall_subinterval`, `SubsetSequencing.isPartialSumSequencing_iff_forall_Icc`, `SubsetSequencing.isWeakPartialSumSequencing_iff_forall_subinterval`, `Finset.IsOrdering.isWeakSequencing_of_le_one`, `Finset.isWeakSequenceable_of_le_one`, `Finset.isSequenceable_of_card_le_one`, `ZMod.not_isStrictWeakSequenceable_one_erase_zero`.
- `AddEquiv.isOrdering_comp`, `AddEquiv.isPartialSumSequencing_comp`, `AddEquiv.isWeakPartialSumSequencing_comp`, `AddEquiv.isSequenceable_map`, `AddEquiv.isWeakSequenceable_map`, `ZMod.isSequenceable_units_smul_iff`, `ZMod.isWeakSequenceable_units_smul_iff`: isomorphism and unit-dilation invariance.
- `ZMod.GrahamConjectureAt`, `ZMod.GrahamConjecture`, `ZMod.GrahamConjectureAt.of_grahamSubsetConjectureFor`, `ZMod.grahamConjecture_of_grahamPrimeSubsetConjecture`, `ZMod.grahamConjectureAt_two`, `ZMod.isSequenceable_and_hasDistinctPartialSumOrdering_two`: Graham's conjecture and bridges.
- `Finset.balancedQuadPartitions`, `Finset.balancedQuadPartitions_nonempty`, `Finset.addDissociated_splitting_prob_le`, `Finset.addDissociated_splitting_prob_le_quarter`, `Finset.uniformOn_addDissociated_splitting_le`, `Finset.uniformOn_addDissociated_splitting_toReal_le`: balanced 4-partition anti-concentration.

**Literature-linked results**

- *conjecture, close match* — Formalizes Graham's subset partial-sum sequencing conjecture at a fixed prime p for subsets of nonzero elements of ℤ/pℤ. (1 declaration; Costa, Morini, Pasotti & Pellegrini 2018; Hicks, Ollis & Schmitt 2019; Ollis 2013)
- *conjecture, close match* — Formalizes Graham's conjecture asserting that every subset of nonzero elements in ℤ/pℤ for prime p admits an ordering with distinct partial sums. (1 declaration; Costa, Morini, Pasotti & Pellegrini 2018; Hicks, Ollis & Schmitt 2019; Ollis 2013)
- *theorem, close match* — Proves closure and small-order partial-sum sequencing results, including the base case p = 2 and reduction from subgroup-splitting hypotheses for Graham's conjecture. (81 declarations; Costa, Morini, Pasotti & Pellegrini 2018; Hicks, Ollis & Schmitt 2019; Ollis 2013; Hsu & Keedwell 1984)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Costa, Morini, Pasotti & Pellegrini 2018](https://doi.org/10.1016/j.disc.2017.11.013), *A problem on partial sums in abelian groups*; [Hicks, Ollis & Schmitt 2019](https://doi.org/10.1002/jcd.21652), *Distinct partial sums in cyclic groups: polynomial method and constructive approaches*; [Ollis 2013](https://doi.org/10.37236/30), *Sequenceable Groups and Related Topics*; [Hsu & Keedwell 1984](https://doi.org/10.2140/pjm.1984.111.317), *Generalized complete mappings, neofields, sequenceable groups and block designs. I*


### Multiplicative Rectification in Cyclic Groups via Additive Dimension

`PaperLib.Combinatorics.SubsetSequencing.Rectification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SubsetSequencing/Rectification.lean) · 17 public theorems · 0 definitions · 800 lines

This module develops multiplicative rectification in cyclic groups `ZMod k` (`k ≥ 2`) controlled by the additive dimension `Finset.addDim` (`PaperLib.Combinatorics.Additive.AdditiveDimension`):

1. **Cube span cardinality bound**: any finite subset `D` of a finite abelian group satisfies `#D.addSpan ≤ 3 ^ #D` (`Finset.card_addSpan_le_three_pow`), and consequently any finite subset `S` satisfies `#S ≤ 3 ^ S.addDim` (`Finset.card_le_three_pow_addDim`).
2. **Modular norm representative bound**: `ZMod.abs_valMinAbs_le_of_intCast_eq` proves `|x.valMinAbs| ≤ |y|` for any integer representative `(y : ZMod k) = x`.
3. **Combinatorial pigeonhole rectification in `ZMod k`**: for `k ≥ 2` and a finite subset `B : Finset (ZMod k)` of additive dimension `h = B.addDim`:
- if `h = 0`, then `u = 1` gives `((u : ZMod k) * b).valMinAbs = 0` for all `b ∈ B` (`ZMod.exists_units_smul_valMinAbs_eq_zero`);
- if `0 < h` and `1 ≤ m` satisfies `m ^ h < k.minFac`, pigeonholing `Fin k.minFac → (Fin h → Fin m)` on a maximal additively dissociated subset `D ⊆ B` yields a unit `u : (ZMod k)ˣ` such that `|((u : ZMod k) * b).valMinAbs| * m ≤ h * (k - 1) < h * k` (`ZMod.exists_units_smul_valMinAbs_mul_le`, `ZMod.exists_units_smul_valMinAbs_lt`), and taking `m = Nat.ceil (p ^ (1 / h)) - 1` yields the full `≤ 2 * h * k / p ^ (1 / h)` chain (`ZMod.exists_units_smul_valMinAbs_le_rpow`).
4. **Analytic rectification regimes**: explicit-constant thresholds for any `C₀ ≥ 1` (and existential corollaries for any `C > 0`) in:
- the `(log p)^{1/2}` regime (`ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_le_sqrt_log`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_lt_sqrt_log`),
- the `#B ≤ M` `(log p) / log M` regime (`ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_le_log_div`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_le_mul_log_div`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_lt_log_div`) and combined `max` threshold (`ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_le_max`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_lt_max`), and
- the direct interval-denominator `(log p) / (3 * log M)` regime without `#B ≤ M` (`ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_le_log_div_three`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_minFac_ge_and_sqrt_log_le`).
5. **Wraparound-free integer lifting**: `ZMod.sum_eq_zero_iff_sum_valMinAbs_eq_zero`.

**Main declarations**

- `Finset.card_addSpan_le_three_pow`, `Finset.card_le_three_pow_addDim`: cube span and additive-dimension cardinality bounds.
- `ZMod.abs_valMinAbs_le_of_intCast_eq`, `ZMod.exists_units_smul_valMinAbs_eq_zero`, `ZMod.exists_units_smul_valMinAbs_mul_le`, `ZMod.exists_units_smul_valMinAbs_lt`, `ZMod.exists_units_smul_valMinAbs_le_rpow`: combinatorial pigeonhole rectification in `ZMod k`.
- `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_le_sqrt_log`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_lt_sqrt_log`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_le_log_div`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_le_mul_log_div`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_lt_log_div`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_le_max`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_lt_max`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_addDim_le_log_div_three`, `ZMod.exists_units_smul_valMinAbs_lt_div_of_minFac_ge_and_sqrt_log_le`: analytic rectification.
- `ZMod.sum_eq_zero_iff_sum_valMinAbs_eq_zero`: wraparound-free integer lifting of modular sums.

**Literature-linked results**

- *theorem, close match* — Proves multiplicative rectification in cyclic groups ℤ/kℤ controlled by additive Freiman dimension. (17 declarations; Bilu, Lev & Ruzsa 1998; Bedert & Kravitz 2025; Hicks, Ollis & Schmitt 2019)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Bilu, Lev & Ruzsa 1998](https://doi.org/10.1007/pl00009351), *Rectification Principles in Additive Number Theory*; [Bedert & Kravitz 2025](https://doi.org/10.1007/s11856-025-2871-6), *Graham’s rearrangement conjecture beyond the rectification barrier*; [Hicks, Ollis & Schmitt 2019](https://doi.org/10.1002/jcd.21652), *Distinct partial sums in cyclic groups: polynomial method and constructive approaches*


