# Parking Function

Area `PaperLib.Combinatorics.ParkingFunction` of DeepMind's PaperLib: 20 modules, 784 public theorems, 187 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 34 | Parking Functions, Occupation Vectors, and Exact One-Coordinate Marginals |
| `BfsBijection` | 46 | Rooted BFS Bijection and Conditioned Poisson(1) Excursion Bridge |
| `BorelMarginal` | 40 | Borel Distribution and Diaconis–Hicks Marginal Asymptotics |
| `Excess` | 65 | Excess Function, Excess Set, and Maximal Intervals for Parking Preferences |
| `FrobeniusCharacteristic` | 14 | Frobenius Characteristic of the Parking Function Representation |
| `FussCatalan` | 35 | Fuss–Catalan `k`-Parking Functions, Displacement, and Block Expansion |
| `InversionSequence` | 66 | The Lattice of Subdiagonal Inversion Sequences |
| `LuckyCar` | 19 | Classical Lucky Cars and the Gessel–Seo Generating Function |
| `MaxLeafPrufer` | 24 | Label-Permutation Invariance and Max-Leaf Prüfer Conjugation |
| `MonotoneInversion` | 15 | Monotone Inversion Sequences, Tuple Sorting, and Catalan Enumeration |
| `MvpOutcome` | 70 | Classical and MVP Parking Outcome Maps and Outcome Fibres |
| `Outcome` | 49 | Greedy Parking Outcomes, Parking Tables, and Outcome-Fiber Enumeration |
| `OutcomeExt` | 30 | The Sequential Parking Process, Outcome Permutations, and Monotone Parking Functions |
| `OutcomeFiber` | 23 | Classical Parking Outcome Permutations and Spiro's Outcome-Fiber Theorem |
| `ParkingAssortment` | 43 | Parking Assortments and Spatial Order Permutations |
| `ParkingSequence` | 57 | Parking Sequences and Spatial Order Permutations |
| `Rectangular` | 26 | Rectangular Parking Functions and Circular Pollak Enumeration |
| `SequentialOutcome` | 35 | Sequential Linear-Probing Parking Outcomes |
| `UParking` | 32 | Generalized u-Parking Functions, Pitman–Stanley Enumeration, and Catalan's Triangle |
| `UnitInterval` | 61 | Sequential Parking Simulation and Unit Interval Parking Functions |

### Parking Functions, Occupation Vectors, and Exact One-Coordinate Marginals

`PaperLib.Combinatorics.ParkingFunction.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/Basic.lean) · 34 public theorems · 8 definitions · 1,356 lines

This module develops the combinatorial theory of parking functions on `Fin n → Fin n` using zero-indexed slot preferences (`x i : Fin n` represents slot `x i + 1 ∈ {1, …, n}`).

**Main declarations**

- `Combinatorics.IsParkingFunction`, `Combinatorics.isParkingFunction_def`, `Combinatorics.isParkingFunction_iff`, `Combinatorics.instDecidableIsParkingFunction`, `Combinatorics.isParkingFunction_comp_equiv`, `Combinatorics.isParkingFunction_of_le`, `Combinatorics.isParkingFunction_iff_comp_sort_le`, `Combinatorics.isParkingFunction_iff_exists_perm_le`: parking function predicate, permutation invariance, monotonicity, and nondecreasing rearrangement characterizations.
- `Combinatorics.parkingFunctions`, `Combinatorics.parkingFunctions_def`, `Combinatorics.mem_parkingFunctions`, `Combinatorics.isParkingFunction_witness_fin2`, `Combinatorics.not_isParkingFunction_witness_fin2`: the finset of parking functions and nontrivial witnesses on `Fin 2`.
- `Combinatorics.occupationCount`, `Combinatorics.occupationCount_def`, `Combinatorics.occupationCount_apply`, `Combinatorics.sum_occupationCount`, `Combinatorics.degree_occupationCount`, `Combinatorics.occupationCount_comp_equiv`, `Combinatorics.IsParkingCount`, `Combinatorics.isParkingCount_def`, `Combinatorics.isParkingCount_iff`, `Combinatorics.instDecidableIsParkingCount`, `Combinatorics.isParkingFunction_iff_isParkingCount`: slot occupation vectors and parking count vectors.
- `Combinatorics.card_filter_occupationCount_eq`, `Combinatorics.card_filter_occupationCount_eq_div`: exact multinomial fiber cardinality `#{x | occupationCount x = c} * ∏ k, (c k)! = n!`.
- `Combinatorics.mem_support_prod_sum_X_iff`, `Combinatorics.support_prod_sum_X_eq_parkingCounts`: exact support characterization of `∏ i : Fin n, ∑ j ≤ i, X j` as the parking count vectors.
- `Combinatorics.card_parkingFunctions`: Konheim–Weiss / Pollak theorem `(parkingFunctions n).card = (n + 1) ^ (n - 1)`.
- `Combinatorics.parkingFirstCount`, `Combinatorics.parkingFirstCount_def`, `Combinatorics.card_filter_parkingFunctions_apply_eq`, `Combinatorics.sum_parkingFirstCount`, `Combinatorics.parkingFirstCount_last`, `Combinatorics.parkingFirstCount_sub_succ`, `Combinatorics.parkingFirstCount_antitone`, `Combinatorics.parkingFirstCount_add_reflection`, `Combinatorics.mul_parkingFirstCount_zero`, `Combinatorics.parkingFirstCount_zero`: exact one-coordinate marginal counts, consecutive-difference bijection, reflection identity, and boundary formulas.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Basic (Parking Functions, Occupation Vectors, and Exact One-Coordinate Marginals). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Basic (Parking Functions, Occupation Vectors, and Exact One-Coordinate Marginals). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Basic (Parking Functions, Occupation Vectors, and Exact One-Coordinate Marginals). (4 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


### Rooted BFS Bijection and Conditioned Poisson(1) Excursion Bridge

`PaperLib.Combinatorics.ParkingFunction.BfsBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/BfsBijection.lean) · 46 public theorems · 15 definitions · 1,217 lines

This module establishes the Chassaing–Marckert breadth-first search bijection between labeled trees on `Fin (n + 1)` rooted at `0` and parking functions of length `n`, together with the conditioned i.i.d. `Poisson(1)` excursion bridge for BFS child-count and parking occupation vectors:

1. **Rooted BFS traversal and rank monotonicity**: for a tree `T : SimpleGraph (Fin (n + 1))` (`hT : T.IsTree`) rooted at `0`, `SimpleGraph.bfsLevel` and `SimpleGraph.bfsList` visit children of each vertex in increasing vertex-label order, yielding `SimpleGraph.bfsPerm` and `SimpleGraph.bfsRank`. Parent ranks strictly precede child ranks, and BFS rank orders non-root vertices lexicographically by `(bfsRank (treeParent 0 v), v)`.
2. **Chassaing–Marckert rooted BFS tree–parking bijection (`Combinatorics.treeBfsParkingEquiv`)**: sending `j : Fin n` to `bfsRank (treeParent 0 j.succ)` yields an explicit equivalence `{T : SimpleGraph (Fin (n + 1)) // T.IsTree} ≃ {x : Fin n → Fin n // IsParkingFunction x}`.
3. **BFS child-count vector and Poisson(1) excursion bridge**: `SimpleGraph.bfsChildCount T hT i` counts the children of the `i`-th BFS vertex, matching `occupationCount (treeToParking ⟨T, hT⟩).1` on `Fin n` and vanishing at `Fin.last n`. We enumerate trees with a prescribed BFS child-count vector and identify the law of `bfsChildCount` under the uniform tree measure (and `occupationCount` under uniform parking functions) with i.i.d. `Poisson(1)` variables conditioned on `Combinatorics.excursionEvent` (which has probability `borelWeight (n + 1)`).

**Main declarations**

- `SimpleGraph.bfsLevel`, `SimpleGraph.bfsLevel_zero`, `SimpleGraph.bfsLevel_succ`, `SimpleGraph.mem_bfsLevel_iff`, `SimpleGraph.bfsLevel_nodup`, `SimpleGraph.bfsList`, `SimpleGraph.bfsList_def`, `SimpleGraph.bfsList_perm`, `SimpleGraph.bfsPerm`, `SimpleGraph.bfsRank`, `SimpleGraph.bfsPerm_zero`, `SimpleGraph.bfsRank_zero`, `SimpleGraph.bfsRank_treeParent_lt`, `SimpleGraph.bfsRank_lt_iff_lex`, `SimpleGraph.bfsRank_lt_iff`, `SimpleGraph.bfsChildCount`, `SimpleGraph.bfsChildCount_def`, `SimpleGraph.bfsChildCount_eq_card_filter`, `SimpleGraph.bfsChildCount_last`.
- `Combinatorics.treeToParking`, `Combinatorics.treeToParking_def`, `Combinatorics.treeToParking_apply_val`, `Combinatorics.parkingToTree`, `Combinatorics.parkingToTree_def`, `Combinatorics.treeBfsParkingEquiv`, `Combinatorics.treeBfsParkingEquiv_def`, `Combinatorics.treeBfsParkingEquiv_apply`, `Combinatorics.treeBfsParkingEquiv_symm_apply`, `Combinatorics.treeBfsParkingEquiv_witness_fin3`.
- `Combinatorics.bfsChildCount_castSucc_eq_occupationCount`, `Combinatorics.sum_bfsChildCount`, `Combinatorics.bfsChildCount_prefix_ge`, `Combinatorics.last_eq_zero_of_excursion`, `Combinatorics.card_filter_bfsChildCount_eq`, `Combinatorics.card_filter_bfsChildCount_eq_div`, `Combinatorics.card_filter_bfsChildCount_eq_zero`, `Combinatorics.excursionEvent`, `Combinatorics.excursionEvent_def`, `Combinatorics.mem_excursionEvent`, `Combinatorics.prob_poisson_excursion_eq_borelWeight`, `Combinatorics.map_bfsChildCount_uniform_eq_cond_poisson`, `Combinatorics.map_occupationCount_uniformOn_parkingFunctions_eq_cond_poisson`, `Combinatorics.excursionEvent_witness_fin3`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.BfsBijection (Rooted BFS Bijection and Conditioned Poisson(1) Excursion Bridge). (15 declarations; Chassaing & Marckert 2001; Diaconis & Hicks 2017; Konheim & Weiss 1966)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.BfsBijection (Rooted BFS Bijection and Conditioned Poisson(1) Excursion Bridge). (15 declarations; Chassaing & Marckert 2001; Diaconis & Hicks 2017; Konheim & Weiss 1966)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.BfsBijection (Rooted BFS Bijection and Conditioned Poisson(1) Excursion Bridge). (15 declarations; Chassaing & Marckert 2001; Diaconis & Hicks 2017; Konheim & Weiss 1966)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.BfsBijection (Rooted BFS Bijection and Conditioned Poisson(1) Excursion Bridge). (1 declaration; Chassaing & Marckert 2001; Diaconis & Hicks 2017; Konheim & Weiss 1966)

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*


### Borel Distribution and Diaconis–Hicks Marginal Asymptotics

`PaperLib.Combinatorics.ParkingFunction.BorelMarginal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/BorelMarginal.lean) · 40 public theorems · 4 definitions · 1,458 lines

Flags: 3 formalization caveats

This module develops the Borel(1) probability distribution `borelWeight i = e^{-i} i^{i - 1} / i!` for `i ≥ 1`, the uniform one-coordinate parking marginal `parkingMarginal`, its normalized deviation `parkingMarginalDev` (`g_n(j) = n μ_n(j) - 1`), and the Borel difference kernel `parkingDelta` (`δ_n(i) = q_i q_{n + 1 - i} / q_{n + 1}`).

**Main declarations**

- `Combinatorics.borelWeight`, `Combinatorics.borelWeight_def`, `Combinatorics.borelWeight_zero`, `Combinatorics.borelWeight_of_pos`, `Combinatorics.borelWeight_pos`, `Combinatorics.borelWeight_nonneg`, `Combinatorics.borelWeight_one`, `Combinatorics.borelWeight_lt_stirling`, `Combinatorics.stirling_mul_exp_lt_borelWeight`, `Combinatorics.borelWeight_asymptotic`, `Combinatorics.summable_borelWeight`: Borel weights, Robbins–Stirling bounds, and summability.
- `Combinatorics.parkingMarginal`, `Combinatorics.parkingMarginal_def`, `Combinatorics.parkingMarginal_pos`, `Combinatorics.parkingMarginal_nonneg`, `Combinatorics.sum_parkingMarginal`, `Combinatorics.parkingMarginal_antitone`: one-coordinate uniform parking marginal `μ_n(j)`.
- `Combinatorics.parkingMarginalDev`, `Combinatorics.parkingMarginalDev_def`, `Combinatorics.parkingMarginalDev_antitone`, `Combinatorics.sum_parkingMarginalDev_eq_zero`, `Combinatorics.parkingMarginalDev_zero`, `Combinatorics.one_add_parkingMarginalDev_last`, `Combinatorics.parkingMarginalDev_reflection`: normalized deviation `g_n(j) = n μ_n(j) - 1` and its exact algebraic identities.
- `Combinatorics.parkingDelta`, `Combinatorics.parkingDelta_def`, `Combinatorics.parkingDelta_of_mem`, `Combinatorics.parkingDelta_symm`, `Combinatorics.parkingDelta_pos`, `Combinatorics.parkingDelta_one`, `Combinatorics.parkingMarginalDev_sub_succ`, `Combinatorics.parkingMarginalDev_eq_zero_sub_sum_delta`, `Combinatorics.sum_parkingDelta`, `Combinatorics.parkingDelta_asymptotic`: Borel difference kernel `δ_n(i)`, consecutive-difference identity, total sum, and asymptotics.
- `Combinatorics.hasSum_borelWeight`, `Combinatorics.tsum_borelWeight`, `Combinatorics.borelWeight_tail_asymptotic`: Borel probability normalization and tail asymptotics.
- `Combinatorics.exp_neg_one_le_one_add_parkingMarginalDev`, `Combinatorics.one_add_parkingMarginalDev_le_two`, `Combinatorics.abs_parkingMarginalDev_le`, `Combinatorics.parkingMarginalDev_ge_of_le`, `Combinatorics.sum_sq_parkingMarginalDev_sub_log_le`, `Combinatorics.sum_abs_cube_parkingMarginalDev_le`, `Combinatorics.sum_sq_parkingMarginalDev_ge`: complete Diaconis–Hicks pointwise, `L^2`, and `L^3` marginal estimates.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.BorelMarginal (Borel Distribution and Diaconis-Hicks Marginal Asymptotics). (15 declarations; Chassaing & Marckert 2001; Diaconis & Hicks 2017; Konheim & Weiss 1966)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.BorelMarginal (Borel Distribution and Diaconis-Hicks Marginal Asymptotics). (15 declarations; Chassaing & Marckert 2001; Diaconis & Hicks 2017; Konheim & Weiss 1966)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.BorelMarginal (Borel Distribution and Diaconis-Hicks Marginal Asymptotics). (10 declarations; Chassaing & Marckert 2001; Diaconis & Hicks 2017; Konheim & Weiss 1966)

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*


### Excess Function, Excess Set, and Maximal Intervals for Parking Preferences

`PaperLib.Combinatorics.ParkingFunction.Excess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/Excess.lean) · 65 public theorems · 9 definitions · 858 lines

This file develops the preference-multiplicity and excess-function framework for parking preferences `α : Fin n → Fin n` (0-indexed representation of `1`-indexed tuples `(a₁, ..., aₙ) ∈ {1, ..., n}ⁿ` via `aᵢ = (α i : ℕ) + 1`), together with the characterization of `Combinatorics.IsParkingFunction` via excess and prefix counts, and the decomposition of finite subsets of `Fin n` (in particular, the excess set `excessSet α`) into pairwise disjoint maximal intervals.

**Main declarations**

- **Preference multiplicities**: `Combinatorics.prefCount`, `Combinatorics.prefCount_def`, `Combinatorics.prefCount_eq_occupationCount`, `Combinatorics.prefCount_comp_perm`, `Combinatorics.sum_prefCount_eq_card_filter`, `Combinatorics.sum_prefCount`, `Combinatorics.sum_prefCount_ge`, `Combinatorics.sum_prefCount_lt`, `Combinatorics.sum_prefCount_Ico`, `Combinatorics.sum_coe_mul_prefCount`.
- **Excess function and excess set**: `Combinatorics.excess`, `Combinatorics.excess_def`, `Combinatorics.excess_eq_sum_prefCount_ge`, `Combinatorics.excess_comp_perm`, `Combinatorics.excess_zero`, `Combinatorics.excess_eq_sub_sum_lt`, `Combinatorics.excess_eq_sub_sum_prefCount_lt`, `Combinatorics.excess_sub_excess`, `Combinatorics.excess_eq_succ_add_prefCount_sub_one`, `Combinatorics.excess_le_coe`, `Combinatorics.excess_lt_coe_succ`, `Combinatorics.excess_last`, `Combinatorics.sum_excess`, `Combinatorics.excessSet`, `Combinatorics.excessSet_def`, `Combinatorics.mem_excessSet`, `Combinatorics.zero_notMem_excessSet`, `Combinatorics.excessSet_comp_perm`, `Combinatorics.excessSum`, `Combinatorics.excessSum_def`, `Combinatorics.excessSum_comp_perm`, `Combinatorics.coe_excessSum`, `Combinatorics.sum_abs_excess_eq`, `Combinatorics.sum_neg_excess_compl_eq`.
- **Excess characterizations of classical parking functions**: `Combinatorics.isParkingFunction_iff_excess_le_zero`, `Combinatorics.isParkingFunction_iff_excessSet_eq_empty`, `Combinatorics.isParkingFunction_iff_card_lt_ge`.
- **Maximal intervals**: `Combinatorics.IsMaximalInterval`, `Combinatorics.isMaximalInterval_def`, `Combinatorics.isMaximalInterval_iff`, `Combinatorics.maximalIntervals`, `Combinatorics.maximalIntervals_def`, `Combinatorics.mem_maximalIntervals`, `Combinatorics.IsMaximalInterval.mem_of_le_of_le`, `Combinatorics.IsMaximalInterval.left_mem`, `Combinatorics.IsMaximalInterval.right_mem`, `Combinatorics.IsMaximalInterval.eq_of_mem`, `Combinatorics.IsMaximalInterval.disjoint_Icc`, `Combinatorics.existsUnique_isMaximalInterval_of_mem`, `Combinatorics.biUnion_maximalIntervals`, `Combinatorics.sum_eq_sum_maximalIntervals`, `Combinatorics.maximalIntervals_empty`, `Combinatorics.maximalIntervals_excessSet_comp_perm`, `Combinatorics.pos_of_isMaximalInterval_excessSet`, `Combinatorics.excess_left_eq_one_of_isMaximalInterval`, `Combinatorics.excess_pred_left_eq_zero_of_isMaximalInterval`, `Combinatorics.prefCount_pred_left_eq_zero_of_isMaximalInterval`, `Combinatorics.excess_right_add_one_le_prefCount`, `Combinatorics.excess_right_toNat_add_one_le_prefCount`, `Combinatorics.two_le_prefCount_right_of_isMaximalInterval`.
- **Nontrivial witnesses**: `Combinatorics.allZerosPref3`, `Combinatorics.isParkingFunction_allZerosPref3`, `Combinatorics.excessSet_allZerosPref3`, `Combinatorics.witnessPref3`, `Combinatorics.not_isParkingFunction_witnessPref3`, `Combinatorics.excessSet_witnessPref3`, `Combinatorics.isMaximalInterval_excessSet_witnessPref3`, `Combinatorics.not_isMaximalInterval_excessSet_witnessPref3_singleton`, `Combinatorics.excessSum_witnessPref3`, `Combinatorics.witnessPref3Singleton`, `Combinatorics.not_isParkingFunction_witnessPref3Singleton`, `Combinatorics.excessSet_witnessPref3Singleton`, `Combinatorics.isMaximalInterval_excessSet_witnessPref3Singleton`, `Combinatorics.excessSum_witnessPref3Singleton`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Excess (Excess Function, Excess Set, and Maximal Intervals for Parking Preferences). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Excess (Excess Function, Excess Set, and Maximal Intervals for Parking Preferences). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Excess (Excess Function, Excess Set, and Maximal Intervals for Parking Preferences). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Excess (Excess Function, Excess Set, and Maximal Intervals for Parking Preferences). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Excess (Excess Function, Excess Set, and Maximal Intervals for Parking Preferences). (5 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


### Frobenius Characteristic of the Parking Function Representation

`PaperLib.Combinatorics.ParkingFunction.FrobeniusCharacteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/FrobeniusCharacteristic.lean) · 14 public theorems · 12 definitions · 950 lines

Flags: 2 formalization caveats

This module constructs the permutation representation `Combinatorics.parkingRep` of the symmetric group `Equiv.Perm (Fin n)` on the parking functions of length `n`, computes its character via Pollak's circular shift on `ZMod (n + 1)`, and establishes the Frobenius characteristic formula `PF_n`, its Lagrange inversion generating series identity, and its expansion in the complete homogeneous symmetric function basis.

**Main declarations**

- `Combinatorics.parkingRep`, `Combinatorics.parkingFDRep`, `Combinatorics.parkingClassFunction`: the permutation representation on `parkingFunctions n` over a field `k`, its bundled finite-dimensional representation, and its complex class function.
- `Combinatorics.card_filter_parkingFunctions_comp_eq`, `Combinatorics.character_parkingRep`, `Combinatorics.character_parkingFDRep`, `Combinatorics.parkingClassFunction_apply`, `Combinatorics.finrank_parkingFDRep`: fixed-point enumeration `#{x ∈ PF_n | x ∘ σ⁻¹ = x} = (n + 1) ^ (ℓ(σ) - 1)`, character formula, and dimension `(n + 1) ^ (n - 1)`.
- `Combinatorics.parkingFrobeniusDeg`, `Combinatorics.parkingFrobenius`, `Combinatorics.stableFrobeniusCharacteristic_parkingClassFunction`: the symmetric function `PF_n = ∑_{μ ⊢ n} (n + 1)^{ℓ(μ) - 1} z_μ⁻¹ p_μ` and identification with the stable Frobenius characteristic of `parkingClassFunction n`.
- `Combinatorics.lagrangeParam_seriesH_eq`, `Combinatorics.parkingFrobenius_eq_coeff_lagrangeSeries`, `Combinatorics.parkingFrobeniusSeries`, `Combinatorics.parkingFrobeniusSeries_eq_lagrangeSeries`: Lagrange inversion formula and generating-series functional equations for `∑_{n ≥ 0} PF_n t^{n+1}`.
- `Combinatorics.parkingFrobenius_eq_sum_stableHsymmPart`: complete homogeneous basis expansion `PF_n = ∑_{μ ⊢ n} ((n)_{ℓ(μ)-1} / ∏_i m_i(μ)!) h_μ` for `1 ≤ n`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.FrobeniusCharacteristic (Frobenius Characteristic of the Parking Function Representation). (15 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.FrobeniusCharacteristic (Frobenius Characteristic of the Parking Function Representation). (12 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Haiman 1994](https://doi.org/10.1023/a:1022450120589), *Conjectures on the Quotient Ring by Diagonal Invariants*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Benson, Chakrabarty & Tetali 2010](https://doi.org/10.1016/j.disc.2010.01.002), *G -parking functions, acyclic orientations and spanning trees*


### Fuss–Catalan `k`-Parking Functions, Displacement, and Block Expansion

`PaperLib.Combinatorics.ParkingFunction.FussCatalan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/FussCatalan.lean) · 35 public theorems · 9 definitions · 841 lines

This module develops the combinatorial and enumerative theory of Fuss–Catalan `k`-parking functions `p : Fin n → ℕ` of length `n` and slope `k : ℕ`, defined by requiring the nondecreasing rearrangement `p ∘ Tuple.sort p` to satisfy `p (Tuple.sort p i) ≤ k * i.1` for every `i : Fin n`.

**Main declarations**

- `Combinatorics.IsKParkingFunction`, `Combinatorics.isKParkingFunction_def`, `Combinatorics.isKParkingFunction_iff`, `Combinatorics.instDecidableIsKParkingFunction`, `Combinatorics.isKParkingFunction_comp_equiv`, `Combinatorics.isKParkingFunction_of_le`, `Combinatorics.isKParkingFunction_iff_exists_perm_le`: Fuss–Catalan `k`-parking predicate, decidability, permutation invariance, monotonicity, and permuted domination.
- `Combinatorics.IsKParkingFunction.apply_le`, `Combinatorics.IsKParkingFunction.apply_lt_succ`, `Combinatorics.IsKParkingFunction.apply_lt_mul`, `Combinatorics.isKParkingFunction_zero_iff`, `Combinatorics.isKParkingFunction_iff_card_le_mul`, `Combinatorics.isKParkingFunction_iff_mul_card_lt`: pointwise coordinate bounds, degenerate `k = 0` characterization, and coarse/fine threshold characterizations.
- `Combinatorics.kParkingFunctions`, `Combinatorics.kParkingFunctions_def`, `Combinatorics.mem_kParkingFunctions`, `Combinatorics.isKParkingFunction_one_coe_iff`, `Combinatorics.kParkingEquivParkingFunctions`, `Combinatorics.kParkingEquivParkingFunctions_apply_coe`, `Combinatorics.kParkingEquivParkingFunctions_symm_apply`, `Combinatorics.kParkingEquivBounded`, `Combinatorics.kParkingEquivBounded_apply_coe`, `Combinatorics.kParkingEquivBounded_symm_apply`: the finset of `k`-parking functions and canonical equivalences with classical parking functions and bounded tuples.
- `Combinatorics.card_kParkingFunctions_zero`, `Combinatorics.card_kParkingFunctions`: Raney–Pollak Fuss–Catalan enumeration `(kParkingFunctions k n).card = (k * n + 1) ^ (n - 1)`.
- `Combinatorics.kParkingDisp`, `Combinatorics.kParkingDisp_def`, `Combinatorics.kParkingDisp_comp_equiv`, `Combinatorics.kParkingDisp_le`, `Combinatorics.IsKParkingFunction.kParkingDisp_nonneg`, `Combinatorics.IsKParkingFunction.kParkingDisp_le`, `Combinatorics.IsKParkingFunction.kParkingDisp_eq_zero_iff`: integer `k`-displacement statistic, bounds, and zero locus.
- `Combinatorics.expandKParking`, `Combinatorics.expandKParking_def`, `Combinatorics.expandKParking_apply`, `Combinatorics.expandKParking_mul_add`, `Combinatorics.expandKParking_one`, `Combinatorics.expandKParking_injective`, `Combinatorics.range_expandKParking`, `Combinatorics.isKParkingFunction_one_expandKParking_iff`, `Combinatorics.sum_expandKParking`, `Combinatorics.kParkingDisp_one_expandKParking`: `k`-fold block expansion, injectivity, block-constant image, `1`-parking equivalence, sum formula, and exact displacement scaling.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.FussCatalan (Fuss-Catalan k-Parking Functions, Displacement, and Block Expansion). (15 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.FussCatalan (Fuss-Catalan k-Parking Functions, Displacement, and Block Expansion). (15 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.FussCatalan (Fuss-Catalan k-Parking Functions, Displacement, and Block Expansion). (7 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Haiman 1994](https://doi.org/10.1023/a:1022450120589), *Conjectures on the Quotient Ring by Diagonal Invariants*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Benson, Chakrabarty & Tetali 2010](https://doi.org/10.1016/j.disc.2010.01.002), *G -parking functions, acyclic orientations and spanning trees*


### The Lattice of Subdiagonal Inversion Sequences

`PaperLib.Combinatorics.ParkingFunction.InversionSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/InversionSequence.lean) · 66 public theorems · 10 definitions · 615 lines

This module develops the finite distributive lattice $\Delta_n = \prod_{i=0}^{n-1} \{0, \dots, i\}$ of length-$n$ subdiagonal (inversion) sequences, modeled directly as the canonical dependent product `Combinatorics.InversionSequence n := (i : Fin n) → Fin ((i : ℕ) + 1)`. Through Mathlib's pointwise product instances, `InversionSequence n` inherits `CompleteDistribLattice`, `BoundedOrder`, `Fintype`, `DecidableEq`, and `DecidableLE` without wrapper overhead.

**Main declarations**

- `Combinatorics.InversionSequence`, `Combinatorics.InversionSequence.val_le_coe`, `Combinatorics.InversionSequence.val_zero`, `Combinatorics.InversionSequence.card`: canonical product-of-chains carrier $\Delta_n$, coordinate bounds, and cardinality $n!$.
- `Combinatorics.InversionSequence.bot_apply`, `Combinatorics.InversionSequence.top_apply`, `Combinatorics.InversionSequence.constCap`, `Combinatorics.InversionSequence.ofBound`, `Combinatorics.InversionSequence.indicatorMax`, `Combinatorics.InversionSequence.update`: extremal elements, capped constant strategies, bounded constructors, maximal-on-subset indicators, and single-coordinate updates.
- `Combinatorics.InversionSequence.rank`, `Combinatorics.InversionSequence.rank_bot`, `Combinatorics.InversionSequence.rank_top`, `Combinatorics.InversionSequence.rank_mono`, `Combinatorics.InversionSequence.rank_strictMono`, `Combinatorics.InversionSequence.rank_le_choose_two`, `Combinatorics.InversionSequence.rank_eq_zero_iff`, `Combinatorics.InversionSequence.rank_eq_choose_two_iff`, `Combinatorics.InversionSequence.covBy_iff_le_and_rank_eq`, `Combinatorics.InversionSequence.isCoatom_iff_rank_eq`, `Combinatorics.InversionSequence.isCoatom_iff_existsUnique_pred`: rank function, strict monotonicity, graded covering relation, and coatom characterizations.
- `Combinatorics.InversionSequence.support`, `Combinatorics.InversionSequence.mem_support`, `Combinatorics.InversionSequence.zero_notMem_support`, `Combinatorics.InversionSequence.support_bot`, `Combinatorics.InversionSequence.support_top`, `Combinatorics.InversionSequence.support_indicatorMax`, `Combinatorics.InversionSequence.support_mono`, `Combinatorics.InversionSequence.le_indicatorMax_support`, `Combinatorics.InversionSequence.card_support_indicatorMax_le`: nonzero coordinate support and its relation to `indicatorMax`.
- `Combinatorics.InversionSequence.IsZeroOne`, `Combinatorics.InversionSequence.isZeroOne_iff`, `Combinatorics.InversionSequence.isZeroOne_iff_le_constCap_one`, `Combinatorics.InversionSequence.isZeroOne_bot`: binary $\{0, 1\}$ inversion sequences and principal-downset characterization.
- `Combinatorics.InversionSequence.isFilteringSubset_iff_empty_or_principal_invSeq`, `Combinatorics.InversionSequence.isFilteringSubset_iff_isUpperSet_and_inf_mem_invSeq`, `Combinatorics.InversionSequence.upperClosure_singleton_eq_Ici`: filtering-subset and principal-filter bridges via `PaperLib.Order.UpperLower.Filtering`.
- `Combinatorics.InversionSequence.nontrivial_of_two_le`, `Combinatorics.InversionSequence.coatomWitness3`, `Combinatorics.InversionSequence.isCoatom_coatomWitness3`, `Combinatorics.InversionSequence.rank_coatomWitness3`, `Combinatorics.InversionSequence.not_isCoatom_bot_three`, `Combinatorics.InversionSequence.isZeroOne_constCap_one_three`, `Combinatorics.InversionSequence.not_isZeroOne_top_three`, `Combinatorics.InversionSequence.nonPrincipalUpperWitness3`, `Combinatorics.InversionSequence.isUpperSet_nonPrincipalUpperWitness3`, `Combinatorics.InversionSequence.not_isPrincipalFilteringSubset_nonPrincipalUpperWitness3`: nontrivial positive, negative, and separation witnesses on $\Delta_3$.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.InversionSequence (The Lattice of Subdiagonal Inversion Sequences). (15 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.InversionSequence (The Lattice of Subdiagonal Inversion Sequences). (15 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.InversionSequence (The Lattice of Subdiagonal Inversion Sequences). (15 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.InversionSequence (The Lattice of Subdiagonal Inversion Sequences). (15 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.InversionSequence (The Lattice of Subdiagonal Inversion Sequences). (6 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Haiman 1994](https://doi.org/10.1023/a:1022450120589), *Conjectures on the Quotient Ring by Diagonal Invariants*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Benson, Chakrabarty & Tetali 2010](https://doi.org/10.1016/j.disc.2010.01.002), *G -parking functions, acyclic orientations and spanning trees*


### Classical Lucky Cars and the Gessel–Seo Generating Function

`PaperLib.Combinatorics.ParkingFunction.LuckyCar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/LuckyCar.lean) · 19 public theorems · 10 definitions · 837 lines

This module develops the theory of classically lucky cars under sequential linear probing (`Combinatorics.classicalOutcome`) on arbitrary rectangular preference tuples `x : Fin m → Fin n` and proves the Gessel–Seo lucky-car generating function for classical parking functions via Pollak's circular parking bijection on `ZMod (n + 1)`.

**Main declarations**

- `Combinatorics.IsClassicalLuckyCar`, `Combinatorics.isClassicalLuckyCar_def`, `Combinatorics.instDecidableIsClassicalLuckyCar`, `Combinatorics.isClassicalLuckyCar_iff_notMem`, `Combinatorics.isClassicalLuckyCar_zero`, `Combinatorics.classicalOutcome_eq_some_parkingOutcome`, `Combinatorics.isClassicalLuckyCar_iff_isLuckyCar`: classically lucky cars on rectangular tuples and equivalence with `Combinatorics.IsLuckyCar` on square parking functions.
- `Combinatorics.classicalLuckyCars`, `Combinatorics.classicalLuckyCars_def`, `Combinatorics.mem_classicalLuckyCars`, `Combinatorics.classicalLuckyCount`, `Combinatorics.classicalLuckyCount_def`, `Combinatorics.one_le_classicalLuckyCount`, `Combinatorics.classicalOccupiedPrefix_eq_image_of_forall_lt_lucky`, `Combinatorics.injOn_classicalLuckyCars`, `Combinatorics.classicalLuckyCount_le_card_image`, `Combinatorics.classicalLuckyCount_eq_iff_injective`, `Combinatorics.classicalLuckyCount_perm`: lucky-car finsets, counts, and permutation characterization.
- `Combinatorics.gesselSeo_lucky_generating_function`, `Combinatorics.sum_pow_classicalLuckyCount`, `Combinatorics.gesselSeo_lucky_generating_function_one`, `Combinatorics.gesselSeo_lucky_generating_function_two`, `Combinatorics.not_gesselSeo_lucky_generating_function_zero`: Gessel–Seo generating function via circular linear probing on `ZMod (n + 1)`, polynomial evaluation, small-`n` specializations, and sharpness at `n = 0`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.LuckyCar (Classical Lucky Cars and the Gessel-Seo Generating Function). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.LuckyCar (Classical Lucky Cars and the Gessel-Seo Generating Function). (4 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


### Label-Permutation Invariance and Max-Leaf Prüfer Conjugation

`PaperLib.Combinatorics.ParkingFunction.MaxLeafPrufer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/MaxLeafPrufer.lean) · 24 public theorems · 7 definitions · 444 lines

This module develops vertex-permutation invariance of labeled tree spaces and the max-leaf Prüfer encoding on `Fin (m + 2)` obtained by conjugating `SimpleGraph.pruferEquiv` by `Fin.revPerm`:

1. **Label-permutation symmetry (`SimpleGraph.permTreeEquiv`)**: any permutation `σ : Equiv.Perm V` acts on `{T : SimpleGraph V // T.IsTree}` via `SimpleGraph.map σ`, preserving `uniformOn Set.univ`. When `σ 0 = 0`, it commutes with the `0`-rooted child and parent relations (`SimpleGraph.isChild_permTreeEquiv_iff_of_apply_zero`, `SimpleGraph.treeParent_permTreeEquiv_of_apply_zero`).
2. **Max-leaf Prüfer conjugation (`SimpleGraph.maxLeafPruferEquiv`)**: conjugating `SimpleGraph.pruferEquiv` by `Fin.revPerm` repeatedly deletes the largest-label leaf (`SimpleGraph.maxLeafPruferLeafSeq`) and records its unique remaining neighbor (`SimpleGraph.maxLeafPruferCode`). Every deleted leaf is nonzero, every code entry equals the `0`-rooted parent of its deleted leaf (`SimpleGraph.maxLeafPruferCode_eq_treeParent`), the unique remaining nonzero vertex `SimpleGraph.maxLeafPruferLast` is a child of `0` (`SimpleGraph.treeParent_maxLeafPruferLast_eq_zero`), and `maxLeafPruferCode` pushes the uniform measure on trees forward to the uniform measure on `Fin m → Fin (m + 2)` (`SimpleGraph.map_maxLeafPruferCode_uniformOn`).

**Main declarations**

- `SimpleGraph.permTreeEquiv`, `SimpleGraph.permTreeEquiv_def`, `SimpleGraph.permTreeEquiv_apply_coe`, `SimpleGraph.permTreeEquiv_symm_apply_coe`, `SimpleGraph.map_permTreeEquiv_uniformOn`, `SimpleGraph.isChild_permTreeEquiv_iff_of_apply_zero`, `SimpleGraph.treeParent_permTreeEquiv_of_apply_zero`.
- `SimpleGraph.maxLeafPruferLeafSeq`, `SimpleGraph.maxLeafPruferLeafSeq_def`, `SimpleGraph.maxLeafPruferLeafSeq_apply`, `SimpleGraph.maxLeafPruferLeafSeq_injective`, `SimpleGraph.maxLeafPruferLeafSeq_ne_zero`, `SimpleGraph.maxLeafPruferCode`, `SimpleGraph.maxLeafPruferCode_def`, `SimpleGraph.maxLeafPruferCode_apply`, `SimpleGraph.maxLeafPruferCode_eq_treeParent`, `SimpleGraph.maxLeafPruferLast`, `SimpleGraph.maxLeafPruferLast_ne_zero`, `SimpleGraph.maxLeafPruferLast_notMem_range`, `SimpleGraph.eq_maxLeafPruferLast_iff`, `SimpleGraph.treeParent_maxLeafPruferLast_eq_zero`, `SimpleGraph.ofMaxLeafPruferCode`, `SimpleGraph.ofMaxLeafPruferCode_def`, `SimpleGraph.isTree_ofMaxLeafPruferCode`, `SimpleGraph.maxLeafPruferEquiv`, `SimpleGraph.maxLeafPruferEquiv_def`, `SimpleGraph.maxLeafPruferEquiv_apply`, `SimpleGraph.maxLeafPruferEquiv_symm_apply_coe`, `SimpleGraph.map_maxLeafPruferCode_uniformOn`, `SimpleGraph.maxLeafPruferEquiv_witness_fin3`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.MaxLeafPrufer (Label-Permutation Invariance and Max-Leaf Prüfer Conjugation). (15 declarations; Chassaing & Marckert 2001; Diaconis & Hicks 2017; Konheim & Weiss 1966)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.MaxLeafPrufer (Label-Permutation Invariance and Max-Leaf Prüfer Conjugation). (9 declarations; Chassaing & Marckert 2001; Diaconis & Hicks 2017; Konheim & Weiss 1966)

**Sources**: [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*


### Monotone Inversion Sequences, Tuple Sorting, and Catalan Enumeration

`PaperLib.Combinatorics.ParkingFunction.MonotoneInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/MonotoneInversion.lean) · 15 public theorems · 2 definitions · 242 lines

This module connects `Combinatorics.InversionSequence n` with Dyck area vectors (`DyckAreaVec n`), `Tuple.sort`, and the Catalan numbers (`catalan n`):

1. **Order-reversing bijection with Dyck area vectors**: the map `ρ ↦ (i ↦ i - (ρ i : ℕ))` defines an explicit equivalence `Combinatorics.InversionSequence.monotoneEquivDyckAreaVec` from nondecreasing inversion sequences `{ρ : InversionSequence n // Monotone (fun i ↦ (ρ i : ℕ))}` onto `DyckAreaVec n`.
2. **Catalan enumeration**: transferring `DyckAreaVec.card_eq_catalan` along this bijection shows that both `{ρ : InversionSequence n // Monotone (fun i ↦ (ρ i : ℕ))}` and `Finset.univ.filter fun ρ : InversionSequence n ↦ Monotone (fun i ↦ (ρ i : ℕ))` have cardinality `catalan n`.
3. **Sorting closure**: rearranging any `ρ : InversionSequence n` into nondecreasing order via `Tuple.sort` produces a nondecreasing inversion sequence `ρ.sort` satisfying `ρ.sort = ρ` if and only if `Monotone (fun i ↦ (ρ i : ℕ))`.

**Main declarations**

- `Combinatorics.InversionSequence.monotoneEquivDyckAreaVec`: bijection between monotone inversion sequences of length `n` and `DyckAreaVec n`.
- `Combinatorics.InversionSequence.card_monotone`, `Combinatorics.InversionSequence.card_filter_monotone`: Catalan enumeration of monotone inversion sequences.
- `Combinatorics.InversionSequence.sort`, `Combinatorics.InversionSequence.val_sort`, `Combinatorics.InversionSequence.monotone_sort`, `Combinatorics.InversionSequence.sort_eq_self_iff`: sorting an inversion sequence into a monotone inversion sequence.
- `Combinatorics.InversionSequence.card_filter_monotone_two`, `Combinatorics.InversionSequence.card_filter_monotone_three`, `Combinatorics.InversionSequence.sort_witness_three`: concrete witnesses on `n = 2, 3`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.MonotoneInversion (Monotone Inversion Sequences, Tuple Sorting, and Catalan Enumeration). (15 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Haiman 1994](https://doi.org/10.1023/a:1022450120589), *Conjectures on the Quotient Ring by Diagonal Invariants*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Benson, Chakrabarty & Tetali 2010](https://doi.org/10.1016/j.disc.2010.01.002), *G -parking functions, acyclic orientations and spanning trees*


### Classical and MVP Parking Outcome Maps and Outcome Fibres

`PaperLib.Combinatorics.ParkingFunction.MvpOutcome` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/MvpOutcome.lean) · 70 public theorems · 19 definitions · 1,258 lines

Flags: states conjecture(s)

This module formalizes the sequential street dynamics, outcome permutations, and outcome fibres of the classical Konheim–Weiss parking rule and the Most Valuable Player (MVP) parking rule on `Fin n → Fin n` under standard Lean axioms.

**Main declarations**

- `Combinatorics.firstFreeSpotFrom`, `Combinatorics.classicalParkStep`, `Combinatorics.mvpParkStep`, `Combinatorics.classicalParkPrefix`, `Combinatorics.mvpParkPrefix`, `Combinatorics.classicalParkProcess`, `Combinatorics.mvpParkProcess`: computable street steps, prefixes, and full processes.
- `Combinatorics.isSome_mvpParkPrefix_iff_classicalParkPrefix`, `Combinatorics.mvpParkPrefix_eq_none_iff_classicalParkPrefix`, `Combinatorics.isSome_classicalParkProcess_iff`, `Combinatorics.isSome_mvpParkProcess_iff`: occupied-spot invariance and `IsParkingFunction` characterizations.
- `Combinatorics.extractOutcomePerm`, `Combinatorics.classicalOutcomePerm?`, `Combinatorics.mvpOutcome?`, `Combinatorics.classicalOutcomePerm`, `Combinatorics.mvpOutcome`, `Combinatorics.classicalFibre`, `Combinatorics.mvpFibre`, `Combinatorics.sum_card_classicalFibre`, `Combinatorics.sum_card_mvpFibre`, `Combinatorics.classicalOutcomePerm?_eq_parkPerm?`, `Combinatorics.classicalOutcomePerm_eq_parkingPerm`, `Combinatorics.classicalFibre_eq_filter_parkPerm?`, `Combinatorics.card_classicalFibre`, `Combinatorics.isParkingFunction_symm_coe`, `Combinatorics.mvpOutcome?_symm_coe`, `Combinatorics.classicalOutcomePerm?_symm_coe`, `Combinatorics.symm_coe_mem_mvpFibre`: computable outcomes, fibres, upstream `parkPerm?` bridges, fibre-sum identities, and zero-collision witnesses.
- `Combinatorics.apply_mvpOutcome_le`, `Combinatorics.lt_mvpOutcome_of_apply_lt`, `Combinatorics.mvpOutcome_eq_of_forall_apply_eq`, `Combinatorics.mvpOutcome?_comp_swap_of_injective_le`, `Combinatorics.mvpOutcome?_update_firstCollision`, `Combinatorics.classicalOutcomePerm?_update_firstCollision`: forward movement, inversion property, prefix-swap equivariance, and first-collision invariance.
- `Combinatorics.decPerm`, `Combinatorics.splitRightPerm`, `Combinatorics.splitRightTwoPerm`, `Combinatorics.MvpLargestFibreConjecture`, `Combinatorics.card_mvpFibre_splitRightTwoPerm_lt_decPerm_three`: decreasing and split permutations, open maximum-fibre conjecture, and `n = 3` witnesses.

**Literature-linked results**

- *conjecture, close match* — Open MVP largest-fibre conjecture asserting that for every n >= 6, the permutation splitRightTwoPerm n attains the maximum MVP parking outcome fibre cardinality over Equiv.Perm (Fin n). (1 declaration; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.MvpOutcome (Classical and MVP Parking Outcome Maps and Outcome Fibres). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.MvpOutcome (Classical and MVP Parking Outcome Maps and Outcome Fibres). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.MvpOutcome (Classical and MVP Parking Outcome Maps and Outcome Fibres). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.MvpOutcome (Classical and MVP Parking Outcome Maps and Outcome Fibres). (8 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


### Greedy Parking Outcomes, Parking Tables, and Outcome-Fiber Enumeration

`PaperLib.Combinatorics.ParkingFunction.Outcome` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/Outcome.lean) · 49 public theorems · 9 definitions · 892 lines

This module formalizes the greedy sequential parking process on `Fin n → Fin n`, the induced parking outcome permutation `parkPerm?` / `parkingPerm`, the parking run-length `parkingRunLength` and parking table `parkingTable` of Colmenarejo et al., and the product formula for the number of parking functions producing a given outcome permutation.

**Main declarations**

- **Greedy sequential parking process**: `Combinatorics.parkFind?`, `Combinatorics.parkFind?_def`, `Combinatorics.parkFind?_eq_some_iff`, `Combinatorics.parkFind?_isSome_iff`, `Combinatorics.parkCars?`, `Combinatorics.parkCars?_zero`, `Combinatorics.parkCars?_succ_of_lt`, `Combinatorics.parkCarPos?`, `Combinatorics.parkCarPos?_def`, `Combinatorics.parkCarPos?_isSome_of_parkCars?_isSome`, `Combinatorics.parkCarPos?_inj`, `Combinatorics.parkCars?_isSome_iff_isParkingFunction`, `Combinatorics.parkCarPos?_isSome_iff_isParkingFunction`.
- **Parking outcome permutations**: `Combinatorics.parkPerm?`, `Combinatorics.parkPerm?_isSome_iff`, `Combinatorics.parkCarPos?_eq_some_of_parkPerm?_eq_some`, `Combinatorics.parkPerm?_eq_some_iff`, `Combinatorics.parkingPerm`, `Combinatorics.parkingPerm_def`, `Combinatorics.parkPerm?_eq_some_parkingPerm`, `Combinatorics.parkingPerm_eq_iff`, `Combinatorics.parkingPerm_spec`, `Combinatorics.parkPerm?_eq_some_iff_parkingPerm`.
- **Parking run-length and parking table**: `Combinatorics.parkingRunLength`, `Combinatorics.parkingRunLength_def`, `Combinatorics.one_le_parkingRunLength`, `Combinatorics.parkingRunLength_le`, `Combinatorics.le_of_le_parkingRunLength`, `Combinatorics.parkingRunLength_eq_iff`, `Combinatorics.parkingRunLength_eq_succ_of_forall_le`, `Combinatorics.parkingRunLength_eq_one_of_lt`, `Combinatorics.parkingRunLength_eq_one_of_val_eq_zero`, `Combinatorics.parkingRunLength_of_isOrderIsomorphic`, `Combinatorics.parkingTable`, `Combinatorics.parkingTable_def`, `Combinatorics.one_le_parkingTable`, `Combinatorics.parkingTable_le`, `Combinatorics.parkingTable_eq_iff`, `Combinatorics.apply_lt_of_le_parkingTable`, `Combinatorics.parkingTable_eq_of_isOrderIsomorphic`.
- **Outcome-fiber bijection and enumeration**: `Combinatorics.parkPerm?_eq_some_iff_le_parkingTable`, `Combinatorics.parkingPermFiberEquiv`, `Combinatorics.parkingPermFiberEquiv_apply`, `Combinatorics.parkingPermFiberEquiv_symm_apply`, `Combinatorics.card_filter_parkPerm?_eq_some`, `Combinatorics.card_filter_parkingPerm_eq`, `Combinatorics.sum_prod_parkingTable`.
- **Nontrivial witnesses**: `Combinatorics.parkCars?_witness_fin2`, `Combinatorics.parkCars?_none_witness_fin2`, `Combinatorics.parkPerm?_witness_fin2`, `Combinatorics.parkPerm?_swap_witness_fin2`, `Combinatorics.parkPerm?_none_witness_fin2`, `Combinatorics.perm23154`, `Combinatorics.perm23154_def`, `Combinatorics.parkingTable_perm23154`, `Combinatorics.prod_parkingTable_perm23154`, `Combinatorics.card_filter_parkPerm?_perm23154`, `Combinatorics.parkPerm?_fiber_witness_fin5`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Outcome (Greedy Parking Outcomes, Parking Tables, and Outcome-Fiber Enumeration). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Outcome (Greedy Parking Outcomes, Parking Tables, and Outcome-Fiber Enumeration). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


### The Sequential Parking Process, Outcome Permutations, and Monotone Parking Functions

`PaperLib.Combinatorics.ParkingFunction.OutcomeExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/OutcomeExt.lean) · 30 public theorems · 16 definitions · 866 lines

This module develops the sequential parking process and outcome permutation of a classical parking function on `Fin n → Fin n` (zero-indexed: cars `0, …, n - 1` arrive in order, and car `i` prefers spot `x i` and parks in the smallest unoccupied spot `≥ x i`), together with monotone and antitone parking functions and their Catalan enumeration.

**Main declarations**

- `Combinatorics.parkingSpot`, `Combinatorics.parkingSpot_ge`, `Combinatorics.parkingSpot_injective`, `Combinatorics.parkingSpot_min`: the spot assigned to each car `i : Fin n` by the sequential parking process, its lower bound `x i ≤ parkingSpot x hx i`, injectivity, and minimality (every spot in `[x i, parkingSpot x hx i)` is already occupied by an earlier car).
- `Combinatorics.parkingSpotEquiv`, `Combinatorics.parkingSpotEquiv_apply`, `Combinatorics.parkingSpotEquiv_eq_of_spec`: the parking spot assignment bundled as a permutation `Equiv.Perm (Fin n)` and its uniqueness characterization.
- `Combinatorics.parkingOrder`, `Combinatorics.parkingOrder_def`, `Combinatorics.parkingOrder_symm_eq_parkingSpotEquiv`, `Combinatorics.parkingOrder_parkingSpot`, `Combinatorics.parkingSpot_parkingOrder`, `Combinatorics.le_of_parkingOrder`, `Combinatorics.le_symm_parkingOrder`, `Combinatorics.parkingOrder_lt_of_between`, `Combinatorics.parkingOrder_lt_of_between_symm`, `Combinatorics.parkingOrder_eq_iff`, `Combinatorics.parkingOrder_eq_iff_symm`, `Combinatorics.isParkingFunction_perm_symm`, `Combinatorics.parkingOrder_perm_symm`: the parking outcome (order) permutation `π = (parkingSpotEquiv x hx).symm` (where `π s` is the car parked at spot `s`), its complete order-theoretic characterization, and surjectivity onto `Equiv.Perm (Fin n)`.
- `Combinatorics.parkingOrder_witness_fin3_a`, `Combinatorics.parkingOrder_witness_fin3_b`, `Combinatorics.parkingOrder_witness_fin6`: explicit verified outcomes on `![1, 1, 0]`, `![2, 0, 0]`, and `![4, 1, 3, 1, 0, 0]`.
- `Combinatorics.monotoneParkingFunctions`, `Combinatorics.monotoneParkingFunctions_def`, `Combinatorics.mem_monotoneParkingFunctions`, `Combinatorics.antitoneParkingFunctions`, `Combinatorics.antitoneParkingFunctions_def`, `Combinatorics.mem_antitoneParkingFunctions`, `Combinatorics.isParkingFunction_iff_le_id_of_monotone`, `Combinatorics.isParkingFunction_iff_le_rev_of_antitone`, `Combinatorics.monotoneParkingFunctionsEquivAntitone`, `Combinatorics.monotoneParkingFunctionsEquivAntitone_apply`, `Combinatorics.monotoneParkingFunctionsEquivAntitone_symm_apply`, `Combinatorics.card_monotoneParkingFunctions`, `Combinatorics.card_antitoneParkingFunctions`: monotone and antitone parking functions, their pointwise characterizations, the reversal bijection, and exact Catalan enumeration `|(monotoneParkingFunctions n)| = catalan n` and `|(antitoneParkingFunctions n)| = catalan n`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.OutcomeExt (The Sequential Parking Process, Outcome Permutations, and Monotone Parking Functions). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.OutcomeExt (The Sequential Parking Process, Outcome Permutations, and Monotone Parking Functions). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


### Classical Parking Outcome Permutations and Spiro's Outcome-Fiber Theorem

`PaperLib.Combinatorics.ParkingFunction.OutcomeFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/OutcomeFiber.lean) · 23 public theorems · 3 definitions · 391 lines

This module formalizes the outcome permutation `parkingOutcomePerm` of a classical parking function `x : Fin n → Fin n`, the contiguous left-run span `spiroSpan`, and Spiro's product formula for the cardinality of each outcome fiber of classical parking functions, proved under standard Lean axioms.

**Main declarations**

- **Classical outcome permutation**: `Combinatorics.parkingOutcomePerm`, `Combinatorics.parkingOutcomePerm_def`, `Combinatorics.classicalOutcome_eq_some_parkingOutcomePerm`, `Combinatorics.le_parkingOutcomePerm_apply`, `Combinatorics.parkingOutcomePerm_zero`, `Combinatorics.classicalOutcome_parkingOutcomePerm_symm`, `Combinatorics.parkingOutcomePerm_eq_iff`, `Combinatorics.classicalOccupiedBefore_eq_image_parkingOutcomePerm`.
- **Contiguous left-run spans and Spiro's outcome-fiber theorem**: `Combinatorics.spiroSpan`, `Combinatorics.spiroSpan_def`, `Combinatorics.one_le_spiroSpan`, `Combinatorics.spiroSpan_le`, `Combinatorics.spiroSpan_zero`, `Combinatorics.le_spiroSpan_iff`, `Combinatorics.sub_spiroSpan_le_iff`, `Combinatorics.exists_parkingOutcomePerm_eq_iff`, `Combinatorics.card_parkingFunctions_outcome_eq`, `Combinatorics.sum_prod_spiroSpan_symm_eq_card_parkingFunctions`, `Combinatorics.sum_prod_spiroSpan_eq_card_parkingFunctions`.
- **Asymmetry under permutation inversion on `Fin 4`**: `Combinatorics.spiroCyclePerm4`, `Combinatorics.spiroCyclePerm4_apply_vec`, `Combinatorics.spiroCyclePerm4_symm_apply_vec`, `Combinatorics.prod_spiroSpan_symm_spiroCyclePerm4`, `Combinatorics.prod_spiroSpan_spiroCyclePerm4`, `Combinatorics.prod_spiroSpan_symm_ne_prod_spiroSpan_spiroCyclePerm4`, `Combinatorics.card_parkingFunctions_outcome_eq_spiroCyclePerm4`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.OutcomeFiber (Classical Parking Outcome Permutations and Spiro's Outcome-Fiber Theorem). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.OutcomeFiber (Classical Parking Outcome Permutations and Spiro's Outcome-Fiber Theorem). (8 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


### Parking Assortments and Spatial Order Permutations

`PaperLib.Combinatorics.ParkingFunction.ParkingAssortment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/ParkingAssortment.lean) · 43 public theorems · 7 definitions · 859 lines

Flags: 1 formalization caveat

This module develops the canonical theory of **parking assortments** for cars of varying positive lengths `y : Fin n → ℕ` on a one-way street of total length `m = ∑ i, y i` (Chen, Harris, Martínez Mori, Pabón-Cancel, and Sargent, 2022, *Permutation Invariant Parking Assortments*), proved under standard Lean axioms.

**Main declarations**

- **Single-step parking assortment rule**: `Combinatorics.firstFittingSpot`, `Combinatorics.firstFittingSpot_def`, `Combinatorics.firstFittingSpot_eq_some_iff`, `Combinatorics.firstFittingSpot_eq_none_iff`, `Combinatorics.firstFittingSpot_isSome_iff`, `Combinatorics.le_of_firstFittingSpot_eq_some`, `Combinatorics.add_le_of_firstFittingSpot_eq_some`, `Combinatorics.disjoint_of_firstFittingSpot_eq_some`, `Combinatorics.not_fit_of_firstFittingSpot_eq_some_of_lt`, `Combinatorics.firstFittingSpot_of_disjoint`, `Combinatorics.firstFittingSpot_eq_some_of_parkingSeqSpot?_eq_some`, `Combinatorics.firstFittingSpot_one`.
- **Sequential parking assortment simulation**: `Combinatorics.parkingAssortOccupiedPrefix`, `Combinatorics.parkingAssortOccupiedPrefix_zero`, `Combinatorics.parkingAssortOccupiedPrefix_succ`, `Combinatorics.parkingAssortOccupiedBefore`, `Combinatorics.parkingAssortOccupiedBefore_def`, `Combinatorics.parkingAssortOutcome`, `Combinatorics.parkingAssortOutcome_def`, `Combinatorics.mem_parkingAssortOccupiedBefore`, `Combinatorics.parkingAssortOccupiedBefore_eq_biUnion`, `Combinatorics.parkingAssortOutcome_eq_some_iff`, `Combinatorics.le_of_parkingAssortOutcome_eq_some`, `Combinatorics.add_le_of_parkingAssortOutcome_eq_some`, `Combinatorics.disjoint_carSpots_of_parkingAssortOutcome_eq_some`, `Combinatorics.pairwise_disjoint_carSpots_of_assort_eq_some`.
- **Parking assortment predicate, finset, and spatial order permutation**: `Combinatorics.IsParkingAssortment`, `Combinatorics.isParkingAssortment_def`, `Combinatorics.isParkingAssortment_iff`, `Combinatorics.IsParkingAssortment.pos`, `Combinatorics.IsParkingAssortment.isSome`, `Combinatorics.instDecidablePredIsParkingAssortment`, `Combinatorics.parkingAssortments`, `Combinatorics.parkingAssortments_def`, `Combinatorics.mem_parkingAssortments`, `Combinatorics.parkingAssortOrderPerm`, `Combinatorics.parkingAssortOrderPerm_strictMono`, `Combinatorics.parkingAssortOutcome_apply_parkingAssortOrderPerm`, `Combinatorics.parkingAssortOrderPerm_eq_iff`, `Combinatorics.parkingAssortOccupiedBefore_eq_biUnion_orderPerm`.
- **Parking-sequence bridge, unit-length specialization, and `Fin 3` witnesses**: `Combinatorics.parkingAssortOutcome_eq_parkingSeqOutcome_of_isParkingSequence`, `Combinatorics.IsParkingSequence.isParkingAssortment`, `Combinatorics.parkingSequences_subset_parkingAssortments`, `Combinatorics.parkingAssortOrderPerm_of_isParkingSequence`, `Combinatorics.isParkingAssortment_constOne_iff`, `Combinatorics.parkingAssortOrderPerm_constOne_symm`, `Combinatorics.isParkingAssortment_witness_fin3`, `Combinatorics.mem_parkingAssortments_witness_fin3`, `Combinatorics.parkingAssortOutcome_witness_fin3`, `Combinatorics.parkingAssortOrderPerm_witness_fin3`, `Combinatorics.parkingSequences_ssubset_parkingAssortments_fin3`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.ParkingAssortment (Parking Assortments and Spatial Order Permutations). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.ParkingAssortment (Parking Assortments and Spatial Order Permutations). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.ParkingAssortment (Parking Assortments and Spatial Order Permutations). (13 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


### Parking Sequences and Spatial Order Permutations

`PaperLib.Combinatorics.ParkingFunction.ParkingSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/ParkingSequence.lean) · 57 public theorems · 14 definitions · 1,080 lines

Flags: 1 formalization caveat

This module develops the canonical theory of **parking sequences** for cars of varying positive lengths `y : Fin n → ℕ` on a one-way street of total length `m = ∑ i, y i` (Ehrenborg and Happ, 2016, *Parking Cars of Different Sizes*, Amer. Math. Monthly 123(10): 1045–1048), proved under standard Lean axioms.

**Main declarations**

- **Contiguous spot blocks and disjoint-block layout permutation**: `Combinatorics.carSpots`, `Combinatorics.carSpots_def`, `Combinatorics.mem_carSpots`, `Combinatorics.card_carSpots_of_add_le`, `Combinatorics.mem_carSpots_self`, `Combinatorics.disjoint_carSpots_of_le`, `Combinatorics.injective_of_disjoint_carSpots`, `Combinatorics.biUnion_carSpots_eq_univ`, `Combinatorics.disjointBlocksPerm`, `Combinatorics.disjointBlocksPerm_strictMono`, `Combinatorics.disjointBlocksPerm_eq_iff_strictMono`, `Combinatorics.val_apply_disjointBlocksPerm`, `Combinatorics.disjointBlocksPerm_eq_iff`.
- **Single-step and sequential parking sequence simulation**: `Combinatorics.parkingSeqSpot?`, `Combinatorics.parkingSeqSpot?_def`, `Combinatorics.parkingSeqSpot?_eq_some_iff`, `Combinatorics.parkingSeqSpot?_eq_some_iff_full`, `Combinatorics.parkingSeqSpot?_eq_none_iff`, `Combinatorics.le_of_parkingSeqSpot?_eq_some`, `Combinatorics.add_le_of_parkingSeqSpot?_eq_some`, `Combinatorics.disjoint_of_parkingSeqSpot?_eq_some`, `Combinatorics.parkingSeqOccupiedPrefix`, `Combinatorics.parkingSeqOccupiedPrefix_zero`, `Combinatorics.parkingSeqOccupiedPrefix_succ`, `Combinatorics.parkingSeqOccupiedBefore`, `Combinatorics.parkingSeqOccupiedBefore_def`, `Combinatorics.parkingSeqOutcome`, `Combinatorics.parkingSeqOutcome_def`, `Combinatorics.mem_parkingSeqOccupiedBefore`, `Combinatorics.parkingSeqOccupiedBefore_eq_biUnion`, `Combinatorics.parkingSeqOutcome_eq_some_iff`, `Combinatorics.le_of_parkingSeqOutcome_eq_some`, `Combinatorics.add_le_of_parkingSeqOutcome_eq_some`, `Combinatorics.disjoint_carSpots_of_parkingSeqOutcome_eq_some`, `Combinatorics.pairwise_disjoint_carSpots_of_eq_some`.
- **Parking sequence predicate, finset, and spatial order permutation**: `Combinatorics.IsParkingSequence`, `Combinatorics.isParkingSequence_def`, `Combinatorics.isParkingSequence_iff`, `Combinatorics.IsParkingSequence.pos`, `Combinatorics.IsParkingSequence.isSome`, `Combinatorics.instDecidablePredIsParkingSequence`, `Combinatorics.parkingSequences`, `Combinatorics.parkingSequences_def`, `Combinatorics.mem_parkingSequences`, `Combinatorics.sum_Iio_lt_sum`, `Combinatorics.parkingSeqOrderPerm`, `Combinatorics.parkingSeqOrderPerm_strictMono`, `Combinatorics.parkingSeqOutcome_apply_parkingSeqOrderPerm`, `Combinatorics.parkingSeqOrderPerm_eq_iff`, `Combinatorics.parkingSeqOccupiedBefore_eq_biUnion_orderPerm`.
- **Unit-length specialization and concrete witnesses**: `Combinatorics.castUnitPref`, `Combinatorics.castUnitPref_def`, `Combinatorics.castUnitPref_apply`, `Combinatorics.uncastUnitPref`, `Combinatorics.uncastUnitPref_def`, `Combinatorics.uncastUnitPref_apply`, `Combinatorics.castUnitPref_uncastUnitPref`, `Combinatorics.uncastUnitPref_castUnitPref`, `Combinatorics.unitPrefEquiv`, `Combinatorics.unitPrefEquiv_apply`, `Combinatorics.unitPrefEquiv_symm_apply`, `Combinatorics.isParkingSequence_constOne_iff`, `Combinatorics.parkingSeqOrderPerm_constOne_symm`, `Combinatorics.isParkingSequence_witness_fin3`, `Combinatorics.mem_parkingSequences_witness_fin3`, `Combinatorics.parkingSeqOutcome_witness_fin3`, `Combinatorics.parkingSeqOrderPerm_witness_fin3`, `Combinatorics.not_isParkingSequence_collision_fin3`, `Combinatorics.notMem_parkingSequences_collision_fin3`, `Combinatorics.parkingSeqOutcome_collision_fin3`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.ParkingSequence (Parking Sequences and Spatial Order Permutations). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.ParkingSequence (Parking Sequences and Spatial Order Permutations). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.ParkingSequence (Parking Sequences and Spatial Order Permutations). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.ParkingSequence (Parking Sequences and Spatial Order Permutations). (9 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


### Rectangular Parking Functions and Circular Pollak Enumeration

`PaperLib.Combinatorics.ParkingFunction.Rectangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/Rectangular.lean) · 26 public theorems · 8 definitions · 774 lines

This module develops the combinatorial theory of rectangular `(m, n)`-parking functions on `Fin m → Fin n` using zero-indexed slot preferences (`x i : Fin n` represents preferred slot `x i + 1 ∈ {1, …, n}` for car `i ∈ {1, …, m}`).

**Main declarations**

- `Combinatorics.IsRectParkingFunction`, `Combinatorics.isRectParkingFunction_def`, `Combinatorics.isRectParkingFunction_iff`, `Combinatorics.instDecidableIsRectParkingFunction`, `Combinatorics.isRectParkingFunction_iff_int_le`, `Combinatorics.isRectParkingFunction_iff_card_gt_le`, `Combinatorics.isRectParkingFunction_same_iff`: rectangular `(m, n)`-parking function predicate, integer and suffix-count reformulations, and specialization to `Combinatorics.IsParkingFunction` at `m = n`.
- `Combinatorics.isRectParkingFunction_zero`, `Combinatorics.le_of_isRectParkingFunction`, `Combinatorics.not_isRectParkingFunction_of_lt`, `Combinatorics.isRectParkingFunction_comp_equiv`, `Combinatorics.isRectParkingFunction_of_le`, `Combinatorics.isRectParkingFunction_comp_injective`, `Combinatorics.isRectParkingFunction_castLE`, `Combinatorics.isRectParkingFunction_postcomp_castLE`, `Combinatorics.isRectParkingFunction_iff_comp_sort_le`, `Combinatorics.isRectParkingFunction_iff_exists_perm_le`: structural properties, car-subset and slot-extension stability, and rearrangement characterizations.
- `Combinatorics.rectParkingFunctions`, `Combinatorics.rectParkingFunctions_def`, `Combinatorics.mem_rectParkingFunctions`, `Combinatorics.rectParkingFunctions_same`, `Combinatorics.rectParkingFunctions_eq_empty_of_lt`, `Combinatorics.isRectParkingFunction_fin2_fin3`, `Combinatorics.not_isRectParkingFunction_fin2_fin3`, `Combinatorics.mem_rectParkingFunctions_fin2_fin3`, `Combinatorics.notMem_rectParkingFunctions_fin2_fin3`: the finset of `(m, n)`-parking functions and concrete examples on `Fin 2 → Fin 3`.
- `Combinatorics.card_rectParkingFunctions_zero`, `Combinatorics.card_rectParkingFunctions_of_pos`, `Combinatorics.card_rectParkingFunctions`: exact enumeration `(rectParkingFunctions m n).card = (n - m + 1) * (n + 1) ^ (m - 1)` for `1 ≤ m ≤ n` and uniform formula for all `m ≤ n`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Rectangular (Rectangular Parking Functions and Circular Pollak Enumeration). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.Rectangular (Rectangular Parking Functions and Circular Pollak Enumeration). (11 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


### Sequential Linear-Probing Parking Outcomes

`PaperLib.Combinatorics.ParkingFunction.SequentialOutcome` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/SequentialOutcome.lean) · 35 public theorems · 4 definitions · 618 lines

Flags: 1 formalization caveat

This module formalizes the deterministic linear-probing sequential parking process for rectangular preference tuples `x : Fin m → Fin n` (`m` cars arriving sequentially on a one-way street with `n` parking spots, zero-indexed) and its prefix-threshold success criterion, proved under standard Lean axioms.

**Main declarations**

- **Sequential linear-probing step**: `Combinatorics.firstAvailableSpot`, `Combinatorics.firstAvailableSpot_def`, `Combinatorics.firstAvailableSpot_eq_some_iff`, `Combinatorics.firstAvailableSpot_eq_none_iff`, `Combinatorics.firstAvailableSpot_isSome_iff`, `Combinatorics.le_of_firstAvailableSpot_eq_some`, `Combinatorics.notMem_of_firstAvailableSpot_eq_some`, `Combinatorics.mem_of_firstAvailableSpot_eq_some_of_lt`, `Combinatorics.firstAvailableSpot_of_notMem`, `Combinatorics.firstAvailableSpot_empty`, `Combinatorics.firstAvailableSpot_univ`, `Combinatorics.exists_le_of_subset_of_firstAvailableSpot_eq_some`.
- **Classical sequential outcome and occupied-spot sets**: `Combinatorics.classicalOccupiedPrefix`, `Combinatorics.classicalOccupiedBefore`, `Combinatorics.classicalOccupiedBefore_def`, `Combinatorics.classicalOutcome`, `Combinatorics.classicalOutcome_def`, `Combinatorics.mem_classicalOccupiedBefore`, `Combinatorics.classicalOutcome_eq_firstAvailableSpot`, `Combinatorics.classicalOutcome_eq_some_iff`, `Combinatorics.classicalOutcome_eq_none_iff`, `Combinatorics.classicalOutcome_isSome_iff`, `Combinatorics.classicalOccupiedBefore_zero`, `Combinatorics.classicalOutcome_zero`, `Combinatorics.le_of_classicalOutcome_eq_some`, `Combinatorics.notMem_classicalOccupiedBefore_of_eq_some`, `Combinatorics.classicalOutcome_injective_of_eq_some`, `Combinatorics.card_classicalOccupiedBefore_le`, `Combinatorics.card_classicalOccupiedBefore_eq_of_isSome`, `Combinatorics.classicalOccupiedBefore_mono`, `Combinatorics.classicalOccupiedBefore_congr_lt`, `Combinatorics.classicalOutcome_congr_le`, `Combinatorics.classicalOccupiedBefore_castLE`, `Combinatorics.classicalOutcome_castLE`.
- **Prefix-threshold characterization of sequential parking success**: `Combinatorics.forall_classicalOutcome_isSome_iff`, `Combinatorics.forall_classicalOutcome_isSome_iff_isRectParkingFunction`, `Combinatorics.forall_classicalOutcome_isSome_iff_isParkingFunction`, `Combinatorics.exists_classicalOutcome_eq_some_of_isParkingFunction`, `Combinatorics.classicalOutcome_fin3_fin4_fail`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.SequentialOutcome (Sequential Linear-Probing Parking Outcomes). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.SequentialOutcome (Sequential Linear-Probing Parking Outcomes). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.SequentialOutcome (Sequential Linear-Probing Parking Outcomes). (5 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


### Generalized u-Parking Functions, Pitman–Stanley Enumeration, and Catalan's Triangle

`PaperLib.Combinatorics.ParkingFunction.UParking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/UParking.lean) · 32 public theorems · 10 definitions · 1,480 lines

Flags: 1 formalization caveat

This module develops the combinatorial enumeration theory of `1`-indexed generalized `u`-parking functions on `Fin n → ℕ`, where `x` is a `u`-parking function if `1 ≤ x i` for all `i : Fin n` and its nondecreasing rearrangement `x ∘ Tuple.sort x` satisfies `(x ∘ Tuple.sort x) i ≤ u i` for all `i : Fin n`.

**Main declarations**

- `Combinatorics.IsUParkingFunction`, `Combinatorics.isUParkingFunction_def`, `Combinatorics.isUParkingFunction_iff`, `Combinatorics.instDecidableIsUParkingFunction`, `Combinatorics.isUParkingFunction_comp_equiv`, `Combinatorics.isUParkingFunction_of_le`, `Combinatorics.isUParkingFunction_of_monotone_iff`: generalized `u`-parking function predicate, permutation invariance, monotonicity, and characterization on nondecreasing tuples.
- `Combinatorics.uParkingFunctions`, `Combinatorics.uParkingFunctions_def`, `Combinatorics.mem_uParkingFunctions`, `Combinatorics.nondecUParkingFunctions`, `Combinatorics.nondecUParkingFunctions_def`, `Combinatorics.mem_nondecUParkingFunctions`, `Combinatorics.isUParkingFunction_witness_fin2`, `Combinatorics.not_isUParkingFunction_witness_fin2`: the finsets of all and nondecreasing `u`-parking functions, together with nontrivial witnesses on `Fin 2`.
- `Combinatorics.uParkingStaircaseEquiv`, `Combinatorics.uParkingStaircaseEquiv_apply`, `Combinatorics.uParkingStaircaseEquiv_symm_apply`, `Combinatorics.card_uParkingFunctions_staircase`: canonical equivalence with classical `parkingFunctions n` at `u i = i.1 + 1`.
- `Combinatorics.uParkingDiff`, `Combinatorics.uParkingDiff_def`, `Combinatorics.uParkingDiff_zero`, `Combinatorics.uParkingDiff_succ`, `Combinatorics.sum_uParkingDiff_filter_le`: successive difference vector and telescoping reconstruction for monotone thresholds.
- `Combinatorics.card_uParkingFunctions_arithProg`: arithmetic-progression `u`-parking enumeration `a * (a + n * b) ^ (n - 1)`.
- `Combinatorics.card_uParkingFunctions_pitmanStanley`: Pitman–Stanley plateau enumeration for `Δ(u) = (a, b^{n-k-1}, c, 0^{k-1})`.
- `Combinatorics.truncatedStaircase`, `Combinatorics.truncatedStaircase_def`, `Combinatorics.truncatedStaircase_apply`, `Combinatorics.monotone_truncatedStaircase`, `Combinatorics.one_le_truncatedStaircase`, `Combinatorics.card_uParkingFunctions_truncatedStaircase`, `Combinatorics.card_nondecUParkingFunctions_truncatedStaircase_zero`, `Combinatorics.card_nondecUParkingFunctions_truncatedStaircase_one`, `Combinatorics.card_nondecUParkingFunctions_truncatedStaircase_self_succ`, `Combinatorics.card_nondecUParkingFunctions_truncatedStaircase_succ`, `Combinatorics.mul_card_nondecUParkingFunctions_truncatedStaircase`, `Combinatorics.card_nondecUParkingFunctions_truncatedStaircase`, `Combinatorics.card_nondecUParkingFunctions_staircase`: truncated staircases, Pitman–Stanley specialization, Bailey's Catalan-triangle recurrence and closed form, and specialization to `catalan n`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.UParking (Generalized u-Parking Functions, Pitman-Stanley Enumeration, and Catalan's Triangle). (15 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.UParking (Generalized u-Parking Functions, Pitman-Stanley Enumeration, and Catalan's Triangle). (15 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.UParking (Generalized u-Parking Functions, Pitman-Stanley Enumeration, and Catalan's Triangle). (2 declarations; Haiman 1994; Konheim & Weiss 1966; Benson, Chakrabarty & Tetali 2010)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Haiman 1994](https://doi.org/10.1023/a:1022450120589), *Conjectures on the Quotient Ring by Diagonal Invariants*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Benson, Chakrabarty & Tetali 2010](https://doi.org/10.1016/j.disc.2010.01.002), *G -parking functions, acyclic orientations and spanning trees*


### Sequential Parking Simulation and Unit Interval Parking Functions

`PaperLib.Combinatorics.ParkingFunction.UnitInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ParkingFunction/UnitInterval.lean) · 61 public theorems · 11 definitions · 1,113 lines

This module develops the sequential greedy parking simulation on `Fin n → Fin n` using zero-indexed slots (`0` through `n - 1`), the induced outcome permutation `Combinatorics.parkingOutcome`, car displacements and lucky cars, and the theory of unit interval parking functions.

**Main declarations**

- `Combinatorics.parkSpot?`, `Combinatorics.parkSpot?_def`, `Combinatorics.parkSpot?_isSome_iff`, `Combinatorics.parkSpot?_eq_none_iff`, `Combinatorics.parkSpot?_eq_some_iff`, `Combinatorics.parkSpot?_eq_some_iff_isLeast`: one-step greedy parking spot selection and its exact minimality specification.
- `Combinatorics.parkPrefix`, `Combinatorics.parkCar?`, `Combinatorics.parkPrefix_zero`, `Combinatorics.parkPrefix_succ`, `Combinatorics.parkCar?_def`, `Combinatorics.parkPrefix_isSome_mono`, `Combinatorics.parkPrefix_isSome_iff_forall`, `Combinatorics.mem_parkPrefix_iff`, `Combinatorics.card_parkPrefix_eq`, `Combinatorics.parkPrefix_isSome_iff_isParkingFunction`: prefix simulation state, per-car outcome option, and equivalence with `IsParkingFunction`.
- `Combinatorics.parkingOutcome`, `Combinatorics.parkCar?_eq_some_parkingOutcome`, `Combinatorics.le_parkingOutcome`, `Combinatorics.parkingOutcome_symm_lt_of_lt`, `Combinatorics.isLeast_parkingOutcome`, `Combinatorics.parkingOutcome_eq_iff`, `Combinatorics.parkingOutcome_eq_refl_of_le`, `Combinatorics.parkingOutcome_of_monotone`, `Combinatorics.parkingOutcome_apply_of_monotone`, `Combinatorics.parkingOutcome_zero`: induced parking outcome permutation, uniqueness characterization, and monotone/initial values.
- `Combinatorics.carDisplacement`, `Combinatorics.carDisplacement_def`, `Combinatorics.add_carDisplacement`, `Combinatorics.carDisplacement_eq_zero_iff`, `Combinatorics.carDisplacement_zero`, `Combinatorics.carDisplacement_of_monotone`, `Combinatorics.totalDisplacement`, `Combinatorics.totalDisplacement_def`, `Combinatorics.sum_coe_add_totalDisplacement_eq_choose_two`, `Combinatorics.totalDisplacement_eq_sum_sub`, `Combinatorics.totalDisplacement_le_choose_two`, `Combinatorics.IsLuckyCar`, `Combinatorics.isLuckyCar_def`, `Combinatorics.isLuckyCar_iff`, `Combinatorics.isLuckyCar_iff_parkingOutcome_eq`, `Combinatorics.isLuckyCar_zero`, `Combinatorics.instDecidableIsLuckyCar`: individual and total car displacements, conservation identity, and lucky cars.
- `Combinatorics.unitIntervalParkSpot?`, `Combinatorics.unitIntervalParkSpot?_def`, `Combinatorics.unitIntervalParkSpot?_eq_some_iff`, `Combinatorics.unitIntervalParkSpot?_eq_some_iff_parkSpot?_eq_some`, `Combinatorics.unitIntervalParkSpot?_eq_parkSpot?_iff`: one-step unit-interval parking rule and comparison with greedy parking.
- `Combinatorics.unitIntervalParkPrefix`, `Combinatorics.unitIntervalParkPrefix_zero`, `Combinatorics.unitIntervalParkPrefix_succ`, `Combinatorics.IsUnitIntervalParkingFunction`, `Combinatorics.isUnitIntervalParkingFunction_def`, `Combinatorics.isUnitIntervalParkingFunction_iff`, `Combinatorics.instDecidablePredIsUnitIntervalParkingFunction`, `Combinatorics.isUnitIntervalParkingFunction_iff_exists_carDisplacement_le_one`, `Combinatorics.IsUnitIntervalParkingFunction.isParkingFunction`, `Combinatorics.isUnitIntervalParkingFunction_iff_carDisplacement_le_one`, `Combinatorics.isUnitIntervalParkingFunction_iff_of_monotone`, `Combinatorics.isUnitIntervalParkingFunction_of_injective`, `Combinatorics.prefCount_le_two_of_isUnitIntervalParkingFunction`, `Combinatorics.card_filter_le_le_add_two_of_isUnitIntervalParkingFunction`, `Combinatorics.unitIntervalParkingFunctions`, `Combinatorics.unitIntervalParkingFunctions_def`, `Combinatorics.mem_unitIntervalParkingFunctions`, `Combinatorics.unitIntervalParkingFunctions_subset_parkingFunctions`: unit-interval simulation, displacement-at-most-one characterization, monotone and injective criteria, multiplicity/prefix bounds, and the finset of unit-interval parking functions.
- `Combinatorics.isUnitIntervalParkingFunction_witness_fin3`, `Combinatorics.isParkingFunction_nonUnitInterval_witness_fin3`, `Combinatorics.not_isUnitIntervalParkingFunction_witness_fin3`, `Combinatorics.carDisplacement_nonUnitInterval_witness_fin3`, `Combinatorics.isParkingFunction_allZeros_fin3`, `Combinatorics.two_lt_prefCount_allZeros_fin3`, `Combinatorics.not_isUnitIntervalParkingFunction_allZeros_fin3`: nontrivial positive and negative separating witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.UnitInterval (Sequential Parking Simulation and Unit Interval Parking Functions). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.UnitInterval (Sequential Parking Simulation and Unit Interval Parking Functions). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.UnitInterval (Sequential Parking Simulation and Unit Interval Parking Functions). (15 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in ParkingFunction.UnitInterval (Sequential Parking Simulation and Unit Interval Parking Functions). (7 declarations; Konheim & Weiss 1966; Diaconis & Hicks 2017; Chassaing & Marckert 2001)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Pitman 2006](https://doi.org/10.1007/b11601500), *Combinatorial Stochastic Processes*; [Konheim & Weiss 1966](https://doi.org/10.1137/0114101), *An Occupancy Discipline and Applications*; [Diaconis & Hicks 2017](https://doi.org/10.1016/j.aam.2017.05.004), *Probabilizing parking functions*; [Chassaing & Marckert 2001](https://doi.org/10.37236/1558), *Parking Functions, Empirical Processes, and the Width of Rooted Labeled Trees*


