# Matching Enumeration

Area `PaperLib.Combinatorics.MatchingEnumeration` of DeepMind's PaperLib: 15 modules, 455 public theorems, 85 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 60 | Edge-Indexed Matching Enumeration and the Upper Matching Conjecture |
| `Bregman` | 33 | Brégman–Minc Permanent and Bipartite Matching Bounds |
| `BregmanEquality` | 8 | Strict Log-Concavity of Brégman Weights and Brégman–Minc Equality |
| `CompleteMatching` | 55 | Perfect Matchings, Submatching Intersections, and Double-Factorial Ratios on Complete Graphs |
| `DegreeBound` | 22 | Total Matching Counts and the Square-Root Degree Bound |
| `DoubleCover` | 21 | Bipartite Double Covers, Gibson's Squaring Inequality, and the Kahn–Lovász Bound |
| `ForestBound` | 29 | Matching Enumeration on Paths, Cycles, and Forests |
| `HeilmannLieb` | 19 | Matching Polynomial Recurrences and the Heilmann–Lieb Real-Rootedness Theorem |
| `MatchingEnergy` | 33 | Matching Energy and the Matching Quasi-Order |
| `MultigraphHosoya` | 43 | Multigraph Matching Enumeration and the Hosoya Index |
| `MultigraphHosoyaWedge` | 7 | Multigraph Hosoya Index: Disjoint Unions, Components, and Pointed Wedges |
| `PermanentCapacity` | 37 | Gurvits Capacity, Egorychev–Falikman, and Fractional Brégman Bounds |
| `ReflectiveSymmetry` | 10 | Reflective Symmetry and $2$-Power Divisibility of Perfect Matchings |
| `RegularMatching` | 63 | Perfect Matching Bounds for Regular Balanced Bipartite Graphs |
| `RootBound` | 15 | The Heilmann–Lieb Matching Polynomial Root Bound |

### Edge-Indexed Matching Enumeration and the Upper Matching Conjecture

`PaperLib.Combinatorics.MatchingEnumeration.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/Basic.lean) · 60 public theorems · 9 definitions · 1,147 lines

Flags: states conjecture(s)

Edge-indexed matchings (`SimpleGraph.IsEdgeMatching`, `SimpleGraph.edgeMatchings`, `SimpleGraph.edgeMatchingCount`), perfect matching counts (`SimpleGraph.perfectMatchingCount`), degree elementary symmetric sums (`SimpleGraph.degreeElemSymm`), bipartite left-subset and injection decompositions, disjoint-union convolutions, complete bipartite matching counts, the canonical `Prop` statement of the Friedland–Krop–Markström Upper Matching Conjecture (`SimpleGraph.UpperMatchingConjectureAt`, `SimpleGraph.UpperMatchingConjecture`), and unconditional proofs for `ℓ ≤ 2` via the exact `2`-matching identity.

**Main declarations**

- `SimpleGraph.IsEdgeMatching`, `SimpleGraph.isEdgeMatching_iff_isKMatching`, `SimpleGraph.isEdgeMatching_iff_card`, `SimpleGraph.isEdgeMatching_iff_isMatchingSet`, `SimpleGraph.edgeMatchings`, `SimpleGraph.edgeMatchingCount`, `SimpleGraph.perfectMatchingCount`, `SimpleGraph.edgeMatchingCount_zero`, `SimpleGraph.edgeMatchingCount_one`, `SimpleGraph.two_mul_edgeMatchingCount_one`, `SimpleGraph.edgeMatchingCount_eq_zero_of_gt`, `SimpleGraph.edgeMatchingCount_mono`, `SimpleGraph.Iso.edgeMatchingCount_eq`.
- `SimpleGraph.degreeElemSymm`, `SimpleGraph.degreeElemSymm_map`, `SimpleGraph.degreeElemSymm_of_isRegularOfDegree`, `SimpleGraph.IsBipartiteWith.edgeMatchingCount_eq_sum_powersetCard`, `SimpleGraph.IsBipartiteWith.edgeMatchingsEquivInjections`, `SimpleGraph.IsBipartiteWith.edgeMatchingCount_le_degreeElemSymm`, `SimpleGraph.edgeMatchingCount_sum`, `SimpleGraph.edgeMatchingCount_sigmaGraph`.
- `SimpleGraph.edgeMatchingCount_completeBipartiteGraph`, `SimpleGraph.perfectMatchingCount_completeBipartiteGraph`, `SimpleGraph.disjointCompleteBipartite`, `SimpleGraph.isRegularOfDegree_disjointCompleteBipartite`, `SimpleGraph.edgeMatchingCount_disjointCompleteBipartite`, `SimpleGraph.perfectMatchingCount_disjointCompleteBipartite`, `SimpleGraph.UpperMatchingConjectureAt`, `SimpleGraph.UpperMatchingConjecture`, `SimpleGraph.upperMatchingConjecture_iff_forall_fintype`.
- `SimpleGraph.edgeMatchingCount_two`, `SimpleGraph.IsRegularOfDegree.edgeMatchingCount_eq_of_le_two`, `SimpleGraph.upperMatchingConjectureAt_zero`, `SimpleGraph.upperMatchingConjectureAt_one`, `SimpleGraph.upperMatchingConjectureAt_two`, `SimpleGraph.upperMatchingConjectureAt_of_le_two`.

**Literature-linked results**

- *conjecture, exact match* — Open object-level Friedland-Krop-Markstrom Upper Matching Conjecture parameterized by a regular graph, degree, and matching size. (1 declaration; Friedland, Krop & Markström 2008; Davies, Jenssen, Perkins & Roberts 2017)
- *conjecture, exact match* — Open Friedland-Krop-Markstrom Upper Matching Conjecture bounding matching counts of regular graphs by disjoint copies of complete bipartite graphs. (1 declaration; Friedland, Krop & Markström 2008; Davies, Jenssen, Perkins & Roberts 2017)

**Sources**: [Friedland, Krop & Markström 2008](https://doi.org/10.37236/834), *On the Number of Matchings in Regular Graphs*; [Davies, Jenssen, Perkins & Roberts 2017](https://doi.org/10.1112/jlms.12056), *Independent sets, matchings, and occupancy fractions*; [Hosoya 1971](https://doi.org/10.1246/bcsj.44.2332), *Topological Index. A Newly Proposed Quantity Characterizing the Topological Nature of Structural Isomers of Saturated Hydrocarbons*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Yu & Liu 2009](https://doi.org/10.1007/978-3-540-93952-8), *Graph Factors and Matching Extensions*


### Brégman–Minc Permanent and Bipartite Matching Bounds

`PaperLib.Combinatorics.MatchingEnumeration.Bregman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/Bregman.lean) · 33 public theorems · 7 definitions · 766 lines

Flags: 1 formalization caveat

This module proves the **Brégman–Minc theorem** via Radhakrishnan's multiplicative averaging argument, together with `[0, 1]`-bounded matrix permanent bounds, bipartite bijection and perfect matching bounds, general-base (`b > 1`) and natural-logarithm forms, and sharpness witnesses.

**Main declarations**

- `Real.bregmanWeight`: guarded Brégman weight `(d!)^{1/d}` for `d > 0` and `0` at `d = 0`, with `bregmanWeight_def`, `bregmanWeight_zero`, `bregmanWeight_of_pos`, `bregmanWeight_nonneg`, `bregmanWeight_pos`, `bregmanWeight_pos_iff`, `bregmanWeight_one`, `bregmanWeight_two`, `log_bregmanWeight_of_pos`, `logb_bregmanWeight_of_pos`.
- `Matrix.rowSupportCard`, `Matrix.colSupportCard`: nonzero entry counts per row and column.
- `Equiv.card_subtype_le_prod_bregmanWeight`: Radhakrishnan bijection bound for a relation.
- `Matrix.permanent_le_prod_bregmanWeight_rowSupportCard`, `Matrix.permanent_le_prod_bregmanWeight_colSupportCard`, `Matrix.map_permanent_le_prod_bregmanWeight_rowSupportCard`, `Matrix.map_permanent_le_prod_bregmanWeight_colSupportCard`, `Matrix.nat_permanent_le_prod_bregmanWeight_rowSupportCard`, `Matrix.int_permanent_le_prod_bregmanWeight_rowSupportCard`: Brégman–Minc permanent bounds.
- `SimpleGraph.card_bipartiteEquiv_le_prod_bregmanWeight`, `SimpleGraph.log_card_bipartiteEquiv_le_sum_log_factorial_div`, `SimpleGraph.logb_card_bipartiteEquiv_le_sum_logb_factorial_div`, `SimpleGraph.card_perfectMatching_le_prod_bregmanWeight`, `SimpleGraph.log_card_perfectMatching_le_sum_log_factorial_div`, `SimpleGraph.logb_card_perfectMatching_le_sum_logb_factorial_div`: bipartite matching bounds.
- `SimpleGraph.card_bipartiteEquiv_completeBipartiteGraph_eq_prod_bregmanWeight`, `SimpleGraph.exists_bipartite_card_bipartiteEquiv_lt_prod_bregmanWeight`: equality on `K_{d,d}` (`d ≥ 1`) and strict inequality on `P_4`.

**Sources**: [Radhakrishnan 1997](https://doi.org/10.1006/jcta.1996.2727), *An Entropy Proof of Bregman's Theorem*; [Schrijver 1978](https://doi.org/10.1016/0097-3165(78)90036-5), *A short proof of Minc's conjecture*; [Alon & Friedland 2008](https://doi.org/10.37236/888), *The Maximum Number of Perfect Matchings in Graphs with a Given Degree Sequence*; [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*


### Strict Log-Concavity of Brégman Weights and Brégman–Minc Equality

`PaperLib.Combinatorics.MatchingEnumeration.BregmanEquality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/BregmanEquality.lean) · 8 public theorems · 3 definitions · 1,172 lines

This module establishes the discrete strict log-concavity of the Brégman weight function `Real.bregmanWeight`, the balanced-degree optimality inequality for products of Brégman weights, and the complete characterization of equality in the Brégman–Minc theorem for finite relations and `{0, 1}`-matrices, together with the resulting block-size divisibility and permutation-equivalence uniqueness theorem for rectangular `{0, 1}`-matrices with positive permanent.

**Main declarations**

- `Real.bregmanWeight_strict_log_concave`: strict discrete log-concavity `bregmanWeight (m + t) * bregmanWeight (m - 1) < bregmanWeight (m + t - 1) * bregmanWeight m` for `m ≥ 2` and `t ≥ 1`.
- `Real.prod_bregmanWeight_le_balanced`, `Real.prod_bregmanWeight_eq_balanced_iff`: for a positive degree sequence with sum in `[k * n, (k + 1) * n]` (`k ≥ 1`), the product of Brégman weights is maximized uniquely when every degree lies in `{k, k + 1}`.
- `Equiv.card_subtype_eq_prod_bregmanWeight_iff`: a relation `R : α → β → Prop` admitting at least one valid bijection achieves equality in the Brégman–Minc bound if and only if `R` is rectangular (`R a₁ b₁ → R a₂ b₁ → R a₁ b₂ → R a₂ b₂`).
- `Matrix.nat_permanent_eq_prod_bregmanWeight_iff`, `Matrix.int_permanent_eq_prod_bregmanWeight_iff`: equality in the Brégman–Minc permanent bound for `{0, 1}`-matrices over `ℕ` and `ℤ` with positive permanent.
- `Matrix.dvd_card_filter_rowSupportCard_of_rectangular`: every block size `d` divides the number of rows of row-support cardinality `d` in a rectangular `{0, 1}`-matrix with positive permanent.
- `Matrix.exists_submatrix_eq_of_rectangular_of_rowSupportCard_eq`: two rectangular `{0, 1}`- matrices with positive permanent and identical row-support-cardinality distributions are permutation equivalent (`M₂ = M₁.submatrix e₁ e₂`).

**Sources**: [Radhakrishnan 1997](https://doi.org/10.1006/jcta.1996.2727), *An Entropy Proof of Bregman's Theorem*; [Schrijver 1978](https://doi.org/10.1016/0097-3165(78)90036-5), *A short proof of Minc's conjecture*; [Alon & Friedland 2008](https://doi.org/10.37236/888), *The Maximum Number of Perfect Matchings in Graphs with a Given Degree Sequence*; [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*


### Perfect Matchings, Submatching Intersections, and Double-Factorial Ratios on Complete Graphs

`PaperLib.Combinatorics.MatchingEnumeration.CompleteMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/CompleteMatching.lean) · 55 public theorems · 3 definitions · 1,226 lines

This module develops exact enumeration, intersection-moment, Bonferroni inclusion-exclusion, and double-factorial / Wallis central-binomial asymptotic ratio estimates for perfect matchings on complete graphs `⊤ : SimpleGraph V`.

**Main declarations**

- `SimpleGraph.IsEdgeMatching.mono_subset`, `SimpleGraph.IsEdgeMatching.biUnion_eq_univ`, `SimpleGraph.perfectMatchingEdgeFinset`, `SimpleGraph.perfectMatchingEdgeFinset_def`, `SimpleGraph.mem_perfectMatchingEdgeFinset_mk_iff`, `SimpleGraph.isEdgeMatching_perfectMatchingEdgeFinset`, `SimpleGraph.existsUnique_partner_of_edgeMatchings_top`, `SimpleGraph.perfectMatchingEquivEdgeMatchings`, `SimpleGraph.perfectMatchingEquivEdgeMatchings_apply_coe`, `SimpleGraph.mem_perfectMatchingEquivEdgeMatchings_mk_iff`, `SimpleGraph.perfectMatchingEquivEdgeMatchings_symm_val_eq_iff`: bundled equivalence between `TauCeti.PerfectMatching V` and `{M : Finset (Sym2 V) // M ∈ (⊤ : SimpleGraph V).edgeMatchings m}` when `Fintype.card V = 2 * m`.
- `SimpleGraph.card_edgeMatchings_top_of_card_eq`, `SimpleGraph.edgeMatchingCount_top_of_card_eq`, `SimpleGraph.perfectMatchingCount_top_of_even`, `SimpleGraph.perfectMatchingCount_top_eq_ite`, `SimpleGraph.card_edgeMatchings_top_fin`, `SimpleGraph.edgeMatchingCount_top_fin`, `SimpleGraph.perfectMatchingCount_top_fin`: exact `(2 * m - 1)‼` and parity formulas.
- `SimpleGraph.edgeMatchingExtensionEquiv`, `SimpleGraph.card_filter_subset_edgeMatchings_top`, `SimpleGraph.card_filter_subset_edgeMatchings_top_of_subset`: bijection and exact count `(2 * m - 2 * k - 1)‼` of perfect matchings extending a fixed `k`-edge matching `M₀`.
- `SimpleGraph.sum_choose_inter_edgeMatchings_top`, `SimpleGraph.sum_descFactorial_inter_edgeMatchings_top`, `SimpleGraph.card_filter_card_inter_eq_eq_alternating`, `SimpleGraph.card_filter_card_inter_eq_le_bonferroni`, `SimpleGraph.bonferroni_le_card_filter_card_inter_eq`, `SimpleGraph.card_filter_card_inter_eq_div_le_bonferroni`, `SimpleGraph.bonferroni_div_le_card_filter_card_inter_eq`, `SimpleGraph.card_filter_card_inter_eq_real_le`, `SimpleGraph.card_filter_card_inter_eq_le`, `SimpleGraph.card_filter_card_inter_eq_div_le`: intersection moments, inclusion-exclusion, and Bonferroni bounds for `#(M₁ ∩ M)`.
- `Nat.two_mul_factorial_eq_doubleFactorial_mul`, `Nat.two_mul_choose_mul_factorial`, `Nat.two_mul_choose_div_two_pow_eq`, `Nat.choose_mul_doubleFactorial_div_eq`, `Nat.descFactorial_mul_doubleFactorial_div_eq`, `Nat.strictAnti_two_mul_choose_div_two_pow`, `Nat.one_le_two_mul_choose_div_two_pow_ratio`, `Nat.inv_two_pow_mul_factorial_le_choose_mul_doubleFactorial_div`, `Nat.two_mul_choose_div_two_pow_ratio_lt_sqrt`, `Nat.sqrt_lt_two_mul_choose_div_two_pow_ratio`, `Nat.inv_two_mul_choose_div_two_pow_lt_sqrt`, `Nat.two_mul_choose_div_two_pow_ratio_lt_sqrt_pi`, `Nat.choose_mul_doubleFactorial_div_lt_sqrt_pi`, `Nat.choose_mul_doubleFactorial_div_lt_sqrt`, `Nat.two_mul_choose_div_two_pow_ratio_lt_one_add_half_div`, `Nat.two_mul_choose_div_two_pow_ratio_lt_one_add_div`, `Nat.two_mul_choose_div_two_pow_ratio_lt_one_add_of_two_mul_le`: double-factorial / central-binomial identities and Wallis ratio estimates.
- `SimpleGraph.sum_choose_inter_edgeMatchings_top_div_eq`, `SimpleGraph.sum_descFactorial_inter_edgeMatchings_top_div_eq`, `SimpleGraph.inv_two_pow_le_sum_descFactorial_inter_edgeMatchings_top_div`, `SimpleGraph.sum_descFactorial_inter_edgeMatchings_top_div_lt`, `SimpleGraph.card_filter_card_inter_eq_div_lt_sqrt_pi`, `SimpleGraph.card_filter_card_inter_eq_div_lt_sqrt`, `SimpleGraph.perfectMatchingCount_top_fin_four`, `SimpleGraph.perfectMatchingCount_top_fin_three`, `SimpleGraph.completeMatching_fin_four_inter_witnesses`, `SimpleGraph.doubleFactorial_ratio_witness_three_one`: normalized matching intersection bounds and concrete witnesses on `K_4`, `K_3`, and `m = 3`.

**Sources**: [Hosoya 1971](https://doi.org/10.1246/bcsj.44.2332), *Topological Index. A Newly Proposed Quantity Characterizing the Topological Nature of Structural Isomers of Saturated Hydrocarbons*; [Farrell 1979](https://doi.org/10.1016/0095-8956(79)90070-4), *An introduction to matching polynomials*; [Godsil & Gutman 1981](https://doi.org/10.1002/jgt.3190050203), *On the theory of the matching polynomial*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*


### Total Matching Counts and the Square-Root Degree Bound

`PaperLib.Combinatorics.MatchingEnumeration.DegreeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/DegreeBound.lean) · 22 public theorems · 10 definitions · 1,456 lines

Sum, component, and edge/vertex-deletion recurrences for `SimpleGraph.hosoyaIndex` (total matching counts `M(G) = #G.matchingFinsets`), the square-root degree potential (`SimpleGraph.matchingPotential`), the scalar edge-branching inequality (`SimpleGraph.two_rpow_neg_matchingBranchAlpha_add_le_one`), and the sharp upper bound `M(G) ≤ 2 ^ ((1 / 2) * ∑ z, √(G.degree z))` (`SimpleGraph.hosoyaIndex_le_two_rpow_matchingPotential`, `SimpleGraph.logb_two_hosoyaIndex_le_matchingPotential`), together with exact sharpness on `1`-regular graphs (including `K_2`) and strictness on `C_3`.

**Main declarations**

- `SimpleGraph.hosoyaIndex_eq_sum_edgeMatchingCount`, `SimpleGraph.hosoyaIndex_bot`, `SimpleGraph.hosoyaIndex_mono`, `SimpleGraph.hosoyaIndex_sum`, `SimpleGraph.hosoyaIndex_eq_prod_connectedComponent`, `SimpleGraph.hosoyaIndex_eq_deleteEdges_add_induce`, `SimpleGraph.hosoyaIndex_eq_induce_add_sum_neighbors`
- `SimpleGraph.matchingPotential`, `SimpleGraph.matchingBranchAlpha`, `SimpleGraph.matchingBranchBeta`, `SimpleGraph.two_rpow_neg_matchingBranchAlpha_add_le_one`
- `SimpleGraph.hosoyaIndex_le_two_rpow_matchingPotential`, `SimpleGraph.logb_two_hosoyaIndex_le_matchingPotential`
- `SimpleGraph.matchingPotential_top_fin_two`, `SimpleGraph.hosoyaIndex_eq_two_rpow_matchingPotential_of_isRegularOfDegree_one`, `SimpleGraph.hosoyaIndex_cycleGraph_three`, `SimpleGraph.hosoyaIndex_lt_two_rpow_matchingPotential_cycleGraph_three`

**Sources**: [Hosoya 1971](https://doi.org/10.1246/bcsj.44.2332), *Topological Index. A Newly Proposed Quantity Characterizing the Topological Nature of Structural Isomers of Saturated Hydrocarbons*; [Wagner & Gutman 2010](https://doi.org/10.1007/s10440-010-9575-5), *Maxima and Minima of the Hosoya Index and the Merrifield-Simmons Index*; [Alon & Friedland 2008](https://doi.org/10.37236/888), *The Maximum Number of Perfect Matchings in Graphs with a Given Degree Sequence*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*


### Bipartite Double Covers, Gibson's Squaring Inequality, and the Kahn–Lovász Bound

`PaperLib.Combinatorics.MatchingEnumeration.DoubleCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/DoubleCover.lean) · 21 public theorems · 8 definitions · 1,331 lines

This module establishes the bipartition and degree structure of `SimpleGraph.bipartiteDoubleCover`, proves the **Gibson / Alon–Friedland bipartite double-cover matching squaring inequality** `m_ℓ(G)^2 ≤ m_{2ℓ}(G × K_2)` and its perfect-matching specialization `Φ(G)^2 ≤ Φ(G × K_2)`, and deduces the **Alon–Friedland / Kahn–Lovász general perfect-matching bound** `Φ(G) ≤ ∏ v, (d_G(v)!)^{1/(2 d_G(v))}` together with the unconditional `ℓ = |V| / 2` case of the Friedland–Krop–Markström Upper Matching Conjecture.

**Main declarations**

- `SimpleGraph.Iso.bipartiteDoubleCover`: induced isomorphism on bipartite double covers.
- `SimpleGraph.isBipartiteWith_bipartiteDoubleCover_map`, `SimpleGraph.bipartiteDoubleCover_map_inl_union_map_inr`, `SimpleGraph.degree_bipartiteDoubleCover_inl`, `SimpleGraph.degree_bipartiteDoubleCover_inr`, `SimpleGraph.degreeElemSymm_bipartiteDoubleCover_inl`, `SimpleGraph.degreeElemSymm_bipartiteDoubleCover_inr`, `SimpleGraph.isRegularOfDegree_bipartiteDoubleCover_iff`, `SimpleGraph.minDegree_bipartiteDoubleCover`, `SimpleGraph.hasNoIsolatedVertices_bipartiteDoubleCover_iff`: bipartition and degree structure.
- `SimpleGraph.sum_antidiagonal_edgeMatchingCount_le_bipartiteDoubleCover`, `SimpleGraph.edgeMatchingCount_sq_le_bipartiteDoubleCover`, `SimpleGraph.perfectMatchingCount_sq_le_bipartiteDoubleCover`: matching convolution and squaring.
- `SimpleGraph.perfectMatchingCount_sq_le_prod_bregmanWeight`, `SimpleGraph.perfectMatchingCount_le_prod_sqrt_bregmanWeight`, `SimpleGraph.logb_perfectMatchingCount_le_half_sum_logb_factorial_div`, `SimpleGraph.upperMatchingConjectureAt_half_card`: Kahn–Lovász bound and UMC at `ℓ = |V| / 2`.
- `SimpleGraph.edgeMatchingCount_sq_eq_bipartiteDoubleCover_cycleGraph_three`, `SimpleGraph.perfectMatchingCount_sq_lt_bipartiteDoubleCover_cycleGraph_three`, `SimpleGraph.perfectMatchingCount_top_fin_four_lt_prod_sqrt_bregmanWeight`: witnesses on `C_3`, `K_4`.

**Sources**: [Alon & Friedland 2008](https://doi.org/10.37236/888), *The Maximum Number of Perfect Matchings in Graphs with a Given Degree Sequence*; [Radhakrishnan 1997](https://doi.org/10.1006/jcta.1996.2727), *An Entropy Proof of Bregman's Theorem*; [Schrijver 1978](https://doi.org/10.1016/0097-3165(78)90036-5), *A short proof of Minc's conjecture*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*


### Matching Enumeration on Paths, Cycles, and Forests

`PaperLib.Combinatorics.MatchingEnumeration.ForestBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/ForestBound.lean) · 29 public theorems · 7 definitions · 680 lines

Isolated-vertex and pendant-edge deletion recurrences for `SimpleGraph.edgeMatchingCount`, exact recurrences and closed-form binomial formulas for path graphs `SimpleGraph.pathGraph` and cycle graphs `SimpleGraph.cycleGraph`, injective homomorphism monotonicity and strictness characterizations for `SimpleGraph.MatchingLe` and `SimpleGraph.MatchingLt`, Gutman's theorem bounding every finite forest (acyclic simple graph) coefficientwise by the path graph on the same number of vertices (with immediate corollaries for `SimpleGraph.matchingEnergy` and `SimpleGraph.hosoyaIndex`), and concrete witnesses on the claw `K_{1,3}` and `SimpleGraph.pawGraph`.

**Main declarations**

- **Isolated-vertex and pendant-edge recurrences**: `SimpleGraph.edgeMatchingCount_induce_erase_of_degree_eq_zero`, `SimpleGraph.edgeMatchingCount_eq_induce_erase_add_of_degree_eq_one`.
- **Path and cycle matching enumeration**: `SimpleGraph.edgeMatchingCount_pathGraph_zero_verts`, `SimpleGraph.edgeMatchingCount_pathGraph_one_vert`, `SimpleGraph.edgeMatchingCount_pathGraph_two_verts`, `SimpleGraph.edgeMatchingCount_pathGraph_rec`, `SimpleGraph.edgeMatchingCount_pathGraph`, `SimpleGraph.edgeMatchingCount_cycleGraph_eq_pathGraph`, `SimpleGraph.edgeMatchingCount_cycleGraph_rec`, `SimpleGraph.edgeMatchingCount_cycleGraph`.
- **Path and cycle matching quasi-order monotonicity**: `SimpleGraph.pathGraph_matchingLe_of_le`, `SimpleGraph.pathGraph_matchingLt_of_lt`, `SimpleGraph.pathGraph_sum_matchingLe`, `SimpleGraph.pathGraph_matchingLt_cycleGraph`.
- **Injective homomorphism monotonicity and strictness characterization**: `SimpleGraph.edgeMatchingCount_le_of_injective_hom`, `SimpleGraph.matchingLe_of_injective_hom`, `SimpleGraph.matchingLt_of_injective_hom_of_card_edgeFinset_lt`, `SimpleGraph.edgeMatchingCount_lt_iff_exists_not_isEdgeMatching`.
- **Gutman's forest-by-path extremality theorem**: `SimpleGraph.IsAcyclic.exists_degree_eq_one_of_adj`, `SimpleGraph.IsAcyclic.edgeMatchingCount_le_pathGraph`, `SimpleGraph.IsAcyclic.matchingLe_pathGraph`, `SimpleGraph.IsAcyclic.matchingEnergy_le_pathGraph`, `SimpleGraph.IsAcyclic.hosoyaIndex_le_pathGraph`.
- **Concrete witnesses**: `SimpleGraph.edgeMatchingCount_pathGraph_four_two`, `SimpleGraph.matchingLt_completeBipartiteGraph_one_three_pathGraph_four`, `SimpleGraph.pathGraph_four_lt_pawGraph`, `SimpleGraph.pawGraph_connected`, `SimpleGraph.not_isAcyclic_pawGraph`, `SimpleGraph.edgeMatchingCount_pawGraph_two`.

**Sources**: [Hosoya 1971](https://doi.org/10.1246/bcsj.44.2332), *Topological Index. A Newly Proposed Quantity Characterizing the Topological Nature of Structural Isomers of Saturated Hydrocarbons*; [Wagner & Gutman 2010](https://doi.org/10.1007/s10440-010-9575-5), *Maxima and Minima of the Hosoya Index and the Merrifield-Simmons Index*; [Farrell 1979](https://doi.org/10.1016/0095-8956(79)90070-4), *An introduction to matching polynomials*; [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*


### Matching Polynomial Recurrences and the Heilmann–Lieb Real-Rootedness Theorem

`PaperLib.Combinatorics.MatchingEnumeration.HeilmannLieb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/HeilmannLieb.lean) · 19 public theorems · 1 definitions · 765 lines

Deletion recurrences for `SimpleGraph.edgeMatchingCount` and `SimpleGraph.matchingPoly`, the edge-matching expansion, degree, monicity, and isomorphism invariance of `SimpleGraph.matchingPoly`, the Heilmann–Lieb real-rootedness theorem (proved via the upper half-plane inductive ratio invariant), the squared even-polynomial factorization identity over the roots of `matchingPoly`, and concrete nontrivial witnesses on `⊥, ⊤ : SimpleGraph (Fin 2)`.

**Main declarations**

- `SimpleGraph.edgeMatchingCount_eq_deleteEdges_add_induce`, `SimpleGraph.edgeMatchingCount_eq_induce_add_sum_neighbors`: edge-deletion and vertex-deletion recurrences for `SimpleGraph.edgeMatchingCount`.
- `SimpleGraph.matchingPoly_eq_sum_edgeMatchingCount`, `SimpleGraph.natDegree_matchingPoly`, `SimpleGraph.monic_matchingPoly`, `SimpleGraph.Iso.matchingPoly_eq`: edge-matching expansion, degree, monicity, and isomorphism invariance of `SimpleGraph.matchingPoly`.
- `SimpleGraph.matchingPoly_eq_deleteEdges_sub_induce`, `SimpleGraph.matchingPoly_eq_X_mul_induce_sub_sum_neighbors`: edge-deletion and vertex-deletion recurrences for `SimpleGraph.matchingPoly`.
- `SimpleGraph.im_aeval_matchingPoly_div_induce_pos`, `SimpleGraph.aeval_matchingPoly_ne_zero_of_im_pos`, `SimpleGraph.aeval_matchingPoly_ne_zero_of_im_ne_zero`, `SimpleGraph.splits_matchingPoly`, `SimpleGraph.card_roots_matchingPoly`: Heilmann–Lieb real-rootedness theorem and its corollaries.
- `SimpleGraph.sq_sum_edgeMatchingCount_eq_prod_roots`: squared even-polynomial factorization identity `(∑ m_t(G) x^{2t})^2 = ∏ (1 + μ^2 x^2)`.
- `SimpleGraph.matchingPoly_bot_fin_two`, `SimpleGraph.matchingPoly_top_fin_two`, `SimpleGraph.roots_bot_fin_two`, `SimpleGraph.roots_top_fin_two`, `SimpleGraph.aeval_I_matchingPoly_top_fin_two`: concrete nontrivial witnesses on `Fin 2`.

**Sources**: [Heilmann & Lieb 1972](https://doi.org/10.1007/bf01645620), *Theory of monomer-dimer systems*; [Farrell 1979](https://doi.org/10.1016/0095-8956(79)90070-4), *An introduction to matching polynomials*; [Godsil & Gutman 1981](https://doi.org/10.1002/jgt.3190050203), *On the theory of the matching polynomial*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Bannai, Bannai, Ito & Tanaka 2021](https://doi.org/10.1515/9783110630251), *Algebraic Combinatorics*


### Matching Energy and the Matching Quasi-Order

`PaperLib.Combinatorics.MatchingEnumeration.MatchingEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/MatchingEnergy.lean) · 33 public theorems · 3 definitions · 401 lines

This module defines the **matching energy** $$ME(G) = \frac{2}{\pi} \int_0^\infty \frac{1}{x^2} \log\Bigl(\sum_{t=0}^{\lfloor |V|/2 \rfloor} m_t(G) x^{2t}\Bigr)\,dx$$ of a finite simple graph `G` (`SimpleGraph.matchingEnergy`), proves its Coulson integral integrability (`SimpleGraph.integrableOn_matchingEnergy`) and equivalence with the sum of absolute values of the roots of the matching polynomial (`SimpleGraph.matchingEnergy_eq_sum_abs_roots`), and develops the coefficientwise **matching quasi-order** (`SimpleGraph.MatchingLe`, `SimpleGraph.MatchingLt`) together with monotonicity and strict monotonicity into `SimpleGraph.matchingEnergy` and `SimpleGraph.hosoyaIndex`.

**Main declarations**

- `SimpleGraph.matchingEnergy`, `SimpleGraph.matchingEnergy_def`, `SimpleGraph.integrableOn_matchingEnergy`, `SimpleGraph.matchingEnergy_eq_sum_abs_roots`, `SimpleGraph.matchingEnergy_nonneg`, `SimpleGraph.matchingEnergy_bot`, `SimpleGraph.Iso.matchingEnergy_eq`: Coulson integral definition, integrability, root-sum identity, nonnegativity, edgeless vanishing, and isomorphism invariance of matching energy.
- `SimpleGraph.MatchingLe`, `SimpleGraph.matchingLe_def`, `SimpleGraph.matchingLe_iff`, `SimpleGraph.matchingLe_iff_forall_le_half`, `SimpleGraph.MatchingLt`, `SimpleGraph.matchingLt_def`, `SimpleGraph.matchingLt_iff`: coefficientwise matching quasi-order and strict matching quasi-order.
- `SimpleGraph.MatchingLe.refl`, `SimpleGraph.MatchingLe.trans`, `SimpleGraph.MatchingLe.trans_matchingLt`, `SimpleGraph.MatchingLt.trans_matchingLe`, `SimpleGraph.MatchingLt.trans`, `SimpleGraph.Iso.matchingLe`, `SimpleGraph.MatchingLe.of_le`, `SimpleGraph.matchingLt_of_lt`, `SimpleGraph.matchingLt_deleteEdges_singleton`: preorder structure, isomorphism invariance, and subgraph/edge-deletion monotonicity.
- `SimpleGraph.MatchingLe.matchingEnergy_le`, `SimpleGraph.MatchingLt.matchingEnergy_lt`, `SimpleGraph.MatchingLe.hosoyaIndex_le`, `SimpleGraph.MatchingLt.hosoyaIndex_lt`, `SimpleGraph.matchingEnergy_lt_of_lt`, `SimpleGraph.matchingEnergy_deleteEdges_singleton_lt`, `SimpleGraph.hosoyaIndex_lt_of_lt`, `SimpleGraph.hosoyaIndex_deleteEdges_singleton_lt`: monotonicity and strict monotonicity of `matchingEnergy` and `hosoyaIndex`.
- `SimpleGraph.matchingEnergy_bot_fin_two`, `SimpleGraph.matchingEnergy_top_fin_two`, `SimpleGraph.matchingLt_bot_top_fin_two`, `SimpleGraph.matchingEnergy_bot_lt_top_fin_two`, `SimpleGraph.not_matchingLe_top_bot_fin_two`: concrete nontrivial witnesses on `Fin 2`.

**Sources**: [Gutman & Wagner 2012](https://doi.org/10.1016/j.dam.2012.06.001), *The matching energy of a graph*; [Heilmann & Lieb 1972](https://doi.org/10.1007/bf01645620), *Theory of monomer-dimer systems*; [Godsil & Gutman 1981](https://doi.org/10.1002/jgt.3190050203), *On the theory of the matching polynomial*; [Li, Shi & Gutman 2012](https://doi.org/10.1007/978-1-4614-4220-2), *Graph Energy*; [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*


### Multigraph Matching Enumeration and the Hosoya Index

`PaperLib.Combinatorics.MatchingEnumeration.MultigraphHosoya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/MultigraphHosoya.lean) · 43 public theorems · 6 definitions · 1,073 lines

This module develops matching enumeration and the topological Hosoya index `Z(G)` directly on Mathlib's multigraph carrier `Graph α β`, where self-loops and parallel edges retain distinct edge identities (`Graph.IsMatching`).

**Main declarations**

- `Graph.matchingSet`, `Graph.edgeMatchingSet`, `Graph.satMatchingSet`: the sets of all matchings, `k`-edge matchings, and `v`-saturating matchings of `G : Graph α β`.
- `Graph.hosoyaIndex`, `Graph.edgeMatchingCount`, `Graph.satHosoyaIndex`: the Hosoya index `Z(G)`, the `k`-matching count `p(G, k)`, and the vertex-saturated matching count `Z_{\mathrm{sat}}(G, v)` defined via `Set.ncard`.
- `Graph.one_le_hosoyaIndex`, `Graph.hosoyaIndex_eq_sum_edgeMatchingCount`, `Graph.hosoyaIndex_noEdge`, `Graph.hosoyaIndex_bot`, `Graph.hosoyaIndex_bouquet`, `Graph.hosoyaIndex_banana`, `Graph.hosoyaIndex_mono`, `Graph.Iso.hosoyaIndex_eq`, `Graph.Iso.edgeMatchingCount_eq`, `Graph.Iso.satHosoyaIndex_eq`: positivity, size-graded expansion, elementary graph evaluations, subgraph monotonicity, and isomorphism invariance.
- `Graph.ofSimpleGraph_edgeMatchingCount`, `Graph.ofSimpleGraph_hosoyaIndex`: identification with `SimpleGraph.edgeMatchingCount` and `SimpleGraph.hosoyaIndex` on finite simple graphs.
- `Graph.hosoyaIndex_deleteEdges_singleton`, `Graph.hosoyaIndex_deleteEdges_singleton_of_loopless`, `Graph.hosoyaIndex_deleteEdges_singleton_of_isLoopAt`, `Graph.hosoyaIndex_deleteEdges_linkBundle`: deletion recurrences for single non-loop edges, self-loops, and parallel link bundles `G.linkEdgeSet u v`.
- `Graph.hosoyaIndex_eq_deleteVerts_add_satHosoyaIndex`, `Graph.satHosoyaIndex_eq_sum_incidenceSet`, `Graph.hosoyaIndex_eq_deleteVerts_add_sum_neighbors`: vertex-saturation splitting and multiplicity-weighted neighbor summation.

**Sources**: [Hosoya 1971](https://doi.org/10.1246/bcsj.44.2332), *Topological Index. A Newly Proposed Quantity Characterizing the Topological Nature of Structural Isomers of Saturated Hydrocarbons*; [Wagner & Gutman 2010](https://doi.org/10.1007/s10440-010-9575-5), *Maxima and Minima of the Hosoya Index and the Merrifield-Simmons Index*; [Farrell 1979](https://doi.org/10.1016/0095-8956(79)90070-4), *An introduction to matching polynomials*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*


### Multigraph Hosoya Index: Disjoint Unions, Components, and Pointed Wedges

`PaperLib.Combinatorics.MatchingEnumeration.MultigraphHosoyaWedge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/MultigraphHosoyaWedge.lean) · 7 public theorems · 1 definitions · 556 lines

This module extends `PaperLib.Combinatorics.MatchingEnumeration.MultigraphHosoya` with multiplicativity of the Hosoya index `Z(G)` across vertex-disjoint compatible unions, connected component factorization, pointed wedge-sum amalgamation formulas at a cut vertex `v₀`, and hypothesis sharpness counterexamples.

**Main declarations**

- `Graph.Compatible.hosoyaIndex_union_of_disjoint`: `Z(G ∪ H) = Z(G) · Z(H)` when `V(G) ∩ V(H) = ∅`.
- `Graph.hosoyaIndex_eq_prod_connectedComponent`: `Z(G) = ∏ C : G.ConnectedComponent, Z(C.1)`.
- `Graph.Compatible.deleteVerts_singleton_union_of_inter_subset_singleton`: `Z((G ∪ H) - {v₀}) = Z(G - {v₀}) · Z(H - {v₀})` when `V(G) ∩ V(H) ⊆ {v₀}`.
- `Graph.Compatible.satHosoyaIndex_union_of_inter_subset_singleton`: `Z_{\mathrm{sat}}(G ∪ H, v₀) =` `Z_{\mathrm{sat}}(G, v₀) Z(H - {v₀}) + Z(G - {v₀}) Z_{\mathrm{sat}}(H, v₀)`.
- `Graph.Compatible.hosoyaIndex_union_of_inter_subset_singleton`: `Z(G ∪ H) = Z(G) · Z(H - {v₀}) + Z(G - {v₀}) · Z_{\mathrm{sat}}(H, v₀)`.
- `Graph.hosoyaIndex_bouquet_singleton_ne_delete_add`, `Graph.hosoyaIndex_banana_two_ne_unweighted`: sharpness counterexamples showing the necessity of the non-loop and edge-multiplicity hypotheses in the deletion and neighbor-sum recurrences.

**Sources**: [Hosoya 1971](https://doi.org/10.1246/bcsj.44.2332), *Topological Index. A Newly Proposed Quantity Characterizing the Topological Nature of Structural Isomers of Saturated Hydrocarbons*; [Wagner & Gutman 2010](https://doi.org/10.1007/s10440-010-9575-5), *Maxima and Minima of the Hosoya Index and the Merrifield-Simmons Index*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Wagner & Wang 2018](https://doi.org/10.1201/9780429450532), *Introduction to Chemical Graph Theory*


### Gurvits Capacity, Egorychev–Falikman, and Fractional Brégman Bounds

`PaperLib.Combinatorics.MatchingEnumeration.PermanentCapacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/PermanentCapacity.lean) · 37 public theorems · 7 definitions · 1,477 lines

Flags: 2 formalization caveats

This module develops **Gurvits's capacity method** for real-stable multivariate polynomials, proving the **Gurvits permanent lower bound**, the **Egorychev–Falikman / van der Waerden theorem** for doubly stochastic matrices (following Laurent–Schrijver), and **Samorodnitsky's fractional Brégman–Minc upper bound** for row-stochastic matrices with bounded entries.

**Main declarations**

- `Matrix.capacity`: Gurvits matrix capacity, with `capacity_def`, `capacity_nonneg`, `capacity_le`, `capacity_le_prod_rowSum`, `capacity_diagonal_mul_mul_diagonal`, `capacity_submatrix_equiv`, `capacity_eq_one_of_mem_doublyStochastic`, and `capacity_eq_exp_neg_sum_of_mem_doublyStochastic`.
- `Polynomial.derivative_eq_zero_or_eval_ne_zero_of_im_pos`: univariate Gauss–Lucas theorem for the open upper half-plane.
- `MvPolynomial.IsRealStable`: real-stability predicate on real multivariate polynomials, with `isRealStable_def`, `isRealStable_iff`, `isRealStable_zero`, `isRealStable_C`, `isRealStable_X`, `IsRealStable.mul`, `isRealStable_prod`, `isRealStable_linear_of_nonneg`, `IsRealStable.evalLastZero`, `IsRealStable.pderiv_last`, and `IsRealStable.pderivLastEvalZero`.
- `MvPolynomial.polyCapacity`, `MvPolynomial.polyCapacity_pderivLastEvalZero_ge`: polynomial capacity and Gurvits's one-variable inductive capacity bound.
- `Matrix.permanent_ge_factorial_div_pow_mul_capacity`: Gurvits's permanent lower bound for nonnegative square matrices.
- `Matrix.permanent_ge_factorial_div_pow_of_mem_doublyStochastic`: the Egorychev–Falikman / van der Waerden theorem for doubly stochastic matrices.
- `Matrix.permanent_le_prod_bregmanWeight_div_of_rowSum_eq_one`: Samorodnitsky's fractional Brégman–Minc upper bound.
- Concrete `Fin 2` equality, strict-inequality, and real-stability witnesses: `Matrix.permanent_uniformDoublyStochastic_fin_two`, `Matrix.factorial_div_pow_lt_permanent_one_fin_two`, `MvPolynomial.isRealStable_X_add_X_fin_two`, `MvPolynomial.not_isRealStable_X_sq_add_one_fin_two`.

**Sources**: [Gurvits 2006](https://doi.org/10.1145/1132516.1132578), *Hyperbolic polynomials approach to Van der Waerden/Schrijver-Valiant like conjectures*; [Laurent & Schrijver 2010](https://doi.org/10.4169/000298910x523380), *On Leonid Gurvits's Proof for Permanents*; [Egorychev 1981](https://doi.org/10.1016/0001-8708(81)90044-x), *The solution of van der Waerden's problem for permanents*; [Falikman 1981](https://doi.org/10.1007/bf01163285), *Proof of the van der Waerden conjecture regarding the permanent of a doubly stochastic matrix*; [Schrijver 1998](https://doi.org/10.1006/jctb.1997.1798), *Counting 1-Factors in Regular Bipartite Graphs*; [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*


### Reflective Symmetry and $2$-Power Divisibility of Perfect Matchings

`PaperLib.Combinatorics.MatchingEnumeration.ReflectiveSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/ReflectiveSymmetry.lean) · 10 public theorems · 12 definitions · 1,256 lines

This module proves an elementary, purely algebraic $2$-power divisibility theorem for the number of perfect matchings `Fintype.card G.PerfectMatching` of a finite simple graph admitting an involutive automorphism $\sigma$: if every perfect matching matches at least $2k$ fixed vertices of $\sigma$ to non-fixed vertices, then $2^k \mid |{\mathrm{PM}}(G)|$.

**Main declarations**

- `SimpleGraph.PerfectMatching.card_eq_zero_of_odd`, `SimpleGraph.PerfectMatching.sumEquiv`, `SimpleGraph.PerfectMatching.card_sum`: basic enumerative properties of `G.PerfectMatching` (vanishing for odd vertex count and multiplicativity under disjoint union `G ⊕g H`).
- `SimpleGraph.two_pow_dvd_card_perfectMatching_of_involution`: general $2^k$-divisibility theorem under a lower bound on the number of $\sigma$-fixed vertices matched outside the fixed set.
- `SimpleGraph.two_pow_dvd_card_perfectMatching_of_fixedEdge_card_le`: edge-count corollary when the fixed vertex set spans at most $m$ edges and has size at least $2k + 2m$.
- `SimpleGraph.two_pow_dvd_card_perfectMatching_of_fixed_independent`: the $m = 0$ specialization for an independent fixed vertex set.
- `SimpleGraph.two_pow_dvd_card_perfectMatching_of_fixedEdge_card_le_one`: the $m = 1$ specialization when the fixed vertex set spans at most one edge.
- `SimpleGraph.two_dvd_card_perfectMatching_cycleGraph_six`, `SimpleGraph.card_perfectMatching_cycleGraph_six`: concrete positive base example on $C_6$.
- `SimpleGraph.card_perfectMatching_top_fin_two`, `SimpleGraph.exists_involution_fixed_card_two_fixedEdge_card_one_not_two_dvd`: concrete sharpness example on $K_2$ showing the fixed-edge penalty $2m$ is sharp.

**Sources**: [Ciucu 1997](https://doi.org/10.1006/jcta.1996.2725), *Enumeration of Perfect Matchings in Graphs with Reflective Symmetry*; [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*


### Perfect Matching Bounds for Regular Balanced Bipartite Graphs

`PaperLib.Combinatorics.MatchingEnumeration.RegularMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/RegularMatching.lean) · 63 public theorems · 7 definitions · 1,370 lines

Flags: 2 formalization caveats

This module develops extremal perfect matching enumeration for `r`-regular balanced bipartite graphs on `2 * n` vertices (`SimpleGraph.minBipartitePerfectMatchings`, `SimpleGraph.maxBipartitePerfectMatchings`), constructs the `r`-regular circulant bipartite graphs (`SimpleGraph.circulantBipartiteGraph`), bridges perfect matching counts with bipartite bijections and matrix permanents (`SimpleGraph.biadjacencyMatrix`), and derives both the **Egorychev–Falikman / van der Waerden lower bound** `n! * (r / n)^n ≤ Φ(G)` and the **Brégman–Minc upper bound** `Φ(G) ≤ (r!)^{n / r}` together with sharpness and strict-inequality witnesses.

**Main declarations**

- `SimpleGraph.circulantBipartiteGraph`, `SimpleGraph.isBipartiteWith_circulantBipartiteGraph`, `SimpleGraph.isRegularOfDegree_circulantBipartiteGraph`, `SimpleGraph.exists_isBipartiteWith_isRegularOfDegree`: explicit `r`-regular balanced bipartite graphs on `Fin n ⊕ Fin n` for `r ≤ n`.
- `SimpleGraph.perfectMatchingCount_eq_natCard_isPerfectMatching`, `SimpleGraph.perfectMatchingCount_eq_card_isPerfectMatching`, `SimpleGraph.IsBipartiteWith.perfectMatchingEquiv`, `SimpleGraph.IsBipartiteWith.card_isPerfectMatching_eq_card_bipartiteEquiv`, `SimpleGraph.IsBipartiteWith.perfectMatchingCount_eq_card_bipartiteEquiv`, `SimpleGraph.biadjacencyMatrix`, `SimpleGraph.permanent_biadjacencyMatrix`, `SimpleGraph.IsBipartiteWith.perfectMatchingCount_eq_permanent_biadjacencyMatrix`, `SimpleGraph.IsBipartiteWith.card_isPerfectMatching_eq_permanent_biadjacencyMatrix`, `SimpleGraph.IsBipartiteWith.inv_smul_biadjacencyMatrix_mem_doublyStochastic`: bridges between `perfectMatchingCount`, `Subgraph.IsPerfectMatching`, bipartite bijections, and permanents of `{0, 1}`-biadjacency matrices.
- `SimpleGraph.minBipartitePerfectMatchings`, `SimpleGraph.maxBipartitePerfectMatchings`, `SimpleGraph.IsBipartiteWith.minBipartitePerfectMatchings_le`, `SimpleGraph.IsBipartiteWith.le_maxBipartitePerfectMatchings`, `SimpleGraph.minBipartitePerfectMatchings_le_max`: extremal regular bipartite perfect-matching functions on `n + n` vertices.
- `SimpleGraph.IsBipartiteWith.factorial_mul_div_pow_le_perfectMatchingCount`, `SimpleGraph.factorial_mul_div_pow_le_minBipartitePerfectMatchings`: Egorychev–Falikman / van der Waerden lower bound for `r`-regular balanced bipartite graphs.
- `SimpleGraph.IsBipartiteWith.perfectMatchingCount_le_bregmanWeight_pow`, `SimpleGraph.IsBipartiteWith.perfectMatchingCount_le_factorial_rpow`, `SimpleGraph.maxBipartitePerfectMatchings_le_bregmanWeight_pow`, `SimpleGraph.maxBipartitePerfectMatchings_le_factorial_rpow`: Brégman–Minc upper bound for `r`-regular balanced bipartite graphs.
- Exact base cases and witnesses (`r = 0`, `r = 1`, `r = n`, `2 K_{1,1}` vs `C_4`, and `C_8` vs `2 K_{2,2}`).

**Sources**: [Schrijver 1998](https://doi.org/10.1006/jctb.1997.1798), *Counting 1-Factors in Regular Bipartite Graphs*; [Voorhoeve 1979](https://doi.org/10.1016/1385-7258(79)90012-x), *A lower bound for the permanents of certain (0,1)-matrices*; [Radhakrishnan 1997](https://doi.org/10.1006/jcta.1996.2727), *An Entropy Proof of Bregman's Theorem*; [Friedland, Krop & Markström 2008](https://doi.org/10.37236/834), *On the Number of Matchings in Regular Graphs*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Minc 1984](https://doi.org/10.1017/cbo9781107340688), *Permanents*; [Yu & Liu 2009](https://doi.org/10.1007/978-3-540-93952-8), *Graph Factors and Matching Extensions*


### The Heilmann–Lieb Matching Polynomial Root Bound

`PaperLib.Combinatorics.MatchingEnumeration.RootBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatchingEnumeration/RootBound.lean) · 15 public theorems · 1 definitions · 516 lines

This module establishes the **Heilmann–Lieb root bound** (Heilmann–Lieb 1972, Theorem 4.3; Godsil 1993, Chapter 1, Lemma 1.3) for the real-rooted matching polynomial `SimpleGraph.matchingPoly` of a finite simple graph `G = (V, E)`: every root `μ` of `G.matchingPoly` satisfies `|μ| < 2 * √(d - 1)` whenever every vertex has degree at most `d ≥ 2` (and hence `|μ| < 2 * √(Δ(G) - 1)` when `Δ(G) ≥ 2`), together with the sharp small-degree bounds `μ = 0` for `Δ(G) = 0` and `|μ| ≤ 1` for `Δ(G) ≤ 1`, and concrete benchmark and sharpness witnesses on `K₃` and `K₂`.

**Main declarations**

- `SimpleGraph.eval_neg_matchingPoly`, `SimpleGraph.mem_roots_matchingPoly_neg_iff`, `SimpleGraph.matchingPoly_bot`: parity of `SimpleGraph.matchingPoly` under `x ↦ -x`, root negation symmetry, and the matching polynomial of an edgeless graph.
- `SimpleGraph.eval_matchingPoly_pos_of_two_mul_sqrt_le`, `SimpleGraph.sqrt_sub_one_mul_eval_induce_lt_eval_matchingPoly`: Godsil–Heilmann–Lieb inductive positivity of `m(G, x)` and the strict vertex-deletion ratio bound `√(d - 1) * m(G - v, x) < m(G, x)` for `x ≥ 2 * √(d - 1)` and `deg(v) ≤ d - 1`.
- `SimpleGraph.abs_lt_two_mul_sqrt_sub_one_of_mem_roots_matchingPoly`, `SimpleGraph.abs_le_two_mul_sqrt_sub_one_of_mem_roots_matchingPoly`, `SimpleGraph.abs_lt_two_mul_sqrt_maxDegree_sub_one_of_mem_roots_matchingPoly`, `SimpleGraph.abs_le_two_mul_sqrt_maxDegree_sub_one_of_mem_roots_matchingPoly`: strict and non-strict Heilmann–Lieb root bounds in terms of a uniform degree cap `d ≥ 2` and `G.maxDegree ≥ 2`.
- `SimpleGraph.eq_zero_of_mem_roots_matchingPoly_of_degree_eq_zero`, `SimpleGraph.abs_le_one_of_mem_roots_matchingPoly_of_degree_le_one`: sharp root bounds for degree `0` and degree at most `1`.
- `SimpleGraph.matchingPoly_completeGraph_fin_three`, `SimpleGraph.roots_completeGraph_fin_three`, `SimpleGraph.sqrt_three_lt_two_mul_sqrt_maxDegree_sub_one_completeGraph_fin_three`, `SimpleGraph.not_abs_le_two_mul_sqrt_maxDegree_sub_one_top_fin_two`: benchmark computation on `K₃` and sharpness of `2 ≤ G.maxDegree` on `K₂`.

**Sources**: [Heilmann & Lieb 1972](https://doi.org/10.1007/bf01645620), *Theory of monomer-dimer systems*; [Godsil & Gutman 1981](https://doi.org/10.1002/jgt.3190050203), *On the theory of the matching polynomial*; [Farrell 1979](https://doi.org/10.1016/0095-8956(79)90070-4), *An introduction to matching polynomials*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*


