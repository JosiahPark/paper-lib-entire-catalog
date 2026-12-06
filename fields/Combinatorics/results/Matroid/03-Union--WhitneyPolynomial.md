# Matroid — Union – WhitneyPolynomial

Area `PaperLib.Combinatorics.Matroid` of DeepMind's PaperLib: 183 modules, 7,570 public theorems, 1,314 definitions. This file is part 3 of 3 (7 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Union/EdmondsUnion` | 25 | Edmonds–Nash-Williams Indexed Matroid Union and Matroid Intersection |
| `Union/PartitionCovering` | 43 | Matroid Covering, Base Packing, Nash–Williams Arboricity, and Tutte $k$-Connectivity |
| `UnionFlatCoflat` | 4 | Unions of Flats and Coflats in Finite Matroids |
| `UnionRepresentation` | 57 | Brylawski's Matroid Union Representation and Edmonds' Augmenting-Path Characterization |
| `WeakMap` | 26 | Weak Maps of Matroids |
| `WheelWhirl` | 41 | Canonical Wheel and Whirl Matroids |
| `WhitneyPolynomial` | 10 | Whitney Rank Generating Function on Matroids |

### Edmonds–Nash-Williams Indexed Matroid Union and Matroid Intersection

`PaperLib.Combinatorics.Matroid.Union.EdmondsUnion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Matroid/Union/EdmondsUnion.lean) · 25 public theorems · 2 definitions · 1,275 lines

This module develops the general finite-indexed matroid union for arbitrary families of finitary matroids on a common ground universe, proves the exact Edmonds–Nash-Williams extended-rank formula on arbitrary (possibly infinite) subsets, establishes the disjoint-bases criterion, and deduces Edmonds' two-matroid intersection min-max theorem from matroid union and Whitney duality.

**Main declarations**

- **Indexed matroid union**: `Matroid.indexedUnion`, `Matroid.indexedUnion_ground`, `Matroid.indexedUnion_indep_iff`, `Matroid.indexedUnion_indep_iff_pairwiseDisjoint`, `Matroid.instFinitaryIndexedUnion`, `Matroid.instFiniteIndexedUnion`, `Matroid.instRankFiniteIndexedUnion`, `Matroid.indexedUnion_eq_finUnion`, `Matroid.indexedUnion_empty`, `Matroid.indexedUnion_unique`, `Matroid.indexedUnion_comp_equiv`, `Matroid.indexedUnion_fin_two`, `Matroid.indexedUnion_bool`, `Matroid.indexedUnion_restrict`.
- **Edmonds–Nash-Williams rank formula**: `Matroid.indexedUnion_eRk_le`, `Matroid.exists_indexedUnion_eRk_eq`, `Matroid.indexedUnion_eRk_eq`, `Matroid.indexedUnion_eRank_eq`, `Matroid.indexedUnion_rk_eq_of_finite`, `Matroid.indexedUnion_rk_eq`.
- **Disjoint-bases criterion**: `Matroid.indexedUnion_eRank_le_sum`, `Matroid.indexedUnion_isBase_of_pairwiseDisjoint_isBase`, `Matroid.indexedUnion_rank_eq_sum_iff`.
- **Edmonds matroid intersection via matroid union**: `Matroid.exists_common_indep_add_dual_rank_eq_indexedUnion_rank`, `Matroid.edmonds_matroid_intersection_minMax`, `Matroid.edmonds_matroid_intersection_eRk_minMax`.
- **Non-vacuity and sharpness witnesses**: `Matroid.exists_indexedUnion_strict_subadd_fin_four`, `Matroid.exists_edmonds_intersection_strict_lt_rank_fin_four`, `Matroid.exists_indexedUnion_infinite_ground_nat`.

**Sources**: [Edmonds & Fulkerson 1965](https://doi.org/10.6028/jres.069b.016), *Transversals and matroid partition*; [Edmonds 1965](https://doi.org/10.6028/jres.069b.004), *Minimum partition of a matroid into independent subsets*; [Edmonds 1979](https://doi.org/10.1016/s0167-5060(08)70817-3), *Matroid Intersection*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*


### Matroid Covering, Base Packing, Nash–Williams Arboricity, and Tutte $k$-Connectivity

`PaperLib.Combinatorics.Matroid.Union.PartitionCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Matroid/Union/PartitionCovering.lean) · 43 public theorems · 3 definitions · 1,328 lines

This module develops Edmonds' matroid covering and base-packing min-max theorems from the indexed matroid union rank formula (`Matroid.indexedUnion`), derives separator decomposition identities for the covering and packing numbers, deduces the Nash–Williams arboricity and Tutte–Nash-Williams spanning-tree packing min-max theorems for finite multigraphs (`Graph α β`), and establishes a self-dual Tutte $k$-connectivity API with separation uncrossing and uniform matroid formulas.

**Main declarations**

- **Edmonds Matroid Covering**: `Matroid.coveringNumber`, `Matroid.coveringNumber_def`, `Matroid.coveringNumber_le_coe_iff`, `Matroid.coveringNumber_eq_top_iff_exists_isLoop`, `Matroid.coveringNumber_lt_top_of_loopless`, `Matroid.coveringNumber_le_iff_forall_ncard_le`, `Matroid.coveringNumber_le_iff_forall_ceil_le`, `Matroid.edmonds_covering_minMax`, `Matroid.edmonds_covering_isLeast_isGreatest`, `Matroid.edmonds_covering_nat_div_minMax`, `Matroid.coveringNumber_eq_edmonds_sup`, and `Matroid.coveringNumber_of_isSeparator`.
- **Edmonds Base Packing**: `Matroid.packingNumber`, `Matroid.packingNumber_def`, `Matroid.coe_le_packingNumber_iff`, `Matroid.packingNumber_eq_top_of_rank_eq_zero`, `Matroid.packingNumber_lt_top_of_rank_pos`, `Matroid.coe_le_packingNumber_iff_forall_mul_le`, `Matroid.coe_le_packingNumber_iff_forall_le_div`, `Matroid.edmonds_packing_minMax`, `Matroid.edmonds_packing_isGreatest_isLeast`, `Matroid.packingNumber_eq_edmonds_inf`, and `Matroid.packingNumber_of_isSeparator`.
- **Nash–Williams Arboricity & Tree Packing**: `Graph.exists_forest_partition_iff`, `Graph.nashWilliams_arboricity_minMax`, and `Graph.tutte_nashWilliams_tree_packing_minMax`.
- **Tutte $k$-Connectivity**: `Matroid.tutteConn_add_ncard_eq_rk_add_dual_rk`, `Matroid.tutteConn_eq_rk_add_dual_rk_sub_ncard`, `Matroid.TutteConnected`, `Matroid.tutteConnected_def`, `Matroid.tutteConnected_iff`, `Matroid.tutteConnected_iff_le_tutteConnectivity`, `Matroid.tutteConnected_mono`, `Matroid.tutteConnected_zero`, `Matroid.tutteConnected_one`, `Matroid.tutteConnected_two_iff_connected`, `Matroid.tutteConnected_three_iff_threeConnected`, `Matroid.tutteConnected_dual_iff`, `Matroid.Iso.tutteConnected_iff`, `Matroid.IsIso.tutteConnected_iff`, `Matroid.IsTutteSeparation.inter_or_union`, `Matroid.unif_tutteConn_eq`, and `Matroid.unif_two_four_tutteConnected_three`.
- **Non-Vacuity & Sharpness Witnesses**: `Matroid.exists_covering_packing_unif_two_five`, `Graph.exists_banana_arboricity_tree_packing_two`, and `Matroid.exists_tutteConnected_hierarchy`.

**Sources**: [Edmonds 1965](https://doi.org/10.6028/jres.069b.004), *Minimum partition of a matroid into independent subsets*; [Edmonds & Fulkerson 1965](https://doi.org/10.6028/jres.069b.016), *Transversals and matroid partition*; [Nash-Williams 1961](https://doi.org/10.1112/jlms/s1-36.1.445), *Edge-Disjoint Spanning Trees of Finite Graphs*; [Nash-Williams 1964](https://doi.org/10.1112/jlms/s1-39.1.12), *Decomposition of Finite Graphs Into Forests*; [Tutte 1961](https://doi.org/10.1112/jlms/s1-36.1.221), *On the Problem of Decomposing a Graph into n Connected Factors*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization. Polyhedra and Efficiency*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*


### Unions of Flats and Coflats in Finite Matroids

`PaperLib.Combinatorics.Matroid.UnionFlatCoflat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Matroid/UnionFlatCoflat.lean) · 4 public theorems · 0 definitions · 184 lines

Establishes the missing-hyperplane obstruction for flat--coflat unions in finite matroids: for any flat `F` of a nonempty finite matroid `M` and any flat `G` of the dual matroid `M✶` (a coflat of `M`), the cardinality of `F ∪ G` can never equal `M.E.ncard - 1`. Deduces lower bounds on the excess set `M.E \ (F ∪ G)` and on `(M.E \ F) ∩ (G \ G')` for nested coflats `G' ⊆ G`, together with a concrete witness on `unifOn Set.univ 2 : Matroid (Fin 4)`.

**Main declarations**

- `Matroid.IsFlat.union_coflat_ncard_ne`: for a nonempty finite matroid `M`, `M.IsFlat F`, and `M✶.IsFlat G`, one has `(F ∪ G).ncard ≠ M.E.ncard - 1`.
- `Matroid.IsFlat.two_le_ncard_sdiff_union_of_ne`: if `M.IsFlat F`, `M✶.IsFlat G`, and `F ∪ G ≠ M.E`, then `2 ≤ (M.E \ (F ∪ G)).ncard`.
- `Matroid.IsFlat.two_le_ncard_sdiff_inter_sdiff_of_union_coflat`: if `M.IsFlat F`, `M✶.IsFlat G'`, `M✶.IsFlat G`, `G' ⊆ G`, `F ∪ G' ≠ M.E`, and `F ∪ G = M.E`, then `2 ≤ ((M.E \ F) ∩ (G \ G')).ncard`.
- `Matroid.unifOn_fin4_two_union_coflat_witness`: concrete non-vacuity witness on `unifOn (Set.univ : Set (Fin 4)) 2` realizing `(F ∪ G').ncard = M.E.ncard - 2` and `(F ∪ G).ncard = M.E.ncard`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Recski 1989](https://doi.org/10.1007/978-3-662-22143-3), *Matroid Theory and its Applications in Electric Network Theory and in Statics*; [Edmonds 1965](https://doi.org/10.6028/jres.069b.004), *Minimum partition of a matroid into independent subsets*; [Bonin & de Mier 2008](https://doi.org/10.1007/s00026-008-0344-3), *The Lattice of Cyclic Flats of a Matroid*; [Edmonds & Fulkerson 1965](https://doi.org/10.6028/jres.069b.016), *Transversals and matroid partition*


### Brylawski's Matroid Union Representation and Edmonds' Augmenting-Path Characterization

`PaperLib.Combinatorics.Matroid.UnionRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Matroid/UnionRepresentation.lean) · 57 public theorems · 14 definitions · 1,214 lines

Flags: 1 formalization caveat

Two foundational results on `Matroid.vectorMatroid`, `Matrix.colMatroid`, and `Matroid.matroidUnion`:

1. **Brylawski's Linear Representation of Matroid Union**: for `v₁ : α → (ι₁ → K)` and `v₂ : α → (ι₂ → K)` with entries on finite `E : Set α` in `Set.range (algebraMap R K)` and `x : α → K` algebraically independent over `R` on `E`, `vectorMatroid K (unionRepVec v₁ v₂ x) E` equals the matroid union of the vector matroids (with subring, `R[M₁, M₂]` / `R[M₁]`, column-matrix, `FractionRing (MvPolynomial M₁.E K)` representability corollaries, and a sharpness counterexample for `R[M₁]` alone).
2. **Chordless Multi-Exchange and Edmonds' Augmenting-Path Characterization**: chordless fundamental-circuit multi-exchange preserves independence and closure in any matroid `M`, yielding soundness, reachability barriers, and the equivalence `(M₁.matroidUnion M₂).Indep (insert e (I₁ ∪ I₂)) ↔ ∃ q L, IsUnionAugPath M₁ M₂ I₁ I₂ e q L`.

**Main declarations & Source correspondence:**

- `\label{def:matroid_union_rep_matrix}`: `Matrix.entrySet`, `Matrix.unionRepMatrix`, `Matroid.unionRepVec`, `Matroid.vectorMatroid_unionRepVec_rk_le_matroidUnion_rk`.
- `\label{thm:matroid_brylawski_union_rep}`: `Matroid.vectorMatroid_unionRepVec_eq_matroidUnion`, `Matroid.vectorMatroid_unionRepVec_eq_matroidUnion_of_subring`, `Matroid.vectorMatroid_unionRepMatrix_eq_matroidUnion_of_adjoin`, `Matroid.vectorMatroid_unionRepMatrix_eq_matroidUnion_of_adjoin_left`, `Matrix.colMatroid_fromRows_unionRep_eq_matroidUnion`, `Matroid.IsRepresentableOver.matroidUnion_fractionRing`.
- `\label{prop:matroid_brylawski_sharpness}`: `Matrix.brylawskiCounterexampleLeft`, `Matrix.brylawskiCounterexampleRight`, `Matroid.algebraicIndependent_adjoin_brylawskiCounterexampleLeft`, `Matroid.vectorMatroid_unionRepMatrix_brylawskiCounterexample_ne`, `Matroid.exists_algebraicIndependent_adjoin_left_unionRepMatrix_ne`.
- `\label{lem:matroid_chordless_multi_exchange}`: `Matroid.Indep.indep_sdiff_range_union_range_of_chordless`, `Matroid.Indep.closure_sdiff_range_union_range_of_chordless`, `Matroid.Indep.indep_insert_sdiff_range_union_range_of_chordless`.
- `\label{def:matroid_union_aug_path}` & `\label{thm:matroid_edmonds_union_aug_path}`: `Matroid.UnionExchangeStep`, `Matroid.unionReachable`, `Matroid.IsUnionAugPath`, `Matroid.unionAugUpdateLeft`, `Matroid.unionAugUpdateRight`, `Matroid.IsUnionAugPath.matroidUnion_indep_insert`, `Matroid.unionReachable_subset_closure_left`, `Matroid.unionReachable_subset_closure_right`, `Matroid.matroidUnion_rk_insert_le_of_not_exists_isUnionAugPath`, `Matroid.matroidUnion_indep_insert_iff_exists_isUnionAugPath`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Murota 2009](https://doi.org/10.1007/978-3-642-03994-2), *Matrices and Matroids for Systems Analysis*; [Piff & Welsh 1970](https://doi.org/10.1112/jlms/s2-2.2.284), *On the Vector Representation of Matroids*; [Brylawski 1975](https://doi.org/10.1002/sapm1975542143), *An Affine Representation for Transversal Geometries*; [Edmonds 1965](https://doi.org/10.6028/jres.069b.004), *Minimum partition of a matroid into independent subsets*; [Edmonds & Fulkerson 1965](https://doi.org/10.6028/jres.069b.016), *Transversals and matroid partition*


### Weak Maps of Matroids

`PaperLib.Combinatorics.Matroid.WeakMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Matroid/WeakMap.lean) · 26 public theorems · 5 definitions · 698 lines

Develops bijective weak maps (`Matroid.IsWeakMap`) and rank-preserving weak maps (`Matroid.IsRankPreservingWeakMap`, `Matroid.HasRankPreservingWeakMap`) between matroids, including rank monotonicity, basis-image characterization, loop and coloop preservation, duality, single-element deletion and contraction, and the Kung–Nguyen inequality for Whitney numbers of the second kind (`Matroid.HasRankPreservingWeakMap.whitneySecond_ge`).

**Main declarations**

- `Matroid.IsWeakMap`, `Matroid.IsRankPreservingWeakMap`, `Matroid.HasRankPreservingWeakMap`: bijective weak maps and rank-preserving weak maps between matroids.
- `Matroid.IsWeakMap.rk_le`, `Matroid.isRankPreservingWeakMap_iff_forall_isBase`: rank monotonicity and basis-image characterization of rank-preserving weak maps.
- `Matroid.IsRankPreservingWeakMap.isLoop`, `Matroid.IsRankPreservingWeakMap.isColoop`, `Matroid.IsWeakMap.isoOfSymm`: loop/coloop preservation and mutual weak maps.
- `Matroid.IsRankPreservingWeakMap.dual`: invariance of rank-preserving weak maps under duality.
- `Matroid.IsRankPreservingWeakMap.deleteElem`, `Matroid.IsRankPreservingWeakMap.contractElem`: compatibility with single-element deletion and contraction.
- `Matroid.whitneySecond_eq_ncard_isFlat`, `Matroid.HasRankPreservingWeakMap.whitneySecond_ge`: set-level reformulation of Whitney numbers of the second kind and the Kung–Nguyen flat-count inequality.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [White 1986](https://doi.org/10.1017/cbo9780511629563), *Theory of Matroids*; [Lucas 1975](https://doi.org/10.1090/s0002-9947-1975-0371693-2), *Weak Maps of Combinatorial Geometries*; [Higgs 1968](https://doi.org/10.1016/s0021-9800(68)80054-7), *Strong maps of geometries*


### Canonical Wheel and Whirl Matroids

`PaperLib.Combinatorics.Matroid.WheelWhirl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Matroid/WheelWhirl.lean) · 41 public theorems · 12 definitions · 781 lines

This module defines the canonical wheel matroids $\mathcal{W}_n$ ($n \ge 3$) and canonical whirl matroids $\mathcal{W}^n$ ($n \ge 2$) on `Fin (2 * n)`, establishes their ground sets, finiteness, ranks, representability properties, circuit–hyperplane relaxation relationship, and self-duality, and defines the isomorphism-invariant predicates `Matroid.isWheel` and `Matroid.isWhirl` on arbitrary universe-polymorphic matroids `M : Matroid α`.

**Main declarations**

- **Canonical wheel matroids $\mathcal{W}_n$ (`n ≥ 3`)**: `Matroid.wheelMatroid`, `Matroid.wheelRimSet`, `Matroid.wheelMatroid_rank`, `Matroid.wheelMatroid_isGraphic`, `Matroid.wheelMatroid_isRegular`, `Matroid.wheelMatroid_isBinary`, `Matroid.wheelMatroid_isCircuitHyperplane_rim`, `Matroid.wheelMatroid_dual_isIso`.
- **Canonical whirl matroids $\mathcal{W}^n$ (`n ≥ 2`)**: `Matroid.whirlMatroid`, `Matroid.whirlMatroid_rank`, `Matroid.whirlMatroid_not_isBinary`, `Matroid.whirlMatroid_dual_isIso`.
- **Isomorphism-invariant predicates & duality**: `Matroid.isWheel`, `Matroid.isWhirl`, `Matroid.isWheel_dual_iff`, `Matroid.isWhirl_dual_iff`.
- **Witnesses**: `Matroid.wheelMatroid_three_isWheel`, `Matroid.wheelMatroid_three_not_isWhirl`, `Matroid.whirlMatroid_three_isWhirl`, `Matroid.whirlMatroid_three_not_isWheel`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Truemper 1992](https://doi.org/10.1016/c2013-0-11622-4), *Matroid Decomposition*; [Tutte 1966](https://doi.org/10.4153/cjm-1966-129-2), *Connectivity in Matroids*; [Oxley & Wu 2000](https://doi.org/10.1006/eujc.2000.0407), *On the Structure of 3-connected Matroids and Graphs*; [Bixby 1982](https://doi.org/10.1016/0024-3795(82)90214-2), *A simple theorem on 3-connectivity*


### Whitney Rank Generating Function on Matroids

`PaperLib.Combinatorics.Matroid.WhitneyPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Matroid/WhitneyPolynomial.lean) · 10 public theorems · 1 definitions · 152 lines

This module develops Whitney's bivariate rank generating function `Matroid.whitneyPoly` on matroids, its powerset expansion, isomorphism invariance, dual-corank symmetry, coordinate translations with `Matroid.tuttePoly`, duality $R_{M^*}(u, v) = R_M(v, u)$, and multiplicativity across both `Matroid.disjointSum` and `Matroid.sum`.

**Main declarations**

- `Matroid.whitneyPoly`, `Matroid.whitneyPoly_def`, `Matroid.whitneyPoly_eq_finsum_powerset`, `Matroid.Iso.whitneyPoly_eq`, `Matroid.emptyOn_whitneyPoly`: Whitney rank generating function, powerset expansion, isomorphism invariance, and empty-matroid evaluation.
- `Matroid.whitneyPoly_eq_finsum_dual_corank`, `Matroid.tuttePoly_eq_aeval_whitneyPoly`, `Matroid.whitneyPoly_eq_aeval_tuttePoly`, `Matroid.dual_whitneyPoly`, `Matroid.disjointSum_whitneyPoly`, `Matroid.sum_whitneyPoly`: dual-corank expansion, Tutte--Whitney coordinate translations, matroid duality, and direct-sum multiplicativity.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Kung 1986](https://doi.org/10.1007/978-1-4684-9199-9), *A Source Book in Matroid Theory*; [Whitney 1932](https://doi.org/10.2307/1968214), *The Coloring of Graphs*; [Whitney 1932](https://doi.org/10.1090/s0002-9904-1932-05460-x), *A logical expansion in mathematics*; [Crapo 1969](https://doi.org/10.1007/bf01817442), *The Tutte polynomial*; [Greene 1976](https://doi.org/10.1002/sapm1976552119), *Weight Enumeration and the Geometry of Linear Codes*


