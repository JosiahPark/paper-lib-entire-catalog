# Reidemeister

Area `PaperLib.KnotTheory.Reidemeister` of DeepMind's PaperLib: 22 modules, 397 public theorems, 177 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AscendingLift` | 8 | Ascending Vertical Lifts of Regular Polygonal Link Projections |
| `AscendingLink` | 1 | Ascending Lifts and Unknotting of Regular Polygonal Link Projections |
| `BoundarySubdivision` | 4 | Oriented Boundary Subdivision and Common Refinement for Polygonal Links |
| `DeltaMoveRealization` | 8 | Piecewise-Linear Ambient Isotopy Realization of Δ-Moves |
| `DiagramCode` | 23 | Double Points, Transversality, and Oriented PD-Codes of Regular Link Diagrams |
| `GaussFreeKnotReidInterop/OrientedGaussCodeFreeKnotReidemeisterBridge` | 54 | Oriented PD-to-Gauss Shadow Projection and Long Free-Knot Reidemeister Bridge |
| `LinkPLIsotopy` | 20 | Oriented Boundary Maps and Link PL Isotopy Equivalence Relations |
| `PLAmbientIsotopy` | 32 | Piecewise-Linear Ambient Isotopies and Small-Step Factorizations |
| `PLDeltaEquivalence` | 12 | Equivalence of Piecewise-Linear Ambient Isotopy and General-Position Δ-Moves |
| `PolyakMinimalFourMoves/ArnoldCurveInvariants` | 15 | Viro–Shumakovich Formulas for Arnold's Plane-Curve Invariants `J⁺`, `J⁻`, and `St` |
| `PolyakMinimalFourMoves/ArnoldPerestroikaJumps` | 12 | Arnold Self-Tangency Perestroika Jump Laws |
| `PolyakMinimalFourMoves/ArnoldStandardCurves` | 4 | Standard Kink Family and Trefoil Realizations for Arnold's Plane-Curve Invariants |
| `PolyakMinimalFourMoves/ArnoldTripleJumps` | 7 | Arnold Triple-Point Perestroika Jump Laws (Reidemeister III) |
| `PolyakMinimalFourMoves/OrientedTangleCalculus` | 79 | Oriented Planar Tangle Calculus and Oriented Reidemeister Move Families |
| `PolyakMinimalFourMoves/PolyakFourMoves` | 4 | Polyak's Minimal Four-Generator Oriented Reidemeister Theorem and Arnold Invariants |
| `PolygonalEquivalence` | 18 | Polygonal Link Equivalence, Ambient Isotopy, and Regular Projections |
| `PolygonalGeneralPosition` | 2 | General-Position Approximation and Chain Factorization for Polygonal Links |
| `PolygonalLink` | 19 | Polygonal Links and Knots in Affine Spaces |
| `PolygonalStability` | 19 | Vertex General Position and Uniform Vertex-Ball Stability for Polygonal Links |
| `PolygonalSubdivision` | 26 | Oriented Δ-Equivalence and Collinear Edge Subdivision for Polygonal Links |
| `PolyhedralPush` | 16 | Polyhedral Octahedron Gauge and Push Ambient Isotopies |
| `ReidemeisterTheorem` | 14 | Reidemeister's Theorem for Regular Projections of Polygonal Links |

### Ascending Vertical Lifts of Regular Polygonal Link Projections

`PaperLib.KnotTheory.Reidemeister.AscendingLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/AscendingLift.lean) · 8 public theorems · 2 definitions · 866 lines

Given an `m`-component polygonal link `L` in a `3`-dimensional real affine space with regular projection along a nonzero direction `d`, subdividing each component's closing edge past all double points and resetting vertex heights monotonically within disjoint horizontal slabs `[4i, 4i + 1)` yields an ascending polygonal link `L'` whose crossing-visit shadow agrees with that of `L` and whose oriented PD-code is planar if and only if that of `L` is planar.

**Main declarations**

- `PaperLib.KnotTheory.adaptedCoord`, `PaperLib.KnotTheory.setHeight`.
- `PaperLib.KnotTheory.exists_basis_two_eq`, `PaperLib.KnotTheory.adaptedCoord_apply`, `PaperLib.KnotTheory.projAlong_eq_iff_adaptedCoord`, `PaperLib.KnotTheory.adaptedCoord_setHeight`, `PaperLib.KnotTheory.projAlong_setHeight`, `PaperLib.KnotTheory.adaptedCoord_lineMap`, `PaperLib.KnotTheory.adaptedCoord_mem_closedInterior_bounds`.
- `PaperLib.KnotTheory.exists_ascending_lift`: constructs an ascending vertical lift `L'` of `L` in adapted coordinates along `d` with simultaneously planar oriented PD-code and crossing-free closing edges.

**Literature-linked results**

- *theorem, close match* — Existence of a subdivided ascending polygonal lift in disjoint horizontal slabs preserving the projected 4-regular shadow and diagram planarity. (2 declarations; Burde & Zieschang 2003; Lickorish 1997)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Ascending Lifts and Unknotting of Regular Polygonal Link Projections

`PaperLib.KnotTheory.Reidemeister.AscendingLink` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/AscendingLink.lean) · 1 public theorems · 1 definitions · 1,408 lines

Every regular projection along a nonzero direction `d` of an `m`-component polygonal link `L` in a `3`-dimensional real affine space can be lifted vertically to an ascending polygonal link `L'` whose components sit in pairwise disjoint horizontal slabs and whose crossing-visit shadow agrees with that of `L`. Because crossing switches preserve the rotation system and hence spherical planarity of the underlying PD-code, `L'` has the same diagram planarity as `L` while being combinatorially link-equivalent (via slab-isolated `Δ`-moves and cyclic vertex rotations) to a crossing-free `m`-component unlink `U`.

**Main results**

- `PaperLib.KnotTheory.exists_ascending_lift_linkEquiv_crossingFree`: given any `m`-component polygonal link `L` in a `3`-dimensional real affine space with regular projection along `d ≠ 0`, constructs an ascending vertical lift `L'` and a crossing-free polygonal unlink `U` such that `L` and `L'` have simultaneously planar oriented PD-codes, `LinkEquiv L' U`, and `U` has empty double-point locus along `d`.

**Literature-linked results**

- *theorem, close match* — Unknotting of ascending polygonal links via Δ-moves: every regular projection admits an ascending lift preserving diagram planarity and polygonal-link-equivalent to a crossing-free unlink. (1 declaration; Burde & Zieschang 2003; Lickorish 1997)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Oriented Boundary Subdivision and Common Refinement for Polygonal Links

`PaperLib.KnotTheory.Reidemeister.BoundarySubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/BoundarySubdivision.lean) · 4 public theorems · 8 definitions · 1,489 lines

Edge subdivision helpers and common-refinement `Δ`-equivalence for polygonal links in real normed affine spaces of dimension at least `2`: inserting breakpoints along polygon edges preserves `MapsBoundaryOriented id`, and any componentwise oriented boundary identity `MapsBoundaryOriented id` yields a component-preserving `DeltaEquiv`.

**Main definitions**

- `PaperLib.KnotTheory.SimplePolygon.subdivideEdges`: refines every edge of a simple polygon along prescribed strict interval subdivisions of `[0, 1]`.

**Main results**

- `PaperLib.KnotTheory.SimplePolygon.boundary_subdivideEdges`, `PaperLib.KnotTheory.SimplePolygon.mapsBoundaryOriented_subdivideEdges`, `PaperLib.KnotTheory.SimplePolygon.edgePath_subdivideEdges_mem`: boundary, oriented-boundary, and subsegment-parametrization properties of `SimplePolygon.subdivideEdges`.
- `PaperLib.KnotTheory.DeltaEquiv.of_mapsBoundaryOriented_id`: if `id` maps the oriented boundary of each component of `K` onto that of `J`, then `DeltaEquiv K J`.

**Literature-linked results**

- *theorem, exact match* — Edge subdivision preservation and common-refinement Delta-equivalence for polygonal links sharing componentwise oriented boundaries. (4 declarations; Reidemeister 1927; Burde & Zieschang 2003; Crowell & Fox 1977)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*


### Piecewise-Linear Ambient Isotopy Realization of Δ-Moves

`PaperLib.KnotTheory.Reidemeister.DeltaMoveRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/DeltaMoveRealization.lean) · 8 public theorems · 2 definitions · 1,497 lines

This module realizes elementary Δ-expansions, component-preserving Δ-equivalences, and link equivalences on polygonal links in a finite-dimensional real normed affine space `P` (modeled on `V`) by compactly supported jointly piecewise-linear and slicewise piecewise-linear ambient isotopies (`octahedronPushJointPL` and `octahedronPushSlicePL`) with identical final homeomorphisms, keeping the support of the isotopies inside any prescribed open neighborhood of the Δ-move triangle and fixing `K.support \ openSegment ℝ a b` pointwise at all times `t ∈ [0, 1]`.

**Main results**

- `PaperLib.KnotTheory.IsDeltaExpansion.exists_joint_and_slice_plAmbientIsotopy`, `PaperLib.KnotTheory.IsDeltaExpansion.exists_plAmbientIsotopy`, `PaperLib.KnotTheory.IsDeltaExpansion.exists_slicePLAmbientIsotopy`: a single Δ-expansion is realized by compactly supported jointly PL and slicewise PL ambient isotopies with identical final homeomorphism, fixing `K.support \ (a, b)` at all times and supported inside any open neighborhood of the Δ-triangle.
- `PaperLib.KnotTheory.IsDeltaExpansion.plAmbientIsotopic`, `PaperLib.KnotTheory.IsDeltaExpansion.slicePLAmbientIsotopic`.
- `PaperLib.KnotTheory.DeltaEquiv.exists_plAmbientIsotopy`, `PaperLib.KnotTheory.DeltaEquiv.exists_slicePLAmbientIsotopy`, `PaperLib.KnotTheory.LinkEquiv.exists_plAmbientIsotopy`: PL ambient isotopy realization of `DeltaEquiv` and `LinkEquiv`.

**Literature-linked results**

- *theorem, exact match* — Realization of a single elementary Delta-expansion by jointly PL and slicewise PL ambient isotopies supported inside any open neighborhood of the spanning triangle. (5 declarations; Burde & Zieschang 2003; Crowell & Fox 1977)
- *theorem, exact match* — Realization of component-preserving Delta-equivalence and polygonal link equivalence by compactly supported PL ambient isotopies. (3 declarations; Burde & Zieschang 2003)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*


### Double Points, Transversality, and Oriented PD-Codes of Regular Link Diagrams

`PaperLib.KnotTheory.Reidemeister.DiagramCode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/DiagramCode.lean) · 23 public theorems · 21 definitions · 1,448 lines

Flags: 1 formalization caveat

This module extends the single-polygon double-point and Gauss-code infrastructure of `TauCeti` to arbitrary `m`-component `KnotTheory.PolygonalLink`s, and constructs the canonical oriented planar diagram code `KnotTheory.PolygonalLink.toOrientedPDCode` of any regular projection along a direction `d` in a `3`-dimensional real affine space.

**Main definitions**

- `KnotTheory.PolygonalLink.doublePoints`: points on `L.support` sharing their projection image with another point of `L.support`.
- `KnotTheory.PolygonalLink.doublePointPartner`: partner map exchanging the two strands at each double point.
- `KnotTheory.IsRegularProjectionLink.perfectMatchingDoublePoints`: the partner involution as a perfect matching on double points.
- `KnotTheory.PolygonalLink.crossingVisits`: crossing parameter pairs `(i, t)` in lexicographic traversal order.
- `KnotTheory.PolygonalLink.toOrientedPDCode`: the oriented PD-code attached to a regular projection of an `m`-component real polygonal link along `d`, oriented by a basis `b`.

**Main results**

- `KnotTheory.IsRegularProjectionLink.eq_doublePointPartner`, `KnotTheory.IsRegularProjectionLink.involutive_doublePointPartner`, `KnotTheory.IsRegularProjectionLink.apply_notMem_doublePoints`.
- `KnotTheory.IsRegularProjectionLink.subsingleton_setOf_mem_edgeSet`, `KnotTheory.IsRegularProjectionLink.finite_doublePoints`, `KnotTheory.IsRegularProjectionLink.even_ncard_doublePoints`.
- `KnotTheory.IsRegularProjectionLink.linearIndependent_of_projAlong_eq`: transversality of every intra- and inter-component crossing of a regular link projection.
- `KnotTheory.PolygonalLink.toOrientedPDCode_componentCount`: `L.toOrientedPDCode p₀ d hπ b` has exact component count `m`.
- `KnotTheory.PolygonalLink.toOrientedPDCode_polygonalKnot_eq`: agreement with `(Polygon.gaussCode ...).toOrientedPDCode` on `1`-component polygonal knots.
- `KnotTheory.PolygonalLink.exists_orderIso_toOrientedPDCode_perm`: over/under-independent description of the crossing rotation and edge-pairing permutations of `L.toOrientedPDCode p₀ d hπ b`.

**Literature-linked results**

- *theorem, close match* — Finiteness, even cardinality, 3-dimensional transversality of double points, exact component-count recovery, and shadow-level permutation equivalence of oriented PD-codes. (5 declarations; Crowell & Fox 1977; Lickorish 1997)

**Sources**: [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Oriented PD-to-Gauss Shadow Projection and Long Free-Knot Reidemeister Bridge

`PaperLib.KnotTheory.Reidemeister.GaussFreeKnotReidInterop.OrientedGaussCodeFreeKnotReidemeisterBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/GaussFreeKnotReidInterop/OrientedGaussCodeFreeKnotReidemeisterBridge.lean) · 54 public theorems · 10 definitions · 975 lines

This module bridges based and unbased oriented Gauss codes, oriented PD-code traversals (`TauCeti.OrientedPDCode.gaussCodeOfEquiv`), knot grid diagrams and their diagonal reflections (`GridDiagramTransposePDGaussTraversalBridge`), and combinatorial free-knot Reidemeister theory (`PaperLib.KnotTheory.LongFreeKnotStep`, `PaperLib.KnotTheory.R1Step.append_left`, `PaperLib.KnotTheory.R2Step.append_left`, `PaperLib.KnotTheory.R3Step.append_left`, `PaperLib.KnotTheory.LongFreeKnot`, `PaperLib.KnotTheory.OrientedFreeKnot`, `PaperLib.KnotTheory.FreeKnot`), proved completely under standard Lean axioms:

1. **Over/under-forgetting chord-diagram projection (`gaussShadow`, `orientedPDGaussShadow`)**: forgets over/under markings, crossing signs, and crossing labels from a `TauCeti.BasedOrientedGaussCode` or `TauCeti.OrientedPDCode.gaussCodeOfEquiv` to produce a `PaperLib.KnotTheory.LongFreeKnotDiagram` and its quotients in `LongFreeKnot`, `OrientedFreeKnot`, and `FreeKnot`, preserving interlace graphs, commuting with `mirror`, `relabel`, `reverse`, and `rotateBasepoint`, recovering exact sections on `toOrientedPDCode`, and proving cyclic-traversal independence in `OrientedFreeKnot` and `FreeKnot`.
2. **Reversal symmetry, involutivity, and grid-transpose compatibility**: establishes `longFreeKnotStep_reverse_involutive_simp`, bidirectional reversal equivalences for `R1Step`, `R2Step`, `R3Step`, `LongFreeKnotStep`, and free-knot equivalence relations, and proves that diagonal reflection `G.transpose` of a knot grid diagram reverses its long/oriented free-knot shadow and leaves its compact unoriented `FreeKnot` class invariant independently of base column.
3. **R1/R2/R3 append congruence on Gauss shadows**: connects `gaussShadow` and `orientedPDGaussShadow` with `R1Step.append_left`, `R2Step.append_left`, `R3Step.append_left`, `LongFreeKnotStep.append_left`, and `LongFreeKnotStep.append_right`, proving `gaussShadow_r1r2r3_append_congruence` and monoid congruence in `LongFreeKnot`.
4. **Concrete unknot, positive-kink, and `5 × 5` trefoil-grid free-knot witnesses**: explicitly identifies the Gauss shadow of `GridDiagram.torusLink 1 2` (and its diagonal reflection) from every base column with `⟨3, PaperLib.KnotTheory.trefoilMatching⟩`, proving `trefoilGaussGrid_freeKnot_witness`, R1 unknotting of `positiveKink`, unknot-grid triviality, and diagram-level non-degeneracy separation.

**Public declarations** (extracted from source; the module docstring lists none)

`gaussShadow`, `gaussShadow_def`, `gaussShadow_fst`, `gaussShadow_snd`, `gaussShadow_empty`, `gaussShadow_mirror`, `gaussShadow_relabel`, `gaussShadow_reverse`, `gaussShadow_rotateBasepoint`, `gaussShadow_rotateBasepoint_pow`, `gaussShadowInterlaceGraphIso`, `orientedPDGaussShadow`, `orientedPDGaussShadow_def`, `orientedPDGaussShadow_fst`, `orientedPDGaussShadow_toOrientedPDCode`, `orientedPDGaussShadow_finRotate`, `orientedPDGaussShadow_rev`, `orientedPDGaussShadow_mirror`, `orientedPDGaussShadow_relabel`, `gaussShadowLongFreeKnot`, `gaussShadowOrientedFreeKnot`, `gaussShadowFreeKnot`, `gaussShadowLongFreeKnot_def`, `gaussShadowOrientedFreeKnot_def`, `gaussShadowFreeKnot_def`, `gaussShadowLongFreeKnot_empty`, `gaussShadowLongFreeKnot_mirror`, `gaussShadowLongFreeKnot_relabel`, `gaussShadowLongFreeKnot_reverse`, `gaussShadowOrientedFreeKnot_rotateBasepoint`, `gaussShadowOrientedFreeKnot_reverse`, `gaussShadowFreeKnot_rotateBasepoint`, `gaussShadowFreeKnot_reverse`, `orientedGaussCodeToOrientedFreeKnot`, `orientedGaussCodeToFreeKnot`, `orientedGaussCodeToOrientedFreeKnot_forgetBasepoint`, `orientedGaussCodeToFreeKnot_forgetBasepoint`, `orientedGaussCodeToFreeKnot_mirror`, `orientedGaussCodeToFreeKnot_reverse`, `orientedPDGaussOrientedFreeKnot` …

**Literature-linked results**

- *theorem, close match* — Cyclic-traversal independence, reversal symmetry, and Reidemeister append congruence for free-knot shadows. (3 declarations; Manturov 2012; Manturov 2010)
- *theorem, close match* — Compatibility of diagonal grid-diagram transposition with orientation reversal on compact free knots. (1 declaration; Manturov 2012; Ozsváth, Stipsicz & Szabó 2015)

**Sources**: [Manturov 2012](https://doi.org/10.1142/9789814313001_0012), *Free knots and parity*; [Manturov 2010](https://doi.org/10.1070/sm2010v201n05abeh004089), *Parity in knot theory*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Oriented Boundary Maps and Link PL Isotopy Equivalence Relations

`PaperLib.KnotTheory.Reidemeister.LinkPLIsotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/LinkPLIsotopy.lean) · 20 public theorems · 8 definitions · 828 lines

This module defines oriented boundary mapping (`MapsBoundaryOriented`) for simple polygons via continuous strictly increasing periodic lifts `φ : ℝ → ℝ`, together with four piecewise-linear isotopy relations on `KnotTheory.PolygonalLink ℝ P m`:

- `PLAmbientIsotopic` (ordered compactly supported jointly PL ambient isotopy),
- `PLAmbientIsotopicUnordered` (unordered jointly PL ambient isotopy up to component permutation),
- `SlicePLAmbientIsotopic` (ordered slicewise PL ambient isotopy),
- `SmallStepPLIsoEquiv` (ordered finite chains of small-step PL homeomorphisms).

**Public declarations** (extracted from source; the module docstring lists none)

`MapsBoundaryOriented`, `mapsBoundaryOriented_iff`, `refl`, `trans`, `of_eqOn`, `rotate_left`, `rotate_right`, `symm`, `image_boundary`, `PLAmbientIsotopic`, `plAmbientIsotopic_iff`, `PLAmbientIsotopicUnordered`, `plAmbientIsotopicUnordered_iff`, `SlicePLAmbientIsotopic`, `slicePLAmbientIsotopic_iff`, `SmallStepPLIsoEquiv`, `smallStepPLIsoEquiv_iff`, `PLAmbientIsotopic.equivalence`, `PLAmbientIsotopicUnordered.equivalence`, `SlicePLAmbientIsotopic.equivalence`, `SmallStepPLHomeo.toSlicePLAmbientIsotopy`, `SmallStepPLHomeo.toSlicePLAmbientIsotopy_apply`, `SmallStepPLHomeo.toSlicePLAmbientIsotopy_final`, `SlicePLAmbientIsotopic.smallStepPLIsoEquiv`, `SmallStepPLIsoEquiv.slicePLAmbientIsotopic`, `SmallStepPLIsoEquiv.equivalence`

**Literature-linked results**

- *theorem, close match* — Equivalence relations on oriented-boundary link PL isotopies and bidirectional equivalence between slicewise PL ambient isotopy and small-step PL equivalence. (5 declarations; Burde & Zieschang 2003; Hudson 1969)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Hudson 1969](https://openalex.org/W1481113074), *Piecewise Linear Topology*


### Piecewise-Linear Ambient Isotopies and Small-Step Factorizations

`PaperLib.KnotTheory.Reidemeister.PLAmbientIsotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PLAmbientIsotopy.lean) · 32 public theorems · 14 definitions · 1,451 lines

This module defines compactly supported jointly piecewise-linear ambient isotopies (`PaperLib.KnotTheory.PLAmbientIsotopy`), slicewise piecewise-linear ambient isotopies continuous in the incremental Lipschitz topology (`PaperLib.KnotTheory.SlicePLAmbientIsotopy`), and small-step piecewise-linear homeomorphisms (`PaperLib.KnotTheory.SmallStepPLHomeo`) on real normed spaces `V`. It establishes global Lipschitz regularity of compactly supported piecewise-linear maps, groupoid closure and automatic inverse PL regularity, and uniform-mesh factorization of slicewise PL ambient isotopies into finite chains of small-step PL homeomorphisms.

**Public declarations** (extracted from source; the module docstring lists none)

`isPLOn_homeomorph_symm_of_hasCompactSupport`, `isPLOn_lipschitzWith_of_const_outside_compact`, `isPLOn_lipschitzWith_of_hasCompactSupport`, `PLAmbientIsotopy`, `refl`, `coe_apply`, `map_zero`, `finalHomeomorph`, `finalHomeomorph_def`, `finalHomeomorph_apply`, `isPLOn_slice`, `isPLOn_final`, `refl_apply`, `refl_final_apply`, `trans`, `trans_apply`, `trans_final_apply`, `symm`, `symm_apply`, `symm_final_apply`, `symm_toAmbientIsotopy_final`, `isPLOn_final_symm`, `isPLOn_slice_symm`, `SmallStepPLHomeo`, `coe_apply`, `one_sub_lipBound_mul_le`, `lipschitzWith`, `bijective`, `toHomeomorph`, `toHomeomorph_apply`, `isPLOn_symm`, `SlicePLAmbientIsotopy`, `refl`, `coe_apply`, `refl_apply`, `refl_final_apply`, `symm`, `symm_apply`, `symm_final_apply`, `trans` …

**Literature-linked results**

- *theorem, close match* — Groupoid closure and automatic inverse PL regularity for compactly supported PL ambient isotopies, Banach-contraction bijectivity of small-step PL homeomorphisms, and uniform-mesh small-step factorization. (6 declarations; Burde & Zieschang 2003; Hudson 1969)

**Sources**: [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Hudson 1969](https://openalex.org/W1481113074), *Piecewise Linear Topology*


### Equivalence of Piecewise-Linear Ambient Isotopy and General-Position Δ-Moves

`PaperLib.KnotTheory.Reidemeister.PLDeltaEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PLDeltaEquivalence.lean) · 12 public theorems · 5 definitions · 647 lines

This module establishes the full bidirectional equivalence for `m`-component polygonal links in a `3`-dimensional real normed affine space `P` (modeled on `V`) between slicewise piecewise-linear ambient isotopy (`SlicePLAmbientIsotopic`), small-step piecewise-linear equivalence (`SmallStepPLIsoEquiv`), component-preserving `Δ`-equivalence (`DeltaEquiv`), and—for links in vertex general position—general-position `Δ`-equivalence (`GeneralPositionDeltaEquiv`).

**Main definitions**

- `PaperLib.KnotTheory.PolygonalLink.subdivideForPL`: refines a polygonal link at the affine subdivision breakpoints of a piecewise-linear homeomorphism along every edge.
- `PaperLib.KnotTheory.PolygonalLink.mapPL`: maps a subdivided polygonal link under a piecewise-linear homeomorphism.

**Main results**

- `PaperLib.KnotTheory.PolygonalLink.boundary_subdivideForPL`, `PaperLib.KnotTheory.PolygonalLink.support_subdivideForPL`, `PaperLib.KnotTheory.PolygonalLink.mapsBoundaryOriented_subdivideForPL`: boundary, support, and oriented-boundary preservation for `PolygonalLink.subdivideForPL`.
- `PaperLib.KnotTheory.PolygonalLink.boundary_mapPL`, `PaperLib.KnotTheory.PolygonalLink.support_mapPL`, `PaperLib.KnotTheory.PolygonalLink.mapsBoundaryOriented_mapPL`: image boundary, image support, and oriented-boundary preservation for `PolygonalLink.mapPL`.
- `PaperLib.KnotTheory.DeltaEquiv.of_subdivideForPL`: breakpoint subdivision preserves `DeltaEquiv`.
- `PaperLib.KnotTheory.DeltaEquiv.of_straightLineHomotopy`: straight-line vertex homotopies preserve `DeltaEquiv`.
- `PaperLib.KnotTheory.DeltaEquiv.of_smallStepPLHomeo`: a single small-step PL homeomorphism preserves `DeltaEquiv`.
- `PaperLib.KnotTheory.slicePLAmbientIsotopic_iff_deltaEquiv`, `PaperLib.KnotTheory.smallStepPLIsoEquiv_iff_deltaEquiv`, `PaperLib.KnotTheory.slicePLAmbientIsotopic_iff_generalPositionDeltaEquiv`.

**Literature-linked results**

- *theorem, exact match* — Boundary/support preservation and Delta-equivalence for PL breakpoint subdivisions, straight-line homotopies, and small-step PL homeomorphisms. (9 declarations; Reidemeister 1927; Burde & Zieschang 2003; Crowell & Fox 1977; Hudson 1969)
- *theorem, exact match* — Bidirectional equivalence between slicewise PL ambient isotopy, small-step PL equivalence, component-preserving Delta-equivalence, and general-position Delta-equivalence in 3-space. (3 declarations; Reidemeister 1927; Burde & Zieschang 2003; Crowell & Fox 1977)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*; [Hudson 1969](https://openalex.org/W1481113074), *Piecewise Linear Topology*


### Viro–Shumakovich Formulas for Arnold's Plane-Curve Invariants `J⁺`, `J⁻`, and `St`

`PaperLib.KnotTheory.Reidemeister.PolyakMinimalFourMoves.ArnoldCurveInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolyakMinimalFourMoves/ArnoldCurveInvariants.lean) · 15 public theorems · 6 definitions · 953 lines

This module develops genuine diagram-based Viro–Shumakovich formulas for V. I. Arnold's regular-homotopy invariants `(J⁺, J⁻, St)` directly on `TauCeti.OrientedPDCode`:

1. **Alexander (winding) numberings & crossing indices**: built on `TauCeti.OrientedPDCode.IsAlexanderNumbering` and `TauCeti.OrientedPDCode.leftInSlot`, defining `crossingAlexIndex` and proving the corner-average identity `four_mul_crossingAlexIndex_eq_sum_corners`.
2. **Viro's `J⁻` and `J⁺` formulas**: `arnoldJMinus`, `arnoldJPlus`, the universal difference identity `J⁺ - J⁻ = n`, and the universal parity theorem `2 ∣ J⁺` for every single-component oriented planar diagram (`even_arnoldJPlus_of_crossingComponentCount_eq_one`).
3. **Shumakovich's `St` formula & full basepoint invariance**: `IsGaussTraversal`, `shumakovichSign`, `arnoldSt`, single-step basepoint-rotation invariance (`arnoldSt_rotate_basepoint`), and full independence of the Gauss traversal (`arnoldSt_eq_of_isGaussTraversal`).

**Main definitions**

- `PaperLib.KnotTheory.BKLDowkerPolyak.crossingAlexIndex`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldJMinus`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldJPlus`
- `PaperLib.KnotTheory.BKLDowkerPolyak.IsGaussTraversal`
- `PaperLib.KnotTheory.BKLDowkerPolyak.shumakovichSign`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldSt`

**Main results**

- `PaperLib.KnotTheory.BKLDowkerPolyak.even_arnoldJPlus_of_crossingComponentCount_eq_one`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldSt_rotate_basepoint`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldSt_eq_of_isGaussTraversal`

**Literature-linked results**

- *theorem, exact match* — Arnold's universal difference identity J⁺ - J⁻ = n and even parity 2 ∣ J⁺ for single-component generic plane curves. (2 declarations; Arnold 1994; Viro 1996)
- *theorem, related* — Basepoint-rotation and full Gauss-traversal independence of Shumakovich's explicit formula for Arnold's strangeness St (A. Shumakovich, Algebra i Analiz 7 (1995), 165–199). (2 declarations; Arnold 1994)

**Sources**: [Viro 1996](https://doi.org/10.1090/trans2/173/19), *Generic immersions of the circle to surfaces and the complex topology of real algebraic curves*; [Arnold 1994](https://doi.org/10.1090/ulect/005), *Topological Invariants of Plane Curves and Caustics*


### Arnold Self-Tangency Perestroika Jump Laws

`PaperLib.KnotTheory.Reidemeister.PolyakMinimalFourMoves.ArnoldPerestroikaJumps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolyakMinimalFourMoves/ArnoldPerestroikaJumps.lean) · 12 public theorems · 1 definitions · 1,030 lines

This module proves the exact jump identities for V. I. Arnold's `(J⁺, J⁻, St)` invariants (formalized via the Viro–Shumakovich formulas in `ArnoldCurveInvariants.lean`) directly under same-face clasp insertions (`TauCeti.OrientedPDCode.insertClasp`):

- Direct self-tangency (`D.orientation p = D.orientation q`): `ΔJ⁺ = +2`, `ΔJ⁻ = 0`, `ΔSt = 0`.
- Inverse self-tangency (`D.orientation p ≠ D.orientation q`): `ΔJ⁺ = 0`, `ΔJ⁻ = -2`, `ΔSt = 0`.

**Main definitions**

- `PaperLib.KnotTheory.BKLDowkerPolyak.insertClaspWindingNum`

**Main results**

- `PaperLib.KnotTheory.BKLDowkerPolyak.isAlexanderNumbering_insertClaspWindingNum`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldJMinus_insertClasp_direct`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldJPlus_insertClasp_direct`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldJMinus_insertClasp_inverse`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldJPlus_insertClasp_inverse`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldSt_insertClasp_eq`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldSt_insertClasp`

**Literature-linked results**

- *theorem, exact match* — Arnold's self-tangency perestroika jump laws under direct (ΔJ⁺ = +2, ΔJ⁻ = 0, ΔSt = 0) and inverse (ΔJ⁺ = 0, ΔJ⁻ = -2, ΔSt = 0) same-face clasp births (St formula via A. Shumakovich, Algebra i Analiz 7 (1995), 165–199). (5 declarations; Arnold 1994; Viro 1996)

**Sources**: [Arnold 1994](https://doi.org/10.1090/ulect/005), *Topological Invariants of Plane Curves and Caustics*; [Viro 1996](https://doi.org/10.1090/trans2/173/19), *Generic immersions of the circle to surfaces and the complex topology of real algebraic curves*


### Standard Kink Family and Trefoil Realizations for Arnold's Plane-Curve Invariants

`PaperLib.KnotTheory.Reidemeister.PolyakMinimalFourMoves.ArnoldStandardCurves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolyakMinimalFourMoves/ArnoldStandardCurves.lean) · 4 public theorems · 4 definitions · 430 lines

This module constructs explicit winding numberings and Gauss traversals on `TauCeti.OrientedPDCode.positiveKink` (realizing Arnold's standard curves `K₀` with `(J⁺, J⁻, St) = (0, -1, 0)` and `K_{±2}` with `(J⁺, J⁻, St) = (-2, -3, 1)`) and on `TauCeti.rightHandedTrefoilPDCode` (realizing `(J⁺, J⁻, St) = (0, -3, 1)` together with explicit direct and inverse same-face clasp births).

**Main definitions**

- `PaperLib.KnotTheory.BKLDowkerPolyak.positiveKinkWindingNum`
- `PaperLib.KnotTheory.BKLDowkerPolyak.positiveKinkTraversal`
- `PaperLib.KnotTheory.BKLDowkerPolyak.trefoilWindingNum`
- `PaperLib.KnotTheory.BKLDowkerPolyak.trefoilTraversal`

**Main results**

- `PaperLib.KnotTheory.BKLDowkerPolyak.positiveKink_arnold_invariants`
- `PaperLib.KnotTheory.BKLDowkerPolyak.trefoil_arnold_invariants`

**Literature-linked results**

- *theorem, exact match* — Exact (J⁺, J⁻, St) invariant evaluations on Arnold's standard curves K_0 and K_{±2} and on the right-handed trefoil diagram. (2 declarations; Arnold 1994; Viro 1996)

**Sources**: [Arnold 1994](https://doi.org/10.1090/ulect/005), *Topological Invariants of Plane Curves and Caustics*; [Viro 1996](https://doi.org/10.1090/trans2/173/19), *Generic immersions of the circle to surfaces and the complex topology of real algebraic curves*


### Arnold Triple-Point Perestroika Jump Laws (Reidemeister III)

`PaperLib.KnotTheory.Reidemeister.PolyakMinimalFourMoves.ArnoldTripleJumps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolyakMinimalFourMoves/ArnoldTripleJumps.lean) · 7 public theorems · 2 definitions · 1,395 lines

Proves V. I. Arnold's triple-point jump identities for `(J⁺, J⁻, St)` under `TauCeti.OrientedPDCode.reidemeisterThree`: `ΔJ⁻ = 0`, `ΔJ⁺ = 0`, and `ΔSt = triplePointSign D c e ∈ {-1, +1}`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.BKLDowkerPolyak.{reidemeisterThreeWindingNum, triplePointSign}`

**Main results**

- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldJMinus_reidemeisterThree`, `arnoldJPlus_reidemeisterThree`, `triplePointSign_eq_one_or_neg_one`, `arnoldSt_reidemeisterThree`

**Literature-linked results**

- *theorem, exact match* — Arnold's triple-point perestroika jump laws under Reidemeister III: ΔJ⁻ = 0, ΔJ⁺ = 0, and ΔSt = ±1 (St jump via A. Shumakovich, Algebra i Analiz 7 (1995), 165–199). (4 declarations; Arnold 1994; Viro 1996)

**Sources**: [Arnold 1994](https://doi.org/10.1090/ulect/005), *Topological Invariants of Plane Curves and Caustics*; [Viro 1996](https://doi.org/10.1090/trans2/173/19), *Generic immersions of the circle to surfaces and the complex topology of real algebraic curves*


### Oriented Planar Tangle Calculus and Oriented Reidemeister Move Families

`PaperLib.KnotTheory.Reidemeister.PolyakMinimalFourMoves.OrientedTangleCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolyakMinimalFourMoves/OrientedTangleCalculus.lean) · 79 public theorems · 24 definitions · 616 lines

Flags: 1 formalization caveat

This module defines the free strict monoidal presentation of oriented planar tangles (`OrientedTangle`), additive diagram invariants (`writhe`, `twiceRotNum`, `rotationNum`, `crossingCount`), planar isotopy (`PlanarIsotopy`), monoidal congruence closures (`TangleCongr`), and the oriented Reidemeister move families (`PolyakEquiv`, `RegularIsotopyEquiv`, `FullOrientedReidemeisterEquiv`, and the proper three-generator subsets `PolyakWithoutOmega1bStep` and `PolyakWithoutOmega1aStep`).

**Main definitions**

- `PaperLib.KnotTheory.BKLDowkerPolyak.OrientedTangle`
- `PaperLib.KnotTheory.BKLDowkerPolyak.PlanarIsotopy`
- `PaperLib.KnotTheory.BKLDowkerPolyak.TangleCongr`
- `PaperLib.KnotTheory.BKLDowkerPolyak.PolyakEquiv`
- `PaperLib.KnotTheory.BKLDowkerPolyak.RegularIsotopyEquiv`
- `PaperLib.KnotTheory.BKLDowkerPolyak.FullOrientedReidemeisterEquiv`

**Main results**

- `PaperLib.KnotTheory.BKLDowkerPolyak.TangleCongr.writhe_eq`
- `PaperLib.KnotTheory.BKLDowkerPolyak.TangleCongr.twiceRotNum_eq`
- `PaperLib.KnotTheory.BKLDowkerPolyak.TangleCongr.slide_left_right`

**Sources**: [Polyak 2010](https://doi.org/10.4171/qt/10), *Minimal generating sets of Reidemeister moves*; [Kauffman 1987](https://doi.org/10.1515/9781400882137), *On Knots. (AM-115)*; [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*


### Polyak's Minimal Four-Generator Oriented Reidemeister Theorem and Arnold Invariants

`PaperLib.KnotTheory.Reidemeister.PolyakMinimalFourMoves.PolyakFourMoves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolyakMinimalFourMoves/PolyakFourMoves.lean) · 4 public theorems · 13 definitions · 1,421 lines

Proves Polyak's minimal four-generator theorem (`{Ω1a, Ω1b, Ω2a, Ω3a}` generate all 16 oriented Reidemeister moves), writhe/rotation invariance and sharpness obstructions, Arnold's `(J⁺, J⁻, St)` jump identities, and cross-module trefoil and figure-eight invariants under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.BKLDowkerPolyak.{trefoilDiagram, figureEightDiagram}`

**Main results**

- `PaperLib.KnotTheory.BKLDowkerPolyak.polyakFourMoves_generateAllSixteenOrientedR`
- `PaperLib.KnotTheory.BKLDowkerPolyak.polyakMoves_preserve_writheModR1_rotationNum`
- `PaperLib.KnotTheory.BKLDowkerPolyak.arnoldJPlusJMinusSt_planeCurveJump_identities`
- `PaperLib.KnotTheory.BKLDowkerPolyak.trefoilFigureEight_dowkerBKL_invariants`

**Literature-linked results**

- *theorem, exact match* — Polyak's minimal four-generator theorem showing {Ω_{1a}, Ω_{1b}, Ω_{2a}, Ω_{3a}} generate all 16 oriented Reidemeister moves, together with writhe/rotation-number invariance and minimality obstructions. (2 declarations; Polyak 2010)
- *theorem, exact match* — Combined statement of Arnold's universal identities and self-tangency/triple-point jump laws for (J⁺, J⁻, St). (1 declaration; Arnold 1994; Viro 1996)
- *theorem, close match* — Cross-module trefoil and figure-eight knot invariant calculations uniting Birman–Ko–Lee dual Garside braid words and Dowker–Thistlethwaite codes. (1 declaration; Birman, Ko & Lee 1998; Dowker & Thistlethwaite 1983)

**Sources**: [Polyak 2010](https://doi.org/10.4171/qt/10), *Minimal generating sets of Reidemeister moves*; [Arnold 1994](https://doi.org/10.1090/ulect/005), *Topological Invariants of Plane Curves and Caustics*; [Viro 1996](https://doi.org/10.1090/trans2/173/19), *Generic immersions of the circle to surfaces and the complex topology of real algebraic curves*; [Birman, Ko & Lee 1998](https://doi.org/10.1006/aima.1998.1761), *A new approach to the word and conjugacy problems in the braid groups*; [Dowker & Thistlethwaite 1983](https://doi.org/10.1016/0166-8641(83)90004-4), *Classification of knot projections*


### Polygonal Link Equivalence, Ambient Isotopy, and Regular Projections

`PaperLib.KnotTheory.Reidemeister.PolygonalEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolygonalEquivalence.lean) · 18 public theorems · 7 definitions · 571 lines

This module defines elementary Δ-expansions (`KnotTheory.IsDeltaExpansion`), elementary deformations (`KnotTheory.IsElementaryDeformation`), and polygonal link equivalence (`KnotTheory.LinkEquiv`, generated by elementary deformations and component permutations) on universe-polymorphic `KnotTheory.PolygonalLink`, proves ambient isotopy realization for elementary deformations and polygonal knots (`IsElementaryDeformation.exists_ambientIsotopy`, `LinkEquiv.exists_ambientIsotopy_knot`), defines regular projections of polygonal links (`KnotTheory.IsRegularProjectionLink`), establishes invariance under fibre-preserving maps and component operations, and proves generic existence of regular projection directions in `3`-dimensional real affine spaces (`KnotTheory.exists_regular_projection_direction`).

**Main declarations**

- `KnotTheory.IsDeltaExpansion`, `KnotTheory.IsDeltaExpansion.triangle_inter_support`.
- `KnotTheory.IsElementaryDeformation`, `KnotTheory.IsElementaryDeformation.symm`, `KnotTheory.IsElementaryDeformation.exists_ambientIsotopy`.
- `KnotTheory.LinkEquiv`, `KnotTheory.LinkEquiv.equivalence`, `KnotTheory.LinkEquiv.refl`, `KnotTheory.LinkEquiv.symm`, `KnotTheory.LinkEquiv.trans`, `KnotTheory.IsElementaryDeformation.linkEquiv`, `KnotTheory.LinkEquiv.of_deltaMove`, `KnotTheory.PolygonalLink.linkEquiv_rotateComponent`, `KnotTheory.PolygonalLink.linkEquiv_permuteComponents`, `KnotTheory.LinkEquiv.combinatoriallyEquivalent_of_knot`, `KnotTheory.LinkEquiv.exists_ambientIsotopy_knot`.
- `KnotTheory.IsRegularProjectionLink`, `KnotTheory.IsRegularProjectionLink.congr`, `KnotTheory.IsRegularProjectionLink.rotateComponent_iff`, `KnotTheory.IsRegularProjectionLink.reverseComponent_iff`, `KnotTheory.IsRegularProjectionLink.permuteComponents_iff`, `KnotTheory.exists_regular_projection_direction`.

**Literature-linked results**

- *theorem, close match* — Single-component Δ-move link equivalence, ambient isotopy realization of Δ-deformations, and generic existence of regular projection directions in 3-dimensional real affine space. (4 declarations; Burde & Zieschang 2003; Crowell & Fox 1977)

**Sources**: [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### General-Position Approximation and Chain Factorization for Polygonal Links

`PaperLib.KnotTheory.Reidemeister.PolygonalGeneralPosition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolygonalGeneralPosition.lean) · 2 public theorems · 4 definitions · 956 lines

General-position approximation and factorization of arbitrary `Δ`-move chains between general-position polygonal links in `3`-dimensional real normed affine space, building on oriented `Δ`-equivalence (`PolygonalSubdivision`) and uniform vertex-ball stability (`PolygonalStability`).

**Main results**

- `PaperLib.KnotTheory.exists_deltaEquiv_isVertexGeneralPosition`: every polygonal link in `3`-dimensional real normed affine space is `Δ`-equivalent, via an arbitrarily small vertex perturbation, to a polygonal link in vertex general position.
- `PaperLib.KnotTheory.generalPositionDeltaEquiv_iff_deltaEquiv`: between general-position polygonal links in `3`-dimensional real normed affine space, general-position `Δ`-equivalence coincides with component-preserving `Δ`-equivalence.

**Literature-linked results**

- *theorem, close match* — General-position approximation and general-position Δ-chain factorization for polygonal links in 3-dimensional real normed affine space. (2 declarations; Crowell & Fox 1977; Lickorish 1997; Burde & Zieschang 2003)

**Sources**: [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Polygonal Links and Knots in Affine Spaces

`PaperLib.KnotTheory.Reidemeister.PolygonalLink` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolygonalLink.lean) · 19 public theorems · 9 definitions · 295 lines

This module defines universe-polymorphic `m`-component polygonal links `KnotTheory.PolygonalLink` and `1`-component polygonal knots `KnotTheory.PolygonalKnot` built from `TauCeti.SimplePolygon`, together with componentwise cyclic relabelling (`rotateComponent`), component orientation reversal (`reverseSimplePolygon`, `reverseComponent`), and component permutation (`permuteComponents`).

**Main declarations**

- `KnotTheory.PolygonalLink`: `m`-component simple closed polygonal curves with pairwise disjoint boundaries.
- `KnotTheory.PolygonalLink.support`, `KnotTheory.PolygonalLink.support_def`, `KnotTheory.PolygonalLink.mem_support_iff`.
- `KnotTheory.PolygonalKnot`, `KnotTheory.polygonalKnotEquivSimplePolygon`, `KnotTheory.emptyPolygonalLink`.
- `KnotTheory.PolygonalLink.rotateComponent`, `KnotTheory.reverseSimplePolygon`, `KnotTheory.PolygonalLink.reverseComponent`, `KnotTheory.PolygonalLink.permuteComponents`.

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Vertex General Position and Uniform Vertex-Ball Stability for Polygonal Links

`PaperLib.KnotTheory.Reidemeister.PolygonalStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolygonalStability.lean) · 19 public theorems · 5 definitions · 1,433 lines

Vertex general position and general-position `Δ`-moves in `3`-dimensional real affine space, together with uniform vertex-ball stability under small single-vertex perturbations.

**Main definitions**

- `PaperLib.KnotTheory.PolygonalLink.IsVertexGeneralPosition`: any four distinct indexed vertices across all components are affinely independent.
- `PaperLib.KnotTheory.IsGeneralPositionDeltaExpansion`, `PaperLib.KnotTheory.IsGeneralPositionDeltaContraction`, `PaperLib.KnotTheory.GeneralPositionDeltaEquiv`: general-position `Δ`-moves and the equivalence relation they generate with cyclic vertex rotations.

**Main results**

- `PaperLib.KnotTheory.PolygonalLink.vertex_injective`, `PaperLib.KnotTheory.PolygonalLink.IsVertexGeneralPosition.affineIndependent_three`, `PaperLib.KnotTheory.PolygonalLink.IsVertexGeneralPosition.affineIndependent_le_four`.
- `PaperLib.KnotTheory.IsGeneralPositionDeltaExpansion.isVertexGeneralPosition_right`.
- `PaperLib.KnotTheory.GeneralPositionDeltaEquiv.equivalence`, `PaperLib.KnotTheory.GeneralPositionDeltaEquiv.deltaEquiv`.
- `PaperLib.KnotTheory.exists_vertexBall_stability_deltaEquiv`: uniform vertex-ball stability radius in `3`-dimensional real normed affine space.

**Literature-linked results**

- *theorem, close match* — Uniform vertex-ball stability under small single-vertex perturbations in 3-dimensional real normed affine space. (1 declaration; Crowell & Fox 1977; Burde & Zieschang 2003)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*


### Oriented Δ-Equivalence and Collinear Edge Subdivision for Polygonal Links

`PaperLib.KnotTheory.Reidemeister.PolygonalSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolygonalSubdivision.lean) · 26 public theorems · 2 definitions · 1,196 lines

Component-preserving `Δ`-equivalence (`DeltaEquiv`), its component-permutation factorization of combinatorial link equivalence, reusable compactness and affine-avoidance lemmas for polygonal perturbations, and collinear edge subdivision via three elementary `Δ`/`Δ⁻¹`-moves in any real affine space of dimension at least `2`.

**Main definitions**

- `PaperLib.KnotTheory.IsDeltaContraction`: inverse `Δ⁻¹`-move between polygonal links.
- `PaperLib.KnotTheory.DeltaEquiv`: component-preserving `Δ`-equivalence relation generated by `Δ`-expansions, `Δ`-contractions, and single-component cyclic vertex rotations.

**Main results**

- `PaperLib.KnotTheory.DeltaEquiv.equivalence`, `PaperLib.KnotTheory.DeltaEquiv.linkEquiv`.
- `PaperLib.KnotTheory.linkEquiv_iff_exists_permuteComponents_deltaEquiv`: link equivalence factors as a single component permutation followed by component-preserving `Δ`-equivalence.
- `PaperLib.KnotTheory.DeltaEquiv.of_insertVertex_edgePath`: subdividing an edge at an interior point produces a `Δ`-equivalent polygonal link in any real affine space of dimension `≥ 2`.

**Literature-linked results**

- *theorem, close match* — Component-permutation factorization of link equivalence and collinear edge subdivision via three Δ/Δ⁻¹-moves. (2 declarations; Crowell & Fox 1977; Burde & Zieschang 2003)

**Sources**: [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*


### Polyhedral Octahedron Gauge and Push Ambient Isotopies

`PaperLib.KnotTheory.Reidemeister.PolyhedralPush` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/PolyhedralPush.lean) · 16 public theorems · 8 definitions · 1,095 lines

This module constructs the asymmetric polyhedral octahedron gauge `octahedronGauge` adapted to a basis of a finite-dimensional real normed space `V` and realizes the corresponding push map both as a compactly supported jointly piecewise-linear ambient isotopy (`octahedronPushJointPL`) and as a compactly supported slicewise piecewise-linear ambient isotopy (`octahedronPushSlicePL`) with identical final homeomorphisms.

**Public declarations** (extracted from source; the module docstring lists none)

`octahedronGauge`, `octahedronGauge_def`, `octahedronGauge_nonneg`, `octahedronGauge_add_le`, `octahedronGauge_smul`, `octahedronGauge_basis_one`, `octahedronGauge_lipschitzWith`, `continuous_octahedronGauge`, `isPiecewiseAffineOn_octahedronGauge`, `isCompact_octahedronGauge_ball`, `octahedronPushFun`, `octahedronPushFun_def`, `octahedronPushJointPL`, `octahedronPushJointPL_apply`, `octahedronPushSliceFun`, `octahedronPushSliceFun_def`, `octahedronPushSlicePL`, `octahedronPushSlicePL_apply`, `octahedronPushJointPL_final_eq`, `octahedronPushJointPL_apply_of_one_le`, `octahedronPushSlicePL_apply_of_one_le`

**Literature-linked results**

- *theorem, close match* — Sublinearity, global piecewise affinity, compact support, and equality of final homeomorphisms of jointly and slicewise PL octahedron push isotopies. (4 declarations; Burde & Zieschang 2003; Hudson 1969)

**Sources**: [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Hudson 1969](https://openalex.org/W1481113074), *Piecewise Linear Topology*


### Reidemeister's Theorem for Regular Projections of Polygonal Links

`PaperLib.KnotTheory.Reidemeister.ReidemeisterTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Reidemeister/ReidemeisterTheorem.lean) · 14 public theorems · 21 definitions · 1,397 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module declares the foundational pillar connecting polygonal link equivalence (`KnotTheory.LinkEquiv`) to oriented planar diagram codes (`KnotTheory.PolygonalLink.toOrientedPDCode`) and their Reidemeister equivalence (`TauCeti.OrientedPDCode.ReidemeisterEquiv`):

- `KnotTheory.reidemeisterEquiv_toOrientedPDCode_iff` (`megatheorem`): two `m`-component polygonal links in a `3`-dimensional real affine space are combinatorially link-equivalent if and only if their regular projections along nonzero directions `d₁, d₂` (oriented by a shared basis `b`) yield Reidemeister-equivalent oriented PD-codes (Reidemeister 1927; Alexander–Briggs 1927; Trace 1983; Burde–Zieschang 1985, Prop. 1.14; Lickorish 1997, Thm. 1.2).

**Megatheorems (literature results taken as axioms)**

- `reidemeisterEquiv_toOrientedPDCode_iff` — Reidemeister's theorem for polygonal links [Reidemeister 1927; Alexander & Briggs 1926; Trace 1983; Burde & Zieschang 2003]

**Main declarations**

- `KnotTheory.reidemeisterEquiv_toOrientedPDCode_iff` (`megatheorem`).
- `KnotTheory.reidemeisterEquiv_toOrientedPDCode_of_linkEquiv`, `KnotTheory.linkEquiv_of_reidemeisterEquiv_toOrientedPDCode`, `KnotTheory.PolygonalLink.isPlanar_toOrientedPDCode`, `KnotTheory.PolygonalLink.reidemeisterEquiv_toOrientedPDCode_congr`, `KnotTheory.PolygonalLink.reidemeisterEquiv_toOrientedPDCode_rotateComponent`, `KnotTheory.PolygonalLink.reidemeisterEquiv_toOrientedPDCode_permuteComponents`, `KnotTheory.PolygonalLink.descentInvariant_eq_toOrientedPDCode`, `KnotTheory.PolygonalLink.descentInvariant_eq_of_linkEquiv` (`@[megatheorem_corollary]`).
- `KnotTheory.PolygonalLink.descentInvariant`, `KnotTheory.PolygonalLink.isRegularProjectionLink_projAlong_zero`, `KnotTheory.PolygonalLink.doublePoints_projAlong_zero`, `KnotTheory.PolygonalLink.isPlanar_toOrientedPDCode_of_doublePoints_eq_empty`, `KnotTheory.PolygonalLink.reidemeisterEquiv_unlink_of_doublePoints_eq_empty`, `KnotTheory.PolygonalLink.reidemeisterEquiv_toOrientedPDCode_of_doublePoints_eq_empty`, `KnotTheory.PolygonalLink.exists_not_reidemeisterEquiv_toOrientedPDCode_projAlong_zero` (standard Lean axioms).

**Literature-linked results**

- *theorem, close match* — Planarity of the oriented PD-code attached to any regular projection along a nonzero direction of an m-component polygonal link, proved as a corollary of Reidemeister's theorem via ascending-lift unknotting and Reidemeister invariance of planarity. (1 declaration; Moise 1977; Burde & Zieschang 2003; Lickorish 1997)
- *theorem, exact match* — Megatheorem: Reidemeister's theorem characterizing combinatorial polygonal link equivalence (Δ-moves and component permutations) by Reidemeister equivalence of regular planar projections. (3 declarations; Reidemeister 1927; Alexander & Briggs 1926; Trace 1983; Burde & Zieschang 2003)
- *theorem, close match* — Well-definedness and link-equivalence invariance of descended Reidemeister diagram invariants. (2 declarations; Lickorish 1997; Burde & Zieschang 2003)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Reidemeister 1927](https://doi.org/10.1007/bf02952507), *Elementare Begründung der Knotentheorie*; [Alexander & Briggs 1926](https://doi.org/10.2307/1968399), *On types of knotted curves*; [Trace 1983](https://doi.org/10.1090/s0002-9939-1983-0719004-4), *On the Reidemeister Moves of a Classical Knot*


