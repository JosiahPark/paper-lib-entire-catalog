# Legendrian

Area `PaperLib.KnotTheory.Legendrian` of DeepMind's PaperLib: 14 modules, 466 public theorems, 182 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FilteredGridDottedCobInterop/FilteredCobordismBridge` | 91 | Filtered Grid Complex, Associated Graded, and Dotted One-Cobordism Arc Bridge |
| `FrontThurstonBennequin/FrontDiagramInvariants` | 92 | Legendrian Front Diagrams, Reidemeister Moves, and Classical Invariants |
| `FrontThurstonBennequin/LegendrianNormalRulings` | 57 | Chekanov–Pushkar Normal Rulings, Stabilization Obstruction, and Front Witnesses |
| `FrontThurstonBennequin/LegendrianSeifertBennequin` | 31 | Link Components, Odd-Parity Identity, and Seifert Bennequin Bound |
| `FrontThurstonBennequin/LegendrianStabilizationBounds` | 56 | Iterated Stabilizations, Kauffman Front Bounds, and Concrete Legendrian Classification |
| `FrontThurstonBennequin/NormalRulingBennequin` | 5 | Rotation Vanishing, Switch-Count Parity, and Normal-Ruling Bennequin Bounds |
| `FrontThurstonBennequin/NormalRulingInvariance` | 9 | Legendrian Reidemeister Invariance of Chekanov–Pushkar Normal Rulings |
| `FrontThurstonBennequin/NormalRulingMoves` | 5 | Local Legendrian Reidemeister Moves LR1 and LR2 on Normal Rulings |
| `GridJReducedKhovanovInterop/TransposeKhovanovBridge` | 49 | Grid `J`-Function, Diagonal Transpose Duality, and Reduced Khovanov–Jones Bridge |
| `ThurstonBennequinRuling/LegendrianFrontBennequin` | 17 | Contact Front Crossing Order, Seifert Permutations, and Strong Front Bennequin Bounds |
| `ThurstonBennequinRuling/LegendrianFrontPairing` | 13 | Planar Non-Crossing Opposite-Direction Pairings and Right-Cusp Splicing |
| `ThurstonBennequinRuling/LegendrianFrontParity` | 8 | Legendrian Knot Parity on Slice-by-Slice Front Diagrams |
| `ThurstonBennequinRuling/LegendrianFrontRuling` | 30 | Legendrian Maslov Potentials, Planar Reidemeister Invariance, and Graded Normal Rulings |
| `ThurstonBennequinRuling/LegendrianGridParity` | 3 | Legendrian Parity on Canonical Grid Diagrams |

### Filtered Grid Complex, Associated Graded, and Dotted One-Cobordism Arc Bridge

`PaperLib.KnotTheory.Legendrian.FilteredGridDottedCobInterop.FilteredCobordismBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/FilteredGridDottedCobInterop/FilteredCobordismBridge.lean) · 91 public theorems · 15 definitions · 1,413 lines

Bridge between dotted 1-cobordisms (`PaperLib.DottedCobordism.CobOne`, `PowerSeriesEval`), Alexander-filtered and unblocked grid complexes, one-variable `V_i = 0` specializations, and dotted `U`-actions under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`cobOne_arcInvolution_fixedPointFree_simp`, `cobOne_isTwoArc_iff_not_isOneArc`, `cobOne_arc_inv_apply`, `cobOne_even_add_of_forall_not_isOneArc`, `cobOne_exists_isOneArc_of_odd`, `cobOne_id_not_isOneArc`, `cobOne_id_isTwoArc`, `cobOne_id_fixedPointFree`, `cobOne_oneArc_isOneArc`, `cobOne_refl_isOneArc_iff`, `cobOne_refl_isTwoArc_iff`, `cobOne_refl_fixedPointFree_iff`, `cobOneAddArcDots`, `cobOneAddArcDots_def`, `cobOneAddArcDots_arc`, `cobOneAddArcDots_closedIntervals`, `cobOneAddArcDots_closedCircles`, `cobOneAddArcDots_dots_apply`, `cobOneAddArcDots_dots_self`, `cobOneAddArcDots_dots_arc`, `cobOneAddArcDots_arc_eq`, `cobOneAddArcDots_zero`, `cobOneAddArcDots_add`, `cobOne_refl_addArcDots`, `cobOneAddArcDots_oneArc`, `cobOneAddArcDots_twoOneArcs_zero`, `cobOneAddArcDots_twoOneArcs_one`, `cobOneAddArcDots_dottedCup`, `cobOne_trace_dottedCup_dottedCup`, `cobOne_trace_twoOneArcs_twoOneArcs`, `powerSeriesEval_trace_oneArc_addArcDots`, `powerSeriesEval_trace_twoOneArcs_dottedCup`, `powerSeriesEval_trace_dottedCup_dottedCup`, `powerSeriesEval_trace_twoOneArcs_twoOneArcs`, `cobOne_zero_two_open_cases`, `cobAlpha_neckCutting_zero`, `cobAlpha_neckCutting_linear`, `gradedFilteredComplex_d_sq_eq_zero`, `alexanderFiltrationComplex_d_sq_eq_zero`, `alexanderFiltrationComplexMap_comm_d` …

**Literature-linked results**

- *theorem, close match* — Dot-insertion operators and algebraic Bar-Natan neck-cutting relations on 1-manifold cobordism spaces. (3 declarations; Bar-Natan 2005)
- *theorem, close match* — Filtered grid complex d^2 = 0, associated-graded identification, short exact sequences, V_i = 0 reduction, and compatibility with dotted-cobordism U-actions. (8 declarations; Ozsváth, Stipsicz & Szabó 2015; Manolescu, Ozsváth, Szabó & Thurston 2007; Ozsváth, Szabó & Thurston 2008)

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*; [Ozsváth, Szabó & Thurston 2008](https://doi.org/10.2140/gt.2008.12.941), *Legendrian knots, transverse knots and combinatorial Floer homology*; [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*


### Legendrian Front Diagrams, Reidemeister Moves, and Classical Invariants

`PaperLib.KnotTheory.Legendrian.FrontThurstonBennequin.FrontDiagramInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/FrontThurstonBennequin/FrontDiagramInvariants.lean) · 92 public theorems · 36 definitions · 1,008 lines

This module develops the combinatorial foundation of oriented Legendrian front diagrams in $(\mathbb{R}^3, \xi_{\mathrm{std}})$ under standard Lean axioms, including:

- Front strand orientations (`FrontStrandDir`), front events (`FrontEvent`), slice transitions (`stepFrontSlice`, `runFrontEvents`), and well-formed diagrams (`LegendrianFrontDiagram`).
- Classical Legendrian invariants (`frontWrithe`, `thurstonBennequinNumber`, `rotationNumber`) and the Kauffman front upper bound `thurstonBennequinNumber_le_crossing_sub_rightCusp`.
- Legendrian Reidemeister moves (`LegendrianReidemeisterMove` for LR1, LR2, LR3), front isotopy (`LegendrianFrontIsotopic`), invariance of `(tb, rot)` (`tb_rot_legendrianReidemeister_inv`, `tb_rot_legendrianFrontIsotopic_inv`), and positive/negative cusp stabilizations (`posStabilize`, `negStabilize`, `tb_rot_posStabilize`, `tb_rot_negStabilize`).

**Public declarations** (extracted from source; the module docstring lists none)

`FrontStrandDir`, `FrontStrandDir.flip`, `FrontStrandDir.flip_right`, `FrontStrandDir.flip_left`, `FrontStrandDir.flip_flip`, `FrontEvent`, `frontLeftPair`, `frontLeftPair_def`, `frontLeftPair_true`, `frontLeftPair_false`, `frontRightPair`, `frontRightPair_def`, `frontRightPair_true`, `frontRightPair_false`, `frontLeftPair_length`, `frontRightPair_length`, `frontCrossingSign`, `frontCrossingSign_def`, `frontCrossingSign_self`, `frontCrossingSign_right_left`, `frontCrossingSign_left_right`, `frontCrossingSign_flip`, `stepFrontSlice`, `stepFrontSlice_leftCusp`, `stepFrontSlice_rightCusp`, `stepFrontSlice_crossing`, `runFrontEvents`, `runFrontEvents_nil`, `runFrontEvents_cons`, `runFrontEvents_append`, `runFrontEvents_append_some`, `LegendrianFrontDiagram`, `LegendrianFrontDiagram.sliceAt`, `LegendrianFrontDiagram.sliceAt_def`, `runFrontEvents_prefix_isSome`, `LegendrianFrontDiagram.runFrontEvents_take`, `frontWritheAux`, `frontWritheAux_nil`, `frontWritheAux_cons`, `frontWritheAux_cons_leftCusp` …

**Literature-linked results**

- *theorem, exact match* — Defines Legendrian front diagrams, tb, rot, Legendrian Reidemeister isotopy, and zig-zag stabilizations S_+ and S_-. (7 declarations; Geiges 2008; Etnyre 2005)
- *theorem, exact match* — Reidemeister invariance of (tb, rot) and stabilization effect tb |-> tb - 1, rot |-> rot ± 1. (5 declarations; Geiges 2008; Etnyre 2005)

**Sources**: [Geiges 2008](https://doi.org/10.1017/cbo9780511611438), *An Introduction to Contact Topology*; [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*; [Bennequin 1983](https://openalex.org/W6981580775), *Entrelacements et équations de Pfaff*


### Chekanov–Pushkar Normal Rulings, Stabilization Obstruction, and Front Witnesses

`PaperLib.KnotTheory.Legendrian.FrontThurstonBennequin.LegendrianNormalRulings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/FrontThurstonBennequin/LegendrianNormalRulings.lean) · 57 public theorems · 28 definitions · 1,061 lines

Flags: 2 formalization caveats

This module develops ungraded, oriented (2-graded), and Maslov-graded Chekanov–Pushkar / Fuchs–Rutherford normal rulings of oriented Legendrian front diagrams under standard Lean axioms, building on `FrontDiagramInvariants` and `LegendrianSeifertBennequin`:

- Canonical slice pairings (`SlicePairing`, `pairingLeftCusp`, `pairingRightCusp`, `pairingPass`), the Chekanov–Pushkar normality predicate (`isNormalSwitch`), ungraded and oriented normal rulings (`IsNormalRuling`, `IsOrientedNormalRuling`), Maslov potentials (`FrontMaslovPotential`, `IsMaslovGradedNormalRuling`), and ruling polynomial enumeration (`orientedNormalRulings`, `orientedNormalRulingCount`, `orientedRulingPolyCoeff`).
- Slice-pairing preservation across left cusps, right cusps, and crossing steps.
- The Chekanov–Pushkar stabilization obstruction (`not_isNormalRuling_posStabilize`, `not_isNormalRuling_negStabilize`, vanishing of normal ruling counts under stabilization).
- Concrete non-degenerate witnesses: `standardUnknotFront`, `maxTbRightTrefoilFront`, `posStabilizedUnknotFront`, and `negStabilizedUnknotFront`.

**Public declarations** (extracted from source; the module docstring lists none)

`SlicePairing`, `slicePairing_def`, `slicePairing_nil`, `isNormalSwitch`, `isNormalSwitch_def`, `pairingLeftCusp`, `pairingLeftCusp_def`, `pairingRightCusp`, `pairingRightCusp_def`, `pairingPass`, `pairingPass_def`, `stepCrossingPairing`, `stepCrossingPairing_def`, `runNormalRuling`, `runNormalRuling_nil_nil`, `runNormalRuling_nil_cons`, `runNormalRuling_leftCusp`, `runNormalRuling_rightCusp`, `runNormalRuling_crossing_nil`, `runNormalRuling_crossing_cons`, `IsNormalRuling`, `IsOrientedNormalRuling`, `isNormalRuling_def`, `isOrientedNormalRuling_def`, `IsOrientedNormalRuling.isNormalRuling`, `runMaslov`, `FrontMaslovPotential`, `runMaslovNormalRuling`, `IsMaslovGradedNormalRuling`, `isMaslovGradedNormalRuling_def`, `IsMaslovGradedNormalRuling.isOrientedNormalRuling`, `rulingSwitchCount`, `rulingSwitchCount_def`, `rulingSwitchCount_nil`, `rulingSwitchCount_cons`, `rulingSwitchCount_append`, `rulingEulerDiff`, `rulingEulerDiff_def`, `rulingGenus`, `rulingGenus_def` …

**Literature-linked results**

- *theorem, exact match* — Defines normal, oriented, and Maslov-graded rulings and ruling polynomial coefficients; rulingGenus uses totalized integer division by 2 even on disconnected links or invalid switch schedules. (9 declarations; Chekanov & Pushkar' 2005; Rutherford 2006)
- *theorem, narrower than source* — Obstruction to normal rulings on stabilized fronts and explicit ruling/tb/rot witnesses for the unknot and right-handed trefoil. (7 declarations; Chekanov & Pushkar' 2005; Fuchs 2003; Rutherford 2006)

**Sources**: [Chekanov & Pushkar' 2005](https://doi.org/10.1070/rm2005v060n01abeh000808), *Combinatorics of fronts of Legendrian links and the Arnol'd 4-conjectures*; [Rutherford 2006](https://doi.org/10.1155/imrn/2006/78591), *The Thurston-Bennequin number, Kauffman polynomial, and ruling invariants of a Legendrian link: The Fuchs conjecture and beyond*; [Fuchs 2003](https://doi.org/10.1016/s0393-0440(01)00013-4), *Chekanov–Eliashberg invariant of Legendrian knots: existence of augmentations*; [Ng & Sabloff 2006](https://doi.org/10.2140/pjm.2006.224.141), *The correspondence between augmentations and rulings for Legendrian knots*; [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*


### Link Components, Odd-Parity Identity, and Seifert Bennequin Bound

`PaperLib.KnotTheory.Legendrian.FrontThurstonBennequin.LegendrianSeifertBennequin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/FrontThurstonBennequin/LegendrianSeifertBennequin.lean) · 31 public theorems · 19 definitions · 1,261 lines

Flags: 2 formalization caveats

This module develops open-arc link component counts, the odd-parity identity, and the oriented Seifert front-resolution Bennequin bound for Legendrian front diagrams under standard Lean axioms, building on `FrontDiagramInvariants` (Chekanov–Pushkar normal rulings are developed in the companion module):

- Exact link component counts (`frontComponentCount`) via left-to-right open-arc matching (`shiftUp2`, `unshift2`, `swapAdj`, `stepArcs`, `runArcs`).
- The odd-parity identity `tb_add_rot_odd_parity` showing that `tb(D) + rot(D)` is odd for every Legendrian knot (`frontComponentCount D = 1`).
- Crossing-free oriented Seifert front resolutions (`orientedResolutionEvents`, `orientedResolution`, `seifertCircleCount`, `seifertFrontGenus`) and the Seifert Bennequin upper bound in circle form (`tb_add_abs_rot_le_seifert`) and genus form (`two_mul_seifertFrontGenus_sub_one`, `tb_add_abs_rot_le_two_mul_seifertFrontGenus_sub_one`).

**Public declarations** (extracted from source; the module docstring lists none)

`shiftUp2`, `unshift2`, `swapAdj`, `shiftUp2_def`, `shiftUp2_of_lt`, `shiftUp2_of_le`, `unshift2_def`, `unshift2_of_lt`, `unshift2_of_le`, `unshift2_shiftUp2`, `swapAdj_def`, `swapAdj_left`, `swapAdj_right`, `swapAdj_swapAdj`, `stepArcs`, `stepArcs_leftCusp_fst`, `stepArcs_crossing_fst`, `stepArcs_leftCusp`, `stepArcs_crossing`, `stepArcs_rightCusp`, `runArcs`, `runArcs_nil`, `runArcs_cons`, `frontComponentCount`, `frontComponentCount_def`, `tb_add_rot_odd_parity`, `orientedResolutionEvents`, `orientedResolutionEvents_nil`, `orientedResolutionEvents_cons_leftCusp`, `orientedResolutionEvents_cons_rightCusp`, `orientedResolutionEvents_cons_crossing`, `orientedResolution`, `orientedResolution_events`, `seifertCircleCount`, `seifertCircleCount_def`, `seifertFrontGenus`, `seifertFrontGenus_def`, `tb_add_abs_rot_le_seifert`, `two_mul_seifertCircleCount_le`, `two_mul_seifertFrontGenus_sub_one` …

**Literature-linked results**

- *theorem, narrower than source* — Seifert resolution and Seifert front genus of a Legendrian front; seifertFrontGenus uses totalized integer division by 2 and assumes single-component closure when matching topological genus. (3 declarations; Geiges 2008; Etnyre 2005)
- *theorem, exact match* — Thurston-Bennequin inequality tb(D) + |rot(D)| &lt;= 2g_S(D) - 1 on Legendrian knot fronts. (3 declarations; Bennequin 1983; Geiges 2008; Etnyre 2005)

**Sources**: [Bennequin 1983](https://openalex.org/W6981580775), *Entrelacements et équations de Pfaff*; [Geiges 2008](https://doi.org/10.1017/cbo9780511611438), *An Introduction to Contact Topology*; [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*


### Iterated Stabilizations, Kauffman Front Bounds, and Concrete Legendrian Classification

`PaperLib.KnotTheory.Legendrian.FrontThurstonBennequin.LegendrianStabilizationBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/FrontThurstonBennequin/LegendrianStabilizationBounds.lean) · 56 public theorems · 8 definitions · 738 lines

This module builds on `NormalRulingBennequin` and `NormalRulingInvariance` under standard Lean axioms to establish iterated stabilization theory, front-resolution Kauffman upper bounds, and concrete Legendrian knot classification witnesses:

- Iterated positive and negative cusp stabilizations (`iterPosStabilize`, `iterNegStabilize`, `iterStabilize`), exact `(tb, rot)` formulas, odd-parity invariance under stabilization, total ruling annihilation (`normalRulingCount_iterStabilize_eq_zero`), the Chekanov–Pushkar destabilization obstruction, and the infinite pairwise non-isotopic family of stabilized Legendrian unknots (`stabilizedUnknotFront`).
- Front-resolution Kauffman upper bound `kauffmanFrontUpperBound`, positive front diagrams (`IsPositiveFrontDiagram`), universal ruling Euler-difference upper bounds, ruling-polynomial vanishing above the Kauffman bound, and a unified Maslov-graded normal-ruling Bennequin corollary (`maslovGradedNormalRuling_implies_bennequin`).
- A concrete maximal-`tb` Legendrian figure-eight knot front witness (`maxTbFigureEightFront`) with `tb = -3`, `rot = 0`, `seifertFrontGenus = 1`, and explicit pairwise non-isotopy theorems across five canonical Legendrian knot front representatives.

**Public declarations** (extracted from source; the module docstring lists none)

`sliceAt_posStabilize`, `sliceAt_negStabilize`, `iterPosStabilize`, `iterNegStabilize`, `sliceAt_iterPosStabilize`, `sliceAt_iterNegStabilize`, `iterPosStabilize_zero`, `iterPosStabilize_succ`, `iterNegStabilize_zero`, `iterNegStabilize_succ`, `iterStabilize`, `iterStabilize_def`, `sliceAt_iterStabilize`, `iterStabilize_zero_right`, `iterStabilize_zero_left`, `tb_rot_iterPosStabilize`, `tb_rot_iterNegStabilize`, `tb_rot_iterStabilize`, `odd_tb_add_rot_posStabilize`, `odd_tb_add_rot_negStabilize`, `odd_tb_add_rot_iterStabilize`, `not_isNormalRuling_iterStabilize`, `normalRulingCount_iterStabilize_eq_zero`, `orientedNormalRulingCount_iterStabilize_eq_zero`, `ungradedRulingPolyCoeff_iterStabilize_eq_zero`, `orientedRulingPolyCoeff_iterStabilize_eq_zero`, `not_legendrianFrontIsotopic_posStabilize_of_normalRulingCount_pos`, `not_legendrianFrontIsotopic_negStabilize_of_normalRulingCount_pos`, `not_legendrianFrontIsotopic_iterStabilize_of_normalRulingCount_pos`, `not_legendrianFrontIsotopic_posStabilize_of_isNormalRuling`, `not_legendrianFrontIsotopic_negStabilize_of_isNormalRuling`, `not_legendrianFrontIsotopic_iterStabilize_of_isNormalRuling`, `stabilizedUnknotFront`, `stabilizedUnknotFront_def`, `tb_rot_stabilizedUnknotFront`, `normalRulingCount_stabilizedUnknotFront_eq_zero`, `eq_of_legendrianFrontIsotopic_stabilizedUnknotFront`, `kauffmanFrontUpperBound`, `kauffmanFrontUpperBound_def`, `IsPositiveFrontDiagram` …

**Literature-linked results**

- *theorem, exact match* — Parity tb + rot ≡ 1 (mod 2) and stabilization parameter recovery under Legendrian isotopy on stabilized unknots. (3 declarations; Eliashberg & Fraser 2009; Etnyre 2005; Geiges 2008)
- *theorem, exact match* — Rutherford-Kauffman upper bound on Thurston-Bennequin number and vanishing of normal ruling polynomial coefficients above the bound. (4 declarations; Rutherford 2006; Fuchs 2003)
- *theorem, narrower than source* — Non-destabilizability of fronts admitting normal rulings, Bennequin bound from Maslov-graded rulings, and pairwise Legendrian non-isotopy of canonical unknot/trefoil/figure-eight fronts. (5 declarations; Chekanov & Pushkar' 2005; Rutherford 2006; Etnyre 2005)

**Sources**: [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*; [Geiges 2008](https://doi.org/10.1017/cbo9780511611438), *An Introduction to Contact Topology*; [Eliashberg & Fraser 2009](https://doi.org/10.4310/jsg.2009.v7.n2.a4), *Topologically trivial Legendrian knots*; [Rutherford 2006](https://doi.org/10.1155/imrn/2006/78591), *The Thurston-Bennequin number, Kauffman polynomial, and ruling invariants of a Legendrian link: The Fuchs conjecture and beyond*; [Chekanov & Pushkar' 2005](https://doi.org/10.1070/rm2005v060n01abeh000808), *Combinatorics of fronts of Legendrian links and the Arnol'd 4-conjectures*; [Fuchs 2003](https://doi.org/10.1016/s0393-0440(01)00013-4), *Chekanov–Eliashberg invariant of Legendrian knots: existence of augmentations*


### Rotation Vanishing, Switch-Count Parity, and Normal-Ruling Bennequin Bounds

`PaperLib.KnotTheory.Legendrian.FrontThurstonBennequin.NormalRulingBennequin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/FrontThurstonBennequin/NormalRulingBennequin.lean) · 5 public theorems · 6 definitions · 895 lines

This module proves the structural consequences of Chekanov–Pushkar / Fuchs–Rutherford normal rulings on oriented Legendrian front diagrams under standard Lean axioms, building on `LegendrianNormalRulings`:

- Vanishing of the rotation number for every oriented (2-graded) normal ruling (`IsOrientedNormalRuling.rotationNumber_eq_zero`), proved via an exact signed pair-orientation invariant across left cusps, right cusps, and crossings.
- Modulo-2 congruence between the ruling switch count and the total crossing count (`IsNormalRuling.switchCount_modEq_crossingCount`), proved via a `ZMod 2` slice-pairing interlacing invariant.
- Positive-crossing switch bound (`IsOrientedNormalRuling.rulingSwitchCount_le_posCrossings`), exact knot ruling-genus identity (`IsOrientedNormalRuling.two_mul_rulingGenus_sub_one`), and the normal-ruling Bennequin theorem (`chekanovNormalRuling_implies_bennequin`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsOrientedNormalRuling.rotationNumber_eq_zero`, `IsNormalRuling.switchCount_modEq_crossingCount`, `IsOrientedNormalRuling.rulingSwitchCount_le_posCrossings`, `IsOrientedNormalRuling.two_mul_rulingGenus_sub_one`, `chekanovNormalRuling_implies_bennequin`

**Literature-linked results**

- *theorem, exact match* — Any front admitting an oriented normal ruling has rot(D) = 0, exact ruling genus formula 2g_R - 1 = j(R), and satisfies Bennequin's inequality with g_R &lt;= g_S. (5 declarations; Chekanov & Pushkar' 2005; Rutherford 2006; Bennequin 1983)

**Sources**: [Chekanov & Pushkar' 2005](https://doi.org/10.1070/rm2005v060n01abeh000808), *Combinatorics of fronts of Legendrian links and the Arnol'd 4-conjectures*; [Rutherford 2006](https://doi.org/10.1155/imrn/2006/78591), *The Thurston-Bennequin number, Kauffman polynomial, and ruling invariants of a Legendrian link: The Fuchs conjecture and beyond*; [Bennequin 1983](https://openalex.org/W6981580775), *Entrelacements et équations de Pfaff*


### Legendrian Reidemeister Invariance of Chekanov–Pushkar Normal Rulings

`PaperLib.KnotTheory.Legendrian.FrontThurstonBennequin.NormalRulingInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/FrontThurstonBennequin/NormalRulingInvariance.lean) · 9 public theorems · 16 definitions · 1,357 lines

This module proves the exact Chekanov–Pushkar / Fuchs–Rutherford Legendrian Reidemeister invariance (LR1, LR2, LR3) and Legendrian front-isotopy invariance of normal ruling counts and ruling polynomials (both ungraded and oriented / 2-graded) under standard Lean axioms, building on `LegendrianNormalRulings` and `NormalRulingMoves`:

- Local ruling-polynomial prefix congruence (`rulingPolyAux_prefix_congr`) and exact local LR3 invariance via order-preserving 9-strand compression and finite `S₃` case verification.
- Public invariance theorems under `LegendrianReidemeisterMove` and `LegendrianFrontIsotopic`: `ungradedRulingPolyCoeff_legendrianReidemeister_inv`, `orientedRulingPolyCoeff_legendrianReidemeister_inv`, `normalRulingCount_legendrianReidemeister_inv`, `orientedNormalRulingCount_legendrianReidemeister_inv`, and their front-isotopy counterparts.
- Concrete LR1 witness: `kinkedUnknotFront`, proved isotopic to `standardUnknotFront` with identical ruling polynomial and ruling count `1`.

**Public declarations** (extracted from source; the module docstring lists none)

`ungradedRulingPolyCoeff_legendrianReidemeister_inv`, `orientedRulingPolyCoeff_legendrianReidemeister_inv`, `normalRulingCount_legendrianReidemeister_inv`, `orientedNormalRulingCount_legendrianReidemeister_inv`, `ungradedRulingPolyCoeff_legendrianFrontIsotopic_inv`, `orientedRulingPolyCoeff_legendrianFrontIsotopic_inv`, `normalRulingCount_legendrianFrontIsotopic_inv`, `orientedNormalRulingCount_legendrianFrontIsotopic_inv`, `kinkedUnknotFront`, `kinkedUnknotFront_isotopic_standardUnknotFront`

**Literature-linked results**

- *theorem, exact match* — Isotopy invariance of ungraded and 2-graded (oriented) normal ruling counts and polynomials under Legendrian Reidemeister equivalence. (8 declarations; Chekanov & Pushkar' 2005; Rutherford 2006)
- *theorem, narrower than source* — Explicit Legendrian Reidemeister-I isotopy witness between a kinked front and the standard unknot. (1 declaration; Etnyre 2005; Geiges 2008)

**Sources**: [Chekanov & Pushkar' 2005](https://doi.org/10.1070/rm2005v060n01abeh000808), *Combinatorics of fronts of Legendrian links and the Arnol'd 4-conjectures*; [Rutherford 2006](https://doi.org/10.1155/imrn/2006/78591), *The Thurston-Bennequin number, Kauffman polynomial, and ruling invariants of a Legendrian link: The Fuchs conjecture and beyond*; [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*; [Geiges 2008](https://doi.org/10.1017/cbo9780511611438), *An Introduction to Contact Topology*


### Local Legendrian Reidemeister Moves LR1 and LR2 on Normal Rulings

`PaperLib.KnotTheory.Legendrian.FrontThurstonBennequin.NormalRulingMoves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/FrontThurstonBennequin/NormalRulingMoves.lean) · 5 public theorems · 0 definitions · 754 lines

This module proves slice-indexing formulas for `stepFrontSlice` and the exact local bijections on Chekanov–Pushkar normal rulings under Legendrian Reidemeister moves LR1 (kink insertion/removal) and LR2 (moving a left or right cusp past a strand above or below), under standard Lean axioms:

- Element-wise slice-transition formulas: `stepFrontSlice_getElem?_leftCusp`, `stepFrontSlice_getElem?_rightCusp`, and `stepFrontSlice_getElem?_crossing`.
- Exact LR1 local ruling bijection (`normalRulingsAux_lr1_eq`): every normal ruling after an LR1 kink insertion must switch at the kink crossing, prepending `true`.
- Exact LR2 local ruling bijection (`normalRulingsAux_lr2_eq`): every normal ruling on the two-crossing side of an LR2 move passes through both crossings without switching, prepending `[false, false]`.

**Public declarations** (extracted from source; the module docstring lists none)

`stepFrontSlice_getElem?_leftCusp`, `stepFrontSlice_getElem?_rightCusp`, `stepFrontSlice_getElem?_crossing`, `normalRulingsAux_lr1_eq`, `normalRulingsAux_lr2_eq`

**Literature-linked results**

- *theorem, exact match* — Local bijection of normal-ruling state continuations across LR1 and LR2 front blocks. (2 declarations; Chekanov & Pushkar' 2005; Rutherford 2006)

**Sources**: [Chekanov & Pushkar' 2005](https://doi.org/10.1070/rm2005v060n01abeh000808), *Combinatorics of fronts of Legendrian links and the Arnol'd 4-conjectures*; [Rutherford 2006](https://doi.org/10.1155/imrn/2006/78591), *The Thurston-Bennequin number, Kauffman polynomial, and ruling invariants of a Legendrian link: The Fuchs conjecture and beyond*


### Grid `J`-Function, Diagonal Transpose Duality, and Reduced Khovanov–Jones Bridge

`PaperLib.KnotTheory.Legendrian.GridJReducedKhovanovInterop.TransposeKhovanovBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/GridJReducedKhovanovInterop/TransposeKhovanovBridge.lean) · 49 public theorems · 3 definitions · 884 lines

This module develops four interconnected bridges between toroidal grid homology, the grid `J`-function, and reduced Khovanov cohomology (in particular in characteristic `2`), proved entirely under standard Lean axioms:

1. **Diagonal transpose duality on `GridChain` and fully blocked homology**: the chain-level involution `GridChain.transposeEquiv` intertwines `G.fullyBlockedDifferential` with `G.transpose.fullyBlockedDifferential`, preserves cycles and boundaries, induces the involutive linear equivalence `fullyBlockedHomologyTransposeEquiv` preserving dimension, and identifies the bigraded Poincaré series `bigradedFullyBlockedHomologyPoincareSeries_transpose`.
2. **`JNumMixed` symmetry, monotonicity, duality, and general rectangle-increment formulas**: connects `TauCeti.GridPoint.IsSouthWest`, `TauCeti.GridPoint.ICount`, `TauCeti.GridPoint.I`, and `TauCeti.GridPoint.JNumMixed`, establishes diagonal reflection invariance, commutativity, monotonicity, and diagonal pairing identities, and proves the four-corner rectangle-increment formulas `gridRectangle_jNumMixed_sub_eq` and `gridRectangle_jMixed_sub_eq` for an arbitrary decidable relation `r`, specializing to `JNum`, `JNumCenter`, and the Alexander grading increment `G.alexander x - G.alexander y`.
3. **Shumakovitch `ν`-acyclicity mod `2`, exact triangle splitting, and reduced Khovanov–Jones Euler characteristic**: connects `TauCeti.Khovanov.circleShumakovitchNu`, `TauCeti.PDCode.resolutionCubeNu`, `TauCeti.OrientedPDCode.reducedKhovanovHomology`, and `TauCeti.OrientedPDCode.reducedKhovanovQuotientHomologyIso`, proves `ker ν = range ν` on circle tensors with a chosen circle and exactness of the `ν`-sequences on the Khovanov complex and Khovanov cohomology for `(2 : R) = 0`, proves the exact-triangle splitting theorem `shumakovitchNu_exactTriangle_splitting` together with the quotient-model isomorphism `shumakovitchNuQuotientSplittingIso` and field-dimension splitting `shumakovitchNu_finrank_splitting`, and packages the Jones-polynomial categorification and quotient Euler characteristic agreement in `reducedKhovanov_gradedEulerChar_jones`.
4. **Explicit unknot and trefoil bigraded grid–Khovanov comparisons**: gives the non-vacuity and bigraded comparison witness `twoByTwoUnknot_gridKhovanov_witness` relating `GridDiagram.twoByTwo` to `OrientedPDCode.unknot o`, defines `rightHandedTrefoilMark` on `rightHandedTrefoilPDCode`, evaluates `reducedKhovanovEulerChar_rightHandedTrefoil`, separates the right-handed trefoil from the unknot via `reducedKhovanovEulerChar_rightHandedTrefoil_ne_unknot`, and compares the size-`5` trefoil grid `GridDiagram.torusLink 1 2` with `rightHandedTrefoilPDCode` in `trefoil_grid_reducedKhovanov_comparison`.

**Public declarations** (extracted from source; the module docstring lists none)

`gridChain_transposeEquiv_involutive_simp`, `gridChain_transposeEquiv_comp_self`, `gridChain_transposeEquiv_fullyBlockedDiffOnGenerator`, `gridDiagram_fullyBlockedRectangleCount_transpose`, `gridChain_transposeEquiv_fullyBlockedDiff`, `gridChain_transposeEquiv_mem_cycles_iff`, `gridChain_transposeEquiv_mem_boundaries_iff`, `fullyBlockedHomologyTransposeEquiv`, `fullyBlockedHomologyTransposeEquiv_mk`, `fullyBlockedHomologyTransposeEquiv_symm_mk`, `fullyBlockedHomologyTransposeEquiv_involutive`, `finrank_fullyBlockedHomology_transpose`, `bigradedFullyBlockedHomologyPoincareSeries_transpose`, `gridPoint_isSouthWest_iff_lt`, `gridPoint_icount_isSouthWest_eq_i`, `gridPoint_jNumMixed_eq_add`, `gridPoint_jNumMixed_eq_sum_singleton_left`, `gridPoint_jNumMixed_symmetric_simp`, `gridPoint_jNumMixed_isSouthWest_comm`, `gridPoint_jNumMixed_isSouthWest_eq_jNum`, `gridPoint_jNumMixed_le_image_swap`, `gridPoint_jNumMixed_mono_left`, `gridPoint_jNumMixed_mono_right`, `gridPoint_jNumMixed_singleton_singleton`, `gridPoint_jNumMixed_diagonal_pointSet_eq_sum`, `gridPoint_jNumMixed_diagonal_rotate`, `gridRectangle_jNumMixed_sub_eq`, `gridRectangle_jMixed_sub_eq`, `gridRectangle_jNum_sub_eq`, `gridRectangle_jNumCenter_sub_eq`, `gridRectangle_alexander_sub_eq_jMixed`, `gridRectangle_alexander_sub_eq_card_sub_card`, `circleShumakovitchNu_ker_eq_range`, `resolutionCubeNu_app_exact`, `khovanovComplexNu_exact`, `khovanovHomologyNu_exact`, `shumakovitchNuQuotientSplittingIso`, `shumakovitchNuQuotientSplittingIso_hom_fst`, `shumakovitchNuQuotientSplittingIso_hom_snd`, `inl_shumakovitchNuQuotientSplittingIso_inv` …

**Literature-linked results**

- *theorem, exact match* — Chain-level and bigraded homology transpose duality for grid diagrams together with the J-function Alexander grading rectangle identity. (4 declarations; Ozsváth, Stipsicz & Szabó 2015; Manolescu, Ozsváth, Szabó & Thurston 2007)
- *theorem, exact match* — Mod-2 exactness of Shumakovitch's nu operator on Khovanov complexes and cohomology, exact-triangle splitting, and quotient splitting isomorphism. (5 declarations; Shumakovitch 2014; Khovanov 2003)
- *theorem, narrower than source* — Reduced Khovanov-Jones graded Euler characteristic and explicit unknot and trefoil grid-to-reduced-Khovanov comparison witnesses. (4 declarations; Khovanov 2003; Khovanov 2000; Ozsváth, Stipsicz & Szabó 2015)

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*; [Shumakovitch 2014](https://doi.org/10.4064/fm225-1-16), *Torsion of Khovanov homology*; [Khovanov 2003](https://doi.org/10.1080/10586458.2003.10504505), *Patterns in Knot Cohomology, I*; [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*


### Contact Front Crossing Order, Seifert Permutations, and Strong Front Bennequin Bounds

`PaperLib.KnotTheory.Legendrian.ThurstonBennequinRuling.LegendrianFrontBennequin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/ThurstonBennequinRuling/LegendrianFrontBennequin.lean) · 17 public theorems · 16 definitions · 1,072 lines

Extends `PaperLib.Geometry.Contact.frontLift3D` (`PaperLib.Geometry.Contact.LegendrianOvertwisted`) and `LegendrianFrontDiagram` (`PaperLib.KnotTheory.Legendrian.FrontThurstonBennequin`) with:

- contact crossing height ordering for negative-slope over positive-slope front branches,
- the Chekanov-type `m(5₂)` Legendrian pair (`chekanovFrontOne`, `chekanovFrontTwo`),
- the strong negative-crossing Bennequin inequality `tb(D) + c_-(D) ≤ c_cross(D) - s(D)`, and
- the slice-point traversal and Seifert-smoothing permutations (`stepPerm`, `seifertPerm`) with the permutation-sign component parity theorem `|π₀(D)| ≡ s(D) + c_cross(D) (mod 2)` under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.chekanovFrontOne`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.chekanovFrontTwo`: Chekanov-type Legendrian knot fronts sharing `(tb, rot) = (1, 0)`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.frontNegCrossingCount`: negative front crossing count.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.SlicePoint`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.dirAtPoint`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.stepPerm`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.seifertPerm`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.portEventIdx`: oriented traversal and Seifert-smoothing permutations on vertical slices of a `LegendrianFrontDiagram`.

**Main results**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.hasDerivAt_frontLift3D_contact_crossing` and `PaperLib.KnotTheory.ConcordanceUnknotLegend.isHorizontalMap_darboux3D_crossing_order`: canonical contact crossing order on `PaperLib.Geometry.Contact.frontLift3D` and horizontal Darboux curves.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.tb_add_frontNegCrossingCount_le_seifert`: strong front Bennequin inequality `tb(D) + c_-(D) ≤ c_cross(D) - s(D)`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.orbitCount_stepPerm_modEq_seifertPerm_add_cross`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.seifertPerm_at_leftCusp`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.seifertPerm_at_rightCusp`, and `PaperLib.KnotTheory.ConcordanceUnknotLegend.seifertPerm_at_crossing`: local Seifert-smoothing actions and permutation-sign link component parity.

**Sources**: [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*; [Bennequin 1983](https://openalex.org/W6981580775), *Entrelacements et équations de Pfaff*


### Planar Non-Crossing Opposite-Direction Pairings and Right-Cusp Splicing

`PaperLib.KnotTheory.Legendrian.ThurstonBennequinRuling.LegendrianFrontPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/ThurstonBennequinRuling/LegendrianFrontPairing.lean) · 13 public theorems · 4 definitions · 980 lines

Extends `SlicePairing`, `pairingLeftCusp`, and `Equiv.Perm.IsNoncrossingMatching` (`PaperLib.KnotTheory.Legendrian.FrontThurstonBennequin.LegendrianNormalRulings` and `TauCeti.Combinatorics.ChordDiagram`) to opposite-direction slice pairings `IsOppDirPairing`, general right-cusp strand splicing `pairMerge`, and the modulo-`2` leftward-arc count `leftOutMod2`, proving preservation and `ZMod 2` transition identities under left and right cusps under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.slicePairingToPerm`: equivalence converting a `SlicePairing n ρ` into an involution in `Equiv.Perm (Fin n)`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.IsOppDirPairing`: slice pairing whose paired strands have opposite `FrontStrandDir` orientations.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.pairMerge`: general right-cusp splicing on pairings.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.leftOutMod2`: modulo-`2` leftward-arc count.

**Main results**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.isNoncrossingMatching_toPerm_iff`: list characterization of `Equiv.Perm.IsNoncrossingMatching` on `slicePairingToPerm`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.pairingLeftCusp_props`: left-cusp invariance and `leftOutMod2` transition law for `pairingLeftCusp`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.pairMerge_props`: right-cusp invariance and `leftOutMod2` transition law for `pairMerge`.

**Sources**: [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*; [Fuchs 2003](https://doi.org/10.1016/s0393-0440(01)00013-4), *Chekanov–Eliashberg invariant of Legendrian knots: existence of augmentations*


### Legendrian Knot Parity on Slice-by-Slice Front Diagrams

`PaperLib.KnotTheory.Legendrian.ThurstonBennequinRuling.LegendrianFrontParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/ThurstonBennequinRuling/LegendrianFrontParity.lean) · 8 public theorems · 7 definitions · 1,488 lines

Proves the modulo-`2` Seifert circle and link-component parity identities `orbitCount (seifertPerm D) ≡ frontUpCuspCount D (mod 2)`, `frontComponentCount D ≡ frontDownCuspCount D + frontCrossingCount D (mod 2)`, `seifertCircleCount D ≡ frontUpCuspCount D (mod 2)`, and Legendrian front and knot parity `tb(D) + rot(D) ≡ frontComponentCount D (mod 2)` on `LegendrianFrontDiagram` under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.SeifertSliceInv`: slice-by-slice invariant matching Seifert-smoothing first-return paths of `seifertPerm D` to a planar non-crossing opposite-direction pairing.

**Main results**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.orbitCount_seifertPerm_modEq_upwardCuspCount`: modulo-`2` orbit count `orbitCount (seifertPerm D) ≡ frontUpCuspCount D (mod 2)`.
- `frontComponentCount_modEq_upwardCuspCount_add_crossingCount` and `frontComponentCount_modEq_downCuspCount_add_crossingCount`: modulo-`2` component count via open-arc transitions and chord-crossing parity.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.seifertCircleCount_modEq_upwardCuspCount`: modulo-`2` Seifert circle congruence `seifertCircleCount D ≡ frontUpCuspCount D (mod 2)`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.tb_add_rot_modEq_componentCount` and `PaperLib.KnotTheory.ConcordanceUnknotLegend.tb_add_rot_modEq_one_of_isKnot`: Legendrian front and knot parity `tb(D) + rot(D) ≡ frontComponentCount D (mod 2)`.

**Sources**: [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*


### Legendrian Maslov Potentials, Planar Reidemeister Invariance, and Graded Normal Rulings

`PaperLib.KnotTheory.Legendrian.ThurstonBennequinRuling.LegendrianFrontRuling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/ThurstonBennequinRuling/LegendrianFrontRuling.lean) · 30 public theorems · 24 definitions · 1,184 lines

Extends `LegendrianFrontDiagram`, `LegendrianReidemeisterMove`, `FrontMaslovPotential`, `IsOrientedNormalRuling`, `IsMaslovGradedNormalRuling`, and `orientedRulingPolyCoeff` (`PaperLib.KnotTheory.Legendrian.FrontThurstonBennequin`) with:

- planar commutation plus Legendrian Reidemeister I/II/III equivalence (`LegendrianFrontPlanarEquiv`) and invariance of `(tb, rot)`,
- constructive `@[expose]` Maslov potential synthesis (`maslovPotential`) with soundness and the general Maslov rotation obstruction `FrontMaslovPotential.rotationNumber_eq_zero`, and
- computable Maslov-graded ruling enumeration (`maslovGradedRulings`), `2`-graded and `ℤ`-graded Laurent ruling polynomials (`twoGradedRulingPoly`, `zeroGradedRulingPoly`) with isotopy invariance, ruled Bennequin bounds, and a Chekanov-type pair separation witness under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.IsLegendrianPlanarMove` and `PaperLib.KnotTheory.ConcordanceUnknotLegend.LegendrianFrontPlanarEquiv`: planar commutation and Legendrian Reidemeister I/II/III equivalence on `LegendrianFrontDiagram`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.frontSlices`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.canonicalLeftMaslovLabels`, and `PaperLib.KnotTheory.ConcordanceUnknotLegend.maslovPotential`: constructive `FrontMaslovPotential` synthesis.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.maslovGradedRulings`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.twoGradedRulingPoly`, and `PaperLib.KnotTheory.ConcordanceUnknotLegend.zeroGradedRulingPoly`: Maslov-graded normal rulings and `2`-graded / `ℤ`-graded Fuchs–Rutherford ruling polynomials.

**Main results**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.legendrianFront_tbRotation_reidemeisterInv`: invariance of `thurstonBennequinNumber` and `rotationNumber` under `LegendrianFrontPlanarEquiv`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.maslovPotential_sound`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.FrontMaslovPotential.rotationNumber_eq_zero`, and `PaperLib.KnotTheory.ConcordanceUnknotLegend.isEmpty_frontMaslovPotential_posStabilizedUnknot`: soundness of constructive Maslov potentials and the rotation obstruction on stabilized unknots.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.twoGradedRulingPoly_legendrianFrontIsotopic_inv` and `PaperLib.KnotTheory.ConcordanceUnknotLegend.twoGradedRulingPoly_eq_zero_of_rot_ne_zero`: isotopy invariance and rotation vanishing for `twoGradedRulingPoly`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.normalRuling_bennequinInequality_chekanovPair`: ruled Bennequin bounds, unknot/trefoil sharpness, and Chekanov pair separation.

**Sources**: [Chekanov & Pushkar' 2005](https://doi.org/10.1070/rm2005v060n01abeh000808), *Combinatorics of fronts of Legendrian links and the Arnol'd 4-conjectures*; [Etnyre 2005](https://doi.org/10.1016/b978-044451452-3/50004-6), *Legendrian and Transversal Knots*


### Legendrian Parity on Canonical Grid Diagrams

`PaperLib.KnotTheory.Legendrian.ThurstonBennequinRuling.LegendrianGridParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Legendrian/ThurstonBennequinRuling/LegendrianGridParity.lean) · 3 public theorems · 0 definitions · 86 lines

Extends `PaperLib.KnotTheory.Grid.Bennequin` with the closed cusp-balance formula `G.rotationNumber = |NE_O(G)| - |SW_O(G)|` and Legendrian parity congruences `tb(G) + rot(G) ≡ |π₀(G)| (mod 2)` (and `tb(G) + rot(G) ≡ 1 (mod 2)` for grid knots) on canonical `TauCeti.GridDiagram` fronts under standard Lean axioms.

**Main results**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend` (extension): `gridDiagram_rotationNumber_eq_neOCorners_sub_swOCorners` gives the explicit cusp-balance formula for `TauCeti.GridDiagram.rotationNumber`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.gridDiagram_tb_add_rot_modEq_componentCount` and `PaperLib.KnotTheory.ConcordanceUnknotLegend.gridDiagram_tb_add_rot_modEq_one_of_knot`: Legendrian parity on grid fronts and knots.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


