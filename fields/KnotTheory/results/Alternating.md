# Alternating

Area `PaperLib.KnotTheory.Alternating` of DeepMind's PaperLib: 8 modules, 351 public theorems, 107 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KauffmanMurasugiThistleth/CheckerboardStateGraph` | 40 | Checkerboard State Graph and Spanning-Tree Orbit Decomposition |
| `KauffmanMurasugiThistleth/PlanarCheckerboard` | 56 | Planar Checkerboard Coloring, State-Flip Parity, and Prime Crossing Cuts |
| `KauffmanMurasugiThistleth/TaitAlternatingCrossing` | 17 | Kauffman–Murasugi–Thistlethwaite Reduced Alternating Crossing Theorem |
| `TaitGraphSpanningTreeDet/CheckerboardTaitGraph` | 79 | Checkerboard Tait Multigraphs, Signed Incidence Orthogonality, and Planar Duality |
| `TaitGraphSpanningTreeDet/MultigraphMatrixTree` | 42 | Multigraph Spanning Trees, Deletion--Contraction, and Kirchhoff's Matrix--Tree Theorem |
| `TaitGraphSpanningTreeDet/ReducedAlexanderDet` | 54 | Planar Winding Numbers, Reduced Alexander Determinants, and Fox Determinants |
| `TaitGraphSpanningTreeDet/TaitFlypeSwitch` | 33 | Whitney `2`-Switch Invariance and Alternating Tait-Graph Computations |
| `TaitGraphSpanningTreeDet/TaitSpanningTree` | 30 | Alternating Tait Multigraphs, Planar Spanning-Tree Duality, and Knot Determinants |

### Checkerboard State Graph and Spanning-Tree Orbit Decomposition

`PaperLib.KnotTheory.Alternating.KauffmanMurasugiThistleth.CheckerboardStateGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alternating/KauffmanMurasugiThistleth/CheckerboardStateGraph.lean) · 40 public theorems · 13 definitions · 1,353 lines

This module formalizes Kauffman's checkerboard state-graph decomposition on planar link diagrams (`TauCeti.PDCode`), following Lickorish (*An Introduction to Knot Theory*, Ch. 5), using standard Lean axioms:

1. **Alternating-color half-edge restriction (`HalfPlus`, `restrictHalfPlus`)**: whenever a Boolean half-edge coloring `P : Fin (4 * n) → Bool` flips across both `D.edgePair` and `D.crossingRotation`, `D.statePerm s` preserves `P` and `D.stateLoopCount s` equals the orbit count of `restrictHalfPlus (D.statePerm s)` on `HalfPlus P`.
2. **State-transition factorization (`checkerboardFaceStep`, `checkerboardCrossingSwap`, `checkerboardMultiSwap`)**: for any planar checkerboard coloring `col`, the all-`A` and all-`B` state permutations on `HalfPlus (fun h ↦ col (D.face h))` factor as `τ_{E₁} * f₊` and `τ_{E₂} * f₊`, where `E₁ = aTypeCrossings D col` and `E₂ = bTypeCrossings D col` partition `Fin n`.
3. **Spanning-graph orbit inequalities**: `orbitCount (checkerboardMultiSwap D hcol U * checkerboardFaceStep D hcol) + orbitCount f₊ ≤` `#U + 2 * cc(U)`, with strict component drop `cc(U) < orbitCount f₊` for reduced diagrams and nonempty `U`, and nonemptiness of both `E₁` and `E₂` for non-alternating diagrams.

**Main declarations**

- `KnotTheory.ZeckendorfTaitFox.HalfPlus`, `KnotTheory.ZeckendorfTaitFox.restrictHalfPlus`, `KnotTheory.ZeckendorfTaitFox.toHalfPlus`, `KnotTheory.ZeckendorfTaitFox.stateLoopCount_eq_orbitCount_restrict`.
- `KnotTheory.ZeckendorfTaitFox.checkerboardFaceStep`, `KnotTheory.ZeckendorfTaitFox.checkerboardCrossingSwap`, `KnotTheory.ZeckendorfTaitFox.checkerboardMultiSwap`, `KnotTheory.ZeckendorfTaitFox.aTypeCrossings`, `KnotTheory.ZeckendorfTaitFox.bTypeCrossings`, `KnotTheory.ZeckendorfTaitFox.statePerm_restrict_const_eq`.
- `KnotTheory.ZeckendorfTaitFox.checkerboardSpanSubgroup`, `KnotTheory.ZeckendorfTaitFox.checkerboardSpanComponentCount`, `KnotTheory.ZeckendorfTaitFox.orbitCount_checkerboardMultiSwap_mul_le`, `KnotTheory.ZeckendorfTaitFox.checkerboardSpanComponentCount_lt_of_isReduced`, `KnotTheory.ZeckendorfTaitFox.aType_bType_nonempty_of_not_isAlternating`.
- `KnotTheory.ZeckendorfTaitFox.bipartiteSpanAdj`, `KnotTheory.ZeckendorfTaitFox.exists_cutEdge_bipartiteSpanAdj`, `KnotTheory.ZeckendorfTaitFox.sameCycle_twoInvariantSwap`.

**Literature-linked results**

- *theorem, broader than source* — State-circle counting behind the dual state lemma (the all-A and all-B states of a connected n-crossing diagram have at most n + 2 circles in total); Lean bounds the circle count after switching any set U of crossings. (2 declarations; Lickorish 1997)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*


### Planar Checkerboard Coloring, State-Flip Parity, and Prime Crossing Cuts

`PaperLib.KnotTheory.Alternating.KauffmanMurasugiThistleth.PlanarCheckerboard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alternating/KauffmanMurasugiThistleth/PlanarCheckerboard.lean) · 56 public theorems · 13 definitions · 1,344 lines

This module establishes the checkerboard coloring and crossing-cut foundations for planar link diagrams (`TauCeti.PDCode` and `TauCeti.OrientedPDCode`), using standard Lean axioms:

1. **Half-edge crossing incidence**: `crossingOfHalfEdge` extracts the crossing index incident to any half-edge, together with its equivariance under crossing rotation, mirror, relabeling, and crossing-slot rotation.
2. **Planar checkerboard coloring (`exists_checkerboardColoring`)**: via `ZMod 2` cellular cohomology of the medial `PDCode` complex (`coboundary0Z2` and `incidenceMatZ2`), every planar diagram admits a proper Boolean `2`-coloring of its faces across every arc.
3. **State-flip parity and spread divisibility**: toggling a single crossing in a planar diagram satisfies `#(circlesAt s c) + #(circlesAt t c) = 3` and shifts `stateLoopCount` by `±1` (`planar_stateLoopCount_flip_parity`), yielding `4 ∣ D.kauffmanSpread` and `2 ∣ E.jonesSpread`.
4. **Crossing cuts and prime diagrams**: `crossingCutSize D S` counts arcs crossing a partition `(S, univ \ S)` of crossings (always even), and `IsPrimeDiagram D` formalizes reduced connected diagrams of positive crossing number admitting no nontrivial `2`-arc cut (`4 ≤ crossingCutSize`).
5. **Crossing rotations, field invariance, and mirror connected sums**: fourfold periodicity of `D.crossingRotation`, cycle preservation under disjoint swaps, invariance of planarity and primality under over-strand changes, and `mirrorConnectedSum` (`D # D.mirror`) equivariance.

**Main declarations**

- `KnotTheory.ZeckendorfTaitFox.crossingOfHalfEdge`, `KnotTheory.ZeckendorfTaitFox.exists_checkerboardColoring`, `KnotTheory.ZeckendorfTaitFox.exists_checkerboardColoring_const_parity_of_isAlternating`.
- `KnotTheory.ZeckendorfTaitFox.planar_stateLoopCount_flip_parity`, `KnotTheory.ZeckendorfTaitFox.four_dvd_kauffmanSpread_of_isPlanar`, `KnotTheory.ZeckendorfTaitFox.even_jonesSpread_of_isPlanar`.
- `KnotTheory.ZeckendorfTaitFox.crossingCutSize`, `KnotTheory.ZeckendorfTaitFox.even_crossingCutSize`, `KnotTheory.ZeckendorfTaitFox.IsPrimeDiagram`.
- `KnotTheory.ZeckendorfTaitFox.isPlanar_and_isPrimeDiagram_of_fields_eq`, `KnotTheory.ZeckendorfTaitFox.mirrorDisjointUnion`, `KnotTheory.ZeckendorfTaitFox.mirrorConnectedSum`, `KnotTheory.ZeckendorfTaitFox.mirrorConnectedSum_swap_hyps`.

**Literature-linked results**

- *theorem, close match* — Changing the smoothing of one crossing of a planar diagram changes the number of state circles by exactly one. (1 declaration; Kauffman 1987)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*


### Kauffman–Murasugi–Thistlethwaite Reduced Alternating Crossing Theorem

`PaperLib.KnotTheory.Alternating.KauffmanMurasugiThistleth.TaitAlternatingCrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alternating/KauffmanMurasugiThistleth/TaitAlternatingCrossing.lean) · 17 public theorems · 2 definitions · 1,367 lines

This module completes Kauffman's state-sum proof of the Kauffman–Murasugi–Thistlethwaite (First Tait) crossing-number theorem for planar link diagrams (`TauCeti.PDCode` and `TauCeti.OrientedPDCode`), following Lickorish (*An Introduction to Knot Theory*, Ch. 5, Theorems 5.7–5.10), using standard Lean axioms:

1. **Kauffman–Murasugi upper bound & reduced alternating equality**: every connected diagram satisfies `D.kauffmanSpread ≤ 4 * n` (`kauffmanMurasugi_bracketSpan_le_fourCross`) and `E.jonesSpread ≤ 2 * n`, with equality for connected reduced planar alternating diagrams (`reducedAlternating_bracketSpan_eq_fourCross`, `reducedAlternating_jonesSpread_eq_twoCross`).
2. **Prime non-alternating strict bound**: any connected planar prime non-alternating diagram satisfies `D.allALoopCount + D.allBLoopCount ≤ n`, hence `D.kauffmanSpread ≤ 4 * (n - 1)` (`kauffmanSpread_le_four_mul_pred_of_isPrime_not_isAlternating`) and `E.jonesSpread ≤ 2 * (n - 1)`, proved via `CheckerboardStateGraph`, bipartite tree cut-edge obstruction, and `2`-arc cut surgery via `PDCode.reconnect`.
3. **First Tait crossing-number theorem & sharpness witnesses**: reduced planar alternating diagrams minimize crossing number under Reidemeister equivalence and have strictly fewer crossings than any equivalent planar prime non-alternating diagram (`taitFirstConjecture_minCrossing_alternating`), witnessed on the trefoil, a `3`-crossing prime non-alternating diagram, a `6`-crossing non-prime adequate connected sum attaining `kauffmanSpread = 24`, `PDCode.kink`, and `toroidalGridLink`.

**Main declarations**

- `KnotTheory.ZeckendorfTaitFox.kauffmanMurasugi_bracketSpan_le_fourCross`, `KnotTheory.ZeckendorfTaitFox.jonesSpread_le_twoCross`, `KnotTheory.ZeckendorfTaitFox.reducedAlternating_bracketSpan_eq_fourCross`, `KnotTheory.ZeckendorfTaitFox.reducedAlternating_jonesSpread_eq_twoCross`.
- `KnotTheory.ZeckendorfTaitFox.allALoopCount_add_allBLoopCount_le_of_isPrime_not_isAlternating`, `KnotTheory.ZeckendorfTaitFox.kauffmanSpread_le_four_mul_pred_of_isPrime_not_isAlternating`, `KnotTheory.ZeckendorfTaitFox.jonesSpread_le_two_mul_pred_of_isPrime_not_isAlternating`.
- `KnotTheory.ZeckendorfTaitFox.taitFirstConjecture_minCrossing_alternating`, `KnotTheory.ZeckendorfTaitFox.taitFirstConjecture_minCrossing_of_componentCount_le_one`.
- `KnotTheory.ZeckendorfTaitFox.isPrimeDiagram_rightHandedTrefoilPDCode`, `KnotTheory.ZeckendorfTaitFox.trefoil_tait_witness`, `KnotTheory.ZeckendorfTaitFox.nonAltTrefoilPDCode`, `KnotTheory.ZeckendorfTaitFox.nonAltTrefoil_primeNonAlt_witness`, `KnotTheory.ZeckendorfTaitFox.trefoilConnectedSumNonAlt`, `KnotTheory.ZeckendorfTaitFox.trefoilConnectedSumNonAlt_witness`, `KnotTheory.ZeckendorfTaitFox.kink_nonReduced_witness`, `KnotTheory.ZeckendorfTaitFox.toroidalGridLink_nonPlanar_witness`.

**Literature-linked results**

- *theorem, close match* — The span of the bracket polynomial of a connected n-crossing diagram is at most 4n, with equality for reduced alternating diagrams. (2 declarations; Kauffman 1987)
- *theorem, close match* — The span of the Jones polynomial is at most the crossing number, with equality for reduced alternating diagrams and strict inequality for prime non-alternating ones; hence a reduced alternating diagram has minimal crossing number (Tait's first conjecture). (4 declarations; Murasugi 1987)
- *theorem, close match* — Independent proof, via the spanning-tree expansion, that the Jones span equals the crossing number exactly for reduced alternating diagrams and is smaller for prime non-alternating ones. (3 declarations; Thistlethwaite 1987)
- *theorem, close match* — Textbook statement and proof of the Kauffman–Murasugi–Thistlethwaite theorem on the bracket span and crossing number of alternating diagrams. (4 declarations; Lickorish 1997)

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*; [Murasugi 1987](https://doi.org/10.1016/0040-9383(87)90058-9), *Jones polynomials and classical conjectures in knot theory*; [Thistlethwaite 1987](https://doi.org/10.1016/0040-9383(87)90003-6), *A spanning tree expansion of the Jones polynomial*


### Checkerboard Tait Multigraphs, Signed Incidence Orthogonality, and Planar Duality

`PaperLib.KnotTheory.Alternating.TaitGraphSpanningTreeDet.CheckerboardTaitGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alternating/TaitGraphSpanningTreeDet/CheckerboardTaitGraph.lean) · 79 public theorems · 27 definitions · 1,356 lines

For an alternating planar diagram code `D : TauCeti.PDCode n`, this module constructs the checkerboard face coloring (`faceIsOver`, `BlackFace`, `WhiteFace`), the black and white checkerboard Tait multigraphs (`blackTaitMultigraph`, `whiteTaitMultigraph`) and their symmetries and connectedness, signed incidence matrices (`blackTaitIncidence`, `whiteTaitIncidence`), incidence orthogonality (`blackTaitIncidence_transpose_mul_whiteTaitIncidence`), planar spanning-tree duality (`mem_spanningTreeSets_blackTaitMultigraph_iff_compl_white`, `spanningTreeCount_blackTaitMultigraph_eq_white`), and bridge--loop duality (`isBridge_blackTaitMultigraph_iff_isLoop_white`, `isBridge_whiteTaitMultigraph_iff_isLoop_black`), all under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`mirrorFaceEquiv`, `mirrorFaceEquiv_face`, `mirrorFaceEquiv_symm_face`, `faceIsOver`, `faceIsOver_def`, `faceIsOver_face`, `faceIsOver_crossing`, `faceIsOver_face_edgePair`, `faceIsOver_mirror`, `faceIsOver_relabel`, `faceIsOver_rotateCrossing`, `BlackFace`, `blackFace_def`, `WhiteFace`, `whiteFace_def`, `blackCrossingFaces`, `blackCrossingFaces_def`, `whiteCrossingFaces`, `whiteCrossingFaces_def`, `isNugatoryCrossing_iff_isDiag_crossingFaces`, `mirrorBlackToWhiteEquiv`, `mirrorBlackToWhiteEquiv_apply`, `mirrorBlackToWhiteEquiv_symm_apply`, `mirrorWhiteToBlackEquiv`, `mirrorWhiteToBlackEquiv_apply`, `mirrorWhiteToBlackEquiv_symm_apply`, `mirrorBlackToWhiteEquiv_blackCrossingFaces`, `mirrorWhiteToBlackEquiv_whiteCrossingFaces`, `relabelBlackFaceEquiv`, `relabelBlackFaceEquiv_apply`, `relabelBlackFaceEquiv_symm_apply`, `relabelWhiteFaceEquiv`, `relabelWhiteFaceEquiv_apply`, `relabelWhiteFaceEquiv_symm_apply`, `relabelBlackFaceEquiv_blackCrossingFaces`, `relabelWhiteFaceEquiv_whiteCrossingFaces`, `rotateCrossingBlackFaceEquiv`, `rotateCrossingBlackFaceEquiv_apply`, `rotateCrossingBlackFaceEquiv_symm_apply`, `rotateCrossingWhiteFaceEquiv` …

**Literature-linked results**

- *theorem, close match* — Cuts are orthogonal to cycles, and for a plane graph the cycles are the cuts of the dual; here for the two Tait graphs of an alternating diagram. (1 declaration; Godsil & Royle 2001)
- *theorem, narrower than source* — Duality for plane graphs: the complements of the spanning trees are the spanning trees of the dual, and bridges are dual to loops; Lean proves this for the pair of Tait graphs. (4 declarations; Godsil & Royle 2001)

**Sources**: [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Thistlethwaite 1987](https://doi.org/10.1016/0040-9383(87)90003-6), *A spanning tree expansion of the Jones polynomial*


### Multigraph Spanning Trees, Deletion--Contraction, and Kirchhoff's Matrix--Tree Theorem

`PaperLib.KnotTheory.Alternating.TaitGraphSpanningTreeDet.MultigraphMatrixTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alternating/TaitGraphSpanningTreeDet/MultigraphMatrixTree.lean) · 42 public theorems · 12 definitions · 1,431 lines

Self-contained multigraph spanning-tree, single-edge contraction, deletion--contraction, Kirchhoff matrix--tree theorem, and non-loop non-bridge lower bound on Mathlib's `Graph α β` under standard Lean axioms. Corresponds to `MultigraphMatrixTree.tex` (`def:mmt_basic`, `prop:mmt_basic`, `thm:mmt_dc`, `thm:mmt_kirchhoff`, `thm:mmt_lower_bound`). Note: upstream `ElectricalNetwork.SpanningTrees` and `MatrixTree.Multigraph` both transitively import `Combinatorics.Graph.Degree`, which fails to compile on `v4.36.0`, so this add-only module stays self-contained.

**Public declarations** (extracted from source; the module docstring lists none)

`mkGraphOfSym2`, `mkGraphOfSym2_vertexSet`, `mkGraphOfSym2_edgeSet`, `mkGraphOfSym2_isLink_iff`, `mkGraphIsoOfSym2`, `mkGraphIsoOfSym2_vertexEquiv_apply`, `mkGraphIsoOfSym2_edgeEquiv_apply`, `IsLoop`, `isLoop_def`, `isLoop_iff`, `spanningTreeSets`, `spanningTreeSets_def`, `mem_spanningTreeSets_iff`, `mem_spanningTreeSets_iff_connected_and_ncard`, `not_mem_spanningTreeSets_infinite_loops`, `spanningTreeCount`, `spanningTreeCount_def`, `finite_spanningTreeSets`, `spanningTreeSets_eq_empty_of_not_connected`, `isBridge_iff_not_connected_deleteEdges`, `spanningTreeCount_pos_of_connected`, `spanningTreeCount_eq_of_iso`, `contractSingleSetoid`, `contractSingleSetoid_r_iff`, `contractProj`, `contractProj_def`, `contractProj_surjective`, `contractProj_eq_iff`, `contractSingle`, `contractSingle_vertexSet`, `contractSingle_edgeSet`, `contractSingle_isLink_iff`, `contractSingle_connected_iff`, `ncard_vertexSet_contractSingle`, `spanningTreeSets_deleteEdges_singleton`, `mem_spanningTreeSets_contractSingle_iff`, `spanningTreeCount_contractSingle`, `spanningTreeCount_eq_delete_add_contract`, `isBridge_iff_forall_mem_spanningTreeSets`, `notMem_of_isLoopAt_of_mem_spanningTreeSets` …

**Literature-linked results**

- *theorem, close match* — Kirchhoff's matrix-tree theorem: the determinant of a reduced Laplacian counts the spanning trees; Lean also proves the edge-weighted form for multigraphs. (2 declarations; Godsil & Royle 2001)
- *theorem, close match* — Deletion–contraction for the number of spanning trees: τ(G) = τ(G − e) + τ(G / e) for an edge e that is not a loop. (1 declaration; Godsil & Royle 2001)

**Sources**: [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Planar Winding Numbers, Reduced Alexander Determinants, and Fox Determinants

`PaperLib.KnotTheory.Alternating.TaitGraphSpanningTreeDet.ReducedAlexanderDet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alternating/TaitGraphSpanningTreeDet/ReducedAlexanderDet.lean) · 54 public theorems · 17 definitions · 1,384 lines

Flags: 1 formalization caveat

For a connected planar oriented link diagram `D : TauCeti.OrientedPDCode n` with `1 ≤ n`, contracting a spanning tree yields Alexander--Conway region winding numbers jumping by `±1` across every arc, inducing a Laurent-monomial linear dependence among the `2 * n` Alexander relations on `PDEdge D`. Deleting a base edge `e₀` and one under-crossing relation `v₀` gives the `(2 * n - 1) × (2 * n - 1)` matrix `reducedAlexanderMatrix D e₀ v₀` whose determinant generates `D.elementaryIdeal 1`, evaluates to `±1` at `1` on knots, and specializes at `-1` (up to sign) to `foxDeterminant D.toPDCode`.

**Public declarations** (extracted from source; the module docstring lists none)

`isPretransitive_closure_of_crossingComponentCount_eq_one`, `exists_orientedPDCode`, `exists_planarWinding`, `PDEdge`, `pdEdge`, `pdEdge_def`, `pdEdge_edgePair`, `pdEdge_eq_edge_iff`, `pdEdge_surjective`, `card_pdEdge`, `card_subtype_pdEdge_ne`, `reducedRowEquiv`, `reducedRowEquiv_def`, `reducedEdgeEquiv`, `reducedEdgeEquiv_def`, `foxOverVec`, `foxOverVec_def`, `foxCrossingVec`, `foxCrossingVec_def`, `foxColoringMatrix`, `foxColoringMatrix_def`, `foxDeterminant`, `foxDeterminant_def`, `isUnit_iff_exists_zpow`, `normalizeAlexanderLaurent`, `normalizeAlexanderLaurent_def`, `normalizeAlexanderLaurent_zero`, `normalizeAlexanderLaurent_one`, `normalizeAlexanderLaurent_unit_mul`, `evalOne_normalizeAlexanderLaurent`, `natAbs_evalNegOne_normalizeAlexanderLaurent`, `span_singleton_normalizeAlexanderLaurent`, `normalizeAlexanderLaurent_idem`, `normalizeAlexanderLaurent_eq_of_span_singleton_eq`, `underIncomingSlot`, `underIncomingSlot_def`, `isOver_underIncomingSlot`, `orientation_underIncomingSlot`, `underIncomingSlot_eq_iff`, `isOver_underIncomingSlot_add_one` …

**Literature-linked results**

- *theorem, close match* — Alexander's indexing of the regions of an oriented diagram: the indices of the two regions along an arc differ by one. (1 declaration; Alexander 1928)
- *theorem, close match* — Δ(1) = ±1 for a knot. (1 declaration; Crowell & Fox 1977)
- *theorem, close match* — The determinant of a link equals |Δ(−1)|. (2 declarations; Lickorish 1997)

**Sources**: [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Alexander 1928](https://doi.org/10.1090/s0002-9947-1928-1501429-1), *Topological invariants of knots and links*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Whitney `2`-Switch Invariance and Alternating Tait-Graph Computations

`PaperLib.KnotTheory.Alternating.TaitGraphSpanningTreeDet.TaitFlypeSwitch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alternating/TaitGraphSpanningTreeDet/TaitFlypeSwitch.lean) · 33 public theorems · 10 definitions · 1,187 lines

Building on `TaitSpanningTree`, this module develops the graph-theoretic Whitney `2`-switch construction (`IsTwoSeparation`, `IsTwoSeparation.IsNontrivial`, `whitneyTwoSwitch`) and proves that Whitney `2`-switches preserve the spanning-tree set `spanningTreeSets`, spanning-tree count `spanningTreeCount`, and (for connected planar alternating diagrams with `1 ≤ n`) the Fox determinant `foxDeterminant` under nontrivial Tait-graph Whitney `2`-switches (`IsTaitGraphWhitneyTwoSwitch`), all under standard Lean axioms. It also computes the checkerboard Tait spanning-tree counts, Fox determinants, Alexander polynomials, and loop/bridge properties on `rightHandedTrefoilPDCode`, `figureEightDiagram`, and `PDCode.kink`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTwoSeparation`, `IsTwoSeparation.IsNontrivial`, `IsTwoSeparation.isNontrivial_iff`, `whitneyTwoSwitch`, `whitneyTwoSwitch_vertexSet`, `whitneyTwoSwitch_edgeSet`, `whitneyTwoSwitch_isLink_iff`, `IsTwoSeparation.switch`, `IsTwoSeparation.switch_isNontrivial`, `whitneyTwoSwitch_involutive`, `whitneyTwoSwitch_spanningTreeSets_eq`, `whitneyTwoSwitch_spanningTreeCount_eq`, `IsTaitGraphWhitneyTwoSwitch`, `isTaitGraphWhitneyTwoSwitch_def`, `IsTaitGraphWhitneyTwoSwitch.symm`, `IsTaitGraphWhitneyTwoSwitch.spanningTreeCount_eq`, `IsTaitGraphWhitneyTwoSwitch.foxDeterminant_eq`, `spanningTreeCount_blackTaitMultigraph_rightHandedTrefoilPDCode`, `spanningTreeCount_whiteTaitMultigraph_rightHandedTrefoilPDCode`, `natAbs_evalNegOne_normalizedAlexanderPoly_rightHandedTrefoilPDCode`, `not_isLoop_blackTaitMultigraph_rightHandedTrefoilPDCode`, `not_isBridge_blackTaitMultigraph_rightHandedTrefoilPDCode`, `figureEightDiagram`, `figureEightDiagram_def`, `figureEightDiagram_crossing`, `figureEightDiagram_overPair`, `componentCount_figureEightDiagram`, `isAlternating_figureEightDiagram`, `isReduced_figureEightDiagram`, `isConnected_figureEightDiagram`, `isPlanar_figureEightDiagram`, `normalizedAlexanderPoly_figureEightDiagram`, `spanningTreeCount_blackTaitMultigraph_figureEightDiagram`, `spanningTreeCount_whiteTaitMultigraph_figureEightDiagram`, `foxDeterminant_figureEightDiagram`, `not_isLoop_blackTaitMultigraph_figureEightDiagram`, `not_isBridge_blackTaitMultigraph_figureEightDiagram`, `spanningTreeCount_blackTaitMultigraph_kink`, `isLoop_blackTaitMultigraph_kink`

**Literature-linked results**

- *theorem, narrower than source* — 2-isomorphic graphs have the same circuits, hence the same spanning trees; Lean proves this for a single 2-switch. (2 declarations; Whitney 1933)

**Sources**: [Menasco & Thistlethwaite 1993](https://doi.org/10.2307/2946636), *The classification of alternating links*; [Whitney 1933](https://doi.org/10.2307/2371127), *2-Isomorphic graphs*


### Alternating Tait Multigraphs, Planar Spanning-Tree Duality, and Knot Determinants

`PaperLib.KnotTheory.Alternating.TaitGraphSpanningTreeDet.TaitSpanningTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Alternating/TaitGraphSpanningTreeDet/TaitSpanningTree.lean) · 30 public theorems · 13 definitions · 1,098 lines

Building on `MultigraphMatrixTree`, `CheckerboardTaitGraph`, and `ReducedAlexanderDet`, this module proves the main structural theorems linking reduced alternating knot diagrams, their checkerboard Tait multigraphs `G_B(D)` and `G_W(D)`, and the Fox/Alexander knot determinant, all under standard Lean axioms:

1. **Reduced alternating characterization** (`isReducedAlternating_noIsthmusNoLoop_iff`, `isReducedAlternating_noIsthmusNoLoop_white_iff`): an alternating connected planar diagram is reduced iff every edge of `G_B(D)` (or `G_W(D)`) is neither a self-loop nor a bridge.
2. **Kirchhoff matrix--tree identity for knot determinants** (`spanningTreeCount_blackTaitMultigraph_eq_foxDeterminant`, `taitCheckerboardGraph_spanningTree_knotDet`): `τ(G_B(D)) = τ(G_W(D)) = foxDeterminant D`, and `τ(G_B(O.toPDCode)) = |laurentEval (-1) (normalizedAlexanderPoly O)|` on single-component knots.
3. **Crossing-number lower bound** (`crossingCount_le_spanningTreeCount_of_reducedAlternating`, `crossingCount_le_foxDeterminant_of_reducedAlternating`): `n ≤ τ(G_B(D)) = foxDeterminant D`.
4. **`4`-regular crossing multigraph** (`PDEdge`, `overHalf`, `underHalf`, `crossGraph`, `connected_crossGraph`, `connected_crossGraph_deleteEdges`).

**Public declarations** (extracted from source; the module docstring lists none)

`isReducedAlternating_noIsthmusNoLoop_iff`, `isReducedAlternating_noIsthmusNoLoop_white_iff`, `overHalf`, `pdEdge_overHalf`, `halfEdgeIsOver_overHalf`, `underHalf`, `underHalf_def`, `pdEdge_underHalf`, `halfEdgeIsOver_underHalf`, `overHalf_eq_of`, `underHalf_eq_of`, `halfCrossing`, `halfCrossing_def`, `halfCrossing_crossing`, `halfCrossing_crossingRotation`, `overCrossing`, `overCrossing_def`, `overCrossing_pdEdge_crossing_of_isOver`, `underCrossing`, `underCrossing_def`, `underCrossing_pdEdge_crossing_of_not_isOver`, `blackOfEdge`, `blackOfEdge_val`, `whiteOfEdge`, `whiteOfEdge_val`, `blackOfEdge_crossing`, `whiteOfEdge_crossing`, `crossGraph`, `crossGraph_def`, `crossGraph_vertexSet`, `crossGraph_edgeSet`, `crossGraph_isLink_iff`, `connected_crossGraph`, `connected_crossGraph_deleteEdges`, `spanningTreeCount_blackTaitMultigraph_eq_foxDeterminant`, `taitCheckerboardGraph_spanningTree_knotDet`, `crossingCount_le_spanningTreeCount_of_reducedAlternating`, `crossingCount_le_foxDeterminant_of_reducedAlternating`

**Literature-linked results**

- *theorem, close match* — For an alternating diagram the Alexander matrix is a graph Laplacian of the checkerboard graph, so by the matrix-tree theorem the determinant of the link is the number of its spanning trees. (2 declarations; Crowell 1959)
- *theorem, close match* — Bankwitz's theorem: the determinant of a reduced alternating diagram is at least its number of crossings. (2 declarations; Bankwitz 1930)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Crowell 1959](https://doi.org/10.2307/1970181), *Genus of alternating link types*; [Bankwitz 1930](https://doi.org/10.1007/bf01455692), *Über die Torsionszahlen der alternierenden Knoten*


