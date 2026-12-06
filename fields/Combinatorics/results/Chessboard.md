# Chessboard

Area `PaperLib.Combinatorics.Chessboard` of DeepMind's PaperLib: 11 modules, 729 public theorems, 129 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 92 | Chessboard Regions and Classical Chessboard Graphs |
| `DiagonalDomination` | 44 | Diagonal Queens Domination and Three-Term Arithmetic Progressions |
| `KnightGraph` | 21 | Word-Representability and Symmetries of Knight Graphs |
| `LineWeighting` | 83 | Tagged Chessboard Lines, Fractional Line Weightings, and Non-Completability |
| `PeaceableQueens` | 93 | Peaceable Queens on Grid and Toroidal Chessboards |
| `PrinceGraph` | 80 | Leaper, Knight, Generalized Knight, and $k$-Prince Chessboard Graphs |
| `QRookNumber` | 64 | Garsia--Remmel $q$-Rook Numbers, Row/Column Deletion, and Product Factorization |
| `QueenDomination` | 34 | Queen Graph Domination Bounds |
| `QueenLines` | 71 | Queen Lines, Degrees, Diameter, Claw-Freeness, and King Grid Lower Bounds |
| `QueensCompletion` | 58 | Partial $n$-Queens Configurations, Pauls' Existence Theorem, and the Completion Threshold |
| `RookPolynomial` | 89 | Classical Rook Polynomials, Permanents, and Staircase Fibonacci Polynomials |

### Chessboard Regions and Classical Chessboard Graphs

`PaperLib.Combinatorics.Chessboard.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Chessboard/Basic.lean) · 92 public theorems · 30 definitions · 785 lines

This module develops rectangular chessboard regions on $\mathbb{Z} \times \mathbb{Z}$, standard chessboard domains (square boards, rectangular boards, the quarter plane, and the whole plane), classical chessboard adjacency relations and simple graphs (Rook, Bishop, Queen, $r$-King, and King graphs), type-level Queen graphs on `Fin n × Fin n`, `Fin p × Fin q`, `ℕ × ℕ`, and `ℤ × ℤ`, and canonical bundled graph isomorphisms (`≃g`) realizing symmetries and domain identifications.

**Main declarations**

- **Rectangular boards and standard chessboards**: `Combinatorics.Chessboard.IsRectangularBoard`, `Combinatorics.Chessboard.isRectangularBoard_def`, `Combinatorics.Chessboard.isRectangularBoard_iff`, `Combinatorics.Chessboard.rectBoard`, `Combinatorics.Chessboard.squareBoard`, `Combinatorics.Chessboard.quarterPlaneBoard`, `Combinatorics.Chessboard.wholePlaneBoard`, closure under translation/transposition/negation (`IsRectangularBoard.vadd`, `IsRectangularBoard.image_swap`, `IsRectangularBoard.neg`), finiteness and cardinalities (`card_rectBoard`, `card_squareBoard`, `ncard_rectBoard`, `ncard_squareBoard`), and exhaustion (`iUnion_squareBoard`).
- **Chessboard adjacencies and graphs**: `Combinatorics.Chessboard.rookAdj`, `Combinatorics.Chessboard.bishopAdj`, `Combinatorics.Chessboard.queenAdj`, `Combinatorics.Chessboard.rKingAdj`, `Combinatorics.Chessboard.kingAdj`, their simple graphs `rookGraph`, `bishopGraph`, `queenGraph`, `rKingGraph`, `kingGraph`, type-level Queen graphs `queenGraphFin`, `queenGraphRectFin`, `queenGraphNat`, `queenGraphInt`, and structural comparisons `queenGraph_eq_rookGraph_sup_bishopGraph` and `kingGraph_le_queenGraph`.
- **Canonical bundled graph isomorphisms (`≃g`)**: `Combinatorics.Chessboard.rookGraphRectIso`, `Combinatorics.Chessboard.rookGraphSquareIso`, `Combinatorics.Chessboard.queenGraphFinIso`, `Combinatorics.Chessboard.queenGraphRectFinIso`, `Combinatorics.Chessboard.queenGraphNatIso`, `Combinatorics.Chessboard.queenGraphIntIso`, `Combinatorics.Chessboard.queenGraphTranslateIso`, `Combinatorics.Chessboard.queenGraphSwapIso`, `Combinatorics.Chessboard.queenGraphNegIso`, and `Combinatorics.Chessboard.queenGraphWholePlaneNegIso`.
- **Non-vacuity and separation witnesses**: `Combinatorics.Chessboard.isRectangularBoard_squareBoard_two`, `Combinatorics.Chessboard.not_isRectangularBoard_diagPair`, and concrete adjacency/non-adjacency witnesses on `squareBoard 3` for `queenGraph`, `rookGraph`, `bishopGraph`, and `kingGraph`.

**Sources**: [Watkins 2004](https://doi.org/10.1515/9781400840922), *Across the Board*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Cockayne 1990](https://doi.org/10.1016/0012-365x(90)90344-h), *Chessboard domination problems*


### Diagonal Queens Domination and Three-Term Arithmetic Progressions

`PaperLib.Combinatorics.Chessboard.DiagonalDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Chessboard/DiagonalDomination.lean) · 44 public theorems · 4 definitions · 649 lines

Diagonal domination on square chessboards `squareBoard n` via main-diagonal queens `(i, i)` ($1 \le i \le n$), and its exact equivalence for $n \ge 2$ with the complement of a maximum $3$-AP-free subset of $\{1, \ldots, \lceil n / 2 \rceil\}$.

**Main declarations**

- **Diagonal cells and domination**: `Combinatorics.Chessboard.diagCell`, `Combinatorics.Chessboard.diagCells`, `Combinatorics.Chessboard.IsDiagDominating`, `Combinatorics.Chessboard.isDiagDominating_def`, `Combinatorics.Chessboard.isDiagDominating_iff`, `Combinatorics.Chessboard.diagDominationNumber`, `Combinatorics.Chessboard.diagDominationNumber_le_of_isDiagDominating`, `Combinatorics.Chessboard.exists_isDiagDominating_card_eq_diagDominationNumber`, `Combinatorics.Chessboard.dominationNumber_queenGraph_le_diagDominationNumber`.
- **Parity and $3$-AP-free reduction**: `Combinatorics.Chessboard.mod_two_eq_of_isDiagDominating`, `Combinatorics.Chessboard.not_even_and_odd_of_isDiagDominating`, `Combinatorics.Chessboard.all_even_or_all_odd_of_isDiagDominating`, `Combinatorics.Chessboard.threeAPFree_of_isDiagDominating`, `Combinatorics.Chessboard.threeAPFree_oddCompress_of_isDiagDominating`, `Combinatorics.Chessboard.threeAPFree_evenCompress_of_isDiagDominating`, `Combinatorics.Chessboard.sub_rothNumberNat_le_card_of_isDiagDominating`, `Combinatorics.Chessboard.nonempty_Icc_sdiff_oddLift`, `Combinatorics.Chessboard.card_Icc_sdiff_oddLift`, `Combinatorics.Chessboard.isDiagDominating_Icc_sdiff_oddLift`, `Combinatorics.Chessboard.diagDominationNumber_eq_sub_rothNumberNat`.
- **Concrete evaluations and sharpness**: `Combinatorics.Chessboard.diagDominationNumber_zero`, `Combinatorics.Chessboard.diagDominationNumber_one`, `Combinatorics.Chessboard.diagDominationNumber_two`, `Combinatorics.Chessboard.diagDominationNumber_three`, `Combinatorics.Chessboard.diagDominationNumber_four`, `Combinatorics.Chessboard.diagDominationNumber_one_ne_sub_rothNumberNat`.

**Sources**: [Watkins 2004](https://doi.org/10.1515/9781400840922), *Across the Board*; [Cockayne 1990](https://doi.org/10.1016/0012-365x(90)90344-h), *Chessboard domination problems*; [Östergård & Weakley 2001](https://doi.org/10.37236/1573), *Values of Domination Numbers of the Queen's Graph*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*


### Word-Representability and Symmetries of Knight Graphs

`PaperLib.Combinatorics.Chessboard.KnightGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Chessboard/KnightGraph.lean) · 21 public theorems · 4 definitions · 299 lines

This module extends the canonical Knight adjacency relation `Combinatorics.Chessboard.knightAdj` and Knight simple graph `Combinatorics.Chessboard.knightGraph` (defined in `PaperLib.Combinatorics.Chessboard.PrinceGraph`) on arbitrary chessboard subsets $B \subseteq \mathbb{Z} \times \mathbb{Z}$. It establishes translation, transposition, and central inversion invariance of Knight adjacency, edge-disjointness from the Queen graph, the explicit checkerboard bipartition `IsBipartiteWith`, permutation- and word-representability for every finite Knight graph (in particular on rectangular and square chessboards), bundled graph isomorphisms (`≃g`) realizing planar symmetries, and concrete adjacency and isolation witnesses on the $3 \times 3$ rectangular board.

**Main declarations**

- **Adjacency invariance and edge-disjointness**: `Combinatorics.Chessboard.knightAdj_ne`, `Combinatorics.Chessboard.knightAdj_vadd`, `Combinatorics.Chessboard.knightAdj_swap`, `Combinatorics.Chessboard.knightAdj_neg`, and `Combinatorics.Chessboard.disjoint_knightGraph_queenGraph`.
- **Bipartiteness and word-representability**: `Combinatorics.Chessboard.knightGraph_isBipartiteWith`, `Combinatorics.Chessboard.knightGraph_isBipartite`, `Combinatorics.Chessboard.knightGraph_isPermRepresentable_of_finite`, `Combinatorics.Chessboard.knightGraph_isWordRepresentable_of_finite`, `Combinatorics.Chessboard.knightGraph_rectBoard_isWordRepresentable`, and `Combinatorics.Chessboard.knightGraph_squareBoard_isWordRepresentable`.
- **Canonical bundled symmetries (`≃g`)**: `Combinatorics.Chessboard.knightGraphTranslateIso`, `Combinatorics.Chessboard.knightGraphSwapIso`, `Combinatorics.Chessboard.knightGraphNegIso`, and `Combinatorics.Chessboard.knightGraphRectBoardSwapIso`.
- **Non-vacuity and isolation witnesses**: `Combinatorics.Chessboard.knightGraph_rectBoard_three_adj_witness` and `Combinatorics.Chessboard.knightGraph_rectBoard_three_center_isolated`.

**Sources**: [Watkins 2004](https://doi.org/10.1515/9781400840922), *Across the Board*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Halldórsson, Kitaev & Pyatkin 2015](https://doi.org/10.1016/j.dam.2015.07.033), *Semi-transitive orientations and word-representable graphs*; [Collins, Kitaev & Lozin 2014](https://doi.org/10.1016/j.dam.2014.10.024), *New results on word-representable graphs*


### Tagged Chessboard Lines, Fractional Line Weightings, and Non-Completability

`PaperLib.Combinatorics.Chessboard.LineWeighting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Chessboard/LineWeighting.lean) · 83 public theorems · 11 definitions · 654 lines

Combinatorial line-weighting theory for the $n$-queens completion problem on `squareBoard n`, formalizing the fractional line-cover obstruction method of Glock, Munhá Correia, and Sudakov (2022): tagged lines `QueenLine n` of cardinality $6n - 2$ ($n \ge 1$), cell incidence sets `QueenLine.squares` and incident line constructors (`rowOf`, `colOf`, `diagOf`, `antidiagOf`), total line weight `lineWeightSum`, covering predicates `CoversSquare` and `CoversSet`, `[0, 1]`-truncation `truncateUnitWeight`, incidence double counting, the non-completability criterion, and concrete $4 \times 4$ certificate and LP integrality-gap benchmarks.

**Main declarations**

- **Tagged lines & incidences**: `QueenLine`, `queenLineEquiv`, `instFintypeQueenLine`, `card_queenLine`, `card_queenLine_zero`, `QueenLine.squares`, `QueenLine.isClique_squares`, `IsPartialNQueens.subsingleton_inter_squares`, `IsPartialNQueens.ncard_inter_squares_le_one`, `QueenLine.rowOf`, `QueenLine.colOf`, `QueenLine.diagOf`, `QueenLine.antidiagOf`, `QueenLine.mem_squares_iff`, `QueenLine.injOn_rowOf`, `QueenLine.injOn_colOf`, `QueenLine.injOn_diagOf`, `QueenLine.injOn_antidiagOf`.
- **Weightings, covering & non-completability**: `lineWeightSum`, `lineWeightSum_eq_four_sums`, `lineWeightSum_eq_finset_Icc`, `CoversSquare`, `CoversSet`, `truncateUnitWeight`, `ncard_le_mul_lineWeightSum_of_coversSet`, `ncard_le_lineWeightSum_of_coversSet`, `not_isCompletableNQueens_of_nonneg_lineWeight`, `not_isCompletableNQueens_of_lineWeight`, `completionThreshold_lt_of_nonneg_lineWeight`, `completionThreshold_lt_of_lineWeight`.
- **Benchmarks on `squareBoard 4`**: `unattackedSquares_four_pair`, `not_isCompletableNQueens_four_pair_certificate`, `lineWeightSum_ge_three_four_singleton`, `exists_lineWeight_eq_three_four_singleton`.

**Sources**: [Watkins 2004](https://doi.org/10.1515/9781400840922), *Across the Board*; [Bell & Stevens 2008](https://doi.org/10.1016/j.disc.2007.12.043), *A survey of known results and research areas for n-queens*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*


### Peaceable Queens on Grid and Toroidal Chessboards

`PaperLib.Combinatorics.Chessboard.PeaceableQueens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Chessboard/PeaceableQueens.lean) · 93 public theorems · 16 definitions · 1,189 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops the hypergraph framework for the peaceable queens problem on finite square grids and flat tori, together with the $(a, b)$-plaid construction on $\mathbb{T}_{2n}$ and the Even Almost-Optimal Conjecture of Clinch, Drescher, Huynh, and Saffidine:

- **Grid and toroidal queen hypergraphs**: row, column, diagonal, and skew-diagonal subsets `boardRowSet`, `boardColSet`, `boardDiagSet`, `boardSkewDiagSet`, `torusDiagSet`, and `torusSkewDiagSet` on `squareBoard n`, `ZMod n` congruence bridges, the hypergraphs `gridHypergraph n` and `torusHypergraph n`, nonempty-edge characterizations, edge inclusions `exists_torus_edge_superset_of_grid_edge`, and the graph-adjacency bridge `isPeacefulBattle_gridHypergraph_iff_queenGraph` to `queenAdj`.
- **Peaceful battles and peaceable numbers**: `IsPeacefulBattle`, `IsPeaceable`, `peaceableNumber`, the classical peaceable queens number `peaceableQueensNumber n` ($a(n)$), and the toroidal peaceable queens number `torusPeaceableQueensNumber n` ($t(n)$), with full monotonicity, cardinality-shrinking (`IsPeaceable.of_le`, `isPeaceable_min_ncard_of_isPeacefulBattle`), attainment (`exists_isPeacefulBattle_peaceableNumber`), and comparison inequalities `torusPeaceableQueensNumber_le_peaceableQueensNumber` ($t(n) \le a(n)$) and `peaceableQueensNumber_mono` ($m \le n \implies a(m) \le a(n)$).
- **$(a, b)$-Plaids on $\mathbb{T}_{2n}$ and the Even Almost-Optimal Conjecture**: the explicit two-army constructions `plaidBlack n a b` and `plaidWhite n a b` on $[2n]^2$, the parity-based proof `isPeacefulBattle_torusHypergraph_plaidBattle` that $(B, W)$ is a peaceful battle on `torusHypergraph (2 * n)` whenever $a, b \le n$, the canonical conjecture predicate `EvenAlmostOptimalConjecture`, and its equivalent formulation `evenAlmostOptimalConjecture_iff_forall_max` over maximizers in $[1, k]^2$.
- **Exact small-$n$ evaluations and non-vacuity witnesses**: exact values $a(n) = t(n) = 0$ for $n \le 2$, $a(3) = 1$, $t(3) = 0$ (the strict separation $t(3) < a(3)$), lower bounds $2 \le t(4)$ and $2 \le a(4)$, and an explicit $(2, 2)$-plaid witness yielding $4 \le t(6)$.

**Main declarations**

- `Combinatorics.Chessboard.boardRowSet`, `Combinatorics.Chessboard.boardColSet`, `Combinatorics.Chessboard.boardDiagSet`, `Combinatorics.Chessboard.boardSkewDiagSet`, `Combinatorics.Chessboard.torusDiagSet`, `Combinatorics.Chessboard.torusSkewDiagSet`, `Combinatorics.Chessboard.gridHypergraph`, `Combinatorics.Chessboard.torusHypergraph`, `Combinatorics.Chessboard.exists_torus_edge_superset_of_grid_edge`, `Combinatorics.Chessboard.isPeacefulBattle_gridHypergraph_iff_queenGraph`.
- `Combinatorics.Chessboard.IsPeacefulBattle`, `Combinatorics.Chessboard.IsPeaceable`, `Combinatorics.Chessboard.peaceableNumber`, `Combinatorics.Chessboard.peaceableQueensNumber`, `Combinatorics.Chessboard.torusPeaceableQueensNumber`, `Combinatorics.Chessboard.torusPeaceableQueensNumber_le_peaceableQueensNumber`, `Combinatorics.Chessboard.peaceableQueensNumber_mono`.
- `Combinatorics.Chessboard.plaidBlack`, `Combinatorics.Chessboard.plaidWhite`, `Combinatorics.Chessboard.isPeacefulBattle_torusHypergraph_plaidBattle`, `Combinatorics.Chessboard.EvenAlmostOptimalConjecture`, `Combinatorics.Chessboard.evenAlmostOptimalConjecture_iff_forall_max`.
- `Combinatorics.Chessboard.peaceableQueensNumber_eq_zero_of_le_two`, `Combinatorics.Chessboard.torusPeaceableQueensNumber_eq_zero_of_le_two`, `Combinatorics.Chessboard.peaceableQueensNumber_three`, `Combinatorics.Chessboard.torusPeaceableQueensNumber_three`, `Combinatorics.Chessboard.two_le_torusPeaceableQueensNumber_four`, `Combinatorics.Chessboard.two_le_peaceableQueensNumber_four`, `Combinatorics.Chessboard.torusPeaceableQueensNumber_three_lt_peaceableQueensNumber_three`, `Combinatorics.Chessboard.plaidBattle_six_witness`.

**Literature-linked results**

- *conjecture, exact match* — Even almost-optimal conjecture bounding t(2k) within 2 of the optimal (a, b)-plaid construction. (1 declaration; Bell & Stevens 2008)

**Sources**: [Watkins 2004](https://doi.org/10.1515/9781400840922), *Across the Board*; [Bell & Stevens 2008](https://doi.org/10.1016/j.disc.2007.12.043), *A survey of known results and research areas for n-queens*; [Bollobás 1986](https://openalex.org/W97263645), *Combinatorics: Set Systems, Hypergraphs, Families of Vectors, and Combinatorial Probability*; [Cockayne 1990](https://doi.org/10.1016/0012-365x(90)90344-h), *Chessboard domination problems*


### Leaper, Knight, Generalized Knight, and $k$-Prince Chessboard Graphs

`PaperLib.Combinatorics.Chessboard.PrinceGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Chessboard/PrinceGraph.lean) · 80 public theorems · 20 definitions · 630 lines

Adjacency relations and simple graphs on $B \subseteq \mathbb{Z} \times \mathbb{Z}$ for $(a, b)$-leapers, knights, generalized $k$-knights, and $k$-princes (Manhattan distance $k$), with inclusion hierarchies, bridges to `Combinatorics.Grid.rectGridGraph`, `rookGraph`, and `kingGraph`, board symmetries (`≃g`), odd-step bipartiteness, and even-step parity obstructions to connectedness and Hamiltonicity. Proved under standard Lean axioms.

**Main declarations**

- **Adjacencies & graphs**: `leaperAdj`, `knightAdj`, `genKnightAdj`, `princeAdj`, `leaperGraph`, `knightGraph`, `genKnightGraph`, `princeGraph` (with `_def`, `princeAdj_iff_of_pos`, `_adj`, `DecidableRel`, `_irrefl`, `_symm`, `_comm`).
- **Inclusions, bridges & symmetries**: `leaperAdj_implies_princeAdj`, `leaperGraph_le_princeGraph`, `knightGraph_eq_genKnightGraph_three`, `knightGraph_le_princeGraph_three`, `genKnightGraph_le_princeGraph`, `princeGraph_one_eq_genKnightGraph_one`, `princeGraph_one_eq_rookGraph_inf_kingGraph`, `princeGraphOneIsoRectGrid`, `princeGraphTranslateIso`, `princeGraphSwapIso`, `princeGraphNegIso`, `leaperGraphTranslateIso`, `leaperGraphSwapIso`, `leaperGraphNegIso`.
- **Bipartiteness & parity**: `boardParity`, `princeGraphColoring`, `isBipartite_princeGraph_of_odd`, `isBipartiteWith_princeGraph_of_odd`, `isBipartite_leaperGraph_of_odd`, `isBipartite_knightGraph`, `isBipartite_genKnightGraph_of_odd`, `parity_eq_of_princeAdj_even`, `parity_eq_of_walk_princeGraph_even`, `parity_eq_of_reachable_princeGraph_even`, `not_connected_princeGraph_of_even`, `not_isHamiltonian_princeGraph_of_even`, `isHamiltonian_princeGraph_rectBoard_iff_of_even`.

**Sources**: [Watkins 2004](https://doi.org/10.1515/9781400840922), *Across the Board*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Cockayne 1990](https://doi.org/10.1016/0012-365x(90)90344-h), *Chessboard domination problems*


### Garsia--Remmel $q$-Rook Numbers, Row/Column Deletion, and Product Factorization

`PaperLib.Combinatorics.Chessboard.QRookNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Chessboard/QRookNumber.lean) · 64 public theorems · 12 definitions · 1,329 lines

This module develops the classical Garsia--Remmel (1986) and Dworkin (1998) $q$-rook theory on Young diagrams under standard Lean axioms, building on `Combinatorics.rookPlacements` and `Combinatorics.rookNumber` from `PaperLib.Combinatorics.Chessboard.RookPolynomial`, characteristic-free $q$-analogues from `PaperLib.RingTheory.HabiroRing.QAnalogue`, and `YoungDiagram.IsCorner` and `YoungDiagram.erase` from `TauCeti.Combinatorics.Young.Corner`:

1. **$q$-falling factorials and signed $q$-falling factorials**: `QAnalogue.qFalling` over any semiring, its product expansion over commutative semirings, factorial-clearing and Gaussian $q$-binomial identities (`QAnalogue.qFalling_mul_qFactorial_sub`, `QAnalogue.qBinom_mul_qFactorial_eq_qFalling`), and `QAnalogue.signedQFalling` over any ring with a unit $q \in A^\times$, agreeing unconditionally on natural casts via `QAnalogue.signedQFalling_natCast`.
2. **Row and column deletion on Young diagrams**: 0-indexed row deletion `YoungDiagram.delRow`, column deletion `YoungDiagram.delCol`, and combined row-column deletion `YoungDiagram.delRowCol`, together with row-length, column-length, cardinality, transpose, and commutativity identities, plus corner existence `YoungDiagram.exists_isCorner_of_ne_bot`.
3. **Garsia--Remmel $q$-rook numbers and Dworkin's corner recursion**: fixed-cardinality rook placements `Combinatorics.kRookPlacements`, the north/west uncancelled cell statistic `Combinatorics.qRookInv`, $q$-rook numbers `YoungDiagram.qRookNumber` and universal polynomials `YoungDiagram.qRookPoly`, transpose invariance `YoungDiagram.qRookNumber_transpose`, Dworkin's removable-corner deletion-contraction recurrence `YoungDiagram.qRookNumber_erase`, and the bottom-row recurrence `YoungDiagram.qRookNumber_succ_of_colLen_le_succ`.
4. **Garsia--Remmel product factorization**: the signed integer product identity `YoungDiagram.sum_qRookNumber_mul_signedQFalling` for all $x \in \mathbb{Z}$, the characteristic-free semiring identity `YoungDiagram.sum_qRookNumber_mul_qFalling` for all $x \in \mathbb{N}$, the maximal-rook formulas `YoungDiagram.qRookNumber_eq_prod_signedQInt` and `YoungDiagram.qRookNumber_self_colLen`, and explicit polynomial evaluations on $(2, 1)$.

**Main declarations**

- `QAnalogue.qFalling`, `QAnalogue.qFalling_def`, `QAnalogue.qFalling_mul_qFactorial_sub`, `QAnalogue.qBinom_mul_qFactorial_eq_qFalling`, `QAnalogue.signedQFalling`, `QAnalogue.signedQFalling_def`, `QAnalogue.signedQFalling_natCast`.
- `YoungDiagram.delRow`, `YoungDiagram.delCol`, `YoungDiagram.delRowCol`, `YoungDiagram.delCol_delRow_comm`, `YoungDiagram.card_delRowCol_of_mem`, `YoungDiagram.exists_isCorner_of_ne_bot`.
- `Combinatorics.kRookPlacements`, `Combinatorics.qRookInv`, `YoungDiagram.qRookNumber`, `YoungDiagram.qRookPoly`, `YoungDiagram.qRookNumber_transpose`, `YoungDiagram.qRookNumber_erase`, `YoungDiagram.qRookNumber_succ_of_colLen_le_succ`.
- `YoungDiagram.sum_qRookNumber_mul_signedQFalling`, `YoungDiagram.sum_qRookNumber_mul_qFalling`, `YoungDiagram.qRookNumber_eq_prod_signedQInt`, `YoungDiagram.qRookNumber_self_colLen`, `YoungDiagram.qRookPoly_two_one`.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Garsia & Remmel 1986](https://doi.org/10.1016/0097-3165(86)90083-x), *Q-counting rook configurations and a formula of frobenius*; [Dworkin 1998](https://doi.org/10.1006/jcta.1997.2823), *An Interpretation for Garsia and Remmel's q-Hit Numbers*; [Haglund 1998](https://doi.org/10.1006/aama.1998.0582), *q-Rook Polynomials and Matrices over Finite Fields*


### Queen Graph Domination Bounds

`PaperLib.Combinatorics.Chessboard.QueenDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Chessboard/QueenDomination.lean) · 34 public theorems · 2 definitions · 590 lines

Domination bounds and exact domination benchmarks on the finite square Queen graphs `queenGraphFin n` (on `Fin n × Fin n`) and `queenGraph (squareBoard n)` (on $\{1, \ldots, n\}^2 \subseteq \mathbb{Z} \times \mathbb{Z}$):

- degree positivity and non-isolation for $n \ge 2$, strengthening to the universal minimum degree lower bound $3(n - 1) \le \deg(u)$ for every cell $u$;
- P. H. Spencer's universal lower bound $n - 1 \le 2 |S|$ for every dominating set $S$ of `queenGraphFin n` (and `queenGraph (squareBoard n)`), yielding $n - 1 \le 2 \gamma(\mathcal{Q}_n)$ and $\lfloor n / 2 \rfloor \le \gamma(\mathcal{Q}_n)$;
- small exact domination numbers ($\gamma(\mathcal{Q}_n) = 1$ for $1 \le n \le 3$, and $0$ for $n = 0$), the order-$8$ upper bound $\gamma(\mathcal{Q}_8) \le 5$ via an explicit $5$-queen dominating set `queenDomSet8` (combining with $4 \le \gamma(\mathcal{Q}_8)$), and the exact order-$12$ domination number $\gamma(\mathcal{Q}_{12}) = 6$ via `queenDomSet12` and Spencer's lower bound.

**Main declarations**

- **Degree positivity and non-isolation**: `three_mul_sub_one_le_degree_queenGraph_squareBoard`, `three_mul_sub_one_le_degree_queenGraphFin`, `three_le_degree_queenGraph_squareBoard`, `three_le_degree_queenGraphFin`, `one_le_degree_queenGraph_squareBoard`, `one_le_degree_queenGraphFin`, `exists_adj_queenGraph_squareBoard`, `exists_adj_queenGraphFin`.
- **Spencer's domination lower bound**: `sub_one_le_two_mul_card_of_isDominatingSet_queenGraphFin`, `sub_one_le_two_mul_card_of_isDominatingSet_queenGraph_squareBoard`, `sub_one_le_two_mul_dominationNumber_queenGraphFin`, `sub_one_le_two_mul_dominationNumber_queenGraph_squareBoard`, `div_two_le_dominationNumber_queenGraphFin`, `div_two_le_dominationNumber_queenGraph_squareBoard`.
- **Exact benchmarks and dominating sets**: `queenDomSet8`, `queenDomSet8_def`, `card_queenDomSet8`, `isDominatingSet_queenDomSet8`, `queenDomSet12`, `queenDomSet12_def`, `card_queenDomSet12`, `isDominatingSet_queenDomSet12`, `dominationNumber_queenGraphFin_zero`, `dominationNumber_queenGraph_squareBoard_zero`, `dominationNumber_queenGraphFin_one`, `dominationNumber_queenGraph_squareBoard_one`, `dominationNumber_queenGraphFin_two`, `dominationNumber_queenGraph_squareBoard_two`, `dominationNumber_queenGraphFin_three`, `dominationNumber_queenGraph_squareBoard_three`, `four_le_dominationNumber_queenGraphFin_eight`, `four_le_dominationNumber_queenGraph_squareBoard_eight`, `dominationNumber_queenGraphFin_eight_le`, `dominationNumber_queenGraph_squareBoard_eight_le`, `dominationNumber_queenGraphFin_twelve`, `dominationNumber_queenGraph_squareBoard_twelve`.

**Sources**: [Watkins 2004](https://doi.org/10.1515/9781400840922), *Across the Board*; [Cockayne 1990](https://doi.org/10.1016/0012-365x(90)90344-h), *Chessboard domination problems*; [Östergård & Weakley 2001](https://doi.org/10.37236/1573), *Values of Domination Numbers of the Queen's Graph*


### Queen Lines, Degrees, Diameter, Claw-Freeness, and King Grid Lower Bounds

`PaperLib.Combinatorics.Chessboard.QueenLines` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Chessboard/QueenLines.lean) · 71 public theorems · 6 definitions · 853 lines

Line-incidence and neighborhood geometry of chessboard graphs on subsets $B \subseteq \mathbb{Z} \times \mathbb{Z}$:

- the four queen lines (`boardCol`, `boardRow`, `boardDiag`, `boardAntidiag`), their clique property, pairwise intersections, and neighborhood decompositions;
- clique-cover bounds on independent sets, $K_{1,5}$-freeness, diameter~$2$ and complete graph square on rectangular boards, and the exact claw-freeness threshold `(queenGraph (squareBoard n)).IsClawFree ↔ n ≤ 3` (with non-claw-freeness on infinite boards);
- the exact integer degree formula on `squareBoard n` and the multiplicity bound of~$4$ on maximum-degree cells;
- sharp finite intersection bounds between lines and closed neighborhoods, plus infinitude and finiteness of lines on `quarterPlaneBoard` and `wholePlaneBoard`;
- the $3$-spaced King grid odd independent set on `squareBoard n` yielding $\lfloor (n + 2) / 3 \rfloor^2 \le \alpha_{\mathrm{od}}(\mathcal{K}_n)$.

**Main declarations**

- **Lines**: `boardCol`, `boardRow`, `boardDiag`, `boardAntidiag`, `isClique_board*`, `board*_inter_board*_eq_singleton`, `closedNeighborSet_queenGraph_eq_four_lines`, `neighborSet_queenGraph_eq_four_lines_sdiff`, `neighborSet_queenGraph_subset_four_lines`.
- **Clique cover, diameter, square, claw-freeness**: `finite_neighborSet_queenGraph_inter_of_isIndepSet`, `ncard_neighborSet_queenGraph_inter_le_four`, `indepSetFreeOn_neighborSet_queenGraph_five`, `edist_queenGraph_le_two_of_isRectangularBoard`, `ediam_queenGraph_le_two_of_isRectangularBoard`, `square_queenGraph_eq_top_of_isRectangularBoard`, `ediam_queenGraph_squareBoard`, `diam_queenGraph_squareBoard`, `isClawFree_queenGraph_squareBoard_of_le_three`, `not_isClawFree_queenGraph_squareBoard`, `isClawFree_queenGraph_squareBoard_iff`, `not_isClawFree_queenGraph_quarterPlaneBoard`, `not_isClawFree_queenGraph_wholePlaneBoard`.
- **Degrees & intersections**: `degree_queenGraph_squareBoard_int`, `degree_queenGraph_squareBoard_le`, `ncard_maxDegree_queenGraph_squareBoard_le_four`, `finite_board*_inter_closedNeighborSet`, `ncard_board*_inter_closedNeighborSet_le_three`, `ncard_board*_inter_closedNeighborSet_le_four`, `ncard_board*_inter_closedNeighborSet_union_le_eight`, `infinite_board*_quarterPlaneBoard`, `finite_boardAntidiag_quarterPlaneBoard`, `infinite_board*_wholePlaneBoard`.
- **King grid**: `kingSpacedGrid`, `isIndepSet_kingSpacedGrid`, `subsingleton_neighborSet_kingGraph_inter_kingSpacedGrid`, `isOddIndepSet_kingSpacedGrid`, `ncard_kingSpacedGrid`, `oddIndepNumber_kingGraph_squareBoard_ge`.

**Sources**: [Watkins 2004](https://doi.org/10.1515/9781400840922), *Across the Board*; [Bell & Stevens 2008](https://doi.org/10.1016/j.disc.2007.12.043), *A survey of known results and research areas for n-queens*; [Cockayne 1990](https://doi.org/10.1016/0012-365x(90)90344-h), *Chessboard domination problems*


### Partial $n$-Queens Configurations, Pauls' Existence Theorem, and the Completion Threshold

`PaperLib.Combinatorics.Chessboard.QueensCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Chessboard/QueensCompletion.lean) · 58 public theorems · 7 definitions · 897 lines

Flags: 1 formalization caveat

Foundational theory of the $n$-queens and $n$-queens completion problems on the finite square chessboard `squareBoard n` ($\{1, \ldots, n\}^2 \subseteq \mathbb{Z} \times \mathbb{Z}$), built directly on the Queen graph `queenGraph (squareBoard n)` and the four queen-line families `boardCol`, `boardRow`, `boardDiag`, and `boardAntidiag`:

- partial $n$-queens configurations (`IsPartialNQueens`), their coordinate and line-intersection characterizations, finiteness, monotonicity, and the cardinality bound $|Q| \le n$;
- full $n$-queens configurations (`IsNQueensConfig`), their queen-line characterization, and unique occupancy of every row $1 \le i \le n$ and column $1 \le j \le n$;
- completable partial configurations (`IsCompletableNQueens`), downward closure under subsets, the set of unattacked squares (`unattackedSquares`) as the complement of closed neighborhoods (and of four-line unions), and structural constraints on completions;
- Pauls' (1874) $n$-queens existence theorem via the explicit Hoffman–Loessi–Moore modular column construction (`paulsQueensCol`, `paulsQueensConfig`), together with impossibility for $n = 2, 3$ and the complete solvability criterion $n = 0 \lor n = 1 \lor 4 \le n$;
- the $n$-queens completion threshold $qc(n)$ (`completionThreshold`), its attainment and upper bound $qc(n) < n$ for $n \ge 4$, and concrete witnesses on `squareBoard 4` establishing `completionThreshold 4 = 0`.

**Main declarations**

- **Partial & full $n$-queens**: `Combinatorics.Chessboard.IsPartialNQueens`, `Combinatorics.Chessboard.isPartialNQueens_def`, `Combinatorics.Chessboard.isPartialNQueens_iff`, `Combinatorics.Chessboard.IsPartialNQueens.finite`, `Combinatorics.Chessboard.IsPartialNQueens.subset`, `Combinatorics.Chessboard.IsPartialNQueens.subsingleton_inter_boardCol`, `Combinatorics.Chessboard.IsPartialNQueens.subsingleton_inter_boardRow`, `Combinatorics.Chessboard.IsPartialNQueens.subsingleton_inter_boardDiag`, `Combinatorics.Chessboard.IsPartialNQueens.subsingleton_inter_boardAntidiag`, `Combinatorics.Chessboard.IsPartialNQueens.ncard_inter_boardCol_le_one`, `Combinatorics.Chessboard.IsPartialNQueens.ncard_inter_boardRow_le_one`, `Combinatorics.Chessboard.IsPartialNQueens.ncard_inter_boardDiag_le_one`, `Combinatorics.Chessboard.IsPartialNQueens.ncard_inter_boardAntidiag_le_one`, `Combinatorics.Chessboard.IsPartialNQueens.ncard_le`, `Combinatorics.Chessboard.IsNQueensConfig`, `Combinatorics.Chessboard.isNQueensConfig_def`, `Combinatorics.Chessboard.isNQueensConfig_iff`, `Combinatorics.Chessboard.isNQueensConfig_iff_lines`, `Combinatorics.Chessboard.IsNQueensConfig.exists_row`, `Combinatorics.Chessboard.IsNQueensConfig.exists_col`.
- **Completability & unattacked squares**: `Combinatorics.Chessboard.IsCompletableNQueens`, `Combinatorics.Chessboard.isCompletableNQueens_def`, `Combinatorics.Chessboard.isCompletableNQueens_iff`, `Combinatorics.Chessboard.IsCompletableNQueens.isPartialNQueens`, `Combinatorics.Chessboard.IsCompletableNQueens.mono`, `Combinatorics.Chessboard.unattackedSquares`, `Combinatorics.Chessboard.unattackedSquares_def`, `Combinatorics.Chessboard.mem_unattackedSquares_iff`, `Combinatorics.Chessboard.mem_unattackedSquares_iff_lines`, `Combinatorics.Chessboard.unattackedSquares_eq_compl_iUnion`, `Combinatorics.Chessboard.unattackedSquares_eq_compl_iUnion_four_lines`, `Combinatorics.Chessboard.IsNQueensConfig.completion_subset_unattackedSquares`.
- **Pauls' existence theorem**: `Combinatorics.Chessboard.paulsQueensCol`, `Combinatorics.Chessboard.paulsQueensConfig`, `Combinatorics.Chessboard.isNQueensConfig_paulsQueensConfig`, `Combinatorics.Chessboard.exists_isNQueensConfig_of_four_le`, `Combinatorics.Chessboard.exists_isNQueensConfig_zero`, `Combinatorics.Chessboard.exists_isNQueensConfig_one`, `Combinatorics.Chessboard.not_exists_isNQueensConfig_two`, `Combinatorics.Chessboard.not_exists_isNQueensConfig_three`, `Combinatorics.Chessboard.exists_isNQueensConfig_iff`, `Combinatorics.Chessboard.empty_isCompletableNQueens_of_four_le`.
- **Completion threshold & witnesses**: `Combinatorics.Chessboard.completionThreshold`, `Combinatorics.Chessboard.completionThreshold_def`, `Combinatorics.Chessboard.completionThreshold_lt`, `Combinatorics.Chessboard.le_completionThreshold_iff`, `Combinatorics.Chessboard.isCompletableNQueens_of_le_completionThreshold`, `Combinatorics.Chessboard.completionThreshold_lt_of_not_isCompletable`, `Combinatorics.Chessboard.isNQueensConfig_four_witness`, `Combinatorics.Chessboard.isCompletableNQueens_four_pair_witness`, `Combinatorics.Chessboard.not_isCompletableNQueens_four_singleton_witness`, `Combinatorics.Chessboard.completionThreshold_four`.

**Sources**: [Watkins 2004](https://doi.org/10.1515/9781400840922), *Across the Board*; [Bell & Stevens 2008](https://doi.org/10.1016/j.disc.2007.12.043), *A survey of known results and research areas for n-queens*; [Hoffman, Loessi & Moore 1969](https://doi.org/10.1080/0025570x.1969.11975924), *Constructions for the Solution of the m Queens Problem*


### Classical Rook Polynomials, Permanents, and Staircase Fibonacci Polynomials

`PaperLib.Combinatorics.Chessboard.RookPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Chessboard/RookPolynomial.lean) · 89 public theorems · 17 definitions · 1,422 lines

This module develops the classical rook theory of finite 0-indexed boards `B : Finset (ℕ × ℕ)`, establishing the matrix-permanent bridge, Stanley's complement inclusion-exclusion formula, board isomorphisms, and the identification of rook polynomials on staircase-shaped boards with Fibonacci rook polynomials (OEIS A011973):

1. **Classical rook placements and rook polynomials**: `Combinatorics.rookPlacements`, `Combinatorics.rookNumber`, and `Combinatorics.rookPoly R B` over any semiring `R`, with coefficient extraction (`Combinatorics.coeff_rookPoly`), coefficient-ring base change (`Combinatorics.map_rookPoly`), and empty/singleton evaluations.
2. **Riordan cell-deletion recursion and disjoint board factorization**: the single-cell deletion recurrence `Combinatorics.rookPoly_eq_X_mul_filter_add_erase`, row/column disjointness `Combinatorics.AreDisjointBoards`, binary product factorization `Combinatorics.rookPoly_union_eq_mul_of_areDisjointBoards`, and finite family factorization `Combinatorics.rookPoly_biUnion_eq_prod`.
3. **Coordinate symmetries and board isomorphism**: invariance under coordinate-wise injective maps (`Combinatorics.rookPoly_image_prodMap`), transposition (`Combinatorics.rookPoly_transposeBoard`), coordinate shifts (`Combinatorics.rookPoly_shiftBoard`), and the equivalence relation `Combinatorics.IsBoardIso`.
4. **Permanent bridge and Stanley's complement formula**: the `n × n` grid `Combinatorics.squareGrid`, the `(0, 1)`-indicator matrix `Combinatorics.boardMatrix`, the permanent identity `Combinatorics.rookNumber_eq_permanent_boardMatrix` (and `Combinatorics.coeff_rookPoly_eq_permanent_boardMatrix`), and Stanley's inclusion-exclusion identity `Combinatorics.rookNumber_eq_sum_neg_one_pow_mul_coeff_compl`.
5. **Fibonacci rook polynomials and staircase boards**: `Polynomial.fibonacciRookPoly`, evaluation at `1` to shifted Fibonacci numbers `Nat.fib (n + 2)`, explicit binomial coefficients, the four staircase families `Combinatorics.staircaseO`, `Combinatorics.staircaseOT`, `Combinatorics.staircaseE`, `Combinatorics.staircaseET`, the predicate `Combinatorics.IsStaircaseBoard`, the identification `Combinatorics.rookPoly_staircase_eq_fibonacciRookPoly`, and concrete small-board witnesses.

**Main declarations**

- `Combinatorics.rookPlacements`, `Combinatorics.rookNumber`, `Combinatorics.rookPoly`, `Combinatorics.rookPoly_eq_sum_rookNumber`, `Combinatorics.coeff_rookPoly`, `Combinatorics.map_rookPoly`, `Combinatorics.rookPoly_empty`, `Combinatorics.rookPoly_singleton`.
- `Combinatorics.rookPoly_eq_X_mul_filter_add_erase`, `Combinatorics.AreDisjointBoards`, `Combinatorics.rookPoly_union_eq_mul_of_areDisjointBoards`, `Combinatorics.rookPoly_biUnion_eq_prod`.
- `Combinatorics.rookPoly_image_prodMap`, `Combinatorics.rookPoly_transposeBoard`, `Combinatorics.rookPoly_shiftBoard`, `Combinatorics.IsBoardIso`.
- `Combinatorics.squareGrid`, `Combinatorics.boardMatrix`, `Combinatorics.rookNumber_eq_permanent_boardMatrix`, `Combinatorics.coeff_rookPoly_eq_permanent_boardMatrix`, `Combinatorics.rookNumber_eq_sum_neg_one_pow_mul_coeff_compl`.
- `Polynomial.fibonacciRookPoly`, `Polynomial.coeff_fibonacciRookPoly`, `Polynomial.eval_one_fibonacciRookPoly`, `Combinatorics.staircaseO`, `Combinatorics.staircaseOT`, `Combinatorics.staircaseE`, `Combinatorics.staircaseET`, `Combinatorics.IsStaircaseBoard`, `Combinatorics.rookPoly_staircase_eq_fibonacciRookPoly`.

**Sources**: [Riordan 1980](https://doi.org/10.1515/9781400854332), *An Introduction to Combinatorial Analysis*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Garsia & Remmel 1986](https://doi.org/10.1016/0097-3165(86)90083-x), *Q-counting rook configurations and a formula of frobenius*


