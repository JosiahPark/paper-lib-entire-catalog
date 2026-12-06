# Board Tiling

Area `PaperLib.Combinatorics.BoardTiling` of DeepMind's PaperLib: 17 modules, 658 public theorems, 189 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AztecDiamond/HankelRecurrence` | 21 | Coupled 4-Color Octahedron Recurrence for Large Schröder Hankel Determinants |
| `AztecDiamond/OctahedronRecurrence` | 6 | Coupled 4-Color Octahedron Recurrence for Aztec Diamond Pyramids |
| `AztecDiamond/Pyramid` | 43 | Aztec Diamond Pyramids, Simplex Coordinates, and Row Decompositions |
| `AztecDiamond/PyramidStatistics` | 71 | Aztec Diamond Pyramid Statistics, Conservation Laws, and Generating Functions |
| `AztecDiamond/RowGeneratingFunction` | 7 | Row-Pyramid Generating Functions and Exchange Recurrences |
| `AztecDiamond/RowPyramid` | 49 | Finite Row Pyramids and Interval Partitions |
| `AztecDiamond/SchroederColumnProfile` | 8 | Non-Intersecting Schröder Column Profiles and Telescoped Partition Weights |
| `AztecDiamond/SchroederNetwork` | 21 | Planar Large Schröder Network, Column Intervals, and LGV Determinant Evaluation |
| `AztecDiamond/SchroederSequence` | 27 | Weighted Large Schröder Sequences and First-Return Cauchy Convolution |
| `Basic` | 80 | Board Tilings of `[n]`: Intervals, Word Bijections, and Board Reversal |
| `Circular` | 51 | Typed Linear Metatile Words and Circular Board Tilings (Bracelets) |
| `Counting` | 36 | Board Tiling Enumeration, Linear Recurrences, and Fibonacci Specialization |
| `DominoStrip` | 50 | Planar Lattice Domino Tilings and the `2 × n` Strip Correspondence |
| `RectTiling` | 55 | Planar Integer Rectangle Tilings, Primitive Tile Sets, and Asymptotic Tileability |
| `Tetromino` | 50 | Planar T-Tetromino Placements, Tilings, and Walkup Admissibility |
| `TetrominoChainGraph` | 79 | Korn--Pak Chain Graphs, Shaded-Arrow Progressions, and the HV Theorem |
| `TetrominoWalkup` | 4 | Walkup's Diagonal Classification and Rectangle Tileability Theorem |

### Coupled 4-Color Octahedron Recurrence for Large Schröder Hankel Determinants

`PaperLib.Combinatorics.BoardTiling.AztecDiamond.HankelRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/AztecDiamond/HankelRecurrence.lean) · 21 public theorems · 6 definitions · 670 lines

This module establishes the shifted Hankel determinant identities and the coupled 4-color octahedron recurrence for roof-normalized Hankel determinants of weighted Large Schröder sequences over an arbitrary field `F`:

1. **Unshifted and shifted Hankel determinants**: definitions of `Combinatorics.hankel0`, `Combinatorics.hankel1`, and `Combinatorics.hankel2`, and block-Toeplitz proofs of the two color-swapped shifted Hankel determinant identities `Combinatorics.hankel1_succ` and `Combinatorics.hankel0_eq_pow_mul_hankel1`.
2. **Roof normalization and Desnanot–Jacobi condensation**: the normalization roof product `Combinatorics.schroederRoof` and normalized Hankel determinant `Combinatorics.normSchroederHankel`, satisfying the coupled 4-color octahedron recurrence `Combinatorics.normSchroederHankel_octahedron` (`Combinatorics.normSchroederHankel_add_two_mul`) via `Matrix.det_interiorCore_mul_det`.
3. **Uniform tiling specialization**: when `2 ≠ 0` in `F`, evaluation at `(1, 1, 1, 1)` yields `2 ^ (k * (k + 1) / 2)` (`Combinatorics.normSchroederHankel_ones`, `Combinatorics.hankel1_ones`).

**Main declarations**

- `Combinatorics.hankel0`, `Combinatorics.hankel1`, `Combinatorics.hankel2`: unshifted and shifted Hankel determinants of `Combinatorics.schroederSeq`.
- `Combinatorics.hankel1_succ`, `Combinatorics.hankel0_eq_pow_mul_hankel1`: color-swapped shifted Hankel determinant identities.
- `Combinatorics.schroederRoof`, `Combinatorics.schroederRoof_ne_zero`, `Combinatorics.normSchroederHankel`: roof product and normalized Large Schröder Hankel determinant.
- `Combinatorics.normSchroederHankel_add_two_mul`, `Combinatorics.normSchroederHankel_octahedron`, `Combinatorics.normSchroederHankel_ones`, `Combinatorics.hankel1_ones`: coupled 4-color octahedron recurrence and uniform Aztec-diamond specialization.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Brualdi & Kirkland 2005](https://doi.org/10.1016/j.jctb.2005.02.001), *Aztec diamonds and digraphs, and Hankel determinants of Schröder numbers*; [Speyer 2007](https://doi.org/10.1007/s10801-006-0039-y), *Perfect matchings and the octahedron recurrence*; [Eu & Fu 2005](https://doi.org/10.37236/1915), *A Simple Proof of the Aztec Diamond Theorem*


### Coupled 4-Color Octahedron Recurrence for Aztec Diamond Pyramids

`PaperLib.Combinatorics.BoardTiling.AztecDiamond.OctahedronRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/AztecDiamond/OctahedronRecurrence.lean) · 6 public theorems · 7 definitions · 579 lines

This module bridges the non-intersecting Large Schröder column profiles of `Combinatorics.SchroederColumnHeights` with the 4-color graded Aztec diamond pyramid partitions of `Combinatorics.AztecPyramidPartition`, identifies the normalized Large Schröder Hankel determinant `Combinatorics.normSchroederHankel` with the 4-color Aztec diamond generating function `Combinatorics.aztecGenFun4`, and transfers the field-level Hankel octahedron recurrence to the universal coupled 4-color and 2-color octahedron recurrences over any commutative semiring.

**Main declarations**

- `Combinatorics.columnProfileAztecEquiv`: explicit equivalence between `SchroederColumnHeights k` and `AztecPyramidPartition k`.
- `Combinatorics.stoneWeight_columnProfileAztecEquiv`: exact matching of `SchroederColumnHeights.stoneWeight` with the 4-color stone-count monomial of the corresponding `AztecPyramidPartition k`.
- `Combinatorics.sum_stoneWeight_eq_aztecGenFun4` and `Combinatorics.normSchroederHankel_eq_aztecGenFun4`: identification of the column-profile sum and normalized Large Schröder Hankel determinant with `aztecGenFun4`.
- `Combinatorics.aztecGenFun4_add_two_mul`, `Combinatorics.aztecGenFun4_octahedron`, and `Combinatorics.aztecGenFun2_octahedron`: universal coupled 4-color and 2-color octahedron recurrences for Aztec diamond pyramid generating functions over any commutative semiring.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Speyer 2007](https://doi.org/10.1007/s10801-006-0039-y), *Perfect matchings and the octahedron recurrence*; [Propp 2003](https://doi.org/10.1016/s0304-3975(02)00815-0), *Generalized domino-shuffling*; [Elkies, Kuperberg, Larsen & Propp 1992](https://doi.org/10.1023/a:1022420103267), *Alternating-Sign Matrices and Domino Tilings (Part I)*


### Aztec Diamond Pyramids, Simplex Coordinates, and Row Decompositions

`PaperLib.Combinatorics.BoardTiling.AztecDiamond.Pyramid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/AztecDiamond/Pyramid.lean) · 43 public theorems · 18 definitions · 697 lines

This module develops the structural foundation of finite **Aztec diamond pyramids** `AD_k`, including layer-by-row and three-dimensional simplex stone coordinates, explicit height-preserving coordinate bijections, intra-row and inter-row downward stability, equivalence with simplex-stable stone subsets, and row-by-row decomposition and reconstruction via `Combinatorics.RowPyramidPartition`.

**Main declarations**

- `Combinatorics.AztecRowIndex`, `Combinatorics.AztecEvenStone`, `Combinatorics.AztecOddStone`, `Combinatorics.SimplexEvenStone`, `Combinatorics.SimplexOddStone`, `Combinatorics.heightOfSimplex`, `Combinatorics.aztecEvenSimplexEquiv`, and `Combinatorics.aztecOddSimplexEquiv`: layer-by-row and simplex stone coordinates of `AD_k` with height-preserving bijections.
- `Combinatorics.AztecPyramidPartition`, `Combinatorics.AztecPyramidPartition.empty`, `Combinatorics.AztecPyramidPartition.IsSimplexStable`, `Combinatorics.AztecPyramidPartition.ofSimplex`, and `Combinatorics.AztecPyramidPartition.simplexEquiv`: downward-stable partitions of `AD_k` and equivalence with simplex-stable stone pairs.
- `Combinatorics.AztecPyramidPartition.rowRestriction`, `Combinatorics.AztecPyramidPartition.ext_rowRestriction`, `Combinatorics.AztecPyramidPartition.IsInterRowStable`, `Combinatorics.AztecPyramidPartition.ofRowPartitions`, and `Combinatorics.AztecPyramidPartition.rowPartitionsEquiv`: restriction to individual row pyramids and equivalence with inter-row-stable families of `RowPyramidPartition`s.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Elkies, Kuperberg, Larsen & Propp 1992](https://doi.org/10.1023/a:1022420103267), *Alternating-Sign Matrices and Domino Tilings (Part I)*; [Elkies, Kuperberg, Larsen & Propp 1992](https://doi.org/10.1023/a:1022483817303), *Alternating-Sign Matrices and Domino Tilings (Part II)*; [Propp 2003](https://doi.org/10.1016/s0304-3975(02)00815-0), *Generalized domino-shuffling*


### Aztec Diamond Pyramid Statistics, Conservation Laws, and Generating Functions

`PaperLib.Combinatorics.BoardTiling.AztecDiamond.PyramidStatistics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/AztecDiamond/PyramidStatistics.lean) · 71 public theorems · 21 definitions · 717 lines

This module develops the 2-color and 4-color statistics, sharp stone-difference and remaining-stone inequalities, simplicity characterizations, row-length conservation laws, and generating functions of finite **Aztec diamond pyramids** `AD_k` over arbitrary commutative semirings.

**Main declarations**

- `Combinatorics.AztecPyramidPartition.whiteRemovedCount`, `Combinatorics.AztecPyramidPartition.yellowRemovedCount`, `Combinatorics.AztecPyramidPartition.blackRemovedCount`, `Combinatorics.AztecPyramidPartition.blueRemovedCount`, `Combinatorics.AztecPyramidPartition.alteredRows`, `Combinatorics.AztecPyramidPartition.alteredRowsEven`, `Combinatorics.AztecPyramidPartition.alteredRowsOdd`, and `Combinatorics.AztecPyramidPartition.IsSimple`: parity-refined 4-color stone counts, altered row sets, and simple Aztec diamond pyramid partitions.
- `Combinatorics.AztecPyramidPartition.oddRemoved_card_add_alteredRows_card_le`, `Combinatorics.AztecPyramidPartition.evenRemoved_card_eq_add_alteredRows_card_iff`, `Combinatorics.AztecPyramidPartition.isSimple_iff_white_and_yellow`, `Combinatorics.AztecPyramidPartition.remainingWhiteInAltered_le_remainingBlackInAltered`, `Combinatorics.AztecPyramidPartition.remainingWhiteInAltered_eq_remainingBlackInAltered_iff`, and `Combinatorics.AztecPyramidPartition.remainingWhiteInAltered_add_height_add_evenRemoved_card`: sharp stone-difference and remaining-stone characterizations of simplicity and exact row-length conservation laws (along with even-height and odd-height parity refinements).
- `Combinatorics.aztecGenFun2`, `Combinatorics.aztecGenFun4`, `Combinatorics.map_aztecGenFun2`, `Combinatorics.map_aztecGenFun4`, `Combinatorics.aztecGenFun4_fold`, `Combinatorics.aztecGenFun4_zero`, `Combinatorics.aztecGenFun2_zero`, `Combinatorics.aztecGenFun4_one`, and `Combinatorics.aztecGenFun2_one`: 2-color and 4-color Aztec diamond pyramid generating functions, functoriality, variable folding, and base evaluations.

**Sources**: [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Elkies, Kuperberg, Larsen & Propp 1992](https://doi.org/10.1023/a:1022420103267), *Alternating-Sign Matrices and Domino Tilings (Part I)*; [Elkies, Kuperberg, Larsen & Propp 1992](https://doi.org/10.1023/a:1022483817303), *Alternating-Sign Matrices and Domino Tilings (Part II)*; [Speyer 2007](https://doi.org/10.1007/s10801-006-0039-y), *Perfect matchings and the octahedron recurrence*


### Row-Pyramid Generating Functions and Exchange Recurrences

`PaperLib.Combinatorics.BoardTiling.AztecDiamond.RowGeneratingFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/AztecDiamond/RowGeneratingFunction.lean) · 7 public theorems · 5 definitions · 421 lines

This module develops the enumerative theory of the bivariate generating function `Combinatorics.rowPyramidGenFun` of finite two-layer row pyramids `R_k` over arbitrary commutative semirings, establishing its boundary evaluations, ring-homomorphism functoriality, three-term linear recurrence, and universal subtraction-free bilinear Cassini/exchange identity.

**Main declarations**

- `Combinatorics.rowPyramidGenFun`, `Combinatorics.rowPyramidGenFun_zero`, `Combinatorics.rowPyramidGenFun_one`, and `Combinatorics.map_rowPyramidGenFun`: bivariate generating function `∑_P y₀^{|whiteRemoved|} y₁^{|blackRemoved|}` of `RowPyramidPartition k`, initial values, and commutation with ring homomorphisms.
- `Combinatorics.rowPyramidGenFun_add_two_eq` and `Combinatorics.rowPyramidGenFun_three_term_recurrence`: subtraction-free and commutative-ring three-term linear recurrences.
- `Combinatorics.rowPyramidGenFun_mul_sub_two_eq`: universal bilinear Cassini/exchange identity over any commutative semiring, matching the Kronecker cluster exchange relation.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Elkies, Kuperberg, Larsen & Propp 1992](https://doi.org/10.1023/a:1022420103267), *Alternating-Sign Matrices and Domino Tilings (Part I)*; [Propp 2003](https://doi.org/10.1016/s0304-3975(02)00815-0), *Generalized domino-shuffling*


### Finite Row Pyramids and Interval Partitions

`PaperLib.Combinatorics.BoardTiling.AztecDiamond.RowPyramid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/AztecDiamond/RowPyramid.lean) · 49 public theorems · 14 definitions · 608 lines

This module develops the combinatorial theory of finite two-layer **row pyramids** `R_k` (`k` top white stones and `k - 1` bottom black stones), including downward stability, altered and simple partitions, interval removals, sharp stone-difference and remaining-stone inequalities, unique interval decomposition, exact enumeration, and irredundancy witnesses for the simplicity axioms.

**Main declarations**

- `Combinatorics.RowPyramidPartition`: downward-stable stone removals from the two-layer row pyramid `R_k`, with `Combinatorics.RowPyramidPartition.empty`, `Combinatorics.RowPyramidPartition.IsAltered`, `Combinatorics.RowPyramidPartition.HasNoExposedBlack`, `Combinatorics.RowPyramidPartition.IsConsecutiveWhite`, `Combinatorics.RowPyramidPartition.IsSimple`, `Combinatorics.RowPyramidPartition.remainingWhite`, `Combinatorics.RowPyramidPartition.remainingBlack`, and explicit interval constructor `Combinatorics.RowPyramidPartition.ofInterval`.
- `Combinatorics.RowPyramidPartition.blackRemoved_card_lt_of_isAltered`, `Combinatorics.RowPyramidPartition.eq_empty_or_blackRemoved_card_lt`, `Combinatorics.RowPyramidPartition.whiteRemoved_card_eq_succ_iff`, `Combinatorics.RowPyramidPartition.remainingWhite_le_remainingBlack_of_isAltered`, `Combinatorics.RowPyramidPartition.remainingWhite_eq_remainingBlack_iff_of_isAltered`, `Combinatorics.RowPyramidPartition.existsUnique_ofInterval_of_isSimple_of_isAltered`, and `Combinatorics.RowPyramidPartition.card_filter_whiteRemoved_blackRemoved`: sharp stone-difference and remaining-stone inequalities, simplicity characterizations, unique interval decomposition, and exact enumeration.
- `Combinatorics.RowPyramidPartition.nonSimpleDisconnected3` and `Combinatorics.RowPyramidPartition.nonSimpleExposed2`: explicit partitions witnessing the independence of consecutive white removals and absence of exposed black stones.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Elkies, Kuperberg, Larsen & Propp 1992](https://doi.org/10.1023/a:1022420103267), *Alternating-Sign Matrices and Domino Tilings (Part I)*; [Eu & Fu 2005](https://doi.org/10.37236/1915), *A Simple Proof of the Aztec Diamond Theorem*


### Non-Intersecting Schröder Column Profiles and Telescoped Partition Weights

`PaperLib.Combinatorics.BoardTiling.AztecDiamond.SchroederColumnProfile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/AztecDiamond/SchroederColumnProfile.lean) · 8 public theorems · 13 definitions · 837 lines

Constructs `Combinatorics.SchroederColumnHeights`, proves the bijection with non-intersecting identity Schröder path tuples, telescopes `TauCeti.pathTupleWeight` into `Combinatorics.schroederRoof` times `Combinatorics.SchroederColumnHeights.stoneWeight`, and proves `Combinatorics.normSchroederHankel_eq_sum_columnProfile`.

**Main declarations**

- `Combinatorics.SchroederColumnHeights`, `Combinatorics.SchroederColumnHeights.stoneWeight`: column-profile encoding and 4-color stone weight.
- `Combinatorics.schroederWalk_eq_of_mem_vertices_iff`, `Combinatorics.nonIntersectingSchroederEquiv`: walk uniqueness and profile bijection.
- `Combinatorics.pathTupleWeight_eq_schroederRoof_mul_stoneWeight`, `Combinatorics.normSchroederHankel_eq_sum_columnProfile`: telescoped weight and Hankel sum.

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bressoud 1999](https://doi.org/10.1017/cbo9780511613449), *Proofs and Confirmations*; [Eu & Fu 2005](https://doi.org/10.37236/1915), *A Simple Proof of the Aztec Diamond Theorem*; [Brualdi & Kirkland 2005](https://doi.org/10.1016/j.jctb.2005.02.001), *Aztec diamonds and digraphs, and Hankel determinants of Schröder numbers*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*


### Planar Large Schröder Network, Column Intervals, and LGV Determinant Evaluation

`PaperLib.Combinatorics.BoardTiling.AztecDiamond.SchroederNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/AztecDiamond/SchroederNetwork.lean) · 21 public theorems · 7 definitions · 709 lines

This module constructs the finite planar Large Schröder directed acyclic network in rotated column-crossing coordinates `(a, c) = ((x + y) / 2, (x - y) / 2)`, evaluates its single-path total weights in terms of `Combinatorics.schroederDP` and `Combinatorics.schroederSeq`, develops the column-interval theory `[c(a), d(a)]` of directed walks, proves non-existence of vertex-disjoint path tuples for non-identity permutations, and evaluates the once-shifted Hankel determinant `Combinatorics.hankel1` via the Lindström–Gessel–Viennot lemma:

1. **Rotated `(a, c)` Large Schröder DAG**: finite vertex set `Combinatorics.SchroederVertex`, simple directed edges `Combinatorics.SchroederEdge` (up, down, and flat steps), acyclicity `Combinatorics.schroederGraph_isAcyclic`, height-dependent edge weights `Combinatorics.schroederEdgeWeight`, and diagonal sources/sinks `Combinatorics.schroederSource` and `Combinatorics.schroederSink`.
2. **Dynamic-programming path-weight evaluation**: exact evaluation of `TauCeti.totalPathWeight` to `Combinatorics.schroederSink` via `Combinatorics.schroederDP` (`Combinatorics.totalPathWeight_schroederSink_of_le`) and source-to-sink evaluation `Combinatorics.totalPathWeight_schroederSource_schroederSink`.
3. **Column intervals and LGV determinant**: column extrema `Combinatorics.schroederColMin` and `Combinatorics.schroederColMax`, contiguous column-interval membership `Combinatorics.mem_vertices_iff_schroederColInterval`, downward non-crossing propagation, elimination of non-identity permutations `Combinatorics.not_isNonIntersecting_schroeder_of_ne_one`, and the LGV formula `Combinatorics.hankel1_eq_sum_nonIntersecting`.

**Main declarations**

- `Combinatorics.SchroederVertex`, `Combinatorics.SchroederEdge`, `Combinatorics.schroederGraph_isAcyclic`, `Combinatorics.schroederEdgeWeight`, `Combinatorics.schroederSource`, `Combinatorics.schroederSink`: finite Large Schröder network.
- `Combinatorics.totalPathWeight_schroederSink_of_le`, `Combinatorics.totalPathWeight_schroederSource_schroederSink`: path-weight evaluations.
- `Combinatorics.schroederColMin`, `Combinatorics.schroederColMax`, `Combinatorics.mem_vertices_iff_schroederColInterval`, `Combinatorics.areVertexDisjoint_iff_schroederColInterval`, `Combinatorics.schroederColMax_lt_schroederColMin_of_disjoint`: column-interval API.
- `Combinatorics.not_isNonIntersecting_schroeder_of_ne_one`, `Combinatorics.hankel1_eq_sum_nonIntersecting`: planar non-crossing ordering and LGV determinant evaluation of `Combinatorics.hankel1`.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*; [Lindström 1973](https://doi.org/10.1112/blms/5.1.85), *On the Vector Representations of Induced Matroids*; [Eu & Fu 2005](https://doi.org/10.37236/1915), *A Simple Proof of the Aztec Diamond Theorem*


### Weighted Large Schröder Sequences and First-Return Cauchy Convolution

`PaperLib.Combinatorics.BoardTiling.AztecDiamond.SchroederSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/AztecDiamond/SchroederSequence.lean) · 27 public theorems · 6 definitions · 386 lines

This module develops the 4-color height-weighted Large Schröder dynamic-programming array, its return sequence, the first-return Cauchy-convolution recurrence, and the formal reciprocal Cauchy-convolution identities over a field:

1. **Height-periodic step weights and DP array**: 2-periodic height-indexed up-step weights `Combinatorics.schroederU` and horizontal-step weights `Combinatorics.schroederE`, together with the horizontal-span dynamic-programming array `Combinatorics.schroederDP`, support vanishing above the diagonal, and parity vanishing.
2. **Return sequence and first-return convolution**: the weighted Large Schröder return sequence `Combinatorics.schroederSeq` and its color-swapped first-return convolution identity `Combinatorics.schroederSeq_first_return` (`Combinatorics.schroederSeq_succ`).
3. **Reciprocal Cauchy-convolution identities**: the formal reciprocal sequence `Combinatorics.schroederRecip` and its left and right Cauchy-convolution identities with `Combinatorics.schroederSeq`.

**Main declarations**

- `Combinatorics.schroederU`, `Combinatorics.schroederE`, `Combinatorics.schroederDP`, `Combinatorics.schroederSeq`: 4-color Large Schröder step weights, DP array, and return sequence.
- `Combinatorics.schroederSeq_succ`, `Combinatorics.schroederSeq_first_return`: color-swapped first-return convolution identities.
- `Combinatorics.schroederRecip`, `Combinatorics.sum_schroederRecip_mul_schroederSeq`, `Combinatorics.sum_schroederSeq_mul_schroederRecip`: reciprocal formal power series coefficients and Cauchy inverse identities.

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Brualdi & Kirkland 2005](https://doi.org/10.1016/j.jctb.2005.02.001), *Aztec diamonds and digraphs, and Hankel determinants of Schröder numbers*; [Eu & Fu 2005](https://doi.org/10.37236/1915), *A Simple Proof of the Aztec Diamond Theorem*


### Board Tilings of `[n]`: Intervals, Word Bijections, and Board Reversal

`PaperLib.Combinatorics.BoardTiling.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/Basic.lean) · 80 public theorems · 14 definitions · 927 lines

Flags: 1 formalization caveat

Foundational theory of one-dimensional $\Lambda$-board tilings of $[n] = \{1, \dots, n\}$, represented canonically as finite partitions `T : Finpartition (Finset.Icc 1 n)` whose blocks are contiguous positive-integer intervals with cardinalities in `Λ : Set ℕ`.

**Main declarations**

- `Finpartition.IsContiguousInterval`, `Finpartition.isContiguousInterval_iff_max_sub_min`: contiguous positive-integer intervals `Finset.Icc a b` (`1 ≤ a ≤ b`) and decidability.
- `Finpartition.IsBoardTiling`, `Finpartition.boardTilings`, `Finpartition.part_one_eq_Icc`, `Finpartition.part_last_eq_Icc`: $\Lambda$-board tilings of `[n]` and endpoint tile structure.
- `Finpartition.reverseBoard`, `Finpartition.reverseBoardEquiv`: board-reflection involution $i \mapsto n + 1 - i$ preserving tilings, block cardinalities, and shared-tile intersections.
- `Finpartition.boardWords`, `Finpartition.boardTilingOfComposition`, `Finpartition.compositionOfBoardTiling`, `Finpartition.boardTilingOfWord`, `Finpartition.wordOfBoardTiling`, `Finpartition.boardTilingsEquivComposition`, `Finpartition.boardTilingsEquivWords`, `Finpartition.card_boardTilings_eq_card_boardWords`: bijections between $\Lambda$-board tilings, `Composition n`, and length words, together with tile, singleton, reversal, and first-tile cons characterizations.

**Sources**: [Benjamin & Quinn 2003](https://doi.org/10.5948/9781614442080), *Proofs that Really Count*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Lee, Kim & Cho 2003](https://doi.org/10.1016/s0166-218x(03)00331-7), *Some combinatorial identities via Fibonacci numbers*; [Klarner 1969](https://doi.org/10.1016/s0021-9800(69)80044-x), *Packing a rectangle with congruent N-ominoes*


### Typed Linear Metatile Words and Circular Board Tilings (Bracelets)

`PaperLib.Combinatorics.BoardTiling.Circular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/Circular.lean) · 51 public theorems · 8 definitions · 780 lines

Flags: 3 formalization caveats

Combinatorial theory of typed linear metatile tilings of straight and circular $n$-boards. Given a finite index type `ι` of metatile types with positive lengths `len : ι → ℕ`, a typed linear $n$-board tiling is a word `w : List ι` whose mapped length sum `(w.map len).sum` equals `n`, while a nonempty circular $n$-board tiling (or bracelet) is a pair `(w, p) : List ι × ℕ` consisting of a nonempty word `w = i :: rest` of total length `n` together with a phase `p < len i` specifying the placement of the first metatile relative to the join (`p = 0` being in-phase and `0 < p` out-of-phase).

**Main declarations**

- `Finpartition.typedBoardWords`, `Finpartition.typedBoardCount`, `Finpartition.typedBoardCount_recurrence`, `Finpartition.card_typedBoardWords_eq_card_boardTilings`, `Finpartition.typedBoardCount_eq_boardTilingCount`, `Finpartition.typedBoardCount_bool_one_two`: typed linear metatile words, their integer-indexed count, linear recurrence, and bridge to untyped `Finpartition.boardTilings` when `len` is injective.
- `Finpartition.IsInPhase`, `Finpartition.maxMetatileLen`, `Finpartition.circularTilings`, `Finpartition.circularTilingCount`: circular metatile tilings, phase predicate, maximum metatile length, and integer-indexed circular tiling count.
- `Finpartition.card_circularTilings_eq_sum_first`, `Finpartition.card_circularTilings_eq_inPhase_add`, `Finpartition.circularTilingCount_eq_sum_first`, `Finpartition.circularTilingCount_eq_inPhase_add`, `Finpartition.circularTilingCount_recurrence`: first-metatile, phase-split, and general circular metatile recurrences over `ℤ`.
- `Finpartition.circularTilingCount_bool_one_two`, `Finpartition.exists_mem_circularTilings_isInPhase`, `Finpartition.exists_mem_circularTilings_not_isInPhase`: Lucas specialization and non-vacuity witnesses for `IsInPhase`.
- `Finpartition.circularTilingsByCount`, `Finpartition.circularTilingByCount`, `Finpartition.circularTilingByCount_eq_sum_first`, `Finpartition.circularTilingByCount_recurrence`: tile-count-indexed circular metatile tilings and their linear recurrence over `ℤ`.

**Sources**: [Benjamin & Quinn 2003](https://doi.org/10.5948/9781614442080), *Proofs that Really Count*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Lee, Kim & Cho 2003](https://doi.org/10.1016/s0166-218x(03)00331-7), *Some combinatorial identities via Fibonacci numbers*; [Klarner 1969](https://doi.org/10.1016/s0021-9800(69)80044-x), *Packing a rectangle with congruent N-ominoes*


### Board Tiling Enumeration, Linear Recurrences, and Fibonacci Specialization

`PaperLib.Combinatorics.BoardTiling.Counting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/Counting.lean) · 36 public theorems · 1 definitions · 493 lines

Flags: 1 formalization caveat

Enumeration theory for one-dimensional $\Lambda$-board tilings of $[n] = \{1, \dots, n\}$, extending the tiling count by zero to negative integers to obtain a uniform finite-support linear recurrence, endpoint-tile star counts, monotonicity in $n$, and the Fibonacci identity for $\{1, 2\}$-board tilings.

**Main declarations**

- `Finpartition.boardTilingCount`, `Finpartition.boardTilingCount_ofNat`, `Finpartition.boardTilingCount_of_neg`, `Finpartition.boardTilingCount_zero`, `Finpartition.boardTilingCount_eq_card_boardWords`, `Finpartition.boardTilingCount_diff_zero`, `Finpartition.boardTilingCount_mono`: integer-indexed $\Lambda$-board tiling count $a_m^\Lambda$.
- `Finpartition.boardTilingCount_eq_sum_Icc`, `Finpartition.boardTilingCount_eq_sum_filter_Icc`, `Finpartition.hasSum_boardTilingCount_diff_zero`, `Finpartition.tsum_boardTilingCount_diff_zero`, `Finpartition.hasSum_boardTilingCount`, `Finpartition.tsum_boardTilingCount`, `Finpartition.boardTilingCount_finset_eq_sum`: finite-support linear recurrence $a_m^\Lambda = \sum_{\lambda \in \Lambda \setminus \{0\}} a_{m - \lambda}^\Lambda$ for $m \ge 1$.
- `Finpartition.card_filter_singleton_one_mem_parts`, `Finpartition.card_filter_singleton_last_mem_parts`, `Finpartition.one_le_boardTilingCount_of_one_mem`, `Finpartition.boardTilingCount_mono_nat`: endpoint-tile star counts and monotonicity under $1 \in \Lambda$.
- `Finpartition.boardTilingCount_one_two`, `Finpartition.card_boardTilings_one_two`, `Finpartition.boardTilingCount_one_two_pred`, `Finpartition.boardTilingCount_empty_of_pos`, `Finpartition.boardTilingCount_singleton_one`, `Finpartition.not_boardTilingCount_eq_sum_zero_one`, `Finpartition.not_mono_boardTilingCount_singleton_two`: Fibonacci specialization, elementary special cases, and hypothesis-sharpness witnesses.

**Sources**: [Benjamin & Quinn 2003](https://doi.org/10.5948/9781614442080), *Proofs that Really Count*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Lee, Kim & Cho 2003](https://doi.org/10.1016/s0166-218x(03)00331-7), *Some combinatorial identities via Fibonacci numbers*; [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*


### Planar Lattice Domino Tilings and the `2 × n` Strip Correspondence

`PaperLib.Combinatorics.BoardTiling.DominoStrip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/DominoStrip.lean) · 50 public theorems · 11 definitions · 806 lines

Planar lattice dominoes on `ℤ × ℤ` (built on `Combinatorics.Grid.gridGraphZ2`), domino tilings of finite lattice regions represented as `Finpartition R`, horizontal-pair locking on the `2 × n` strip `stripBoard n := ({1, 2} : Finset ℤ) ×ˢ Finset.Icc (1 : ℤ) n`, and the canonical tile-intersection-preserving bijection with `{1, 2}`-board tilings of `Finset.Icc 1 n`.

**Main declarations**

- `Combinatorics.Grid.IsDomino`, `Combinatorics.Grid.isDomino_pair_iff`, `Combinatorics.Grid.IsDomino.card_eq_two`, `Combinatorics.Grid.IsDomino.isPolyomino`: planar lattice dominoes as unit-adjacent pairs in `Combinatorics.Grid.gridGraphZ2`.
- `Combinatorics.Grid.stripBoard`, `Combinatorics.Grid.vertDomino`, `Combinatorics.Grid.horizDomino`, `Combinatorics.Grid.isDomino_subset_stripBoard_iff`: the `2 × n` strip board, vertical and horizontal strip dominoes, and their exact classification.
- `Finpartition.IsDominoTiling`, `Finpartition.dominoTilings`, `Finpartition.IsDominoTiling.even_card_region`: domino tilings of finite lattice regions and the even-cardinality obstruction.
- `Finpartition.horizDomino_one_mem_parts_iff_two`: horizontal-pair locking on `stripBoard n`.
- `Finpartition.dominoStripToBoardTiling`, `Finpartition.boardTilingToDominoStrip`, `Finpartition.dominoStripEquivBoardTiling`, `Finpartition.inter_parts_dominoStripToBoardTiling_nonempty_iff`, `Finpartition.card_dominoTilings_stripBoard_eq_card_boardTilings`, `Finpartition.card_dominoTilings_stripBoard_filter_vertDomino`, `Finpartition.card_dominoTilings_stripBoard_eq_fib`: canonical bijection with `{1, 2}`-board tilings of `[n]`, exact tile-sharing equivalence, and Fibonacci count.

**Sources**: [Benjamin & Quinn 2003](https://doi.org/10.5948/9781614442080), *Proofs that Really Count*; [Golomb 1994](https://doi.org/10.1515/9780691215051), *Polyominoes*; [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*; [Klarner 1969](https://doi.org/10.1016/s0021-9800(69)80044-x), *Packing a rectangle with congruent N-ominoes*


### Planar Integer Rectangle Tilings, Primitive Tile Sets, and Asymptotic Tileability

`PaperLib.Combinatorics.BoardTiling.RectTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/RectTiling.lean) · 55 public theorems · 11 definitions · 1,079 lines

General combinatorial theory of planar integer rectangle tiles on `ℤ × ℤ`, exact rectangle tilings modeled as `Finpartition B`, closure operations (horizontal/vertical gluing, scaling, and coordinate transposition), primitive finite rectangle collections with computable decidability and two-modulus / prime-pair obstructions, and the full equivalence characterizing asymptotic perfect tileability of all sufficiently large rectangles.

**Main declarations**

- `Combinatorics.Grid.RectTile`, `Combinatorics.Grid.RectTile.swap`, `Combinatorics.Grid.rectCells`, `Combinatorics.Grid.RectTile.cellsAt`, `Combinatorics.Grid.rectBoard`: planar integer rectangle tiles with positive width and height, their coordinate transpose, translated lattice footprints, and origin-anchored boards.
- `Finpartition.IsRectTiling`, `Combinatorics.Grid.IsPerfectlyTileableBy`: exact rectangle tilings of finite lattice regions and perfect tileability of `W × H` rectangular boards, with monotonicity, base-tile, horizontal/vertical gluing, scaling, and transpose-symmetry closure properties.
- `Combinatorics.Grid.RectTile.IsPrimitive`, `Combinatorics.Grid.instDecidablePredIsPrimitive`, `Combinatorics.Grid.not_isPrimitive_iff_exists_gt_one_dvd`, `Combinatorics.Grid.not_isPrimitive_iff_exists_prime_dvd`, `Combinatorics.Grid.not_isPrimitive_iff_exists_prime_dvd_le`: primitive finite collections of rectangles, computable decidability via subset partitions, and the exact two-modulus and bounded prime-pair obstruction characterizations.
- `Combinatorics.Grid.dvd_width_or_dvd_height_of_isPerfectlyTileableBy`: periodic signed-weight divisibility obstruction showing that if every tile in `R` has width divisible by `p > 1` or height divisible by `q > 1`, then every perfectly tileable `W × H` satisfies `p ∣ W ∨ q ∣ H`.
- `Combinatorics.Grid.exists_forall_gt_isPerfectlyTileableBy_of_isPrimitive`, `Combinatorics.Grid.isPrimitive_iff_exists_forall_gt_isPerfectlyTileableBy`: complete characterization showing that a finite collection `R` of integer rectangles is primitive iff all sufficiently large `W × H` rectangles are perfectly tileable by `R`.

**Sources**: [Golomb 1994](https://doi.org/10.1515/9780691215051), *Polyominoes*; [Guttmann 2009](https://doi.org/10.1007/978-1-4020-9927-4), *Polygons, Polyominoes and Polycubes*; [de Bruijn 1969](https://doi.org/10.1080/00029890.1969.12000125), *Filling Boxes with Bricks*; [Klarner 1969](https://doi.org/10.1016/s0021-9800(69)80044-x), *Packing a rectangle with congruent N-ominoes*; [Conway & Lagarias 1990](https://doi.org/10.1016/0097-3165(90)90057-4), *Tiling with polyominoes and combinatorial group theory*


### Planar T-Tetromino Placements, Tilings, and Walkup Admissibility

`PaperLib.Combinatorics.BoardTiling.Tetromino` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/Tetromino.lean) · 50 public theorems · 14 definitions · 698 lines

Planar T-tetromino placements on `ℤ × ℤ`, exact T-tetromino tilings modeled as `Finpartition B`, transposition and gluing/scaling closures, and Walkup's 16 residue classes modulo `4` with their `2 × 2`-block majority-minority decomposition.

**Main declarations**

- `Combinatorics.Grid.TetrominoDir`, `Combinatorics.Grid.TetrominoDir.swap`, `Combinatorics.Grid.Tetromino`, `Combinatorics.Grid.Tetromino.cells`, `Combinatorics.Grid.Tetromino.swap`, `Combinatorics.Grid.Tetromino.translate`: orientations and lattice-anchored placements of T-tetrominos, their four-cell footprints, injectivity, coordinate transposition, and lattice translation.
- `Finpartition.IsTetrominoTiling`, `Combinatorics.Grid.IsTileableByTetromino`: exact T-tetromino tilings of finite lattice regions and tileability of rectangular boards, including the `4 × 4` construction, transposition symmetry, gluing, and scaling closures.
- `Combinatorics.Grid.Tetromino.IsWalkupValid`, `Combinatorics.Grid.blockCells`, `Combinatorics.Grid.Tetromino.majorityBlock`, `Combinatorics.Grid.Tetromino.minorityBlock`: the 16 Walkup-admissible residue classes modulo `4`, their translation/transpose invariances, and the `3 + 1` decomposition across adjacent `2 × 2` blocks.

**Sources**: [Golomb 1994](https://doi.org/10.1515/9780691215051), *Polyominoes*; [Guttmann 2009](https://doi.org/10.1007/978-1-4020-9927-4), *Polygons, Polyominoes and Polycubes*; [Walkup 1965](https://doi.org/10.2307/2313337), *Covering a Rectangle with T-Tetrominoes*; [Conway & Lagarias 1990](https://doi.org/10.1016/0097-3165(90)90057-4), *Tiling with polyominoes and combinatorial group theory*


### Korn--Pak Chain Graphs, Shaded-Arrow Progressions, and the HV Theorem

`PaperLib.Combinatorics.BoardTiling.TetrominoChainGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/TetrominoChainGraph.lean) · 79 public theorems · 28 definitions · 1,202 lines

Directed `2 × 2`-block chain graph of Walkup-admissible T-tetromino tilings, the tile--edge bijection, Korn--Pak modulo-`4` step congruence and shaded-arrow AP equivalence, the forward and backward HV theorem on `2m × 2n` boards (`Even m`, `Even n`), and decidable grid/AP checkers.

**Public declarations** (extracted from source; the module docstring lists none)

`BlockDir`, `delta`, `delta_def`, `delta_e`, `delta_w`, `delta_s`, `delta_n`, `delta_injective`, `delta_ne_zero`, `opp`, `opp_def`, `opp_e`, `opp_w`, `opp_s`, `opp_n`, `opp_opp`, `opp_involutive`, `delta_opp`, `swap`, `swap_def`, `swap_e`, `swap_w`, `swap_s`, `swap_n`, `swap_swap`, `swap_involutive`, `delta_swap`, `GraySide`, `isGrayAntiblock`, `isGrayAntiblock_def`, `isGrayAntiblock_eq_true_iff`, `isGrayAntiblock_eq_false_iff`, `BlockDir.graySide`, `BlockDir.graySide_def`, `BlockDir.graySide_e`, `BlockDir.graySide_w`, `BlockDir.graySide_s`, `BlockDir.graySide_n`, `tetrominoOfBlockEdge`, `tetrominoOfBlockEdge_def` …

**Sources**: [Golomb 1994](https://doi.org/10.1515/9780691215051), *Polyominoes*; [Guttmann 2009](https://doi.org/10.1007/978-1-4020-9927-4), *Polygons, Polyominoes and Polycubes*; [Walkup 1965](https://doi.org/10.2307/2313337), *Covering a Rectangle with T-Tetrominoes*; [Pak 2000](https://doi.org/10.1090/s0002-9947-00-02666-0), *Ribbon tile invariants*; [Conway & Lagarias 1990](https://doi.org/10.1016/0097-3165(90)90057-4), *Tiling with polyominoes and combinatorial group theory*


### Walkup's Diagonal Classification and Rectangle Tileability Theorem

`PaperLib.Combinatorics.BoardTiling.TetrominoWalkup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/BoardTiling/TetrominoWalkup.lean) · 4 public theorems · 5 definitions · 1,440 lines

Diagonal induction proving that every placed T-tetromino in an exact T-tetromino tiling of a `rectBoard W H` is Walkup-admissible (`Finpartition.IsTetrominoTiling.walkupValid`), together with Walkup's theorem characterizing T-tetromino-tileable rectangular boards (`Combinatorics.Grid.isTileableByTetromino_rectBoard_iff`) and positive/negative board witnesses.

**Main declarations**

- `Finpartition.IsTetrominoTiling.walkupValid`: every tile in an exact T-tetromino tiling of `rectBoard W H` satisfies `Tetromino.IsWalkupValid`.
- `Combinatorics.Grid.isTileableByTetromino_rectBoard_iff`: `IsTileableByTetromino (rectBoard W H) ↔ W = 0 ∨ H = 0 ∨ (4 ∣ W ∧ 4 ∣ H)`.
- `Combinatorics.Grid.isTileableByTetromino_rectBoard_eight_twelve`, `Combinatorics.Grid.not_isTileableByTetromino_rectBoard_six_six`: concrete positive (`8 × 12`) and negative (`6 × 6`) rectangular board witnesses.

**Sources**: [Golomb 1994](https://doi.org/10.1515/9780691215051), *Polyominoes*; [Guttmann 2009](https://doi.org/10.1007/978-1-4020-9927-4), *Polygons, Polyominoes and Polycubes*; [Walkup 1965](https://doi.org/10.2307/2313337), *Covering a Rectangle with T-Tetrominoes*; [Conway & Lagarias 1990](https://doi.org/10.1016/0097-3165(90)90057-4), *Tiling with polyominoes and combinatorial group theory*


