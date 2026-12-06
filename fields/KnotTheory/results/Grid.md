# Grid

Area `PaperLib.KnotTheory.Grid` of DeepMind's PaperLib: 7 modules, 456 public theorems, 57 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Bennequin` | 40 | Ozsváth–Szabó–Thurston Grading Formula and Parity-Protected Grid Bennequin Bounds |
| `DisjointUnion` | 79 | Block-Diagonal Disjoint Union of Grid Diagrams and Split-Link State-Sum Vanishing |
| `GridNumber` | 81 | Grid Number, Sharp Planar Crossing Bounds, and Small-Grid Classification |
| `Legendrian` | 94 | Legendrian Front Cusps and Canonical Grid States |
| `PoincareSeries` | 29 | Symmetries and Full Grid-Move Invariance of Stabilized Blocked Grid Homology |
| `SeifertComponentGridInterop/SeifertGraphBridge` | 67 | Seifert Graph Connected Components, Connected-Sum Contraction, Euler Genus, and Knot Grids |
| `Symmetry` | 66 | Symmetries of Grid Links and the Alternating Alexander State Sum |

### Ozsváth–Szabó–Thurston Grading Formula and Parity-Protected Grid Bennequin Bounds

`PaperLib.KnotTheory.Grid.Bennequin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Grid/Bennequin.lean) · 40 public theorems · 3 definitions · 589 lines

Building on the planar writhe, Legendrian corner cusp sets, and canonical northeast grid states in `PaperLib.KnotTheory.Grid.Legendrian`, this module proves the Ozsváth–Szabó–Thurston grading theorem for `G.X` and `G.xPlus`, establishes universal evenness of `G.doubleRotationNumber` to define the integral rotation number `G.rotationNumber`, proves non-torsion criteria and parity-protected grid Bennequin bounds against the concordance invariant `IsKnot.tau`, and evaluates writhe, Thurston–Bennequin number, and rotation number on standard unknot and trefoil grids.

**Main declarations**

- `TauCeti.GridDiagram.maslovXℤ_xPlus`, `TauCeti.GridDiagram.maslovOℤ_oPlus`, `TauCeti.GridDiagram.alexanderTwoℤ_X`, `TauCeti.GridDiagram.alexanderTwoℤ_xPlus`, `TauCeti.GridDiagram.maslovOℤ_X_eq`, `TauCeti.GridDiagram.maslovOℤ_xPlus_eq`, `TauCeti.GridDiagram.even_doubleRotationNumber`, `TauCeti.GridDiagram.rotationNumber`, `TauCeti.GridDiagram.two_mul_rotationNumber`, `TauCeti.GridDiagram.maslovOℤ_X_eq_thurstonBennequin_sub_rotationNumber`, `TauCeti.GridDiagram.maslovOℤ_xPlus_eq_thurstonBennequin_add_rotationNumber`: the Ozsváth–Szabó–Thurston grading theorem and integral rotation number.
- `TauCeti.GridDiagram.X_pow_smul_XPlusClass_ne_zero`, `TauCeti.GridDiagram.IsKnot.X_pow_smul_XPlusClass_ne_zero`, `TauCeti.GridDiagram.IsKnot.alexanderℤ_xPlus_mem_nonTorsionDegrees`, `IsKnot.thurstonBennequin_sub_rotationNumber_le_of_even_unblockedRectangles_X`, `IsKnot.thurstonBennequin_add_rotationNumber_le_of_even_unblockedRectangles_xPlus`, `TauCeti.GridDiagram.IsKnot.thurstonBennequin_add_abs_rotationNumber_le`: non-torsion criteria and parity-protected grid Bennequin bounds.
- `TauCeti.GridDiagram.writhe_unknot`, `TauCeti.GridDiagram.thurstonBennequin_unknot_zero`, `TauCeti.GridDiagram.rotationNumber_unknot_zero`, `TauCeti.GridDiagram.writhe_torusLink_one_two`, `TauCeti.GridDiagram.thurstonBennequin_torusLink_one_two`, `TauCeti.GridDiagram.rotationNumber_torusLink_one_two`, `TauCeti.GridDiagram.thurstonBennequin_add_abs_rotationNumber_torusLink_one_two`: concrete evaluations and Bennequin tightness on `torusLink 1 2`.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Ozsváth, Szabó & Thurston 2008](https://doi.org/10.2140/gt.2008.12.941), *Legendrian knots, transverse knots and combinatorial Floer homology*; [Plamenevskaya 2004](https://doi.org/10.2140/agt.2004.4.399), *Bounds for the Thurston–Bennequin number from Floer homology*; [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*


### Block-Diagonal Disjoint Union of Grid Diagrams and Split-Link State-Sum Vanishing

`PaperLib.KnotTheory.Grid.DisjointUnion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Grid/DisjointUnion.lean) · 79 public theorems · 3 definitions · 965 lines

Placing two grid diagrams in complementary diagonal blocks produces a grid presentation of the distant (split) disjoint union of the links they represent. This module constructs the block-diagonal disjoint union on `TauCeti.GridState`, `TauCeti.GridDiagram`, and `TauCeti.OddComponentGridDiagram`, proves exact additivity of component cycle types, planar crossings, signed crossing sums, Legendrian invariants, and split-state Maslov and Alexander gradings, and shows that the Alexander weight matrix determinant, alternating Alexander state sum, and graded chain and homology Euler characteristics vanish identically on every nontrivial split grid diagram. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.Grid.GridState.disjointUnion`: block-diagonal disjoint union of grid states.
- `PaperLib.KnotTheory.Grid.GridDiagram.disjointUnion`: block-diagonal disjoint union of grid diagrams.
- `PaperLib.KnotTheory.Grid.OddComponentGridDiagram.disjointUnion`: disjoint union packaged as an odd-component grid diagram.

**Main results**

- `PaperLib.KnotTheory.Grid.GridState.pointSet_disjointUnion`, `PaperLib.KnotTheory.Grid.GridState.sign_toPerm_disjointUnion`, `PaperLib.KnotTheory.Grid.GridState.transpose_disjointUnion`, `PaperLib.KnotTheory.Grid.GridState.disjointUnion_inj`: point-set decomposition, sign multiplicativity, transposition compatibility, and injectivity for disjoint unions of grid states.
- `PaperLib.KnotTheory.Grid.GridDiagram.componentCycleType_disjointUnion`, `PaperLib.KnotTheory.Grid.GridDiagram.componentCount_disjointUnion`, `PaperLib.KnotTheory.Grid.GridDiagram.not_isKnot_disjointUnion`: additivity of component cycle types and component counts, and non-knottedness of nontrivial split grid diagrams.
- `PaperLib.KnotTheory.Grid.GridDiagram.crossings_disjointUnion`, `PaperLib.KnotTheory.Grid.GridDiagram.writhe_disjointUnion`, `PaperLib.KnotTheory.Grid.GridDiagram.thurstonBennequin_disjointUnion`, `PaperLib.KnotTheory.Grid.GridDiagram.rotationNumber_disjointUnion`: disjoint block decomposition of planar crossings and Legendrian cusps, and additivity of writhe, Thurston–Bennequin number, and rotation number.
- `PaperLib.KnotTheory.Grid.GridDiagram.maslovOInt_disjointUnion`, `PaperLib.KnotTheory.Grid.GridDiagram.maslovXInt_disjointUnion`, `PaperLib.KnotTheory.Grid.GridDiagram.alexanderTwoInt_disjointUnion`, `PaperLib.KnotTheory.Grid.GridDiagram.maslovO_disjointUnion`, `PaperLib.KnotTheory.Grid.GridDiagram.maslovX_disjointUnion`, `PaperLib.KnotTheory.Grid.GridDiagram.alexander_disjointUnion`: split-state Maslov and Alexander grading additivity formulas.
- `PaperLib.KnotTheory.Grid.GridDiagram.det_weightMatrix_disjointUnion_eq_zero`, `PaperLib.KnotTheory.Grid.GridDiagram.stateSum_disjointUnion_eq_zero`, `PaperLib.KnotTheory.Grid.OddComponentGridDiagram.gradedEulerChar_disjointUnion_eq_zero`, `PaperLib.KnotTheory.Grid.OddComponentGridDiagram.gradedHomologyEulerChar_disjointUnion_eq_zero`, `GridDiagram.exists_isKnot_stateSum_ne_zero_and_disjointUnion_stateSum_eq_zero`: vanishing of the weight-matrix determinant, alternating state sum, and graded Euler characteristics on nontrivial split grid diagrams, together with a concrete separation example.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*; [Manolescu, Ozsváth & Sarkar 2009](https://doi.org/10.4007/annals.2009.169.633), *A combinatorial description of knot Floer homology*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Grid Number, Sharp Planar Crossing Bounds, and Small-Grid Classification

`PaperLib.KnotTheory.Grid.GridNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Grid/GridNumber.lean) · 81 public theorems · 7 definitions · 938 lines

Flags: 1 formalization caveat

Every grid link `L : TauCeti.GridLink` is presented by at least one toroidal grid diagram, so the minimal presenting grid size defines its grid number (arc index) `L.gridNumber : ℕ`. This module develops `GridLink.gridNumber`, sharp columnwise and universal quadratic crossing bounds on `n × n` grid diagrams, and the classification of grid diagrams of sizes `2`, `3`, and (for knots) `4`, together with exact grid and unknotting numbers for the Hopf link and `(2, 2k + 1)` torus knots:

1. **Empty grid link, grid number, symmetry invariance, and sharp component bound**: `GridDiagram.empty` is the unique diagram in `GridDiagram 0`, descending to `GridLink.empty`. `GridLink.gridNumber` is invariant under `transpose`, `reverse`, `rotate`, and `mirror`, never takes the value `1`, vanishes iff `L = GridLink.empty` (`L.componentCount = 0`), and satisfies `2 * L.componentCount ≤ L.gridNumber` lifted from `2 * G.componentCount ≤ n`.
2. **Sharp planar crossing bounds and extremal bipartite diagrams**: each column `c : Fin n` satisfies `(G.columnCrossings c).card ≤ min (min (2 * c) (2 * (n - 1 - c))) (n - 2)` and vanishes on boundary columns and rows, summing to `G.crossings.card ≤ n * (n - 2) / 2`. For every even size `2 * m`, `GridDiagram.bipartite m` achieves `(bipartite m).crossings.card = 2 * m * (m - 1)`.
3. **Small-grid classification and exact torus-link invariants**: every `G : GridDiagram 2`, every `G : GridDiagram 3`, and every knot `G : GridDiagram 4` moves to `unknot 0`. Hence `L.gridNumber = 2 ↔ L = GridLink.unknot`, `L.gridNumber ≠ 3`, nontrivial links have `4 ≤ L.gridNumber` (realized by `(torusLink 1 1).toGridLink`), and nontrivial knots have `5 ≤ L.gridNumber`. On `(torusLink 1 (2 * k)).toGridLink`, `τ = -k` over characteristic-`2` fields separates all members, yielding `5 ≤ gridNumber ≤ 2 * k + 3` and `1 ≤ unknottingNumber ≤ k` for `1 ≤ k`, and `gridNumber = 5`, `unknottingNumber = 1` at `k = 1`.

**Main declarations**

- `TauCeti.GridDiagram.empty`, `TauCeti.GridDiagram.instUniqueZero`, `TauCeti.GridLink.empty`: the unique size-`0` grid diagram and empty grid link.
- `TauCeti.GridLink.gridNumber`, `TauCeti.GridLink.exists_gridDiagram_gridNumber`, `TauCeti.GridLink.gridNumber_toGridLink_le`, `TauCeti.GridLink.gridNumber_le_iff`, `TauCeti.GridLink.gridNumber_eq_iff`, `TauCeti.GridLink.gridNumber_transpose`, `TauCeti.GridLink.gridNumber_reverse`, `TauCeti.GridLink.gridNumber_rotate`, `TauCeti.GridLink.gridNumber_mirror`, `TauCeti.GridLink.gridNumber_ne_one`, `TauCeti.GridLink.gridNumber_eq_zero_iff`, `TauCeti.GridDiagram.two_mul_componentCount_le`, `TauCeti.GridLink.two_mul_componentCount_le_gridNumber`: minimal grid size, symmetries, and sharp component-count bounds.
- `TauCeti.GridDiagram.columnCrossings`, `TauCeti.GridDiagram.sum_card_columnCrossings`, `TauCeti.GridDiagram.card_columnCrossings_le`, `TauCeti.GridDiagram.card_crossings_le`, `TauCeti.GridDiagram.bipartite`, `TauCeti.GridDiagram.card_crossings_bipartite`: columnwise and quadratic crossing bounds and extremal even-size bipartite diagrams.
- `TauCeti.GridDiagram.movesTo_unknot_of_two`, `TauCeti.GridDiagram.isKnot_of_three`, `TauCeti.GridDiagram.movesTo_unknot_of_three`, `TauCeti.GridDiagram.IsKnot.movesTo_unknot_of_four`, `TauCeti.GridLink.gridNumber_unknot`, `TauCeti.GridLink.gridNumber_eq_two_iff`, `TauCeti.GridLink.gridNumber_ne_three`, `TauCeti.GridLink.four_le_gridNumber_of_ne_empty_of_ne_unknot`, `TauCeti.GridLink.IsKnot.five_le_gridNumber_of_ne_unknot`: small-grid unknot classification and universal lower bounds on grid number.
- `TauCeti.GridLink.gridNumber_toGridLink_torusLink_one_one`, `TauCeti.GridLink.unknottingNumber_toGridLink_torusLink_one_two_mul_mem_Icc`, `TauCeti.GridLink.gridNumber_toGridLink_torusLink_one_two`: exact grid numbers and unknotting bounds for the Hopf link, `(2, 2k + 1)` torus knots, and the trefoil knot.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Cromwell 1995](https://doi.org/10.1016/0166-8641(94)00087-j), *Embedding knots and links in an open book I: Basic properties*; [Bae & Park 2000](https://doi.org/10.1017/s0305004100004576), *An upper bound of arc index of links*; [Sarkar 2011](https://doi.org/10.4310/mrl.2011.v18.n6.a13), *Grid diagrams and the Ozsváth-Szabó tau-invariant*; [Dynnikov 2006](https://doi.org/10.4064/fm190-0-3), *Arc-presentations of links: Monotonic simplification*


### Legendrian Front Cusps and Canonical Grid States

`PaperLib.KnotTheory.Grid.Legendrian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Grid/Legendrian.lean) · 94 public theorems · 15 definitions · 734 lines

Rotating the rectilinear planar diagram of an $n \times n$ toroidal grid diagram `G : TauCeti.GridDiagram n` counterclockwise by $\pi / 4$ and smoothing northeast and southwest corners into horizontal cusps produces the front projection of an oriented Legendrian link in standard contact $\mathbb{R}^3$. Because negative-slope front strands cross over positive-slope front strands, every planar crossing changes sign relative to the vertical-over-horizontal grid projection, so the Legendrian front represents the mirror of the planar grid diagram.

**Main declarations**

- `TauCeti.GridDiagram.writhe`, `TauCeti.GridDiagram.isCrossing_transpose`, `TauCeti.GridDiagram.crossings_transpose`, `TauCeti.GridDiagram.crossingSign_transpose`, `TauCeti.GridDiagram.writhe_relabelRows_revPerm`, `TauCeti.GridDiagram.writhe_relabelColumns_revPerm`, `TauCeti.GridDiagram.writhe_transpose`, `TauCeti.GridDiagram.writhe_rotate`, `TauCeti.GridDiagram.writhe_swapMarkings`, `TauCeti.GridDiagram.IsKnot.writhe_gaussCode_eq_writhe`: planar writhe of general link grids, symmetries, and agreement with Gauss-code writhe on knot grids.
- `TauCeti.GridDiagram.IsNEOCorner`, `TauCeti.GridDiagram.neOCorners`, `TauCeti.GridDiagram.IsNEXCorner`, `TauCeti.GridDiagram.neXCorners`, `TauCeti.GridDiagram.IsSWOCorner`, `TauCeti.GridDiagram.swOCorners`, `TauCeti.GridDiagram.IsSWXCorner`, `TauCeti.GridDiagram.swXCorners`, `TauCeti.GridDiagram.thurstonBennequin`, `TauCeti.GridDiagram.doubleRotationNumber`, `TauCeti.GridDiagram.card_neOCorners_add_card_neXCorners`: Legendrian front corner cusp sets, classical Legendrian invariants, cusp balance, and dihedral symmetries.
- `TauCeti.GridDiagram.xPlus`, `TauCeti.GridDiagram.oPlus`, `TauCeti.GridDiagram.halfTurn_rotate_X`, `TauCeti.GridDiagram.XPlusCycle`, `TauCeti.GridDiagram.XPlusClass`, `TauCeti.GridDiagram.unblockedHomologyRotateEquiv_symm_XMarkingClass`: canonical northeast grid states, torus half-turn transport, and unblocked grid homology classes.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*; [Ozsváth, Szabó & Thurston 2008](https://doi.org/10.2140/gt.2008.12.941), *Legendrian knots, transverse knots and combinatorial Floer homology*


### Symmetries and Full Grid-Move Invariance of Stabilized Blocked Grid Homology

`PaperLib.KnotTheory.Grid.PoincareSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Grid/PoincareSeries.lean) · 29 public theorems · 3 definitions · 581 lines

For grid diagrams with an odd number of link components (`TauCeti.OddComponentGridDiagram`), fully blocked grid homology over `ZMod 2` carries an internal `(M_O, A)` bigrading with Poincaré series `TauCeti.OddComponentGridDiagram.bigradedFullyBlockedHomologyPoincareSeries : TauCeti.Bigraded.Series`. This module proves that cyclic row and column shifts, diagonal transposition, coordinate half-turn rotation, and elementary row or column commutations preserve the unstabilized bigraded Poincaré series, whereas every elementary stabilization (of either marking type and in any local corner) multiplies it by `TauCeti.Bigraded.W`. Consequently, arbitrary sequences of grid moves preserve the `⊗ W`-stable class and its unique `W`-indivisible representative `TauCeti.Bigraded.reducedRep`, descending to a move-invariant bigraded series `PaperLib.KnotTheory.Grid.GridLink.reducedFullyBlockedPoincareSeries` on `TauCeti.GridLink`.

**Main definitions**

- `PaperLib.KnotTheory.Grid.GridChain.halfTurnEquiv`: the `R`-linear automorphism on `TauCeti.GridChain R n` induced by `TauCeti.GridState.halfTurn`.
- `PaperLib.KnotTheory.Grid.GridLink.reducedFullyBlockedPoincareSeries`: the canonical `W`-reduced fully blocked Poincaré series on `TauCeti.GridLink` (vanishing when the component count is not odd).

**Main results**

- Under `namespace PaperLib.KnotTheory.Grid`:
- `GridDiagram.fullyBlockedRectangleCount_rotate_halfTurn`, `GridDiagram.fullyBlockedDifferential_rotate_apply`: half-turn chain intertwining of the fully blocked differential over `ZMod 2`.
- `OddComponentGridDiagram.bigradedFullyBlockedHomologyPoincareSeries_relabelRows_finRotate`, `OddComponentGridDiagram.bigradedFullyBlockedHomologyPoincareSeries_relabelColumns_finRotate`, `OddComponentGridDiagram.bigradedFullyBlockedHomologyPoincareSeries_transpose`, `OddComponentGridDiagram.bigradedFullyBlockedHomologyPoincareSeries_rotate`, `OddComponentGridDiagram.bigradedFullyBlockedHomologyPoincareSeries_eq_of_isRowCommutation`, `OddComponentGridDiagram.bigradedFullyBlockedHomologyPoincareSeries_eq_of_isCommutation`, `OddComponentGridDiagram.bigradedFullyBlockedHomologyPoincareSeries_eq_of_commutationMovesTo`: invariance of the unstabilized fully blocked Poincaré series under size-preserving symmetries and commutations.
- `OddComponentGridDiagram.bigradedFullyBlockedHomologyPoincareSeries_stabilizeX_succ`, `OddComponentGridDiagram.bigradedFullyBlockedHomologyPoincareSeries_eq_mul_W_of_isStabilization`, `OddComponentGridDiagram.isStablyEquiv_bigradedFullyBlockedHomologyPoincareSeries_of_isMove`, `OddComponentGridDiagram.isStablyEquiv_bigradedFullyBlockedHomologyPoincareSeries_of_movesTo`, `OddComponentGridDiagram.stableMk_bigradedFullyBlockedHomologyPoincareSeries_eq_of_movesTo`, `OddComponentGridDiagram.reducedRep_bigradedFullyBlockedHomologyPoincareSeries_eq_of_movesTo`: stabilization factor `W` and full grid-move invariance of the stable class and canonical `W`-reduced representative.
- `GridLink.reducedFullyBlockedPoincareSeries_toGridLink_odd`, `GridLink.reducedFullyBlockedPoincareSeries_toGridLink_of_odd`, `GridLink.reducedFullyBlockedPoincareSeries_toGridLink_of_isKnot`, `GridLink.reducedFullyBlockedPoincareSeries_toGridLink_of_not_odd`, `GridLink.reducedFullyBlockedPoincareSeries_eq_zero_of_not_odd`, `GridLink.reducedFullyBlockedPoincareSeries_eq_zero_of_even`, `GridLink.isReduced_reducedFullyBlockedPoincareSeries`, `GridLink.reducedFullyBlockedPoincareSeries_transpose`, `GridLink.reducedFullyBlockedPoincareSeries_rotate`, `GridLink.reducedFullyBlockedPoincareSeries_unknot`, `GridLink.reducedFullyBlockedPoincareSeries_torusLink_one_one`: quotient descent to `TauCeti.GridLink`, symmetry invariance, and evaluation on the unknot and Hopf grid link.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*


### Seifert Graph Connected Components, Connected-Sum Contraction, Euler Genus, and Knot Grids

`PaperLib.KnotTheory.Grid.SeifertComponentGridInterop.SeifertGraphBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Grid/SeifertComponentGridInterop/SeifertGraphBridge.lean) · 67 public theorems · 20 definitions · 1,388 lines

Flags: 1 formalization caveat

This module bridges half-edge Seifert smoothing graphs, Seifert graph connected components, the combinatorial Seifert surface Euler characteristic and genus identity `2 g(Σ) = c - s + 2 - |L|`, disjoint union and connected-sum `+1` contraction laws for planar diagram codes and closed braids, and base-column and rotation invariance of Seifert graphs and genera for oriented knot grid diagrams. All results rely only on standard Lean axioms.

**Main declarations**

- Smoothing graph & counts: `seifertSmoothingGraph`, `seifertSmoothingGraphComponentEquiv`, `seifertCircles_card_connectedComponents`.
- Disjoint union: `seifertGraphDisjointUnionEquiv`, `seifertGraph_sumEquiv_disjointUnion`, `posSeifertGraphDisjointUnionEquiv`, `negSeifertGraphDisjointUnionEquiv`, `seifertCircleBotDisjointUnionEquiv`, `seifertSmoothingGraphDisjointUnionEquiv`, `seifertCircleCount_disjointUnion_add`, `seifertComponentCount_disjointUnion_add`.
- Seifert Euler characteristic & genus: `seifertCircleCount_add_componentCount_le`, `seifertSurfaceEulerChar`, `seifertSurfaceGenus`, `seifertGenus_from_crossings_and_circles`, `seifertSurfaceGenus_disjointUnion`, `seifertSurfaceGenus_connectedSumPDCode`.
- Connected sum (`+1` contraction): `connectedSumPDCode`, `seifertCircleCount_connectedSumPDCode`, `componentCount_connectedSumPDCode`, `seifertComponentCount_connectedSumPDCode`, `connected_seifertGraph_connectedSumPDCode`, `seifertCircleCount_braidClosure_connectedSum`.
- Oriented knot grid diagrams & benchmarks: `gridOrientedPDCode`, `gridSeifertGraph`, `gridSeifertCircleCount`, `gridSeifertComponentCount`, `gridSeifertGenus`, `gridSeifertGenus_from_crossings_and_circles`, `gridSeifertGenus_rotate`, and witnesses on `unknot`, `positiveKink`, `rightHandedTrefoilPDCode`, connected sums, disjoint unions, and `torusLink 1 2`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Seifert 1935](https://doi.org/10.1007/bf01448044), *Über das Geschlecht von Knoten*; [Yamada 1987](https://doi.org/10.1007/bf01389082), *The minimal number of Seifert circles equals the braid index of a link*; [Cromwell 1989](https://doi.org/10.1112/jlms/s2-39.3.535), *Homogeneous links*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Symmetries of Grid Links and the Alternating Alexander State Sum

`PaperLib.KnotTheory.Grid.Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Grid/Symmetry.lean) · 66 public theorems · 6 definitions · 948 lines

This module develops the dihedral and orientation symmetries of toroidal grid diagrams across grid moves together with the symmetry identities of the alternating Alexander state sum:

1. **Descent of orientation reversal, half-turn rotation, and planar mirroring to `GridLink`**: marking exchange (`swapMarkings`), row reflection (`relabelRows Fin.revPerm`), column reflection (`relabelColumns Fin.revPerm`), and coordinate half-turn rotation (`rotate`) carry every elementary grid move to a finite sequence of grid moves, hence preserve and reflect move equivalence (`MovesTo`) and descend to `GridLink.reverse`, `GridLink.rotate`, and `GridLink.mirror` (with equivalences `reverseEquiv`, `rotateEquiv`, `mirrorEquiv`), fixing `GridLink.unknot`, preserving `componentCount` and `IsKnot`, satisfying their dihedral commutation laws, and preserving `τ` under `rotate` and `transpose`.
2. **Symmetries of the alternating Alexander state sum**: cyclic shifts, diagonal transposition, and half-turn rotation fix `GridDiagram.stateSum`, whereas marking exchange transforms `G.stateSum` by `LaurentPolynomial.invert` up to `((n : ℤ) + G.componentCount).negOnePow` and `T (-2 * ((n : ℤ) - 1))` (`stateSum_swapMarkings`), specializing on odd-component diagrams to `((n : ℤ) - 1).negOnePow` (`stateSum_swapMarkings_of_odd_componentCount`) and witnessed to require the component-count parity factor on `torusLink 1 1`.

**Main declarations**

- `TauCeti.GridDiagram.MovesTo.swapMarkings`, `TauCeti.GridDiagram.movesTo_swapMarkings`, `TauCeti.GridDiagram.MovesTo.relabelRows_revPerm`, `TauCeti.GridDiagram.movesTo_relabelRows_revPerm`, `TauCeti.GridDiagram.MovesTo.relabelColumns_revPerm`, `TauCeti.GridDiagram.movesTo_relabelColumns_revPerm`, `TauCeti.GridDiagram.MovesTo.rotate`, `TauCeti.GridDiagram.movesTo_rotate`: preservation and reflection of `MovesTo` under marking exchange, row/column reflections, and half-turn rotation.
- `TauCeti.GridLink.reverse`, `TauCeti.GridLink.reverseEquiv`, `TauCeti.GridLink.rotate`, `TauCeti.GridLink.rotateEquiv`, `TauCeti.GridLink.mirror`, `TauCeti.GridLink.mirrorEquiv`, `TauCeti.GridLink.IsKnot.tau_rotate`: quotient involutions on `GridLink`, dihedral commutation laws, and concordance invariance.
- `TauCeti.GridDiagram.stateSum_relabelRows_finRotate`, `TauCeti.GridDiagram.stateSum_relabelColumns_finRotate`, `TauCeti.GridDiagram.stateSum_transpose`, `TauCeti.GridDiagram.stateSum_rotate`, `TauCeti.GridDiagram.stateSum_swapMarkings`, `TauCeti.GridDiagram.stateSum_swapMarkings_of_odd_componentCount`, `TauCeti.GridDiagram.stateSum_torusLink_one_one`, `TauCeti.GridDiagram.stateSum_swapMarkings_ne_negOnePow_sub_one_smul_torusLink_one_one`: state-sum symmetries and Hopf-link parity sharpness witness.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Cromwell 1995](https://doi.org/10.1016/0166-8641(94)00087-j), *Embedding knots and links in an open book I: Basic properties*; [Manolescu, Ozsváth & Sarkar 2009](https://doi.org/10.4007/annals.2009.169.633), *A combinatorial description of knot Floer homology*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*; [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.615), *Knot Floer homology and the four-ball genus*


