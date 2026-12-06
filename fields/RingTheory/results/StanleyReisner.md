# Stanley Reisner

Area `PaperLib.RingTheory.StanleyReisner` of DeepMind's PaperLib: 36 modules, 1,307 public theorems, 251 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bouquet` | 85 | Bouquets, Kimura's Projective Dimension Theorem, and Chordal Graph Edge Rings |
| `ClosedNeighborhood` | 24 | Closed Neighborhood Ideals of Simple Graphs |
| `CohenMacaulay` | 18 | Heights, Unmixedness, Purity, and One-Dimensional Edge Rings in Stanley–Reisner Theory |
| `CohenMacaulayGraph` | 21 | Cohen–Macaulay Graph Edge Rings and Complete Bipartite Characterization |
| `ConePartition` | 27 | Boolean Interval Partitions, Disjoint Products, and Variable Extension |
| `Defs` | 131 | Monomial Ideals, Galois Bijection, Alexander Duality, and Standard Monomial Basis |
| `DegreeComplex` | 27 | Takayama's Degree Complexes and Simplicial Cone Vanishing |
| `EVector` | 87 | Combinatorial `e`-Polynomials, `e`-Vectors, and Dehn–Sommerville Symmetry |
| `EdgeIdeal` | 98 | Edge Ideals, Vertex Cover Ideals, Independence and Clique Complexes, and Flag Duality |
| `EdgeIdealNormality` | 20 | Normality of Edge Ideals, Vertex-Cover Ideals, and Associated Primes |
| `EdgeIdealPowers` | 75 | Powers of Edge Ideals, One-Dimensional Simplicial Complexes, and Zero-Critical Exponents |
| `EdgeRingDepth` | 53 | Projective Dimension, Depth, and the Cohen–Macaulay Bound for Graph Edge Rings |
| `EdgeRingDim` | 53 | Krull Dimension, Functoriality, and Prime-Ideal Bounds for Graph Edge Rings |
| `EdgeRingLocalization` | 6 | Localization of Graph Edge Rings at Vertex Variables and Closed-Neighborhood Permanence |
| `EdgeSymbolicPower` | 24 | Minimal-Prime Primary Decomposition and Symbolic Powers of Edge Ideals |
| `FVector` | 103 | Combinatorial f-Vectors, h-Vectors, h-Polynomials, and Dehn–Sommerville Symmetry |
| `FacetIdeal` | 70 | Facet Ideals, Minimal Vertex Covers, and Jaramillo–Villarreal Colon Theory |
| `FiberPartitionBound` | 2 | Popescu's Fiber-Partition Lower Bound on Stanley Depth |
| `HilbertSeries` | 23 | Hilbert Series and Combinatorial Krull Dimension of Stanley–Reisner Rings |
| `Hochster` | 12 | Hochster's Formula for Graded Betti Numbers of Stanley–Reisner Face Rings and Edge Rings |
| `HochsterConfig` | 23 | Hochster Configurations and Gallai–Edmonds Blowup Weights |
| `HypergraphEdgeIdeal` | 29 | Hypergraph Edge Ideals and Multigraded / Weighted Hilbert Series |
| `KoszulBetti` | 22 | Koszul Homology Characterization of Polynomial Graded Betti Numbers |
| `MaximalStanleyDepth` | 5 | Stanley Depth of Homogeneous Maximal Coordinate Ideals |
| `MonomialSize` | 37 | Size, Bigsize, and Graded Depth of Squarefree Monomial Ideals |
| `MultidegreeDuality` | 13 | Graded Stanley–Reisner Objects and Multidegree Koszul Decomposition |
| `PathIdeal` | 56 | Path Ideals of Simple Graphs and Path Graphs |
| `ReducedHomology` | 36 | Simplicial Links and Augmented Simplicial Homology of Lower Sets |
| `ShellableCM` | 5 | Coordinate Prime Heights and Cohen–Macaulayness of Shellable Stanley–Reisner Rings |
| `SizeLowerBound` | 20 | Herzog–Vlădoiu–Popescu and Bigsize Lower Bounds on Stanley Depth |
| `SmallDimensionStanley` | 7 | Stanley Depth in Dimension Two and Cohen–Macaulay Graded Depth |
| `SquarefreeSplitting` | 31 | Variable Splitting and Popescu's Splitting Lemmas |
| `Takayama` | 13 | Takayama's Formula for $\mathbb{Z}^V$-Graded Local Cohomology of Monomial Ideals |
| `TakayamaInvariants` | 24 | Takayama's Formula for $a_i$-Invariants and Depth-Zero Monomial Quotients |
| `VeryWellCovered` | 11 | Mahmoudi et al. Characterization of Cohen–Macaulay Very Well-Covered Graphs |
| `WheelCoverIdeal` | 16 | Associated Primes of Powers of Cover Ideals of Even Wheel Graphs |

### Bouquets, Kimura's Projective Dimension Theorem, and Chordal Graph Edge Rings

`PaperLib.RingTheory.StanleyReisner.Bouquet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/Bouquet.lean) · 85 public theorems · 12 definitions · 1,496 lines

Over a field `k` and finite vertex type `V`, this module develops Kimura's bouquet theory for projective dimension of graph edge rings `G.EdgeRing k = MvPolynomial V k ⧸ G.edgeIdeal k`, establishes Kimura's and Morelli's exact combinatorial formulas for projective dimension and depth of chordal graph edge rings, and proves the `P_4` sharpness witness (`SimpleGraph.pathFour`) for simplicial-vertex deletion.

**Main declarations**

- `SimpleGraph.isInducedMatching_iff_disjoint`, `SimpleGraph.Bouquet`, `SimpleGraph.Bouquet.verts`, `SimpleGraph.Bouquet.stems`, `SimpleGraph.Bouquet.map`, `SimpleGraph.bouquetFlowers`, `SimpleGraph.bouquetRoots`, `SimpleGraph.bouquetStems`, `SimpleGraph.AreVertexDisjointBouquets`, `SimpleGraph.IsStronglyDisjointBouquets`, `SimpleGraph.IsSemiStronglyDisjointBouquets`.
- `SimpleGraph.IsStronglyDisjointBouquets.isSemiStronglyDisjointBouquets`, `SimpleGraph.ncard_bouquetFlowers_le_edgeRingProjDim_of_isSemiStronglyDisjointBouquets`, `SimpleGraph.ncard_bouquetFlowers_le_edgeRingProjDim_of_isStronglyDisjointBouquets`.
- `SimpleGraph.edgeIdeal_sup_span_X`, `SimpleGraph.edgeIdeal_colon_singleton_X`, `SimpleGraph.edgeRingProjDim_le_max_deleteClosedNbr_deleteVert`, `SimpleGraph.IsChordal.exists_isSemiStronglyDisjointBouquets_ncard_eq_edgeRingProjDim`, `SimpleGraph.IsChordal.exists_isMinimalVertexCover_ncard_eq_edgeRingProjDim`, `SimpleGraph.IsChordal.isGreatest_ncard_bouquetFlowers`, `SimpleGraph.IsChordal.isGreatest_ncard_isMinimalVertexCover`, `SimpleGraph.IsChordal.edgeRingProjDim_eq_sSup_ncard_bouquetFlowers`, `SimpleGraph.IsChordal.edgeRingProjDim_eq_sSup_ncard_isMinimalVertexCover`.
- `SimpleGraph.indepNum_eq_max_deleteClosedNbr_deleteVert`, `SimpleGraph.IsSimplicial.indepNum_eq_deleteClosedNbr_add_one`, `SimpleGraph.IsMinimalVertexCover.neighborSet_union`, `SimpleGraph.min_deleteClosedNbr_deleteVert_le_edgeRingDepth`, `SimpleGraph.IsChordal.edgeRingDepth_le_deleteClosedNbr_add_one`, `SimpleGraph.IsChordal.min_le_edgeRingDepth_and_le_deleteClosedNbr_add_one`, `SimpleGraph.IsChordal.edgeRingProjDim_eq_max_of_adj_isSimplicial`, `SimpleGraph.IsChordal.edgeRingDepth_eq_min_of_adj_isSimplicial`, `SimpleGraph.IsPerfectElimination.isSimplicial_zero`.
- `SimpleGraph.pathFour`, `SimpleGraph.connected_pathFour`, `SimpleGraph.isPerfectElimination_pathFour`, `SimpleGraph.isChordal_pathFour`, `SimpleGraph.isSimplicial_pathFour_zero`, `SimpleGraph.edgeRingProjDim_pathFour`, `SimpleGraph.edgeRingDepth_pathFour`, `SimpleGraph.edgeRingProjDim_pathFour_deleteZero`, `SimpleGraph.edgeRingDepth_pathFour_deleteZero`, `SimpleGraph.edgeRingDepth_pathFour_deleteClosedNbrZero`, `SimpleGraph.min_lt_edgeRingDepth_pathFour`, `SimpleGraph.pathFour_simplicial_deletion_witness_rat`.

**Literature-linked results**

- *theorem, exact match* — Kimura's bouquet lower bounds on projective dimension of graph edge rings and exact combinatorial projective-dimension and depth formulas for chordal graph edge rings. (87 declarations; Kimura 2012; Morey 2010; Dao, Huneke & Schweig 2012; Herzog & Hibi 2010)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Kimura 2012](https://doi.org/10.1142/9789814383462_0009), *Non-vanishingness of Betti Numbers of Edge Ideals*; [Morey 2010](https://doi.org/10.1080/00927870903286900), *Depths of Powers of the Edge Ideal of a Tree*; [Dao, Huneke & Schweig 2012](https://doi.org/10.1007/s10801-012-0391-z), *Bounds on the regularity and projective dimension of ideals associated to graphs*


### Closed Neighborhood Ideals of Simple Graphs

`PaperLib.RingTheory.StanleyReisner.ClosedNeighborhood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/ClosedNeighborhood.lean) · 24 public theorems · 1 definitions · 801 lines

This module develops the closed neighborhood ideal `SimpleGraph.closedNeighborhoodIdeal` of a simple graph `G : SimpleGraph V` on a finite vertex type `V`, its monomial and squarefree monomial structure, exponent upper-set criteria for `NI(G)` and `NI(G) ^ 2`, combinatorial criteria for squarefree monomial and variable-multiplied squarefree monomial membership in `NI(G) ^ 2`, the colon-ideal characterization `(NI(G) ^ 2 : x_U) = idealOfVars V R`, graph isomorphism invariance of `NI(G)` and of the associated-prime condition `idealOfVars V k ∈ Ass(S / NI(G)^t)`, and explicit separation witnesses on `Fin 2` and `Fin 3`.

**Main declarations**

- `SimpleGraph.colon_singleton_eq_idealOfVars_iff`, `SimpleGraph.colon_singleton_monomial_eq_idealOfVars_iff`: colon-ideal characterizations for attaining `MvPolynomial.idealOfVars V R`.
- `SimpleGraph.closedNeighborhoodIdeal`, `SimpleGraph.closedNeighborhoodIdeal_def`, `SimpleGraph.closedNeighborhoodIdeal_eq_span_closedNeighborFinset`, `SimpleGraph.isSquarefreeMonomialIdeal_closedNeighborhoodIdeal`, `SimpleGraph.isMonomialIdeal_closedNeighborhoodIdeal`, `SimpleGraph.closedNeighborhoodIdeal_bot`, `SimpleGraph.closedNeighborhoodIdeal_top`, `SimpleGraph.closedNeighborhoodIdeal_ne_top`, `SimpleGraph.closedNeighborhoodIdeal_ne_bot`: closed neighborhood ideal, squarefree/monomial properties, extreme graph evaluations, and properness/non-zeroness.
- `SimpleGraph.mem_monomialUpperSet_closedNeighborhoodIdeal_iff`, `SimpleGraph.mem_monomialUpperSet_closedNeighborhoodIdeal_sq_iff`, `SimpleGraph.squarefreeMonomial_mem_closedNeighborhoodIdeal_sq_iff`, `SimpleGraph.X_mul_squarefreeMonomial_mem_closedNeighborhoodIdeal_sq_iff_of_notMem`, `SimpleGraph.X_mul_squarefreeMonomial_mem_closedNeighborhoodIdeal_sq_iff_of_mem`, `SimpleGraph.colon_singleton_squarefreeMonomial_eq_idealOfVars_iff`: exponent upper-set, squarefree-monomial membership, and maximal-variable-ideal colon criteria for `closedNeighborhoodIdeal` and its square.
- `SimpleGraph.Iso.map_closedNeighborhoodIdeal`, `SimpleGraph.Iso.isAssociatedPrime_idealOfVars_closedNeighborhoodIdeal_pow_iff`: graph isomorphism invariance of `closedNeighborhoodIdeal` and of maximal homogeneous associated primes of quotient powers.
- `SimpleGraph.mem_associatedPrimes_closedNeighborhoodIdeal_bot_sq_fin_two`, `SimpleGraph.notMem_associatedPrimes_closedNeighborhoodIdeal_top_sq_fin_three`, `SimpleGraph.exists_mem_associatedPrimes_closedNeighborhoodIdeal_sq_fin_two`, `SimpleGraph.exists_notMem_associatedPrimes_closedNeighborhoodIdeal_sq_fin_three`: explicit separation witnesses over `ℚ` on `Fin 2` and `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Squarefree monomial generation of closedNeighborhoodIdeal, combinatorial membership criteria in NI(G)^2, and colon-ideal characterization of when the homogeneous maximal ideal belongs to Ass(S / NI(G)^t). (24 declarations; Honeycutt & Sather-Wagstaff 2022; Nasernejad, Qureshi, Bandari & Musapaşaoğlu 2022; Herzog & Hibi 2010)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Honeycutt & Sather-Wagstaff 2022](https://doi.org/10.1007/s44007-021-00008-5), *Closed Neighborhood Ideals of Finite Simple Graphs*; [Nasernejad, Qureshi, Bandari & Musapaşaoğlu 2022](https://doi.org/10.1007/s00009-022-02107-1), *Dominating Ideals and Closed Neighborhood Ideals of Graphs*


### Heights, Unmixedness, Purity, and One-Dimensional Edge Rings in Stanley–Reisner Theory

`PaperLib.RingTheory.StanleyReisner.CohenMacaulay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/CohenMacaulay.lean) · 18 public theorems · 2 definitions · 1,328 lines

This module develops the bridge between simplicial combinatorics (heights of edge ideals, unmixedness and purity of Cohen–Macaulay face rings, and shellability/connectivity of `1`-dimensional complexes) and the Cohen–Macaulay property (`TauCeti.Ring.IsCohenMacaulay`), building on `PaperLib.RingTheory.StanleyReisner.ShellableCM`:

1. **Heights of graph edge ideals**: `SimpleGraph.height_edgeIdeal` (`(G.edgeIdeal k).height = G.vertexCoverNum`, using `MvPolynomial.height_coordVarIdeal` from `PaperLib.RingTheory.StanleyReisner.ShellableCM`), and the dimension–height identities `SimpleGraph.height_edgeIdeal_add_ringKrullDim_edgeRing` and `SimpleGraph.height_edgeIdeal_add_indepNum`.
2. **Unmixedness and purity of Cohen–Macaulay Stanley–Reisner and edge rings**: Every graph edge ideal `G.edgeIdeal k` over a field is radical and hence unmixed (`SimpleGraph.isUnmixed_edgeIdeal`), and if all maximal independent sets of `G` have equal cardinality `α`, then `G.edgeIdeal k` is height-unmixed of height `Nat.card V - α` (`SimpleGraph.isHeightUnmixed_edgeIdeal_of_forall_maximal_isIndepSet`). Conversely, if `K.StanleyReisnerRing k` (or `G.EdgeRing k`) is Cohen–Macaulay, then all maximal faces of `K` (respectively maximal independent sets of `G`) have equal cardinality, and any nonvoid `K` is pure (`PreAbstractSimplicialComplex.exists_isPure_of_isCohenMacaulay_stanleyReisnerRing`, `SimpleGraph.card_eq_of_isCohenMacaulay_edgeRing`).
3. **One-dimensional complexes and graph edge rings**: For `1`-dimensional abstract simplicial complexes on finite vertex sets, shellability is characterized by purity and preconnectedness of the `1`-skeleton (`AbstractSimplicialComplex.isShellable_one_iff_preconnected`, `AbstractSimplicialComplex.isShellable_one_iff_connected`), yielding `SimpleGraph.isCohenMacaulay_edgeRing_of_indepComplex` via `ShellableCM`.
4. **Domain-authentic witnesses over `ℚ`**: Positive and negative Cohen–Macaulayness witnesses on `Fin 3` and `Fin 4` over `ℚ`.

**Main declarations**

- `SimpleGraph.height_edgeIdeal`, `SimpleGraph.height_edgeIdeal_add_ringKrullDim_edgeRing`, `SimpleGraph.height_edgeIdeal_add_indepNum`
- `PreAbstractSimplicialComplex.card_eq_of_isCohenMacaulay_stanleyReisnerRing`, `PreAbstractSimplicialComplex.exists_isPure_of_isCohenMacaulay_stanleyReisnerRing`, `AbstractSimplicialComplex.card_eq_of_isCohenMacaulay_stanleyReisnerRing`, `AbstractSimplicialComplex.exists_isPure_of_isCohenMacaulay_stanleyReisnerRing`, `SimpleGraph.card_eq_of_isCohenMacaulay_edgeRing`, `SimpleGraph.isUnmixed_edgeIdeal`, `SimpleGraph.isHeightUnmixed_edgeIdeal_of_forall_maximal_isIndepSet`
- `AbstractSimplicialComplex.isShellable_one_iff_preconnected`, `AbstractSimplicialComplex.isShellable_one_iff_connected`, `SimpleGraph.isCohenMacaulay_edgeRing_of_indepComplex`
- `AbstractSimplicialComplex.isCohenMacaulay_stanleyReisnerRing_simplexBoundary_fin_three`, `SimpleGraph.twoDisjointEdgesCompl`, `SimpleGraph.twoDisjointEdgesCompl_def`, `SimpleGraph.not_isCohenMacaulay_edgeRing_twoDisjointEdgesCompl`, `PreAbstractSimplicialComplex.edgePlusVertexFinThree`, `PreAbstractSimplicialComplex.edgePlusVertexFinThree_def`, `PreAbstractSimplicialComplex.not_isCohenMacaulay_stanleyReisnerRing_edgePlusVertexFinThree`

**Literature-linked results**

- *theorem, exact match* — Equality height(G.edgeIdeal k) = G.vertexCoverNum, purity of Cohen--Macaulay Stanley--Reisner complexes, unmixedness of Cohen--Macaulay edge ideals, and equivalence of 1-dimensional shellability with connectedness. (18 declarations; Reisner 1976; Villarreal 1990; Björner 1980; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Reisner 1976](https://doi.org/10.1016/0001-8708(76)90114-6), *Cohen-Macaulay quotients of polynomial rings*; [Villarreal 1990](https://doi.org/10.1007/bf02568497), *Cohen-Macaulay graphs*; [Björner 1980](https://doi.org/10.1090/s0002-9947-1980-0570784-2), *Shellable and Cohen-Macaulay Partially Ordered Sets*


### Cohen–Macaulay Graph Edge Rings and Complete Bipartite Characterization

`PaperLib.RingTheory.StanleyReisner.CohenMacaulayGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/CohenMacaulayGraph.lean) · 21 public theorems · 1 definitions · 675 lines

Over a field `k`, this module defines Cohen–Macaulay graphs `SimpleGraph.IsCohenMacaulayGraph` via Cohen–Macaulayness of the edge ring `G.EdgeRing k = MvPolynomial V k ⧸ G.edgeIdeal k`, proves connectedness of `PrimeSpectrum (G.EdgeRing k)` over arbitrary vertex types, establishes the fundamental equivalence `G.IsCohenMacaulayGraph k ↔ G.edgeRingDepth k = G.edgeRingDim k` for finite graphs, deduces well-coveredness, the Ravindra–Gitler–Valencia bound, closures under `⊥`, `⊤`, and disjoint sums `⊕g`, and classifies all Cohen–Macaulay complete bipartite graphs.

**Main declarations**

- `SimpleGraph.IsCohenMacaulayGraph`, `SimpleGraph.isCohenMacaulayGraph_def`, `SimpleGraph.isCohenMacaulayGraph_iff`, `SimpleGraph.isCohenMacaulayGraph_iff_stanleyReisnerRing`, `SimpleGraph.Iso.isCohenMacaulayGraph_iff`, `SimpleGraph.isCohenMacaulayGraph_compl_cliqueComplex_iff`, `SimpleGraph.isCohenMacaulayGraph_iff_stanleyReisnerRing_compl_cliqueComplex`.
- `SimpleGraph.connectedSpace_primeSpectrum_edgeRing`, `SimpleGraph.isCohenMacaulayGraph_iff_edgeRingDepth_eq_edgeRingDim`, `SimpleGraph.isWellCovered_of_isCohenMacaulayGraph`, `SimpleGraph.two_mul_indepNum_le_natCard_of_isCohenMacaulayGraph`, `SimpleGraph.isCohenMacaulayGraph_bot`, `SimpleGraph.isCohenMacaulayGraph_top`, `SimpleGraph.isCohenMacaulayGraph_sum`.
- `SimpleGraph.edgeRingDepth_completeBipartiteGraph`, `SimpleGraph.edgeRingDim_completeBipartiteGraph`, `SimpleGraph.isCohenMacaulayGraph_completeBipartiteGraph_iff`, `SimpleGraph.isCohenMacaulayGraph_completeBipartiteGraph_iff_of_nonempty`, `SimpleGraph.isWellCovered_completeBipartiteGraph_iff`, `SimpleGraph.isCohenMacaulayGraph_top_fin_two_rat`, `SimpleGraph.not_isCohenMacaulayGraph_completeBipartiteGraph_fin_two_rat`, `SimpleGraph.isWellCovered_and_not_isCohenMacaulayGraph_completeBipartiteGraph_fin_two_rat`.

**Literature-linked results**

- *theorem, exact match* — Equivalence with depth = dim on EdgeRing, well-coveredness and the bound 2 * indepNum &lt;= |V|, disjoint-sum closure, and classification of Cohen--Macaulay K_{m,n} (m = n = 1 or min(m, n) = 0). (21 declarations; Villarreal 1990; Herzog & Hibi 2010; Villarreal 2000; Bruns & Herzog 1998)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Villarreal 1990](https://doi.org/10.1007/bf02568497), *Cohen-Macaulay graphs*


### Boolean Interval Partitions, Disjoint Products, and Variable Extension

`PaperLib.RingTheory.StanleyReisner.ConePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/ConePartition.lean) · 27 public theorems · 2 definitions · 1,162 lines

Combinatorial cone-partition machinery for monomial ideals over fields: Boolean interval partitions of squarefree monomial supports (Herzog–Vladoiu–Zheng, *J. Algebra* **322**, 2009), disjoint-union and disjoint-variable product decompositions of exponent cone partitions, existence of finite exponent cone partitions for monomial ideal subquotients, and exact variable-extension identities for `stanleyDepth` of monomial ideals, quotients, and subquotients, all proved under standard Lean axioms.

**Main declarations**

- `MvPolynomial.finsetIndicatorExp`, `MvPolynomial.memExponentCone_finsetIndicatorExp_iff`, `MvPolynomial.IsBooleanIntervalPartition`, `MvPolynomial.IsBooleanIntervalPartition.isExponentConePartition_support`, `MvPolynomial.IsBooleanIntervalPartition.le_stanleyDepth_ideal`, `MvPolynomial.IsBooleanIntervalPartition.le_stanleyDepth_quotient`, `MvPolynomial.one_le_stanleyDepth_ideal_of_isSquarefree`: Boolean interval partitions and lower bounds on Stanley depth.
- `MvPolynomial.isMonomialIdeal_map_rename`, `MvPolynomial.isMonomialIdeal_comap_rename`, `MvPolynomial.monomial_one_mem_map_rename_iff`, `MvPolynomial.monomial_one_mem_comap_rename_iff`, `MvPolynomial.isSquarefreeMonomialIdeal_map_rename`, `MvPolynomial.isSquarefreeMonomialIdeal_comap_rename`: monomial and squarefree monomial ideal stability under `MvPolynomial.rename`.
- `MvPolynomial.exists_isExponentConePartition_biUnion_of_pairwiseDisjoint`, `MvPolynomial.IsExponentConePartition.piecewise`, `MvPolynomial.exists_isExponentConePartition_subquotient`, `MvPolynomial.exists_isExponentConePartition_ideal`, `MvPolynomial.le_stanleyDepth_ideal_inf_disjoint`: disjoint-union, disjoint-variable product, and monomial-ideal/subquotient exponent cone partitions.
- `MvPolynomial.stanleyDepth_ideal_map_rename_subtype`, `MvPolynomial.stanleyDepth_quotient_map_rename_subtype`, `MvPolynomial.stanleyDepth_monomialSubquotient_map_rename_subtype`: exact variable-extension formulas for Stanley depth of monomial ideals, quotients, and subquotients.

**Literature-linked results**

- *theorem, exact match* — Induced exponent cone partitions from Boolean interval partitions of squarefree supports, Stanley depth lower bounds, and exact +1 variable-extension formulas for stanleyDepth. (27 declarations; Herzog, Vlădoiu & Zheng 2009; Shen 2009; Herzog & Hibi 2010)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Herzog, Vlădoiu & Zheng 2009](https://doi.org/10.1016/j.jalgebra.2008.01.006), *How to compute the Stanley depth of a monomial ideal*; [Shen 2009](https://doi.org/10.1016/j.jalgebra.2009.03.009), *Stanley depth of multigraded modules*


### Monomial Ideals, Galois Bijection, Alexander Duality, and Standard Monomial Basis

`PaperLib.RingTheory.StanleyReisner.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/Defs.lean) · 131 public theorems · 14 definitions · 1,084 lines

Ring-theoretic and order-theoretic foundations of Stanley–Reisner theory over arbitrary vertex types `ι` and commutative semirings or rings `R`, extending `PaperLib.AlgebraicTopology.ToricTopology.StanleyReisner`.

**Main declarations**

- `LowerSet.toSetLowerSet`, `LowerSet.ofSetLowerSet`, `LowerSet.IsFacet`, `LowerSet.facets`, `LowerSet.isFacet_compl_iff_isMinimalNonFace_alexanderDual`: finite-subset/subset lower-set bridge, facets, and facet–minimal-non-face Alexander duality.
- `MvPolynomial.IsMonomialIdeal`, `MvPolynomial.IsSquarefreeMonomialIdeal`, `MvPolynomial.IsMonomialIdeal.isHomogeneous`, `MvPolynomial.IsSquarefreeMonomialIdeal.isRadical`: monomial and squarefree monomial ideals, homogeneity, and radicality over `[IsReduced R]`.
- `MvPolynomial.stanleyReisnerComplex`, `MvPolynomial.stanleyReisnerOrderIso`, `MvPolynomial.coordVarIdeal`: Stanley–Reisner complex, Galois anti-isomorphism, and Alexander duality between minimal non-faces and facet prime ideals.
- `MvPolynomial.faceSupportedSubmodule`, `MvPolynomial.faceTruncate`, `MvPolynomial.stanleyReisnerLinearEquiv`, `MvPolynomial.stanleyReisnerMonomialBasis`: idempotent truncation, linear face-ring decomposition, and standard monomial `R`-basis.
- `MvPolynomial.exists_isMonomialIdeal`, `MvPolynomial.exists_not_isMonomialIdeal`, `MvPolynomial.exists_isSquarefreeMonomialIdeal`, `MvPolynomial.exists_not_isSquarefreeMonomialIdeal`: `[Nontrivial R]` `Fin 2` witnesses.

**Literature-linked results**

- *theorem, exact match* — Radicality of squarefree monomial ideals over reduced rings, order anti-isomorphism between squarefree monomial ideals and lower sets, facet--minimal-non-face Alexander duality, and free R-basis of face-supported monomials. (131 declarations; Reisner 1976; Hochster 1972; Eagon & Reiner 1998; Stanley 1996)

**Sources**: [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Reisner 1976](https://doi.org/10.1016/0001-8708(76)90114-6), *Cohen-Macaulay quotients of polynomial rings*; [Eagon & Reiner 1998](https://doi.org/10.1016/s0022-4049(97)00097-2), *Resolutions of Stanley-Reisner rings and Alexander duality*; [Hochster 1972](https://doi.org/10.2307/1970791), *Rings of Invariants of Tori, Cohen-Macaulay Rings Generated by Monomials, and Polytopes*


### Takayama's Degree Complexes and Simplicial Cone Vanishing

`PaperLib.RingTheory.StanleyReisner.DegreeComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/DegreeComplex.lean) · 27 public theorems · 5 definitions · 633 lines

Defines the coordinatewise positive part `MvPolynomial.intPosPart`, the negative support `MvPolynomial.negSupp` / `MvPolynomial.negSuppFinset`, and Takayama's degree complex `MvPolynomial.degreeComplex` of a monomial ideal `I` in `MvPolynomial V R`, proves the colon-radical identity `stanleyReisnerIdeal K (degreeComplex I a) = (I : x^a).radical` and the `0`-th critical exponent equivalence `degreeComplex I a = {∅} ↔ IsZeroCriticalExponent I a`, and establishes cone-apex vanishing for augmented simplicial homology and cohomology of lower sets along with its application to links of degree complexes. All proofs use standard Lean axioms.

**Main declarations**

- `MvPolynomial.intPosPart`, `MvPolynomial.negSupp`, `MvPolynomial.negSuppFinset`, `MvPolynomial.disjoint_negSupp_support_intPosPart`.
- `MvPolynomial.degreeComplex`, `MvPolynomial.degreeComplex_top`, `MvPolynomial.degreeComplex_anti`, `MvPolynomial.stanleyReisnerIdeal_degreeComplex`, `MvPolynomial.degreeComplex_eq_iic_empty_iff`.
- `MvPolynomial.finsetIndicator`, `MvPolynomial.prod_X_eq_monomial_finsetIndicator`, `MvPolynomial.prod_X_pow_mul_monomial`, `MvPolynomial.mem_degreeComplex_iff_forall_not_mem_monomial`, `MvPolynomial.mem_degreeComplex_of_eq_outside`.
- `LowerSet.subsingleton_augChainHomology_of_coneApex`, `LowerSet.subsingleton_augCochainHomology_of_coneApex`, `MvPolynomial.coneApex_link_degreeComplex`.

**Literature-linked results**

- *theorem, exact match* — Identity stanleyReisnerIdeal(degreeComplex I a) = sqrt(I : x^a), characterization of 0-th critical exponents via degreeComplex I a = {empty}, and acyclicity of simplicial cones. (27 declarations; Takayama 2005; Miller & Sturmfels 2005; Herzog & Hibi 2010)

**Sources**: [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Takayama 2005](https://doi.org/10.48550/arxiv.math/0503111), *Combinatorial characterizations of generalized Cohen-Macaulay monomial ideals*


### Combinatorial `e`-Polynomials, `e`-Vectors, and Dehn–Sommerville Symmetry

`PaperLib.RingTheory.StanleyReisner.EVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/EVector.lean) · 87 public theorems · 9 definitions · 911 lines

This module develops the combinatorial $e$-polynomial and $e$-vector of finite downward-closed families $\Delta : \mathrm{LowerSet}(\mathrm{Finset}\,\iota)$ and finite abstract simplicial complexes $\Gamma : \mathrm{AbstractSimplicialComplex}\,\iota$, together with face-dimension, augmented face and facet finsets, maximum face cardinality, and the alternating $f$-vector characterization of Dehn–Sommerville symmetry. All results are proved under standard Lean axioms.

**Main definitions**

- `LowerSet.ePolynomial`, `LowerSet.eVector`: combinatorial $e$-polynomial and $e$-vector entries for finite downward-closed families.
- `AbstractSimplicialComplex.faceDim`: combinatorial face dimension $|F| - 1 \in \mathbb{Z}$.
- `AbstractSimplicialComplex.augFacesFinset`, `AbstractSimplicialComplex.facetsFinset`, `AbstractSimplicialComplex.maxFaceCard`: augmented face finset, facet finset, and maximum face cardinality of a finite abstract simplicial complex.
- `AbstractSimplicialComplex.ePolynomial`, `AbstractSimplicialComplex.eCoeff`, `AbstractSimplicialComplex.IsDehnSommerville`: simplicial $e$-polynomial, $e$-vector entries, and Dehn–Sommerville symmetry.

**Main results**

- `LowerSet.ePolynomial_eq_sum_eVector`, `LowerSet.eVector_eq_sum_faceCount`, `LowerSet.isDehnSommerville_iff_eVector_eq`: monomial and binomial expansions of the $e$-vector and alternating $f$-vector characterization of Dehn–Sommerville symmetry for lower sets.
- `AbstractSimplicialComplex.faceCount_fin_zero`, `AbstractSimplicialComplex.faceCount_ofSetLowerSet_eq_augFaceCount`, `AbstractSimplicialComplex.dimension_eq_maxFaceCard_sub_one`: face-count and dimension bridges.
- `AbstractSimplicialComplex.eCoeff_maxFaceCard`, `AbstractSimplicialComplex.eCoeff_maxFaceCard_pos`, `AbstractSimplicialComplex.hVector_ofSetLowerSet_eq_hNumber`, `AbstractSimplicialComplex.isDehnSommerville_iff_eCoeff_eq`, `AbstractSimplicialComplex.isDehnSommerville_of_isEulerianSphere`: simplicial $h$-vector and $e$-vector Dehn–Sommerville characterizations and Eulerian sphere sufficiency.
- `AbstractSimplicialComplex.sum_alternating_choose_mul_choose`, `AbstractSimplicialComplex.isDehnSommerville_bot_iff`, `AbstractSimplicialComplex.dimension_top_of_nonempty`, `AbstractSimplicialComplex.ePolynomial_top`, `AbstractSimplicialComplex.not_isDehnSommerville_top`, `AbstractSimplicialComplex.isDehnSommerville_simplexBoundaryUniv`, `AbstractSimplicialComplex.eCoeff_simplexBoundaryUniv`, `AbstractSimplicialComplex.eCoeff_simplexBoundaryUniv_of_even`: explicit evaluations for `⊥`, `⊤`, and `simplexBoundaryUniv`.

**Literature-linked results**

- *theorem, exact match* — Binomial expansion identities relating f-vectors, h-vectors, and e-vectors and characterization of Dehn--Sommerville symmetry via e-vector equality. (87 declarations; Stanley 1996; Bruns & Herzog 1998; Miller & Sturmfels 2005)

**Sources**: [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*


### Edge Ideals, Vertex Cover Ideals, Independence and Clique Complexes, and Flag Duality

`PaperLib.RingTheory.StanleyReisner.EdgeIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/EdgeIdeal.lean) · 98 public theorems · 11 definitions · 920 lines

This module develops the combinatorial and commutative-algebraic Stanley–Reisner theory of simple graphs `G : SimpleGraph V` over arbitrary vertex types `V` and commutative semirings or rings `R`, without finiteness or decidability assumptions on `V`:

1. **Independence lower sets, independence complexes, minimal non-faces, and flagness**: `SimpleGraph.indepLowerSet` and `SimpleGraph.indepComplex`, their lattice laws, minimal finite non-faces (`G.indepLowerSet.IsMinimalNonFace τ ↔ ∃ u v, G.Adj u v ∧ τ = {u, v}`), and the theorem that every independence complex is a flag simplicial complex (`SimpleGraph.isFlag_indepComplex`).
2. **Clique lower sets, clique complexes, 1-skeleta, and Fröberg's flag equivalence**: `SimpleGraph.cliqueLowerSet`, `SimpleGraph.cliqueComplex`, complement duality with independence complexes, the 1-skeleton functor `AbstractSimplicialComplex.oneSkeleton`, and Fröberg's combinatorial characterization `K.IsFlag ↔ K.oneSkeleton.cliqueComplex = K`, bundled as the order isomorphism `SimpleGraph.cliqueComplexOrderIso : SimpleGraph V ≃o {K // K.IsFlag}`.
3. **Edge ideals, Stanley–Reisner identification, radicality, and edge rings**: `SimpleGraph.edgeIdeal`, the identity `G.edgeIdeal R = G.indepComplex.stanleyReisnerIdeal R`, the monomial support criterion `SimpleGraph.mem_edgeIdeal_iff`, radicality over reduced rings, faithfulness `G.edgeIdeal R ≤ H.edgeIdeal R ↔ G ≤ H`, complement Stanley–Reisner duality `G.cliqueComplex.stanleyReisnerIdeal R = Gᶜ.edgeIdeal R`, `SimpleGraph.EdgeRing`, and the canonical `R`-algebra isomorphism `SimpleGraph.edgeRingAlgEquivStanleyReisnerRing`.
4. **Vertex covers, cover ideals, and edge–cover Alexander duality**: Alexander duality between `G.indepLowerSet` and `G.IsVertexCover`, minimal vertex covers `SimpleGraph.IsMinimalVertexCover`, the vertex-cover ideal `SimpleGraph.coverIdeal`, its finite vertex-cover span characterization, and the edge–cover Alexander duality decompositions of `G.coverIdeal R` and `G.edgeIdeal R` into intersections of coordinate prime ideals.
5. **Domain-authentic witnesses on `Fin 3`**: explicit evaluations of `edgeIdeal` and `coverIdeal` on `⊤` ($K_3$) and `⊥` over `Fin 3`, together with nontriviality and non-tautology witnesses.

**Main declarations**

- `SimpleGraph.indepLowerSet`, `SimpleGraph.indepComplex`, `SimpleGraph.faceIdeal_indepComplex`, `SimpleGraph.isMinimalNonFace_indepLowerSet_iff`, `SimpleGraph.isMinimalNonFace_indepComplex_iff`, `SimpleGraph.isFlag_indepComplex`: independence lower set, independence simplicial complex, minimal non-faces as edges, and flagness.
- `SimpleGraph.cliqueLowerSet`, `SimpleGraph.cliqueComplex`, `SimpleGraph.cliqueLowerSet_eq_indepLowerSet_compl`, `SimpleGraph.cliqueComplex_eq_indepComplex_compl`, `SimpleGraph.isFlag_cliqueComplex`, `AbstractSimplicialComplex.oneSkeleton`, `SimpleGraph.oneSkeleton_cliqueComplex`, `AbstractSimplicialComplex.le_cliqueComplex_oneSkeleton`, `AbstractSimplicialComplex.isFlag_iff_cliqueComplex_oneSkeleton_eq_self`, `SimpleGraph.cliqueComplexOrderIso`: clique lower set, clique complex, 1-skeleton, and Fröberg's order isomorphism between simple graphs and flag abstract simplicial complexes.
- `SimpleGraph.edgeIdeal`, `SimpleGraph.edgeIdeal_eq_stanleyReisnerIdeal_indepLowerSet`, `SimpleGraph.edgeIdeal_eq_stanleyReisnerIdeal_indepComplex`, `SimpleGraph.mem_edgeIdeal_iff`, `SimpleGraph.isRadical_edgeIdeal`, `SimpleGraph.edgeIdeal_le_edgeIdeal_iff`, `SimpleGraph.edgeIdeal_inj`, `SimpleGraph.stanleyReisnerIdeal_cliqueComplex`, `SimpleGraph.EdgeRing`, `SimpleGraph.edgeRingAlgEquivStanleyReisnerRing`: edge ideal, Stanley–Reisner identification, support criterion, radicality, faithfulness, and edge ring.
- `SimpleGraph.mem_alexanderDual_indepLowerSet_iff`, `SimpleGraph.IsMinimalVertexCover`, `SimpleGraph.coverIdeal`, `SimpleGraph.mem_coverIdeal_iff`, `SimpleGraph.coverIdeal_eq_span_isVertexCover`, `SimpleGraph.coverIdeal_eq_iInf_span_pair_X`, `SimpleGraph.edgeIdeal_eq_iInf_span_X_isVertexCover`: vertex covers, cover ideal, and edge–cover Alexander duality.
- `SimpleGraph.edgeIdeal_top_fin_three`, `SimpleGraph.coverIdeal_top_fin_three`, `SimpleGraph.exists_edgeIdeal_ne_bot_fin_three`, `SimpleGraph.exists_edgeIdeal_eq_bot_fin_three`: explicit `Fin 3` witnesses.

**Literature-linked results**

- *theorem, exact match* — Identification of EdgeRing(G) with the Stanley--Reisner ring of the independence complex, Froberg's equivalence between flag simplicial complexes and quadratic edge ideals, and Alexander duality between edgeIdeal and coverIdeal. (100 declarations; Villarreal 1990; Fröberg 1990; Hà & Van Tuyl 2007; Herzog & Hibi 2010)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Villarreal 1990](https://doi.org/10.1007/bf02568497), *Cohen-Macaulay graphs*; [Fröberg 1990](https://doi.org/10.4064/-26-2-57-70), *On Stanley-Reisner rings*; [Hà & Van Tuyl 2007](https://doi.org/10.1007/s10801-007-0079-y), *Monomial ideals, edge ideals of hypergraphs, and their graded Betti numbers*


### Normality of Edge Ideals, Vertex-Cover Ideals, and Associated Primes

`PaperLib.RingTheory.StanleyReisner.EdgeIdealNormality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/EdgeIdealNormality.lean) · 20 public theorems · 3 definitions · 1,470 lines

This module develops the combinatorial commutative algebra of normal edge ideals, normal vertex-cover ideals, and associated primes of hypergraph and graph edge ideals over fields:

1. **Simis–Vasconcelos–Villarreal / Gitler–Villarreal normality criterion for edge ideals**: `(G.edgeIdeal K).IsNormalIdeal ↔ ¬ G.HasHochsterConfig` over a field `K` and finite `G`, proved via LP integral closure and Gallai–Edmonds blowups.
2. **Villarreal bipartite cover-ideal normality and Dupont–Muñoz George–Villarreal duality**: every bipartite graph has normal vertex-cover ideal (`PaperLib.SimpleGraph.IsBipartite.isNormalIdeal_coverIdeal`), and when `G.indepNum ≤ 2`, normality of `G.coverIdeal K` is equivalent to normality of `Gᶜ.edgeIdeal K` and to `¬ Gᶜ.HasHochsterConfig`.
3. **Minimal vertex covers and associated primes**: `PaperLib.Hypergraph.isMinimalVertexCover_iff_mem_associatedPrimes` and `PaperLib.SimpleGraph.isMinimalVertexCover_iff_mem_associatedPrimes`.
4. **Concrete normality and non-normality examples over `ℚ`**: `K₃ ⊔ K₃` on `Fin 6`, `C₅` on `Fin 5`, `K₂,₂` on `Fin 4`, and `(C₅ ⊔ C₅)ᶜ` on `Fin 10` (`indepNum = 2`).

**Main definitions**

- `PaperLib.SimpleGraph.k3DisjUnion`: disjoint union `K₃ ⊔ K₃` on `Fin 6`.
- `PaperLib.SimpleGraph.k22Fin4`: complete bipartite graph `K₂,₂` on `Fin 4`.
- `PaperLib.SimpleGraph.c5DisjUnion`: disjoint union `C₅ ⊔ C₅` on `Fin 10`.

**Main results**

- `PaperLib.SimpleGraph.isNormalIdeal_edgeIdeal_iff`, `PaperLib.SimpleGraph.not_isNormalIdeal_edgeIdeal_iff`.
- `PaperLib.SimpleGraph.IsBipartite.isNormalIdeal_coverIdeal`, `PaperLib.SimpleGraph.isNormalIdeal_coverIdeal_iff_compl_edgeIdeal`, `PaperLib.SimpleGraph.isNormalIdeal_coverIdeal_iff_not_compl_hasHochsterConfig`, `PaperLib.SimpleGraph.not_isNormalIdeal_coverIdeal_and_indepNum_le_two_imp`.
- `PaperLib.Hypergraph.isMinimalVertexCover_iff_mem_associatedPrimes`, `PaperLib.SimpleGraph.isMinimalVertexCover_iff_mem_associatedPrimes`.
- `PaperLib.SimpleGraph.hasHochsterConfig_k3DisjUnion`, `PaperLib.SimpleGraph.not_isNormalIdeal_edgeIdeal_k3DisjUnion`, `PaperLib.SimpleGraph.not_hasHochsterConfig_cycleGraph_five`, `PaperLib.SimpleGraph.isNormalIdeal_edgeIdeal_cycleGraph_five`, `PaperLib.SimpleGraph.isBipartite_k22Fin4`, `PaperLib.SimpleGraph.isNormalIdeal_coverIdeal_k22Fin4`, `PaperLib.SimpleGraph.hasHochsterConfig_c5DisjUnion`, `PaperLib.SimpleGraph.indepNum_c5DisjUnion_compl`, `PaperLib.SimpleGraph.not_isNormalIdeal_coverIdeal_c5DisjUnion_compl`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of normality of G.edgeIdeal K with absence of disjoint odd-cycle Hochster configurations, normality of bipartite cover ideals, complement duality when indepNum &lt;= 2, and minimal vertex-cover bijection with Ass(S / I(H)). (23 declarations; Simis, Vasconcelos & Villarreal 1994; Simis, Vasconcelos & Villarreal 1998; Gitler, Reyes & Villarreal 2005; Hà & Van Tuyl 2007)

**Sources**: [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Simis, Vasconcelos & Villarreal 1998](https://doi.org/10.1006/jabr.1997.7171), *The Integral Closure of Subrings Associated to Graphs*; [Simis, Vasconcelos & Villarreal 1994](https://doi.org/10.1006/jabr.1994.1192), *On the Ideal Theory of Graphs*; [Gitler, Reyes & Villarreal 2005](https://doi.org/10.1090/conm/376/06963), *Blowup algebras of ideals of vertex covers of bipartite graphs*; [Hà & Van Tuyl 2007](https://doi.org/10.1007/s10801-007-0079-y), *Monomial ideals, edge ideals of hypergraphs, and their graded Betti numbers*


### Powers of Edge Ideals, One-Dimensional Simplicial Complexes, and Zero-Critical Exponents

`PaperLib.RingTheory.StanleyReisner.EdgeIdealPowers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/EdgeIdealPowers.lean) · 75 public theorems · 11 definitions · 1,440 lines

Flags: 2 formalization caveats

Combinatorial commutative algebra of powers of edge ideals and one-dimensional simplicial complexes of simple graphs `G : SimpleGraph V`: one-dimensional complexes and the Minh–Vu degree-3 power lemma, generator degrees, `0`-th critical exponents, variable restriction, monomial order, good decompositions, powers of edge ideals, Banerjee / Chu–Herzog–Lu odd-walk augmentation, squarefree remainders, bipartite vanishing, and the Herzog–Hibi dominating-triangle equivalence.

**Main declarations**

- `SimpleGraph.oneDimLowerSet`, `SimpleGraph.oneDimComplex`, `SimpleGraph.isMinimalNonFace_oneDimLowerSet_iff`, `SimpleGraph.stanleyReisnerIdeal_oneDimComplex_eq_edgeIdeal_compl_of_cliqueFree`, `SimpleGraph.monomial_mem_oneDimStanleyReisnerIdeal_pow_of_deg_ge`.
- `MvPolynomial.maxGeneratorDeg`, `MvPolynomial.IsZeroCriticalExponent`, `MvPolynomial.isZeroCriticalExponent_iff`, `MvPolynomial.lt_maxGeneratorDeg_of_isZeroCriticalExponent`, `MvPolynomial.finite_isZeroCriticalExponent`, `MvPolynomial.restrictMonomialIdeal`, `MvPolynomial.monomialOrder`, `MvPolynomial.IsGoodDecomposition`, `MvPolynomial.exists_isGoodDecomposition`.
- `SimpleGraph.edgeMultisetExponent`, `SimpleGraph.monomial_mem_edgeIdeal_pow_iff`, `SimpleGraph.mem_minimalMonomialExponents_edgeIdeal_pow_iff`, `SimpleGraph.Walk.evenEdges`, `SimpleGraph.Walk.oddEdges`, `SimpleGraph.edge_mul_add_mem_edgeIdeal_pow_of_odd_walk`, `SimpleGraph.exists_odd_walk_of_edge_mul_mem_edgeIdeal_pow`.
- `SimpleGraph.isSquarefree_of_isGoodDecomposition_isZeroCriticalExponent`, `SimpleGraph.not_isZeroCriticalExponent_edgeIdeal_pow_of_isBipartite`, `SimpleGraph.HasDominatingTriangle`, `SimpleGraph.exists_isZeroCriticalExponent_edgeIdeal_pow_of_hasDominatingTriangle`, `SimpleGraph.exists_isZeroCriticalExponent_edgeIdeal_sq_iff_hasDominatingTriangle`.

**Literature-linked results**

- *theorem, exact match* — Degree-3 power containment for 1-dimensional Stanley--Reisner ideals, odd-walk colon augmentation for powers of edge ideals, bipartite critical-exponent vanishing, and dominating-triangle characterization. (75 declarations; Banerjee 2015; Minh & Trung 2010; Herzog & Hibi 2010; Villarreal 2000)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Banerjee 2015](https://doi.org/10.1007/s10801-014-0537-2), *The regularity of powers of edge ideals*; [Minh & Trung 2010](https://doi.org/10.1016/j.aim.2010.08.005), *Cohen–Macaulayness of monomial ideals and symbolic powers of Stanley–Reisner ideals*


### Projective Dimension, Depth, and the Cohen–Macaulay Bound for Graph Edge Rings

`PaperLib.RingTheory.StanleyReisner.EdgeRingDepth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/EdgeRingDepth.lean) · 53 public theorems · 8 definitions · 1,353 lines

Flags: 3 formalization caveats

Over a field `k` and finite vertex type `V`, this module develops the graded homological invariants `SimpleGraph.edgeRingDim`, `SimpleGraph.edgeRingProjDim`, and `SimpleGraph.edgeRingDepth` of a graph edge ring `G.EdgeRing k = MvPolynomial V k ⧸ G.edgeIdeal k` (across independent universes for `V` and `k`), proves the graded Auslander–Buchsbaum formula, disjoint-sum additivity, minimal vertex-cover and degree lower bounds on projective dimension, unmixedness of edge rings satisfying `edgeRingDepth = edgeRingDim`, Ravindra's combinatorial bound `2 * G.indepNum ≤ Nat.card V` for well-covered graphs without isolated vertices (and the resulting Gitler–Valencia bound for Cohen–Macaulay edge rings), and concrete evaluations and sharpness witnesses.

**Main declarations**

- `SimpleGraph.isSquarefreeMonomialIdeal_edgeIdeal`, `SimpleGraph.isMonomialIdeal_edgeIdeal`, `SimpleGraph.isHomogeneous_edgeIdeal`, `SimpleGraph.edgeIdeal_le_idealOfVars`, `SimpleGraph.edgeIdeal_lt_idealOfVars`, `SimpleGraph.edgeIdeal_sum`.
- `SimpleGraph.edgeRingDim`, `SimpleGraph.edgeRingProjDim`, `SimpleGraph.edgeRingDepth`, `SimpleGraph.edgeRingDim_eq_indepNum`, `SimpleGraph.coe_edgeRingDim`, `SimpleGraph.coe_edgeRingProjDim`, `SimpleGraph.coe_edgeRingDepth`, `SimpleGraph.coe_edgeRingProjDim_eq_polyPd`.
- `SimpleGraph.edgeRingProjDim_add_edgeRingDepth`, `SimpleGraph.edgeRingProjDim_add_edgeRingDepth_eq_card`, `SimpleGraph.edgeRingProjDim_le_natCard`, `SimpleGraph.edgeRingProjDim_le_card`, `SimpleGraph.one_le_edgeRingDepth`, `SimpleGraph.edgeRingProjDim_lt_natCard`, `SimpleGraph.edgeRingProjDim_lt_card`, `SimpleGraph.edgeRingProjDim_bot`, `SimpleGraph.edgeRingDepth_bot`, `SimpleGraph.edgeRingProjDim_of_isEmpty`, `SimpleGraph.edgeRingDepth_of_isEmpty`, `SimpleGraph.Iso.edgeRingDim_eq`, `SimpleGraph.Iso.edgeRingProjDim_eq`, `SimpleGraph.Iso.edgeRingDepth_eq`, `SimpleGraph.edgeRingDim_sum`, `SimpleGraph.edgeRingProjDim_sum`, `SimpleGraph.edgeRingDepth_sum`.
- `SimpleGraph.isMinimalVertexCover_compl_iff`, `SimpleGraph.ncard_le_edgeRingProjDim_of_isMinimalVertexCover`, `SimpleGraph.card_le_edgeRingProjDim_of_isMinimalVertexCover`, `SimpleGraph.edgeRingDepth_le_indepNum`, `SimpleGraph.edgeRingDepth_le_edgeRingDim`, `SimpleGraph.edgeRingDepth_top`, `SimpleGraph.edgeRingProjDim_top`, `SimpleGraph.ncard_neighborSet_le_edgeRingProjDim`, `SimpleGraph.degree_le_edgeRingProjDim`.
- `SimpleGraph.ncard_eq_indepNum_of_edgeRingDepth_eq_edgeRingDim`, `SimpleGraph.two_mul_indepNum_le_natCard_of_maximal_indepSet_ncard_eq`, `SimpleGraph.two_mul_indepNum_le_natCard_of_edgeRingDepth_eq_edgeRingDim`, `SimpleGraph.two_mul_indepNum_le_card_of_edgeRingDepth_eq_edgeRingDim`, `SimpleGraph.Connected.two_mul_indepNum_le_natCard_of_edgeRingDepth_eq_edgeRingDim`, `SimpleGraph.Connected.two_mul_indepNum_le_card_of_edgeRingDepth_eq_edgeRingDim`.
- `SimpleGraph.edgeRingProjDim_bot_fin_one`, `SimpleGraph.edgeRingDepth_bot_fin_one`, `SimpleGraph.edgeRingDim_bot_fin_one`, `SimpleGraph.isolated_vertex_sharpness_bot_fin_one`, `SimpleGraph.two_matching_fin_two_attain_cm_bound`.

**Literature-linked results**

- *theorem, exact match* — Graded Auslander--Buchsbaum identity projDim + depth = |V|, disjoint-sum additivity, minimal vertex-cover bounds on projective dimension, and Ravindra's 2 * indepNum &lt;= |V| bound. (53 declarations; Villarreal 1990; Morey 2010; Dao, Huneke & Schweig 2012; Bruns & Herzog 1998)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Villarreal 1990](https://doi.org/10.1007/bf02568497), *Cohen-Macaulay graphs*; [Morey 2010](https://doi.org/10.1080/00927870903286900), *Depths of Powers of the Edge Ideal of a Tree*; [Dao, Huneke & Schweig 2012](https://doi.org/10.1007/s10801-012-0391-z), *Bounds on the regularity and projective dimension of ideals associated to graphs*


### Krull Dimension, Functoriality, and Prime-Ideal Bounds for Graph Edge Rings

`PaperLib.RingTheory.StanleyReisner.EdgeRingDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/EdgeRingDim.lean) · 53 public theorems · 3 definitions · 698 lines

This module develops Krull dimension formulas, functoriality under graph morphisms, and prime-ideal variable-count lower bounds for edge ideals `G.edgeIdeal R` and edge rings `G.EdgeRing R` of simple graphs `G : SimpleGraph V`.

**Main declarations**

- `SimpleGraph.iSup_add_natCard_mem_indepLowerSet_eq`, `SimpleGraph.iSup_natCard_mem_indepLowerSet_eq_indepNum`, `SimpleGraph.vertexCoverNum_add_indepNum_eq_natCard`.
- `SimpleGraph.ringKrullDim_edgeRing_of_isNoetherianRing`, `SimpleGraph.ringKrullDim_edgeRing`, `SimpleGraph.ringKrullDim_edgeRing_compl_of_isNoetherianRing`, `SimpleGraph.ringKrullDim_edgeRing_compl`, `SimpleGraph.ringKrullDim_edgeRing_bot`, `SimpleGraph.ringKrullDim_edgeRing_top`, `SimpleGraph.ringKrullDim_edgeRing_of_isEmpty`, `SimpleGraph.ringKrullDim_edgeRing_anti`, `SimpleGraph.ringKrullDim_edgeRing_add_vertexCoverNum`.
- `SimpleGraph.edgeIdeal_le_comap_rename`, `SimpleGraph.map_rename_edgeIdeal_le`, `SimpleGraph.comap_rename_edgeIdeal_of_injective`, `SimpleGraph.edgeIdeal_mono_induced`, `SimpleGraph.rename_mem_edgeIdeal_iff_of_embedding`, `SimpleGraph.map_rename_edgeIdeal_of_iso`, `SimpleGraph.edgeRingMap`, `SimpleGraph.edgeRingMap_injective_of_embedding`, `SimpleGraph.edgeRingAlgEquivOfIso`, `SimpleGraph.ringKrullDim_edgeRing_eq_of_iso`.
- `SimpleGraph.edgeIdeal_le_prime_iff`, `SimpleGraph.edgeIdeal_le_iff_isVertexCover_of_isPrime`, `SimpleGraph.edgeIdeal_le_iff_isIndepSet_of_isPrime`, `SimpleGraph.vertexCoverNum_le_encard_X_mem_of_edgeIdeal_le`, `SimpleGraph.ncard_not_X_mem_le_indepNum_of_edgeIdeal_le`, `SimpleGraph.natCard_le_ncard_X_mem_add_indepNum_of_edgeIdeal_le`, `SimpleGraph.sub_indepNum_le_ncard_X_mem_of_edgeIdeal_le`, `SimpleGraph.card_not_X_mem_le_indepNum_of_edgeIdeal_le`, `SimpleGraph.sub_indepNum_le_card_X_mem_of_edgeIdeal_le`.
- `SimpleGraph.cycleFour`, `SimpleGraph.ringKrullDim_edgeRing_top_fin_five`, `SimpleGraph.ringKrullDim_edgeRing_bot_fin_three`, `SimpleGraph.ringKrullDim_edgeRing_top_fin_zero`, `SimpleGraph.ringKrullDim_edgeRing_cycleFour`, `SimpleGraph.four_le_ncard_X_mem_of_edgeIdeal_top_fin_five_le`, `SimpleGraph.exists_isPrime_edgeIdeal_top_fin_five_ncard_eq_four`, `SimpleGraph.exists_not_comap_rename_edgeIdeal_eq`.

**Literature-linked results**

- *theorem, exact match* — Gallai identity vertexCoverNum + indepNum = |V|, Krull dimension formula ringKrullDim(G.EdgeRing R) = ringKrullDim R + G.indepNum over Noetherian rings, and prime-ideal variable-count lower bounds. (53 declarations; Villarreal 1990; Herzog & Hibi 2010; Villarreal 2000; Bruns & Herzog 1998)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Villarreal 1990](https://doi.org/10.1007/bf02568497), *Cohen-Macaulay graphs*


### Localization of Graph Edge Rings at Vertex Variables and Closed-Neighborhood Permanence

`PaperLib.RingTheory.StanleyReisner.EdgeRingLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/EdgeRingLocalization.lean) · 6 public theorems · 7 definitions · 487 lines

Over a commutative ring `R` and an arbitrary vertex type `V`, this module constructs the canonical `R`-algebra isomorphism between the localization `Localization.Away (G.edgeRingVar R t)` of the edge ring `G.EdgeRing R` at a vertex variable `G.edgeRingVar R t` and the Laurent polynomial ring over the edge ring of `G.induce (G.closedNeighborSet t)ᶜ`: `SimpleGraph.edgeRingAwayAlgEquivLaurent`.

**Main declarations**

- `SimpleGraph.edgeRingAwayAlgEquivLaurent`, `SimpleGraph.edgeRingAwayAlgEquivLaurent_algebraMap_self`, `SimpleGraph.edgeRingAwayAlgEquivLaurent_algebraMap_compl`, `SimpleGraph.edgeRingAwayAlgEquivLaurent_algebraMap_adj`: localization-to-Laurent isomorphism and evaluation formulas on vertex variables.
- `SimpleGraph.IsCohenMacaulayGraph.induce_compl_closedNeighborSet`, `SimpleGraph.IsCohenMacaulayGraph.induce_compl_setClosedNeighborSet`: preservation of Cohen–Macaulayness under deleting closed neighborhoods of vertices and finite independent sets.
- `SimpleGraph.isCohenMacaulayGraph_induce_compl_closedNeighborSet_top_fin_three_rat`: concrete non-vacuity witness on `⊤ : SimpleGraph (Fin 3)` over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Preservation of IsCohenMacaulayGraph under deleting the closed neighborhood N[t] of any vertex or N[S] of any finite independent set. (6 declarations; Villarreal 1990; Mahmoudi, Mousivand, Crupi et al. 2011; Herzog & Hibi 2010; Bruns & Herzog 1998)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Villarreal 1990](https://doi.org/10.1007/bf02568497), *Cohen-Macaulay graphs*; [Mahmoudi, Mousivand, Crupi et al. 2011](https://doi.org/10.1016/j.jpaa.2011.02.005), *Vertex decomposability and regularity of very well-covered graphs*


### Minimal-Prime Primary Decomposition and Symbolic Powers of Edge Ideals

`PaperLib.RingTheory.StanleyReisner.EdgeSymbolicPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/EdgeSymbolicPower.lean) · 24 public theorems · 1 definitions · 870 lines

For any simple graph `G : SimpleGraph V` and commutative semiring `R`, the edge ideal `G.edgeIdeal R` equals the intersection of the coordinate prime ideals `MvPolynomial.coordVarIdeal R C` over all minimal vertex covers `C` of `G` (`SimpleGraph.edgeIdeal_eq_iInf_isMinimalVertexCover`), and over a nontrivial commutative semiring without zero divisors these ideals form precisely `(G.edgeIdeal R).minimalPrimes` (`SimpleGraph.minimalPrimes_edgeIdeal_eq`). When `V` is finite, they form a finite minimal primary decomposition `SimpleGraph.minimalVertexCoverPrimes R G` of `G.edgeIdeal R`, which over an integral domain identifies `associatedPrimes` with `minimalPrimes` and `associatedSymbolicPow` with `minimalSymbolicPow`, expresses `(G.edgeIdeal R).associatedSymbolicPow n` as the intersection of ordinary powers `(MvPolynomial.coordVarIdeal R C) ^ n`, and characterizes monic monomial membership by `s ≤ ∑ v ∈ C, α v` across all minimal vertex covers `C : Finset V`.

**Main definitions**

- `SimpleGraph.minimalVertexCoverPrimes`: the finite set of coordinate prime ideals `MvPolynomial.coordVarIdeal R (C : Set V)` indexed by minimal vertex covers `C : Finset V` of `G` when `[Finite V]`.

**Main results**

- `SimpleGraph.exists_isMinimalVertexCover_subset`, `SimpleGraph.edgeIdeal_eq_iInf_isMinimalVertexCover`, `SimpleGraph.edgeIdeal_eq_iInf_isMinimalVertexCover_finset`, `SimpleGraph.edgeIdeal_eq_finsetInf_minimalVertexCoverPrimes`, `SimpleGraph.isMinimalPrimaryDecomposition_minimalVertexCoverPrimes`, `SimpleGraph.minimalPrimes_edgeIdeal_eq`: minimal vertex cover primary decomposition and minimal primes of edge ideals.
- `SimpleGraph.associatedPrimes_edgeIdeal_eq`, `SimpleGraph.associatedSymbolicPow_edgeIdeal_eq_minimalSymbolicPow`, `SimpleGraph.minimalSymbolicPow_edgeIdeal_eq_iInf_pow_isMinimalVertexCover`, `SimpleGraph.associatedSymbolicPow_edgeIdeal_eq_iInf_pow_isMinimalVertexCover`, `SimpleGraph.monomial_one_mem_associatedSymbolicPow_edgeIdeal_iff`, `SimpleGraph.isMonomialIdeal_associatedSymbolicPow_edgeIdeal`: associated primes, symbolic powers, coordinate-power intersections, and monomial membership criteria.
- `SimpleGraph.IsBipartite.associatedSymbolicPow_edgeIdeal_eq_pow`, `SimpleGraph.IsBipartite.minimalSymbolicPow_edgeIdeal_eq_pow`: Simis–Vasconcelos–Villarreal theorem for bipartite edge ideals.
- `SimpleGraph.associatedSymbolicPow_edgeIdeal_completeBipartiteGraph`, `SimpleGraph.associatedSymbolicPow_edgeIdeal_cycleGraph_even`, `SimpleGraph.associatedSymbolicPow_edgeIdeal_cycleGraph_four`, `SimpleGraph.X_prod_mem_associatedSymbolicPow_two_top_fin_three`, `SimpleGraph.X_prod_notMem_edgeIdeal_sq_top_fin_three`, `SimpleGraph.edgeIdeal_sq_lt_associatedSymbolicPow_two_top_fin_three`, `SimpleGraph.edgeIdeal_sq_lt_associatedSymbolicPow_two_cycleGraph_three`: bipartite equality and odd-cycle strict-separation examples.

**Literature-linked results**

- *theorem, exact match* — Equality I(G) = inf_{C minimal cover} P_C, identification of minimalPrimes and associatedPrimes of I(G), and symbolic power formula I(G)^{(n)} = inf_C P_C^n. (24 declarations; Simis, Vasconcelos & Villarreal 1994; Minh & Trung 2010; Herzog & Hibi 2010; Villarreal 2000)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Simis, Vasconcelos & Villarreal 1994](https://doi.org/10.1006/jabr.1994.1192), *On the Ideal Theory of Graphs*; [Minh & Trung 2010](https://doi.org/10.1016/j.aim.2010.08.005), *Cohen–Macaulayness of monomial ideals and symbolic powers of Stanley–Reisner ideals*


### Combinatorial f-Vectors, h-Vectors, h-Polynomials, and Dehn–Sommerville Symmetry

`PaperLib.RingTheory.StanleyReisner.FVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/FVector.lean) · 103 public theorems · 9 definitions · 887 lines

This module develops combinatorial face-cardinality strata, $f$-vectors, unreduced and reduced Euler characteristics, $f$-polynomials, $h$-polynomials, $h$-vectors, and Dehn–Sommerville palindromic symmetry for finite downward-closed families $\Delta : \mathrm{LowerSet}(\mathrm{Finset}\,V)$ on a finite vertex type $V$.

**Main declarations**

- `LowerSet.facesFinset`, `LowerSet.facesOfCard`, `LowerSet.faceCount`: finite set of faces, cardinality-$k$ face stratum, and cardinality-$k$ face number $f_{k-1}(\Delta)$, with simplex/boundary closed forms (`LowerSet.faceCount_top`, `LowerSet.faceCount_Iic`, `LowerSet.faceCount_Iio_of_lt`, `LowerSet.faceCount_Iio_self`) and fiberwise summation (`LowerSet.sum_faceCount`).
- `LowerSet.reducedEulerChar`, `LowerSet.eulerChar`: reduced and unreduced combinatorial Euler characteristics $\tilde{\chi}(\Delta)$ and $\chi(\Delta)$, alternating $f$-vector expansions (`LowerSet.reducedEulerChar_eq_sum_faceCount`), the bridge `LowerSet.eulerChar_eq_reducedEulerChar_add_faceCount_zero`, and closed forms on simplices (`LowerSet.reducedEulerChar_Iic_of_nonempty`, `LowerSet.eulerChar_Iic_of_nonempty`) and boundary spheres (`LowerSet.reducedEulerChar_Iio`).
- `LowerSet.fPolynomial`, `LowerSet.hPolynomial`, `LowerSet.hVector`: target-rank-$r$ $f$-polynomial $F_\Delta(X; r)$ and $h$-polynomial $H_\Delta(X; r)$ in $\mathbb{Z}[X]$, $h$-vector entries $h_j(\Delta; r) = [X^{r-j}] H_\Delta(X; r)$, shift equivalences (`LowerSet.hPolynomial_eq_fPolynomial_comp`, `LowerSet.hPolynomial_comp_X_add_one`), binomial conversion identities (`LowerSet.hVector_eq_sum_faceCount`, `LowerSet.faceCount_eq_sum_hVector`), special evaluations (`LowerSet.eval_one_hPolynomial`, `LowerSet.eval_zero_hPolynomial`, `LowerSet.hVector_self_eq_reducedEulerChar_of_card_le`, `LowerSet.sum_hVector_eq_faceCount_self`), and simplex/sphere closed forms (`LowerSet.fPolynomial_Iic`, `LowerSet.hPolynomial_Iic`, `LowerSet.hPolynomial_Iio`, `LowerSet.hVector_Iio`).
- `LowerSet.IsDehnSommerville`, `LowerSet.isDehnSommerville_Iio`, `LowerSet.isDehnSommerville_Iio_univ_fin_three`, `LowerSet.not_isDehnSommerville_top_fin_three`: palindromic Dehn–Sommerville symmetry $h_j(\Delta; r) = h_{r-j}(\Delta; r)$ for all $j \le r$, general simplex-boundary sphere theorem, Euler-characteristic obstruction, and concrete positive and negative witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Binomial transform relations between f-vectors and h-vectors, evaluation of h-polynomials at 1 (facet count / Euler characteristic), join multiplicativity, and Dehn--Sommerville equations. (104 declarations; Stanley 1996; Bruns & Herzog 1998; Miller & Sturmfels 2005; Herzog & Hibi 2010)

**Sources**: [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*


### Facet Ideals, Minimal Vertex Covers, and Jaramillo–Villarreal Colon Theory

`PaperLib.RingTheory.StanleyReisner.FacetIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/FacetIdeal.lean) · 70 public theorems · 9 definitions · 1,344 lines

For a lower set `F : LowerSet (Set ι)` over an arbitrary vertex type `ι` and a commutative semiring `R`, the *facet ideal* `MvPolynomial.facetIdeal R F` is the squarefree monomial ideal generated by the monomials `squarefreeMonomial R σ` indexed by the finite facets `σ : Finset ι` of `F`.

**Main declarations**

- `LowerSet.IsVertexCover`, `LowerSet.IsMinimalVertexCover`, `LowerSet.IsFacetIndep`, `LowerSet.facetNeighborSet`, `LowerSet.maximalFacetIndepSets`, `LowerSet.assocFacetIndepSets`, `LowerSet.maximalFacetIndepSets_subset_assocFacetIndepSets`: vertex covers, facet-independent sets, neighbor sets, and inclusion of maximal independent sets in associated independent sets.
- `MvPolynomial.facetIdeal`, `MvPolynomial.isSquarefreeMonomialIdeal_facetIdeal`, `MvPolynomial.isMonomialIdeal_facetIdeal`, `MvPolynomial.mem_facetIdeal_iff`, `MvPolynomial.squarefreeMonomial_mem_facetIdeal_iff`, `MvPolynomial.monomial_mem_facetIdeal_iff`, `MvPolynomial.minimalMonomialExponents_facetIdeal`: facet ideals, support criteria, and minimal monomial exponents.
- `MvPolynomial.facetIdeal_le_coordVarIdeal_iff`, `MvPolynomial.facetIdeal_eq_iInf_isVertexCover`, `MvPolynomial.facetIdeal_eq_iInf_isMinimalVertexCover`, `MvPolynomial.isMinimalPrime_facetIdeal_iff`, `MvPolynomial.mem_associatedPrimes_facetIdeal_iff`, `MvPolynomial.isAssociatedPrime_facetIdeal_iff`: vertex-cover primary intersections and minimal and associated primes of facet ideals.
- `MvPolynomial.IsSquarefreeMonomialIdeal.colon_singleton_monomial_eq_squarefreeMonomial`, `MvPolynomial.facetIdeal_colon_squarefreeMonomial`, `MvPolynomial.IsMonomialIdeal.exists_mem_support_colon_monomial_eq_coordVarIdeal`, `MvPolynomial.exists_finset_assocFacetIndepSets_card_le`, `MvPolynomial.sInf_deg_colon_facetIdeal_eq_sInf_card_assocFacetIndepSets`, `MvPolynomial.vNumber_facetIdeal_eq_sInf_card_assocFacetIndepSets`: Jaramillo–Villarreal colon formula and `v`-number characterization.
- `MvPolynomial.facetIdeal_pathFin3`, `MvPolynomial.pathFin3_sInf_deg_colon_eq_one`, `MvPolynomial.facetIdeal_twoSingletonsFin3`, `MvPolynomial.twoSingletonsFin3_sInf_deg_colon_eq_zero`: rational `Fin 3` non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Complement duality between minimal facet vertex covers and maximal facet-independent sets, primary decomposition of facetIdeal, and colon-ideal characterizations of associated primes. (70 declarations; Faridi 2002; Hà & Van Tuyl 2007; Herzog & Hibi 2010; Villarreal 2000)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Faridi 2002](https://doi.org/10.1007/s00229-002-0293-9), *The facet ideal of a simplicial complex*; [Hà & Van Tuyl 2007](https://doi.org/10.1007/s10801-007-0079-y), *Monomial ideals, edge ideals of hypergraphs, and their graded Betti numbers*


### Popescu's Fiber-Partition Lower Bound on Stanley Depth

`PaperLib.RingTheory.StanleyReisner.FiberPartitionBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/FiberPartitionBound.lean) · 2 public theorems · 0 definitions · 483 lines

Coordinate-splitting assembly of exponent cone partitions and Popescu's fiber-partition lower bound (`coordDecomposition_le_stanleyDepth`) for the Stanley depth of an intersection of coordinate prime ideals along a distinguished minimal prime component, together with its specialization under triple-union coverage (`coordDecomposition_le_stanleyDepth_of_triple_cover`), proved under standard Lean axioms.

**Main declarations**

- `MvPolynomial.coordDecomposition_le_stanleyDepth`: partitioning the exponent set of `I = ⨅ i : Fin s, coordVarIdeal K (A i)` by the vanishing locus `τ(γ)` inside a distinguished component `A p₀` bounds `stanleyDepth I` below by the minimum of the `A p₀`-projection term and the `τ`-fiber products `sdepth(J_τ) + sdepth(L_τ)`.
- `MvPolynomial.coordDecomposition_le_stanleyDepth_of_triple_cover`: whenever every three distinct prime supports cover all variables, every nontrivial fiber satisfies `τ.card = 1 ∨ τ.card = 2`.

**Literature-linked results**

- *theorem, exact match* — Coordinate-vanishing fiber partition bound on stanleyDepth of finite intersections of coordinate prime ideals and specialization under triple-union coverage. (2 declarations; Shen 2009; Herzog, Vlădoiu & Zheng 2009; Okazaki 2011)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Shen 2009](https://doi.org/10.1016/j.jalgebra.2009.03.009), *Stanley depth of multigraded modules*; [Herzog, Vlădoiu & Zheng 2009](https://doi.org/10.1016/j.jalgebra.2008.01.006), *How to compute the Stanley depth of a monomial ideal*; [Okazaki 2011](https://doi.org/10.1216/jca-2011-3-1-83), *A lower bound of Stanley depth of monomial ideals*


### Hilbert Series and Combinatorial Krull Dimension of Stanley–Reisner Rings

`PaperLib.RingTheory.StanleyReisner.HilbertSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/HilbertSeries.lean) · 23 public theorems · 6 definitions · 1,090 lines

Hilbert-series recurrences for graded quotients, polynomial-ring Hilbert series via multichoose coefficients, explicit rational and fraction-free Hilbert series formulas for Stanley–Reisner face rings in terms of face numbers and `h`-vectors, and combinatorial Krull dimension of Stanley–Reisner rings over fields.

**Main results**

- `GradedAlgebra.finrank_quotientPiece_add_eq_colon_add_sup`, `GradedAlgebra.finrank_quotientPiece_sup_singleton_of_lt`: degreewise dimension identities for the colon-ideal recurrence.
- `GradedAlgebra.hilbertSeries_quotientPiece_eq_X_pow_mul_colon_add_sup`, `MvPolynomial.hilbertSeries_quotient_eq_X_pow_mul_colon_add_sup`: exact colon-ideal Hilbert series recurrence `Hilb(A/I, t) = t^d * Hilb(A/(I : u), t) + Hilb(A/(I + (u)), t)`.
- `GradedAlgebra.hilbertSeries_quotientPiece_sup_ofList_of_isWeaklyRegular`, `MvPolynomial.hilbertSeries_quotient_idealOfList_of_isWeaklyRegular`, `MvPolynomial.hilbertSeries_quotient_sup_idealOfList_of_isWeaklyRegular`: Hilbert series of quotients by homogeneous weakly regular sequences.
- `MvPolynomial.hilbertSeries_mvPolynomial_mul_one_sub_X_pow`, `MvPolynomial.hilbertSeries_mvPolynomial_eq_invOfUnit_pow`, `MvPolynomial.hilbertSeries_quotient_idealOfList_mul_one_sub_X_pow`: Hilbert series of `k[σ]` and complete intersections.
- `MvPolynomial.hilbertSeries_stanleyReisnerRing_of_card_le`, `MvPolynomial.hilbertSeries_stanleyReisnerRing`, `MvPolynomial.hilbertSeries_stanleyReisnerRing_mul_one_sub_X_pow`, `MvPolynomial.hilbertSeries_stanleyReisnerRing_mul_one_sub_X_pow_eq_sum_hVector`, `MvPolynomial.coeff_hilbertSeries_stanleyReisnerRing_mul_one_sub_X_pow`: Stanley–Reisner Hilbert series in rational, fraction-free, and `h`-vector forms.
- `MvPolynomial.ringKrullDim_stanleyReisnerRing_eq_iSup_card`, `MvPolynomial.ringKrullDim_stanleyReisnerRing_eq_sup_card`, `MvPolynomial.sum_hVector_dim_pos_of_ne_bot`: combinatorial Krull dimension of `StanleyReisnerRing k Δ.toSetLowerSet` and pole-order nonvanishing.
- `MvPolynomial.hilbertSeries_edgePlusVertexFinThree_mul_sq`, `MvPolynomial.ringKrullDim_edgePlusVertexFinThree`, `MvPolynomial.hilbertSeries_simplexBoundary_fin_three_mul_sq`, `MvPolynomial.ringKrullDim_simplexBoundary_fin_three`, `MvPolynomial.colon_recurrence_edgePlusVertex_fin_three`: concrete `Fin 3` examples over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Additivity Hilb(A/I, t) = t^d Hilb(A/(I:u), t) + Hilb(A/(I+(u)), t), rational formula (1 - t)^d Hilb(k[Delta], t) = sum_i h_i t^i, and equality of Krull dimension with max face cardinality. (23 declarations; Stanley 1996; Bruns & Herzog 1998; Miller & Sturmfels 2005; Reisner 1976)

**Sources**: [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Reisner 1976](https://doi.org/10.1016/0001-8708(76)90114-6), *Cohen-Macaulay quotients of polynomial rings*


### Hochster's Formula for Graded Betti Numbers of Stanley–Reisner Face Rings and Edge Rings

`PaperLib.RingTheory.StanleyReisner.Hochster` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/Hochster.lean) · 12 public theorems · 0 definitions · 463 lines

Over a field `k` and a finite vertex type `V`, this module proves **Hochster's formula** under standard Lean axioms, expressing the graded Betti numbers `TauCeti.polyBetti` of any Stanley–Reisner face ring `K.StanleyReisnerRing k = MvPolynomial V k ⧸ K.stanleyReisnerIdeal k`, any Stanley–Reisner ideal `K.stanleyReisnerIdeal k`, any graph edge ring `G.EdgeRing k`, and any graph edge ideal `G.edgeIdeal k` as sums of order-free reduced simplicial Betti numbers `AbstractSimplicialComplex.orderFreeReducedBetti` of vertex-restricted subcomplexes `K.restrict ↑W` and induced-subgraph independence complexes `(G.induce ↑W).indepComplex`, together with extremal vanishing bounds and concrete `Fin 3` witnesses over `ℚ`.

**Main declarations**

- `AbstractSimplicialComplex.polyBetti_stanleyReisnerQuotientObj_zero`, `AbstractSimplicialComplex.polyBetti_stanleyReisnerQuotientObj_succ`, `AbstractSimplicialComplex.polyBetti_stanleyReisnerQuotientObj`, `AbstractSimplicialComplex.polyBetti_stanleyReisnerQuotientObj_eq_zero_of_lt_or_le`, `AbstractSimplicialComplex.polyBetti_stanleyReisnerQuotientObj_eq_zero_of_gt_card`, `AbstractSimplicialComplex.polyBetti_stanleyReisnerIdealObj`.
- `SimpleGraph.polyBetti_edgeRingObj_zero`, `SimpleGraph.polyBetti_edgeRingObj_succ`, `SimpleGraph.polyBetti_edgeRingObj`, `SimpleGraph.polyBetti_edgeIdealObj`.
- `AbstractSimplicialComplex.witness_hochster_simplexBoundary_finThree_rat`, `SimpleGraph.witness_hochster_edgeRing_top_finThree_rat`.

**Literature-linked results**

- *theorem, exact match* — Order-free Hochster formulas for polyBetti of Stanley--Reisner quotients, Stanley--Reisner ideals, graph edge rings, and graph edge ideals in terms of reduced Betti numbers of vertex restrictions. (12 declarations; Hochster 1972; Reisner 1976; Bruns & Herzog 1998; Miller & Sturmfels 2005)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Hochster 1972](https://doi.org/10.2307/1970791), *Rings of Invariants of Tori, Cohen-Macaulay Rings Generated by Monomials, and Polytopes*; [Reisner 1976](https://doi.org/10.1016/0001-8708(76)90114-6), *Cohen-Macaulay quotients of polynomial rings*


### Hochster Configurations and Gallai–Edmonds Blowup Weights

`PaperLib.RingTheory.StanleyReisner.HochsterConfig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/HochsterConfig.lean) · 23 public theorems · 13 definitions · 869 lines

Flags: 1 formalization caveat

This module defines Hochster configurations in simple graphs and develops the Gallai–Edmonds structure and matching-partition machinery on vertex blowup graphs used to characterize normal edge ideals and normal vertex-cover ideals:

1. **Hochster configurations (`SimpleGraph.HochsterConfig`, `SimpleGraph.HasHochsterConfig`)**: an induced pair of odd cycles `cycle₁ : cycleGraph k₁ ↪g G` and `cycle₂ : cycleGraph k₂ ↪g G` (`3 ≤ k₁`, `3 ≤ k₂`, `Odd k₁`, `Odd k₂`) with no cross-edges between their vertex sets.
2. **Gallai–Edmonds blowup weights and matching partitions**: twin invariance of Gallai–Edmonds sets on `SimpleGraph.blowupGraph G a`, odd-cycle extraction from non-bipartite factor-critical components, the LP dual weight `SimpleGraph.blowupWeightV`, and `SimpleGraph.exists_matching_partition`.

**Main declarations**

- `SimpleGraph.finSucc`, `SimpleGraph.finSucc_def`, `SimpleGraph.finPred`, `SimpleGraph.finPred_def`, `SimpleGraph.finPred_finSucc`, `SimpleGraph.finSucc_finPred`, `SimpleGraph.finSuccEquiv`, `SimpleGraph.finSuccEquiv_def`, `SimpleGraph.cycleGraph_adj_finSucc`, `SimpleGraph.ne_finPred`.
- `SimpleGraph.HochsterConfig`, `SimpleGraph.HochsterConfig.ext`, `SimpleGraph.HochsterConfig.disjoint`, `SimpleGraph.HochsterConfig.disjoint_neighborSetOf`, `SimpleGraph.HochsterConfig.map`, `SimpleGraph.HasHochsterConfig`, `SimpleGraph.hasHochsterConfig_def`, `SimpleGraph.hasHochsterConfig_iff`, `SimpleGraph.HasHochsterConfig.of_embedding`, `SimpleGraph.Iso.hasHochsterConfig_iff`, `SimpleGraph.HasHochsterConfig.not_isAcyclic`, `SimpleGraph.HasHochsterConfig.of_two_odd_cycles`.
- `SimpleGraph.blowupGraph`, `SimpleGraph.blowupGraph_def`, `SimpleGraph.blowupGraph_adj`, `SimpleGraph.blowupWeightV`, `SimpleGraph.blowupWeightV_of_eq_zero`, `SimpleGraph.blowupWeightV_le_two`, `SimpleGraph.two_le_blowupWeightV_add_of_adj`, `SimpleGraph.sum_blowupWeightV_mul_le`, `SimpleGraph.exists_matching_partition`.

**Literature-linked results**

- *theorem, exact match* — Graph-isomorphism invariance of HasHochsterConfig, twin invariance of Gallai--Edmonds sets on blowupGraph, and existence of matching/odd-cycle LP dual partitions. (23 declarations; Simis, Vasconcelos & Villarreal 1998; Gitler, Reyes & Villarreal 2005; Villarreal 2000)

**Sources**: [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Simis, Vasconcelos & Villarreal 1998](https://doi.org/10.1006/jabr.1997.7171), *The Integral Closure of Subrings Associated to Graphs*; [Gitler, Reyes & Villarreal 2005](https://doi.org/10.1090/conm/376/06963), *Blowup algebras of ideals of vertex covers of bipartite graphs*


### Hypergraph Edge Ideals and Multigraded / Weighted Hilbert Series

`PaperLib.RingTheory.StanleyReisner.HypergraphEdgeIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/HypergraphEdgeIdeal.lean) · 29 public theorems · 5 definitions · 996 lines

Edge ideals of arbitrary hypergraphs `H : Hypergraph V` over arbitrary vertex types `V` and commutative semirings or rings `R`, together with their multigraded formal Hilbert series `Hypergraph.multigradedHilbertSeries` in `MvPowerSeries V R` and locally finite weighted univariate Hilbert series `Hypergraph.weightedHilbertSeries` in `PowerSeries R`.

**Main declarations**

- `Hypergraph.edgeIdeal`, `Hypergraph.edgeIdeal_def`, `Hypergraph.isSquarefreeMonomialIdeal_edgeIdeal`, `Hypergraph.isMonomialIdeal_edgeIdeal`, `Hypergraph.monomial_mem_edgeIdeal_iff`, `Hypergraph.mem_edgeIdeal_iff`, `Hypergraph.edgeIdeal_bot`, `Hypergraph.edgeIdeal_mono`, `Hypergraph.isRadical_edgeIdeal`: edge ideals of hypergraphs, monomial support criteria, monotonicity, and radicality over reduced rings.
- `Hypergraph.multigradedHilbertSeries`, `Hypergraph.multigradedHilbertSeries_def`, `Hypergraph.coeff_multigradedHilbertSeries`, `Hypergraph.coeff_multigradedHilbertSeries_eq_ite_notMem_edgeIdeal`, `Hypergraph.multigradedHilbertSeries_bot`, `Hypergraph.multigradedHilbertSeries_eq_edgeInducedSeries_mul_bot`, `Hypergraph.multigradedHilbertSeries_bot_mul_prod_one_sub_X`, `Hypergraph.multigradedHilbertSeries_mul_prod_one_sub_X`: multigraded Hilbert series, the arbitrary-vertex edge-induced factorization identity, and the finite-`V` denominator product.
- `Hypergraph.weightedStandardMonomials`, `Hypergraph.weightedHilbertSeries`, `Hypergraph.weightedHilbertSeries_def`, `Hypergraph.coeff_weightedHilbertSeries`, `Hypergraph.weightedHilbertSeries_eq_weightedEdgeInducedSeries_mul_bot`, `Hypergraph.multipliable_one_sub_X_pow_weight`, `Hypergraph.isUnit_tprod_one_sub_X_pow_weight`, `Hypergraph.weightedHilbertSeries_bot_mul_tprod_one_sub_X_pow`, `Hypergraph.weightedHilbertSeries_mul_tprod_one_sub_X_pow`: weighted univariate Hilbert series, Euler-product convergence and invertibility, and the edge-induced numerator identity.
- `Hypergraph.edgeIdeal_fin3_witness`, `Hypergraph.multigradedHilbertSeries_fin3_witness`, `Hypergraph.weightedHilbertSeries_fin3_witness`: concrete `[Nontrivial]` witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Squarefree radicality of Hypergraph.edgeIdeal and inclusion-exclusion factorization of multigraded and weighted Hilbert series via edge-induced subhypergraph series at y = -1. (29 declarations; Hà & Van Tuyl 2007; Herzog & Hibi 2010; Miller & Sturmfels 2005)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Hà & Van Tuyl 2007](https://doi.org/10.1007/s10801-007-0079-y), *Monomial ideals, edge ideals of hypergraphs, and their graded Betti numbers*


### Koszul Homology Characterization of Polynomial Graded Betti Numbers

`PaperLib.RingTheory.StanleyReisner.KoszulBetti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/KoszulBetti.lean) · 22 public theorems · 37 definitions · 1,460 lines

Over a field `k` and a finite linearly ordered variable type `V`, this module constructs the internal-degree-`j` Koszul chain complex of any internally `ℤ`-graded `MvPolynomial V k`-module `M` and proves under standard Lean axioms that its homology dimensions compute `TauCeti.polyBetti`.

**Main declarations**

- `MvPolynomial.koszulFinsetSign`, `MvPolynomial.koszulMultidegreeIndicator`, `MvPolynomial.KoszulSubsetIdx`, `MvPolynomial.KoszulSubsetChain`, `MvPolynomial.koszulSubsetBoundary`, `MvPolynomial.KoszulSubsetHomology`, `MvPolynomial.subsingleton_koszulSubsetHomology_of_mem`, `MvPolynomial.homologyEquivPi`.
- `MvPolynomial.koszulDegreeChain`, `MvPolynomial.koszulDegreeBoundary`, `MvPolynomial.koszulDegreeOutBoundary`, `MvPolynomial.koszulDegreeHomology`, `MvPolynomial.koszulDegreeHomologyZeroEquiv`, `MvPolynomial.koszulDegreeChainMap`, `MvPolynomial.koszulDegreeHomologyEquivOfIso`.
- `MvPolynomial.subsingleton_koszulDegreeHomology_free_succ`, `MvPolynomial.finrank_koszulDegreeHomology_free_zero`, `MvPolynomial.polyBetti_eq_finrank_koszulDegreeHomology`.

**Literature-linked results**

- *theorem, exact match* — Boundary square-zero identities, contracting homotopy acyclicity on subsets containing a free variable, and equality dim_k H_i(K(x; M))_j = beta_{i,j}(M). (22 declarations; Eisenbud 1995; Bruns & Herzog 1998; Miller & Sturmfels 2005; Herzog & Hibi 2010)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*


### Stanley Depth of Homogeneous Maximal Coordinate Ideals

`PaperLib.RingTheory.StanleyReisner.MaximalStanleyDepth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/MaximalStanleyDepth.lean) · 5 public theorems · 0 definitions · 638 lines

Upper and three-block cyclic lower bounds for `stanleyDepth` of the homogeneous maximal ideal `coordVarIdeal K Set.univ` over a field `K` on a finite variable type `σ`, together with attainment of optimal exponent cone partitions for proper nonzero monomial ideals, proved under standard Lean axioms.

**Main declarations**

- `MvPolynomial.exists_optimal_conePartition_of_ideal`: attainment of `stanleyDepth` by a finite exponent cone partition for any nonzero monomial ideal.
- `MvPolynomial.stanleyDepth_coordVarIdeal_univ_le`: upper bound `stanleyDepth (coordVarIdeal K Set.univ) ≤ (Nat.card σ + 1) / 2` for nonempty `σ`.
- `MvPolynomial.le_stanleyDepth_coordVarIdeal_univ_three_split`: cyclic three-block lower bound for `stanleyDepth (coordVarIdeal K Set.univ)`.
- `MvPolynomial.two_le_stanleyDepth_coordVarIdeal_univ_of_three_le`: lower bound `2 ≤ sdepth(m)` whenever `3 ≤ Nat.card σ`.
- `MvPolynomial.stanleyDepth_coordVarIdeal_univ_fin_nine`: exact evaluation `sdepth(m_9) = 5`.

**Literature-linked results**

- *theorem, exact match* — Existence of optimal finite exponent cone partitions for nonzero monomial ideals, upper bound stanleyDepth(m) &lt;= ceil(n/2), cyclic three-block lower bound, and exact value on 9 variables. (5 declarations; Biró, Howard, Keller et al. 2009; Herzog, Vlădoiu & Zheng 2009; Shen 2009)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Biró, Howard, Keller et al. 2009](https://doi.org/10.1016/j.jcta.2009.07.008), *Interval partitions and Stanley depth*; [Herzog, Vlădoiu & Zheng 2009](https://doi.org/10.1016/j.jalgebra.2008.01.006), *How to compute the Stanley depth of a monomial ideal*; [Shen 2009](https://doi.org/10.1016/j.jalgebra.2009.03.009), *Stanley depth of multigraded modules*


### Size, Bigsize, and Graded Depth of Squarefree Monomial Ideals

`PaperLib.RingTheory.StanleyReisner.MonomialSize` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/MonomialSize.lean) · 37 public theorems · 9 definitions · 1,218 lines

Flags: 4 formalization caveats

Combinatorial minimal-prime covering invariants (`monomialSize` and `monomialBigsize`) of ideals in multivariate polynomial rings, Mayer–Vietoris graded-depth exactness, and Lyubeznik's lower bound on graded depth, proved under standard Lean axioms.

**Main declarations**

- `MvPolynomial.minPrimeVarUnion`, `MvPolynomial.minPrimeCoverNum`, `MvPolynomial.minPrimeAllCoverNum`, `MvPolynomial.monomialSize`, `MvPolynomial.monomialBigsize`, `MvPolynomial.monomialSize_le_monomialBigsize`: minimal-prime variable support, covering numbers, size, and bigsize, with explicit irredundant coordinate-prime formulas.
- `MvPolynomial.mvPolyGradedDepth_quotient_map_rename_subtype`, `MvPolynomial.mvPolyGradedDepth_quotient_coordVarIdeal`, `MvPolynomial.mvPolyGradedDepth_self_eq_card`, `MvPolynomial.mvPolyGradedDepth_ideal_eq_quotient_add_one`, `MvPolynomial.mayerVietorisInl`, `MvPolynomial.mayerVietorisSub`, `MvPolynomial.exact_mayerVietoris`, `MvPolynomial.iInf_sup_eq_of_isMonomialIdeal`: graded depth under variable extension, coordinate primes, ideal-versus-quotient shift, Mayer–Vietoris short exact sequence, and distributivity of monomial ideals.
- `MvPolynomial.monomialSize_le_mvPolyGradedDepth_quotient`, `MvPolynomial.one_add_monomialSize_le_mvPolyGradedDepth_ideal`, `MvPolynomial.mvPolyGradedDepth_quotient_eq_zero_iff`: Lyubeznik's lower bound on graded depth.

**Literature-linked results**

- *theorem, exact match* — Inequality monomialSize &lt;= monomialBigsize, Mayer--Vietoris graded-depth exact sequence bounds, and Lyubeznik's theorem depth_S(I) >= 1 + size(I). (37 declarations; Lyubeznik 1988; Shen 2009; Bruns & Herzog 1998)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Lyubeznik 1988](https://doi.org/10.1016/0022-4049(88)90065-5), *The minimal non-Cohen-Macaulay monomial ideals*; [Shen 2009](https://doi.org/10.1016/j.jalgebra.2009.03.009), *Stanley depth of multigraded modules*; [Okazaki 2011](https://doi.org/10.1216/jca-2011-3-1-83), *A lower bound of Stanley depth of monomial ideals*


### Graded Stanley–Reisner Objects and Multidegree Koszul Decomposition

`PaperLib.RingTheory.StanleyReisner.MultidegreeDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/MultidegreeDuality.lean) · 13 public theorems · 9 definitions · 1,264 lines

Over a field `k` and a vertex type `V`, this module packages Stanley–Reisner rings, Stanley–Reisner ideals, graph edge rings, and graph edge ideals as internally `ℤ`-graded `MvPolynomial V k`-modules in `GradedModuleCat` (`TauCeti.mvPolynomialGrade V k`), proves that restricting `G.indepComplex` to `S : Set V` equals `(G.induce S).indepComplex`, and develops the multidegree Koszul homology decomposition and linear-duality correspondence with reduced simplicial homology of vertex restrictions `K.restrict ↑W`.

**Main declarations**

- `AbstractSimplicialComplex.isHomogeneous_stanleyReisnerIdeal_mvPolynomialGrade`, `AbstractSimplicialComplex.stanleyReisnerQuotientObj`, `AbstractSimplicialComplex.stanleyReisnerIdealObj`, `AbstractSimplicialComplex.stanleyReisnerIdeal_ne_top`.
- `SimpleGraph.restrict_indepComplex`, `SimpleGraph.isHomogeneous_edgeIdeal_mvPolynomialGrade`, `SimpleGraph.edgeRingObj`, `SimpleGraph.edgeIdealObj`, `SimpleGraph.edgeRingObjIsoStanleyReisner`, `SimpleGraph.edgeIdealObjIsoStanleyReisner`.
- `AbstractSimplicialComplex.srSubsetPred`, `AbstractSimplicialComplex.finrank_koszulDegreeHomology_sr_of_two_le`, `AbstractSimplicialComplex.finrank_koszulDegreeHomology_sr_one`, `AbstractSimplicialComplex.nonempty_srMultidegreeHomologyEquiv`, `AbstractSimplicialComplex.srSubsetPred_upward`, `AbstractSimplicialComplex.polyBetti_sr_neg_piece_eq_bot`.

**Literature-linked results**

- *theorem, exact match* — Restriction identity indepComplex(G)|_S = indepComplex(G[S]), vanishing of negative-degree Betti pieces, and k-linear duality between multidegree Koszul homology and reduced simplicial homology of induced subcomplexes. (13 declarations; Hochster 1972; Miller & Sturmfels 2005; Bruns & Herzog 1998; Herzog & Hibi 2010)

**Sources**: [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Hochster 1972](https://doi.org/10.2307/1970791), *Rings of Invariants of Tori, Cohen-Macaulay Rings Generated by Monomials, and Polytopes*


### Path Ideals of Simple Graphs and Path Graphs

`PaperLib.RingTheory.StanleyReisner.PathIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/PathIdeal.lean) · 56 public theorems · 4 definitions · 951 lines

This module develops path ideals of simple graphs `G : SimpleGraph V` over arbitrary vertex types `V` and commutative semirings or rings `R`, together with their explicit minimal monomial generating sets on Mathlib's path graphs `SimpleGraph.pathGraph n` (`Fin n`), proved unconditionally under standard Lean axioms:

1. **Path tuples (`SimpleGraph.IsPathTuple`)**: order-indexed `t`-tuples `f : Fin t → V` (`1 ≤ t`, injective, consecutive vertices adjacent in `G`), reversal invariance (`SimpleGraph.IsPathTuple.rev`), monotonicity, pushforward along injective graph homomorphisms, and equivalence with simple-graph paths `G.Walk` of length `t - 1` (`SimpleGraph.isPathTuple_iff_exists_isPath_walk`).
2. **Path ideals (`SimpleGraph.pathIdeal`)**: the ideal `G.pathIdeal R t` of `MvPolynomial V R` spanned by `∏ i : Fin t, X (f i)` over all `t`-path tuples `f` of `G`; squarefree monomiality, monomiality, total-degree homogeneity, radicality over reduced rings, monomial support criterion (`SimpleGraph.mem_pathIdeal_iff`), boundary cases `t = 0` (`⊥`), `t = 1` (`MvPolynomial.idealOfVars V R`), `t = 2` (`G.edgeIdeal R`), vanishing on edgeless graphs (`t ≥ 2`) and small vertex types (`Fintype.card V < t`), monotonicity, properness over `[Nontrivial R]`, uniform degree `t` of minimal monomial exponents, and functoriality under injective graph homomorphisms, embeddings, and isomorphisms.
3. **Path graphs (`SimpleGraph.pathGraph n`)**: contiguous segment exponents `SimpleGraph.pathSegmentExp` and monomials `SimpleGraph.pathSegmentMonomial`, classification of path tuples in `pathGraph n` (`SimpleGraph.isPathTuple_pathGraph_iff`), minimal monomial generating set `SimpleGraph.pathIdeal_pathGraph_eq_span`, antichain/uniqueness identification `SimpleGraph.minimalMonomialExponents_pathIdeal_pathGraph`, `SimpleGraph.minimalMonomialFinset_pathIdeal_pathGraph`, cardinality formula `SimpleGraph.card_minimalMonomialFinset_pathIdeal_pathGraph` (`n - t + 1`), and uniform generator degree `t`.
4. **Concrete examples on `pathGraph 4` over `ℚ`**: explicit evaluations for `t = 2` (edge ideal), `t = 3` (`Ideal.span {X 0 * X 1 * X 2, X 1 * X 2 * X 3}`, two minimal generators, nonzero), `t = 5` (`⊥`), and a counterexample showing that injectivity is necessary for functoriality (`P_3 → P_2`).

**Main definitions**

- `SimpleGraph.IsPathTuple`: vertex-tuple model of simple paths of `t` vertices in `G`.
- `SimpleGraph.pathIdeal`: the `t`-path ideal `I_t(G)` in `MvPolynomial V R`.
- `SimpleGraph.pathSegmentExp`: exponent vector of a contiguous `t`-vertex subpath of `pathGraph n`.
- `SimpleGraph.pathSegmentMonomial`: squarefree monomial of a contiguous `t`-vertex subpath of `pathGraph n`.

**Main results**

- `SimpleGraph.isPathTuple_zero_iff`, `SimpleGraph.isPathTuple_one`, `SimpleGraph.isPathTuple_two_iff`, `SimpleGraph.IsPathTuple.rev`, `SimpleGraph.IsPathTuple.mono`, `SimpleGraph.IsPathTuple.map`, `SimpleGraph.isPathTuple_iff_exists_isPath_walk`: characterizations and functoriality of path tuples.
- `SimpleGraph.prod_X_mem_pathIdeal_of_isPathTuple`, `SimpleGraph.isSquarefreeMonomialIdeal_pathIdeal`, `SimpleGraph.isMonomialIdeal_pathIdeal`, `SimpleGraph.isHomogeneous_pathIdeal`, `SimpleGraph.isRadical_pathIdeal`, `SimpleGraph.mem_pathIdeal_iff`, `SimpleGraph.monomial_one_mem_pathIdeal_iff`, `SimpleGraph.squarefreeMonomial_mem_pathIdeal_iff`, `SimpleGraph.pathIdeal_zero`, `SimpleGraph.pathIdeal_one_eq_idealOfVars`, `SimpleGraph.pathIdeal_two_eq_edgeIdeal`, `SimpleGraph.pathIdeal_bot_graph`, `SimpleGraph.pathIdeal_eq_bot_of_card_lt`, `SimpleGraph.pathIdeal_mono`, `SimpleGraph.pathIdeal_ne_top`, `SimpleGraph.degree_mem_minimalMonomialExponents_pathIdeal`, `SimpleGraph.pathIdeal_le_comap_rename`, `SimpleGraph.map_rename_pathIdeal_le`, `SimpleGraph.comap_rename_pathIdeal_of_embedding`, `SimpleGraph.map_rename_pathIdeal_of_iso`: algebraic and functorial properties of path ideals.
- `SimpleGraph.pathSegmentExp_apply`, `SimpleGraph.pathSegmentExp_degree`, `SimpleGraph.pathSegmentExp_injective`, `SimpleGraph.isAntichain_range_pathSegmentExp`, `SimpleGraph.pathSegmentMonomial_eq_monomial`, `SimpleGraph.pathSegmentMonomial_ne_zero`, `SimpleGraph.pathSegmentMonomial_mem_pathIdeal`, `SimpleGraph.pathSegmentMonomial_injective`, `SimpleGraph.isPathTuple_pathGraph_iff`, `SimpleGraph.IsPathTuple.range_eq_pathGraph`, `SimpleGraph.IsPathTuple.prod_X_eq_pathSegmentMonomial`, `SimpleGraph.pathIdeal_pathGraph_eq_span`, `SimpleGraph.pathIdeal_pathGraph_eq_bot_of_lt`, `SimpleGraph.minimalMonomialExponents_pathIdeal_pathGraph`, `SimpleGraph.minimalMonomialFinset_pathIdeal_pathGraph`, `SimpleGraph.card_minimalMonomialFinset_pathIdeal_pathGraph`, `SimpleGraph.degree_mem_minimalMonomialExponents_pathIdeal_pathGraph`: path ideals and minimal monomial bases of path graphs `pathGraph n`.
- `SimpleGraph.pathIdeal_pathGraph_four_two`, `SimpleGraph.pathIdeal_pathGraph_four_two_eq_span`, `SimpleGraph.pathIdeal_pathGraph_four_three`, `SimpleGraph.card_minimalMonomialFinset_pathIdeal_pathGraph_four_three`, `SimpleGraph.pathIdeal_pathGraph_four_three_ne_bot`, `SimpleGraph.pathIdeal_pathGraph_four_five`, `SimpleGraph.exists_not_map_rename_pathIdeal_le_of_noninjective`: `pathGraph 4` examples over `ℚ` and non-injective map counterexample.

**Literature-linked results**

- *theorem, exact match* — Specialization of pathIdeal at t = 2 to edgeIdeal, squarefree homogeneous monomial structure, and identification of the minimal monomial generators of I_t(P_n) with contiguous t-segments. (56 declarations; Conca & De Negri 1999; Herzog & Hibi 2010; Villarreal 2000)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Conca & De Negri 1999](https://doi.org/10.1006/jabr.1998.7740), *M-Sequences, Graph Ideals, and Ladder Ideals of Linear Type*


### Simplicial Links and Augmented Simplicial Homology of Lower Sets

`PaperLib.RingTheory.StanleyReisner.ReducedHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/ReducedHomology.lean) · 36 public theorems · 12 definitions · 989 lines

Simplicial links of lower sets `Δ : LowerSet (Set V)`, ordered faces with alternating insertion signs, augmented simplicial cochain and chain complexes indexed by face cardinality `k : ℕ` (`k = 0` corresponding to `∅`, i.e. reduced degree `-1`), linear equivalence between categorical `CochainComplex` cohomology and explicit cycle/coboundary quotients, field-coefficient chain–cochain duality, degree-`0` ($\widetilde{H}_{-1}$) characterizations, and concrete `Fin 2` witnesses. All proofs use standard Lean axioms.

**Main declarations**

- Links: `LowerSet.link`, `LowerSet.mem_link_iff`, `LowerSet.link_empty`, `LowerSet.empty_mem_link_iff`, `LowerSet.link_union`.
- Faces and signs: `LowerSet.OrderedFace`, `LowerSet.insertSign`, `LowerSet.insertSign_sq`, `LowerSet.insertSign_comm`.
- Augmented cochain complex: `LowerSet.AugCochain`, `LowerSet.augCoboundary`, `LowerSet.augCoboundary_single`, `LowerSet.augCoboundary_apply`, `LowerSet.augCoboundary_comp_augCoboundary`, `LowerSet.augCochainComplex`, `LowerSet.AugCochainHomology`, `LowerSet.augCochainComplexHomologyEquiv`.
- Augmented chain complex: `LowerSet.AugChain`, `LowerSet.augBoundary`, `LowerSet.augBoundary_single`, `LowerSet.augBoundary_comp_augBoundary`, `LowerSet.AugChainHomology`.
- Duality, degree `0`, and `Fin 2` witnesses: `LowerSet.augCoboundary_pairing`, `LowerSet.finrank_augCochainHomology_eq_finrank_augChainHomology`, `LowerSet.nontrivial_augCochainHomology_iff_nontrivial_augChainHomology`, `LowerSet.nontrivial_augChainHomology_zero_iff`, `LowerSet.nontrivial_augCochainHomology_zero_iff`, `LowerSet.finrank_augChainHomology_zero_of_eq_singleton_empty`, `LowerSet.subsingleton_augChainHomology_of_card_lt`, and concrete witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Iterated link identity link(link(Delta, F), G) = link(Delta, F union G), d^2 = 0 for augmented boundary and coboundary maps, and vector-space duality between augmented simplicial homology and cohomology over fields. (42 declarations; Reisner 1976; Bruns & Herzog 1998; Miller & Sturmfels 2005)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Reisner 1976](https://doi.org/10.1016/0001-8708(76)90114-6), *Cohen-Macaulay quotients of polynomial rings*


### Coordinate Prime Heights and Cohen–Macaulayness of Shellable Stanley–Reisner Rings

`PaperLib.RingTheory.StanleyReisner.ShellableCM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/ShellableCM.lean) · 5 public theorems · 2 definitions · 1,048 lines

This module establishes the height formula for coordinate prime ideals `MvPolynomial.coordVarIdeal k S` over a field `k` and proves that the Stanley–Reisner face ring `K.StanleyReisnerRing k` of any shellable simplicial precomplex or abstract simplicial complex `K` over a field `k` is a Cohen–Macaulay ring (`TauCeti.Ring.IsCohenMacaulay`), via Mayer–Vietoris induction on `(d, m)` along a shelling order `F : Fin m → Finset V`.

**Main declarations**

- `MvPolynomial.height_coordVarIdeal`, `MvPolynomial.height_coordVarIdeal_finset`
- `PreAbstractSimplicialComplex.IsShellingOrder.isCohenMacaulay_stanleyReisnerRing`
- `PreAbstractSimplicialComplex.IsShellable.isCohenMacaulay_stanleyReisnerRing`
- `AbstractSimplicialComplex.IsShellable.isCohenMacaulay_stanleyReisnerRing`

**Literature-linked results**

- *theorem, exact match* — Exact height formula height(coordVarIdeal k S) = |S| and Mayer--Vietoris shelling-order induction proving that every shellable simplicial complex has a Cohen--Macaulay Stanley--Reisner ring. (5 declarations; Björner 1980; Reisner 1976; Bruns & Herzog 1998; Stanley 1996)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Stanley 1996](https://doi.org/10.1007/b139094), *Combinatorics and Commutative Algebra*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Björner 1980](https://doi.org/10.1090/s0002-9947-1980-0570784-2), *Shellable and Cohen-Macaulay Partially Ordered Sets*; [Reisner 1976](https://doi.org/10.1016/0001-8708(76)90114-6), *Cohen-Macaulay quotients of polynomial rings*


### Herzog–Vlădoiu–Popescu and Bigsize Lower Bounds on Stanley Depth

`PaperLib.RingTheory.StanleyReisner.SizeLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/SizeLowerBound.lean) · 20 public theorems · 0 definitions · 1,154 lines

Variable-support reduction for `monomialSize` and `monomialBigsize`, the Herzog–Vlădoiu–Popescu size lower bound `1 + monomialSize I ≤ stanleyDepth I` for proper squarefree monomial ideals, Popescu's graded-depth `1` and `stanleyDepth` inequalities for `monomialBigsize ≤ 1`, and the Popescu–Qureshi graded-depth formula and Stanley conjecture inequality for intersections of two coordinate primes, proved under standard Lean axioms.

**Main results**

- `PaperLib.MvPolynomial.map_rename_coordVarIdeal`, `PaperLib.MvPolynomial.comap_rename_coordVarIdeal`, `PaperLib.MvPolynomial.eq_map_rename_comap_minPrimeVarUnion`, `PaperLib.MvPolynomial.bijOn_comap_rename_minimalPrimes_minPrimeVarUnion`, `PaperLib.MvPolynomial.natCard_minimalPrimes_comap_minPrimeVarUnion`, `PaperLib.MvPolynomial.minPrimeVarUnion_comap_minPrimeVarUnion`, `PaperLib.MvPolynomial.minPrimeCoverNum_comap_minPrimeVarUnion`, `PaperLib.MvPolynomial.minPrimeAllCoverNum_comap_minPrimeVarUnion`, `PaperLib.MvPolynomial.monomialSize_eq_monomialSize_comap_add_card`, `PaperLib.MvPolynomial.monomialBigsize_eq_monomialBigsize_comap_add_card`, `PaperLib.MvPolynomial.one_le_monomialSize_iff`: variable-support reduction of minimal primes, covering numbers, `monomialSize`, and `monomialBigsize`.
- `PaperLib.MvPolynomial.one_add_monomialSize_le_stanleyDepth_ideal`: the Herzog–Vlădoiu–Popescu lower bound `1 + monomialSize I ≤ stanleyDepth I` for proper squarefree monomial ideals.
- `PaperLib.MvPolynomial.mvPolyGradedDepth_quotient_eq_one_of_pairwise_sup_univ`, `PaperLib.MvPolynomial.mvPolyGradedDepth_quotient_eq_one_of_monomialBigsize_eq_one`, `PaperLib.MvPolynomial.mvPolyGradedDepth_ideal_le_stanleyDepth_of_monomialBigsize_le_one`: Popescu's graded-depth characterization and `mvPolyGradedDepth K σ I ≤ stanleyDepth I` when `monomialBigsize I ≤ 1`.
- `PaperLib.MvPolynomial.mvPolyGradedDepth_quotient_inf_coordVarIdeal`, `PaperLib.MvPolynomial.mvPolyGradedDepth_ideal_inf_coordVarIdeal`, `PaperLib.MvPolynomial.mvPolyGradedDepth_ideal_inf_coordVarIdeal_le_stanleyDepth`, `PaperLib.MvPolynomial.mvPolyGradedDepth_le_stanleyDepth_ideal_map_rename_subtype_iff`, `PaperLib.MvPolynomial.mvPolyGradedDepth_le_stanleyDepth_ideal_iff_comap_minPrimeVarUnion`: graded depth and Stanley's conjecture for intersections of two coordinate primes and variable-extension invariance.

**Literature-linked results**

- *theorem, exact match* — Variable-renaming invariance of size/bigsize, proof of 1 + monomialSize(I) &lt;= stanleyDepth(I) for proper squarefree monomial ideals, and Stanley conjecture verification when monomialBigsize &lt;= 1 or for two minimal primes. (20 declarations; Herzog, Vlădoiu & Zheng 2009; Shen 2009; Okazaki 2011; Lyubeznik 1988)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog, Vlădoiu & Zheng 2009](https://doi.org/10.1016/j.jalgebra.2008.01.006), *How to compute the Stanley depth of a monomial ideal*; [Shen 2009](https://doi.org/10.1016/j.jalgebra.2009.03.009), *Stanley depth of multigraded modules*; [Okazaki 2011](https://doi.org/10.1216/jca-2011-3-1-83), *A lower bound of Stanley depth of monomial ideals*; [Lyubeznik 1988](https://doi.org/10.1016/0022-4049(88)90065-5), *The minimal non-Cohen-Macaulay monomial ideals*


### Stanley Depth in Dimension Two and Cohen–Macaulay Graded Depth

`PaperLib.RingTheory.StanleyReisner.SmallDimensionStanley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/SmallDimensionStanley.lean) · 7 public theorems · 1 definitions · 825 lines

This module establishes small-dimension Stanley depth bounds and Cohen–Macaulay graded-depth identities for monomial ideals and subquotients in `MvPolynomial σ K` over a field `K` on finitely many variables `σ`.

**Main results**

- `PaperLib.MvPolynomial.mvPolyGradedDepth_subquotient_le_of_dim_le` and `PaperLib.MvPolynomial.mvPolyGradedDepth_quotient_le_of_dim_le`: upper bound `mvPolyGradedDepth ≤ d` when every squarefree monomial in `J \ I` (or outside `I`) involves at most `d` variables.
- `PaperLib.MvPolynomial.stanleyDepth_quotient_ge_of_dim_le_two` and `PaperLib.MvPolynomial.stanleyDepth_subquotient_ge_of_dim_le_two`: Hall-matching lower bounds showing `mvPolyGradedDepth ≤ stanleyDepth` for squarefree monomial quotients `S ⧸ I` and subquotients `J / I` (`I ≤ J`, including `J = ⊤`) whose squarefree monomials have support cardinality at most `2`.
- `PaperLib.MvPolynomial.connectedSpace_primeSpectrum_quotient_of_isMonomialIdeal`: connectedness of `PrimeSpectrum (S ⧸ T)` for proper monomial ideals `T`.
- `PaperLib.MvPolynomial.mvPolyGradedDepth_quotient_eq_ringKrullDim_of_isCohenMacaulay` and `PaperLib.MvPolynomial.mvPolyGradedDepth_quotient_eq_of_isCohenMacaulay`: equality `(mvPolyGradedDepth K σ (S ⧸ T) : WithBot ℕ∞) = ringKrullDim (S ⧸ T)` (and `= d` when `ringKrullDim (S ⧸ T) = d`) for every Cohen–Macaulay proper monomial quotient `S ⧸ T`.

**Literature-linked results**

- *theorem, exact match* — Graded-depth dimension bound for squarefree monomial quotients/subquotients, depth(M) &lt;= stanleyDepth(M) when squarefree supports have size &lt;= 2, connectedness of PrimeSpectrum(S/T), and graded depth = Krull dimension for arbitrary-dimension CM monomial quotients. (7 declarations; Herzog, Vlădoiu & Zheng 2009; Shen 2009; Bruns & Herzog 1998; Herzog & Hibi 2010)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog, Vlădoiu & Zheng 2009](https://doi.org/10.1016/j.jalgebra.2008.01.006), *How to compute the Stanley depth of a monomial ideal*; [Shen 2009](https://doi.org/10.1016/j.jalgebra.2009.03.009), *Stanley depth of multigraded modules*


### Variable Splitting and Popescu's Splitting Lemmas

`PaperLib.RingTheory.StanleyReisner.SquarefreeSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/SquarefreeSplitting.lean) · 31 public theorems · 3 definitions · 1,143 lines

This module develops variable-splitting techniques for monomial ideals and subquotients in `MvPolynomial σ K` over a field `K` on finitely many variables `σ`, codimension-one graded depth upper bounds, and Popescu's "good" and "bad" splitting lemmas, proved under standard Lean axioms.

**Main definitions**

- `MvPolynomial.splitBaseIdeal`: pullback of `T : Ideal (MvPolynomial σ R)` along variable inclusion from `{u : σ // u ≠ v}`.
- `MvPolynomial.splitColonIdeal`: pullback of `T.colon {X v}` along variable inclusion from `{u : σ // u ≠ v}`.

**Main results**

- `MvPolynomial.IsSquarefreeMonomialIdeal.eq_map_splitBaseIdeal_sup_X_mul_splitColonIdeal`: canonical decomposition `T = Ideal.map ι (splitBaseIdeal T v) ⊔ Ideal.span {X v} * Ideal.map ι (splitColonIdeal T v)` for squarefree monomial ideals.
- `MvPolynomial.min_mvPolyGradedDepth_quotient_split_le`, `MvPolynomial.mvPolyGradedDepth_quotient_split_le_colon`, `MvPolynomial.mvPolyGradedDepth_quotient_split_le_subquotient`: exact-sequence graded depth comparisons for split monomial ideals.
- `MvPolynomial.mvPolyGradedDepth_quotient_le_splitBase_add_one`: codimension-1 graded depth upper bound `depth (S ⧸ T) ≤ depth (S' ⧸ splitBaseIdeal T v) + 1`.
- `MvPolynomial.min_stanleyDepth_ideal_split_le`, `MvPolynomial.min_stanleyDepth_ideal_subquot_split_le`, `MvPolynomial.min_stanleyDepth_quotient_split_le`, `MvPolynomial.min_stanleyDepth_quotient_subquot_split_le`: cone-splitting Stanley depth lower bounds.
- `MvPolynomial.stanleyDepth_ideal_le_of_good_split`, `MvPolynomial.stanleyDepth_ideal_le_of_bad_split`, `MvPolynomial.stanleyDepth_quotient_le_of_good_split`, `MvPolynomial.stanleyDepth_quotient_le_of_bad_split`: Popescu's "good" and "bad" splitting lemmas for monomial ideals and quotients.

**Literature-linked results**

- *theorem, exact match* — Canonical decomposition I = map(splitBaseIdeal I v) + X_v * map(splitColonIdeal I v) for squarefree monomial ideals and exact-sequence bounds comparing graded depth and Stanley depth across variable splittings. (31 declarations; Herzog, Vlădoiu & Zheng 2009; Shen 2009; Herzog & Hibi 2010)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Herzog, Vlădoiu & Zheng 2009](https://doi.org/10.1016/j.jalgebra.2008.01.006), *How to compute the Stanley depth of a monomial ideal*; [Shen 2009](https://doi.org/10.1016/j.jalgebra.2009.03.009), *Stanley depth of multigraded modules*


### Takayama's Formula for $\mathbb{Z}^V$-Graded Local Cohomology of Monomial Ideals

`PaperLib.RingTheory.StanleyReisner.Takayama` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/Takayama.lean) · 13 public theorems · 34 definitions · 1,471 lines

Constructs the $\mathbb{Z}^V$-graded decomposition of the ordered algebraic Čech complex `Č^\bullet(x; S/I)` and local cohomology `H^i_{\mathfrak{m}}(S/I)` for any monomial ideal `I` in `S = K[x_v : v ∈ V]` over a field `K`, and proves Takayama's formula identifying the `b`-graded piece `H^i_{\mathfrak{m}}(S/I)_b` with the augmented simplicial cohomology of `LowerSet.link (degreeComplex I b_+) G_b` in degree `i - |G_b|`, along with vanishing bounds and degree-zero characterizations. All proofs use standard Lean axioms.

**Main declarations**

- Čech $\mathbb{Z}^V$-grading: `MvPolynomial.IsCechBasisDegree`, `MvPolynomial.span_range_X_eq_idealOfVars`, `localCohomology.cechLocGradedEquiv`, `localCohomology.cechGradedTransition`, `localCohomology.cechLocGradedEquiv_cechTransition`.
- Takayama's formula: `localCohomology.takayamaGradedPiece`, `localCohomology.isInternal_takayamaGradedPiece`, `localCohomology.takayamaGradedPiece_eq_bot_of_lt`, `localCohomology.takayamaGradedPieceEquiv`, `localCohomology.finrank_takayamaGradedPiece`, `localCohomology.nontrivial_takayamaGradedPiece_iff`, `localCohomology.lt_maxGeneratorDeg_of_nontrivial_takayamaGradedPiece`, `localCohomology.takayamaGradedPieceZeroEquiv`, `localCohomology.nontrivial_takayamaGradedPiece_zero_iff`, `localCohomology.finrank_takayamaGradedPiece_zero_eq_one`, `localCohomology.nontrivial_mvPolynomial_quotient_iff`.

**Literature-linked results**

- *theorem, exact match* — Direct-sum Z^V-grading of H^i_m(S/I), Takayama's dimension formula dim_K H^i_m(S/I)_b = dim_K H^{i - |G_b|-1}(link_{Delta_{b_+}(I)} G_b; K), and upper vanishing bounds above maxGeneratorDeg. (13 declarations; Takayama 2005; Reisner 1976; Miller & Sturmfels 2005; Bruns & Herzog 1998)

**Sources**: [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Takayama 2005](https://doi.org/10.48550/arxiv.math/0503111), *Combinatorial characterizations of generalized Cohen-Macaulay monomial ideals*; [Reisner 1976](https://doi.org/10.1016/0001-8708(76)90114-6), *Cohen-Macaulay quotients of polynomial rings*


### Takayama's Formula for $a_i$-Invariants and Depth-Zero Monomial Quotients

`PaperLib.RingTheory.StanleyReisner.TakayamaInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/TakayamaInvariants.lean) · 24 public theorems · 2 definitions · 775 lines

Builds on `PaperLib.RingTheory.StanleyReisner.Takayama` and `PaperLib.RingTheory.Depth.LocalCohomology` to define the homological $a_i$-invariants `localCohomology.aInvariant` of `S / I` for a monomial ideal `I ⊆ K[x_v : v ∈ V]` and establish:

1. **Boundedness, nonvanishing, and integer-attainment API** for `localCohomology.aInvariant` in `WithBot ℤ`.
2. **Takayama's $a_i$-invariant formula** (`localCohomology.aInvariant_eq_sSup_takayama_formula`): expressing `a_i(S / I)` as the supremum of `|a| - |F|` over `a : V →₀ ℕ` and faces `F ∈ degreeComplex I 0` disjoint from `a.support` with `|F| ≤ i` and nonvanishing augmented homology `AugChainHomology K (i - |F|)` of `(degreeComplex I a).link F`.
3. **Degree-zero specialization (`i = 0`)**: identifying `a_0(S / I)` with the supremum of total degrees of `0`-th critical exponents, and equating `a_0(S / I) = ⊥` with `0 < depth_{\mathfrak{m}}(S / I)`.
4. **Universe-polymorphic depth-zero characterization**: for any finite `V : Type w` (without linear order) and Noetherian reduced nontrivial commutative ring `K : Type u`, characterizing `Nontrivial ((idealOfVars V K).powerTorsion (S ⧸ I))`, `H^0_{\mathfrak{m}}(S / I) ≠ 0`, and `depth_{\mathfrak{m}}(S / I) = 0` via the existence of a `0`-th critical exponent of `I`, together with concrete witnesses on `Fin 1` and `Fin 2`.

**Main declarations**

- `localCohomology.aInvariant`, `localCohomology.aInvariant_def`, `localCohomology.bddAbove_takayamaGradedPiece_deg`, `localCohomology.le_aInvariant_of_nontrivial`, `localCohomology.aInvariant_le_of_forall`, `localCohomology.aInvariant_eq_bot_iff_forall`, `localCohomology.aInvariant_ne_bot_iff_exists`, `localCohomology.aInvariant_eq_bot_iff`, `localCohomology.aInvariant_ne_bot_iff`, `localCohomology.aInvariant_eq_coe_iff`.
- `localCohomology.aInvariant_eq_sSup_takayama_formula`.
- `localCohomology.aInvariant_zero_eq_sSup_critical`, `localCohomology.aInvariant_zero_eq_bot_iff`, `localCohomology.aInvariant_zero_ne_bot_iff`, `localCohomology.aInvariant_zero_eq_bot_iff_zero_lt_depth`, `localCohomology.aInvariant_zero_ne_bot_iff_depth_eq_zero`.
- `MvPolynomial.nontrivial_powerTorsion_idealOfVars_quotient_iff`, `MvPolynomial.nontrivial_localCohomology_zero_idealOfVars_quotient_iff`, `MvPolynomial.idealOfVars_depth_quotient_eq_zero_iff`, `MvPolynomial.zero_lt_idealOfVars_depth_quotient_iff`.
- Witnesses: `MvPolynomial.aInvariant_zero_span_fin_one_sq`, `MvPolynomial.idealOfVars_depth_quotient_span_fin_one_sq`, `MvPolynomial.aInvariant_one_bot_fin_one`, `MvPolynomial.aInvariant_zero_span_fin_two_mul`, `MvPolynomial.zero_lt_idealOfVars_depth_quotient_span_fin_two_mul`.

**Literature-linked results**

- *theorem, exact match* — Upper boundedness of nonvanishing local-cohomology degrees, Takayama's combinatorial supremum formula for a_i(S/I), and equivalence a_0(S/I) = bot &lt;-> depth(S/I) > 0. (24 declarations; Takayama 2005; Bruns & Herzog 1998; Miller & Sturmfels 2005)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Takayama 2005](https://doi.org/10.48550/arxiv.math/0503111), *Combinatorial characterizations of generalized Cohen-Macaulay monomial ideals*


### Mahmoudi et al. Characterization of Cohen–Macaulay Very Well-Covered Graphs

`PaperLib.RingTheory.StanleyReisner.VeryWellCovered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/VeryWellCovered.lean) · 11 public theorems · 1 definitions · 1,163 lines

Over a field `k` and a finite vertex type `V`, this module proves the Mahmoudi–Mousivand–Crupi–Rinaldo–Terai–Yassemi characterization of Cohen–Macaulay very well-covered graphs (2011, Lemma 3.1), building on `PaperLib.Combinatorics.SimpleGraph.FavaronMatching` and `PaperLib.RingTheory.StanleyReisner.EdgeRingLocalization`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `SimpleGraph.IsVeryWellCoveredPartition`: the five structural conditions (a)–(e) on a vertex relabeling `e : Fin h ⊕ Fin h ≃ V` (`x_i = e (.inl i)`, `y_i = e (.inr i)`).

**Main results**

- `SimpleGraph.IsVeryWellCoveredPartition.indepNum_eq`, `SimpleGraph.Iso.isVeryWellCoveredPartition_iff`: independence number `G.indepNum = h` and invariance of `IsVeryWellCoveredPartition` under graph isomorphism.
- `SimpleGraph.isCohenMacaulayGraph_of_isVeryWellCoveredPartition`, `SimpleGraph.exists_isVeryWellCoveredPartition_of_isCohenMacaulayGraph`, `SimpleGraph.isCohenMacaulayGraph_iff_exists_isVeryWellCoveredPartition`, `SimpleGraph.isCohenMacaulayGraph_iff_exists_isVeryWellCoveredPartition_of_card`: a finite very well-covered graph `G` is Cohen–Macaulay over `k` if and only if it admits a relabeling satisfying conditions (a)–(e).
- `SimpleGraph.isCohenMacaulayGraph_pathGraph_four_rat`, `SimpleGraph.isVeryWellCovered_completeBipartiteGraph_fin_two`, `SimpleGraph.not_exists_isVeryWellCoveredPartition_completeBipartiteGraph_fin_two`: concrete non-vacuity and separation witnesses on `P_4` and `C_4 ≅ K_{2,2}`.

**Literature-linked results**

- *theorem, exact match* — Equivalence for finite very well-covered graphs between IsCohenMacaulayGraph k and existence of an IsVeryWellCoveredPartition. (11 declarations; Mahmoudi, Mousivand, Crupi et al. 2011; Villarreal 1990; Herzog & Hibi 2010)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Mahmoudi, Mousivand, Crupi et al. 2011](https://doi.org/10.1016/j.jpaa.2011.02.005), *Vertex decomposability and regularity of very well-covered graphs*; [Villarreal 1990](https://doi.org/10.1007/bf02568497), *Cohen-Macaulay graphs*


### Associated Primes of Powers of Cover Ideals of Even Wheel Graphs

`PaperLib.RingTheory.StanleyReisner.WheelCoverIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyReisner/WheelCoverIdeal.lean) · 16 public theorems · 5 definitions · 894 lines

This module establishes the associated-prime threshold at `s = 3` for the homogeneous maximal ideal `MvPolynomial.idealOfVars` in powers of the vertex cover ideal `(wheelGraph (2 * n - 1)).coverIdeal K` of even wheel graphs `W_{2n}` (`2 ≤ n`), following Nasernejad, Khashyarmanesh, and Al-Ayyoub (2019).

**Main definitions**

- `SimpleGraph.wheelCoverCornerExp`: explicit exponent vector `none ↦ 2`, `some i ↦ s - 1` witnessing membership of `MvPolynomial.idealOfVars` in `associatedPrimes` for `s ≥ 3`.

**Main results**

- `SimpleGraph.isVertexCover_wheelGraph_iff`, `SimpleGraph.card_isVertexCover_wheelGraph_ge`, `SimpleGraph.coverIdeal_wheelGraph_ne_idealOfVars`: vertex-cover characterization, cardinality and rim bounds, and proper containment of `(wheelGraph (2 * n - 1)).coverIdeal R`.
- `SimpleGraph.idealOfVars_notMem_associatedPrimes_coverIdeal_wheelGraph`, `SimpleGraph.idealOfVars_notMem_associatedPrimes_coverIdeal_wheelGraph_sq`: non-membership of `MvPolynomial.idealOfVars` in `associatedPrimes` for `s = 1` and `s = 2`.
- `SimpleGraph.wheelCoverCornerExp_notMem_coverIdeal_pow`, `SimpleGraph.X_mul_wheelCoverCornerExp_mem_coverIdeal_pow`, `SimpleGraph.colon_monomial_wheelCoverCornerExp_eq_idealOfVars`, `SimpleGraph.idealOfVars_mem_associatedPrimes_coverIdeal_wheelGraph_pow`: corner-exponent non-membership, colon equality, and membership in `associatedPrimes` for all `3 ≤ s`.
- `SimpleGraph.coverIdeal_wheelGraph_one_eq_idealOfVars`, `SimpleGraph.idealOfVars_mem_associatedPrimes_coverIdeal_wheelGraph_one_pow`, `SimpleGraph.idealOfVars_notMem_associatedPrimes_coverIdeal_wheelGraph_zero_cube`, `SimpleGraph.idealOfVars_notMem_sq_and_mem_cube_coverIdeal_wheelGraph_three`: sharpness witnesses over `ℚ` and arbitrary fields.

**Literature-linked results**

- *theorem, exact match* — Non-membership of the homogeneous maximal ideal in Ass(S / J(W_{2n})^s) for s = 1, 2 and membership for every s >= 3 via colon-ideal saturation at wheelCoverCornerExp. (16 declarations; Nasernejad, Khashyarmanesh & Al-Ayyoub 2019; Villarreal 2000; Herzog & Hibi 2010)

**Sources**: [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Nasernejad, Khashyarmanesh & Al-Ayyoub 2019](https://doi.org/10.1080/00927872.2018.1527920), *Associated primes of powers of cover ideals under graph operations*


