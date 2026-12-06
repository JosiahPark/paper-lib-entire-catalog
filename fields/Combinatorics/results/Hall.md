# Hall

Area `PaperLib.Combinatorics.Hall` of DeepMind's PaperLib: 10 modules, 350 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BipartiteMatching` | 17 | Bipartite Matchings and $1$-to-$1$ Master Maps with Bounded-Outlier Degrees |
| `BlockTriangular` | 97 | Block Triangularization and Strong Hall Irreducibility of Bipartite Matchings |
| `CommonRepresentatives` | 14 | Systems of Distinct and Common Representatives |
| `CriticalSet` | 62 | Critical Sets, Submodularity, and Complementary Slackness for Hall Deficiency |
| `DisjointSubfamily` | 22 | Simultaneous Proportional Disjoint Subfamily Selection |
| `LinearTransversal` | 9 | Rado's Linear Transversal Theorem and Dual Intersection Enlargement |
| `MasterMap` | 62 | Capacitated and $1$-to-$r$ Master Maps via Hall's Marriage Theorem |
| `MultigraphMatching` | 33 | Bipartite Multigraph Matchings, Hall–König Duality, and Frobenius's Theorem |
| `Multiplicity` | 25 | Hall's Marriage Theorem with Multiplicities |
| `Permutation` | 9 | Hall's Marriage Theorem for Permutations and Pinned Matchings |

### Bipartite Matchings and $1$-to-$1$ Master Maps with Bounded-Outlier Degrees

`PaperLib.Combinatorics.Hall.BipartiteMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Hall/BipartiteMatching.lean) · 17 public theorems · 2 definitions · 526 lines

Specializing the uniform $1$-to-$r$ master maps of `PaperLib.Combinatorics.Hall.MasterMap` to $r = 1$ yields injective adjacency assignments from a finite source set `U` into a finite target set `W`. When `U` and `W` are disjoint, these $1$-to-$1$ master maps correspond precisely to matchings `M : G.Subgraph` covering `U` whose vertices lie in `U ∪ W` and whose edges run between `U` and `W`. When `G` is bipartite with parts `U` and `W` (`G.IsBipartiteWith (U : Set V) (W : Set V)`), every matching has edges only between `U` and `W` and support inside `U ∪ W`, recovering Hall's bipartite matching theorem (`|S| ≤ #(G.neighborsIn W S)` for all `S ⊆ U`) without any `[Fintype V]` assumption.

**Main declarations**

- `SimpleGraph.isOneToRMasterMap_one_iff`, `SimpleGraph.IsOneToRMasterMap.injOn_of_one`, `SimpleGraph.isOneToRMasterMap_one_of_injOn`: characterization of $1$-to-$1$ master maps via `Set.InjOn`.
- `SimpleGraph.exists_isOneToRMasterMap_one_iff_exists_isMatching_of_disjoint`: equivalence with bipartite matchings `M : G.Subgraph` covering `U` inside `U ∪ W` when `Disjoint U W`.
- `SimpleGraph.IsBipartiteWith.exists_isMatching_iff_exists_isOneToRMasterMap_one`, `SimpleGraph.IsBipartiteWith.exists_isMatching_iff_hall`: bipartite matching equivalences and Hall's marriage theorem for `IsBipartiteWith`.
- `SimpleGraph.exists_isOneToRMasterMap_one_of_subsingleton_outlier`, `SimpleGraph.exists_isOneToRMasterMap_one_of_one_outlier`: bounded-outlier existence theorems for $1$-to-$1$ master maps over an arbitrary vertex type.
- `SimpleGraph.IsBipartiteWith.exists_isMatching_of_subsingleton_outlier`, `SimpleGraph.IsBipartiteWith.exists_isMatching_of_one_outlier`, `SimpleGraph.IsBipartiteWith.exists_isMatching_of_degree_le`: bipartite matching corollaries in terms of `G.degree`.
- `SimpleGraph.outlierPositiveGraph`, `SimpleGraph.exists_isMatching_outlierPositiveGraph`, `SimpleGraph.outlierSharpnessGraph`, `SimpleGraph.not_exists_isMatching_outlierSharpnessGraph`: concrete `Fin 6` realization at `p = 2` (`2 * p - 1 = 3`) and `Fin 7` sharpness witness showing `2 * p = 4` fails.

**Literature-linked results**

- *theorem, close match* — Identifies injective master maps with bipartite matchings, recovers Hall's marriage theorem for displayed bipartitions without global finiteness, and proves matching existence with a single bounded-degree target outlier together with sharpness witnesses. (17 declarations; Hall 1935; Dulmage & Mendelsohn 1958)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*


### Block Triangularization and Strong Hall Irreducibility of Bipartite Matchings

`PaperLib.Combinatorics.Hall.BlockTriangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Hall/BlockTriangular.lean) · 97 public theorems · 16 definitions · 1,180 lines

Given a bipartite incidence relation `R : A → B → Prop` between columns/variables `A` and rows/constraints `B` together with a bijection `μ : A ≃ B` (typically a perfect matching `Digraph.IsPerfectMatchingFor R μ`, meaning `∀ a, R a (μ a)`), the Dulmage–Mendelsohn / Duff–Reid–Pothen–Fan block triangularization projects `(R, μ)` onto a directed graph on `A` and decomposes the matched edges along the condensation of its strongly connected components:

1. **Duff–Reid projection digraph and matching invariance (`Digraph.bipartiteProject`)**: `(bipartiteProject R μ).Adj a₁ a₂ ↔ R a₁ (μ a₂)` is reflexive if and only if `μ` is a perfect matching for `R`, commutes with subset restriction (`bipartiteProject_restrictRel_eq_induce`) and transpose duality (`bipartiteProject_flip_symm`), and—when `[Finite A]` and `μ₁, μ₂` are both perfect matchings for `R`—has matching-invariant reflexive-transitive reachability (`reflTransGen_bipartiteProject_eq`) and canonically order-isomorphic strongly connected component posets (`bipartiteProjectSCCOrderIso`).
2. **Condensation topological ordering and `Digraph.blockTriangularize`**: On finite `A`, compressing `bipartiteProject R μ` onto its acyclic condensation yields a canonical topological numbering `sccTopOrder R μ` (`sccIdx R μ`) and an ordered edge-block partition `blockTriangularize R μ : List (Finset (A × B))` satisfying exact length, matching invariance of block count, nonemptiness, pairwise disjointness, cardinality sum, union, inter-block lower triangularity (`not_rel_of_lt_blockTriangularize`), and `Matrix.BlockTriangular` on `M.submatrix μ id` (`Matrix.blockTriangular_submatrix_bipartiteProject`).
3. **Strong Hall Property and block irreducibility (`Digraph.HasStrongHallProperty`)**: Strict neighborhood expansion `S.ncard < {b | ∃ a ∈ S, R a b}.ncard` on nonempty proper subsets `S ⊂ A` is equivalent (given `[Finite A]` and a perfect matching `μ`) to strong connectivity of `bipartiteProject R μ` (`isStronglyConnected_bipartiteProject_iff_hasStrongHallProperty`) and, on nonempty finite `A`, to `(blockTriangularize R μ).length = 1`. Restricting `(R, μ)` to any component `C : (bipartiteProject R μ).SCC` or any edge block `T ∈ blockTriangularize R μ` yields a strongly connected projection digraph, Strong Hall irreducibility, and idempotence `(blockTriangularize ...).length = 1`.
4. **Lower-triangular permutation criterion and diagonal matching uniqueness**: Any lower-triangular pair of bijections `(eA, eB)` uniquely pins every perfect matching onto the diagonal (`apply_eq_of_isPerfectMatchingFor_of_not_rel`), and existence of such `(eA, eB)` is equivalent to all SCCs (equivalently all blocks in `blockTriangularize R μ`) having size `1`, or `(blockTriangularize R μ).length = Fintype.card A` (`tfae_exists_lowerTriangular_equiv`).
5. **Benchmarks on `Fin 3`**: `lowerTriangularRelFinThree` decomposes into `3` singleton blocks and fails `HasStrongHallProperty`, whereas `cyclicRelFinThree` satisfies `HasStrongHallProperty`, forms `1` irreducible block of size `3`, admits multiple perfect matchings, and admits no lower-triangular permutation.

**Main declarations**

- `Digraph.IsPerfectMatchingFor`, `Digraph.bipartiteProject`, `Digraph.restrictRel`, `Digraph.restrictMatching`, `Digraph.finsetRestrictMatching`, `Digraph.isReflexive_bipartiteProject_iff`, `Digraph.bipartiteProject_restrictRel_eq_induce`, `Digraph.bipartiteProject_flip_symm`, `Digraph.reflTransGen_bipartiteProject_eq`, `Digraph.toSCC_bipartiteProject_le_iff`, `Digraph.toSCC_bipartiteProject_eq_iff`, `Digraph.bipartiteProjectSCCOrderIso`
- `Digraph.instFintypeSCC` (scoped to `Digraph`), `Digraph.card_scc_bipartiteProject_eq`, `Digraph.sccTopOrder`, `Digraph.sccIdx`, `Digraph.sccTopOrder_symm_toSCC_le_of_rel`, `Digraph.not_rel_of_sccIdx_lt`, `Digraph.blockTriangularize`, `Digraph.length_blockTriangularize`, `Digraph.length_blockTriangularize_eq_of_isPerfectMatchingFor`, `Digraph.nonempty_of_mem_blockTriangularize`, `Digraph.pairwise_disjoint_blockTriangularize`, `Digraph.snd_eq_of_mem_blockTriangularize`, `Digraph.rel_of_mem_blockTriangularize`, `Digraph.sum_map_card_blockTriangularize`, `Digraph.foldr_union_blockTriangularize`, `Digraph.not_rel_of_lt_blockTriangularize`, `Matrix.blockTriangular_submatrix_bipartiteProject`, `Matrix.submatrix_eq_zero_of_sccIdx_lt`
- `Digraph.HasStrongHallProperty`, `Digraph.hasStrongHallProperty_iff_finset`, `Digraph.isStronglyConnected_iff_subsingleton_scc`, `Digraph.isStronglyConnected_iff_card_scc_eq_one`, `Digraph.isStronglyConnected_bipartiteProject_iff_hasStrongHallProperty`, `Digraph.isStronglyConnected_bipartiteProject_iff_length_blockTriangularize_eq_one`, `Digraph.hasStrongHallProperty_iff_length_blockTriangularize_eq_one`, `Digraph.isStronglyConnected_bipartiteProject_scc`, `Digraph.hasStrongHallProperty_restrictRel_scc`, `Digraph.edgeBlockCols`, `Digraph.edgeBlockRows`, `Digraph.edgeBlockMatching`, `Digraph.length_blockTriangularize_edgeBlock`, `Digraph.hasStrongHallProperty_edgeBlock`
- `Digraph.apply_eq_of_isPerfectMatchingFor_of_not_rel`, `Digraph.eq_of_isPerfectMatchingFor_of_not_rel`, `Matrix.isLowerTriangular_submatrix_of_not_rel`, `Digraph.exists_lowerTriangular_equiv_iff_forall_scc_ncard_eq_one`, `Digraph.exists_lowerTriangular_equiv_iff_forall_mem_blockTriangularize_card_eq_one`, `Digraph.exists_lowerTriangular_equiv_iff_length_blockTriangularize_eq_card`, `Digraph.tfae_exists_lowerTriangular_equiv`
- `Digraph.lowerTriangularRelFinThree`, `Digraph.blockTriangularize_lowerTriangularRelFinThree`, `Digraph.not_hasStrongHallProperty_lowerTriangularRelFinThree`, `Digraph.cyclicRelFinThree`, `Digraph.hasStrongHallProperty_cyclicRelFinThree`, `Digraph.blockTriangularize_cyclicRelFinThree`, `Digraph.not_exists_lowerTriangular_equiv_cyclicRelFinThree`

**Literature-linked results**

- *theorem, exact match* — Develops the bipartite projection digraph of a perfect matching, matching-invariant strongly connected component posets, topological condensation and canonical block triangularization, and equivalences with the Strong Hall Property. (97 declarations; Pothen & Fan 1990; Dulmage & Mendelsohn 1958; Coleman, Edenbrandt & Gilbert 1986)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Pothen & Fan 1990](https://doi.org/10.1145/98267.98287), *Computing the block triangular form of a sparse matrix*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*; [Coleman, Edenbrandt & Gilbert 1986](https://doi.org/10.1145/5925.5932), *Predicting fill for sparse orthogonal factorization*


### Systems of Distinct and Common Representatives

`PaperLib.Combinatorics.Hall.CommonRepresentatives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Hall/CommonRepresentatives.lean) · 14 public theorems · 0 definitions · 368 lines

This module establishes Hall's theorem for systems of distinct representatives (SDRs) of finite families of possibly infinite sets and Hall's criterion for systems of common representatives (SCRs) of two finite families of sets.

**Main results**

- `Set.encard_le_biUnion_of_exists_sdr`: necessity of Hall's extended-cardinality condition for the existence of an SDR.
- `Set.exists_sdr_of_encard_le_biUnion`: Hall's SDR theorem for a finite family `A : ι → Set α` of arbitrary (possibly infinite) sets under `(I.card : ℕ∞) ≤ (⋃ i ∈ I, A i).encard`.
- `Set.exists_sdr_iff_encard_le_biUnion`: exact equivalence between the existence of an SDR and Hall's extended-cardinality condition.
- `Set.exists_sdr_of_card_le_ncard_biUnion`: specialization to finite sets using `Set.ncard`.
- `Set.card_le_intersecting_of_exists_scr`: necessity of Hall's intersecting-family condition for two finite families of sets.
- `Set.exists_scr_of_card_le_intersecting`: existence of an injective index assignment `σ : ι → κ` with `(A i ∩ B (σ i)).Nonempty` whenever every `I : Finset ι` meets at least `I.card` members of `B`.
- `Set.exists_scr_iff_card_le_intersecting`: exact equivalence for index-level SCRs.
- `Set.exists_common_representatives_of_pairwise_disjoint_right` and `Set.exists_common_representatives_of_pairwise_disjoint_left`: element-level systems of common representatives when one of the two families is pairwise disjoint.
- `Set.exists_bijective_scr_of_card_eq`: bijective index-level SCR when `|ι| = |κ|`.
- Positive and negative concrete witnesses on `ℕ` demonstrating SDRs with infinite sets, SDR failure when Hall's condition fails, and SCR existence and failure.

**Literature-linked results**

- *theorem, exact match* — Establishes Hall's extended-cardinality criterion for systems of distinct representatives of finite families of possibly infinite sets and Hall's intersecting-family criterion for systems of common representatives. (14 declarations; Hall 1935; Rado 1942)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*; [Rado 1942](https://doi.org/10.1093/qmath/os-13.1.83), *A theorem on independence relations*


### Critical Sets, Submodularity, and Complementary Slackness for Hall Deficiency

`PaperLib.Combinatorics.Hall.CriticalSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Hall/CriticalSet.lean) · 62 public theorems · 5 definitions · 760 lines

For an indexed family of finite sets `t : ι → Finset α`, the neighborhood cardinality operator `S ↦ #(S.biUnion t)` is submodular on `Finset ι`. When `t` satisfies Hall's marriage condition, this submodularity endows the collection of *Hall-tight* index sets (`Finset.IsHallTight`, where `#(S.biUnion t) = #S`) with a finite-lattice structure closed under binary union and intersection, and every full injective transversal saturates `S.biUnion t` on tight sets.

**Main declarations**

- `Finset.biUnion_inter_subset`, `Finset.card_biUnion_union_add_card_biUnion_inter_le`: intersection inclusion and submodularity of `S ↦ #(S.biUnion t)`.
- `Finset.IsHallTight`, `Finset.IsHallTight.union`, `Finset.IsHallTight.inter`, `Finset.IsHallTight.biUnion_inter_eq`: Hall-tight index sets and their closure under union and intersection under Hall's condition.
- `Finset.isHallTight_iff_map_eq_biUnion`, `Finset.isHallTight_iff_image_eq_biUnion`, `Finset.IsHallTight.notMem_biUnion_of_notMem`: transversal saturation on Hall-tight sets.
- `Finset.hallDeficiency_anti`, `Finset.hallDeficiency_comp_equiv`, `Finset.hallDeficiency_map`, `Finset.hallDeficiency_map_comp_equiv`, `Finset.hallDeficiency_empty_family`: monotonicity and functoriality of `Finset.hallDeficiency`.
- `Finset.IsHallCritical`, `Finset.exists_isHallCritical`, `Finset.hallCore`, `Finset.hallHull`: deficiency-critical sets, the critical core, and the critical hull.
- `Finset.IsHallCritical.union`, `Finset.IsHallCritical.inter`, `Finset.IsHallCritical.biUnion_inter_eq`, `Finset.isHallCritical_hallCore`, `Finset.isLeast_hallCore`, `Finset.isHallCritical_hallHull`, `Finset.isGreatest_hallHull`: lattice closure of critical sets and extremality of `hallCore` and `hallHull`.
- `Finset.IsHallCritical.card_add_card_eq`, `Finset.IsHallCritical.mem_of_notMem`, `Finset.mem_hallCore_of_notMem_max_partial`, `Finset.IsHallCritical.map_filter_eq_biUnion`, `Finset.IsHallCritical.notMem_biUnion_of_notMem`: complementary slackness between maximum partial injective transversals and critical sets.
- `Finset.hallCriticalExample`, `Finset.isHallCritical_hallCriticalExample_iff`, `Finset.hallCore_ssubset_hallHull_hallCriticalExample`: explicit three-element witness family with `hallCore ⊂ hallHull`.

**Literature-linked results**

- *theorem, close match* — Proves submodularity of union cardinalities, lattice closure of Hall-tight and deficiency-critical index sets, existence of unique minimum core and maximum hull critical sets, and complementary slackness for maximum partial transversals. (62 declarations; Dulmage & Mendelsohn 1958; Hall 1935)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*


### Simultaneous Proportional Disjoint Subfamily Selection

`PaperLib.Combinatorics.Hall.DisjointSubfamily` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Hall/DisjointSubfamily.lean) · 22 public theorems · 2 definitions · 378 lines

Given an arbitrary family of finite sets `E : ι → Finset α` without any structural or expansion assumptions on how the sets overlap, one can simultaneously extract pairwise disjoint subsets `V i ⊆ E i` retaining a guaranteed proportional floor fraction `#(V i) = #(E i) / d` for any divisor `d ≥ #S` over a finite index set `S : Finset ι` (and in particular `#(V i) = #(E i) / #S`, or `#(V i) = #(E i) / Fintype.card ι` across a finite ambient index type `ι`), proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Finset.disjointSubfamily`: canonical classical-choice pairwise disjoint subfamily `D(E) : ι → Finset α` over `[Fintype ι]` with `#(D(E) i) = #(E i) / Fintype.card ι`.
- `PaperLib.Finset.disjointSubfamilyOn`: canonical classical-choice subfamily `D_S(E) : ι → Finset α` pairwise disjoint on `S : Finset ι` with `#(D_S(E) i) = #(E i) / #S` for `i ∈ S`.

**Main results**

- `PaperLib.Finset.sum_card_div_le_card_biUnion_of_card_le`, `PaperLib.Finset.sum_card_div_le_card_biUnion`: averaging Hall inequalities `∑ i ∈ T, #(E i) / d ≤ #(T.biUnion E)` for `#T ≤ d` and `T ⊆ S`.
- `PaperLib.Finset.exists_pairwiseDisjoint_subset_card_eq_div_of_card_le`, `PaperLib.Finset.exists_pairwiseDisjoint_subset_card_eq_div`: relativized pairwise disjoint subfamily selection on `S : Finset ι` with exact cardinalities `#(V i) = #(E i) / d` (`#S ≤ d`) and `#(V i) = #(E i) / #S`.
- `PaperLib.Finset.exists_disjoint_subset_card_eq_div`, `PaperLib.Finset.exists_disjoint_subset_card_div_le`: global pairwise disjoint subfamily selection on `[Fintype ι]` with `#(V i) = #(E i) / Fintype.card ι`.
- `PaperLib.Finset.not_exists_pairwiseDisjoint_subset_card_gt_div`, `PaperLib.Finset.not_exists_disjoint_subset_card_gt_div`: general pigeonhole sharpness showing no pairwise disjoint selection into `s : Finset α` can exceed `#s / #S` (for `S.Nonempty`) or `#s / Fintype.card ι` (for `[Nonempty ι]`) simultaneously at every index.

**Literature-linked results**

- *theorem, close match* — Proves that any finite collection of finite sets admits pairwise disjoint subfamilies retaining proportional floor-fraction cardinalities via Hall's marriage theorem with multiplicities. (22 declarations; Hall 1935; Rado 1942)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*; [Rado 1942](https://doi.org/10.1093/qmath/os-13.1.83), *A theorem on independence relations*


### Rado's Linear Transversal Theorem and Dual Intersection Enlargement

`PaperLib.Combinatorics.Hall.LinearTransversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Hall/LinearTransversal.lean) · 9 public theorems · 0 definitions · 539 lines

Given a finite family `𝒜 : ι → Submodule K E` of subspaces of a vector space `E` over a division ring `K`, Rado's independent transversal theorem (R. Rado, *A theorem on independence relations*, Quart. J. Math. Oxford Ser. 13 (1942), 83–89) characterizes when one can select a linearly independent family of representatives `x : ι → E` with `x i ∈ 𝒜 i` for every `i : ι`: such a linear transversal exists if and only if every finite index subset `J : Finset ι` satisfies the dimension bound `(#J : Cardinal) ≤ Module.rank K ↥(⨆ i ∈ J, 𝒜 i)`.

**Main declarations**

- `Submodule.exists_linearIndependent_mem_iff_le_rank`: Rado's linear transversal criterion in terms of `Module.rank` over an arbitrary division ring and ambient module.
- `Submodule.exists_linearIndependent_mem_iff_le_finrank_of_finiteDimensional`, `Submodule.exists_linearIndependent_mem_iff_le_finrank`: `Module.finrank` specializations for families of finite-dimensional subspaces and finite-dimensional ambient spaces.
- `Submodule.dualAnnihilator_biInf`: finite indexed intersection formula `(⨅ i ∈ J, 𝒜 i).dualAnnihilator = ⨆ i ∈ J, (𝒜 i).dualAnnihilator`.
- `Submodule.exists_le_finrank_biInf_eq`, `Submodule.exists_le_finrank_biInf_eq_sub_iff`, `Submodule.exists_le_finrank_biInf_eq_sub`: dual intersection enlargement characterizations in `ℕ`-addition and `ℤ`-subtraction forms.
- `Submodule.exists_linearIndependent_and_biInf_enlargement_fin3_rat`, `Submodule.not_exists_linearIndependent_duplicate_line_fin3_rat`: concrete positive and negative sharpness witnesses on `Fin 3 → ℚ`.

**Literature-linked results**

- *theorem, exact match* — Establishes Rado's linear transversal criterion characterizing families of vectors admitting linearly independent representatives via span rank and finrank bounds, together with dual annihilator intersection-codimension theorems. (9 declarations; Rado 1942; Hall 1935)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Rado 1942](https://doi.org/10.1093/qmath/os-13.1.83), *A theorem on independence relations*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*


### Capacitated and $1$-to-$r$ Master Maps via Hall's Marriage Theorem

`PaperLib.Combinatorics.Hall.MasterMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Hall/MasterMap.lean) · 62 public theorems · 4 definitions · 942 lines

Given a simple graph `G : SimpleGraph V`, finite vertex sets `X Y : Finset V`, and a capacity function `cap : V → ℕ`, a *capacitated master map* from `X` to `Y` is an assignment `m : V → V` sending every `x ∈ X` to an adjacent vertex `m x ∈ Y` such that every `y ∈ Y` has fiber `{x ∈ X | m x = y}` of cardinality at most `cap y`. Specializing `cap` to a constant `r : ℕ` gives a *$1$-to-$r$ master map* (`SimpleGraph.IsOneToRMasterMap`), equivalently a bounded-fiber assignment or (when `Disjoint X Y`) a bipartite subgraph `M ≤ G` between `X` and `Y` in which every `x ∈ X` has degree `1` and every `y ∈ Y` has degree at most `r`.

**Main declarations**

- `SimpleGraph.neighborsIn`: relative neighborhood of `S` inside `Y` (`neighborsIn_def`, `@[simp, grind =] mem_neighborsIn`, monotonicity, union distributivity, iso equivariance).
- `SimpleGraph.IsCapacitatedMasterMap`, `SimpleGraph.IsOneToRMasterMap`: capacitated and uniform `1`-to-`r` master map predicates (`_def`, `@[simp, grind =] _iff`, `Finset.filter` bridges, monotonicity, isomorphism invariance, `r = 0` boundary characterization).
- `SimpleGraph.exists_isCapacitatedMasterMap_iff_exists_bipartite_subgraph`, `SimpleGraph.exists_isOneToRMasterMap_iff_exists_bipartite_subgraph`: bipartite subgraph characterizations when `Disjoint X Y`.
- `SimpleGraph.exists_isCapacitatedMasterMap_iff_hall`, `SimpleGraph.exists_isCapacitatedMasterMap_of_hall`, `SimpleGraph.exists_isOneToRMasterMap_iff_hall`, `SimpleGraph.exists_isOneToRMasterMap_of_hall`: weighted and uniform Hall characterizations.
- `SimpleGraph.sum_cap_lt_card_neighborsIn_of_minimal_violation`, `SimpleGraph.mul_card_lt_card_neighborsIn_of_minimal_violation`: reverse-expansion bounds from inclusion-minimal violating sets.
- `SimpleGraph.exists_critical_violation_of_not_capacitated_hall`, `SimpleGraph.exists_isCapacitatedMasterMap_or_exists_critical_violation`, `SimpleGraph.exists_critical_violation_of_not_hall`, `SimpleGraph.exists_critical_violation_of_not_hall_card_filter`, `SimpleGraph.exists_isOneToRMasterMap_or_exists_critical_violation`, `SimpleGraph.exists_isOneToRMasterMap_or_exists_critical_violation_card_filter`: critical violation existence and master-map-or-critical-violation dichotomies.
- `SimpleGraph.masterMapStarGraph`: $K_{2,1}$ witness on `Fin 3` separating `r = 2` from `r = 1` with an explicit critical violation, plus `[Nontrivial V]` and `Fin 2` witnesses.

**Literature-linked results**

- *theorem, close match* — Develops capacitated and uniform one-to-r master maps on simple graphs, proving weighted and uniform Hall characterizations by vertex cloning and establishing critical-violation reverse-expansion bounds. (62 declarations; Hall 1935; Dulmage & Mendelsohn 1958)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*


### Bipartite Multigraph Matchings, Hall–König Duality, and Frobenius's Theorem

`PaperLib.Combinatorics.Hall.MultigraphMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Hall/MultigraphMatching.lean) · 33 public theorems · 2 definitions · 551 lines

Flags: 1 formalization caveat

This module provides a unified `Graph.IsBipartiteWith` matching API for multigraphs `G : Graph α β`, bridging displayed bipartitions with `TauCeti`'s finite bipartition and capacitated matching machinery.

**Main definitions**

- `Graph.neighborSet`: the open neighborhood `{v : α | ∃ u ∈ U, G.Adj v u}` of a vertex set `U`.
- `Graph.IsMatching.partner`: the involutive partner map associated with a matching `M`, sending each matched vertex to its unique matched neighbor and fixing unmatched vertices.

**Main results**

- `Graph.IsMatching.card_le_card_left`, `Graph.IsMatching.card_le_card_right`, `Graph.IsMatching.card_left_le_card_right_of_complete`, `Graph.IsMatching.card_left_eq_card_right_of_perfect`, `Graph.IsMatching.complete_of_card_ge`, `Graph.IsMatching.perfect_of_complete_of_card_eq`: cardinality and completeness criteria for matchings in bipartite multigraphs.
- `Graph.IsMatching.ncard_le_ncard_of_isVertexCover`: weak König duality `M.ncard ≤ C.ncard` for any matching `M` and finite vertex cover `C`.
- `Graph.IsBipartiteWith.ncard_le_ncard_neighborSet_of_leftComplete`: necessity of Hall's condition.
- `Graph.IsBipartiteWith.exists_matching_add_ncard_eq_hallKonig` and `Graph.IsBipartiteWith.exists_matching_add_card_ge_hallKonig`: Hall–König deficiency formula for finite bipartite multigraphs.
- `Graph.IsBipartiteWith.exists_leftComplete_matching_of_hall` and `Graph.IsBipartiteWith.exists_leftComplete_matching_iff_hall`: Hall's marriage theorem for finite bipartite multigraphs.
- `Graph.IsBipartiteWith.exists_matching_isVertexCover_ncard_eq`: König's matching–vertex-cover duality theorem for finite bipartite multigraphs.
- `Graph.IsBipartiteWith.card_left_eq_card_right_of_regular` and `Graph.IsBipartiteWith.exists_isPerfectMatching_of_regular`: Frobenius's theorem that every finite `k`-regular (`k > 0`) bipartite multigraph has equal-sized parts and a perfect matching.
- Concrete positive (2-regular parallel-edge banana multigraph) and negative (star with two left vertices and one right vertex) witnesses.

**Literature-linked results**

- *theorem, exact match* — Establishes the matching partner involution, Hall-König deficiency identity, Hall's marriage theorem, König's matching-vertex-cover duality, and Frobenius's regular perfect-matching theorem for finite bipartite multigraphs. (33 declarations; Hall 1935; Dulmage & Mendelsohn 1958)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*


### Hall's Marriage Theorem with Multiplicities

`PaperLib.Combinatorics.Hall.Multiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Hall/Multiplicity.lean) · 25 public theorems · 1 definitions · 427 lines

Given an indexed family of finite sets `E : ι → Finset α` and a multiplicity (demand) function `ℓ : ι → ℕ`, a pairwise disjoint family of subsets `V : ι → Finset α` satisfying `V i ⊆ E i` and `#(V i) = ℓ i` for every `i : ι` exists if and only if for every finite subset `T : Finset ι` of indices, the total demand `∑ i ∈ T, ℓ i` does not exceed the cardinality `#(T.biUnion E)` of the union of the available sets over `T`.

**Main declarations**

- `Finset.exists_disjoint_subset_card_eq_iff_exists_sigma_injective`: equivalence between pairwise disjoint subfamilies `V i ⊆ E i` of exact cardinalities `#(V i) = ℓ i` and injective cloned transversals `(Σ i : ι, Fin (ℓ i)) → α`.
- `Finset.all_sum_le_biUnion_card_iff_exists_disjoint_subset_card_eq`: Hall's marriage theorem with multiplicities on an arbitrary index type `ι`.
- `Finset.all_sum_le_biUnion_card_iff_exists_pairwiseDisjoint_subset_card_eq`: Hall's marriage theorem with multiplicities relativized to `S : Finset ι`.
- `Finset.exists_pairwiseDisjoint_subset_card_eq_of_sum_le`: sufficient Hall sum condition on `S : Finset ι` yielding pairwise disjoint subsets of prescribed cardinalities.
- `Finset.all_mul_card_le_biUnion_card_iff_exists_disjoint_subset_card_eq`: uniform-multiplicity Hall characterization (`#(V i) = k`).
- `Finset.exists_disjoint_subset_card_eq_mono`: monotonicity of pairwise disjoint subfamily existence under shrinking demands and enlarging ambient sets.
- `Finset.hallMultiplicityExample`: concrete family on `Fin 3 → Finset (Fin 5)` witnessing both feasibility (`![2, 2, 1]`) and infeasibility (`fun _ ↦ 2`).

**Literature-linked results**

- *theorem, exact match* — Proves Hall's marriage theorem with multiplicities over arbitrary index types by reducing pairwise disjoint subfamilies of prescribed cardinalities to injective transversals over cloned index types. (25 declarations; Hall 1935; Rado 1942)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*; [Rado 1942](https://doi.org/10.1093/qmath/os-13.1.83), *A theorem on independence relations*


### Hall's Marriage Theorem for Permutations and Pinned Matchings

`PaperLib.Combinatorics.Hall.Permutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Hall/Permutation.lean) · 9 public theorems · 0 definitions · 255 lines

When the index type and target type coincide as a single finite type `α` (`[Finite α]`), every injective transversal `f : α → α` of a family `t : α → Finset α` is automatically bijective and therefore defines a permutation `σ : Equiv.Perm α`. (Finiteness of `α` is essential: on an infinite type such as `ℕ`, the shift `t n = {n + 1}` satisfies Hall's expansion bound yet admits no surjective transversal.)

**Main declarations**

- `Equiv.Perm.all_card_le_biUnion_card_iff_exists`: Hall's marriage theorem for permutations of a finite type `α`.
- `Equiv.Perm.exists_apply_eq_of_hall_iff`: pinned Hall permutation criterion requiring `σ a₀ = b₀`.
- `Equiv.Perm.exists_fixing_of_hall_iff`: basepoint-fixing Hall permutation criterion requiring `σ a₀ = a₀` and `σ a ∈ t a` for all `a`.
- `Equiv.Perm.exists_fixing_of_hall_ne_iff`: off-basepoint fixed-point Hall permutation criterion requiring `σ a₀ = a₀` and `σ a ∈ t a` for all `a ≠ a₀`.
- `Equiv.Perm.all_card_le_filter_card_iff_exists`: relational Hall permutation theorem via `Finset.univ.filter`.
- `Equiv.Perm.exists_fixing_of_hall_ne_rel_iff`, `Equiv.Perm.exists_fixing_of_hall_ne_rel`: relational off-basepoint fixed-point Hall permutation equivalence and direct implication.
- `Equiv.Perm.exists_fixing_zero_witness_fin3`, `Equiv.Perm.not_exists_fixing_zero_witness_fin3`: positive non-vacuity witness and sharpness counterexample on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Establishes the permutation form of Hall's marriage theorem on finite types together with pinned and basepoint-fixing Hall permutation criteria and relational counterparts. (9 declarations; Hall 1935; Dulmage & Mendelsohn 1958)

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*; [Dulmage & Mendelsohn 1958](https://doi.org/10.4153/cjm-1958-052-0), *Coverings of Bipartite Graphs*


