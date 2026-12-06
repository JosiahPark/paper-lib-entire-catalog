# Diagram

Area `PaperLib.KnotTheory.Diagram` of DeepMind's PaperLib: 3 modules, 235 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DowkerThistlethwaiteSign/DowkerThistlethwaiteCodes` | 109 | Signed Dowker–Thistlethwaite Codes, Alternating Sign Reconstruction, and Read–Rosenstiehl Criteria |
| `GridTransposeGaussPDInterop/GridDiagramTransposePDGaussTraversalBridge` | 44 | Toroidal Grid-Diagram Transpose Moves and Oriented PD-to-Gauss Traversal Bridge |
| `PDGaussGridInterop/DiagramCodeBridge` | 82 | Planar-Diagram, Gauss-Code, and Grid-Diagram Interoperability Bridge |

### Signed Dowker–Thistlethwaite Codes, Alternating Sign Reconstruction, and Read–Rosenstiehl Criteria

`PaperLib.KnotTheory.Diagram.DowkerThistlethwaiteSign.DowkerThistlethwaiteCodes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Diagram/DowkerThistlethwaiteSign/DowkerThistlethwaiteCodes.lean) · 109 public theorems · 27 definitions · 1,372 lines

This module develops the signed Dowker–Thistlethwaite code carrier `SignedDowkerCode n`, its bridges to `TauCeti.BasedOrientedGaussCode`, structural operations (`mirror`, `connectedSum`, `basepointShift`, `reverse`), alternating sign reconstruction, and the Read–Rosenstiehl bipartite and `ZMod 2` interlacing realizability criteria under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.BKLDowkerPolyak.SignedDowkerCode`: signed Dowker–Thistlethwaite code with `perm : Equiv.Perm (Fin n)` and `sign : Fin n → ℤˣ`, plus `signedEvenValue`, `ofEvenGaussCode`, `toGaussCode`, `mirror`, `connectedSum`, `basepointShift`, and `reverse`.
- `PaperLib.KnotTheory.BKLDowkerPolyak.SignedDowkerCode.ChordsInterlace`, `PaperLib.KnotTheory.BKLDowkerPolyak.SignedDowkerCode.interlaceGraph`, `PaperLib.KnotTheory.BKLDowkerPolyak.evenCommonEdgeGraph`, and `PaperLib.KnotTheory.BKLDowkerPolyak.RosenstiehlCriterion`.

**Main results**

- `PaperLib.KnotTheory.BKLDowkerPolyak.dowkerSequence_oddEvenParity_invariance`: parity characterization of even Gauss codes, invariance under basepoint rotation, reversal, mirroring, and relabeling, and connected-sum parity/symmetry compatibility.
- `PaperLib.KnotTheory.BKLDowkerPolyak.dowkerAlternating_signReconstruction_mirror`: constant-sign property of alternating Dowker codes and reconstruction of `over` and `SignedDowkerCode` up to mirror.
- `PaperLib.KnotTheory.BKLDowkerPolyak.dowkerChordInterlace_bipartiteDoubleOccurrence`: chord interlacing, bipartite odd–even endpoint matchings, Read–Rosenstiehl criteria, and explicit separation on `trefoilDowkerCode`, `figureEightDowkerCode`, and `nonPlanarFiveDowkerCode`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Dowker & Thistlethwaite 1983](https://doi.org/10.1016/0166-8641(83)90004-4), *Classification of knot projections*; [Read & Rosenstiehl 1978](https://openalex.org/W3124227875), *On the Gauss crossing problem*; [de Fraysseix & Ossona de Mendez 1999](https://doi.org/10.1007/pl00009461), *On a Characterization of Gauss Codes*


### Toroidal Grid-Diagram Transpose Moves and Oriented PD-to-Gauss Traversal Bridge

`PaperLib.KnotTheory.Diagram.GridTransposeGaussPDInterop.GridDiagramTransposePDGaussTraversalBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Diagram/GridTransposeGaussPDInterop/GridDiagramTransposePDGaussTraversalBridge.lean) · 44 public theorems · 3 definitions · 766 lines

This module develops an interoperability bridge connecting toroidal grid-diagram diagonal reflection (`TauCeti.GridDiagram.transpose`, `TauCeti.GridLink.transpose`), grid-link component counts and knot predicates (`TauCeti.GridLink.componentCount`, `TauCeti.GridLink.IsKnot`), based oriented Gauss codes of knot grids (`TauCeti.GridDiagram.IsKnot.gaussCode`), and oriented planar-diagram Gauss traversals (`TauCeti.OrientedPDCode.gaussCodeOfEquiv`, `TauCeti.OrientedPDCode.gaussHalfEdgeEquiv`), proved completely under standard Lean axioms:

1. **Grid-link transpose moves and component/knot preservation**: bridges `TauCeti.GridLink.transpose`, `TauCeti.GridLink.transposeEquiv`, `TauCeti.GridLink.componentCount`, `TauCeti.GridLink.IsKnot`, and `TauCeti.GridDiagram.MovesTo.transpose`, establishing `gridTranspose_componentCount_isKnot_simp` and move-transport invariance.
2. **Diagonal reflection of grid crossings, signs, and traversal reversal**: proves that diagonal reflection `G.transpose` transports `G.crossings` via `Prod.swap` (`gridDiagram_crossings_transpose`, `gridDiagram_crossingEquiv_transpose`), preserves crossing signs (`gridDiagram_crossingSign_transpose`), reverses column traversal indices by `n - 1 - hG.traversalIndex c₀ c` (`gridDiagram_traversalIndex_transpose_X`), and reverses lexicographic pass times strictly (`gridDiagram_visitTime_transpose_lt_iff`), giving exact formulas for `visitEquiv`, `over`, `partner`, and `writhe` of the transposed Gauss code.
3. **Oriented PD-to-Gauss traversal compatibility, writhe invariance, and half-edge counts**: establishes `orientedPD_gaussCodeOfEquiv_writhe_inv`, traversal independence of writhe, crossing-sign compatibility, single-component round-trip compatibility, planarity transport, and `gaussHalfEdgeEquiv_card_twoMulCrossings` showing that `D.gaussHalfEdgeEquiv e` transports the outgoing (and incoming) half-edge locus of cardinality `2 * n`.
4. **End-to-end knot-grid PD/Gauss bridge under diagonal transpose**: defines `gridKnotOrientedPDCode` and proves exact writhe, single-component, cyclic-traversal, planarity, half-edge cardinality, and round-trip compatibility between `G` and `G.transpose`.
5. **Concrete unknot, Hopf-link, and trefoil-grid witnesses**: verifies non-vacuity and separation on `GridDiagram.unknot n`, `GridDiagram.torusLink 1 1`, and the `5 × 5` trefoil grid `GridDiagram.torusLink 1 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`gridTranspose_componentCount_isKnot_simp`, `gridLink_transposeEquiv_compat`, `gridDiagram_toGridLink_transpose_compat`, `gridDiagram_movesTo_transpose_compat`, `gridDiagram_movesTo_transpose_iff_toGridLink_eq`, `gridDiagram_isKnot_of_movesTo_transpose`, `gridDiagram_isCrossing_transpose_iff`, `gridDiagram_crossings_transpose`, `gridDiagram_card_crossings_transpose`, `gridDiagram_crossingSign_transpose`, `gridTransposeCrossingEquiv`, `gridTransposeCrossingEquiv_def`, `gridTransposeCrossingEquiv_apply_val`, `gridTransposeCrossingEquiv_symm_apply_val`, `gridTransposePassEquiv`, `gridTransposePassEquiv_def`, `gridTransposePassEquiv_apply`, `gridTransposePassEquiv_symm_apply`, `gridDiagram_traversalIndex_transpose_O`, `gridDiagram_traversalIndex_transpose_X`, `gridDiagram_traversalIndex_transpose_row`, `gridDiagram_visitTime_transpose_fst`, `gridDiagram_visitTime_transpose_lt_iff`, `gridDiagram_visitEquiv_transpose`, `gridDiagram_gaussCode_transpose_over`, `gridDiagram_gaussCode_transpose_partner`, `gridDiagram_writhe_gaussCode_transpose`, `orientedPD_gaussCodeOfEquiv_writhe_inv`, `orientedPD_gaussCodeOfEquiv_sign_and_writhe_indep`, `gaussHalfEdgeEquiv_orientation_eq`, `gaussHalfEdgeEquiv_card_twoMulCrossings`, `gaussHalfEdgeEquiv_card_incoming_twoMulCrossings`, `orientedPD_gaussCodeOfEquiv_roundtrip_compat`, `orientedPD_exists_cyclic_gaussCode_compat`, `basedGaussCode_outgoingHalfEdgeEquiv_isCyclic`, `basedGaussCode_gaussHalfEdgeEquiv_eq_refl`, `gridKnotOrientedPDCode`, `gridKnotOrientedPDCode_def`, `gridKnotOrientedPDCode_componentCount`, `gridKnotOrientedPDCode_crossingComponentCount` …

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Mastin 2015](https://doi.org/10.1142/s0218216515500169), *Links and Planar Diagram Codes*


### Planar-Diagram, Gauss-Code, and Grid-Diagram Interoperability Bridge

`PaperLib.KnotTheory.Diagram.PDGaussGridInterop.DiagramCodeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Diagram/PDGaussGridInterop/DiagramCodeBridge.lean) · 82 public theorems · 14 definitions · 1,476 lines

This module unifies four structural invariants across the planar-diagram (`PDCode`, `OrientedPDCode`, `FramedOrientedPDCode`), Gauss-code (`BasedOrientedGaussCode`, `FramedBasedOrientedGaussCode`, `OrientedGaussCode`), and grid-diagram (`GridDiagram`, `GridState`) representations of knots and links, using standard Lean axioms only:

1. **Smoothing-circle parity for planar PD and Gauss codes**: For any planar PD code `D : PDCode n` and any two smoothing states `s t : Fin n → Bool`, the sum of the number of `B`-smoothings and the resolved-circle count is invariant modulo `2` (`pdCode_smoothingCircleCount_parity`), with single-crossing saddle conservation, all-`A`/all-`B` parity, Seifert-circle parity for positive diagrams, Reidemeister-move planarity invariance, and inheritance by planar Gauss codes together with Gauss's even-interlace parity theorem.
2. **Gauss-code writhe, self-linking decomposition, and blackboard framing**: Every based oriented Gauss code `G : BasedOrientedGaussCode n` (and framed Gauss code `F : FramedBasedOrientedGaussCode n`) converts to a single-component oriented PD code whose total self-writhe equals `G.writhe` and whose doubled total linking number vanishes (`gaussCode_writhe_selfLinking`, `framedGaussCode_writhe_framing_and_parity`), with exact blackboard-framing shifts, symmetry laws, `GridDiagram.IsKnot.gaussCode` compatibility, and a linking-number contrast against `hopfLinkCode`.
3. **Grid-state Maslov and Alexander grading parity**: For every grid diagram `G : GridDiagram n` and grid state `x : GridState n`, the Maslov sum parity satisfies `(G.maslovOℤ x + G.maslovXℤ x).negOnePow = ((n : ℤ) + G.componentCount).negOnePow` (`gridState_maslovGrading_parity`), accompanied by permutation-sign formulas for `maslovOℤ`, `maslovXℤ`, and their differences, the Alexander-grading parity relation, Legendrian Thurston–Bennequin / rotation-number Maslov identities, and explicit evaluations on the `2 × 2` unknot and `5 × 5` trefoil grids.
4. **Grid crossing-count bound, sharpness, and cross-representation trefoil/Hopf bridge**: Every grid diagram `G : GridDiagram n` satisfies `G.crossings.card ≤ n * (n - 2) / 2` (`gridDiagram_crossingCount_bound`), which is sharp on `bipartiteGrid m`, bounds both `|G.writhe|` and `|(hG.gaussCode c₀).writhe|`, forces small grids (`n ≤ 3`) to represent the unknot in both grid-link and PD-code Reidemeister equivalence, and connects the canonical `3`-crossing `trefoilGaussCode`, `rightHandedTrefoilPDCode`, and the `5 × 5` trefoil grid `GridDiagram.torusLink 1 2` across Jones polynomials and first Alexander ideals alongside non-degenerate separation witnesses.

**Main definitions**

- `KnotTheory.DiagramKhovanovInterop.hopfLinkCode`: the canonical `2`-crossing planar oriented PD-code of the positive Hopf link.
- `KnotTheory.DiagramKhovanovInterop.bipartiteGrid`: the extremal `2m × 2m` bipartite grid diagram attaining the quadratic crossing bound `2m * (2m - 2) / 2`.
- `KnotTheory.DiagramKhovanovInterop.trefoilGaussCode`: the canonical `3`-crossing alternating right-handed trefoil Gauss code (`O₀, U₁, O₂, U₀, O₁, U₂`, all signs `+1`).

**Main results**

- `KnotTheory.DiagramKhovanovInterop.pdCode_smoothingCircleCount_parity`
- `KnotTheory.DiagramKhovanovInterop.gaussCode_writhe_selfLinking`
- `KnotTheory.DiagramKhovanovInterop.gridState_maslovGrading_parity`
- `KnotTheory.DiagramKhovanovInterop.gridDiagram_crossingCount_bound`
- `KnotTheory.DiagramKhovanovInterop.trefoilGaussCode_reidemeisterEquiv_rightHandedTrefoil`
- `KnotTheory.DiagramKhovanovInterop.torusLinkOneTwo_gaussCode_eq_trefoilMirror`
- `KnotTheory.DiagramKhovanovInterop.pdGaussGrid_separation_witnesses`

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


