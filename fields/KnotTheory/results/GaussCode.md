# Gauss Code

Area `PaperLib.KnotTheory.GaussCode` of DeepMind's PaperLib: 11 modules, 920 public theorems, 188 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Canonical` | 155 | Dihedral Quotients, Canonical Normalization, Enumeration, and Connected Sums of Gauss Codes |
| `FreeKnot/Basic` | 96 | Linear and Compact Free-Knot Chord Diagrams |
| `FreeKnot/Equivalence` | 53 | Equivalence of Long and Compact Free Knots |
| `FreeKnot/Reidemeister` | 54 | Reidemeister Moves and Gaussian Parity Invariance for Free Knots |
| `Grid` | 62 | Base-Column Independence and Diagrammatic Symmetries of Knot Grids |
| `Interlace` | 106 | Chord Interlacing, Even and Alternating Gauss Codes, and Dowker–Thistlethwaite Theory |
| `KnotoidIndex` | 74 | Knotoid Gauss Diagrams: Chord Sides, Degrees, Intersection Indices, and Index Functions |
| `KnotoidOperations` | 89 | Operations and Symmetries of Knotoid Gauss Diagrams |
| `LinearOrbit` | 68 | Linear-Order Cyclic Orbits and Chord-Pair Reduction of Perfect Matchings |
| `Planar` | 127 | Planar Realizability, Strand Switching, Gauss's Parity Theorem, and Non-Sufficiency |
| `ResolutionCubeJonesInterop/CubeStateGradedEulerJonesSkeinBridge` | 36 | Cube-State Hamming Weight, Graded Bracket Euler Characteristic, and Jones–Skein Bridge |

### Dihedral Quotients, Canonical Normalization, Enumeration, and Connected Sums of Gauss Codes

`PaperLib.KnotTheory.GaussCode.Canonical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/GaussCode/Canonical.lean) · 155 public theorems · 27 definitions · 1,214 lines

This module extends `TauCeti.KnotTheory.GaussCode` with the dihedral quotient square, canonical first-visit normalization, exact enumeration, global strand switching, and connected sums:

1. **Global strand switching and the dihedral quotient square**: `BasedOrientedGaussCode.switchAll`, `BasedOrientedGaussCode.dihedralSetoid`, `TauCeti.UnorientedGaussCode`, surjective projections (`toUnorientedGaussCode`, `OrientedGaussCode.forgetOrientation`, `BasedUnorientedGaussCode.forgetBasepoint`), and descent of `writhe`, `mirror`, `switchAll`, and `relabel`.
2. **Visits, canonical normalization, and exact enumeration**: `overVisit`, `underVisit`, `firstVisit`, `secondVisit`, decidable `IsCanonical`, `canonicalPerm`, `canonicalize` as a complete relabeling invariant (`exists_relabel_eq_iff_canonicalize_eq`), canonicity of `ofPerfectMatching`, `GridDiagram.IsKnot.gaussCode`, and `Polygon.gaussCode`, bijections `dataEquiv` and `canonicalOrbitEquiv`, and exact counts `(2 * n)! * 2 ^ n` and `(2 * n - 1)‼ * 4 ^ n`.
3. **Diagrammatic connected sum**: `visitAppendEquiv`, `BasedOrientedGaussCode.append`, monoid laws in `Σ r, BasedOrientedGaussCode r`, `isCanonical_append_iff`, and `canonicalize_append`.

**Main declarations**

- **Dihedral quotients & strand switching**: `BasedOrientedGaussCode.switchAll`, `BasedOrientedGaussCode.dihedralSetoid`, `UnorientedGaussCode`, `BasedOrientedGaussCode.toUnorientedGaussCode`, `OrientedGaussCode.forgetOrientation`, `BasedUnorientedGaussCode.forgetBasepoint`, `UnorientedGaussCode.lift`, `UnorientedGaussCode.writhe`, `UnorientedGaussCode.mirror`, `UnorientedGaussCode.switchAll`, `UnorientedGaussCode.relabel`.
- **Canonical normalization & enumeration**: `BasedOrientedGaussCode.overVisit`, `BasedOrientedGaussCode.underVisit`, `BasedOrientedGaussCode.firstVisit`, `BasedOrientedGaussCode.secondVisit`, `BasedOrientedGaussCode.IsCanonical`, `BasedOrientedGaussCode.canonicalPerm`, `BasedOrientedGaussCode.canonicalize`, `BasedOrientedGaussCode.exists_relabel_eq_iff_canonicalize_eq`, `BasedOrientedGaussCode.isCanonical_ofPerfectMatching`, `GridDiagram.IsKnot.isCanonical_gaussCode`, `Polygon.isCanonical_gaussCode`, `BasedOrientedGaussCode.dataEquiv`, `BasedOrientedGaussCode.canonicalOrbitEquiv`, `BasedOrientedGaussCode.card_basedOrientedGaussCode`, `BasedOrientedGaussCode.card_isCanonical`.
- **Connected sum**: `BasedOrientedGaussCode.visitAppendEquiv`, `BasedOrientedGaussCode.append`, `BasedOrientedGaussCode.sigma_empty_append`, `BasedOrientedGaussCode.sigma_append_empty`, `BasedOrientedGaussCode.sigma_append_assoc`, `BasedOrientedGaussCode.isCanonical_append_iff`, `BasedOrientedGaussCode.canonicalize_append`.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Goussarov, Polyak & Viro 2000](https://doi.org/10.1016/s0040-9383(99)00054-3), *Finite-type invariants of classical and virtual knots*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Linear and Compact Free-Knot Chord Diagrams

`PaperLib.KnotTheory.GaussCode.FreeKnot.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/GaussCode/FreeKnot/Basic.lean) · 96 public theorems · 23 definitions · 1,141 lines

Reusable combinatorial theory of linear and compact free-knot chord diagrams represented by perfect matchings `TauCeti.PerfectMatching (Fin (2 * n))`:

1. Empty matching `empty`, canonical chord representatives `chordOf`, `ChordLinked` (matching `BasedOrientedGaussCode.Interlaces`), interval-cardinality criteria, `interlaceGraph` on `{a : Fin (2 * n) // a < p.val a}`, `interlaceGraphIso`, and chord parity (`IsEvenChord`, `IsOddChord`).
2. Interval parity (`isOddChord_iff_mod_two_eq`, `isEvenChord_iff_mod_two_ne`) and handshaking parity (`even_card_isOddChord_subtype`, `even_card_isOddChord_filter`) via `SimpleGraph.even_card_odd_degree_vertices`.
3. Operations: `reverse` (`congr Fin.revPerm p`), `cyclicShift` invariance, and `append` along `BasedOrientedGaussCode.visitAppendEquiv` with monoid laws in `Σ r, PerfectMatching (Fin (2 * r))`.
4. Quotients (`orientedCycleSetoid` / `OrientedFreeKnotDiagram`, `dihedralSetoid` / `FreeKnotDiagram`), `oddChordCount`, and `2`- and `3`-crossing witnesses.

**Main declarations**

- `PaperLib.KnotTheory.FreeKnotMatching.empty`, `eq_empty_fin_zero`, `chordOf`, `card_leadingChord_subtype`, `ChordLinked`, `chordLinked_iff_card_filter_Ioo_eq_one`, `interlaceGraph`, `interlaceGraphIso`, `IsEvenChord`, `IsOddChord`, `isOddChord_iff_mod_two_eq`, `even_card_isOddChord_subtype`, `even_card_isOddChord_filter`.
- `PaperLib.KnotTheory.FreeKnotMatching.reverse`, `reverse_cyclicShift`, `chordLinked_reverse_iff`, `chordLinked_cyclicShift_iff`, `append`, `chordLinked_append_inl_iff`, `chordLinked_append_inr_iff`, `sigma_empty_append`, `sigma_append_empty`, `sigma_append_assoc`.
- `PaperLib.KnotTheory.FreeKnotMatching.orientedCycleSetoid`, `PaperLib.KnotTheory.OrientedFreeKnotDiagram`, `PaperLib.KnotTheory.FreeKnotMatching.dihedralSetoid`, `PaperLib.KnotTheory.FreeKnotDiagram`, `toFreeKnotDiagram`, `PaperLib.KnotTheory.FreeKnotDiagram.oddChordCount`, `exists_two_crossing_chord_separation`, `exists_three_crossing_two_odd_one_even`.

**Sources**: [Manturov 2010](https://doi.org/10.1070/sm2010v201n05abeh004089), *Parity in knot theory*; [Turaev 2007](https://doi.org/10.1112/plms/pdm014), *Topology of words*; [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*


### Equivalence of Long and Compact Free Knots

`PaperLib.KnotTheory.GaussCode.FreeKnot.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/GaussCode/FreeKnot/Equivalence.lean) · 53 public theorems · 31 definitions · 1,021 lines

Formalization of long free knots (`PaperLib.KnotTheory.LongFreeKnot`), oriented compact free knots (`PaperLib.KnotTheory.OrientedFreeKnot`), and unoriented compact free knots (`PaperLib.KnotTheory.FreeKnot`) as quotients of `PaperLib.KnotTheory.LongFreeKnotDiagram` by the equivalence relations generated by the three combinatorial Reidemeister moves (`R1Step`, `R2Step`, `R3Step`), cyclic basepoint shifts, and orientation reversal.

**Main declarations**

- `PaperLib.KnotTheory.LongFreeKnotStep`, `PaperLib.KnotTheory.LongFreeKnotEquiv`, `PaperLib.KnotTheory.longFreeKnotSetoid`: single Reidemeister moves and Reidemeister equivalence on long free-knot chord diagrams, together with congruence under linear concatenation (`append`) and orientation reversal (`reverse`).
- `PaperLib.KnotTheory.LongFreeKnot`: quotient of long free-knot chord diagrams modulo Reidemeister moves, endowed with its connected-sum `Monoid` structure (`1 = unknot`, `(*) = connected sum`) and orientation-reversal anti-involution `PaperLib.KnotTheory.LongFreeKnot.reverse`.
- `PaperLib.KnotTheory.OrientedFreeKnotStep`, `PaperLib.KnotTheory.OrientedFreeKnotEquiv`, `PaperLib.KnotTheory.OrientedFreeKnot`: compact oriented free knots (long moves plus cyclic shift), with reversal `PaperLib.KnotTheory.OrientedFreeKnot.reverse`.
- `PaperLib.KnotTheory.FreeKnotStep`, `PaperLib.KnotTheory.FreeKnotEquiv`, `PaperLib.KnotTheory.FreeKnot`: compact unoriented free knots (long moves plus cyclic shift and reversal), with canonical projections `PaperLib.KnotTheory.LongFreeKnot.toOrientedFreeKnot`, `PaperLib.KnotTheory.OrientedFreeKnot.toFreeKnot`, and `PaperLib.KnotTheory.LongFreeKnot.toFreeKnot`.
- Concrete witnesses: R1 unknotting of the $1$-crossing diagram (`r1Step_empty_oneChord`), R2 unknotting of `PaperLib.KnotTheory.FreeKnotMatching.linkedTwoChord` (`r2Step_empty_linkedTwoChord`), and the R3-plus-R1 unknotting of the $3$-crossing free trefoil (`trefoilMatching`, `trefoil_eq_unknot`).

**Sources**: [Manturov 2010](https://doi.org/10.1070/sm2010v201n05abeh004089), *Parity in knot theory*; [Turaev 2007](https://doi.org/10.1112/plms/pdm014), *Topology of words*; [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*


### Reidemeister Moves and Gaussian Parity Invariance for Free Knots

`PaperLib.KnotTheory.GaussCode.FreeKnot.Reidemeister` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/GaussCode/FreeKnot/Reidemeister.lean) · 54 public theorems · 12 definitions · 1,091 lines

Combinatorial theory of the three Reidemeister moves (R1, R2, R3) on linear free-knot chord diagrams (`TauCeti.PerfectMatching (Fin (2 * n))`) and their fundamental Gaussian chord-parity and chord-linking invariance properties:

1. **First Reidemeister move (`PaperLib.KnotTheory.R1Step`)**: inserting or deleting an isolated adjacent chord `{k, k + 1}` (not crossing infinity). Every R1 chord is even, unlinked with all surviving chords, and preserves pairwise linking, chord parity, and endpoint parity modulo `2` of all surviving chords.
2. **Second Reidemeister move (`PaperLib.KnotTheory.R2Step`)**: inserting or deleting a parallel or antiparallel pair of adjacent chords connecting disjoint adjacent pairs `{u, u + 1}` and `{v, v + 1}`. The two cancelled chords always have the same parity, every surviving chord links with one iff it links with the other, and all surviving chords preserve linking, parity, and endpoint parity modulo `2`.
3. **Third Reidemeister move (`PaperLib.KnotTheory.R3Step`)**: reversing all three pairwise-disjoint adjacent visit pairs `{i, i + 1}`, `{j, j + 1}`, `{k, k + 1}` of a three-chord triangle across all eight strand-orientation combinations. Every chord preserves its parity across the move, the three active chords are either all even or two odd and one even, every outside chord preserves linking with all chords, and every pair of distinct active chords flips its pairwise linking.

**Main declarations**

- `PaperLib.KnotTheory.LongFreeKnotDiagram`, `PaperLib.KnotTheory.LongFreeKnotDiagram.empty`, `PaperLib.KnotTheory.LongFreeKnotDiagram.append`, `PaperLib.KnotTheory.LongFreeKnotDiagram.reverse`, `PaperLib.KnotTheory.LongFreeKnotDiagram.cyclicShift`, `PaperLib.KnotTheory.LongFreeKnotDiagram.reverse_append`.
- `PaperLib.KnotTheory.r1Emb`, `PaperLib.KnotTheory.R1Step`, `PaperLib.KnotTheory.r1Step_iff_forgetPair`, `PaperLib.KnotTheory.isEvenChord_of_val_succ`, `PaperLib.KnotTheory.not_chordLinked_r1Emb`, `PaperLib.KnotTheory.chordLinked_r1Emb_iff`, `PaperLib.KnotTheory.isOddChord_r1Emb_iff`.
- `PaperLib.KnotTheory.r2Emb`, `PaperLib.KnotTheory.R2Step`, `PaperLib.KnotTheory.r2Step_iff_forgetPair`, `PaperLib.KnotTheory.isOddChord_r2_pair_iff`, `PaperLib.KnotTheory.chordLinked_r2_pair_r2Emb_iff`, `PaperLib.KnotTheory.chordLinked_r2Emb_iff`, `PaperLib.KnotTheory.isOddChord_r2Emb_iff`.
- `PaperLib.KnotTheory.r3Perm`, `PaperLib.KnotTheory.R3Step`, `PaperLib.KnotTheory.R3Step.symm`, `PaperLib.KnotTheory.isOddChord_r3Perm_iff`, `PaperLib.KnotTheory.r3_active_parity_dichotomy`, `PaperLib.KnotTheory.chordLinked_r3Perm_of_not_mem`, `PaperLib.KnotTheory.chordLinked_r3Perm_active`.

**Sources**: [Manturov 2010](https://doi.org/10.1070/sm2010v201n05abeh004089), *Parity in knot theory*; [Polyak 2010](https://doi.org/10.4171/qt/10), *Minimal generating sets of Reidemeister moves*


### Base-Column Independence and Diagrammatic Symmetries of Knot Grids

`PaperLib.KnotTheory.GaussCode.Grid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/GaussCode/Grid.lean) · 62 public theorems · 4 definitions · 949 lines

For an $n \times n$ toroidal knot grid diagram `G : TauCeti.GridDiagram n` (`hG : G.IsKnot`), starting the traversal at the $X$-marking of `c₀ : Fin n` produces the based oriented Gauss code `hG.gaussCode c₀` and its oriented planar-diagram code `(hG.gaussCode c₀).toOrientedPDCode`. This module establishes base-column independence (`G.componentPerm` shifts `hG.visitEquiv` by a power of `finRotate`, leaving `(hG.gaussCode c₀).forgetBasepoint` invariant up to crossing relabeling and `(hG.gaussCode c₀).toOrientedPDCode` Reidemeister invariant) together with the exact Gauss-code effects of row reflection, column reflection, coordinate half-turn rotation, and marking exchange.

**Main declarations**

- `TauCeti.GridDiagram.IsKnot.traversalIndex_componentPerm_self`, `TauCeti.GridDiagram.IsKnot.traversalIndex_componentPerm_of_ne`, `TauCeti.GridDiagram.IsKnot.traversalIndex_eq_traversalIndex_componentPerm_add_one`: shift laws for column traversal indices under `G.componentPerm`.
- `TauCeti.GridDiagram.IsKnot.exists_visitEquiv_componentPerm`, `TauCeti.GridDiagram.IsKnot.exists_gaussCode_componentPerm_eq_relabel_rotateBasepoint_pow`, `TauCeti.GridDiagram.IsKnot.exists_gaussCode_eq_relabel_rotateBasepoint_pow`, `TauCeti.GridDiagram.IsKnot.exists_forgetBasepoint_gaussCode_eq_relabel`, `TauCeti.GridDiagram.IsKnot.exists_toOrientedPDCode_gaussCode_eq_relabel`, `TauCeti.GridDiagram.IsKnot.reidemeisterEquiv_toOrientedPDCode_gaussCode`, `TauCeti.GridDiagram.IsKnot.jonesPolynomial_toOrientedPDCode_gaussCode_eq`, `TauCeti.GridDiagram.IsKnot.normalizedKauffmanBracket_toOrientedPDCode_gaussCode_eq`, `TauCeti.GridDiagram.IsKnot.writhe_gaussCode_eq`, `TauCeti.GridDiagram.IsKnot.card_seifertCircle_toOrientedPDCode_gaussCode_eq`: base-column independence of Gauss codes, planar-diagram classes, and knot invariants.
- `TauCeti.GridDiagram.IsKnot.sigma_mk_gaussCode_relabelRows_revPerm`, `TauCeti.GridDiagram.IsKnot.sigma_mk_gaussCode_relabelColumns_revPerm`, `TauCeti.GridDiagram.IsKnot.sigma_mk_gaussCode_rotate`, `TauCeti.GridDiagram.IsKnot.exists_sigma_mk_gaussCode_swapMarkings_eq`, `TauCeti.GridDiagram.writhe_gaussCode_relabelRows_revPerm_torusLink_one_two`, `TauCeti.GridDiagram.writhe_gaussCode_relabelColumns_revPerm_torusLink_one_two`, `TauCeti.GridDiagram.exists_isKnot_writhe_gaussCode_relabelRows_revPerm_ne`: exact Gauss-code symmetry formulas and right-handed $5 \times 5$ trefoil witnesses.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Cromwell 1995](https://doi.org/10.1016/0166-8641(94)00087-j), *Embedding knots and links in an open book I: Basic properties*; [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*


### Chord Interlacing, Even and Alternating Gauss Codes, and Dowker–Thistlethwaite Theory

`PaperLib.KnotTheory.GaussCode.Interlace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/GaussCode/Interlace.lean) · 106 public theorems · 22 definitions · 1,149 lines

This module develops the chord-interlacing circle graph, combinatorial degree–parity theory, alternating traversal laws, and Dowker–Thistlethwaite enumeration for abstract Gauss codes across `BasedOrientedGaussCode`, `OrientedGaussCode`, and `BasedUnorientedGaussCode`.

**Main declarations**

- `TauCeti.BasedOrientedGaussCode.Interlaces`, `interlaces_irrefl`, `interlaceGraph`, `relabelInterlaceIso`, `interlaces_iff_card_filter_Ioo_eq_one`, `interlaceGraph_eq_bot_iff_isNoncrossingMatching`, `TauCeti.OrientedGaussCode.interlaceGraph`, `TauCeti.BasedUnorientedGaussCode.interlaceGraph`.
- `TauCeti.BasedOrientedGaussCode.IsEven`, `odd_val_add_partner_iff_even_degree`, `isEven_iff_forall_even_degree`, `IsAlternating`, `over_eq_of_isAlternating`, `IsAlternating.isEven`, `TauCeti.OrientedGaussCode.IsEven`, `TauCeti.OrientedGaussCode.IsAlternating`, `TauCeti.BasedUnorientedGaussCode.IsEven`, `TauCeti.BasedUnorientedGaussCode.IsAlternating`.
- `TauCeti.BasedOrientedGaussCode.IsEven.dowkerPerm`, `IsEven.evenVisitPerm`, `evenOver`, `ofDowkerData`, `evenGaussCodeEquiv`, `natCard_isEven`, `exists_two_crossing_separation`.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Read & Rosenstiehl 1976](https://openalex.org/W3124227875), *On the Gauss crossing problem*; [Dowker & Thistlethwaite 1983](https://doi.org/10.1016/0166-8641(83)90004-4), *Classification of knot projections*; [Lovász & Marx 1976](https://doi.org/10.1090/s0002-9904-1976-13986-9), *A forbidden substructure characterization of Gauss codes*


### Knotoid Gauss Diagrams: Chord Sides, Degrees, Intersection Indices, and Index Functions

`PaperLib.KnotTheory.GaussCode.KnotoidIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/GaussCode/KnotoidIndex.lean) · 74 public theorems · 28 definitions · 873 lines

This module develops the combinatorial theory of Gauss diagrams of oriented knotoids on top of `TauCeti.BasedOrientedGaussCode`. Cutting the Gauss circle at the leg–head basepoint identifies the traversal with `Fin (2 * n)`.

**Main declarations**

- `KnotTheory.GaussCode.PhaseRing`, `KnotTheory.GaussCode.phaseVar`, `KnotTheory.GaussCode.phaseRingCast`, `KnotTheory.GaussCode.phaseRingInvEquiv`, `KnotTheory.GaussCode.phaseRingEvalOne`.
- `TauCeti.BasedOrientedGaussCode.inInterior`, `TauCeti.BasedOrientedGaussCode.inExterior`, `TauCeti.BasedOrientedGaussCode.isLeadLeft`, `TauCeti.BasedOrientedGaussCode.pointsIntoLead`, `TauCeti.BasedOrientedGaussCode.pointsOutOfLead`, `TauCeti.BasedOrientedGaussCode.pointsRight`, `TauCeti.BasedOrientedGaussCode.pointsLeft`.
- `TauCeti.BasedOrientedGaussCode.degree`, `TauCeti.BasedOrientedGaussCode.intersectionIndex`, `TauCeti.BasedOrientedGaussCode.sum_degree_mul_sign_eq_zero`, `TauCeti.BasedOrientedGaussCode.nthDegree`, `TauCeti.BasedOrientedGaussCode.gIndex`, `TauCeti.BasedOrientedGaussCode.nthGIndex`.

**Sources**: [Gügümcü & Kauffman 2017](https://doi.org/10.1016/j.ejc.2017.06.004), *New invariants of knotoids*; [Turaev 2010](https://doi.org/10.48550/arxiv.1002.4133), *Knotoids*; [Kim, Im & Lee 2018](https://doi.org/10.1142/s0218216518430010), *A family of polynomial invariants for knotoids*; [Kauffman 2013](https://doi.org/10.1142/s0218216513400075), *AN AFFINE INDEX POLYNOMIAL INVARIANT OF VIRTUAL KNOTS*; [Cheng & Gao 2013](https://doi.org/10.1142/s0218216513410022), *A POLYNOMIAL INVARIANT OF VIRTUAL LINKS*; [Cheng 2017](https://doi.org/10.2969/jmsj/06941583), *A transcendental function invariant of virtual knots*; [Henrich 2010](https://doi.org/10.1142/s0218216510007917), *A SEQUENCE OF DEGREE ONE VASSILIEV INVARIANTS FOR VIRTUAL KNOTS*


### Operations and Symmetries of Knotoid Gauss Diagrams

`PaperLib.KnotTheory.GaussCode.KnotoidOperations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/GaussCode/KnotoidOperations.lean) · 89 public theorems · 2 definitions · 896 lines

This module establishes the transformation laws of knotoid Gauss diagram side partitions, degrees, intersection indices, `k`-th degrees, and chord index functions (`degree`, `intersectionIndex`, `gIndex`, `nthDegree`, `nthGIndex`) under:

- Vertical mirror image `D.verticalMirror` (`D.switchAll`);
- Orientation reversal `D.reverse`;
- Crossing relabeling `D.relabel e`;
- Single-crossing change `D.flipCrossing c₀`;
- Diagram concatenation / product `D.append E`.

**Main definitions**

- `TauCeti.BasedOrientedGaussCode.verticalMirror`: vertical mirror reflection reversing every chord direction and negating every crossing sign.
- `TauCeti.BasedOrientedGaussCode.flipCrossing`: single-crossing change reversing the over/under strand assignment and crossing sign at a chosen crossing `c₀`.

**Main results**

- `TauCeti.BasedOrientedGaussCode.degree_verticalMirror`, `TauCeti.BasedOrientedGaussCode.intersectionIndex_verticalMirror`, `TauCeti.BasedOrientedGaussCode.gIndex_verticalMirror`: transformation laws under vertical mirror reflection.
- `TauCeti.BasedOrientedGaussCode.degree_reverse`, `TauCeti.BasedOrientedGaussCode.intersectionIndex_reverse`, `TauCeti.BasedOrientedGaussCode.gIndex_reverse`: transformation laws under orientation reversal.
- `TauCeti.BasedOrientedGaussCode.chordDegree_relabel`, `TauCeti.BasedOrientedGaussCode.intersectionIndex_relabel`, `TauCeti.BasedOrientedGaussCode.gIndex_relabel`, `TauCeti.BasedOrientedGaussCode.nthDegree_relabel`, `TauCeti.BasedOrientedGaussCode.nthGIndex_relabel`: invariance and transport under crossing relabeling.
- `TauCeti.BasedOrientedGaussCode.degree_flipCrossing`, `TauCeti.BasedOrientedGaussCode.intersectionIndex_flipCrossing_self`, `TauCeti.BasedOrientedGaussCode.intersectionIndex_flipCrossing_ne`, `TauCeti.BasedOrientedGaussCode.gIndex_flipCrossing_ne`: transformation laws under a single-crossing change.
- `TauCeti.BasedOrientedGaussCode.degree_append_castAdd`, `TauCeti.BasedOrientedGaussCode.degree_append_natAdd`, `TauCeti.BasedOrientedGaussCode.intersectionIndex_append_castAdd`, `TauCeti.BasedOrientedGaussCode.intersectionIndex_append_natAdd`, `TauCeti.BasedOrientedGaussCode.gIndex_append_castAdd`, `TauCeti.BasedOrientedGaussCode.gIndex_append_natAdd`: restriction laws under diagram concatenation (`append`).

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Linear-Order Cyclic Orbits and Chord-Pair Reduction of Perfect Matchings

`PaperLib.KnotTheory.GaussCode.LinearOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/GaussCode/LinearOrbit.lean) · 68 public theorems · 12 definitions · 1,128 lines

This module develops the cyclic basepoint shift action on perfect matchings of a finite linear order `Fin m` (in particular `Fin (2 * n)`), orbit decomposition and orbit–stabilizer counting, chord-pair deletion (`forgetPair`), the bridge to `TauCeti.BasedOrientedGaussCode.rotateBasepoint`, and the complete classification of the `15` perfect matchings of `Fin 6` (`n = 3`) into `5` cyclic orbits.

**Main declarations**

- `TauCeti.PerfectMatching.cyclicShift`, `cyclicShift_def`, `cyclicShift_val_apply`, `cyclicShiftEquiv`, `cyclicShift_iterate_self`, `cyclicShift_iterate_two_mul`: one-step Fox–Hatcher / basepoint shift on `PerfectMatching (Fin m)`, its equivalence, and periodicity.
- `TauCeti.PerfectMatching.cyclicShiftOrbit`, `mem_cyclicShiftOrbit_iff`, `self_mem_cyclicShiftOrbit`, `disjoint_or_eq_of_cyclicShiftOrbit`, `card_cyclicShiftOrbit_mul_stabilizer`, `card_cyclicShiftOrbit_dvd`: finite cyclic orbits, orbit partition, and orbit–stabilizer divisibility.
- `TauCeti.BasedOrientedGaussCode.partner_rotateBasepoint_eq_cyclicShift`, `partner_rotateBasepoint_pow_eq_cyclicShift_iterate`, `partner_mem_cyclicShiftOrbit_of_forgetBasepoint_eq`: compatibility with Gauss-code basepoint rotation.
- `TauCeti.PerfectMatching.complPairOrderIso`, `complPairOrderEmb`, `forgetPair`, `forgetPair_def`, `complPairOrderEmb_forgetPair_val`, `forgetPair_cyclicShift_last`, `forgetPair_cyclicShift_sub_one`: deleting a matched chord pair via the canonical order isomorphism onto the complement.
- `TauCeti.PerfectMatching.fin6TypeIRep`, `fin6TypeIIRep`, `fin6TypeIIIRep`, `fin6OmittedARep`, `fin6OmittedBRep`, `fin6_cyclicShiftOrbit_classification`, and explicit 6-step visit counts (`1`, `2`, `2`, `3`, `6`): complete classification of the `5` cyclic orbits on `Fin 6` (`6 + 3 + 1 + 2 + 3 = 15`).

**Sources**: [Chmutov, Duzhin & Mostovoy 2012](https://doi.org/10.1017/cbo9781139107846), *Introduction to Vassiliev Knot Invariants*; [Bar-Natan 1995](https://doi.org/10.1016/0040-9383(95)93237-2), *On the Vassiliev knot invariants*; [Goussarov, Polyak & Viro 2000](https://doi.org/10.1016/s0040-9383(99)00054-3), *Finite-type invariants of classical and virtual knots*


### Planar Realizability, Strand Switching, Gauss's Parity Theorem, and Non-Sufficiency

`PaperLib.KnotTheory.GaussCode.Planar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/GaussCode/Planar.lean) · 127 public theorems · 20 definitions · 1,448 lines

This module develops planar realizability for abstract Gauss codes via their canonical oriented planar-diagram conversion `BasedOrientedGaussCode.toOrientedPDCode`, establishes connectedness and the Euler `n + 2` face criterion for `0 < n`, introduces single-crossing (`switchCrossing`) and subset (`switchCrossings`) strand switching alongside the planar-diagram symmetry laws of mirroring, strand switching, and orientation reversal, descends `IsPlanar` and `IsEven` across the full dihedral quotient square, proves **Gauss's 1844 Parity Theorem** (`IsPlanar.isEven`) in Lean with standard axioms via checkerboard dart coloring and spanning-tree contraction of planar ribbon graphs, and establishes the **Gauss–Nagy Non-Sufficiency Theorem** via the `5`-crossing canonical alternating non-planar witness `gaussNagyFiveCrossing`.

**Main declarations**

- `BasedOrientedGaussCode`: `IsPlanar`, `instDecidablePredIsPlanar`, `isPlanar_iff_isPlanarKnot`, `isConnected_toPermutationTriple_toOrientedPDCode`, `isPlanar_iff_faceCount_eq`, `isPlanar_of_zero`, `switchCrossing`, `switchCrossings`, `toPermutationTriple_toOrientedPDCode_switchCrossing`, `toPermutationTriple_toOrientedPDCode_switchCrossings`, `reidemeisterEquiv_toOrientedPDCode_switchAll`, `KnotTheory.GaussCode.visitHalfEdgeRev`, `reidemeisterEquiv_toOrientedPDCode_reverse`, `isPlanar_switchCrossing_iff`, `isPlanar_switchCrossings_iff`, `isPlanar_mirror_iff`, `isPlanar_switchAll_iff`, `isPlanar_reverse_iff`, `isPlanar_relabel_iff`, `isPlanar_rotateBasepoint_iff`, `isPlanar_insertKink_iff`, `IsPlanar.isEven`, `IsPlanar.even_degree`, `not_isPlanar_nonEvenTwoCrossing`, `gaussNagyFiveCrossing`, `not_isPlanar_gaussNagyFiveCrossing`.
- Quotients: `OrientedGaussCode.IsPlanar`, `OrientedGaussCode.IsPlanar.isEven`, `BasedUnorientedGaussCode.IsPlanar`, `BasedUnorientedGaussCode.IsPlanar.isEven`, `UnorientedGaussCode.IsPlanar`, `UnorientedGaussCode.IsEven`, `UnorientedGaussCode.IsPlanar.isEven`.

**Sources**: [Kauffman 1999](https://doi.org/10.1006/eujc.1999.0314), *Virtual knot theory*; [Lovász & Marx 1976](https://doi.org/10.1090/s0002-9904-1976-13986-9), *A forbidden substructure characterization of Gauss codes*; [de Fraysseix & Ossona de Mendez 1999](https://doi.org/10.1007/pl00009461), *On a Characterization of Gauss Codes*; [Carter 1991](https://doi.org/10.1090/s0002-9939-1991-1043406-7), *Classifying Immersed Curves*; [Cairns & Elton 1993](https://doi.org/10.1142/s0218216593000209), *THE PLANARITY PROBLEM FOR SIGNED GAUSS WORDS*; [Dehn 1936](https://doi.org/10.1007/bf02401740), *Über kombinatorische Topologie*; [Rosenstiehl & Tarjan 1984](https://doi.org/10.1016/0196-6774(84)90018-x), *Gauss codes, planar hamiltonian graphs, and stack-sortable permutations*


### Cube-State Hamming Weight, Graded Bracket Euler Characteristic, and Jones–Skein Bridge

`PaperLib.KnotTheory.GaussCode.ResolutionCubeJonesInterop.CubeStateGradedEulerJonesSkeinBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/GaussCode/ResolutionCubeJonesInterop/CubeStateGradedEulerJonesSkeinBridge.lean) · 36 public theorems · 7 definitions · 1,364 lines

This module develops the decategorification bridge between the Khovanov cube of resolutions on planar PD-codes, the unnormalized graded Euler characteristic in `ℤ[T;T⁻¹]`, the Kauffman bracket skein relation, mirror `q ↔ q⁻¹` inversion for the Jones polynomial, and explicit low-crossing computations on the one-crossing unknot (`PDCode.kink` / `OrientedPDCode.positiveKink`) and the two-crossing Hopf link (`BraidWord.closure (n := 2) [(0, 1), (0, 1)]`), all proved under standard Lean axioms.

**Main definitions**

- `KnotTheory.KhovanovSkeinMirrorInterop.cubeHammingWeight`: Hamming weight `#{i | s i = false}` of a Kauffman smoothing state `s : Fin n → Bool`.
- `KnotTheory.KhovanovSkeinMirrorInterop.khovanovBracketEulerChar`: unnormalized graded Euler characteristic `⟨D⟩_q ∈ ℤ[T;T⁻¹]` of the Khovanov bracket complex `D.khovanovBracket hD R`.

**Main results**

- `KnotTheory.KhovanovSkeinMirrorInterop.cubeState_hammingWeight_cohomDeg`: identifies the Hamming weight, cohomological degree, and quantum shift of every cube vertex `PDCode.cubeState S`, paired with mirror degree reversal (`stateCochainDegree_mirror_cubeState`, `stateQuantumShift_mirror_cubeState`).
- `KnotTheory.KhovanovSkeinMirrorInterop.gradedEulerChar_kauffmanBracket_skein`: decategorifies the mapping-cone skein isomorphism `PDCode.khovanovBracketMappingConeIso` into the Laurent polynomial skein identity `⟨D⟩_q = ⟨D₀⟩_q - q ⟨D₁⟩_q`, alongside the state-sum expansion, ring independence, oriented normalization shift, and Kauffman bracket specialization (`eval₂_khovanovBracketEulerChar_eq_kauffmanBracket`).
- `KnotTheory.KhovanovSkeinMirrorInterop.mirrorLink_jonesPoly_qInversion`: unifies `q ↔ q⁻¹` mirror inversion across the unnormalized bracket Euler characteristic, the normalized graded Khovanov Euler characteristic, and the Jones polynomial.
- `KnotTheory.KhovanovSkeinMirrorInterop.unknotCrossing_resolutionCone_compute`: complete resolution-cone computation on the one-crossing positive kink (both smoothings, skein bracket, normalized Euler characteristic, and rational cohomology ranks), followed by explicit skein and chirality computations on the Hopf link.

**Sources**: [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Kauffman 1987](https://doi.org/10.1016/0040-9383(87)90009-7), *State models and the Jones polynomial*; [Jones 1985](https://doi.org/10.1090/s0273-0979-1985-15304-2), *A polynomial invariant for knots via von Neumann algebras*


