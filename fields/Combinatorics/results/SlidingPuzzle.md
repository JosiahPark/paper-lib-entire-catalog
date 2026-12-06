# Sliding Puzzle

Area `PaperLib.Combinatorics.SlidingPuzzle` of DeepMind's PaperLib: 11 modules, 545 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 73 | Sliding-Puzzle Configurations, Legal Steps, and Duality |
| `EdgeSwap` | 62 | Edge-Transposition Subgroups and Orbit Characterizations |
| `Holonomy` | 69 | Return-Blank Holonomy, Bipartite Parity, Four-Cycle Ears, and Two-Component Classification |
| `OddCycle` | 36 | Odd-Cycle Holonomy on Complete Graphs and Component Bipartiteness Characterizations |
| `RectGrid` | 24 | Story–Johnson Sliding Puzzles on Finite Rectangular Grid Graphs |
| `ThreeCycle` | 29 | Three-Cycle Closure, Pivot Generation, and Alternating Stabilizers |
| `TightCorner` | 35 | Tight Corners and Trimmed-Board Component Counting |
| `TriangularParity` | 19 | Parity Invariants and One-Triangle Obstructions for Triangular-Slide Puzzles |
| `TriangularSlide` | 104 | Multi-Hole Triangular-Slide Puzzles on Simple Graphs |
| `Walk` | 38 | Walk-Induced Sliding Permutations and Trajectory Transport |
| `Witnesses` | 56 | Concrete Non-Vacuity and Hypothesis-Separation Witnesses for Graph Sliding Puzzles |

### Sliding-Puzzle Configurations, Legal Steps, and Duality

`PaperLib.Combinatorics.SlidingPuzzle.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SlidingPuzzle/Basic.lean) · 73 public theorems · 7 definitions · 819 lines

This module develops the foundational configuration-space, single-step duality, pointed relabeling, and position-of-label inversion theory of sliding-tile puzzles on arbitrary simple graphs `G : SimpleGraph V`. A board configuration is modeled canonically as a bijection `C : V ≃ T` assigning to each vertex `u : V` the tile `C u : T` currently occupying `u`, with a distinguished blank tile `blank : T`.

**Main declarations**

- `SimpleGraph.IsSlidingStep`: single legal sliding move between configurations `C₁, C₂ : V ≃ T` on `G` with blank tile `blank : T`, defined without decidable-equality assumptions on `V` or `T`.
- `SimpleGraph.swap_symm_blank_trans_eq_trans_swap_blank`, `SimpleGraph.isSlidingStep_iff_adj_symm_blank`, `SimpleGraph.isSlidingStep_iff_swap_trans`, `SimpleGraph.isSlidingStep_iff_trans_swap`, `SimpleGraph.IsSlidingStep.eq_trans_swap_blank`, `SimpleGraph.isSlidingStep_perm_iff_mul_swap`, `SimpleGraph.isSlidingStep_perm_iff_swap_blank_mul`, `SimpleGraph.IsSlidingStep.eq_swap_blank_mul`: step-duality identities comparing vertex-space precomposition `Equiv.swap u v` with tile-space postcomposition `Equiv.swap blank (C₁ v)` across heterogeneous (`V ≃ T`) and homogeneous (`Equiv.Perm V`) models.
- `SimpleGraph.SlidingReachable`, `SimpleGraph.slidingSetoid`, `SimpleGraph.IsSlidingStepChain`, `SimpleGraph.slidingReachable_iff_exists_isSlidingStepChain`: reflexive-transitive legal sliding reachability, the induced configuration setoid, and finite step chains.
- `SimpleGraph.IsSlidingStep.map_equiv`, `SimpleGraph.Hom.isSlidingStep_of_bijective`, `SimpleGraph.SlidingReachable.map_equiv`, `SimpleGraph.Hom.slidingReachable_of_bijective`, `SimpleGraph.isSlidingStep_trans_equiv_iff`, `SimpleGraph.slidingReachable_trans_equiv_iff`, `SimpleGraph.Iso.isSlidingStep_trans_equiv_iff`, `SimpleGraph.Iso.slidingReachable_trans_equiv_iff`, `SimpleGraph.slidingReachable_mul_left_iff`, `SimpleGraph.slidingReachable_permCongr_iso_iff`: monotonicity along bijective graph homomorphisms and invariance under graph isomorphisms and pointed tile relabelings.
- `SimpleGraph.homogeneousNormEquiv`, `SimpleGraph.isSlidingStep_homogeneousNormEquiv_iff`, `SimpleGraph.slidingReachable_homogeneousNormEquiv_iff`: homogeneous normalization equivalence `(V ≃ T) ≃ Equiv.Perm V` relative to a reference configuration `C₀ : V ≃ T`.
- `SimpleGraph.IsPosOfLabelStep`, `SimpleGraph.PosOfLabelReachable`, `SimpleGraph.isPosOfLabelStep_iff_isSlidingStep_symm`, `SimpleGraph.posOfLabelReachable_iff_slidingReachable_symm`, `SimpleGraph.isPosOfLabelStep_iff_isSlidingStep_inv`, `SimpleGraph.posOfLabelReachable_iff_slidingReachable_inv`: position-of-label representation and inversion duality with label-at-position sliding steps.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Sliding-tile puzzle moves, reachability equivalence, and configuration graphs. (73 declarations; Wilson 1974; Kornhauser, Miller & Spirakis 1984; Archer 1999)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wilson 1974](https://doi.org/10.1016/0095-8956(74)90098-7), *Graph puzzles, homotopy, and the alternating group*; [Kornhauser, Miller & Spirakis 1984](https://doi.org/10.1109/sfcs.1984.715921), *Coordinating Pebble Motion On Graphs, The Diameter Of Permutation Groups, And Applications*; [Archer 1999](https://doi.org/10.1080/00029890.1999.12005124), *A Modern Treatment of the 15 Puzzle*


### Edge-Transposition Subgroups and Orbit Characterizations

`PaperLib.Combinatorics.SlidingPuzzle.EdgeSwap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SlidingPuzzle/EdgeSwap.lean) · 62 public theorems · 4 definitions · 650 lines

This module develops the subgroup of vertex permutations generated by transpositions along the edges of a simple graph `G : SimpleGraph V`, connects walk-induced sliding permutations and legal sliding trajectories to component invariance, characterizes vertex orbits and subgroup membership via walk reachability (`SimpleGraph.Reachable`) and support finiteness (including the finitary symmetric regime on infinite graphs), and bundles the free left-translation action on `Equiv.Perm V`.

**Main declarations**

- `SimpleGraph.edgeSwapSet`, `SimpleGraph.mem_edgeSwapSet_iff`, `SimpleGraph.swap_mem_edgeSwapSet`, `SimpleGraph.swap_mem_edgeSwapSet_iff`, `SimpleGraph.isSwap_of_mem_edgeSwapSet`, `SimpleGraph.edgeSwapSet_mono`, `SimpleGraph.bot_edgeSwapSet`, `SimpleGraph.top_edgeSwapSet`, `SimpleGraph.sup_edgeSwapSet`, `SimpleGraph.Iso.image_edgeSwapSet`: edge-transposition generating set API.
- `SimpleGraph.edgeSwapSubgroup`, `SimpleGraph.mem_edgeSwapSubgroup_iff`, `SimpleGraph.swap_mem_edgeSwapSubgroup`, `SimpleGraph.edgeSwapSubgroup_induction`, `SimpleGraph.edgeSwapSubgroup_mono`, `SimpleGraph.bot_edgeSwapSubgroup`, `SimpleGraph.edgeSwapSubgroup_eq_bot_iff`, `SimpleGraph.sup_edgeSwapSubgroup`, `SimpleGraph.Iso.map_edgeSwapSubgroup`, `SimpleGraph.Iso.permCongr_mem_edgeSwapSubgroup_iff`: edge-transposition subgroup API and isomorphism transport.
- `SimpleGraph.SlidingReachable.reachable_symm_blank`, `SimpleGraph.SlidingReachable.apply_eq_of_not_reachable`, `SimpleGraph.Walk.slidePerm_mem_edgeSwapSubgroup`, `SimpleGraph.SlidingReachable.trans_symm_mem_edgeSwapSubgroup`, `SimpleGraph.SlidingReachable.inv_mul_mem_edgeSwapSubgroup`, `SimpleGraph.PosOfLabelReachable.mul_inv_mem_edgeSwapSubgroup`: component localization of legal sliding trajectories and inclusion into `edgeSwapSubgroup`.
- `SimpleGraph.Walk.swap_mem_edgeSwapSubgroup`, `SimpleGraph.Reachable.swap_mem_edgeSwapSubgroup`, `SimpleGraph.mem_orbit_edgeSwapSubgroup_iff`, `SimpleGraph.orbit_edgeSwapSubgroup_eq_setOf_reachable`, `SimpleGraph.swap_mem_edgeSwapSubgroup_iff`, `SimpleGraph.mem_edgeSwapSubgroup_iff_reachable`, `SimpleGraph.Preconnected.mem_edgeSwapSubgroup_iff_finite`, `SimpleGraph.Connected.mem_edgeSwapSubgroup_iff_finite`, `SimpleGraph.edgeSwapSubgroup_lt_top_of_infinite`, `SimpleGraph.mem_edgeSwapSubgroup_iff_forall_reachable`, `SimpleGraph.Preconnected.edgeSwapSubgroup_eq_top`, `SimpleGraph.Connected.edgeSwapSubgroup_eq_top`, `SimpleGraph.edgeSwapSubgroup_eq_top_iff`, `SimpleGraph.edgeSwapSubgroup_eq_top_iff_connected`, `SimpleGraph.top_edgeSwapSubgroup`: orbit–component coincidence, finite-support element characterization, infinite finitary properness, and finite connected symmetric-group generation.
- `SimpleGraph.tileMovePerm`, `SimpleGraph.tileMoveHom`, `SimpleGraph.tileMovePerm_bijective`, `SimpleGraph.tileMoveHom_injective`, `SimpleGraph.tileMovePerm_apply_injective`, `SimpleGraph.tileMovePerm_apply_bijective_iff`: faithful free left-translation action of `G.edgeSwapSubgroup` on `Equiv.Perm V`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Adjacent-edge transpositions and swap subgroup generation in graph sliding puzzles. (62 declarations; Wilson 1974; Kornhauser, Miller & Spirakis 1984)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wilson 1974](https://doi.org/10.1016/0095-8956(74)90098-7), *Graph puzzles, homotopy, and the alternating group*; [Kornhauser, Miller & Spirakis 1984](https://doi.org/10.1109/sfcs.1984.715921), *Coordinating Pebble Motion On Graphs, The Diameter Of Permutation Groups, And Applications*


### Return-Blank Holonomy, Bipartite Parity, Four-Cycle Ears, and Two-Component Classification

`PaperLib.Combinatorics.SlidingPuzzle.Holonomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SlidingPuzzle/Holonomy.lean) · 69 public theorems · 3 definitions · 1,181 lines

This module develops the return-blank holonomy subgroup `SimpleGraph.returnBlankSubgroup` of a sliding-tile puzzle on a simple graph `G : SimpleGraph V`, four-cycle ear-extension lemmas, proper `2`-coloring parity invariants and bipartite non-blank swap obstructions, pivot `3`-cycle alternating holonomy criteria, and the complete two-component solvability classification and orbit cardinality formulas on finite connected bipartite graphs:

1. **Return-blank holonomy subgroup (`def:sp_return_blank_subgroup`, `lem:sp_holonomy_subgroup_basic`)**: `SimpleGraph.returnBlankSubgroup G u₀` consists of closed-walk sliding permutations `w.slidePerm` for `w : G.Walk u₀ u₀`, lying inside `MulAction.stabilizer (Equiv.Perm V) u₀` and `G.edgeSwapSubgroup`, trivial on edgeless and acyclic graphs (`SimpleGraph.bot_returnBlankSubgroup`, `SimpleGraph.IsAcyclic.returnBlankSubgroup_eq_bot`), conjugate across walks (`SimpleGraph.Walk.map_conj_returnBlankSubgroup`), invariant under graph isomorphisms (`SimpleGraph.Iso.map_returnBlankSubgroup`), and governing same-blank reachability (`SimpleGraph.slidingReachable_and_eq_blank_iff_trans_symm_mem_returnBlankSubgroup`, `SimpleGraph.slidingReachable_iff_inv_mul_mem_returnBlankSubgroup`).
2. **Four-cycle holonomy and ear extensions (`lem:sp_four_cycle_ear_extension`)**: Every `4`-cycle produces a `3`-cycle in `G.returnBlankSubgroup`, giving `1`-vertex and `2`-vertex (adjacent and opposite) `4`-cycle ear-extension principles for `Equiv.Perm.ThreeCyclesIn`.
3. **Bipartite coloring parity invariants and obstructions (`prop:sp_two_coloring_walk_parity`, `thm:sp_bipartite_parity_obstruction`)**: Proper `2`-colorings equate walk-length parity, shortest-path distance sign, and endpoint color equality, defining the bipartite sign-coloring invariant `SimpleGraph.Coloring.bipartiteSignInv`, confining `G.returnBlankSubgroup u₀` to `alternatingGroup V`, and obstructing opposite-sign same-blank configurations and isolated non-blank swaps.
4. **Alternating holonomy and two-component classification (`thm:sp_pivot_three_cycle_holonomy`, `thm:sp_two_component_classification`)**: `ThreeCyclesIn` and pivot `3`-cycle generation identify `G.returnBlankSubgroup u₀` with `alternatingGroup V ⊓ MulAction.stabilizer (Equiv.Perm V) u₀` (isomorphic via `SimpleGraph.returnBlankSubgroupMulEquivAltCompl` to `alternatingGroup {v : V // v ≠ u₀}`), propagate across walks to every vertex, yield the `List.TFAE` solvability equivalence (`SimpleGraph.slidingReachable_tfae`) and `Xor` swap dichotomy, and partition configurations into at most two classes (exactly two of size `|V|! / 2` whenever `3 ≤ Fintype.card V`).

**Main declarations**

- `SimpleGraph.returnBlankSubgroup`, `SimpleGraph.returnBlankSubgroup_def`, `SimpleGraph.mem_returnBlankSubgroup_iff`, `SimpleGraph.Walk.slidePerm_mem_returnBlankSubgroup`, `SimpleGraph.apply_eq_self_of_mem_returnBlankSubgroup`, `SimpleGraph.returnBlankSubgroup_le_stabilizer`, `SimpleGraph.returnBlankSubgroup_le_edgeSwapSubgroup`, `SimpleGraph.returnBlankSubgroup_mono`, `SimpleGraph.bot_returnBlankSubgroup`, `SimpleGraph.IsAcyclic.returnBlankSubgroup_eq_bot`, `SimpleGraph.Walk.conj_mem_returnBlankSubgroup_iff`, `SimpleGraph.Walk.map_conj_returnBlankSubgroup`, `SimpleGraph.Iso.permCongr_mem_returnBlankSubgroup_iff`, `SimpleGraph.Iso.map_returnBlankSubgroup`, `SimpleGraph.slidingReachable_and_eq_blank_iff_trans_symm_mem_returnBlankSubgroup`, `SimpleGraph.slidingReachable_iff_inv_mul_mem_returnBlankSubgroup`
- `SimpleGraph.fourCycle_threeCycle_mem_returnBlankSubgroup`, `SimpleGraph.swap_mul_swap_mem_returnBlankSubgroup_of_fourCycle`, `SimpleGraph.threeCyclesIn_returnBlankSubgroup_insert`, `SimpleGraph.threeCyclesIn_returnBlankSubgroup_insert_two`, `SimpleGraph.threeCyclesIn_returnBlankSubgroup_insert_two_opp`
- `SimpleGraph.Coloring.val_add_length_mod_two_eq`, `SimpleGraph.Coloring.even_length_iff_eq`, `SimpleGraph.Coloring.eq_iff_neg_one_pow_length`, `SimpleGraph.Coloring.eq_iff_neg_one_pow_dist`, `SimpleGraph.Walk.sign_slidePerm_eq_one_iff_coloring_eq`, `SimpleGraph.IsBipartite.even_length_of_closed_walk`, `SimpleGraph.IsBipartite.sign_slidePerm_of_closed`, `SimpleGraph.IsBipartite.returnBlankSubgroup_le_alternatingGroup`, `SimpleGraph.IsBipartite.returnBlankSubgroup_le_alternatingGroup_inf_stabilizer`, `SimpleGraph.Coloring.bipartiteSignInv`, `SimpleGraph.SlidingReachable.bipartiteSignInv_eq`, `SimpleGraph.SlidingReachable.sign_symm_trans_eq_one_iff_coloring_eq`, `SimpleGraph.SlidingReachable.sign_trans_symm_eq_one_iff_coloring_eq`, `SimpleGraph.SlidingReachable.sign_mul_inv_eq_one_iff_coloring_eq`, `SimpleGraph.SlidingReachable.sign_mul_inv_eq_neg_one_pow_dist`, `SimpleGraph.IsBipartite.not_slidingReachable_of_symm_blank_eq_of_sign_eq_neg`, `SimpleGraph.IsBipartite.not_slidingReachable_swap_trans`, `SimpleGraph.IsBipartite.not_slidingReachable_mul_swap`, `SimpleGraph.IsBipartite.not_slidingReachable_trans_swap`, `SimpleGraph.IsBipartite.not_slidingReachable_swap_mul`
- `SimpleGraph.mem_returnBlankSubgroup_iff_alt_and_fix_of_threeCycles`, `SimpleGraph.mem_returnBlankSubgroup_iff_alt_and_fix_of_pivot`, `SimpleGraph.returnBlankSubgroup_eq_alternatingGroup_inf_stabilizer_of_pivot`, `SimpleGraph.returnBlankSubgroupMulEquivAltCompl`, `SimpleGraph.mem_returnBlankSubgroup_iff_of_walk_alt`, `SimpleGraph.Preconnected.returnBlankSubgroup_eq_alternating_inf_stabilizer`, `SimpleGraph.slidingReachable_iff_sign_symm_trans_iff_coloring_eq_of_returnBlank`, `SimpleGraph.slidingReachable_iff_coloring_of_returnBlank`, `SimpleGraph.slidingReachable_iff_bipartiteSignInv_eq_of_returnBlank`, `SimpleGraph.slidingReachable_iff_sign_eq_pow_dist_of_returnBlank`, `SimpleGraph.slidingReachable_tfae`, `SimpleGraph.slidingReachable_one_iff_coloring_of_returnBlank`, `SimpleGraph.slidingReachable_one_iff_sign_eq_pow_dist_of_returnBlank`, `SimpleGraph.xor_slidingReachable_swap_mul`, `SimpleGraph.slidingReachable_or_swap_mul`, `SimpleGraph.slidingReachable_odd_iff_not_one_of_returnBlank`, `SimpleGraph.slidingReachable_one_or_odd_of_returnBlank`, `SimpleGraph.card_quotient_slidingSetoid_le_two`, `SimpleGraph.card_quotient_slidingSetoid_eq_two`, `SimpleGraph.two_mul_natCard_slidingReachable_eq_factorial_of_returnBlank`, `SimpleGraph.natCard_slidingReachable_eq_factorial_div_two_of_returnBlank`, `SimpleGraph.natCard_slidingReachable_one_of_returnBlank`, `SimpleGraph.natCard_slidingReachable_odd_of_returnBlank`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Return-blank holonomy subgroups, bipartite parity signs, and alternating group actions. (69 declarations; Wilson 1974; Kornhauser, Miller & Spirakis 1984; Archer 1999)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wilson 1974](https://doi.org/10.1016/0095-8956(74)90098-7), *Graph puzzles, homotopy, and the alternating group*; [Kornhauser, Miller & Spirakis 1984](https://doi.org/10.1109/sfcs.1984.715921), *Coordinating Pebble Motion On Graphs, The Diameter Of Permutation Groups, And Applications*; [Archer 1999](https://doi.org/10.1080/00029890.1999.12005124), *A Modern Treatment of the 15 Puzzle*


### Odd-Cycle Holonomy on Complete Graphs and Component Bipartiteness Characterizations

`PaperLib.Combinatorics.SlidingPuzzle.OddCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SlidingPuzzle/OddCycle.lean) · 36 public theorems · 3 definitions · 566 lines

This module develops the non-bipartite counterpart to `PaperLib.Combinatorics.SlidingPuzzle.Holonomy`: triangle odd-holonomy on `completeGraph V` (with universal reachability, single-component cardinality, and concrete `Fin 3` witnesses) and odd-cycle lollipop walks characterizing `G.returnBlankSubgroup u₀ ≤ alternatingGroup V` via bipartiteness of the connected component `{v : V | G.Reachable u₀ v}`:

1. **Triangle odd-holonomy and complete-graph universal reachability (`prop:sp_triangle_odd_holonomy`)**: For pairwise distinct `u₀, u₁, u₂ : V`, `SimpleGraph.completeGraphTriangleWalk` has length `3` and sliding permutation `Equiv.swap u₁ u₂` of sign `-1`; on any finite `V`, `(completeGraph V).returnBlankSubgroup u₀ = MulAction.stabilizer (Equiv.Perm V) u₀` (`SimpleGraph.returnBlankSubgroup_completeGraph_eq_stabilizer`), with carrier `{1, Equiv.swap u₁ u₂}` when `Fintype.card V = 3`, and every pair `C₁, C₂ : V ≃ T` is mutually reachable (`SimpleGraph.slidingReachable_completeGraph`), forming a single reachability component (`SimpleGraph.card_quotient_slidingSetoid_completeGraph`) of cardinality `(Fintype.card V)!` (`SimpleGraph.natCard_slidingReachable_completeGraph`).
2. **Odd-cycle lollipop walks and component-bipartiteness characterization (`thm:sp_nonbipartite_component_holonomy`)**: Concatenating `p : G.Walk u₀ v` with an odd closed walk `q : G.Walk v v` and `p.reverse` yields the closed lollipop walk `p.lollipop q : G.Walk u₀ u₀` of odd length `2 * p.length + q.length` and odd holonomy sign `-1`; on any finite simple graph `G`, `G.returnBlankSubgroup u₀ ≤ alternatingGroup V` holds if and only if `(G.induce {v : V | G.Reachable u₀ v}).IsBipartite` (`SimpleGraph.returnBlankSubgroup_le_alternatingGroup_iff_isBipartite_induce_reachable`), accompanied by a disconnected `Fin 4` component-separation witness.

**Main declarations**

- `SimpleGraph.completeGraphTriangleWalk`, `SimpleGraph.length_completeGraphTriangleWalk`, `SimpleGraph.slidePerm_completeGraphTriangleWalk`, `SimpleGraph.sign_slidePerm_completeGraphTriangleWalk`, `SimpleGraph.swap_mem_returnBlankSubgroup_completeGraph`, `SimpleGraph.not_returnBlankSubgroup_completeGraph_le_alternatingGroup`, `SimpleGraph.not_returnBlankSubgroup_completeGraph_le_alternatingGroup_of_card`, `SimpleGraph.slidingReachable_completeGraph_swap_trans`, `SimpleGraph.slidingReachable_completeGraph_trans_swap`, `SimpleGraph.returnBlankSubgroup_completeGraph_eq_stabilizer`, `SimpleGraph.coe_returnBlankSubgroup_completeGraph_of_card_three`, `SimpleGraph.slidingReachable_completeGraph`, `SimpleGraph.card_quotient_slidingSetoid_completeGraph`, `SimpleGraph.natCard_slidingReachable_completeGraph`
- `SimpleGraph.completeGraphFin3TriangleWalk`, `SimpleGraph.not_returnBlankSubgroup_completeGraph_fin3_le_alternatingGroup`, `SimpleGraph.slidingReachable_one_swap_completeGraph_fin3`, `SimpleGraph.slidingReachable_completeGraph_fin3`
- `SimpleGraph.Walk.lollipop`, `SimpleGraph.Walk.length_lollipop`, `SimpleGraph.Walk.odd_length_lollipop_iff`, `SimpleGraph.Walk.slidePerm_lollipop`, `SimpleGraph.Walk.sign_slidePerm_lollipop_eq_neg_one_of_odd`, `SimpleGraph.not_returnBlankSubgroup_le_alternatingGroup_of_reachable_odd_walk`, `SimpleGraph.isBipartite_induce_reachable_iff_forall_even_length`, `SimpleGraph.not_isBipartite_induce_reachable_iff_exists_odd_length`, `SimpleGraph.returnBlankSubgroup_le_alternatingGroup_iff_isBipartite_induce_reachable`, `SimpleGraph.isolatedZero_triangleFin4_component_bipartite_separation`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Odd-cycle lollipop walks and full symmetric group generation on non-bipartite graphs. (36 declarations; Wilson 1974; Kornhauser, Miller & Spirakis 1984; Archer 1999)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wilson 1974](https://doi.org/10.1016/0095-8956(74)90098-7), *Graph puzzles, homotopy, and the alternating group*; [Kornhauser, Miller & Spirakis 1984](https://doi.org/10.1109/sfcs.1984.715921), *Coordinating Pebble Motion On Graphs, The Diameter Of Permutation Groups, And Applications*; [Archer 1999](https://doi.org/10.1080/00029890.1999.12005124), *A Modern Treatment of the 15 Puzzle*


### Story–Johnson Sliding Puzzles on Finite Rectangular Grid Graphs

`PaperLib.Combinatorics.SlidingPuzzle.RectGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SlidingPuzzle/RectGrid.lean) · 24 public theorems · 4 definitions · 595 lines

Determines the return-blank holonomy subgroup and complete solvability and two-component classification for sliding-tile puzzles on `Combinatorics.Grid.rectGridGraph m n` and its row-major flattened counterpart `Combinatorics.Grid.flatRectGridGraph m n` for all `2 ≤ m` and `2 ≤ n`:

1. **Rectangular Grid Return-Blank Holonomy (`thm:sp_rect_grid_holonomy`)**: By `2`-row and row-by-row `4`-cycle induction via `Equiv.Perm.ThreeCyclesIn`, for all `2 ≤ m` and `2 ≤ n` and every base vertex `v₀`, the return-blank holonomy subgroups of `rectGridGraph m n` and `flatRectGridGraph m n` equal the full alternating point stabilizers `alternatingGroup _ ⊓ MulAction.stabilizer (Equiv.Perm _) v₀`.
2. **Story–Johnson Rectangular Grid Solvability and Two-Component Classification (`thm:sp_rect_grid_solvability`)**: Exact checkerboard coloring, bipartite sign-coloring invariant, Manhattan shortest-path distance, and `List.TFAE` reachability criteria on both `rectGridGraph m n` and `flatRectGridGraph m n`, partition into exactly two reachability classes (`card_quotient_slidingSetoid_* = 2`), and exact component cardinality `(m * n)! / 2` for both solvable and odd-swap orbits.

**Main declarations**

- `Combinatorics.Grid.mem_returnBlankSubgroup_rectGridGraph_iff`, `Combinatorics.Grid.returnBlankSubgroup_rectGridGraph_eq_alternating_inf_stabilizer`, `Combinatorics.Grid.mem_returnBlankSubgroup_flatRectGridGraph_iff`, `Combinatorics.Grid.returnBlankSubgroup_flatRectGridGraph_eq_alternating_inf_stabilizer`
- `Combinatorics.Grid.slidingReachable_rectGridGraph_iff_coloring`, `Combinatorics.Grid.slidingReachable_rectGridGraph_iff_sign_eq_pow_dist`, `Combinatorics.Grid.slidingReachable_rectGridGraph_tfae`, `Combinatorics.Grid.slidingReachable_rectGridGraph_one_iff_coloring`, `Combinatorics.Grid.slidingReachable_rectGridGraph_one_iff_sign_eq_pow_dist`, `Combinatorics.Grid.slidingReachable_rectGridGraph_odd_iff_not_one`, `Combinatorics.Grid.slidingReachable_rectGridGraph_one_or_odd`, `Combinatorics.Grid.card_quotient_slidingSetoid_rectGridGraph`, `Combinatorics.Grid.card_slidingReachable_rectGridGraph_one`, `Combinatorics.Grid.card_slidingReachable_rectGridGraph_odd`
- `Combinatorics.Grid.slidingReachable_flatRectGridGraph_iff_coloring`, `Combinatorics.Grid.slidingReachable_flatRectGridGraph_iff_sign_eq_pow_dist`, `Combinatorics.Grid.slidingReachable_flatRectGridGraph_tfae`, `Combinatorics.Grid.slidingReachable_flatRectGridGraph_one_iff_coloring`, `Combinatorics.Grid.slidingReachable_flatRectGridGraph_one_iff_sign_eq_pow_dist`, `Combinatorics.Grid.slidingReachable_flatRectGridGraph_odd_iff_not_one`, `Combinatorics.Grid.slidingReachable_flatRectGridGraph_one_or_odd`, `Combinatorics.Grid.card_quotient_slidingSetoid_flatRectGridGraph`, `Combinatorics.Grid.card_slidingReachable_flatRectGridGraph_one`, `Combinatorics.Grid.card_slidingReachable_flatRectGridGraph_odd`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Rectangular grid sliding puzzles, checkerboard parity invariants, and alternating holonomy. (24 declarations; Wilson 1974; Kornhauser, Miller & Spirakis 1984; Archer 1999)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wilson 1974](https://doi.org/10.1016/0095-8956(74)90098-7), *Graph puzzles, homotopy, and the alternating group*; [Kornhauser, Miller & Spirakis 1984](https://doi.org/10.1109/sfcs.1984.715921), *Coordinating Pebble Motion On Graphs, The Diameter Of Permutation Groups, And Applications*; [Archer 1999](https://doi.org/10.1080/00029890.1999.12005124), *A Modern Treatment of the 15 Puzzle*


### Three-Cycle Closure, Pivot Generation, and Alternating Stabilizers

`PaperLib.Combinatorics.SlidingPuzzle.ThreeCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SlidingPuzzle/ThreeCycle.lean) · 29 public theorems · 2 definitions · 533 lines

This module develops general permutation-group algebra for `3`-cycles `Equiv.swap a b * Equiv.swap b c`, the `Equiv.Perm.ThreeCyclesIn` closure predicate (with triple, pivot, and one- and two-vertex extension criteria), pivot generation of alternating subgroups, support-localized alternating characterization, existence of odd point-fixing permutations, and the canonical isomorphism between the point-stabilizer alternating subgroup and `alternatingGroup {x : α // x ≠ u₀}`.

**Main declarations**

- `Equiv.Perm.threeCycle_rot_left`, `Equiv.Perm.threeCycle_rot_right`, `Equiv.Perm.threeCycle_inv_eq`, `Equiv.Perm.threeCycle_cube_eq_one`, `Equiv.Perm.threeCycle_ne_one`, `Equiv.Perm.orderOf_threeCycle`, `Equiv.Perm.conj_threeCycle`, `Equiv.Perm.ofSubtype_threeCycle`: cyclic rotation, inversion, order-three, conjugation, and subtype-extension identities for `3`-cycles.
- `Equiv.Perm.threeCycle_four_point_eq`, `Equiv.Perm.threeCycle_pivot_snd_eq`, `Equiv.Perm.threeCycle_pivot_fst_eq`, `Equiv.Perm.threeCycle_prod_mem_of_pivot`: four-point and pivot reduction formulas generating all `3`-cycles supported in a predicate `P`.
- `Equiv.Perm.ThreeCyclesIn`, `Equiv.Perm.ThreeCyclesIn.mono`, `Equiv.Perm.ThreeCyclesIn.mono_subgroup`, `Equiv.Perm.ThreeCyclesIn.of_triple`, `Equiv.Perm.threeCyclesIn_of_pivot`, `Equiv.Perm.ThreeCyclesIn.insert_of_mem_threeCycle`, `Equiv.Perm.ThreeCyclesIn.insert_two_of_mem_threeCycle`: `3`-cycle closure predicate and inductive extension lemmas.
- `Equiv.Perm.ThreeCyclesIn.mem_of_alternatingGroup_support_subset`, `Equiv.Perm.ThreeCyclesIn.mem_of_alternatingGroup_fix`, `Equiv.Perm.forall_alt_support_subset_mem_iff_threeCycles`, `Equiv.Perm.alternatingGroup_subset_of_pivot`, `Equiv.Perm.closure_pivotThreeCycles_eq_alternatingGroup`: alternating-group generation from `3`-cycles and pivot families.
- `Equiv.Perm.exists_sign_eq_neg_one_fix_iff_three_le_card`: existence of an odd permutation fixing a point `v₀` iff `3 ≤ Fintype.card α`.
- `Equiv.Perm.alternatingInfStabilizerMulEquiv`: canonical multiplicative isomorphism `↥(alternatingGroup α ⊓ MulAction.stabilizer (Equiv.Perm α) u₀) ≃*` `alternatingGroup {x // x ≠ u₀}`.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Three-cycle generation of the alternating group inside point-stabilizers. (29 declarations; Wilson 1974; Kornhauser, Miller & Spirakis 1984; Archer 1999)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wilson 1974](https://doi.org/10.1016/0095-8956(74)90098-7), *Graph puzzles, homotopy, and the alternating group*; [Kornhauser, Miller & Spirakis 1984](https://doi.org/10.1109/sfcs.1984.715921), *Coordinating Pebble Motion On Graphs, The Diameter Of Permutation Groups, And Applications*; [Archer 1999](https://doi.org/10.1080/00029890.1999.12005124), *A Modern Treatment of the 15 Puzzle*


### Tight Corners and Trimmed-Board Component Counting

`PaperLib.Combinatorics.SlidingPuzzle.TightCorner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SlidingPuzzle/TightCorner.lean) · 35 public theorems · 15 definitions · 1,221 lines

Reusable tight-corner invariance, excursion elimination, and trimmed-board component counting for two-hole triangular-slide puzzles on arbitrary simple graphs `G : SimpleGraph V`.

**Main declarations**

- `SimpleGraph.IsTightCorner`, `SimpleGraph.tightCornerSet`, `SimpleGraph.trimmedGraph`, `SimpleGraph.trimmedGraphIso`, `SimpleGraph.tightCorners`, `SimpleGraph.trimmedFinset`, `SimpleGraph.isTightCorner_iff_degree_two`, `SimpleGraph.IsTightCorner.eq_or_eq_of_adj`, `SimpleGraph.IsTightCorner.exists_unique_triangle`, `SimpleGraph.IsTightCorner.of_iso`
- `SimpleGraph.IsTightCorner.reachable_invariant`, `SimpleGraph.IsTightCorner.reachable_invariant_detail`, `SimpleGraph.IsTightCorner.reachable_eq_or_notMem_range`, `SimpleGraph.IsTriSlideStepChain`, `SimpleGraph.triSlideReachable_iff_exists_isTriSlideStepChain`, `SimpleGraph.tightCorner_mem_iff_of_triSlideReachable`, `SimpleGraph.TriSlideReachable.trimmedGraph`
- `SimpleGraph.triNonIsolatedComponentsEquivTrimmedSigma`, `SimpleGraph.triNonIsolatedComponentsEquivTrimmed`, `SimpleGraph.triNonIsolatedComponentsEquivTrimmedFin`, `SimpleGraph.card_triNonIsolatedComponents_eq_of_tightCorners`, `SimpleGraph.card_triNonIsolatedComponents_eq_of_tightCorners_card`, `SimpleGraph.card_triNonIsolatedComponents_eq_of_tightCorners_fin`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Tight corners, graph trimming, and isomorphism invariance of puzzle holonomy. (35 declarations; Wilson 1974; Kornhauser, Miller & Spirakis 1984)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wilson 1974](https://doi.org/10.1016/0095-8956(74)90098-7), *Graph puzzles, homotopy, and the alternating group*; [Kornhauser, Miller & Spirakis 1984](https://doi.org/10.1109/sfcs.1984.715921), *Coordinating Pebble Motion On Graphs, The Diameter Of Permutation Groups, And Applications*


### Parity Invariants and One-Triangle Obstructions for Triangular-Slide Puzzles

`PaperLib.Combinatorics.SlidingPuzzle.TriangularParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SlidingPuzzle/TriangularParity.lean) · 19 public theorems · 4 definitions · 854 lines

This module develops weak and strong parity invariants for multi-hole triangular-slide puzzles, proves the universal two-hole weak parity theorem on graphs admitting a homomorphism into `SimpleGraph.triangularLatticeGraph`, establishes the one-triangle (tight-corner) obstruction under strong parity, and specializes two-hole weak parity to `Combinatorics.Grid.hexBoardGraph` and `Combinatorics.Grid.triangulatedGridGraph`.

**Main declarations**

- `SimpleGraph.HasTriWeakParity`, `SimpleGraph.hasTriWeakParity_def`, `SimpleGraph.hasTriWeakParity_iff`, `SimpleGraph.hasTriWeakParity_iff_triPermAct`, `SimpleGraph.HasTriWeakParity.mono`, `SimpleGraph.HasTriWeakParity.of_graphIso`, `SimpleGraph.HasTriWeakParity.of_tileEquiv`: weak parity property for triangular-slide puzzles.
- `SimpleGraph.HasTriStrongParity`, `SimpleGraph.hasTriStrongParity_def`, `SimpleGraph.hasTriStrongParity_iff`, `SimpleGraph.hasTriStrongParity_of_weak_of_card_eq_two`, `SimpleGraph.HasTriStrongParity.of_graphIso`, `SimpleGraph.HasTriStrongParity.of_tileEquiv`, `SimpleGraph.hasTriStrongParity_iff_holeReachable_and_alt`, `SimpleGraph.HasTriStrongParity.reach_iff_of_range_eq`: strong parity property, equivalence with hole-reachability plus alternating-group transitivity, and solvability criterion.
- `SimpleGraph.hasTriWeakParity_of_hom_triangularLattice`: universal two-hole weak parity on graphs admitting a homomorphism into `SimpleGraph.triangularLatticeGraph`.
- `SimpleGraph.oneTriangle_invariant`, `SimpleGraph.exists_two_triangles_of_hasTriStrongParity`: one-triangle tile-trapping invariant and necessity of at least two triangles per vertex for two-hole strong parity when $|V| \ge 5$.
- `Combinatorics.Grid.hexBoard_hasTriWeakParity`, `Combinatorics.Grid.hexBoard_hasTriWeakParity_fin`, `Combinatorics.Grid.triangulatedGridGraph_hasTriWeakParity`: two-hole weak parity on finite hexagonal boards and triangulated grids.

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Weak and strong parity invariants for triangular-slide graph puzzles. (19 declarations; Wilson 1974; Kornhauser, Miller & Spirakis 1984)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wilson 1974](https://doi.org/10.1016/0095-8956(74)90098-7), *Graph puzzles, homotopy, and the alternating group*; [Kornhauser, Miller & Spirakis 1984](https://doi.org/10.1109/sfcs.1984.715921), *Coordinating Pebble Motion On Graphs, The Diameter Of Permutation Groups, And Applications*


### Multi-Hole Triangular-Slide Puzzles on Simple Graphs

`PaperLib.Combinatorics.SlidingPuzzle.TriangularSlide` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SlidingPuzzle/TriangularSlide.lean) · 104 public theorems · 20 definitions · 1,114 lines

Flags: 3 formalization caveats

Reusable theory of multi-hole triangular-slide puzzles on arbitrary simple graphs `G : SimpleGraph V`. Configurations placing tiles `T` injectively onto `V` are modeled as embeddings `C : T ↪ V` with holes `V \ Set.range C`.

**Main declarations**

- `SimpleGraph.IsTriSlideStep`, `SimpleGraph.triSlidePuzzleGraph`, `SimpleGraph.TriSlideReachable`, `SimpleGraph.triPermAct`, `SimpleGraph.triPermIso`, `SimpleGraph.triSlideGraphIso`, `SimpleGraph.triSlideTileIso`, `SimpleGraph.triPermBetween`, `SimpleGraph.TriSlideReachable.of_conj`, `SimpleGraph.triSlideReachable_triPermAct_iff`, `SimpleGraph.restrictSubboard`, `SimpleGraph.liftSubboard`, `SimpleGraph.restrictEmbedding`, `SimpleGraph.liftEmbedding`, `SimpleGraph.IsTriSlideStep.liftSubboard`, `SimpleGraph.TriSlideReachable.liftSubboard`, `SimpleGraph.TriSlideReachable.of_embedding`, `SimpleGraph.IsTriIsolated`, `SimpleGraph.IsTriNonIsolated`, `SimpleGraph.triNonIsolatedComponents`, `SimpleGraph.IsTriNonIsolated.of_triSlideReachable`, `SimpleGraph.mem_triNonIsolatedComponents_iff_nontrivial`, `SimpleGraph.IsTriMaximallyConnected`, `SimpleGraph.isTriMaximallyConnected_iff_natCard_eq_one`, `SimpleGraph.isTriMaximallyConnected_of_holeTransitive_and_perm`, `SimpleGraph.isTriMaximallyConnected_of_holeTransitive_and_swap`, `SimpleGraph.IsTriMaximallyConnected.of_option`, `SimpleGraph.IsTriMaximallyConnected.of_card_le`, `SimpleGraph.triComponentIsoOfSameRange`, `SimpleGraph.card_triNonIsolatedComponents_mul_eq_factorial`, `SimpleGraph.card_triNonIsolatedComponents_eq_factorial_div`, `SimpleGraph.triComponentDiameter`, `SimpleGraph.triGodsNumber`, `SimpleGraph.triBfsDepth`, `SimpleGraph.triGodsNumber_le_two_mul_triBfsDepth_of_iso`, `SimpleGraph.triGodsNumber_le_two_mul_triBfsDepth_of_meet_range`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Triangular-slide puzzle configurations, component diameter, and BFS depth. (104 declarations; Wilson 1974; Kornhauser, Miller & Spirakis 1984)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wilson 1974](https://doi.org/10.1016/0095-8956(74)90098-7), *Graph puzzles, homotopy, and the alternating group*; [Kornhauser, Miller & Spirakis 1984](https://doi.org/10.1109/sfcs.1984.715921), *Coordinating Pebble Motion On Graphs, The Diameter Of Permutation Groups, And Applications*


### Walk-Induced Sliding Permutations and Trajectory Transport

`PaperLib.Combinatorics.SlidingPuzzle.Walk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SlidingPuzzle/Walk.lean) · 38 public theorems · 2 definitions · 519 lines

This module associates a vertex permutation `w.slidePerm : Equiv.Perm V` and a configuration transport `w.slideEquiv : (V ≃ T) → (V ≃ T)` to every walk `w : G.Walk u v` in a simple graph `G : SimpleGraph V`. It establishes exact equivalence between multi-step sliding reachability and walk transport, step-count matching with minimum walk length, acyclic walk reduction to simple paths, blank-transposition factorizations, 4-cycle sliding formulas, and non-uniqueness of solving walks via empty-tile backtracking.

**Main declarations**

- `SimpleGraph.Walk.slidePerm`, `SimpleGraph.Walk.slidePerm_nil`, `SimpleGraph.Walk.slidePerm_cons`, `SimpleGraph.Walk.slidePerm_append`, `SimpleGraph.Walk.slidePerm_copy`, `SimpleGraph.Walk.slidePerm_reverse`, `SimpleGraph.Walk.slidePerm_map_iso`, `SimpleGraph.Walk.slidePerm_terminal`, `SimpleGraph.Walk.slidePerm_symm_initial`, `SimpleGraph.Walk.slidePerm_apply_of_notMem_support`, `SimpleGraph.Walk.slidePerm_mem_of_support_subset`, `SimpleGraph.Walk.sign_slidePerm`, `SimpleGraph.Walk.slidePerm_fourCycle`: functorial algebra, support localization, sign formula, and 4-cycle evaluation of walk-induced sliding permutations.
- `SimpleGraph.IsAcyclic.walk_slidePerm_eq_toPath`: in an acyclic graph, every walk induces the same sliding permutation as its reduced simple path `w.toPath`.
- `SimpleGraph.Walk.slideEquiv`, `SimpleGraph.Walk.slidingReachable_slideEquiv`, `SimpleGraph.slidingReachable_iff_exists_walk`, `SimpleGraph.slidingReachable_iff_exists_walk_to`, `SimpleGraph.posOfLabelReachable_iff_exists_walk`: walk characterization of sliding reachability in both label-at-position and position-of-label conventions.
- `SimpleGraph.exists_isSlidingStepChain_length_iff_exists_walk_length`, `SimpleGraph.isLeast_stepChainLengths_sInf_walkLengths`: exact step-count and minimum step-count correspondence between legal step chains and blank walks.
- `SimpleGraph.SlidingReachable.exists_walk_and_list_swap_blank_trans`, `SimpleGraph.SlidingReachable.exists_walk_and_list_swap_blank_mul`: blank-tile transposition factorizations for heterogeneous (`V ≃ T`) and homogeneous (`Equiv.Perm V`) trajectories.
- `SimpleGraph.Walk.exists_ne_walk_slidePerm_eq`, `SimpleGraph.Walk.exists_ne_walk_slideEquiv_eq`, `SimpleGraph.exists_two_walks_slideEquiv_eq_of_slidingReachable`: non-uniqueness of sliding walks whenever the terminal vertex has a neighbor (empty-tile backtracking).

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Graph walk concatenation, reversal, and induced sliding-tile permutations. (38 declarations; Wilson 1974; Kornhauser, Miller & Spirakis 1984)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wilson 1974](https://doi.org/10.1016/0095-8956(74)90098-7), *Graph puzzles, homotopy, and the alternating group*; [Kornhauser, Miller & Spirakis 1984](https://doi.org/10.1109/sfcs.1984.715921), *Coordinating Pebble Motion On Graphs, The Diameter Of Permutation Groups, And Applications*


### Concrete Non-Vacuity and Hypothesis-Separation Witnesses for Graph Sliding Puzzles

`PaperLib.Combinatorics.SlidingPuzzle.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SlidingPuzzle/Witnesses.lean) · 56 public theorems · 3 definitions · 876 lines

This module gathers concrete finite-graph non-vacuity, non-tautology, and hypothesis-separation witnesses corresponding:

1. **Positive and negative witnesses for `Equiv.Perm.ThreeCyclesIn` on `Fin 4` (`prop:sp_witnesses_c4(1)`)**:
- `Equiv.Perm.threeCyclesIn_alternatingGroup_fin_four`, `Equiv.Perm.not_threeCyclesIn_bot_fin_four`.
2. **Concrete non-vacuity and non-tautology witnesses on `cycleGraph 4` (`prop:sp_witnesses_c4(2)`)**:
- Concrete statements directly on `SimpleGraph.cycleGraph 4`: `SimpleGraph.cycleGraph_four_isBipartite`, `SimpleGraph.isSlidingStep_cycleGraph_four`, `SimpleGraph.not_isSlidingStep_cycleGraph_four`, `SimpleGraph.slidingReachable_cycleGraph_four_ne`, `SimpleGraph.not_slidingReachable_cycleGraph_four`, `SimpleGraph.threeCycle_mem_returnBlankSubgroup_cycleGraph_four`, `SimpleGraph.notMem_returnBlankSubgroup_swap_cycleGraph_four`, `SimpleGraph.returnBlankSubgroup_cycleGraph_four_eq_alt`, `SimpleGraph.isPosOfLabelStep_cycleGraph_four`, `SimpleGraph.not_isPosOfLabelStep_cycleGraph_four`, `SimpleGraph.posOfLabelReachable_cycleGraph_four_ne`, `SimpleGraph.not_posOfLabelReachable_cycleGraph_four`,
- Together with their existential `Fin 4` corollaries (`SimpleGraph.exists_isSlidingStep_fin4`, etc.).
3. **Hypothesis-separation witnesses (`P₄`, `K₃`, `C₅`, pan graph, `C₆`, and `K₂ ⊔ K₂`) (`prop:sp_witnesses_separation`)**:
- `Combinatorics.Grid.exists_even_not_mem_returnBlankSubgroup_path_four`: sharpness of $2 \le m, 2 \le n$ on `rectGridGraph 1 4`.
- `Combinatorics.Grid.exists_odd_mem_returnBlankSubgroup_completeGraph_three`: odd holonomy on non-bipartite $K_3$.
- `Combinatorics.Grid.exists_odd_mem_returnBlankSubgroup_cycleGraph_five`: odd $4$-cycle holonomy on $C_5$.
- `SimpleGraph.panGraphFive`, `SimpleGraph.connected_panGraphFive`, `SimpleGraph.isBipartite_panGraphFive`, `SimpleGraph.fourCycle_mem_returnBlankSubgroup_panGraphFive`, `SimpleGraph.threeCycle_notMem_returnBlankSubgroup_panGraphFive`, and `Combinatorics.Grid.exists_even_not_mem_returnBlankSubgroup_panGraph_five`: sharpness of ear-extension cut-vertex absence even when $|S| \ge 3$ and a $4$-cycle is present, on the $5$-vertex pan graph.
- `Combinatorics.Grid.exists_even_not_mem_returnBlankSubgroup_cycleGraph_six`: sharpness beyond $2$-connectivity and bipartiteness on $C_6$.
- `SimpleGraph.k2DisjointK2`, `SimpleGraph.not_connected_k2DisjointK2`, `SimpleGraph.isBipartite_k2DisjointK2`, `SimpleGraph.bipartiteSignInv_eq_one_k2DisjointK2`, `SimpleGraph.not_slidingReachable_k2DisjointK2`, and `Combinatorics.Grid.exists_disconnected_bipartite_unreachable_even`: sharpness of connectedness on $K_2 \sqcup K_2$.
4. **Concrete rectangular grid witnesses (`rectGridGraph 2 2` and `flatRectGridGraph 3 3`) (`prop:sp_witnesses_grid`)**:
- Single-step legal vs. diagonal/row-wrap illegal moves, multi-step reachability of row-wrap moves, $8$-puzzle solvability/unsolvability, and exact component counts (`12` and `181440`).

**Main declarations**

- `Equiv.Perm.threeCyclesIn_alternatingGroup_fin_four`, `Equiv.Perm.not_threeCyclesIn_bot_fin_four`
- `SimpleGraph.cycleGraph_four_isBipartite`, `SimpleGraph.isSlidingStep_cycleGraph_four`, `SimpleGraph.not_isSlidingStep_cycleGraph_four`, `SimpleGraph.slidingReachable_cycleGraph_four_ne`, `SimpleGraph.not_slidingReachable_cycleGraph_four`, `SimpleGraph.threeCycle_mem_returnBlankSubgroup_cycleGraph_four`, `SimpleGraph.notMem_returnBlankSubgroup_swap_cycleGraph_four`, `SimpleGraph.returnBlankSubgroup_cycleGraph_four_eq_alt`, `SimpleGraph.isPosOfLabelStep_cycleGraph_four`, `SimpleGraph.not_isPosOfLabelStep_cycleGraph_four`, `SimpleGraph.posOfLabelReachable_cycleGraph_four_ne`, `SimpleGraph.not_posOfLabelReachable_cycleGraph_four`
- `SimpleGraph.exists_isSlidingStep_fin4`, `SimpleGraph.exists_not_isSlidingStep_fin4`, `SimpleGraph.exists_slidingReachable_ne_fin4`, `SimpleGraph.exists_not_slidingReachable_fin4`, `SimpleGraph.exists_isPosOfLabelStep_fin4`, `SimpleGraph.exists_not_isPosOfLabelStep_fin4`, `SimpleGraph.exists_posOfLabelReachable_ne_fin4`, `SimpleGraph.exists_not_posOfLabelReachable_fin4`, `SimpleGraph.exists_nontrivial_mem_returnBlankSubgroup_fin4`, `SimpleGraph.exists_notMem_returnBlankSubgroup_fix_fin4`, `SimpleGraph.exists_connected_isBipartite_returnBlankSubgroup_eq_alt_fin4`
- `SimpleGraph.panGraphFive`, `SimpleGraph.panGraphFive_def`, `SimpleGraph.connected_panGraphFive`, `SimpleGraph.isBipartite_panGraphFive`, `SimpleGraph.fourCycle_mem_returnBlankSubgroup_panGraphFive`, `SimpleGraph.threeCycle_notMem_returnBlankSubgroup_panGraphFive`, `SimpleGraph.k2DisjointK2`, `SimpleGraph.k2DisjointK2_def`, `SimpleGraph.not_connected_k2DisjointK2`, `SimpleGraph.isBipartite_k2DisjointK2`, `SimpleGraph.bipartiteSignInv_eq_one_k2DisjointK2`, `SimpleGraph.not_slidingReachable_k2DisjointK2`
- `Combinatorics.Grid.exists_even_not_mem_returnBlankSubgroup_path_four`, `Combinatorics.Grid.exists_odd_mem_returnBlankSubgroup_completeGraph_three`, `Combinatorics.Grid.exists_odd_mem_returnBlankSubgroup_cycleGraph_five`, `Combinatorics.Grid.exists_even_not_mem_returnBlankSubgroup_panGraph_five`, `Combinatorics.Grid.exists_even_not_mem_returnBlankSubgroup_cycleGraph_six`, `Combinatorics.Grid.exists_disconnected_bipartite_unreachable_even`
- `Combinatorics.Grid.isSlidingStep_rectGridGraph_two_two`, `Combinatorics.Grid.not_isSlidingStep_diag_rectGridGraph_two_two`, `Combinatorics.Grid.slidingReachable_threeCycle_rectGridGraph_two_two`, `Combinatorics.Grid.not_slidingReachable_swap_rectGridGraph_two_two`, `Combinatorics.Grid.not_slidingReachable_diag_rectGridGraph_two_two`, `Combinatorics.Grid.slidingReachable_diag_swap_rectGridGraph_two_two`, `Combinatorics.Grid.card_slidingReachable_rectGridGraph_two_two_one`, `Combinatorics.Grid.isSlidingStep_flatRectGridGraph_three_three`, `Combinatorics.Grid.not_isSlidingStep_rowWrap_flatRectGridGraph_three_three`, `Combinatorics.Grid.slidingReachable_rowWrap_flatRectGridGraph_three_three`, `Combinatorics.Grid.slidingReachable_threeCycle_flatRectGridGraph_three_three`, `Combinatorics.Grid.not_slidingReachable_swap_flatRectGridGraph_three_three`, `Combinatorics.Grid.not_slidingReachable_corner_flatRectGridGraph_three_three`, `Combinatorics.Grid.slidingReachable_corner_swap_flatRectGridGraph_three_three`, `Combinatorics.Grid.card_slidingReachable_flatRectGridGraph_three_three_one`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for Concrete sliding-puzzle exceptions on cycles, pan graphs, and theta graphs. (56 declarations; Wilson 1974; Kornhauser, Miller & Spirakis 1984)

**Sources**: [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Wilson 1974](https://doi.org/10.1016/0095-8956(74)90098-7), *Graph puzzles, homotopy, and the alternating group*; [Kornhauser, Miller & Spirakis 1984](https://doi.org/10.1109/sfcs.1984.715921), *Coordinating Pebble Motion On Graphs, The Diameter Of Permutation Groups, And Applications*


