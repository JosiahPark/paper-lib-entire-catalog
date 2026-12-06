# Ramsey Turan

Area `PaperLib.Combinatorics.RamseyTuran` of DeepMind's PaperLib: 6 modules, 207 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 40 | Ramsey–Turán Numbers, Extremal Families, and the Turán and Trivial Regimes |
| `Extremal` | 16 | Extremal Structure of Triangle-Free Graphs and Andrásfai's Pentagon Theorem |
| `LocalDensity` | 10 | Triangle-Free Local Density and Liu–Ma Edge Lower Bounds |
| `QuadraticBound` | 38 | Andrásfai Quadratic Bounds, Blow-Up Lower Bounds, and the Ramsey–Turán Conjecture |
| `SubsetEdges` | 37 | Induced-Edge Decompositions, Subset-Averaging Identities, and Ramsey–Turán Edge Bounds |
| `Symmetrization` | 66 | Matchability, Vertex Isolation, and Generalised Zykov Symmetrisation |

### Ramsey–Turán Numbers, Extremal Families, and the Turán and Trivial Regimes

`PaperLib.Combinatorics.RamseyTuran.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RamseyTuran/Defs.lean) · 40 public theorems · 3 definitions · 991 lines

Flags: 1 formalization caveat

Foundational finite and asymptotic Ramsey–Turán theory on `SimpleGraph`: `ex_ℓ(n, s)`, extremal graphs, asymptotic density `f_ℓ(α)` with Erdős–Hajnal–Sós–Szemerédi limit existence, exact Turán regime evaluation (`α ≥ 1 / (ℓ - 1)`), and triangle-free degree/edge bounds.

**Main declarations**

- `SimpleGraph.cliqueFree_comap`, `SimpleGraph.indepNum_comap_sigma_fst_le`, `SimpleGraph.two_mul_card_edgeFinset_comap_sigma_fst`, `SimpleGraph.Iso.indepNum_eq`: clique-freeness, independence-number, and edge-count transfer along pullbacks and blow-ups.
- `SimpleGraph.ramseyTuranNumber`, `SimpleGraph.IsRamseyTuranExtremal`, `SimpleGraph.isRamseyTuranExtremal_iff_isExtremal`, `SimpleGraph.exists_isRamseyTuranExtremal_iff_exists`, `SimpleGraph.ramseyTuranDensity`, `SimpleGraph.tendsto_ramseyTuranDensity`: Ramsey–Turán numbers, extremal graphs, and densities.
- `SimpleGraph.ramseyTuranNumber_eq_turanNumber_of_le_mul`, `SimpleGraph.ramseyTuranNumber_three_eq_of_le_two_mul`, `SimpleGraph.exists_cliqueFree_three_indepNum_le_of_le_two_mul`, `SimpleGraph.ramseyTuranDensity_eq_of_inv_le`, `SimpleGraph.ramseyTuranDensity_three_eq_half_of_half_le`, `SimpleGraph.tendsto_ramseyTuranNumber_div_choose_two_of_inv_le`: exact Turán regime.
- `SimpleGraph.CliqueFree.degree_le_indepNum`, `SimpleGraph.CliqueFree.maxDegree_le_indepNum`, `SimpleGraph.two_mul_card_edgeFinset_le_card_mul_indepNum`, `SimpleGraph.two_mul_ramseyTuranNumber_three_le`, `SimpleGraph.ramseyTuranDensity_three_le`, `SimpleGraph.not_exists_cliqueFree_three_indepNum_le_one_fin_three`, `SimpleGraph.ramseyTuranNumber_three_three_one`: triangle-free bounds and `(3, 1)` emptiness.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*; [Simonovits & Sós 2001](https://doi.org/10.1016/s0012-365x(00)00214-4), *Ramsey-Turán theory*; [Erdős, Hajnal, Sós & Szemerédi 1983](https://doi.org/10.1007/bf02579342), *More results on Ramsey-Turán type problems*; [Bollobás & Erdős 1976](https://doi.org/10.1016/0095-8956(76)90057-5), *On a Ramsey-Turán type problem*


### Extremal Structure of Triangle-Free Graphs and Andrásfai's Pentagon Theorem

`PaperLib.Combinatorics.RamseyTuran.Extremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RamseyTuran/Extremal.lean) · 16 public theorems · 0 definitions · 790 lines

Extremal structure of `(K_3, s)`-Ramsey–Turán graphs via generalised Zykov symmetrisation, existence of two disjoint maximum independent `s`-sets in every extremal graph when `n ≥ 2s`, double-symmetrised extremal representatives with opposite complete bipartite cores of width `3s - n`, the pentagon core edge-count inequality via Mantel's bound on the `2(n - 2s)`-vertex residual graph, and Andrásfai's 1962 theorem determining `ramseyTuranNumber 3 n s` on `[(2 / 5) * n, (1 / 2) * n]` and `ramseyTuranDensity 3 α` on `[2 / 5, 1 / 2]`.

**Main declarations**

- **Two disjoint independent `s`-sets in extremal graphs**:
- `SimpleGraph.IsRamseyTuranExtremal.exists_disjoint_isIndepSet_card_eq`: for `2 * s ≤ card V`, every `G` satisfying `G.IsRamseyTuranExtremal 3 s` contains disjoint independent finsets `A, B` of cardinality `s`.
- `SimpleGraph.IsRamseyTuranExtremal.indepNum_eq`: for `2 * s ≤ card V`, every extremal graph satisfies `G.indepNum = s`.
- **Symmetrised extremal representatives with complete bipartite cores**:
- `SimpleGraph.exists_isRamseyTuranExtremal_three_of_lt_three_mul`: an extremal graph exists whenever `Fintype.card V < 3 * s` or `Fintype.card V = 0`.
- `SimpleGraph.not_exists_isRamseyTuranExtremal_three_fin_three_one`: no extremal graph exists for `(n, s) = (3, 1)`.
- `SimpleGraph.exists_isRamseyTuranExtremal_three_symmetrized` and `SimpleGraph.exists_isRamseyTuranExtremal_three_symmetrized_of_lt_three_mul`: double symmetrisation produces an extremal graph with disjoint independent `s`-sets `A, B` and cores `A' ⊆ B`, `B' ⊆ A` of size `3 * s - Fintype.card V` completely joined to `A` and `B`.
- **Pentagon core edge-count bound**:
- `SimpleGraph.isIndepSet_of_disjoint_of_neighborFinset_subset`,
- `SimpleGraph.card_edgeFinset_eq_sum_degree_add_induce`,
- `SimpleGraph.card_edgeFinset_le_andrasfaiQuad_two`,
- `SimpleGraph.card_edgeFinset_le_pentagon_of_neighborFinset_eq`.
- **Andrásfai's 1962 Pentagon Ramsey–Turán Theorem and witnesses**:
- `SimpleGraph.ramseyTuranNumber_three_eq_andrasfaiQuad_two`,
- `SimpleGraph.ramseyTuranNumber_three_eq_of_mem_pentagon`,
- `SimpleGraph.ramseyTuranNumber_three_eq_andrasfaiExtremalBound_of_two_fifths_le`,
- `SimpleGraph.ramseyTuranDensity_three_eq_of_mem_pentagon`,
- `SimpleGraph.ramseyTuranDensity_three_eq_andrasfaiDensity_of_two_fifths_le`,
- `SimpleGraph.ramseyTuranNumber_three_seven_three` (`ex_3(7, 3) = 10`).

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Andrásfai, Erdős & Sós 1974](https://doi.org/10.1016/0012-365x(74)90133-2), *On the connection between chromatic number, maximal clique and minimal degree of a graph*; [Simonovits & Sós 2001](https://doi.org/10.1016/s0012-365x(00)00214-4), *Ramsey-Turán theory*


### Triangle-Free Local Density and Liu–Ma Edge Lower Bounds

`PaperLib.Combinatorics.RamseyTuran.LocalDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RamseyTuran/LocalDensity.lean) · 10 public theorems · 0 definitions · 1,287 lines

This module proves two fundamental local-density inequalities for finite triangle-free simple graphs in which every `m`-vertex subset induces a quadratic number of edges, together with sharpness guards and tightness witnesses:

1. **Two-Independent-Set Triangle-Free Local Density Lemma**: if `1 ≤ m ≤ |V|` and every `m`-element subset of a triangle-free graph `G` induces at least `(2 / 9) * m²` edges, then `G` admits disjoint independent sets `A, B` with `0 < |A| + |B|` satisfying `|V| ≤ 2m/3 + 5t/8 - 2m²/(9t) ≤ m/3 + 3t/4` (where `t = |A| + |B|`). Consequently, `3 * |V| ≤ 4 * m` (equivalently `(3 / 4) * |V| ≤ m`) and `0 < 2m - |V|`.
2. **Liu–Ma Global Edge Lower Bound**: if `1 ≤ m ≤ |V|`, `(2 / 9) * m² ≤ q`, and every `m`-element subset of a triangle-free graph `G` induces at least `q` edges, then `(|V| * q) / (2m - |V|) ≤ e(G)`, proved by strong induction on `|V|` splitting at minimum degree `< |V| - m` vs. `≥ |V| - m`.
3. **Sharpness guards and tightness witnesses**:
- Sharpness of `1 ≤ m` at `m = 0` on `⊥ : SimpleGraph (Fin 1)`.
- Simultaneous tightness of both local-density bounds on `cycleGraph 4` (`n = 4, m = 3, q = 2`).
- Strict-threshold Case-2 tightness on `turanGraph 6 2` (`K_{3, 3}`, `n = 6, m = 5, q = 6`), plus a non-tautology witness on `⊥ : SimpleGraph (Fin 4)`.

**Main declarations**

- `SimpleGraph.CliqueFree.exists_disjoint_isIndepSet_local_density`: two-independent-set local density inequality for triangle-free graphs.
- `SimpleGraph.CliqueFree.three_mul_card_le_four_mul_of_local_density`, `SimpleGraph.CliqueFree.three_fourths_card_le_of_local_density`, `SimpleGraph.CliqueFree.two_mul_sub_card_pos_of_local_density`: ratio threshold `3|V| ≤ 4m` and denominator positivity `0 < 2m - |V|`.
- `SimpleGraph.CliqueFree.card_edgeFinset_ge_mul_div_two_mul_sub`, `SimpleGraph.CliqueFree.card_edgeFinset_ge_mul_div_two_mul_sub_nat`: Liu–Ma global edge lower bound for real and natural local thresholds `q ≥ (2 / 9) * m²`.
- `SimpleGraph.local_density_sharpness_zero`, `SimpleGraph.local_density_tight_cycleGraph_four`, `SimpleGraph.local_density_tight_turanGraph_six_two`, `SimpleGraph.local_density_non_tautology_bot_fin_four`: sharpness, tightness, and non-tautology witnesses.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*; [Andrásfai, Erdős & Sós 1974](https://doi.org/10.1016/0012-365x(74)90133-2), *On the connection between chromatic number, maximal clique and minimal degree of a graph*; [Erdős, Hajnal, Sós & Szemerédi 1983](https://doi.org/10.1007/bf02579342), *More results on Ramsey-Turán type problems*


### Andrásfai Quadratic Bounds, Blow-Up Lower Bounds, and the Ramsey–Turán Conjecture

`PaperLib.Combinatorics.RamseyTuran.QuadraticBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RamseyTuran/QuadraticBound.lean) · 38 public theorems · 6 definitions · 971 lines

Flags: states conjecture(s)

Finite quadratic pieces `g_k(n, s)`, the piecewise Andrásfai extremal function `g(n, s)`, balanced blow-up lower bounds on `ex_3(n, s)` via `andrasfaiGraph k` (`Γ_k`), exact critical-point densities `f_3(k / (3k - 1)) = k / (3k - 1)`, outside-interval dominance of the trivial bound `ns / 2` together with the pointwise minimum representation `g(n, s) = min_{k ≥ 2} g_k(n, s)`, and the finite and asymptotic Andrásfai–Łuczak–Polcyn–Reiher Ramsey–Turán conjectures (`1962`, `2021`) with their conditional asymptotic consequences.

**Main declarations**

- `SimpleGraph.andrasfaiQuad`, `SimpleGraph.two_mul_andrasfaiQuad`, `SimpleGraph.two_mul_andrasfaiQuad_eq_add_mul`, `SimpleGraph.andrasfaiQuad_nonneg`, `SimpleGraph.andrasfaiQuad_pos`, `SimpleGraph.andrasfaiExtremalBound`: the quadratic family `g_k(n, s)`, its factored identity, nonnegativity/positivity, and `g(n, s)`.
- `SimpleGraph.andrasfaiQuad_le_ramseyTuranNumber_three`, `SimpleGraph.andrasfaiExtremalBound_le_ramseyTuranNumber_three`, `SimpleGraph.exists_cliqueFree_three_indepNum_le_of_lt_three_mul`, `SimpleGraph.tendsto_ramseyTuranNumber_three_critical`, `SimpleGraph.ramseyTuranDensity_three_critical`: blow-up lower bounds on `ex_3(n, s)`, `(K_3, s)`-admissibility for `n < 3s`, and exact critical densities `f_3(k / (3k - 1)) = k / (3k - 1)`.
- `SimpleGraph.ramseyTuranNumber_three_le_andrasfaiQuad_of_notMem_Ioo`, `SimpleGraph.eq_or_eq_of_ramseyTuranNumber_three_eq_andrasfaiQuad`, `SimpleGraph.isLeast_andrasfaiQuad_Ici_two`, `SimpleGraph.sInf_andrasfaiQuad_Ici_two`: unconditional upper bound outside `(k / (3k - 1) * n, (k - 1) / (3k - 4) * n)` and minimum characterization `g(n, s) = min_{k ≥ 2} g_k(n, s)`.
- `SimpleGraph.AndrasfaiRamseyTuranConjecture`, `SimpleGraph.andrasfaiDensityPiece`, `SimpleGraph.andrasfaiDensityPiece_eq_add_mul`, `SimpleGraph.andrasfaiDensity`, `SimpleGraph.AndrasfaiRamseyTuranDensityConjecture`, `SimpleGraph.AndrasfaiRamseyTuranConjecture.ramseyTuranNumber_three_eq`, `SimpleGraph.AndrasfaiRamseyTuranConjecture.ramseyTuranDensity_le`, `SimpleGraph.AndrasfaiRamseyTuranConjecture.ramseyTuranDensity_eq`, `SimpleGraph.AndrasfaiRamseyTuranConjecture.tendsto_andrasfaiDensity`, `SimpleGraph.ramseyTuranNumber_three_five_two`: open Ramsey–Turán conjectures, conditional density consequences, and `ex_3(5, 2) = 5`.

**Literature-linked results**

- *conjecture, exact match* — Open Andrásfai finite Ramsey–Turán conjecture on ex_3(n, s). (1 declaration; Andrásfai, Erdős & Sós 1974; Simonovits & Sós 2001)
- *conjecture, exact match* — Open Andrásfai asymptotic Ramsey–Turán density conjecture on f_3(α). (1 declaration; Andrásfai, Erdős & Sós 1974; Simonovits & Sós 2001)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*; [Andrásfai, Erdős & Sós 1974](https://doi.org/10.1016/0012-365x(74)90133-2), *On the connection between chromatic number, maximal clique and minimal degree of a graph*; [Simonovits & Sós 2001](https://doi.org/10.1016/s0012-365x(00)00214-4), *Ramsey-Turán theory*; [Erdős, Hajnal, Sós & Szemerédi 1983](https://doi.org/10.1007/bf02579342), *More results on Ramsey-Turán type problems*


### Induced-Edge Decompositions, Subset-Averaging Identities, and Ramsey–Turán Edge Bounds

`PaperLib.Combinatorics.RamseyTuran.SubsetEdges` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RamseyTuran/SubsetEdges.lean) · 37 public theorems · 0 definitions · 951 lines

This module develops finite-graph induced-edge decompositions, induced Turán/Mantel and independent-set edge bounds, and `Finset.powersetCard` subset-averaging inequalities on canonical `Mathlib` `SimpleGraph` carriers and `BipartiteEditDistance` primitives (`SimpleGraph.cutEdgeCount`, `SimpleGraph.degreeIn`):

1. **Induced-edge and cut-edge decompositions**: exact formulas for induced edge counts on `∅`, `{v}`, independent sets, disjoint unions (`A ∪ B`), set differences (`U \ X`), vertex erasures (`U.erase x`), subset monotonicity, and vanishing cuts inside independent sets.
2. **Induced Turán, Mantel, and triangle-free independent-set bounds**: induced `K_{r+1}`-free Turán bounds (`(1 - 1 / r) * |S|² / 2`), induced `K₃`-free (`|S|² / 4`) and `K₄`-free (`|S|² / 3`) bounds, inner-degree bounds `degreeIn S x ≤ (G.induce (S : Set V)).indepNum`, and bipartite-like edge bounds `e(G) ≤ (n - |B|) * |B|` (global and induced) and `cut(A, U) ≤ |A| * α(G[U])` for triangle-free graphs.
3. **`powersetCard` subset-averaging identities and corollaries**: exact double-counting sums for `(G.induce (X : Set V)).edgeFinset.card` and `G.cutEdgeCount A W` over `powersetCard`, their split-union `A ∪ W` sum, quadratic density propagation (`c * k² ≤ e(X) → c * |U|² ≤ e(U)`), pair-cleared and real `powersetCard` averaging bounds, `k = 1` specializations, and global `Finset.univ` corollaries.
4. **Non-vacuity, sharpness, and non-tautology witnesses** on `Fin 4`, `cycleGraph 4`, `cycleGraph 5`, and `⊥ : SimpleGraph (Fin 2)` (including sharpness of `1 ≤ k` at `k = 0`).

**Main declarations**

- **Decompositions**: `SimpleGraph.card_edgeFinset_induce_empty`, `SimpleGraph.card_edgeFinset_induce_singleton`, `SimpleGraph.card_edgeFinset_induce_eq_zero_of_isIndepSet`, `SimpleGraph.card_edgeFinset_induce_union`, `SimpleGraph.card_edgeFinset_induce_union_of_isIndepSet`, `SimpleGraph.card_edgeFinset_induce_sdiff`, `SimpleGraph.card_edgeFinset_induce_erase`, `SimpleGraph.card_edgeFinset_induce_mono`, `SimpleGraph.cutEdgeCount_eq_zero_of_isIndepSet`.
- **Induced Turán & independent-set bounds**: `SimpleGraph.CliqueFree.card_edgeFinset_induce_le_real`, `SimpleGraph.CliqueFree.card_edgeFinset_induce_le_div_four`, `SimpleGraph.CliqueFree.card_edgeFinset_induce_le_sq_div_four_real`, `SimpleGraph.CliqueFree.card_edgeFinset_induce_le_div_three`, `SimpleGraph.CliqueFree.card_edgeFinset_induce_le_sq_div_three_real`, `SimpleGraph.CliqueFree.degreeIn_le_indepNum_induce`, `SimpleGraph.CliqueFree.card_edgeFinset_le_sub_mul_of_isIndepSet`, `SimpleGraph.CliqueFree.card_edgeFinset_induce_le_sub_mul_of_isIndepSet`, `SimpleGraph.CliqueFree.cutEdgeCount_le_mul_indepNum_induce`.
- **Subset-averaging identities & bounds**: `SimpleGraph.sum_powersetCard_card_edgeFinset_induce`, `SimpleGraph.sum_powersetCard_cutEdgeCount`, `SimpleGraph.sum_powersetCard_card_edgeFinset_induce_union`, `SimpleGraph.sum_powersetCard_one_card_edgeFinset_induce_union`, `SimpleGraph.real_mul_sq_le_card_edgeFinset_induce_of_forall_powersetCard`, `SimpleGraph.mul_le_mul_card_edgeFinset_induce_of_forall_powersetCard`, `SimpleGraph.mul_le_mul_card_edgeFinset_induce_of_forall_powersetCard_real`, `SimpleGraph.le_card_edgeFinset_induce_add_div_mul_cut_of_forall_powersetCard`, `SimpleGraph.mul_le_mul_card_edgeFinset_induce_add_mul_cut_of_forall_powersetCard`, `SimpleGraph.le_card_edgeFinset_induce_add_div_cut_of_forall_powersetCard_one`, `SimpleGraph.real_mul_sq_le_card_edgeFinset_of_forall_card_eq`, `SimpleGraph.mul_le_mul_card_edgeFinset_of_forall_card_eq`.
- **Witnesses**: `SimpleGraph.card_edgeFinset_induce_union_witness`, `SimpleGraph.card_edgeFinset_induce_union_of_isIndepSet_witness`, `SimpleGraph.card_edgeFinset_le_sub_mul_tight_cycleGraph_four`, `SimpleGraph.real_mul_sq_le_card_edgeFinset_induce_witness_pos`, `SimpleGraph.real_mul_sq_le_card_edgeFinset_induce_sharpness_zero`, `SimpleGraph.sum_powersetCard_card_edgeFinset_induce_witness`, `SimpleGraph.le_card_edgeFinset_induce_add_div_mul_cut_witness`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Simonovits & Sós 2001](https://doi.org/10.1016/s0012-365x(00)00214-4), *Ramsey-Turán theory*; [Bollobás & Erdős 1976](https://doi.org/10.1016/0095-8956(76)90057-5), *On a Ramsey-Turán type problem*


### Matchability, Vertex Isolation, and Generalised Zykov Symmetrisation

`PaperLib.Combinatorics.RamseyTuran.Symmetrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RamseyTuran/Symmetrization.lean) · 66 public theorems · 6 definitions · 1,448 lines

Bipartite matchings between disjoint vertex classes, matchability of independent sets into maximum independent sets, independence-number preservation under isolating unmatched vertices, saturating maximum matchings in bipartite graphs, and generalised Zykov symmetrisation (`\mathrm{GZS}`) on canonical Mathlib `SimpleGraph` and `SimpleGraph.Subgraph` carriers.

**Main declarations**

- **Bipartite matchings and matchability**: `SimpleGraph.Subgraph.IsBipartiteMatchingBetween`, `SimpleGraph.Subgraph.IsMaxBipartiteMatchingBetween`, `SimpleGraph.exists_isMaxBipartiteMatchingBetween`, `SimpleGraph.IsMatchableInto`, `SimpleGraph.isMatchableInto_iff_exists_injOn`, `SimpleGraph.isMatchableInto_iff_forall_ncard_le`.
- **Matchability of independent sets into maximum independent sets**: `SimpleGraph.IsIndepSet.isMatchableInto_of_card_eq_indepNum`.
- **Vertex isolation and independence number**: `SimpleGraph.isolateSet`, `SimpleGraph.indepNum_isolateSet_sdiff_verts_eq`, `SimpleGraph.indepNum_isolateSet_eq_of_subset`.
- **Saturating maximum matchings**: `SimpleGraph.exists_isMaxBipartiteMatchingBetween_subset_verts`, `SimpleGraph.IsBipartiteWith.exists_isMatching_ncard_edgeSet_eq_subset_verts`.
- **Generalised Zykov symmetrisation**: `SimpleGraph.genZykovSymm`, `SimpleGraph.induce_compl_genZykovSymm`, `SimpleGraph.card_edgeFinset_genZykovSymm_add_sum_degree`, `SimpleGraph.card_edgeFinset_le_genZykovSymm`, `SimpleGraph.card_edgeFinset_genZykovSymm_eq_iff`, `SimpleGraph.card_edgeFinset_lt_genZykovSymm`, `SimpleGraph.CliqueFree.genZykovSymm`, `SimpleGraph.CliqueFree.genZykovSymm_three`, `SimpleGraph.indepNum_genZykovSymm_eq_of_union`, `SimpleGraph.indepNum_genZykovSymm_eq`.
- **Nontrivial and sharpness witnesses**: `SimpleGraph.card_edgeFinset_lt_and_indepNum_eq_genZykovSymm_pathGraph_four`, `SimpleGraph.cycleGraph_five_genZykovSymm_witness`, `SimpleGraph.not_cliqueFree_three_genZykovSymm_edge_fin_three`, `SimpleGraph.indepNum_lt_genZykovSymm_cycleGraph_five_full`.

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Simonovits & Sós 2001](https://doi.org/10.1016/s0012-365x(00)00214-4), *Ramsey-Turán theory*; [Andrásfai, Erdős & Sós 1974](https://doi.org/10.1016/0012-365x(74)90133-2), *On the connection between chromatic number, maximal clique and minimal degree of a graph*


