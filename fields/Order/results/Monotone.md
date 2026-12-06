# Monotone

Area `PaperLib.Order.Monotone` of DeepMind's PaperLib: 14 modules, 718 public theorems, 85 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BalancingExtrema` | 90 | Robin-Hood Balancing Moves and Fixed-Sum Discrete Extrema |
| `DebreuRepresentation` | 72 | Total-Preorder Utilities, Perfect Separability, and Debreu's Representation Theorem |
| `DecreasingRearrangement` | 40 | Decreasing Rearrangements of Vanishing Positive Sequences |
| `DiscreteConvex` | 53 | Separable Discrete Convexity and Strict Balancing Uniqueness |
| `ErdosSzekeres` | 43 | The First Erdős–Szekeres Monotone Subsequence Theorem |
| `OrderPreservingCount` | 90 | Enumeration and Prefix-Extension Trees of Finite Order-Preserving Maps |
| `PrefixDominance` | 55 | Prefix-Sum Dominance and Positive Decreasing Cones |
| `RowMonotone` | 112 | Row-Monotone Matrices and the Burkill–Mirsky Theorem |
| `SignMonotone` | 39 | The Multi-Dimensional Erdős–Szekeres Theorem |
| `SubsequenceDecomposition` | 26 | Monotone Subsequence Decompositions of Finite Sequences |
| `TrapezoidalSequence` | 8 | Trapezoidal Finite Sequences |
| `UnimodalOn` | 25 | Unimodal Functions on Subsets and Intervals of Preorders |
| `UnimodalPolynomial` | 36 | Unimodal Polynomials and Andrews' Product Theorem |
| `UnimodalSequence` | 29 | Modes and Unimodality of Finite Sequences |

### Robin-Hood Balancing Moves and Fixed-Sum Discrete Extrema

`PaperLib.Order.Monotone.BalancingExtrema` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/BalancingExtrema.lean) · 90 public theorems · 8 definitions · 871 lines

Flags: 2 formalization caveats

Discrete order-theoretic optimization for functions `F : (Fin r → ℕ) → α` valued in a preordered type `α` on fixed-sum slices `{v : Fin r → ℕ | ∑ i, v i = S}`:

- **Robin-Hood moves (`balancingStep`)**: one-unit transfers incrementing `i` and decrementing `j` (`i ≠ j`), `@[simp, grind =]` API, permutation equivariance, reversibility, unit-gap swap, sum preservation, and exact sum-of-squares decrease `+ 2 * (v j - v i - 1)` for `v i < v j`.
- **Balanced and concentrated tuples (`IsBalancedFin`, `balancedFinTuple`, `IsConcentratedFin`, `concentratedFinTuple`)**: quotient–remainder characterization (`S / r` and `S / r + 1` with `S % r` upper entries when `0 < r`), single-coordinate concentration equivalence (`0 < r`), canonical constructors, and permutation uniqueness on fixed-sum slices.
- **Global fixed-sum extrema**: `IsPermInvariant`, `IsBalancingMonotoneOn`, `IsBalancingMonotone`, gap-two reduction (`v i + 2 ≤ v j`), global balanced maximum (`le_of_isBalancedFin`), and global concentrated minimum (`le_of_isConcentratedFin`).
- **Multinomial extrema, dual quadratic extrema, and witnesses**: exact transfer identity `(v i + 1) * multinomial (balancingStep v i j) = v j * multinomial v`, multinomial extrema, order-dual `∑ i, (v i) ^ 2` extrema and negative witness, the GNYZ length-first non-monotonicity witness at `r = 3, S = 8` (`![4, 4, 0]`, `![6, 1, 1]`, `![4, 2, 2]` giving `70`, `56`, `420`), and `[Nontrivial]` separation witnesses.

**Main declarations**

- `balancingStep`, `sum_balancingStep`, `sum_sq_balancingStep_add`, `sum_sq_balancingStep_lt`.
- `IsBalancedFin`, `isBalancedFin_iff_div_mod`, `exists_perm_of_isBalancedFin_of_sum_eq`, `balancedFinTuple`, `isBalancedFin_balancedFinTuple`, `sum_balancedFinTuple`.
- `IsConcentratedFin`, `isConcentratedFin_iff_exists_eq_sum`, `exists_perm_of_isConcentratedFin_of_sum_eq`, `concentratedFinTuple`, `isConcentratedFin_concentratedFinTuple`, `sum_concentratedFinTuple`.
- `IsPermInvariant`, `IsBalancingMonotoneOn`, `IsBalancingMonotone`, `isBalancingMonotoneOn_iff_gap_two`, `le_of_isBalancedFin`, `le_of_isConcentratedFin`.
- `isPermInvariant_multinomial`, `mul_multinomial_balancingStep`, `isBalancingMonotone_multinomial`, `multinomial_le_of_isBalancedFin`, `multinomial_eq_one_of_isConcentratedFin`, `one_le_multinomial_of_sum_eq`, `sum_sq_le_of_isBalancedFin`, `sum_sq_le_of_isConcentratedFin`, `not_isBalancingMonotoneOn_sum_sq`, `exists_multinomial_nonmonotone_support_card`.

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Marshall, Walkup & Wets 1967](https://doi.org/10.2140/pjm.1967.23.569), *Order-preserving functions: Applications to majorization and order statistics*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Total-Preorder Utilities, Perfect Separability, and Debreu's Representation Theorem

`PaperLib.Order.Monotone.DebreuRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/DebreuRepresentation.lean) · 72 public theorems · 11 definitions · 725 lines

This module develops real-valued and $(0, 1)$-valued utility representations of total preorders, countable bracketing and the Birkhoff--Milgram perfect-separability characterization, homogeneous and heterogeneous strict-contour continuity predicates, monotone Urysohn separation, Debreu's continuous utility representation theorem on arbitrary topological spaces, and the non-separability of the lexicographic plane $\mathbb{R} \times_{\mathrm{lex}} \mathbb{R}$ under standard Lean axioms.

**Main declarations**

- `Order.unitOpenScale`, `Order.unitOpenScale_mem_Ioo`, `Order.strictMono_unitOpenScale`, `Order.unitOpenScale_injective`, `Order.continuous_unitOpenScale`: rescaling into $(0, 1)$.
- `Order.IsIsotonic`, `Order.IsRichterPelegUtility`, `Order.RepresentsTotalPreorder`, `Order.isRichterPelegUtility_le_iff_strictMono`, `Order.representsTotalPreorder_le_iff_strictMono`, `Order.RepresentsTotalPreorder.unitOpenScale_comp`: isotonic, Richter--Peleg, and full utilities.
- `Order.IsPerfectlySeparable`, `Order.exists_countable_bracket_of_real_map`, `Order.RepresentsTotalPreorder.isPerfectlySeparable`, `Order.exists_representsTotalPreorder_iff_isPerfectlySeparable`, `Order.exists_representsTotalPreorder_Ioo_iff_isPerfectlySeparable`, `Order.exists_strictMono_iff_isPerfectlySeparable`: Birkhoff--Milgram representation theorem.
- `Order.IsUpperSemicontinuousRel`, `Order.IsLowerSemicontinuousRel`, `Order.IsContinuousStrictRel`, `Order.IsLeftContinuousRel`, `Order.IsRightContinuousRel`, `Order.IsBicontinuousRel`, `Order.RepresentsTotalPreorder.isContinuousStrictRel_of_continuous`, `Order.exists_continuous_isIsotonic_Icc_zero_one`, `Order.exists_continuous_representsTotalPreorder_Ioo`, `Order.exists_continuous_representsTotalPreorder_Ioo_iff`, `Order.exists_continuous_strictMono_Ioo`: contour continuity and Debreu's utility theorem.
- `Order.not_isPerfectlySeparable_lex_real`, `Order.not_exists_representsTotalPreorder_lex_real`, `Order.not_exists_strictMono_lex_real`: lexicographic plane non-separability witnesses.

**Sources**: [Richter 1966](https://doi.org/10.2307/1909773), *Revealed Preference Theory*; [Peleg 1970](https://doi.org/10.2307/1909243), *Utility Functions for Partially Ordered Topological Spaces*; [Herden & Mehta 1994](https://doi.org/10.1016/0165-4896(94)00748-9), *The continuous analogue and generalization of the classical Birkhoff-Milgram theorem*; [Jaffray 1975](https://doi.org/10.2307/1911340), *Existence of a Continuous Utility Function: An Elementary Proof*; [Lee 1972](https://doi.org/10.2307/1913862), *The Theorems of Debreu and Peleg for Ordered Topological Spaces*; [Beardon 1994](https://doi.org/10.2307/2951480), *The Utility Theorems of Wold, Debreu, and Arrow-Hahn*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*


### Decreasing Rearrangements of Vanishing Positive Sequences

`PaperLib.Order.Monotone.DecreasingRearrangement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/DecreasingRearrangement.lean) · 40 public theorems · 4 definitions · 651 lines

This module constructs and develops the decreasing rearrangement `Sequence.decRearr` of any strictly positive real sequence `a : ℕ → ℝ` converging to `0`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Strict rank order (`Sequence.rankLt`)**: index `i` strictly precedes `j` whenever `a j < a i`, or `a i = a j` and `i < j`. This relation is irreflexive, transitive, asymmetric, and trichotomous on `ℕ`.
2. **Rank bijection (`Sequence.rankSeq`)**: because `a j > 0` and `a i → 0`, only finitely many indices `i` satisfy `Sequence.rankLt a i j` (`Sequence.finite_setOf_rankLt`). Counting those strict predecessors defines `Sequence.rankSeq a ha_pos ha_lim : ℕ → ℕ`, which is strictly order-preserving with respect to `Sequence.rankLt a`, injective, and surjective onto `ℕ`.
3. **Decreasing permutation and rearrangement (`Sequence.decPerm`, `Sequence.decRearr`)**: inverting `Sequence.rankSeq` yields a permutation `Sequence.decPerm a ha_pos ha_lim` of `ℕ` such that `Sequence.decRearr a ha_pos ha_lim := a ∘ Sequence.decPerm a ha_pos ha_lim` is antitone, strictly positive, converges to `0`, majorizes every `m`-element subset sum via its first `m` partial sums (with attainment), and preserves summability, `HasSum`, and `tsum` (including compositions `∑' k, f (decRearr ... k)`).
4. **Fixed-point and separation properties**: already-antitone sequences are fixed by `Sequence.decRearr` (`Sequence.decRearr_eq_self_of_antitone`), exemplified by the geometric sequence `k ↦ (1 / 2 : ℝ) ^ k`, whereas the strictly increasing sequence `k ↦ 1 - (1 / 2 : ℝ) ^ (k + 1)` fails `Tendsto a atTop (nhds 0)` and admits no permutation making `a ∘ σ` antitone.

**Main definitions**

- `Sequence.rankLt`: strict rank comparison on `ℕ` induced by `a : ℕ → ℝ`.
- `Sequence.rankSeq`: rank bijection mapping `j : ℕ` to the number of `rankLt a`-predecessors.
- `Sequence.decPerm`: canonical permutation of `ℕ` placing `a` in non-increasing order.
- `Sequence.decRearr`: decreasing rearrangement `a ∘ Sequence.decPerm a ha_pos ha_lim`.

**Main results**

- `Sequence.rankLt_irrefl`, `Sequence.rankLt_trans`, `Sequence.rankLt_asymm`, `Sequence.rankLt_trichotomous`, `Sequence.le_of_rankLt`, `Sequence.le_of_not_rankLt`, `Sequence.rankLt_of_lt`: strict total order properties of `Sequence.rankLt`.
- `Sequence.finite_setOf_rankLt`, `Sequence.rankSeq_lt_rankSeq`, `Sequence.rankSeq_lt_iff_rankLt`, `Sequence.rankSeq_injective`, `Sequence.rankSeq_surjective`, `Sequence.rankSeq_bijective`, `Sequence.rankSeq_decPerm`, `Sequence.decPerm_rankSeq`, `Sequence.decPerm_symm_apply`: finiteness of predecessors, order-isomorphism, and bijectivity of `Sequence.rankSeq` and `Sequence.decPerm`.
- `Sequence.perm_tendsto_atTop`, `Sequence.decRearr_antitone`, `Sequence.decRearr_pos`, `Sequence.tendsto_decRearr_zero`: monotonicity, positivity, and vanishing limit of `Sequence.decRearr`.
- `Sequence.sum_le_sum_range_decRearr`, `Sequence.exists_finset_card_eq_sum_decRearr`: majorization of arbitrary `m`-element subset sums by prefix sums of `Sequence.decRearr` and equality attainment.
- `Sequence.summable_decRearr_iff`, `Sequence.hasSum_decRearr_iff`, `Sequence.tsum_comp_decRearr`, `Sequence.tsum_decRearr`: invariance of summability, `HasSum`, and `tsum`.
- `Sequence.decPerm_eq_refl_of_antitone`, `Sequence.decRearr_eq_self_of_antitone`, `Sequence.rankSeq_comp_perm_of_strictAnti`, `Sequence.decPerm_comp_perm_of_strictAnti`, `Sequence.decRearr_comp_perm_of_strictAnti`: fixed-point and permutation-invariance laws.
- `Sequence.exists_decRearr_geometric_witness`, `Sequence.not_antitone_comp_perm_of_strictMono`, `Sequence.exists_strictMono_no_antitone_perm`: concrete geometric evaluation and sharpness of the vanishing hypothesis.

**Sources**: [Bennett & Sharpley 1988](https://doi.org/10.1016/s0079-8169(08)x6053-2), *Interpolation of Operators*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*


### Separable Discrete Convexity and Strict Balancing Uniqueness

`PaperLib.Order.Monotone.DiscreteConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/DiscreteConvex.lean) · 53 public theorems · 4 definitions · 666 lines

Separable sum evaluations, strict Robin-Hood balancing rigidity, and univariate discrete convexity for fixed-sum discrete optimization on `Fin r → ℕ`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Closed-form separable sums**: exact evaluations of `∑ i : Fin r, g (v i)` in any `AddCommMonoid M` when `0 < r`, giving `(r - S % r) • g (S / r) + (S % r) • g (S / r + 1)` on balanced tuples and `g S + (r - 1) • g 0` on concentrated tuples, with specializations to `balancedFinTuple` and `concentratedFinTuple`.
- **Strict balancing monotonicity and rigidity**: strict improvement `F v < F (balancingStep v i j)` across gaps `v i + 2 ≤ v j` (`i ≠ j`) into a `PartialOrder`, implication to weak balancing monotonicity under `IsPermInvariant`, strict balanced maximum and concentrated minimum inequalities, equality rigidity (`F v = F b ↔ IsBalancedFin v` and `F v = F c ↔ IsConcentratedFin v`), and multinomial rigidity.
- **Univariate discrete convexity**: second-order inequality `g (k + 1) + g (k + 1) ≤ g (k + 2) + g k` (and strict `<`), equivalence in partially ordered abelian groups with `Monotone` / `StrictMono` of forward differences `k ↦ g (k + 1) - g k`, two-point transfer inequalities, order-dual balancing monotonicity of `v ↦ ∑ i, g (v i)`, global balanced minima and concentrated maxima, and strict balanced uniqueness.
- **Canonical families and sharpness witnesses**: geometric sequences `k ↦ q ^ k` over strictly ordered linearly ordered rings, affine sequences `k ↦ a * (k : R) + b` over partially ordered semirings, `k ↦ (k : ℤ) ^ 2` versus `k ↦ -((k : ℤ) ^ 2)`, and a concrete `Fin 3` (`S = 4`) witness proving that `IsStrictDiscreteConvex` is sharp for balanced uniqueness.

**Main definitions**

- `IsStrictBalancingMonotoneOn`, `IsStrictBalancingMonotone`: strict gap-two Robin-Hood balancing monotonicity on a fixed-sum slice and across all fixed-sum slices.
- `IsDiscreteConvex`, `IsStrictDiscreteConvex`: univariate discrete convexity and strict discrete convexity on `ℕ` via second differences.

**Main results**

- `IsBalancedFin.sum_map`, `sum_map_balancedFinTuple`, `IsConcentratedFin.sum_map`, `sum_map_concentratedFinTuple`: closed-form separable sum evaluations.
- `IsStrictBalancingMonotoneOn.isBalancingMonotoneOn`, `IsStrictBalancingMonotone.isBalancingMonotone`, `lt_of_isBalancedFin_of_not_isBalancedFin`, `eq_of_isBalancedFin_iff`, `lt_of_isConcentratedFin_of_not_isConcentratedFin`, `eq_of_isConcentratedFin_iff`: strict extrema and equality rigidity for strictly balancing-monotone functions.
- `isStrictBalancingMonotone_multinomial`, `multinomial_lt_of_not_isBalancedFin`, `multinomial_eq_iff_isBalancedFin`, `one_lt_multinomial_of_not_isConcentratedFin`, `multinomial_eq_one_iff_isConcentratedFin`: multinomial rigidity.
- `IsStrictDiscreteConvex.isDiscreteConvex`, `isDiscreteConvex_iff_monotone_sub`, `isStrictDiscreteConvex_iff_strictMono_sub`, `IsDiscreteConvex.add_le_add_of_lt`, `IsStrictDiscreteConvex.add_lt_add_of_gap_two`: forward-difference and two-point transfer API.
- `isPermInvariant_sum_map`, `isPermInvariant_toDual_sum_map`, `IsDiscreteConvex.isBalancingMonotone_toDual_sum`, `IsStrictDiscreteConvex.isStrictBalancingMonotone_toDual_sum`, `IsDiscreteConvex.sum_le_of_isBalancedFin`, `IsDiscreteConvex.nsmul_div_mod_le_sum`, `IsDiscreteConvex.sum_le_of_isConcentratedFin`, `IsDiscreteConvex.sum_le_add_nsmul_zero`, `IsStrictDiscreteConvex.sum_lt_of_not_isBalancedFin`, `IsStrictDiscreteConvex.sum_eq_iff_isBalancedFin`, `IsStrictDiscreteConvex.sum_eq_nsmul_div_mod_iff`: separable discrete-convex optimization and strict balanced uniqueness.
- `isDiscreteConvex_pow`, `isStrictDiscreteConvex_pow`, `isDiscreteConvex_affine`, `not_isStrictDiscreteConvex_affine`, `isStrictDiscreteConvex_sq_int`, `not_isDiscreteConvex_neg_sq`, `exists_not_isBalancedFin_sum_affine_eq`, `not_isStrictBalancingMonotoneOn_sum_sq`, `not_isStrictBalancingMonotone_sum_sq`: canonical families and separation/sharpness witnesses.

**Sources**: [Murota 2003](https://doi.org/10.1137/1.9780898718508), *Discrete Convex Analysis*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*


### The First Erdős–Szekeres Monotone Subsequence Theorem

`PaperLib.Order.Monotone.ErdosSzekeres` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/ErdosSzekeres.lean) · 43 public theorems · 2 definitions · 606 lines

Flags: 5 formalization caveats

This module formalizes the first Erdős–Szekeres theorem on monotone and antitone subsequences in linear orders together with its extremal block-reversal sharpness construction:

1. **Decidability-free `Set` and `Finset` helpers**: strict antitonicity on strict right-records and one-point monotone, antitone, strictly monotone, and strictly antitone extensions at a strict upper bound, plus `@[simp, grind =]` equivalences transporting setwise monotonicity along `Finset.orderEmbOfFin`.
2. **Finite-subset and finite-order formulations**: any finite subset `s` of a linear order `β` of cardinality at least `(a - 1) * (b - 1) + 1` (with saturating subtraction on `ℕ`) mapped into a linear order `α` contains either a subset of cardinality `a` on which `f` is monotone or a subset of cardinality `b` on which `f` is strictly antitone (and dually, a strictly monotone subset of size `a` or an antitone subset of size `b`), yielding order-embedding theorems on any `[Finite β]` linear order via `Nat.card β`.
3. **Sequence and square-threshold specializations**: specializations to `f : Fin N → α` in saturating-subtraction `(a - 1) * (b - 1) + 1 ≤ N`, exact-length, subtraction-free `a * b + 1 ≤ N`, and symmetric `(n - 1) ^ 2 + 1` and `n ^ 2 + 1` forms.
4. **Extremal sharpness**: via `finProdLexOrderIso : Fin a ×ₗ Fin b ≃o Fin (a * b)`, the injective block-reversal sequence `erdosSzekeresExtremalSeq a b : Fin (a * b) → Fin a ×ₗ (Fin b)ᵒᵈ` admits neither a monotone `(a + 1)`-subsequence nor an antitone `(b + 1)`-subsequence.

**Main declarations**

- `Set.strictAntiOn_sep_forall_gt`, `Set.monotoneOn_insert_of_forall_lt_le`, `Set.antitoneOn_insert_of_forall_lt_ge`, `Set.strictMonoOn_insert_of_forall_lt_lt`, `Set.strictAntiOn_insert_of_forall_lt_gt`, `Finset.strictAntiOn_filter_forall_gt`, `Finset.monotoneOn_insert_of_forall_lt_le`, `Finset.exists_insert_subset_monotoneOn_of_subset_filter`: right-record and one-point extension lemmas.
- `Finset.monotone_comp_orderEmbOfFin_iff`, `Finset.antitone_comp_orderEmbOfFin_iff`, `Finset.strictMono_comp_orderEmbOfFin_iff`, `Finset.strictAnti_comp_orderEmbOfFin_iff`: `@[simp, grind =]` equivalences along canonical finite order embeddings.
- `Finset.exists_subset_card_eq_monotoneOn_or_strictAntiOn`, `Finset.exists_subset_card_eq_strictMonoOn_or_antitoneOn`, `exists_monotone_or_strictAnti_of_le_card`, `exists_strictMono_or_antitone_of_le_card`, `exists_monotone_or_antitone_of_le_card`, `exists_strictMono_or_strictAnti_of_injective_of_le_card`: `Finset` and `[Finite β]` Erdős–Szekeres theorems.
- `exists_monotone_or_strictAnti_of_le`, `exists_strictMono_or_antitone_of_le`, `exists_monotone_or_antitone_of_le`, `exists_strictMono_or_strictAnti_of_injective_of_le`, `exists_monotone_or_antitone`, `exists_strictMono_or_strictAnti_of_injective`, `exists_monotone_or_antitone_succ_of_le`, `exists_strictMono_or_strictAnti_succ_of_injective_of_le`, `exists_monotone_or_antitone_of_sq_le`, `exists_strictMono_or_strictAnti_of_sq_le_of_injective`, `exists_monotone_or_antitone_sq`, `exists_strictMono_or_strictAnti_sq_of_injective`, `exists_monotone_or_antitone_succ_of_sq_le`, `exists_strictMono_or_strictAnti_succ_of_sq_le_of_injective`: sequence and square-threshold specializations.
- `strictMono_finProdFinEquiv_ofLex`, `finProdLexOrderIso`, `finProdLexOrderIso_def`, `finProdLexOrderIso_apply`, `finProdLexOrderIso_symm_apply`, `erdosSzekeresExtremalSeq`, `erdosSzekeresExtremalSeq_def`, `erdosSzekeresExtremalSeq_finProdFinEquiv`, `injective_erdosSzekeresExtremalSeq`, `not_exists_monotone_erdosSzekeresExtremalSeq`, `not_exists_antitone_erdosSzekeresExtremalSeq`, `exists_injective_not_monotone_and_not_antitone_sub`, `exists_nontrivial_erdosSzekeresExtremalSeq`: lexicographic product isomorphism, extremal block-reversal sequence API, and sharpness theorems.

**Sources**: [Erdős & Szekeres 2009](https://doi.org/10.1007/978-0-8176-4842-8_3), *A Combinatorial Problem in Geometry*; [Seidenberg 1959](https://doi.org/10.1112/jlms/s1-34.3.352), *A Simple Proof of a Theorem of Erdős and Szekeres*; [Steele 1995](https://doi.org/10.1007/978-1-4612-0801-3_9), *Variations on the Monotone Subsequence Theme of Erdős and Szekeres*; [Graham, Rothschild & Spencer 1990](https://openalex.org/W2798428635), *Ramsey Theory*


### Enumeration and Prefix-Extension Trees of Finite Order-Preserving Maps

`PaperLib.Order.Monotone.OrderPreservingCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/OrderPreservingCount.lean) · 90 public theorems · 16 definitions · 953 lines

Flags: 3 formalization caveats

This module develops the constructive, enumerative, and prefix-extension order theory of finite monotone maps `Fin m →o α`:

1. **Adjacent-step constructor (`OrderHom.ofAdjacent`)**: builds `Fin (m + 1) →o α` directly from adjacent inequalities `f i.castSucc ≤ f i.succ` via Mathlib's `Fin.monotone_iff_le_succ`.
2. **Exact enumeration via multiset sorting and stars-and-bars strictification**:
- `OrderHom.finLinearEquivSym` and `OrderHom.finEquivSym`: canonical bijections `(Fin m →o α) ≃ Sym α m` and `(Fin m →o Fin n) ≃ Sym (Fin n) m` sending a monotone tuple to its multiset of values and sorting a multiset back into a monotone tuple.
- `OrderHom.finEquivOrderEmbedding`: the classical stars-and-bars strictification bijection `(Fin m →o Fin (k + 1)) ≃ (Fin m ↪o Fin (k + m))` sending `f` to `i ↦ f i + i`.
- Exact `Fintype.card` and `Nat.card` formulas (`OrderHom.card_fin_eq_multichoose`, `OrderHom.card_fin_eq_choose`, `OrderHom.natCard_fin_eq_choose`, and general linear-order counterparts) valid for all `m, n : ℕ`, including the boundary cases `m = 0` and `n = 0`.
3. **Prefix restrictions, one-step extensions, open/closed targets, and pruning obstructions**:
- `OrderHom.restrictPrefix` and `OrderHom.IsPrefixExtension` with reflexivity, transitivity, and pointwise `castLE` evaluation.
- One-step `OrderHom.snoc` and `OrderHom.snocSucc` extensions characterizing all single-step children in the prefix-extension tree.
- `OrderHom.openTarget`, `OrderHom.usedTargets`, `OrderHom.closedTargets`, `OrderHom.fiberSet`, and `OrderHom.fiberFinset`, proving **closed-target fiber invariance** over partial orders, **cross-order monotonicity** and **pinned-target consistency** pruning obstructions, and **sibling-extension fiber strict inclusion**.
4. **Concrete non-vacuity and sharpness witnesses**: concrete cardinalities on `Fin 3 →o Fin 3`, `Fin 0 →o Fin 0`, and `Fin 2 →o Fin 0`; multi-element closed-target invariance, sibling fiber strict inclusion, and pruning obstruction witnesses; and an indiscrete-preorder counterexample showing `[PartialOrder α]` is sharp for closed-target fiber invariance.

**Main declarations**

- `OrderHom.ofAdjacent`, `OrderHom.ofAdjacent_apply`, `OrderHom.ofAdjacent_coe`.
- `OrderHom.finLinearEquivSym`, `OrderHom.finEquivSym`, `OrderHom.finEquivOrderEmbedding`, `OrderHom.instFintypeFin`, `OrderHom.card_fin_linear_eq_multichoose`, `OrderHom.natCard_fin_linear_eq_choose`, `OrderHom.card_fin_eq_multichoose`, `OrderHom.card_fin_eq_choose`, `OrderHom.natCard_fin_eq_choose`.
- `OrderHom.restrictPrefix`, `OrderHom.IsPrefixExtension`, `OrderHom.snoc`, `OrderHom.snocSucc`, `OrderHom.isPrefixExtension_succ_iff`, `OrderHom.isPrefixExtension_succ_succ_iff`.
- `OrderHom.openTarget`, `OrderHom.usedTargets`, `OrderHom.closedTargets`, `OrderHom.fiberSet`, `OrderHom.fiberFinset`, `OrderHom.lt_openTarget_of_mem_closedTargets`, `OrderHom.lt_of_apply_eq_of_mem_closedTargets`, `OrderHom.fiberSet_eq_image_of_mem_closedTargets`, `OrderHom.image_fiberFinset_eq_of_mem_closedTargets`.
- `OrderHom.not_exists_isPrefixExtension_forall_rel_le`, `OrderHom.not_exists_isPrefixExtension_eqOn`, `OrderHom.fiberSet_snocSucc_eq_insert`, `OrderHom.fiberSet_snocSucc_ssubset`, `OrderHom.fiberFinset_snocSucc_ssubset`.
- `OrderHom.card_fin_three_three`, `OrderHom.exists_preorder_closedTargets_not_lt_and_fiberSet_ne`.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Prefix-Sum Dominance and Positive Decreasing Cones

`PaperLib.Order.Monotone.PrefixDominance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/PrefixDominance.lean) · 55 public theorems · 6 definitions · 895 lines

This module develops the prefix-sum partial order `PaperLib.Order.PrefixDom` on finite sequences `Fin k → α`, its minimal-element antichain structure on finite sets, Abel summation duality against the cone `PaperLib.Order.IsPosStrictAnti` of positive strictly decreasing weight vectors in `Fin k → ℝ`, a general antichain-chain-cover cardinality bound, and a `2 * n` upper bound (with sharp `1 ≤ n` guard) on `PrefixDom`-antichains in the discrete 2D $\ell^1$-ball `Combinatorics.Grid.intL1Ball 0 n` via chain decomposition. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Order.PrefixDom`: prefix-sum partial order on `Fin k → α` defined by pointwise comparison `∑ i ∈ Finset.Iic t, a i ≤ ∑ i ∈ Finset.Iic t, b i` for all `t : Fin k`.
- `PaperLib.Order.IsMinimalPrefixDom`, `PaperLib.Order.minimalPrefixDomFinset`: minimal elements of a subset or finset under `PaperLib.Order.PrefixDom`.
- `PaperLib.Order.IsPosStrictAnti`: the dual cone of strictly positive, strictly decreasing weight vectors in `Fin k → ℝ`.
- `PaperLib.Order.l1SphereChain1`, `PaperLib.Order.l1SphereChain2`: the two planar $\ell^1$-sphere chains partitioning nonzero lattice points of fixed $\ell^1$-norm in `Fin 2 → ℤ`.

**Main results**

- `PaperLib.Order.prefixDom_refl`, `PaperLib.Order.prefixDom_trans`, `PaperLib.Order.prefixDom_antisymm`, `PaperLib.Order.prefixDom_add`, `PaperLib.Order.prefixDom_neg_iff`, `PaperLib.Order.prefixDom_of_le`, `PaperLib.Order.prefixDom_fin_two_iff`: order, algebraic, decidability, and planar properties of `PaperLib.Order.PrefixDom`.
- `PaperLib.Order.isAntichain_isMinimalPrefixDom`, `PaperLib.Order.exists_isMinimalPrefixDom_le`, `PaperLib.Order.isAntichain_minimalPrefixDomFinset`: antichain and existence properties of prefix-minimal elements on finite sets.
- `PaperLib.Order.sum_mul_eq_prefix_sum_mul_diff`, `PaperLib.Order.sum_mul_eq_prefix_sum_mul_diff_succ`: discrete Abel summation by parts.
- `PaperLib.Order.prefixDom_iff_forall_sum_mul_le`, `PaperLib.Order.prefixDom_int_iff_forall_sum_mul_le`, `PaperLib.Order.forall_sum_mul_pos_iff_minimal`: cone duality over `ℝ` and `ℤ` and minimal-element reduction for strict positivity of linear functionals.
- `PaperLib.Order.card_le_card_of_isChain_cover`, `PaperLib.Order.card_intL1Ball_le`, `PaperLib.Order.isChain_l1SphereChain1`, `PaperLib.Order.isChain_l1SphereChain2`, `PaperLib.Order.isChain_insert_zero_l1SphereChain1_one`, `PaperLib.Order.card_le_two_mul_of_isAntichain_intL1Ball_erase_zero`, `PaperLib.Order.card_le_two_mul_of_isAntichain_intL1Ball`, `PaperLib.Order.card_minimalPrefixDom_subset_intL1Ball_erase_zero_le`, `PaperLib.Order.card_minimalPrefixDom_intL1Ball_le`: chain-cover bound and the `2 * n` upper bound (with sharp `1 ≤ n` guard) on `PrefixDom`-antichains and minimal sets in `Combinatorics.Grid.intL1Ball 0 n`.

**Sources**: [Marshall, Walkup & Wets 1967](https://doi.org/10.2140/pjm.1967.23.569), *Order-preserving functions: Applications to majorization and order statistics*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*


### Row-Monotone Matrices and the Burkill–Mirsky Theorem

`PaperLib.Order.Monotone.RowMonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/RowMonotone.lean) · 112 public theorems · 12 definitions · 1,243 lines

Flags: 2 formalization caveats

This module develops the order-theoretic structure of row-increasing, row-decreasing, and row-monotone matrices over preordered types together with the quantitative Burkill–Mirsky–Kalmanson row-monotone submatrix theorem and its lexicographic hypercube sharpness construction:

1. **Row-monotone matrix predicates and selective row negation**: `Matrix.IsRowIncreasing`, `Matrix.IsRowDecreasing`, `Matrix.IsRowMonotone`, their weak counterparts `Matrix.IsWeaklyRowIncreasing`, `Matrix.IsWeaklyRowDecreasing`, `Matrix.IsWeaklyRowMonotone`, and the selective row-negation operator `Matrix.negRows`.
2. **Closure, submatrix, and row-flipping properties**: pullback under column order embeddings and monotone/strictly increasing column maps (`M.submatrix id ι`), row reindexing (`M.submatrix σ id`), injectivity of rows of row-monotone matrices over linear orders, triviality when `[Subsingleton J]`, and normalization of any row-monotone matrix over an ordered additive group to a row-increasing matrix via `Matrix.negRows`.
3. **Burkill–Mirsky–Kalmanson row-monotone submatrix theorem**: for any linear order `α` and any `q × N` matrix `M : Matrix (Fin q) (Fin N) α` with `(k - 1) ^ (2 ^ q) + 1 ≤ N`, there exists an order embedding `ι : Fin k ↪o Fin N` making `M.submatrix id ι` weakly row-monotone, and strictly row-monotone whenever all rows of `M` are injective; plus subtraction-free `k ^ (2 ^ q) ≤ N` and real-exponent `⌊(N : ℝ) ^ (1 / (2 ^ q : ℝ))⌋₊` corollaries.
4. **Lexicographic hypercube sharpness and separation witnesses**: for every `q : ℕ` and `1 ≤ n`, the explicit `q × n ^ (2 ^ q)` real matrix `Matrix.burkillMirskyExtremalMatrix q n` has strictly injective rows yet contains no `q × (n + 1)` row-monotone (or weakly row-monotone) submatrix, complemented by concrete nontrivial `2 × 4` separation witnesses over `ℤ`.

**Main declarations**

- `Matrix.IsRowIncreasing`, `Matrix.IsRowDecreasing`, `Matrix.IsRowMonotone`, `Matrix.IsWeaklyRowIncreasing`, `Matrix.IsWeaklyRowDecreasing`, `Matrix.IsWeaklyRowMonotone`, `Matrix.negRows`: strict and weak row-monotonicity predicates and selective row negation.
- `Matrix.IsRowMonotone.submatrix_id_strictMono`, `Matrix.IsRowMonotone.submatrix_id_orderEmbedding`, `Matrix.IsRowMonotone.submatrix_id_right`, `Matrix.IsRowMonotone.injective_row`, `Matrix.IsWeaklyRowMonotone.isRowMonotone_of_injective`, `Matrix.isRowMonotone_of_subsingleton`, `Matrix.negRows_negRows`, `Matrix.isRowMonotone_negRows_iff`, `Matrix.isRowMonotone_iff_exists_isRowIncreasing_negRows`, `Matrix.IsRowMonotone.isRowIncreasing_negRows`: closure, submatrix, injectivity, and row-negation normalization API.
- `Matrix.exists_isWeaklyRowMonotone_submatrix_of_le`, `Matrix.exists_isRowMonotone_submatrix_of_injective_of_le`, `Matrix.exists_isWeaklyRowMonotone_submatrix_of_pow_le`, `Matrix.exists_isRowMonotone_submatrix_of_injective_of_pow_le`, `Matrix.exists_isWeaklyRowMonotone_submatrix_rpow`, `Matrix.exists_isRowMonotone_submatrix_of_injective_rpow`: Burkill–Mirsky–Kalmanson row-monotone submatrix theorems and power/real-exponent corollaries.
- `Matrix.finSignVecEquiv`, `Matrix.burkillMirskyLexOrderIso`, `Matrix.burkillMirskyExtremalMatrix`, `Matrix.lt_burkillMirskyExtremalMatrix_of_sign_eq_true`, `Matrix.burkillMirskyExtremalMatrix_lt_of_sign_eq_false`, `Matrix.injective_burkillMirskyExtremalMatrix`, `Matrix.not_exists_isWeaklyRowMonotone_burkillMirskyExtremalMatrix`, `Matrix.not_exists_isRowMonotone_burkillMirskyExtremalMatrix`, `Matrix.exists_injective_not_isRowMonotone_submatrix_pow`: lexicographic hypercube extremal matrix and sharpness of `N ^ (1 / 2 ^ q)`.
- `Matrix.rowMonotoneWitnessPos`, `Matrix.rowMonotoneWitnessNeg`, `Matrix.exists_nontrivial_isRowMonotone`, `Matrix.exists_nontrivial_not_isRowMonotone`: concrete `2 × 4` separation witnesses.

**Sources**: [Burkill & Mirsky 1973](https://doi.org/10.1016/0022-247x(73)90214-x), *Monotonicity*; [Erdős & Szekeres 2009](https://doi.org/10.1007/978-0-8176-4842-8_3), *A Combinatorial Problem in Geometry*; [Kruskal 1953](https://doi.org/10.1090/s0002-9939-1953-0053256-2), *Monotonic Subsequences*


### The Multi-Dimensional Erdős–Szekeres Theorem

`PaperLib.Order.Monotone.SignMonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/SignMonotone.lean) · 39 public theorems · 5 definitions · 977 lines

This module formalizes the multi-dimensional Erdős–Szekeres theorem on sign-monotone sequences in `Fin s → α` (for any linear order `α`) together with its sharp base-`N` integer and real extremal constructions, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Sign-monotone sequences and induced strict orders**: for a sign vector `τ : Fin s → Bool` (`true` for strictly increasing, `false` for strictly decreasing), `PaperLib.Order.SignLT τ x y` is the strict coordinatewise order induced by `τ`, and `PaperLib.Order.IsSignMonotone τ z` states that a finite sequence `z : Fin m → Fin s → α` is strictly monotone according to `τ`. Reversal maps `τ`-monotone sequences to `(!τ ·)`-monotone sequences, justifying the normalization `τ ⟨0, hs⟩ = true`.
2. **Coordinate distinctness**: `PaperLib.Order.HasDistinctCoords Z` states that all `Z.card * s` coordinates of points in `Z : Finset (Fin s → α)` are pairwise distinct.
3. **Mirsky-style antichain pigeonhole bound**: for any transitive relation `r` on a finite set `Z` whose chains have length at most `m`, there exists an `r`-antichain `Z' ⊆ Z` with `Z.card ≤ m * Z'.card`.
4. **Upper bound (`PaperLib.Order.card_le_prod_of_forall_isSignMonotone_le`)**: if `Z : Finset (Fin s → α)` (`0 < s`) has coordinatewise distinct points (in particular, if `PaperLib.Order.HasDistinctCoords Z`), and every `τ`-monotone sequence in `Z` has length at most `m τ` for each normalized sign vector `τ`, then `Z.card ≤ ∏ τ, m τ`.
5. **Sharpness constructions (`PaperLib.Order.exists_finset_int_card_eq_prod`, `PaperLib.Order.exists_finset_real_card_eq_prod`)**: for any bounds `m τ : ℕ`, the balanced base-`N` construction produces a finite set `Z` of cardinality `∏ τ, m τ` whose `Z.card * s` coordinates are pairwise distinct and in which every `τ`-monotone sequence has length at most `m τ`.
6. **Order-preserving transfer and concrete threshold**: strictly order-reflecting and injective coordinatewise maps (in particular, constant translations) preserve distinct coordinates and `τ`-monotonicity, and `PaperLib.Order.exists_signMonotone_of_card_seven` records the concrete `s = 2` threshold for `(2, 3)`.

**Main definitions**

- `PaperLib.Order.SignLT`: strict coordinatewise order induced by a sign vector `τ : Fin s → Bool`.
- `PaperLib.Order.IsSignMonotone`: strict `τ`-monotonicity of a finite sequence `z : Fin m → Fin s → α`.
- `PaperLib.Order.HasDistinctCoords`: pairwise distinctness of all `Z.card * s` coordinates in a finite point set `Z : Finset (Fin s → α)`.

**Main results**

- `PaperLib.Order.signLT_irrefl`, `PaperLib.Order.signLT_trans`, `PaperLib.Order.signLT_asymm`, `PaperLib.Order.signLT_not_iff`, `PaperLib.Order.isSignMonotone_rev_iff`, `PaperLib.Order.existsUnique_signLT_or_gt`, `PaperLib.Order.card_normalizedSigns`: order, reversal, and normalization properties of `SignLT` and `IsSignMonotone`.
- `PaperLib.Order.signLT_comp_iff`, `PaperLib.Order.isSignMonotone_comp_iff`, `PaperLib.Order.HasDistinctCoords.image_comp`, `PaperLib.Order.signLT_add_const_iff`, `PaperLib.Order.isSignMonotone_add_const_iff`, `PaperLib.Order.HasDistinctCoords.image_add_const`: order-transfer and translation invariance.
- `PaperLib.Order.exists_antichain_mul_ge_of_forall_chain_le`: Mirsky antichain pigeonhole bound.
- `PaperLib.Order.card_le_prod_of_forall_isSignMonotone_le`, `PaperLib.Order.card_le_prod_of_hasDistinctCoords`: multi-dimensional Erdős–Szekeres upper bounds.
- `PaperLib.Order.exists_finset_int_card_eq_prod`, `PaperLib.Order.exists_finset_real_card_eq_prod`, `PaperLib.Order.exists_finset_real_pos_card_eq_prod`: sharp balanced base-`N` extremal constructions in `ℤ`, `ℝ`, and `(0, ∞)^s`.
- `PaperLib.Order.exists_signMonotone_of_card_seven`: `s = 2` threshold theorem at `(2, 3)`.

**Sources**: [Burkill & Mirsky 1973](https://doi.org/10.1016/0022-247x(73)90214-x), *Monotonicity*; [Mirsky 1971](https://doi.org/10.1080/00029890.1971.11992886), *A Dual of Dilworth's Decomposition Theorem*; [Fishburn & Graham 1993](https://doi.org/10.1016/0097-3165(93)90049-e), *Lexicographic Ramsey theory*; [Odlyzko, Shearer & Siders 1996](https://doi.org/10.37236/1329), *Monotonic subsequences in dimensions higher than one*


### Monotone Subsequence Decompositions of Finite Sequences

`PaperLib.Order.Monotone.SubsequenceDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/SubsequenceDecomposition.lean) · 26 public theorems · 9 definitions · 639 lines

This module develops the combinatorial theory of decomposing a finite sequence `f : Fin n → α` valued in a linear order into monotone (non-decreasing or non-increasing) subsequences, together with the greedy logarithmic approximation bound of Fomin, Kratsch, and Novelli (2002) and the $O(n^{3/2})$ total-length potential bound derived from the Erdős–Szekeres theorem.

**Main definitions**

- `PaperLib.Order.IsMonotoneSubseq`: predicate that a subset of indices supports a monotone or antitone restriction of `f`.
- `PaperLib.Order.IsMonotoneCover`: predicate that an indexed family of index subsets covers all positions of `f` by monotone subsequences.
- `PaperLib.Order.monotoneDecompNumber`: the minimum number $\mathrm{mon}(f)$ of monotone subsequences covering `f`.
- `PaperLib.Order.greedyMonotoneDecomp`: list of monotone subsequences produced by iteratively removing a maximum-cardinality monotone subsequence from the remaining indices.
- `PaperLib.Order.greedyMonotoneWork`: total remaining-size work $\sum_j |R_j|$ over the steps of `greedyMonotoneDecomp`.

**Main results**

- `PaperLib.Order.exists_monotone_subset_card_ge_sqrt`: every nonempty subset of `Fin n` contains a monotone subsequence of size at least $\sqrt{|R|}$ (via Erdős–Szekeres).
- `PaperLib.Order.exists_monotone_subset_card_ge_div`: pigeonhole lower bound for a cover by `k` monotone subsequences.
- `PaperLib.Order.greedyMonotoneDecomp_cover`: `greedyMonotoneDecomp` partitions `R` into monotone subsequences.
- `PaperLib.Order.greedyMonotoneDecomp_length_le`: greedy extraction produces at most $\mathrm{mon}(f) \cdot (\lfloor \log_2 n \rfloor + 1)$ subsequences.
- `PaperLib.Order.greedyMonotoneWork_le_rpow`: the total remaining-length sum across greedy steps satisfies $\sum_j |R_j| \le |R|^{3/2}$, yielding an $O(n^{3/2} \log n)$ bound on $\sum_j |R_j| (\lfloor \log_2 |R_j| \rfloor + 1)$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Monotone Subsequence Decompositions of Finite Sequences. (26 declarations; Fomin, Kratsch & Novelli 2002)

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Fomin, Kratsch & Novelli 2002](https://openalex.org/W7099570010), *Approximating minimum cocolorings*


### Trapezoidal Finite Sequences

`PaperLib.Order.Monotone.TrapezoidalSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/TrapezoidalSequence.lean) · 8 public theorems · 1 definitions · 228 lines

This module develops order-theoretic properties of trapezoidal finite sequences `a : Fin m → R` valued in a preordered type `R` with a distinguished zero element:

- Definition of `IsTrapezoidalFin`, definitional lemma `isTrapezoidalFin_def`, and unfolding characterization `isTrapezoidalFin_iff`.
- Entrywise strict positivity (`IsTrapezoidalFin.pos`) and unimodality (`IsTrapezoidalFin.isUnimodalFin`), proving that every trapezoidal finite sequence is unimodal with peak at `⌊(m - 1) / 2⌋`.
- Index-reversal symmetry (`isTrapezoidalFin_comp_rev_iff`) and the symmetric odd-length criterion (`IsTrapezoidalFin.of_symmetric_strictMono_half`).
- Positive (`isTrapezoidalFin_example_fin4`) and negative (`not_isTrapezoidalFin_valley_fin3`) benchmark witnesses on `ℕ`.

**Main declarations**

- `IsTrapezoidalFin`, `isTrapezoidalFin_def`, `isTrapezoidalFin_iff`: trapezoidal finite sequences `Fin m → R`.
- `IsTrapezoidalFin.pos`, `IsTrapezoidalFin.isUnimodalFin`: positivity and unimodality of trapezoidal finite sequences.
- `isTrapezoidalFin_comp_rev_iff`, `IsTrapezoidalFin.of_symmetric_strictMono_half`: reversal invariance and symmetric odd-length construction.
- `isTrapezoidalFin_example_fin4`, `not_isTrapezoidalFin_valley_fin3`: nontrivial positive and negative witnesses.

**Sources**: [Alrefai & Chbili 2020](https://doi.org/10.1142/s0129167x21500026), *On Fox’s trapezoidal conjecture for closed 3-braids*; [Stanley 1989](https://doi.org/10.1111/j.1749-6632.1989.tb16434.x), *Log-Concave and Unimodal Sequences in Algebra, Combinatorics, and Geometry*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*


### Unimodal Functions on Subsets and Intervals of Preorders

`PaperLib.Order.Monotone.UnimodalOn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/UnimodalOn.lean) · 25 public theorems · 2 definitions · 400 lines

This module defines `PaperLib.Order.IsUnimodalOn`, the property that a function `a : E → α` between preorders is monotone nondecreasing on `J ∩ Set.Iic x₀` and antitone nonincreasing on `J ∩ Set.Ici x₀` for some mode `x₀ ∈ J`. It develops the structural API for unimodal functions, order-connectedness (`Set.OrdConnected`) of closed and strict superlevel sets on order-connected subsets, existence of one-sided limits on real intervals and densely ordered intervals, and the characterization of unimodality for concave functions attaining a maximum. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.IsUnimodalOn`: unimodality of `a : E → α` on a subset `J : Set E` with a mode `x₀ ∈ J`.
- `PaperLib.Order.IsUnimodalOn.mode`: a chosen mode `x₀ ∈ J` witnessing `IsUnimodalOn a J`.

**Main results**

- `PaperLib.Order.IsUnimodalOn.le_mode`: every value on `J` is bounded above by `a ha.mode` when `E` is linearly ordered.
- `PaperLib.Order.IsUnimodalOn.of_monotoneOn`, `PaperLib.Order.IsUnimodalOn.of_antitoneOn`, `PaperLib.Order.IsUnimodalOn.const`: unimodality from monotonicity, antitonicity, or constancy.
- `PaperLib.Order.isUnimodalOn_comp_orderIso_iff`, `PaperLib.Order.isUnimodalOn_comp_orderIso_dom_iff`: invariance under codomain and domain order isomorphisms.
- `PaperLib.Order.IsUnimodalOn.ordConnected_preimage_Ici`, `PaperLib.Order.IsUnimodalOn.ordConnected_preimage_Ioi`: order-connectedness of closed and strict superlevel sets on order-connected subsets.
- `PaperLib.Order.IsUnimodalOn.exists_tendsto_nhdsGT`, `PaperLib.Order.IsUnimodalOn.exists_tendsto_nhdsLT`, `PaperLib.Order.IsUnimodalOn.exists_tendsto_nhdsGT_ennreal`, `PaperLib.Order.IsUnimodalOn.exists_tendsto_nhdsGT_real`: existence of one-sided limits for unimodal functions on intervals.
- `PaperLib.Order.concaveOn_ordConnected_preimage_Ici`, `PaperLib.Order.concaveOn_ordConnected_preimage_Ioi`, `PaperLib.Order.isUnimodalOn_of_concaveOn_of_exists_max`: order-connectedness of superlevel sets and unimodality of concave functions attaining a maximum.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Unimodal Polynomials and Andrews' Product Theorem

`PaperLib.Order.Monotone.UnimodalPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/UnimodalPolynomial.lean) · 36 public theorems · 2 definitions · 654 lines

This module develops bounded-degree and intrinsic unimodality of univariate polynomials `p : R[X]` over preordered and partially ordered semirings and rings, midpoint monotonicity criteria for palindromic polynomials, unimodality of geometric polynomials, and Andrews' product theorem on the multiplicative closure of coefficientwise nonnegative palindromic unimodal polynomials, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Bounded-degree and intrinsic unimodality (`Polynomial.IsUnimodalAt`, `Polynomial.IsUnimodal`)**: characterizations via explicit mode indices `t ≤ d` (`isUnimodalAt_iff_exists_le`) and adjacent coefficient steps (`isUnimodalAt_iff_exists_adjacent`), zero-padding equivalence when `∀ i, 0 ≤ p.coeff i` and `p.natDegree ≤ d` (`isUnimodalAt_iff_isUnimodal_of_natDegree_le`), and invariance under order-reflecting ring homomorphisms and canonical casts `ℕ[X] → S[X]` and `ℤ[X] → S[X]` (`isUnimodalAt_map_iff`, `isUnimodal_map_iff`, `isUnimodalAt_map_natCastRingHom`, `isUnimodal_map_natCastRingHom`, `isUnimodalAt_map_intCastRingHom`, `isUnimodal_map_intCastRingHom`).
- **Palindromic midpoint criteria and geometric polynomials**: scalar-multiplication and power closure (`IsPalindromicAt.smul`, `IsPalindromicAt.pow`) extending `PaperLib.Polynomial.IsPalindromicAt`, midpoint monotonicity criteria showing that a polynomial palindromic at `d` is unimodal at `d` if and only if its coefficients are nondecreasing on `{0, …, d / 2}` with canonical mode `d / 2` (`IsPalindromicAt.isModeOfFin_half`, `IsPalindromicAt.isUnimodalAt_iff_forall_le_half`, `IsPalindromicAt.isUnimodalAt_iff_monotoneOn_half`), the equivalence with `PaperLib.Polynomial.IsLefschetzAt` (`isLefschetzAt_iff_isUnimodalAt`), and palindromicity and unimodality of symmetric intervals and finite geometric sums `∑ t ∈ Finset.range ℓ, X ^ t` (`isUnimodalAt_symmInterval`, `isPalindromicAt_sum_range_X_pow`, `isUnimodalAt_sum_range_X_pow`, `isUnimodal_sum_range_X_pow`).
- **Andrews' product theorem (`IsUnimodalAt.mul_of_isPalindromicAt`, `IsUnimodal.mul_of_isPalindromicAt`, `andrews_unimodal_mul`, `andrews_unimodal_prod`)**: multiplicative closure of coefficientwise nonnegative palindromic unimodal polynomials for binary products over partially ordered rings and finite products over partially ordered commutative rings.
- **Concrete benchmarks and sharpness witnesses**: palindromicity and unimodality of `1 + X + X ^ 2 : ℝ[X]`, non-unimodality of `1 + 2 * X ^ 2 : ℝ[X]`, sharpness of coefficient nonnegativity in zero-padding transfer via `-X : ℤ[X]`, and sharpness of palindromicity in Andrews' theorem via `(1 + X + X ^ 2 + 5 * X ^ 3) ^ 2 : ℤ[X]`.

**Main definitions**

- `Polynomial.IsUnimodalAt`, `Polynomial.IsUnimodal`: bounded-degree and intrinsic unimodality of univariate polynomials `p : R[X]`.

**Main results**

- `Polynomial.isUnimodalAt_iff_exists_le`, `Polynomial.isUnimodalAt_iff_exists_adjacent`, `Polynomial.isUnimodalAt_iff_isUnimodal_of_natDegree_le`: mode characterizations and zero-padding transfer for unimodal polynomials.
- `Polynomial.isUnimodalAt_map_iff`, `Polynomial.isUnimodal_map_iff`, `Polynomial.isUnimodalAt_map_natCastRingHom`, `Polynomial.isUnimodal_map_natCastRingHom`, `Polynomial.isUnimodalAt_map_intCastRingHom`, `Polynomial.isUnimodal_map_intCastRingHom`: preservation and reflection under order-reflecting ring homomorphisms and canonical casts.
- `Polynomial.IsPalindromicAt.smul`, `Polynomial.IsPalindromicAt.pow`, `Polynomial.IsPalindromicAt.isModeOfFin_half`, `Polynomial.IsPalindromicAt.isUnimodalAt_iff_forall_le_half`, `Polynomial.IsPalindromicAt.isUnimodalAt_iff_monotoneOn_half`, `Polynomial.isLefschetzAt_iff_isUnimodalAt`: palindromic closure, midpoint monotonicity criteria, and equivalence with `PaperLib.Polynomial.IsLefschetzAt`.
- `Polynomial.isUnimodalAt_symmInterval`, `Polynomial.sum_range_X_pow_eq_symmInterval`, `Polynomial.isPalindromicAt_sum_range_X_pow`, `Polynomial.isUnimodalAt_sum_range_X_pow`, `Polynomial.isUnimodal_sum_range_X_pow`: palindromicity and unimodality of symmetric intervals and finite geometric sums.
- `Polynomial.IsUnimodalAt.mul_of_isPalindromicAt`, `Polynomial.IsUnimodal.mul_of_isPalindromicAt`, `Polynomial.andrews_unimodal_mul`, `Polynomial.andrews_unimodal_prod`: Andrews' product theorem in binary and finite-product forms.
- `Polynomial.isPalindromicAt_one_add_X_add_X_sq`, `Polynomial.isUnimodal_one_add_X_add_X_sq`, `Polynomial.not_isUnimodal_one_add_two_mul_X_sq`, `Polynomial.isUnimodal_neg_X_and_not_isUnimodalAt_two`, `Polynomial.exists_isUnimodal_nonneg_not_isUnimodal_sq`: concrete benchmarks and sharpness witnesses.

**Sources**: [Stanley 1989](https://doi.org/10.1111/j.1749-6632.1989.tb16434.x), *Log-Concave and Unimodal Sequences in Algebra, Combinatorics, and Geometry*; [Andrews 1975](https://doi.org/10.1080/00029890.1975.11993950), *A Theorem on Reciprocal Polynomials with Applications to Permutations and Compositions*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*; [Brenti 1994](https://doi.org/10.1090/conm/178/01893), *Log-concave and unimodal sequences in algebra, combinatorics, and geometry: an update*


### Modes and Unimodality of Finite Sequences

`PaperLib.Order.Monotone.UnimodalSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Monotone/UnimodalSequence.lean) · 29 public theorems · 3 definitions · 273 lines

This module develops order-theoretic properties of modes and unimodality for finite sequences `Fin n → α` valued in a preordered type `α`:

- Modes (`IsModeOfFin`) and unimodality (`IsUnimodalFin`), upper-bound attainment at any mode (`IsModeOfFin.le_mode`, `IsUnimodalFin.le_mode`), and characterization via adjacent step inequalities (`isModeOfFin_iff_adjacent`, `IsModeOfFin.of_adjacent`).
- Unimodality of monotone, antitone, and constant sequences (`isModeOfFin_last_of_monotone`, `IsUnimodalFin.of_monotone`, `isModeOfFin_zero_of_antitone`, `IsUnimodalFin.of_antitone`, `IsUnimodalFin.const`).
- Invariance under order isomorphisms (`OrderIso.isModeOfFin_iff`, `OrderIso.isUnimodalFin_iff`) and index reversal (`isModeOfFin_comp_rev_iff`, `isUnimodalFin_comp_rev_iff`).
- Strict interior-peak (`isModeOfFin_one_peak`, `not_isModeOfFin_zero_peak`, `isUnimodalFin_peak`) and non-unimodal valley (`not_isUnimodalFin_valley`) witnesses on `Fin 3 → ℕ`, together with nontrivial existential separation witnesses.

**Main declarations**

- `IsModeOfFin`, `IsUnimodalFin`, `IsUnimodalFin.mode`: modes and unimodality of finite sequences `Fin n → α`.
- `isModeOfFin_iff_adjacent`, `IsModeOfFin.of_adjacent`: adjacent-step characterization of modes.
- `IsUnimodalFin.of_monotone`, `IsUnimodalFin.of_antitone`, `IsUnimodalFin.const`: monotonicity, antitonicity, and constant-sequence unimodality.
- `OrderIso.isModeOfFin_iff`, `OrderIso.isUnimodalFin_iff`, `isModeOfFin_comp_rev_iff`, `isUnimodalFin_comp_rev_iff`: order-isomorphism invariance and index-reversal symmetry.
- `isModeOfFin_one_peak`, `not_isModeOfFin_zero_peak`, `isUnimodalFin_peak`, `not_isUnimodalFin_valley`: nontrivial positive and negative separation witnesses.

**Sources**: [Stanley 1989](https://doi.org/10.1111/j.1749-6632.1989.tb16434.x), *Log-Concave and Unimodal Sequences in Algebra, Combinatorics, and Geometry*; [Brenti 1989](https://doi.org/10.1090/memo/0413), *Unimodal, log-concave and Pólya frequency sequences in combinatorics*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


