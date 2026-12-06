# Floer Homology

Area `PaperLib.KnotTheory.FloerHomology` of DeepMind's PaperLib: 40 modules, 1,039 public theorems, 230 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlternatingThinness` | 40 | Alternating Knot Homological Thinness and the Alternation Number |
| `BigradedStabilization` | 10 | Universal-Coefficient Torsion Invariance, Bigraded Stabilization, and Marking-Swap Symmetry |
| `BoundaryPush` | 12 | Smooth inward pushes into the interior of a bordered surface |
| `CrossingChangeHomotopy` | 28 | The Crossing-Change Chain Homotopy Equation in Grid Homology |
| `GenusFiberedness` | 39 | Ozsváth–Szabó Knot Genus Detection and Ghiggini–Ni Fiberedness Detection |
| `GradedPolynomialTorsion` | 69 | Polynomial Torsion Order and Mutual Power Intertwining on Graded Modules |
| `GridConcordance` | 69 | Grid Link Gordian Distance, Concordance Symmetries, and Torus Knot Bounds |
| `GridCrossingChange` | 30 | Grid Crossing-Change Homotopies, the Milnor Unknotting Formula, and Torsion-Order Bounds |
| `GridHomologyStructure` | 23 | Universal Unknotting Finiteness, Rank-One Grid Homology Structure, and Trefoil Torsion Order |
| `GridRealization/Basic` | 27 | Fibered Knots and Canonical Stereographic Embedding into `S³` |
| `GridRealization/Bigraded` | 35 | Bigraded Alexander-Degree Invariants on Poincaré Series |
| `GridRealization/Polygon` | 17 | Canonical Polygonal Realization and Grid Presentation of Knots in `S³` |
| `HeegaardAlexander` | 67 | Combinatorial Hat Heegaard Floer Homology and Symmetrized Alexander Normalization |
| `KhovanovLee` | 81 | Bar-Natan–Lee Quadratic Frobenius Algebras |
| `MorseArc` | 1 | Smooth Connecting Arc Between a Cancelling Minimum and Saddle |
| `MorseBasin` | 1 | Morse Basin Decomposition and Minimal Saddle Target Points on Surfaces |
| `MorseCancel` | 1 | Morse Critical-Point Cancellation on Compact Connected Surfaces |
| `MorseOrbit` | 12 | Chart Alignment and Orbit-Gluing Helpers for 2D Morse Cancellation |
| `MorseShear` | 1 | Explicit Shear and Cancelling Saddle Pairs on Surfaces |
| `MorseTube` | 1 | Tubular Cancellation Neighborhood Along a Connecting Morse Arc |
| `OrientableMorse` | 1 | Two-Critical-Point Morse Functions on Orientable Surfaces with `b₁ ≤ 1` |
| `PolynomialTorsionOrder` | 49 | Element Polynomial Torsion Order, Base-Change Rank, and PID Structure |
| `PretzelLSpace/BridgeGraph` | 18 | Pretzel Bridge Connectivity and Canonical Opposite-Pair Reduction |
| `PretzelLSpace/Cabling` | 19 | Satellite Cabling Genus, Hedden's Regime, and Torus / Cable Polynomials |
| `PretzelLSpace/CorePoly` | 12 | Lecuona's Core Pretzel Alexander Polynomial |
| `PretzelLSpace/LSpacePoly` | 51 | Laurent Extremal Degrees and Symmetrized L-Space Alexander Polynomials |
| `PretzelLSpace/OddPretzel` | 119 | Odd Pretzel Parameter Lists, Statistics, Reduced Minimal Sign, and Reciprocal Sums |
| `PretzelLSpace/TorusSemigroup` | 63 | Two-Generator Numerical Semigroups and Torus Alexander Gap Sequences |
| `PropertyP/Basic` | 15 | Foundations for Property P and Gordon–Luecke (under standard Lean axioms) |
| `PropertyP/TrefoilGroup` | 4 | Non-Abelianity of the Right-Handed Trefoil Knot Group (under standard Lean axioms) |
| `SaddleSign` | 6 | Level-Set Circle Parametrizations and Saddle Crossing Signs on Orientable Surfaces |
| `SliceConcordance` | 39 | Ozsváth–Szabó `τ` Slice-Genus Bound, Milnor Slice-Genus Theorem, and Genus-Zero Unknot Detection |
| `SmoothDiscIsotopy` | 1 | Smooth disc isotopy in the 3-sphere |
| `SphereRecognition` | 1 | Smooth Recognition of `S²` from Orientability and `b₁ ≤ 1` |
| `SurfaceCap` | 1 | Capping a Genus-0 Compact Surface with Circle Boundary |
| `SurfaceCollar` | 7 | Inward Collar Flow-Outs for Compact Smooth Manifolds with Boundary |
| `SurgeryObstructions/Basic` | 13 | Dehn Filling Transport and Property P / Property R Symmetries (under standard Lean axioms) |
| `SurgeryObstructions/Witnesses` | 26 | Surgery Obstruction Sharpness, Minimal Genus, and Conjecture Conditionals |
| `ThinGridHomology` | 22 | Homological Thinness and Torsion-Order Unknot Detection |
| `TrefoilKhovanov` | 8 | Planarity, Mirror Inversion, and Trefoil Khovanov Categorification |

### Alternating Knot Homological Thinness and the Alternation Number

`PaperLib.KnotTheory.FloerHomology.AlternatingThinness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/AlternatingThinness.lean) · 40 public theorems · 4 definitions · 1,043 lines

Flags: **1 megatheorem** (stated, not proved) · 9 results depend on megatheorems

This module establishes universal-coefficient and blocked-column invariance of homological `δ`-thinness, defines alternating grid knots (`PaperLib.KnotTheory.FloerHomology.GridLink.IsAlternatingKnot`) and the alternation number (`PaperLib.KnotTheory.FloerHomology.GridLink.alternationNumber`), records Ozsváth–Szabó's alternating-knot homological thinness theorem (2003) as a canonical literature `megatheorem`, and derives its formal `@[megatheorem_corollary]` consequences for `GH⁻` torsion order, `K[X]`-module decomposition, smooth unknot detection, and Zhuang's alternation-number lower bound:

1. **Universal-coefficient and blocked-column invariance of `δ`-thinness** (standard Lean axioms only): bidegree-wise vanishing `G.bigradedHatHomologyPiece K i g = ⊥` is invariant across all fields `K` of characteristic two (`OddComponentGridDiagram.bigradedHatHomologyPiece_eq_bot_iff_zmod_two`), and combining this with bigraded stabilization `GH~ = G-hat * W^{n-1}` yields simultaneous characteristic-two field and blocked-column invariance of `IsHomologicallyThin` (`PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.isHomologicallyThin_iff_zmod_two`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.isHomologicallyThin_iff`, `PaperLib.KnotTheory.FloerHomology.GridLink.IsKnot.isHomologicallyThin_iff`).
2. **Alternating grid knots, alternation number, base cases, and sharpness** (standard Lean axioms only): defines `PaperLib.KnotTheory.FloerHomology.GridLink.IsAlternatingKnot` and `PaperLib.KnotTheory.FloerHomology.GridLink.alternationNumber`, proves base-column independence, exact finiteness `GridLink.alternationNumber L ≠ ⊤ ↔ L.IsKnot`, attainment of the infimum on every grid knot, and sharpness counterexamples (dropping `MovesTo`, dropping `IsAlternating` on the `(3, 4)` torus-knot series and higher `U^2`-torsion modules, non-planar virtual alternating diagrams via `toroidalGridLink`, and `alternationNumber = ⊤` on multi-component links such as the Hopf link).
3. **Ozsváth–Szabó Alternating-Knot Homological Thinness (2003)** (`megatheorem` + `@[megatheorem_corollary]`): states `PaperLib.KnotTheory.FloerHomology.ozsvathSzabo_alternating_isHomologicallyThin` on canonical `TauCeti.GridDiagram`, `TauCeti.BasedOrientedGaussCode`, and `TauCeti.OrientedPDCode` carriers, and deduces `torsionOrder ≤ 1`, `GH⁻(G; K) ≃ₗ[K[X]] K[X] × (K[X] / (X))^k`, exact torsion order `1` for nontrivial alternating knots, and Zhuang's alternation-number lower bound `t_K(L) - 1 ≤ alt(L)`.

**Megatheorems (literature results taken as axioms)**

- `ozsvathSzabo_alternating_isHomologicallyThin` — Ozsváth–Szabó Alternating-Knot Homological Thinness Theorem (2003) [Ozsváth & Szabó 2003; Manolescu, Ozsváth, Szabó & Thurston 2007]

**Main definitions**

- `PaperLib.KnotTheory.FloerHomology.GridLink.IsAlternatingKnot`: alternating grid knot predicate defined via oriented Reidemeister equivalence from a planar grid Gauss code.
- `PaperLib.KnotTheory.FloerHomology.GridLink.alternationNumber`: minimum extended Gordian distance from a grid link to an alternating grid knot.
- `PaperLib.KnotTheory.FloerHomology.threeFourTorusKnotSeries`: model bigraded Poincaré series of simply blocked knot Floer homology for the non-alternating `(3, 4)` torus knot.

**Main results**

- (All declarations below live in `namespace PaperLib.KnotTheory.FloerHomology`.)
- `OddComponentGridDiagram.bigradedHatHomologyPiece_eq_bot_iff_zmod_two`: universal characteristic-two coefficient invariance of bidegree vanishing in simply blocked grid homology.
- `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.isHomologicallyThin_iff_fullyBlocked`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.isHomologicallyThin_iff_zmod_two`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.isHomologicallyThin_iff`, `PaperLib.KnotTheory.FloerHomology.GridLink.IsKnot.isHomologicallyThin_iff_zmod_two`, `PaperLib.KnotTheory.FloerHomology.GridLink.IsKnot.isHomologicallyThin_iff`: field and column invariance of `δ`-thinness.
- `PaperLib.KnotTheory.FloerHomology.GridLink.isAlternatingKnot_iff_column_zero`, `PaperLib.KnotTheory.FloerHomology.GridLink.isAlternatingKnot_unknot`, `PaperLib.KnotTheory.FloerHomology.GridLink.not_isAlternatingKnot_torusLink_one_one`, `PaperLib.KnotTheory.FloerHomology.GridLink.isAlternatingKnot_torusLink_one_two`, `PaperLib.KnotTheory.FloerHomology.GridLink.alternationNumber_ne_top_iff`, `PaperLib.KnotTheory.FloerHomology.GridLink.alternationNumber_eq_top_iff`, `GridLink.IsKnot.exists_isAlternatingKnot_gordianEdist_eq_alternationNumber`: alternating grid knots and alternation-number API.
- `PaperLib.KnotTheory.FloerHomology.alternating_torsion_sharpness_drop_movesTo`, `PaperLib.KnotTheory.FloerHomology.threeFourTorusKnotSeries_def`, `PaperLib.KnotTheory.FloerHomology.maxAlexanderDegree_and_topDim_threeFourTorusKnotSeries`, `PaperLib.KnotTheory.FloerHomology.not_diagonal_support_threeFourTorusKnotSeries`, `PaperLib.KnotTheory.FloerHomology.polyTorsionOrder_thick_model`, `PaperLib.KnotTheory.FloerHomology.toroidalGridLink_alternating_nonplanar_sharpness`, `PaperLib.KnotTheory.FloerHomology.GridLink.alternationNumber_torusLink_one_one`: hypothesis-sharpness counterexamples and model series calculations (under standard Lean axioms).
- ### Canonical `megatheorem` pillar
- `PaperLib.KnotTheory.FloerHomology.ozsvathSzabo_alternating_isHomologicallyThin`: Ozsváth–Szabó (2003) / Manolescu–Ozsváth–Szabó–Thurston (2007) homological thinness of alternating knots.
- ### `@[megatheorem_corollary]` consequences
- `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.isHomologicallyThin_of_isAlternatingKnot`, `PaperLib.KnotTheory.FloerHomology.GridLink.IsAlternatingKnot.isHomologicallyThin`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.torsionOrder_le_one_of_isAlternatingKnot`, `PaperLib.KnotTheory.FloerHomology.GridLink.IsAlternatingKnot.torsionOrder_le_one`, `GridDiagram.IsKnot.exists_unblockedHomology_equiv_quotient_X_of_isAlternatingKnot`, `PaperLib.KnotTheory.FloerHomology.torsionOrder_eq_one_of_isAlternatingKnot_of_not_unknot`, `PaperLib.KnotTheory.FloerHomology.GridLink.IsKnot.torsionOrder_sub_one_le_alternationNumber`, `GridLink.IsKnot.torsionOrder_sub_one_le_alternationNumber_toNat`, `PaperLib.KnotTheory.FloerHomology.GridLink.IsKnot.torsionOrder_sub_one_le_alternationNumber_int`.

**Literature-linked results**

- *theorem, exact match* — Ozsváth–Szabó alternating-knot homological thinness theorem (2003), stated in its combinatorial simply blocked grid-homology formulation via Manolescu–Ozsváth–Szabó–Thurston (2007). (1 declaration; Ozsváth & Szabó 2003; Manolescu, Ozsváth, Szabó & Thurston 2007)

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*; [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.225), *Heegaard Floer homology and alternating knots*; [Kawauchi 2010](https://doi.org/10.1016/j.topol.2009.04.027), *On alternation numbers of links*; [Alishahi & Eftekhary 2020](https://doi.org/10.2140/gt.2020.24.2435), *Knot Floer homology and the unknotting number*


### Universal-Coefficient Torsion Invariance, Bigraded Stabilization, and Marking-Swap Symmetry

`PaperLib.KnotTheory.FloerHomology.BigradedStabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/BigradedStabilization.lean) · 10 public theorems · 6 definitions · 790 lines

This module under standard Lean axioms establishes three structural properties of knot grid homology over fields of characteristic two:

1. **Universal-coefficient invariance of characteristic-two grid torsion order**: for every knot grid diagram `G` (and knot grid link `L`) and every field `K` of characteristic two, `hG.torsionOrder K = hG.torsionOrder (ZMod 2)`, proved via a `ZMod 2`-basis coordinate decomposition of `GC⁻(G; K)`.
2. **Bigraded stabilization `GH~ ≅ G-hat ⊗ W^{n-1}` (Ozsváth--Stipsicz--Szabó Prop. 4.6.13)**: every `X`-marking homotopy `H_k` has `(O-Maslov, Alexander)` bidegree `(-1, -1)`, so the partially blocked splitting respects the internal `(ℤ × ℤ)`-bigrading and yields `GH~(G) = G-hat(G, i; ZMod 2) * W^{n-1}` in bigraded Poincaré series.
3. **Marking-swap bidegree involution and Alexander symmetry**: swapping `O`- and `X`-markings induces the exact bidegree involution `(m, a) ↦ (m - 2a - (n - 1), -a - (n - 1))` on `GH~`, yielding lower Alexander vanishing and maximal-Alexander negation at total rank `1` for `G-hat`.

**Public declarations** (extracted from source; the module docstring lists none)

`GridDiagram.IsKnot.torsionOrder_eq_torsionOrder_zmod_two`, `GridLink.IsKnot.torsionOrder_eq_torsionOrder_zmod_two`, `OddComponentGridDiagram.XHomotopy_mem_bigradedChainMinusPiece`, `GridDiagram.IsKnot.bigradedFullyBlockedHomologyPoincareSeries_eq_simplyBlocked_mul_W_pow`, `OddComponentGridDiagram.swapMarkings`, `OddComponentGridDiagram.val_swapMarkings`, `OddComponentGridDiagram.swapMarkings_swapMarkings`, `OddComponentGridDiagram.bigradedFullyBlockedHomologyPoincareSeries_swapMarkings_coeff`, `OddComponentGridDiagram.alexanderDim_fullyBlocked_swapMarkings`, `GridDiagram.IsKnot.alexanderDim_simplyBlocked_eq_zero_of_neg_gt`, `GridDiagram.IsKnot.maxAlexanderDegree_swapMarkings_neg_of_totalDim_eq_one`

**Literature-linked results**

- *theorem, exact match* — Bigraded stabilization identity GH~(G) = G-hat(G, i; ZMod 2) * W^(n - 1) relating fully blocked and simply blocked grid homology. (1 declaration; Ozsváth, Stipsicz & Szabó 2015)

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*


### Smooth inward pushes into the interior of a bordered surface

`PaperLib.KnotTheory.FloerHomology.BoundaryPush` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/BoundaryPush.lean) · 12 public theorems · 7 definitions · 1,203 lines

Given a compact smooth 2-manifold `M` with boundary modelled on `EuclideanHalfSpace 2`, we equip its manifold interior with a boundaryless smooth `E2`-manifold structure (`TauCeti.InteriorManifold M`) and construct a smooth 1-parameter family of injective maps `F : ℝ → M → M` with everywhere invertible differential such that `F 0 = id` and `F 1 (M) ⊆ interior M`. We also provide the immersion composition lemma through a boundaryless intermediate manifold and extract a smooth boundary diffeomorphism `∂S ≃ₘ S¹` from a Seifert surface.

**Main definitions and results**

- `TauCeti.InteriorManifold`: boundaryless smooth 2-manifold structure on the interior of `M`.
- `TauCeti.exists_globalInwardPush`: constructs the smooth 1-parameter inward push `F` and its lift `fInt : M → InteriorManifold M`.
- `TauCeti.isSmoothEmbedding_comp_interiorManifold`: composes a smooth embedding of a bordered manifold into `InteriorManifold M` with a smooth embedding of `M` into a boundaryless manifold.
- `TauCeti.boundaryDiffeomorphCircle_of_seifertSurface`: produces a smooth diffeomorphism `∂S ≃ₘ S¹` compatible with the Seifert surface embedding.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### The Crossing-Change Chain Homotopy Equation in Grid Homology

`PaperLib.KnotTheory.FloerHomology.CrossingChangeHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/CrossingChangeHomotopy.lean) · 28 public theorems · 8 definitions · 813 lines

Let `C` be a column turn at cyclically adjacent columns `a = C.column` and `b = finRotate n a` of a grid diagram `G`, turning in row `s = C.turnRow`, and let `t` be a second row distinct from `s` such that the annulus squares `G.crossingChangeAnnulusSquares C t` carry no `X`-marking. Write `Φ = G.commutationMap R C : GC⁻(G) → GC⁻(G')` for the forward commutation map to `G' = G.swapColumns a b`, `Ψ = G'.commutationMap R (C.withTurnRow t) : GC⁻(G') → GC⁻(G)` for the return commutation map, and `H = G.crossingChangeHomotopy R C t : GC⁻(G) → GC⁻(G)` for the crossing-change hexagon-counting map.

**Main declarations**

- `TauCeti.GridDiagram.crossingChangeInitialTerminalPairs`, `TauCeti.GridDiagram.crossingChangeInitialTerminalPartners`, `TauCeti.GridDiagram.sum_rename_initialPentagonCoefficient_mul_pentagonCoefficient_eq_partners`: the off-diagonal initial--terminal pentagon-pair finite-sum bijection.
- `TauCeti.GridDiagram.crossingChangeTerminalPairs`, `TauCeti.GridDiagram.crossingChangeTerminalPartners`, `TauCeti.GridDiagram.sum_rename_pentagonCoefficient_mul_pentagonCoefficient_eq_partners`: the off-diagonal terminal--terminal pentagon-pair recut finite-sum bijection.
- `TauCeti.GridDiagram.crossingChangeInitialPairs`, `TauCeti.GridDiagram.crossingChangeInitialPartners`, `TauCeti.GridDiagram.sum_rename_initialPentagonCoefficient_mul_initialPentagon_eq_partners`: the off-diagonal initial--initial pentagon-pair recut finite-sum bijection.
- `TauCeti.GridDiagram.crossingChangeUnpairedHexagonComposites_eq_union_partners`: off the diagonal, the four pairwise-disjoint partner families exhaust all unpaired hexagon composites.
- `TauCeti.GridDiagram.sum_crossingChangeHexagonCompositeWeight_unpaired_eq_sum_pentagon`: off-diagonal equality between the unpaired hexagon-composite sum and the round-trip pentagon coefficient sum over every commutative semiring. * `TauCeti.GridDiagram.unblockedDifferential_crossingChangeHomotopy_add_eq_crossing_change_homotopy` and `TauCeti.GridDiagram.unblockedDifferential_crossingChangeHomotopy_add_eq_of_mem_columnArc_crossin` and `TauCeti.GridDiagram.unblockedDifferential_crossingChangeHomotopy_add_eq_of_notMem_columnArc_cros` give the crossing-change chain homotopy equations `∂H + H∂ = w + ΨΦ`, `∂H + H∂ = V_b + ΨΦ`, and `∂H + H∂ = V_a + ΨΦ` over any commutative semiring of characteristic two.
- `TauCeti.GridDiagram.crossingChange_homotopy`: the Ozsváth--Stipsicz--Szabó paired crossing-change chain homotopy theorem under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Crossing-change chain homotopy theorem relating forward and reverse pentagon commutation maps across an interleaving column swap via hexagon-counting homotopies. (2 declarations; Ozsváth, Stipsicz & Szabó 2015; Sarkar 2011)

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Sarkar 2011](https://doi.org/10.4310/mrl.2011.v18.n6.a13), *Grid diagrams and the Ozsváth-Szabó tau-invariant*


### Ozsváth–Szabó Knot Genus Detection and Ghiggini–Ni Fiberedness Detection

`PaperLib.KnotTheory.FloerHomology.GenusFiberedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/GenusFiberedness.lean) · 39 public theorems · 2 definitions · 1,056 lines

Flags: **2 megatheorems** (stated, not proved) · 15 results depend on megatheorems

This module records two classical theorems of Heegaard Floer knot homology in their combinatorial grid-homology formulation (`TauCeti.GridDiagram.IsKnot.bigradedSimplyBlockedHomologyPoincareSeries`), together with unconditional base-case computations, hypothesis-sharpness counterexamples, and formal consequences under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ozsváth–Szabó Knot Genus Detection (2004)** (`PaperLib.KnotTheory.FloerHomology.GenusFiberedness.ozsvathSzabo_knotGenus_detection`): for every knot grid diagram `G` presenting a smooth knot `K : S¹ → S³` (`GridDiagram.IsKnot.Presents hG K`), every blocked column `i`, and every field `R` of characteristic `2`, the Seifert genus `seifertGenus K` is finite and equals the maximal supported Alexander degree `Bigraded.maxAlexanderDegree` of the simply blocked grid homology Poincaré series `hG.bigradedSimplyBlockedHomologyPoincareSeries R i`.
2. **Ozsváth–Szabó (2005) / Ghiggini (2008) / Ni (2007) Fiberedness Detection** (`PaperLib.KnotTheory.FloerHomology.GenusFiberedness.ozsvathSzabo_ni_fiberedness_detection`): under the same hypotheses, `K` is a fibered knot (`PaperLib.KnotTheory.FloerHomology.IsFiberedKnot`) if and only if the top-Alexander-degree dimension `Bigraded.topAlexanderDim` of `hG.bigradedSimplyBlockedHomologyPoincareSeries R i` equals `1`.

**Megatheorems (literature results taken as axioms)**

- `ozsvathSzabo_knotGenus_detection` — Ozsváth–Szabó Knot Genus Detection Theorem (2004) [Ozsváth & Szabó 2004; Ozsváth & Szabó 2004; Manolescu, Ozsváth, Szabó & Thurston 2007; Ozsváth, Stipsicz & Szabó 2015]
- `ozsvathSzabo_ni_fiberedness_detection` — Ozsváth–Szabó (2005) / Ghiggini (2008) / Ni (2007) Fiberedness Detection Theorem [Ni 2007; Ghiggini 2008; Ozsváth & Szabó 2005; Manolescu, Ozsváth, Szabó & Thurston 2007]

**Main definitions**

- All public declarations live in `namespace PaperLib.KnotTheory.FloerHomology.GenusFiberedness`.
- `alexOneGenusOneSeries`: model bigraded Poincaré series with trivial Alexander-graded Euler characteristic `1`, maximal Alexander degree `1`, and top Alexander dimension `2`.
- `fiveTwoKnotSeries`: model bigraded Poincaré series for the non-fibered genus-`1` twist knot `5₂`.

**Main results**

- ### Unconditional results (standard Lean axioms)
- `bigradedSimplyBlockedHomologyPoincareSeries_unknot`: simply blocked Poincaré series of `GridDiagram.unknot n` (at blocked column `0`) equals `1` for all `n`.
- `maxAlexanderDegree_twoByTwo`, `topAlexanderDim_twoByTwo`, `totalDim_twoByTwo`, `maxAlexanderDegree_unknot_grid`, `topAlexanderDim_unknot_grid`, `totalDim_unknot_grid`: Alexander-degree and rank computations on standard unknot grids.
- `not_presents_rightHandedTrefoil_twoByTwo`: negative witness refuting `Presents` on `(twoByTwo, rightHandedTrefoil)`.
- `alexanderDim_torusLink_eq_zero_of_gt`, `alexanderDim_torusLink_top_pos`, `maxAlexanderDegree_torusLink`, `maxAlexanderDegree_torusLink_one_two`, `maxAlexanderDegree_torusLink_two_three`: exact top Alexander degree `p * q / 2` for all torus knot grids `GridDiagram.torusLink p q`.
- `genus_detection_sharpness_drop_presents`, `fullyBlocked_unknot_sharpness`, `alexOneGenusOneSeries_def`, `euler_alexOneGenusOneSeries`, `maxAlexanderDegree_alexOneGenusOneSeries`, `topAlexanderDim_alexOneGenusOneSeries`, `fiveTwoKnotSeries_def`, `maxAlexanderDegree_fiveTwoKnotSeries`, `topAlexanderDim_fiveTwoKnotSeries`, `totalDim_fiveTwoKnotSeries`, `coeff_euler_fiveTwoKnotSeries_one`: hypothesis-sharpness counterexamples.
- ### Published `megatheorem` pillars
- `ozsvathSzabo_knotGenus_detection`: Ozsváth–Szabó (2004) knot genus detection in its combinatorial grid-homology formulation (Manolescu–Ozsváth–Szabó–Thurston 2007).
- `ozsvathSzabo_ni_fiberedness_detection`: Ozsváth–Szabó (2005) / Ghiggini (2008) / Ni (2007) fiberedness detection in its combinatorial grid-homology formulation.
- ### `@[megatheorem_corollary]` consequences
- `seifertGenus_lt_top_of_presents`, `bigradedSimplyBlockedHomologyPoincareSeries_ne_zero_of_presents`, `maxAlexanderDegree_eq_seifertGenus_of_presents`, `maxAlexanderDegree_eq_of_presents_both`, `topAlexanderDim_eq_one_iff_of_presents_both`, `seifertGenus_eq_zero_iff_maxAlexanderDegree_eq_zero`, `isFiberedKnot_of_totalDim_eq_one`, `seifertGenus_eq_zero_and_isFiberedKnot_of_poincareSeries_eq_one`, `not_isFiberedKnot_of_topAlexanderDim_ne_one`, `le_seifertGenus_of_alexanderDim_ne_zero`, `le_seifertGenus_of_coeff_gradedSimplyBlockedHomologyEulerChar_ne_zero`, `seifertGenus_eq_of_presents_torusLink`, `seifertGenus_eq_one_of_presents_torusLink_one_two`, `not_presents_torusLink_unknot`, `not_smoothAmbientIsotopic_unknot_of_presents_torusLink`.

**Literature-linked results**

- *theorem, exact match* — Ozsváth–Szabó knot genus detection theorem (2004, Theorem 1.2) in its combinatorial simply blocked grid homology formulation (Manolescu–Ozsváth–Szabó–Thurston 2007, Theorem 1.2; Ozsváth–Stipsicz–Szabó 2015): Seifert genus equals the maximal supported Alexander degree of simply blocked grid homology. (1 declaration; Ozsváth & Szabó 2004; Ozsváth & Szabó 2004; Manolescu, Ozsváth, Szabó & Thurston 2007; Ozsváth, Stipsicz & Szabó 2015)
- *theorem, exact match* — Ozsváth–Szabó (2005) / Ghiggini (2008) / Ni (2007, Theorem 1.1) fiberedness detection theorem in its combinatorial grid homology formulation: a smooth knot in S^3 is fibered iff the top-Alexander-degree dimension of G-hat / HFK-hat equals 1. (1 declaration; Ni 2007; Ghiggini 2008; Ozsváth & Szabó 2005; Manolescu, Ozsváth, Szabó & Thurston 2007)
- *theorem, close match* — Simply blocked Poincaré series of standard unknot grids, exact top Alexander degree of torus knot grids, and exact Seifert genus pq/2 for (p+1, q+1) torus knots. (3 declarations; Ozsváth, Stipsicz & Szabó 2015)

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*; [Ozsváth & Szabó 2004](https://doi.org/10.1016/j.aim.2003.05.001), *Holomorphic disks and knot invariants*; [Ozsváth & Szabó 2004](https://doi.org/10.2140/gt.2004.8.311), *Holomorphic disks and genus bounds*; [Ni 2007](https://doi.org/10.1007/s00222-007-0075-9), *Knot Floer homology detects fibred knots*; [Ghiggini 2008](https://doi.org/10.1353/ajm.0.0016), *Knot Floer homology detects genus-one fibred knots*; [Ozsváth & Szabó 2005](https://doi.org/10.1215/s0012-7094-04-12912-4), *Heegaard Floer homology and contact structures*


### Polynomial Torsion Order and Mutual Power Intertwining on Graded Modules

`PaperLib.KnotTheory.FloerHomology.GradedPolynomialTorsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/GradedPolynomialTorsion.lean) · 69 public theorems · 5 definitions · 820 lines

Flags: 1 formalization caveat

In minus knot Floer homology $HFK^-(K)$ and unblocked knot grid homology $GH^-(G)$ over $k[U]$ ($U = X$), as well as in equivariant link homologies over univariate polynomial rings, the homology module $M$ splits into a free polynomial tower and its torsion submodule `Submodule.torsion k[X] M`. While the concordance invariant $\tau$ records minus the top degree of the free tower, the minimal exponent $\mathfrak{t}_k(M) \in \mathbb{N}$ such that $X^{\mathfrak{t}}$ annihilates `Submodule.torsion k[X] M` defines the Alishahi--Eftekhary polynomial torsion order.

**Main declarations**

- `Module.IsXPowTorsionBoundedBy`, `Module.HasBoundedXPowTorsion`, `Module.polyTorsionOrder`: uniform annihilation of `Submodule.torsion k[X] M` by $X^n$, existence of a finite annihilating exponent, and the minimal annihilating exponent $\mathfrak{t}_k(M) \in \mathbb{N}$.
- `Module.isXPowTorsionBoundedBy_polyTorsionOrder`, `Module.polyTorsionOrder_le_iff`, `Module.lt_polyTorsionOrder_iff`, `Module.polyTorsionOrder_eq_zero_iff`: guarded extremal characterizations of `Module.polyTorsionOrder` under `Module.HasBoundedXPowTorsion`.
- `Module.polyTorsionOrder_eq_of_linearEquiv`, `Module.polyTorsionOrder_prod`: invariance under $k[X]$-linear equivalences and exact maximum formula on binary direct products.
- `TauCeti.InternalGrading.hasBoundedXPowTorsion`, `TauCeti.InternalGrading.torsion_eq_torsionBy_X_pow_polyTorsionOrder`: unconditional bounded $X$-power torsion on finitely generated $\mathbb{Z}$-graded $k[X]$-modules over a field when $X$ strictly lowers degree.
- `TauCeti.GridDiagram.IsKnot.torsionOrder`, `TauCeti.GridDiagram.IsKnot.hasBoundedXPowTorsion_unblockedHomology`, `TauCeti.GridDiagram.IsKnot.UnblockedHomologyIsomorphic.torsionOrder_eq`, `TauCeti.GridDiagram.IsKnot.torsionOrder_eq_of_movesTo`: the polynomial torsion order of unblocked knot grid homology $GH^-(G)$ and its invariance under arbitrary sequences of grid moves.
- `Module.polyTorsionOrder_self`, `Module.isXPowTorsionBoundedBy_quotient_span_X_pow_iff`, `Module.polyTorsionOrder_quotient_span_X_pow`, `Module.polyTorsionOrder_self_prod_quotient_span_X_pow`, `Module.not_hasBoundedXPowTorsion_directSum_quotient_span_X_pow`: exact evaluations on free polynomial towers $k[X]$, truncated polynomial quotients $k[X]/(X^m)$, mixed towers, and an infinite direct sum failing bounded $X$-power torsion.
- `Module.HasMutualXPowMaps`, `Module.HasMutualXPowMaps.abs_polyTorsionOrder_sub_le`, `Module.hasMutualXPowMaps_quotient_span_X_pow_iff`: mutual $X^m$-intertwining homomorphisms, the Alishahi--Eftekhary Lipschitz inequality $|\mathfrak{t}_k(M) - \mathfrak{t}_k(N)| \le m$, and its global sharpness across all truncated polynomial quotients $k[X]/(X^a)$ and $k[X]/(X^b)$.
- `TauCeti.InternalGrading.supNonTorsionDegree_sandwich_of_mutual_X_pow_smul`, `TauCeti.GridDiagram.IsKnot.abs_torsionOrder_sub_le_of_hasMutualXPowMaps`, `TauCeti.GridDiagram.IsKnot.tau_sandwich_of_mutual_X_pow_smul`: homogeneous degree-shift sandwiches on supremal non-torsion degrees and simultaneous cobordism/crossing-change bounds on knot grid homology.

**Sources**: [Alishahi & Eftekhary 2020](https://doi.org/10.2140/gt.2020.24.2435), *Knot Floer homology and the unknotting number*; [Juhász, Miller & Zemke 2020](https://doi.org/10.1112/topo.12170), *Knot cobordisms, bridge index, and torsion in Floer homology*; [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*


### Grid Link Gordian Distance, Concordance Symmetries, and Torus Knot Bounds

`PaperLib.KnotTheory.FloerHomology.GridConcordance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/GridConcordance.lean) · 69 public theorems · 1 definitions · 710 lines

Let `TauCeti.GridLink` be the type of grid links — toroidal grid diagrams of arbitrary size modulo cyclic permutations, row and column commutations, and corner stabilizations and destabilizations. Two distinct grid links are adjacent in `TauCeti.GridLink.crossingChangeGraph` when they are represented by grid diagrams of the same size related by a single row or column cross-commutation (`TauCeti.GridLink.IsCrossingChange`). This module develops the two-variable extended Gordian distance on `TauCeti.GridLink`, the diagram-symmetry invariance of the Ozsváth–Stipsicz–Szabó concordance invariant `τ`, the division-free concordance formula and Milnor unknotting comparison on standard torus knot grids together with infinite grid-knot separation, and the unique stabilization factorization comparing fully blocked grid Euler characteristics with Seifert-matrix Alexander polynomials.

**Main declarations**

- `TauCeti.GridLink.gordianEdist`: the two-variable extended Gordian distance $d_{\mathrm{G}}(L, L') \in \mathbb{N}_\infty$ on grid links, defined as extended graph distance in `TauCeti.GridLink.crossingChangeGraph`.
- `TauCeti.GridLink.gordianEdist_self`, `TauCeti.GridLink.gordianEdist_eq_zero_iff`, `TauCeti.GridLink.gordianEdist_comm`, `TauCeti.GridLink.gordianEdist_triangle`, `TauCeti.GridLink.IsCrossingChange.gordianEdist_le_one`, `TauCeti.GridLink.gordianEdist_eq_one_iff`, `TauCeti.GridLink.gordianEdist_le_one_iff`: extended metric laws and single-crossing-change characterizations of Gordian distance.
- `TauCeti.GridLink.gordianEdist_unknot_right`, `TauCeti.GridLink.gordianEdist_unknot_left`, `TauCeti.GridLink.unknottingNumber_le_gordianEdist_add`: specialization of Gordian distance at `TauCeti.GridLink.unknot` to `TauCeti.GridLink.unknottingNumber` and the Lipschitz inequality $u(L) \le d_{\mathrm{G}}(L, L') + u(L')$.
- `TauCeti.GridLink.gordianEdist_transpose`, `TauCeti.GridLink.componentCount_eq_of_gordianEdist_ne_top`, `TauCeti.GridLink.isKnot_iff_of_gordianEdist_ne_top`, `TauCeti.GridLink.gordianEdist_eq_top_of_componentCount_ne`, `TauCeti.GridLink.gordianEdist_toGridLink_torusLink_one_one_of_isKnot`: diagonal-reflection isometry, component-count conservation, and infinite-distance witnesses between multi-component torus links and knots.
- `TauCeti.GridDiagram.IsKnot.tau_rotate`, `TauCeti.GridDiagram.IsKnot.tau_of_isKnot_transpose`, `TauCeti.GridLink.IsKnot.tau_of_isKnot_transpose` (with `TauCeti.GridDiagram.IsKnot.tau_transpose` and `TauCeti.GridLink.IsKnot.tau_transpose` re-exported from `TauCeti`): invariance of $\tau_K$ under diagonal reflection and toroidal half-turn over any commutative ring `K` of characteristic two.
- `TauCeti.GridDiagram.even_mul_of_coprime_add_one`, `TauCeti.GridDiagram.two_dvd_mul_of_coprime_add_one`, `TauCeti.GridDiagram.natAbs_tau_torusLink`, `TauCeti.GridDiagram.abs_tau_torusLink`, `TauCeti.GridLink.natAbs_tau_toGridLink_torusLink`, `TauCeti.GridLink.unknottingNumber_toGridLink_torusLink_le_natAbs_tau`: parity of $pq$, division-free integer formula $\tau_K(G_{p,q}) = \tau_K(L_{p,q}) = -(pq / 2)$, and the Milnor unknotting upper bound $u(L_{p,q}) \le |\tau_K(L_{p,q})|$ over a field `K` of characteristic two.
- `TauCeti.GridDiagram.tau_torusLink_one_two_mul`, `TauCeti.GridLink.tau_toGridLink_torusLink_one_two_mul`, `TauCeti.GridLink.injective_toGridLink_torusLink_one_two_mul`, `TauCeti.GridLink.toGridLink_torusLink_one_two_mul_eq_unknot_iff`, `TauCeti.GridLink.toGridLink_torusLink_one_two_ne_unknot`, `TauCeti.GridLink.unknottingNumber_toGridLink_torusLink_one_two`, `TauCeti.GridLink.gordianEdist_toGridLink_torusLink_one_two_mul_succ`: exact concordance values, injectivity of $k \mapsto L_{1, 2k}$ into `TauCeti.GridLink`, exact unknotting number $1$ of the trefoil grid link, and exact unit Gordian distance between consecutive $(2, 2k + 1)$ torus knots.
- `LaurentPolynomial.one_sub_T_ne_zero`, `LaurentPolynomial.one_sub_T_neg_two_ne_zero`, `LaurentPolynomial.one_sub_T_pow_ne_zero`, `LaurentPolynomial.one_sub_T_neg_two_pow_ne_zero`, `LaurentPolynomial.mul_right_inj_of_one_sub_T_pow`, `LaurentPolynomial.mul_right_inj_of_one_sub_T_neg_two_pow`, `TauCeti.OddComponentGridDiagram.gradedHomologyEulerChar_torusLink_one_two_eq_mul_alexander`, `TauCeti.OddComponentGridDiagram.gradedHomologyEulerChar_figureEight_eq_mul_alexander`: regularity of $(1 - T^{-2})^k$ and unique factorization of the trefoil and figure-eight fully blocked grid Euler characteristics via variable-doubled Seifert-matrix Alexander polynomials.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.615), *Knot Floer homology and the four-ball genus*; [Murakami 1985](https://doi.org/10.1007/bf01455526), *Some metrics on classical knots*


### Grid Crossing-Change Homotopies, the Milnor Unknotting Formula, and Torsion-Order Bounds

`PaperLib.KnotTheory.FloerHomology.GridCrossingChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/GridCrossingChange.lean) · 30 public theorems · 2 definitions · 1,071 lines

In combinatorial knot Floer homology (Ozsváth--Stipsicz--Szabó, *Grid Homology for Knots and Links*, Chapter 6; Sarkar 2011; Alishahi--Eftekhary 2020), exchanging two cyclically adjacent interleaving columns of a grid diagram `G` realizes a crossing change on the presented link. The pentagon-counting commutation maps `Φ : GC⁻(G) → GC⁻(G')` and `Ψ : GC⁻(G') → GC⁻(G)` turning in rows `G.O a` and `G.X b` satisfy the hexagon chain-homotopy identities `∂H + H∂ = V_b + ΨΦ` and `∂'H' + H'∂' = V_a + ΦΨ`, proved unconditionally under standard Lean axioms in `PaperLib.Topology.FloerKnotHomology.CrossingChangeHomotopy`.

**Main declarations**

- `TauCeti.GridLink.IsKnot.torsionOrder`, `TauCeti.GridLink.IsKnot.torsionOrder_toGridLink`, `TauCeti.GridDiagram.IsKnot.torsionOrder_unknot`, `TauCeti.GridLink.IsKnot.torsionOrder_unknot`, `TauCeti.GridDiagram.IsKnot.torsionOrder_transpose`, `TauCeti.GridLink.IsKnot.torsionOrder_transpose`: knot-level polynomial torsion order, exact vanishing on unknots, and diagonal-reflection invariance.
- `TauCeti.GridDiagram.IsKnot.hasMutualXPowMaps_swapColumns_one_of_homotopy`, `TauCeti.GridDiagram.IsKnot.abs_torsionOrder_swapColumns_sub_le_one_of_homotopy`, `TauCeti.GridLink.natAbs_sub_le_gordianEdist_of_isCrossingChange`: algebraic bridge from chain homotopies to `Module.HasMutualXPowMaps`, torsion-order Lipschitz bounds, and Gordian distance bounds.
- `TauCeti.GridLink.unknot_crossingChange_base_witness`, `TauCeti.GridLink.trefoil_crossingChange_base_witness`, `TauCeti.GridDiagram.crossingChange_sharpness_reverse_order`, `TauCeti.GridDiagram.IsKnot.crossingChange_sharpness_non_interleaving`: base-case witnesses and hypothesis-sharpness counterexamples.
- `TauCeti.GridDiagram.IsKnot.tau_swapColumns_mem_Icc`, `TauCeti.GridDiagram.IsKnot.abs_tau_swapColumns_sub_le_one`, `TauCeti.GridDiagram.IsKnot.hasMutualXPowMaps_swapColumns_one`, `TauCeti.GridDiagram.IsKnot.abs_torsionOrder_swapColumns_sub_le_one`, `TauCeti.GridLink.IsKnot.abs_tau_sub_le_one_of_isCrossingChange`, `TauCeti.GridLink.IsKnot.abs_tau_sub_le_gordianEdist`, `TauCeti.GridLink.IsKnot.natAbs_tau_le_unknottingNumber_grid_crossing_change`, `TauCeti.GridLink.unknottingNumber_toGridLink_torusLink`, `TauCeti.GridLink.unknottingNumber_toGridLink_torusLink_one_two_mul`, `TauCeti.GridLink.unknottingNumber_toGridLink_torusLink_two_three`, `TauCeti.GridLink.gordianEdist_toGridLink_torusLink_one_two_mul`, `TauCeti.GridLink.IsKnot.abs_torsionOrder_sub_le_one_of_isCrossingChange`, `TauCeti.GridLink.IsKnot.abs_torsionOrder_sub_le_gordianEdist`, `TauCeti.GridLink.IsKnot.torsionOrder_le_unknottingNumber`, `TauCeti.GridDiagram.IsKnot.not_isTorsion_unblockedHomology_of_unknottingNumber_ne_top`: unconditional consequences under standard Lean axioms of `TauCeti.GridDiagram.crossingChange_homotopy`.

**Literature-linked results**

- *theorem, close match* — Milnor's unknotting formula u(T_{p+1, q+1}) = pq/2 and exact Gordian distances between (2, 2k + 1) torus knots, proved combinatorially on grid links. (3 declarations; Kronheimer & Mrowka 1993; Ozsváth, Stipsicz & Szabó 2015)

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Sarkar 2011](https://doi.org/10.4310/mrl.2011.v18.n6.a13), *Grid diagrams and the Ozsváth-Szabó tau-invariant*; [Alishahi & Eftekhary 2020](https://doi.org/10.2140/gt.2020.24.2435), *Knot Floer homology and the unknotting number*; [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.615), *Knot Floer homology and the four-ball genus*; [Kronheimer & Mrowka 1993](https://doi.org/10.1016/0040-9383(93)90051-v), *Gauge theory for embedded surfaces, I*


### Universal Unknotting Finiteness, Rank-One Grid Homology Structure, and Trefoil Torsion Order

`PaperLib.KnotTheory.FloerHomology.GridHomologyStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/GridHomologyStructure.lean) · 23 public theorems · 5 definitions · 1,287 lines

Under standard Lean axioms, structural theorems for knot grid homology and crossing-change geometry on toroidal grids:

1. **Universal finiteness of unknotting number and Gordian distance on grid knots**: orientation reversal is a `GridLink.gordianEdist` isometry, every knot grid admits a finite crossing-change sequence to `GridLink.unknot`, and the Alishahi--Eftekhary bounds become finite-valued `|(t_K(L) : ℤ) - t_K(L')| ≤ d_G(L, L').toNat` and `t_K(L) ≤ u(L).toNat`.
2. **Rank-one PID structure theorem for `GH⁻(G; K)`**: over any `[Field K] [CharP K 2]`, `GH⁻(unknot 0; K) ≃ₗ[K[X]] K[X]`, and walking along a finite unknotting sequence gives `dim_{Frac(K[X])}(Frac(K[X]) ⊗_{K[X]} GH⁻(G; K)) = 1`, unconditional non-torsion, free-plus-torsion splitting, the `X`-primary PID decomposition `GH⁻(G; K) ≃ₗ[K[X]] K[X] × ∏_{i : Fin k} K[X] / (X^{m_i})` (`m_i ≥ 1`, `t_K(G) = sup_i m_i`), and `t_K(G) ≤ 1 ↔ GH⁻(G; K) ≃ K[X] × (K[X]/(X))^k`.
3. **Simply blocked rank formula `1 + 2k` and exact trefoil torsion order**: from the specialization exact sequence, `totalDim(GH-hat(G, i; K)) = 1 + 2k` and `t_K(G) = 0 ↔ totalDim(GH-hat(G, i; K)) = 1`. Together with the `ZMod 2` Euler-characteristic bound on `torusLink 1 2` and scalar retraction `t_{ZMod 2}(G) ≤ t_K(G)`, this gives `t_K(torusLink 1 2) = 1` over every field `K` of characteristic two.

**Main declarations**

- `TauCeti.GridLink.isCrossingChange_reverse`, `TauCeti.GridLink.gordianEdist_reverse`, `TauCeti.GridLink.unknottingNumber_reverse`, `TauCeti.GridLink.IsKnot.unknottingNumber_ne_top`, `TauCeti.GridLink.IsKnot.gordianEdist_ne_top`, `TauCeti.GridLink.IsKnot.exists_walk_length_eq_gordianEdist`, `TauCeti.GridLink.IsKnot.exists_walk_length_eq_unknottingNumber`, `TauCeti.GridLink.IsKnot.abs_torsionOrder_sub_le_gordianEdist_toNat`, `TauCeti.GridLink.IsKnot.torsionOrder_le_unknottingNumber_toNat`.
- `TauCeti.GridDiagram.unblockedHomologyEquivUnknotZero`, `TauCeti.GridDiagram.IsKnot.finrank_baseChange_unblockedHomology_eq_one`, `TauCeti.GridDiagram.IsKnot.unblockedHomology_not_isTorsion`, `TauCeti.GridDiagram.IsKnot.exists_unblockedHomology_equiv_free_prod_torsion`, `TauCeti.GridDiagram.IsKnot.exists_unblockedHomology_pid_decomposition`, `TauCeti.GridDiagram.IsKnot.torsionOrder_le_one_iff_exists_unblockedHomology_equiv_quotient_X`.
- `TauCeti.GridDiagram.IsKnot.totalDim_bigradedSimplyBlockedHomologyPoincareSeries_eq`, `TauCeti.GridDiagram.IsKnot.torsionOrder_eq_zero_iff_totalDim_simplyBlocked_eq_one`, `TauCeti.GridDiagram.IsKnot.torsionOrder_zmod_two_le`, `TauCeti.GridDiagram.IsKnot.torsionOrder_torusLink_one_two`, `TauCeti.GridLink.IsKnot.torsionOrder_toGridLink_torusLink_one_two`, `TauCeti.GridDiagram.IsKnot.exists_unblockedHomology_torusLink_one_two_equiv_quotient_X`.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Alishahi & Eftekhary 2020](https://doi.org/10.2140/gt.2020.24.2435), *Knot Floer homology and the unknotting number*


### Fibered Knots and Canonical Stereographic Embedding into `S³`

`PaperLib.KnotTheory.FloerHomology.GridRealization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/GridRealization/Basic.lean) · 27 public theorems · 7 definitions · 537 lines

This module provides (under standard Lean axioms) topological foundations for fibered knots and the canonical stereographic embedding of `ℝ³` into `S³`:

1. **Fibered knots (`PaperLib.KnotTheory.FloerHomology.IsFiberedKnot`)**: a loop `f : Circle → X` in a topological space `X` is *fibered* when it admits a solid torus neighbourhood `Φ : SolidTorus → X` whose exterior `knotExterior (Φ := Φ)` fibers over the circle (`TauCeti.FibersOverCircle`). We establish invariance under ambient homeomorphisms, circle reparametrizations, ambient diffeomorphisms, and smooth ambient isotopies; prove that every trivial product `F × Circle` (with `F` nonempty) fibers over the circle via `MappingTorus (Homeomorph.refl F) ≃ₜ F × UnitAddCircle`; deduce that the unknot `TauCeti.unknot` is fibered (`PaperLib.KnotTheory.FloerHomology.isFiberedKnot_unknot`); and record the non-tautology witness that constant loops are not fibered (`PaperLib.KnotTheory.FloerHomology.not_isFiberedKnot_const`).
2. **Canonical stereographic embedding (`PaperLib.KnotTheory.FloerHomology.stereographicInvThree`)**: inverse stereographic projection from `stereographicNorthPole = (0, 0, 0, 1) ∈ S³` embeds `ℝ³` openly into `S³`, extends every self-homeomorphism of `ℝ³` to a self-homeomorphism of `S³` (`PaperLib.KnotTheory.FloerHomology.extendHomeomorphToSphere`), and maps the circle of radius `2` in the `xy`-plane onto `Set.range TauCeti.unknot`.

**Main definitions**

- `PaperLib.KnotTheory.FloerHomology.MappingTorus.homeomorphProdUnitAddCircle`: canonical identification `MappingTorus (Homeomorph.refl F) ≃ₜ F × UnitAddCircle`.
- `PaperLib.KnotTheory.FloerHomology.IsFiberedKnot`: fiberedness predicate for loops `Circle → X` via circle-fibered solid torus exteriors.
- `PaperLib.KnotTheory.FloerHomology.stereographicNorthPole`, `PaperLib.KnotTheory.FloerHomology.euclideanThreeEquivOrth`, `PaperLib.KnotTheory.FloerHomology.onePointEuclideanThreeHomeoSphere`, `PaperLib.KnotTheory.FloerHomology.stereographicInvThree`, `PaperLib.KnotTheory.FloerHomology.extendHomeomorphToSphere`: canonical inverse stereographic embedding of `ℝ³` into `S³` and one-point-compactification extension of self-homeomorphisms.

**Main results**

- `PaperLib.KnotTheory.FloerHomology.fibersOverCircle_prod_circle`, `PaperLib.KnotTheory.FloerHomology.fibersOverCircle_solidTorus`: fibering over the circle for products `F × Circle` (with `F` nonempty) and `SolidTorus`.
- `PaperLib.KnotTheory.FloerHomology.isFiberedKnot_iff`, `PaperLib.KnotTheory.FloerHomology.IsFiberedKnot.of_homeomorph`, `PaperLib.KnotTheory.FloerHomology.isFiberedKnot_comp_homeomorph_iff`, `PaperLib.KnotTheory.FloerHomology.IsFiberedKnot.comp_circleHomeomorph`, `PaperLib.KnotTheory.FloerHomology.isFiberedKnot_comp_circleHomeomorph_iff`, `PaperLib.KnotTheory.FloerHomology.isFiberedKnot_transDiffeomorph`, `PaperLib.KnotTheory.FloerHomology.isFiberedKnot_transDiffeomorph_iff`, `PaperLib.KnotTheory.FloerHomology.IsFiberedKnot.of_smoothAmbientIsotopic`, `PaperLib.KnotTheory.FloerHomology.isFiberedKnot_iff_of_smoothAmbientIsotopic`, `PaperLib.KnotTheory.FloerHomology.isFiberedKnot_unknot`, `PaperLib.KnotTheory.FloerHomology.not_isFiberedKnot_const`: characterizations, invariances, unknot witness, and non-tautology constant-loop witness for fibered knots.
- `PaperLib.KnotTheory.FloerHomology.norm_stereographicNorthPole`, `PaperLib.KnotTheory.FloerHomology.coe_euclideanThreeEquivOrth_apply`, `PaperLib.KnotTheory.FloerHomology.onePointEuclideanThreeHomeoSphere_coe`, `PaperLib.KnotTheory.FloerHomology.onePointEuclideanThreeHomeoSphere_infty`, `PaperLib.KnotTheory.FloerHomology.stereographicInvThree_eq_stereoInvFun`, `PaperLib.KnotTheory.FloerHomology.isOpenEmbedding_stereographicInvThree`, `PaperLib.KnotTheory.FloerHomology.isEmbedding_stereographicInvThree`, `PaperLib.KnotTheory.FloerHomology.extendHomeomorphToSphere_refl`, `PaperLib.KnotTheory.FloerHomology.extendHomeomorphToSphere_symm`, `PaperLib.KnotTheory.FloerHomology.extendHomeomorphToSphere_trans`, `PaperLib.KnotTheory.FloerHomology.extendHomeomorphToSphere_northPole`, `PaperLib.KnotTheory.FloerHomology.extendHomeomorphToSphere_stereographicInvThree`, `PaperLib.KnotTheory.FloerHomology.image_stereographicInvThree_circle_radius_two`: explicit formulas, openness, embedding, extension functoriality, and radius-`2` circle unknot image.

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Bigraded Alexander-Degree Invariants on Poincaré Series

`PaperLib.KnotTheory.FloerHomology.GridRealization.Bigraded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/GridRealization/Bigraded.lean) · 35 public theorems · 3 definitions · 467 lines

This module defines (under standard Lean axioms) Alexander-degree invariants on bigraded Poincaré series `TauCeti.Bigraded.Series` (reusing `TauCeti.Bigraded.totalDim` and `TauCeti.Bigraded.euler`):

- `PaperLib.KnotTheory.FloerHomology.Bigraded.alexanderDim`: the Alexander-graded slice dimension summing `P.coeff (m, a)` over all Maslov gradings `m ∈ ℤ`.
- `PaperLib.KnotTheory.FloerHomology.Bigraded.maxAlexanderDegree`: the maximal supported Alexander degree valued in `WithBot ℤ` (with `⊥` on `0` so no totalized junk value arises).
- `PaperLib.KnotTheory.FloerHomology.Bigraded.topAlexanderDim`: the dimension in the top supported Alexander degree (`0` on `0`).

**Main definitions**

- `PaperLib.KnotTheory.FloerHomology.Bigraded.alexanderDim`
- `PaperLib.KnotTheory.FloerHomology.Bigraded.maxAlexanderDegree`
- `PaperLib.KnotTheory.FloerHomology.Bigraded.topAlexanderDim`

**Main results**

- `PaperLib.KnotTheory.FloerHomology.Bigraded.alexanderDim_eq_zero_iff`, `PaperLib.KnotTheory.FloerHomology.Bigraded.alexanderDim_pos_iff`, `PaperLib.KnotTheory.FloerHomology.Bigraded.alexanderDim_le_totalDim`, `PaperLib.KnotTheory.FloerHomology.Bigraded.sum_alexanderDim_eq_totalDim`, `PaperLib.KnotTheory.FloerHomology.Bigraded.abs_coeff_euler_le_alexanderDim`, `PaperLib.KnotTheory.FloerHomology.Bigraded.alexanderDim_mul_W`, `PaperLib.KnotTheory.FloerHomology.Bigraded.alexanderDim_eq_of_coeff_equiv`.
- `PaperLib.KnotTheory.FloerHomology.Bigraded.maxAlexanderDegree_eq_bot_iff`, `PaperLib.KnotTheory.FloerHomology.Bigraded.le_maxAlexanderDegree_of_alexanderDim_ne_zero`, `PaperLib.KnotTheory.FloerHomology.Bigraded.alexanderDim_eq_zero_of_gt_maxAlexanderDegree`, `PaperLib.KnotTheory.FloerHomology.Bigraded.maxAlexanderDegree_eq_coe_iff`, `PaperLib.KnotTheory.FloerHomology.Bigraded.maxAlexanderDegree_mul_W`, `PaperLib.KnotTheory.FloerHomology.Bigraded.maxAlexanderDegree_mul_W_pow`.
- `PaperLib.KnotTheory.FloerHomology.Bigraded.topAlexanderDim_eq_zero_iff`, `PaperLib.KnotTheory.FloerHomology.Bigraded.topAlexanderDim_pos_iff`, `PaperLib.KnotTheory.FloerHomology.Bigraded.topAlexanderDim_le_totalDim`, `PaperLib.KnotTheory.FloerHomology.Bigraded.totalDim_eq_one_iff`, `PaperLib.KnotTheory.FloerHomology.Bigraded.topAlexanderDim_eq_one_of_totalDim_eq_one`, `PaperLib.KnotTheory.FloerHomology.Bigraded.topAlexanderDim_mul_W`, `PaperLib.KnotTheory.FloerHomology.Bigraded.topAlexanderDim_mul_W_pow`.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*


### Canonical Polygonal Realization and Grid Presentation of Knots in `S³`

`PaperLib.KnotTheory.FloerHomology.GridRealization.Polygon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/GridRealization/Polygon.lean) · 17 public theorems · 10 definitions · 874 lines

This module constructs the canonical spatial realization of a knot grid diagram `G : GridDiagram n` (`hG : G.IsKnot`) in `ℝ³` and `S³`, defines the grid-presentation predicate `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.Presents`, and proves (under standard Lean axioms) the base-case witness that the standard `2 × 2` grid diagram presents the unknot:

- **Canonical simple polygon in `ℝ³` (`PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.realizePolygon`)**: traversing the unique cycle of `G.componentPerm` with horizontal segments in `z = 0` and tented vertical bridges reaching `z = 1` produces a simple `3n`-vertex polygon in `ℝ³`, whose circle realization `realizeInEuclidean hG : Circle → ℝ³` is a closed topological embedding.
- **Spatial realization in `S³` (`PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.realizeInSphere`)**: composing `realizeInEuclidean hG` with inverse stereographic projection `PaperLib.KnotTheory.FloerHomology.stereographicInvThree` gives a closed topological embedding `Circle → S³`.
- **Grid presentation (`PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.Presents`)**: `Presents hG K` holds when a self-homeomorphism of `S³` carries `Set.range (realizeInSphere hG)` onto `Set.range K`. We prove invariance under ambient diffeomorphisms, smooth ambient isotopies, and marking swaps (`G.swapMarkings`), induced range and complement homeomorphisms, and the explicit witness `PaperLib.KnotTheory.FloerHomology.presents_unknot_twoByTwo`.

**Main definitions**

- `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.realizePolygon`: canonical simple `3n`-vertex polygon in `ℝ³` realizing a knot grid diagram.
- `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.realizeInEuclidean`: circle parametrization `Circle → ℝ³` of `realizePolygon`.
- `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.realizeInSphere`: spatial realization `Circle → S³` obtained via `stereographicInvThree`.
- `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.Presents`: grid-presentation predicate up to self-homeomorphism of `S³`.

**Main results**

- `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.realizePolygon_spec`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.range_realizeInEuclidean`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.isClosedEmbedding_realizeInEuclidean`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.range_realizeInSphere`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.isEmbedding_realizeInSphere`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.isClosedEmbedding_realizeInSphere`: boundary, range, and closed-embedding properties of the spatial realizations in `ℝ³` and `S³`.
- `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.presents_iff`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.Presents.transDiffeomorph`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.Presents.of_smoothAmbientIsotopic`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.presents_iff_of_smoothAmbientIsotopic`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.Presents.nonempty_range_homeomorph`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.Presents.nonempty_compl_homeomorph`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.range_realizeInEuclidean_swapMarkings`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.range_realizeInSphere_swapMarkings`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.presents_swapMarkings_iff`, `PaperLib.KnotTheory.FloerHomology.GridDiagram.IsKnot.Presents.swapMarkings`: characterizations, ambient isotopy and marking-swap invariance, and knot-complement homeomorphisms.
- `PaperLib.KnotTheory.FloerHomology.presents_unknot_twoByTwo`: explicit witness that `TauCeti.GridDiagram.twoByTwo` presents `TauCeti.unknot`.

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Cromwell 1995](https://doi.org/10.1016/0166-8641(94)00087-j), *Embedding knots and links in an open book I: Basic properties*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Combinatorial Hat Heegaard Floer Homology and Symmetrized Alexander Normalization

`PaperLib.KnotTheory.FloerHomology.HeegaardAlexander` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/HeegaardAlexander.lean) · 67 public theorems · 15 definitions · 981 lines

This module develops combinatorial hat Heegaard Floer homology on finite Heegaard region incidence systems (`TauCeti.HeegaardRegionSystem`) and establishes the shift classification and unique symmetrized Laurent normalization of absolute Alexander gradings:

1. **Combinatorial hat cycles, boundaries, and subquotient hat homology**: the kernel submodule `TauCeti.HeegaardRegionSystem.hatCycles`, image submodule `TauCeti.HeegaardRegionSystem.hatBoundaries`, pullback submodule `TauCeti.HeegaardRegionSystem.hatBoundariesInCycles`, and subquotient vector space `TauCeti.HeegaardRegionSystem.hatHomology` over `ZMod 2`, together with the rank-nullity identity when `hatDifferential` squares to zero, the canonical linear equivalence `TauCeti.HeegaardRegionSystem.hatHomologyEquivOfEqZero` when `hatDifferential = 0`, exact generator equivalences and `ZMod 2`-dimension evaluations on `circleTimesSphere`, `lensSpace`, and `trefoil ![1, 2]`, and non-vanishing differential and non-trivial boundary witnesses on singly pointed `trefoil (fun _ : Unit ↦ 1)` (including a square-zero Euler assignment with `finrank = 1`).
2. **Absolute Alexander gradings and homogeneous chain pieces**: the predicate `TauCeti.HeegaardRegionSystem.IsAbsoluteAlexanderGrading`, classification of all absolute Alexander gradings up to additive integer constants, anchored realizations `TauCeti.HeegaardRegionSystem.anchoredAlexanderGrading` when periodic Alexander values vanish and every pair of generators is connected by a domain, and preservation of the degree-`a` submodule `TauCeti.HeegaardRegionSystem.alexanderChainPiece` under `hatDifferential`.
3. **Symmetrized Laurent normalization and trefoil knot Floer Euler characteristic**: monomial-shift cancellation `LaurentPolynomial.T_mul_eq_self_iff` and inversion-symmetry pinning `LaurentPolynomial.invert_T_mul_eq_self_iff`, the generator Alexander Euler Laurent polynomial `TauCeti.HeegaardRegionSystem.alexanderEulerLaurent`, uniqueness of symmetric absolute Alexander gradings, and explicit evaluation on `trefoil ![1, 2]` matching the Conway-normalized Seifert Alexander polynomial `T - 1 + T⁻¹`.

**Main declarations**

- `TauCeti.HeegaardRegionSystem.hatCycles`, `TauCeti.HeegaardRegionSystem.hatBoundaries`, `TauCeti.HeegaardRegionSystem.hatBoundariesInCycles`, `TauCeti.HeegaardRegionSystem.hatHomology`, `TauCeti.HeegaardRegionSystem.hatHomologyMk`: combinatorial hat cycle, boundary, pullback, and subquotient homology over `ZMod 2`.
- `TauCeti.HeegaardRegionSystem.hatBoundaries_le_hatCycles`, `TauCeti.HeegaardRegionSystem.finrank_hatHomology_add_two_mul_finrank_hatBoundaries`, `TauCeti.HeegaardRegionSystem.hatHomologyEquivOfEqZero`, `TauCeti.HeegaardRegionSystem.finrank_hatHomology_of_eq_zero`: square-zero rank-nullity and choice-free linear equivalence when the hat differential vanishes.
- `TauCeti.HeegaardRegionSystem.circleTimesSphereGeneratorEquiv`, `TauCeti.HeegaardRegionSystem.lensSpaceGeneratorEquiv`, `TauCeti.HeegaardRegionSystem.trefoilGeneratorEquiv`, `TauCeti.HeegaardRegionSystem.finrank_hatHomology_circleTimesSphere_zero`, `TauCeti.HeegaardRegionSystem.finrank_hatHomology_lensSpace`, `TauCeti.HeegaardRegionSystem.finrank_hatHomology_trefoil`, `TauCeti.HeegaardRegionSystem.hatDifferential_trefoil_unit_ne_zero`, `TauCeti.HeegaardRegionSystem.hatBoundaries_trefoil_unit_ne_bot`, `TauCeti.HeegaardRegionSystem.finrank_hatHomology_trefoil_unit_torus`: genus-one dimensions (`2`, `p`, `3`) and singly pointed trefoil non-vanishing differential and square-zero `finrank = 1` witnesses.
- `TauCeti.HeegaardRegionSystem.IsAbsoluteAlexanderGrading`, `TauCeti.HeegaardRegionSystem.anchoredAlexanderGrading`, `TauCeti.HeegaardRegionSystem.alexanderChainPiece`, `TauCeti.HeegaardRegionSystem.alexanderEulerLaurent`: absolute Alexander gradings, anchored constructions, homogeneous Alexander chain pieces, and generator Alexander Euler Laurent polynomials.
- `LaurentPolynomial.T_mul_eq_self_iff`, `LaurentPolynomial.invert_T_mul_eq_self_iff`, `HeegaardRegionSystem.eq_of_isAbsoluteAlexanderGrading_of_invert_alexanderEulerLaurent_eq`, `TauCeti.HeegaardRegionSystem.trefoilAlexanderGrading`, `TauCeti.HeegaardRegionSystem.trefoilMaslovGrading`, `TauCeti.HeegaardRegionSystem.alexanderEulerLaurent_trefoil`, `TauCeti.HeegaardRegionSystem.alexanderEulerLaurent_trefoil_eq_alexander`, `TauCeti.HeegaardRegionSystem.eq_trefoilAlexanderGrading_of_invert_alexanderEulerLaurent_eq`, `TauCeti.HeegaardRegionSystem.invert_alexanderEulerLaurent_trefoil_add_one_ne_self`: uniqueness of symmetrized Alexander normalization, trefoil Euler characteristic, and non-symmetric shifted counterexample.

**Sources**: [Ozsváth & Szabó 2004](https://doi.org/10.1016/j.aim.2003.05.001), *Holomorphic disks and knot invariants*; [Ozsváth & Szabó 2004](https://doi.org/10.4007/annals.2004.159.1027), *Holomorphic disks and topological invariants for closed three-manifolds*; [Rasmussen 2003](https://doi.org/10.48550/arxiv.math/0306378), *Floer homology and knot complements*


### Bar-Natan–Lee Quadratic Frobenius Algebras

`PaperLib.KnotTheory.FloerHomology.KhovanovLee` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/KhovanovLee.lean) · 81 public theorems · 11 definitions · 795 lines

This module formalizes Bar-Natan's universal rank-two quadratic Frobenius coalgebra `QuadraticAlgebra R a b = R[X]/(X² - b X - a)` (`ω ^ 2 = a + b * ω`), Lee's semisimple deformation `QuadraticAlgebra R 1 0 = R[X]/(X² - 1)` with its diagonal eigenclasses and orthogonal idempotents, and the algebraic non-isomorphism between reduced quadratic Frobenius algebras and the nilpotent Khovanov circle algebra `R[ε]`:

1. **Bar-Natan Frobenius coalgebra on `QuadraticAlgebra R a b` (`QuadraticAlgebra.barNatanCounit`, `QuadraticAlgebra.barNatanComul`, `QuadraticAlgebra.barNatanCoalgebra`, `QuadraticAlgebra.barNatanCoalgEquivDualNumber`)**: the imaginary-coordinate counit `ε_{a,b}(x + y ω) = y` and dual comultiplication `Δ_{a,b}(x + y ω) = x • (1 ⊗ ω + ω ⊗ 1 - b • (1 ⊗ 1)) + y • (ω ⊗ ω + a • (1 ⊗ 1))`, installed as a cocommutative Frobenius `R`-coalgebra in scope `QuadraticAlgebra.BarNatan`, together with its nondegenerate associative Frobenius bilinear pairing, dual-basis Kronecker orthogonality between `![ω - b, 1]` and `![1, ω]`, the `R`-coalgebra isomorphism `QuadraticAlgebra R 0 0 ≃ₗc[R] R[ε]` onto `TauCeti.Khovanov.coalgebra`, and a group-like coalgebra witness on `QuadraticAlgebra ℤ 1 0` showing `Coalgebra.IsFrobenius` is non-tautological on rank-two free algebras.
2. **Lee algebra eigenclasses, orthogonal idempotents, and non-isomorphism with `R[ε]` (`QuadraticAlgebra.leePos`, `QuadraticAlgebra.leeNeg`, `QuadraticAlgebra.leeIdemPos`, `QuadraticAlgebra.leeIdemNeg`, `QuadraticAlgebra.isEmpty_ringEquiv_dualNumber`)**: diagonal comultiplication `Δ_{1,0}(1 + ω) = (1 + ω) ⊗ (1 + ω)` and `Δ_{1,0}(1 - ω) = -(1 - ω) ⊗ (1 - ω)`, normalized orthogonal idempotents when `Invertible 2`, emptiness of `R[ε] ≃+* QuadraticAlgebra R a b` and `R[ε] ≃ₐ[R] QuadraticAlgebra R a b` whenever `R` is nontrivial and `QuadraticAlgebra R a b` is reduced, and specializations to fields of characteristic `≠ 2`, `ℚ`, and `ℤ`, contrasted with `ZMod 2`.

**Main declarations**

- `QuadraticAlgebra.barNatanCounit`, `QuadraticAlgebra.barNatanComul`: Bar-Natan counit and comultiplication on `QuadraticAlgebra R a b`.
- `QuadraticAlgebra.barNatanCoalgebra`, `QuadraticAlgebra.barNatanIsCocomm`, `QuadraticAlgebra.barNatanIsFrobenius`: scoped cocommutative Frobenius coalgebra instances in `QuadraticAlgebra.BarNatan`.
- `QuadraticAlgebra.barNatanPairing`, `QuadraticAlgebra.barNatanCounit_dualBasis_mul_basis`, `QuadraticAlgebra.barNatan_counit_omega_sub_mul_smul_one_add_counit_smul_omega`: Frobenius bilinear pairing and dual-basis expansion on `QuadraticAlgebra R a b`.
- `QuadraticAlgebra.barNatanCoalgEquivDualNumber`: explicit `R`-coalgebra isomorphism `QuadraticAlgebra R 0 0 ≃ₗc[R] R[ε]` onto the Khovanov dual-number coalgebra.
- `QuadraticAlgebra.exists_isFrobenius_and_not_isFrobenius_coalgebra_int`: positive and negative `Coalgebra.IsFrobenius` witnesses on `QuadraticAlgebra ℤ 1 0`.
- `QuadraticAlgebra.leePos`, `QuadraticAlgebra.leeNeg`, `QuadraticAlgebra.leeIdemPos`, `QuadraticAlgebra.leeIdemNeg`: Lee eigenclasses and normalized orthogonal idempotents in `QuadraticAlgebra R 1 0`, with diagonal comultiplication identities.
- `QuadraticAlgebra.isEmpty_ringEquiv_dualNumber`, `QuadraticAlgebra.isEmpty_algEquiv_dualNumber`, `QuadraticAlgebra.isEmpty_algEquiv_dualNumber_of_ne_zero`, `QuadraticAlgebra.isEmpty_algEquiv_dualNumber_rat_lee`, `QuadraticAlgebra.isEmpty_algEquiv_dualNumber_int_lee`, `QuadraticAlgebra.nonempty_algEquiv_dualNumber_zmod_two_lee`: non-isomorphism between `R[ε]` and reduced quadratic / Lee algebras, contrasted with characteristic `2`.

**Sources**: [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*; [Lee 2005](https://doi.org/10.1016/j.aim.2004.10.015), *An endomorphism of the Khovanov invariant*; [Khovanov 2006](https://doi.org/10.4064/fm190-0-6), *Link homology and Frobenius extensions*


### Smooth Connecting Arc Between a Cancelling Minimum and Saddle

`PaperLib.KnotTheory.FloerHomology.MorseArc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/MorseArc.lean) · 1 public theorems · 2 definitions · 1,419 lines

Starting from the cancelling pair `(m₁, q)` produced by `MorseShear.exists_cancelling_saddle` and the aligned charts and flow primitives from `MorseOrbit`, this file builds a smooth global vector field `V` whose integral curve `α(t) = globalFlow V t m₁` traverses `m₁`, the ascending orbit to `q`, and the descending orbit toward the deeper minimum `m₂` injectively on `[a₀, b₀]`, coinciding with coordinate axes near `m₁` and `q` and having strictly signed energy derivative on every regular subinterval.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_connecting_arc`

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Morse Basin Decomposition and Minimal Saddle Target Points on Surfaces

`PaperLib.KnotTheory.FloerHomology.MorseBasin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/MorseBasin.lean) · 1 public theorems · 2 definitions · 1,085 lines

Given a Morse function `f` on a compact connected smooth 2-manifold `S` with at least two critical points of index `0` and an adapted pseudo-gradient `X`, this file locates a saddle `q` of minimal critical value lying in the closures of two distinct index-0 basins, and produces arbitrarily small cross-section points `(±r, s₁)` and `(∓r, s₂)` in `q`'s Morse chart lying in two distinct index-0 basins `W^s(m₁)` and `W^s(m₂)` (`m₁ ≠ m₂`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_saddle_target_points`

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Morse Critical-Point Cancellation on Compact Connected Surfaces

`PaperLib.KnotTheory.FloerHomology.MorseCancel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/MorseCancel.lean) · 1 public theorems · 2 definitions · 835 lines

Given a Morse function `f` on a compact connected smooth 2-manifold `S`, we cancel pairs of index-`0` and index-`1` critical points inside the cancellation tube produced by `TauCeti.exists_cancellation_tube`, without introducing new critical points or altering the index-`2` critical count. Iterating on `f` and then on `-f` produces a Morse function on `S` having exactly one index-`0` critical point and exactly one index-`2` critical point.

**Main result**

- `TauCeti.exists_isMorse_criticalCount_zero_two_eq_one`: every compact connected smooth 2-manifold carrying a Morse function admits a Morse function `g` with `criticalCount (𝓡 2) g 0 = 1` and `criticalCount (𝓡 2) g 2 = 1`.

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Chart Alignment and Orbit-Gluing Helpers for 2D Morse Cancellation

`PaperLib.KnotTheory.FloerHomology.MorseOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/MorseOrbit.lean) · 12 public theorems · 5 definitions · 1,307 lines

This module provides the local chart and flow primitives used by `MorseArc` to build a smooth connecting arc between a cancelling index-`0` / index-`1` pair on a compact 2-manifold:

1. Rotating a minimum Morse chart and aligning a saddle Morse chart along connecting orbits.
2. Reparameterizing and gluing integral curves of complete vector fields (`globalFlow`) along coordinate axes and regular orbit segments.
3. Constructing compactly supported radial-cutoff axis vector fields inside a Morse chart, together with quadratic-sublevel and axis-evaluation helpers.

**Public declarations** (extracted from source; the module docstring lists none)

`rotate_min_chart`, `globalFlow_axis_unit_speed`, `globalFlow_axis_reparam`, `globalFlow_eq_of_eqOn_Ioo`, `globalFlow_eq_neg_of_eqOn_Ioo`, `exists_chart_axis_field`, `isClosed_chart_quad_sublevel`, `chart_axis_eval_eq`, `mvfderiv_chart_axis_eq`, `align_saddle_chart`, `exists_aligned_arc_charts`

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Explicit Shear and Cancelling Saddle Pairs on Surfaces

`PaperLib.KnotTheory.FloerHomology.MorseShear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/MorseShear.lean) · 1 public theorems · 4 definitions · 1,136 lines

Using the saddle target points from `MorseBasin`, this file applies an explicit closed-form shear inside the saddle's Morse chart to steer both unstable branches directly into two distinct index-0 basins, and lowers the deeper minimum slightly inside its Morse chart if the two minima share the same critical value.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_cancelling_saddle`

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Tubular Cancellation Neighborhood Along a Connecting Morse Arc

`PaperLib.KnotTheory.FloerHomology.MorseTube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/MorseTube.lean) · 1 public theorems · 1 definitions · 1,466 lines

Given the connecting arc `α : [a₀, b₀] → S` from `MorseArc.exists_connecting_arc` joining an index-`0` minimum `m₁` to an index-`1` saddle `q` and continuing past `q` below `f₁ m₁`, this module constructs a transverse smooth vector field `N` along `α` lying in `ker(df₁)`, builds the tubular map `Φ₀(x, y) = globalFlow N y (α x)`, applies a quadratic horizontal shear `(x, y) ↦ (x + C · g'(x) · y², y)` so that `∂_y²(f₁ ∘ Φ) ≥ 1/2` on a compact rectangle `[a', b'] × [-r', r']`, and packages `Φ` as a `PartialDiffeomorph` avoiding all other critical points of `f₁`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_cancellation_tube`

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Two-Critical-Point Morse Functions on Orientable Surfaces with `b₁ ≤ 1`

`PaperLib.KnotTheory.FloerHomology.OrientableMorse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/OrientableMorse.lean) · 1 public theorems · 1 definitions · 1,309 lines

Given a compact connected orientable smooth 2-manifold `S` with first rational Betti number `b₁(S; ℚ) ≤ 1`, we produce a Morse function `f : S → ℝ` with exactly two critical points: one index-`0` minimum, zero index-`1` saddles, and one index-`2` maximum.

**Main result**

- `TauCeti.exists_isMorse_two_criticalPoints_of_orientable`: existence of a Morse function with `c₀ = 1`, `c₁ = 0`, `c₂ = 1`.

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Element Polynomial Torsion Order, Base-Change Rank, and PID Structure

`PaperLib.KnotTheory.FloerHomology.PolynomialTorsionOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/PolynomialTorsionOrder.lean) · 49 public theorems · 2 definitions · 814 lines

Flags: 1 formalization caveat

This module extends `PaperLib.Topology.FloerKnotHomology.GradedPolynomialTorsion` with three reusable algebraic components for modules over univariate polynomial rings $k[X]$:

1. **Element-level polynomial torsion order** (`Module.HasXPowTorsion`, `Module.polyTorsionElemOrder`): the minimal exponent $n \in \mathbb{N}$ such that $X^n \cdot x = 0$, its shift law under $X^m$-multiplication, monotonicity and sandwich inequalities under intertwining $k[X]$-linear maps, and the exact maximum (`IsGreatest` / `sSup`) characterization of `Module.polyTorsionOrder` under `Module.HasBoundedXPowTorsion`.
2. **Base-change rank invariance under mutual power intertwining** (`Module.HasMutualXPowMaps.nonempty_baseChange_linearEquiv_fractionRing`, `Module.HasMutualXPowMaps.finrank_baseChange_fractionRing_eq`): over any integral domain $k$, mutual $X^m$-intertwining maps invert after base change to the rational function field $\mathrm{Frac}(k[X])$, preserving the $\mathrm{Frac}(k[X])$-dimension of $\mathrm{Frac}(k[X]) \otimes_{k[X]} M$.
3. **PID structure theorem for bounded $X$-power torsion** (`Module.exists_equiv_free_prod_torsion_of_finite`, `Module.exists_equiv_pi_quotient_span_X_pow_of_hasBoundedXPowTorsion`, `Module.exists_pid_decomposition_of_finrank_eq_one`, `Module.polyTorsionOrder_le_one_iff_exists_equiv_self_prod_quotient_X`): over a field $k$, every finitely generated $k[X]$-module splits into a free module of rank $\dim_{\mathrm{Frac}(k[X])}(\mathrm{Frac}(k[X]) \otimes_{k[X]} M)$ and its torsion submodule; under `Module.HasBoundedXPowTorsion`, the torsion summand decomposes into cyclic $X$-primary factors $k[X]/(X^{n_i})$ ($n_i \ge 1$) whose supremum equals `Module.polyTorsionOrder`.

**Main declarations**

- `Module.HasXPowTorsion`, `Module.polyTorsionElemOrder`, `Module.polyTorsionElemOrder_def`: element-level $X$-power torsion predicate and minimal annihilating exponent.
- `Module.X_pow_polyTorsionElemOrder_smul`, `Module.polyTorsionElemOrder_le_iff`, `Module.lt_polyTorsionElemOrder_iff`, `Module.polyTorsionElemOrder_eq_zero_iff`, `Module.polyTorsionElemOrder_X_pow_smul`, `Module.polyTorsionElemOrder_X_smul`: guarded characterizations and $X$-power shift identities.
- `Module.polyTorsionElemOrder_map_le`, `Module.polyTorsionElemOrder_map_of_injective`, `Module.polyTorsionElemOrder_X_pow_smul_le_map_of_comp_eq`, `Module.polyTorsionElemOrder_le_map_add_of_comp_eq`: functoriality and element-order sandwich under mutual $X^m$-intertwining maps.
- `Module.polyTorsionElemOrder_le_polyTorsionOrder`, `Module.exists_mem_torsion_polyTorsionElemOrder_eq`, `Module.isGreatest_image_polyTorsionElemOrder_torsion`, `Module.polyTorsionOrder_eq_sSup_polyTorsionElemOrder`: attainment and `IsGreatest` / `sSup` characterization of the global polynomial torsion order.
- `Module.HasMutualXPowMaps.nonempty_baseChange_linearEquiv_fractionRing`, `Module.HasMutualXPowMaps.finrank_baseChange_fractionRing_eq`, `Module.finrank_baseChange_fractionRing_self`, `Module.finrank_baseChange_fractionRing_fin`, `Module.subsingleton_baseChange_fractionRing_of_isTorsion`: base-change linear equivalence and rank invariance over `FractionRing k[X]`.
- `Module.polyTorsionOrder_pi`, `Module.polyTorsionOrder_pi_quotient_span_X_pow`, `Module.exists_equiv_free_prod_torsion_of_finite`, `Module.exists_equiv_self_prod_torsion_of_finrank_eq_one`, `Module.exists_equiv_pi_quotient_span_X_pow_of_hasBoundedXPowTorsion`, `Module.exists_pid_decomposition_of_finrank_eq_one`, `Module.polyTorsionOrder_le_one_iff_exists_equiv_self_prod_quotient_X`: finite-product torsion order formula and PID structure decomposition for finitely generated $k[X]$-modules with bounded $X$-power torsion.
- `Module.polyTorsionElemOrder_quotient_span_X_pow_one`, `Module.polyTorsionElemOrder_quotient_span_X_pow_X_pow`, `Module.not_hasXPowTorsion_self_one`, `Module.polyTorsionOrder_self_prod_quotient_X_prod_X_cube`: non-vacuity and sharpness witnesses.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Alishahi & Eftekhary 2020](https://doi.org/10.2140/gt.2020.24.2435), *Knot Floer homology and the unknotting number*


### Pretzel Bridge Connectivity and Canonical Opposite-Pair Reduction

`PaperLib.KnotTheory.FloerHomology.PretzelLSpace.BridgeGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/PretzelLSpace/BridgeGraph.lean) · 18 public theorems · 6 definitions · 513 lines

This module formalizes the combinatorial bridge-graph connectivity and twist-pair reduction theory of Montesinos pretzel link parameter lists:

1. **Pretzel bridge connectivity**: `PaperLib.KnotTheory.IsSingleComponentPretzel`, the planar bridge graph `PaperLib.KnotTheory.pretzelBridgeGraph` on `Bool × Fin p.length`, and the connectivity characterization `PaperLib.KnotTheory.pretzelBridgeGraph_connected_iff`.
2. **Canonical opposite-pair reduction**: `PaperLib.KnotTheory.pretzelPairReduce` together with its exact multiplicity formula, permutation invariance, `[q, -q]`-cancellation, negation equivariance, absence of nonzero opposite pairs, and idempotence.

**Main definitions**

- `PaperLib.KnotTheory.IsSingleComponentPretzel`: single-component pretzel parity condition on `List ℤ`.
- `PaperLib.KnotTheory.pretzelBridgeGraph`: planar bridge incidence graph on `Bool × Fin p.length`.
- `PaperLib.KnotTheory.pretzelPairReduce`: canonical opposite-pair twist reduction on `List ℤ`.

**Main results**

- `PaperLib.KnotTheory.pretzelBridgeGraph_connected_iff`: connectivity characterization of the pretzel bridge graph.
- `PaperLib.KnotTheory.count_pretzelPairReduce`, `PaperLib.KnotTheory.pretzelPairReduce_eq_of_perm`, `PaperLib.KnotTheory.pretzelPairReduce_append_pair`, `PaperLib.KnotTheory.pretzelPairReduce_map_neg`, `PaperLib.KnotTheory.not_mem_and_neg_mem_pretzelPairReduce`, `PaperLib.KnotTheory.pretzelPairReduce_idem`: multiplicity formula, permutation invariance, cancellation, negation equivariance, reducedness, and idempotence.

**Literature-linked results**

- *theorem, exact match* — Connectivity of the pretzel bridge incidence graph characterizes single-component pretzel knots. (1 declaration; Kawauchi 1996)

**Sources**: [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*; [Lidman & Moore 2016](https://doi.org/10.1307/mmj/1457101813), *Pretzel knots with L-space surgeries*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Satellite Cabling Genus, Hedden's Regime, and Torus / Cable Polynomials

`PaperLib.KnotTheory.FloerHomology.PretzelLSpace.Cabling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/PretzelLSpace/Cabling.lean) · 19 public theorems · 4 definitions · 327 lines

Flags: 3 formalization caveats

This module formalizes satellite cabling genus, Hedden's positive L-space cabling regime, and the symmetrized torus and satellite cabling Alexander Laurent polynomial calculus built on `PaperLib.LaurentPolynomial.expSpan` and `PaperLib.KnotTheory.lspaceAlexanderPoly`:

- `PaperLib.KnotTheory.cableGenus` and `PaperLib.KnotTheory.IsHeddenLSpaceCable`, proving the cabling genus lower bound `2 * g + 1 ≤ cableGenus g p q`.
- `PaperLib.KnotTheory.torusAlexanderPoly`, proving the `(p, q)`-torus telescoping identity, nonvanishing, and Laurent degree span `(p - 1) * (q - 1) = 2 * cableGenus 0 p q`.
- `PaperLib.KnotTheory.cabledAlexanderPoly`, `PaperLib.KnotTheory.torusAlexanderPoly_two_three`, and `PaperLib.KnotTheory.cabledAlexanderPoly_two_three_trefoil`, establishing Hedden's `(2, 3)`-trefoil cable identity yielding `PaperLib.KnotTheory.lspaceAlexanderPoly [3, 2, 0]`.

**Main definitions**

- `PaperLib.KnotTheory.cableGenus`: satellite cabling genus `p * g + (p - 1) * (q - 1) / 2`.
- `PaperLib.KnotTheory.IsHeddenLSpaceCable`: Hedden's positive L-space cabling regime on `(g, p, q)`.
- `PaperLib.KnotTheory.torusAlexanderPoly`: symmetrized `(p, q)`-torus Alexander Laurent polynomial in `ℤ[T;T⁻¹]`.
- `PaperLib.KnotTheory.cabledAlexanderPoly`: satellite `(p, q)`-cabling operator on `ℤ[T;T⁻¹]`.

**Main results**

- `PaperLib.KnotTheory.two_mul_cableGenus_of_coprime`, `PaperLib.KnotTheory.IsHeddenLSpaceCable.two_mul_add_one_le_cableGenus`: doubled cabling genus for coprime `p, q ≥ 1` and Hedden's genus bound `2 * g + 1 ≤ cableGenus g p q`.
- `PaperLib.KnotTheory.torusAlexanderPoly_mul_T_sub_one`, `PaperLib.KnotTheory.torusAlexanderPoly_ne_zero`, `PaperLib.KnotTheory.expSpan_torusAlexanderPoly`, `PaperLib.KnotTheory.expSpan_torusAlexanderPoly_eq_two_mul_cableGenus`: `(p, q)`-torus telescoping identity, nonvanishing, and `PaperLib.LaurentPolynomial.expSpan` equal to `(p - 1) * (q - 1) = 2 * cableGenus 0 p q`.
- `PaperLib.KnotTheory.torusAlexanderPoly_two_three`, `PaperLib.KnotTheory.cabledAlexanderPoly_two_three_trefoil`: agreement of `torusAlexanderPoly 2 3` with `PaperLib.KnotTheory.lspaceAlexanderPoly [1, 0]` and the `(2, 3)`-cable of `[1, 0]`.

**Literature-linked results**

- *theorem, exact match* — Cabling genus bound 2g + 1 &lt;= cableGenus g p q in Hedden's L-space cabling regime and the (2, 3)-cable of the trefoil. (2 declarations; Hedden 2009)
- *theorem, exact match* — Telescoping identity and Laurent degree span (p - 1)(q - 1) = 2 g(T_{p,q}) of the (p, q)-torus knot Alexander polynomial. (3 declarations; Lickorish 1997)

**Sources**: [Hedden 2009](https://doi.org/10.1093/imrn/rnp015), *On Knot Floer Homology and Cabling: 2*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Lecuona's Core Pretzel Alexander Polynomial

`PaperLib.KnotTheory.FloerHomology.PretzelLSpace.CorePoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/PretzelLSpace/CorePoly.lean) · 12 public theorems · 2 definitions · 219 lines

Flags: 1 formalization caveat

This module formalizes Lecuona's three-strand core pretzel Alexander polynomial `Δ_{P_a}(X) = Φ_{a+2}(X) Φ_a(X) - ⌊(a+1)/2⌋^2 X^{a-1} (X - 1)^2` in `ℤ[X]`, together with its `(X + 1)^2`-cleared identity, evaluations at `1`, `-1`, and `0`, monicity, degree `2 * a` for odd `a ≥ 3`, and nonvanishing for every odd `a : ℕ`.

**Main definitions**

- `PaperLib.KnotTheory.altGeomSum`: alternating geometric sum polynomial `Φ_m(X) = ∑_{j=0}^{m-1} (-X)^j` in `ℤ[X]`.
- `PaperLib.KnotTheory.lecuonaCorePoly`: Lecuona's three-strand core pretzel Alexander polynomial `Δ_{P_a}(X)` in `ℤ[X]`.

**Main results**

- `PaperLib.KnotTheory.X_add_one_sq_mul_lecuonaCorePoly`: `(X + 1)^2`-cleared identity for odd `a`.
- `PaperLib.KnotTheory.eval_one_lecuonaCorePoly`, `PaperLib.KnotTheory.eval_neg_one_lecuonaCorePoly`, `PaperLib.KnotTheory.eval_zero_lecuonaCorePoly`: evaluations at `1`, `-1`, and `0`.
- `PaperLib.KnotTheory.monic_lecuonaCorePoly`, `PaperLib.KnotTheory.natDegree_lecuonaCorePoly`, `PaperLib.KnotTheory.lecuonaCorePoly_ne_zero`: monicity, degree `2 * a`, and nonvanishing.

**Literature-linked results**

- *theorem, exact match* — Cleared-denominator identity, monicity, degree 2a, and special evaluations at X = 1, -1 of Lecuona's core pretzel Alexander polynomial. (5 declarations; Lecuona 2015)

**Sources**: [Lecuona 2015](https://doi.org/10.2140/agt.2015.15.2133), *On the slice-ribbon conjecture for pretzel knots*; [Greene & Jabuka 2011](https://doi.org/10.1353/ajm.2011.0022), *The slice-ribbon conjecture for 3-stranded pretzel knots*; [Lecuona 2011](https://doi.org/10.1090/s0002-9947-2011-05385-7), *On the slice-ribbon conjecture for Montesinos knots*


### Laurent Extremal Degrees and Symmetrized L-Space Alexander Polynomials

`PaperLib.KnotTheory.FloerHomology.PretzelLSpace.LSpacePoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/PretzelLSpace/LSpacePoly.lean) · 51 public theorems · 6 definitions · 501 lines

Flags: 4 formalization caveats

This module formalizes extremal exponents and Laurent span on `R[T;T⁻¹]` together with the combinatorics and degree theory of symmetrized L-space Alexander Laurent polynomials:

1. **Laurent extremal degrees**: `PaperLib.LaurentPolynomial.maxExp`, `PaperLib.LaurentPolynomial.minExp`, and `PaperLib.LaurentPolynomial.expSpan` with support characterizations, `invert` and `T s` shift rules, and degree/span additivity over rings without zero divisors.
2. **L-space exponent sequences and Alexander polynomials**: `PaperLib.KnotTheory.IsLSpaceExponentSeq` and `PaperLib.KnotTheory.lspaceAlexanderPoly` with reciprocal symmetry, evaluation at `1`, `{-1, 0, 1}`-coefficients, extremal degrees `±g`, span `2 * g`, and maximal-length rigidity.

**Main definitions**

- `PaperLib.LaurentPolynomial.maxExp`: maximum exponent in the support of `P : R[T;T⁻¹]`, defaulting to `0` when `P = 0`.
- `PaperLib.LaurentPolynomial.minExp`: minimum exponent in the support of `P : R[T;T⁻¹]`.
- `PaperLib.LaurentPolynomial.expSpan`: Laurent exponent span `(maxExp P - minExp P).toNat`.
- `PaperLib.KnotTheory.IsLSpaceExponentSeq`: strictly decreasing exponent sequences from `g` to `0`.
- `PaperLib.KnotTheory.lspaceAlexanderPoly`: symmetrized L-space Alexander Laurent polynomial.

**Main results**

- `PaperLib.LaurentPolynomial.maxExp_mul`, `PaperLib.LaurentPolynomial.minExp_mul`, `PaperLib.LaurentPolynomial.expSpan_mul`: additivity of extremal degrees and Laurent span on nonzero products over rings without zero divisors.
- `PaperLib.KnotTheory.invert_lspaceAlexanderPoly`, `PaperLib.KnotTheory.eval₂_one_lspaceAlexanderPoly`: reciprocal symmetry and evaluation at `1`.
- `PaperLib.KnotTheory.coeff_lspaceAlexanderPoly_mem`, `PaperLib.KnotTheory.coeff_lspaceAlexanderPoly_genus`: `{-1, 0, 1}`-coefficients and leading coefficient `1` at `g`.
- `PaperLib.KnotTheory.maxExp_lspaceAlexanderPoly`, `PaperLib.KnotTheory.minExp_lspaceAlexanderPoly`, `PaperLib.KnotTheory.expSpan_lspaceAlexanderPoly`: extremal degrees `±g` and span `2 * g`.
- `PaperLib.KnotTheory.IsLSpaceExponentSeq.length_le`, `PaperLib.KnotTheory.IsLSpaceExponentSeq.length_eq_iff`: length bound `≤ g + 1` and maximal-length rigidity.

**Literature-linked results**

- *theorem, exact match* — Ozsváth–Szabó structural properties of L-space knot Alexander polynomials: reciprocal symmetry, evaluation 1 at T = 1, coefficients in {-1, 0, 1}, and Laurent span 2g. (4 declarations; Ozsváth & Szabó 2005)

**Sources**: [Ozsváth & Szabó 2005](https://doi.org/10.1016/j.top.2005.05.001), *On knot Floer homology and lens space surgeries*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Odd Pretzel Parameter Lists, Statistics, Reduced Minimal Sign, and Reciprocal Sums

`PaperLib.KnotTheory.FloerHomology.PretzelLSpace.OddPretzel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/PretzelLSpace/OddPretzel.lean) · 119 public theorems · 10 definitions · 1,282 lines

Flags: 2 formalization caveats

This module formalizes the combinatorial and arithmetic theory of odd pretzel link parameter lists `p : List ℤ`, extending `PaperLib.KnotTheory.FloerHomology.PretzelLSpace.BridgeGraph`:

1. **Odd pretzel predicate**: `PaperLib.KnotTheory.IsOddPretzel`, its decidability, positive and negative witnesses, and closure under permutation, reversal, negation, cyclic rotation, odd integer scaling, canonical opposite-pair reduction (`PaperLib.KnotTheory.pretzelPairReduce`), and the positive-twist operation `p.set i (-p[i] - 2)`.
2. **Parameter statistics**: `PaperLib.KnotTheory.posCount`, `PaperLib.KnotTheory.negCount`, `PaperLib.KnotTheory.posAbsSum`, `PaperLib.KnotTheory.negAbsSum`, and `PaperLib.KnotTheory.signSum`, together with structural recursion, permutation/rotation/negation/scaling rules, `pretzelPairReduce` invariance of `signSum`, and the exact effect of the twist step `p.set i (-p[i] - 2)`.
3. **Minimal absolute value and reduced minimal sign**: `PaperLib.KnotTheory.pretzelMinAbs`, `PaperLib.KnotTheory.HasUniqueMinAbsSign`, and `PaperLib.KnotTheory.pretzelMinAbsSign`, including twist-step invariance, the base-case `posCount p = 1` inequality `p₁ + y < 0`, and full symmetry under permutation, opposite-pair cancellation, negation, rotation, and positive odd scaling.
4. **Reciprocal sum nonvanishing**: `PaperLib.KnotTheory.sum_inv_rat_ne_zero` and `PaperLib.KnotTheory.sum_inv_real_ne_zero` for every odd pretzel parameter list (via 2-adic parity of the cleared-denominator numerator), and scaling formulas.

**Main definitions**

- `PaperLib.KnotTheory.IsOddPretzel`: odd pretzel parameter list predicate on `List ℤ`.
- `PaperLib.KnotTheory.posCount`, `PaperLib.KnotTheory.negCount`, `PaperLib.KnotTheory.posAbsSum`, `PaperLib.KnotTheory.negAbsSum`, `PaperLib.KnotTheory.signSum`: sign-count, absolute-sum, and sign-sum statistics.
- `PaperLib.KnotTheory.pretzelMinAbs`, `PaperLib.KnotTheory.HasUniqueMinAbsSign`, `PaperLib.KnotTheory.pretzelMinAbsSign`: minimal absolute parameter, unique minimal-sign predicate, and reduced minimal sign.

**Main results**

- `PaperLib.KnotTheory.IsOddPretzel.isSingleComponentPretzel`, `PaperLib.KnotTheory.IsOddPretzel.pretzelPairReduce`, `PaperLib.KnotTheory.IsOddPretzel.set_neg_sub_two`: single-component parity and structural closure properties.
- `PaperLib.KnotTheory.signSum_eq_posCount_sub_negCount`, `PaperLib.KnotTheory.signSum_pretzelPairReduce`, `PaperLib.KnotTheory.negAbsSum_sub_posAbsSum_eq_neg_sum`: parameter-statistic identities.
- `PaperLib.KnotTheory.IsOddPretzel.hasUniqueMinAbsSign_pretzelPairReduce`, `PaperLib.KnotTheory.pretzelMinAbsSign_eq_sign_of_mem_pretzelPairReduce`, `PaperLib.KnotTheory.pretzelMinAbsSign_eq_sign_of_hasUniqueMinAbsSign`, `PaperLib.KnotTheory.pretzelMinAbsSign_set_neg_sub_two`, `PaperLib.KnotTheory.add_neg_lt_zero_of_posCount_eq_one`: uniqueness, twist-step stability, and base-case inequality for the reduced minimal sign.
- `PaperLib.KnotTheory.sum_inv_rat_ne_zero`, `PaperLib.KnotTheory.sum_inv_real_ne_zero`, `PaperLib.KnotTheory.sum_inv_rat_map_mul`, `PaperLib.KnotTheory.sum_inv_real_map_mul`: nonvanishing and scaling of reciprocal sums for odd pretzel parameters.

**Literature-linked results**

- *theorem, close match* — Uniqueness and twist-step invariance of the reduced minimal-absolute-value sign and 2-adic nonvanishing of the reciprocal sum sum(1/p_i) for odd pretzel knots. (4 declarations; Lidman & Moore 2016)

**Sources**: [Lidman & Moore 2016](https://doi.org/10.1307/mmj/1457101813), *Pretzel knots with L-space surgeries*; [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Two-Generator Numerical Semigroups and Torus Alexander Gap Sequences

`PaperLib.KnotTheory.FloerHomology.PretzelLSpace.TorusSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/PretzelLSpace/TorusSemigroup.lean) · 63 public theorems · 9 definitions · 1,362 lines

Flags: 3 formalization caveats

This module formalizes the two-generator numerical semigroup `⟨p, q⟩ ⊆ ℕ`, Sylvester's reflection theorem and run-length bounds, the exact semigroup-jump expansion of the symmetrized `(p, q)`-torus Alexander Laurent polynomial `PaperLib.KnotTheory.torusAlexanderPoly p q`, and the signed exponent and gap sequence theory for L-space and torus Alexander polynomials:

1. **Two-generator numerical semigroups and Sylvester's theorem**: `PaperLib.KnotTheory.twoGenSemigroup`, `PaperLib.KnotTheory.frobeniusNumber`, `PaperLib.KnotTheory.torusGenus`, decidable membership, Sylvester's non-membership, conductor, and reflection duality (`s ∈ S ↔ F - s ∉ S` for `s ≤ F`), and sharp consecutive run-length bounds.
2. **Semigroup-jump expansion of `PaperLib.KnotTheory.torusAlexanderPoly`**: `PaperLib.KnotTheory.semigroupJump` with its palindrome symmetry, nonzero middle jump, leading jump `1`, exact Laurent expansion `PaperLib.KnotTheory.torusAlexanderPoly_eq_sum_semigroupJump`, coefficient formula, and reciprocal invariance `PaperLib.KnotTheory.invert_torusAlexanderPoly`.
3. **L-space gap sequences and sharp torus gaps**: `PaperLib.KnotTheory.lspaceFullExponents`, `PaperLib.KnotTheory.lspaceGapSeq`, `PaperLib.KnotTheory.torusHalfExponentSeq`, and `PaperLib.KnotTheory.torusGapSeq`, establishing palindromicity, positivity, sum `2 * g`, realization `lspaceAlexanderPoly (torusHalfExponentSeq p q) = torusAlexanderPoly p q`, sharp gap bounds `1 ≤ d ≤ p - 1`, extremal prefix/suffix `[1, p - 1]` and `[p - 1, 1]` for coprime `2 ≤ p < q`, the threshold `(∀ d ∈ torusGapSeq p q, d ≤ n - 1) ↔ p ≤ n`, and verified evaluations for `(2, 3)`, `(3, 4)`, and `(5, 7)`.

**Main definitions**

- `PaperLib.KnotTheory.twoGenSemigroup`, `PaperLib.KnotTheory.frobeniusNumber`, `PaperLib.KnotTheory.torusGenus`: two-generator numerical semigroup `⟨p, q⟩`, Frobenius number, and torus knot genus.
- `PaperLib.KnotTheory.semigroupJump`: semigroup jump indicator `δ_{p, q}(j) ∈ {-1, 0, 1}`.
- `PaperLib.KnotTheory.lspaceFullExponents`, `PaperLib.KnotTheory.lspaceGapSeq`, `PaperLib.KnotTheory.torusHalfExponentSeq`, `PaperLib.KnotTheory.torusGapSeq`: signed L-space exponents, gap sequences, and torus half-exponent/gap sequences.

**Main results**

- `PaperLib.KnotTheory.not_mem_twoGenSemigroup_frobenius`, `PaperLib.KnotTheory.mem_twoGenSemigroup_of_gt_frobenius`, `PaperLib.KnotTheory.mem_twoGenSemigroup_iff_not_mem_sub`, `PaperLib.KnotTheory.exists_add_mem_twoGenSemigroup`, `PaperLib.KnotTheory.exists_add_not_mem_twoGenSemigroup`: Sylvester's theorem and consecutive run-length bounds.
- `PaperLib.KnotTheory.semigroupJump_symm`, `PaperLib.KnotTheory.semigroupJump_torusGenus_ne_zero`, `PaperLib.KnotTheory.semigroupJump_two_mul_torusGenus`, `PaperLib.KnotTheory.torusAlexanderPoly_eq_sum_semigroupJump`, `PaperLib.KnotTheory.coeff_torusAlexanderPoly`, `PaperLib.KnotTheory.invert_torusAlexanderPoly`: exact semigroup-jump expansion and symmetry of the symmetrized `(p, q)`-torus Alexander polynomial.
- `PaperLib.KnotTheory.lspaceGapSeq_length`, `PaperLib.KnotTheory.lspaceGapSeq_reverse`, `PaperLib.KnotTheory.one_le_of_mem_lspaceGapSeq`, `PaperLib.KnotTheory.lspaceGapSeq_sum`, `PaperLib.KnotTheory.isLSpaceExponentSeq_torusHalfExponentSeq`, `PaperLib.KnotTheory.lspaceAlexanderPoly_torusHalfExponentSeq`, `PaperLib.KnotTheory.torusGapSeq_reverse`, `PaperLib.KnotTheory.torusGapSeq_sum`, `PaperLib.KnotTheory.mem_torusGapSeq_bounds`, `PaperLib.KnotTheory.torusGapSeq_prefix`, `PaperLib.KnotTheory.torusGapSeq_suffix`, `PaperLib.KnotTheory.pred_mem_torusGapSeq`, `PaperLib.KnotTheory.forall_mem_torusGapSeq_le_iff`, `PaperLib.KnotTheory.torusGapSeq_extremal_gaps_of_lt`, `PaperLib.KnotTheory.torusGapSeq_two_three`, `PaperLib.KnotTheory.torusGapSeq_three_four`, `PaperLib.KnotTheory.torusGapSeq_five_seven`: signed L-space gap properties and sharp torus gap theorems.

**Literature-linked results**

- *theorem, exact match* — Sylvester's theorem for two-generator numerical semigroups: Frobenius non-membership, conductor property, and symmetric reflection duality s ∈ &lt;p, q> &lt;-> F - s ∉ &lt;p, q>. (3 declarations; Rosales & García-Sánchez 2009)
- *theorem, exact match* — Monograph treatment of Sylvester's two-generator Frobenius problem and gap symmetry. (3 declarations; Ramírez Alfonsín 2005)
- *theorem, exact match* — Exact semigroup-jump expansion of the symmetrized (p, q)-torus Alexander polynomial and its realization as an L-space Alexander polynomial. (3 declarations; Ozsváth & Szabó 2005)
- *theorem, close match* — Sharp gap bounds 1 &lt;= d &lt;= p - 1 and extremal prefix/suffix [1, p - 1] and [p - 1, 1] for (p, q)-torus knot semigroup gap sequences. (3 declarations; Wang 2018)

**Sources**: [Rosales & García-Sánchez 2009](https://doi.org/10.1007/978-1-4419-0160-6), *Numerical Semigroups*; [Ramírez Alfonsín 2005](https://doi.org/10.1093/acprof:oso/9780198568209.001.0001), *The Diophantine Frobenius Problem*; [Ozsváth & Szabó 2005](https://doi.org/10.1016/j.top.2005.05.001), *On knot Floer homology and lens space surgeries*; [Wang 2018](https://doi.org/10.4310/mrl.2018.v25.n1.a15), *Semigroups of L-space knots and nonalgebraic iterated torus knots*


### Foundations for Property P and Gordon–Luecke (under standard Lean axioms)

`PaperLib.KnotTheory.FloerHomology.PropertyP.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/PropertyP/Basic.lean) · 15 public theorems · 8 definitions · 472 lines

This module establishes (under standard Lean axioms) invariance theorems, base-case witnesses, and hypothesis-sharpness counterexamples underlying the Kronheimer–Mrowka Property P theorem and the Gordon–Luecke knot complement theorem:

- **Topological invariance of Property P**: `HasPropertyP` is invariant under ambient homeomorphisms (`TauCeti.hasPropertyP_comp_homeomorph_iff`), ambient diffeomorphisms (`TauCeti.hasPropertyP_transDiffeomorph_iff`), and smooth ambient isotopy (`TauCeti.hasPropertyP_congr_smoothAmbientIsotopic`). In particular, every knot smoothly ambient isotopic to the unknot fails Property P (`TauCeti.not_hasPropertyP_of_smoothAmbientIsotopic_unknot`).
- **Property P sharpness on the unknot (`-1 / n`- and `+1`-surgeries)**: using `TauCeti.unknotInvIntDehnFilling` and `TauCeti.preferredFramedBoundaryTorus_unknotSolidTorus`, every nonzero integer `n` produces a nontrivial Dehn filling of the unknot exterior of preferred-framing slope `-1 / n` yielding the simply connected manifold `S³`; specializing to `n = -1` exhibits literal `(+1)`-surgery on the unknot yielding `S³` and directly refutes `HasPropertyP unknot` (`TauCeti.not_hasPropertyP_unknot_of_plus_one_surgery`).
- **Property P sharpness at the meridian slope (`∞`-surgery)**: every smooth knot in `S³`, including the nontrivial right-handed trefoil, admits a solid torus neighbourhood whose meridian filling recovers the simply connected space `S³` (`TauCeti.exists_meridian_dehnFilling_sphere_simplyConnected`, `TauCeti.exists_meridian_dehnFilling_rightHandedTrefoil_simplyConnected`), showing that `s ≠ meridian` cannot be dropped.
- **Gordon–Luecke converse, unknot base case, and mirror sharpness**: any homeomorphism or diffeomorphism of `S³` carrying `range K₁` onto `range K₂` restricts to a homeomorphism of complements (`TauCeti.complHomeomorphOfHomeomorphImageRangeEq`), the unknot satisfies the self-complement base case (`TauCeti.exists_diffeomorph_image_range_eq_unknot_self`), and reflection in the hyperplane `x₃ = 0` gives an orientation-reversing diffeomorphism witnessing `S³ \ K ≃ₜ S³ \ K.mirror` (`TauCeti.complHomeomorphMirror`, `TauCeti.exists_orientationReversing_diffeomorph_image_range_mirror`, `TauCeti.complHomeomorphRightHandedTrefoilMirror`).

**Main declarations**

- `TauCeti.hasPropertyP_comp_homeomorph_iff`, `TauCeti.hasPropertyP_transDiffeomorph_iff`, `TauCeti.hasPropertyP_congr_smoothAmbientIsotopic`, `TauCeti.not_hasPropertyP_of_smoothAmbientIsotopic_unknot`: ambient homeomorphism and smooth ambient isotopy invariance of Property P.
- `TauCeti.value_preferredFramedBoundaryTorus_unknotInvIntDehnFilling`, `TauCeti.slope_unknotInvIntDehnFilling_ne_meridian`, `TauCeti.exists_nontrivial_sphere_dehnFilling_unknot_of_ne_zero`, `TauCeti.exists_plus_one_sphere_dehnFilling_unknot`, `TauCeti.not_hasPropertyP_unknot_of_plus_one_surgery`: `-1 / n`-surgery and `(+1)`-surgery on the unknot yielding `S³`.
- `TauCeti.exists_meridian_dehnFilling_sphere_simplyConnected`, `TauCeti.exists_meridian_dehnFilling_rightHandedTrefoil_simplyConnected`: meridian (`∞`) Dehn filling sharpness for arbitrary smooth knots and for the right-handed trefoil.
- `TauCeti.complHomeomorphOfHomeomorphImageRangeEq`, `TauCeti.coe_complHomeomorphOfHomeomorphImageRangeEq_apply`, `TauCeti.nonempty_compl_homeomorph_of_diffeomorph_image_range_eq`, `TauCeti.exists_diffeomorph_image_range_eq_unknot_self`, `TauCeti.complHomeomorphMirror`, `TauCeti.exists_orientationReversing_diffeomorph_image_range_mirror`, `TauCeti.complHomeomorphRightHandedTrefoilMirror`: Gordon–Luecke converse, unknot base case, and orientation-reversing mirror witnesses.

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Kronheimer & Mrowka 2004](https://doi.org/10.2140/gt.2004.8.295), *Witten's conjecture and Property P*; [Gordon & Luecke 1989](https://doi.org/10.1090/s0894-0347-1989-0965210-7), *Knots are determined by their complements*


### Non-Abelianity of the Right-Handed Trefoil Knot Group (under standard Lean axioms)

`PaperLib.KnotTheory.FloerHomology.PropertyP.TrefoilGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/PropertyP/TrefoilGroup.lean) · 4 public theorems · 17 definitions · 810 lines

This module establishes the (under standard Lean axioms) knottedness and unknot-complement separation of the right-handed `(2, 3)` torus knot (`TauCeti.rightHandedTrefoil`):

- Identifying `range rightHandedTrefoil` in `S³ ⊆ ℂ²` with the locus `√2 z³ = w²` (`TauCeti.mem_range_rightHandedTrefoil_iff`).
- Pulling back the six-sheeted `S₃` Vieta covering of nondegenerate depressed cubics along `S³ \ rightHandedTrefoil → DepressedCubicBase` to obtain a monodromy homomorphism `π₁(S³ \ rightHandedTrefoil) → S₃ᵐᵒᵖ` whose image contains both a `3`-cycle and a transposition, proving that the trefoil knot group is non-abelian (`TauCeti.exists_not_isMulCommutative_knotGroup_rightHandedTrefoil`).
- Deducing that the complement of `rightHandedTrefoil` in `S³` is not homeomorphic to the unknot complement (`TauCeti.isEmpty_compl_homeomorph_rightHandedTrefoil_unknot`) and that `rightHandedTrefoil` is not smoothly ambient isotopic to `unknot` (`TauCeti.not_smoothAmbientIsotopic_rightHandedTrefoil_unknot`).

**Main declarations**

- `TauCeti.mem_range_rightHandedTrefoil_iff`, `TauCeti.exists_not_isMulCommutative_knotGroup_rightHandedTrefoil`, `TauCeti.isEmpty_compl_homeomorph_rightHandedTrefoil_unknot`, `TauCeti.not_smoothAmbientIsotopic_rightHandedTrefoil_unknot`.

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Level-Set Circle Parametrizations and Saddle Crossing Signs on Orientable Surfaces

`PaperLib.KnotTheory.FloerHomology.SaddleSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/SaddleSign.lean) · 6 public theorems · 1 definitions · 964 lines

This module provides the Euler-characteristic Morse count, smooth `2π`-periodic parametrizations of regular level sets near a unique minimum or maximum, and the orientation-sign crossing lemma for an adapted pseudo-gradient flow at an index-`1` saddle on an orientable surface.

**Main results**

- `TauCeti.criticalCount_one_eq_betti_one`: for a Morse function with `c₀ = c₂ = 1` on a closed connected orientable surface, `c₁ = b₁(S; ℚ)`.
- `TauCeti.exists_level_circle_param`: smooth `2π`-periodic parametrization of a regular level set above a unique global minimum.
- `TauCeti.connectedSpace_level_of_unique_max`: connectedness of a regular level set below a unique global maximum.
- `TauCeti.deriv_stable_mul_neg_of_orientable`: on an orientable surface, the stable Morse coordinate along a regular level circle crosses `0` with opposite derivatives at the two hits of the saddle unstable manifold.

**Sources**: [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the h-Cobordism Theorem*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Ozsváth–Szabó `τ` Slice-Genus Bound, Milnor Slice-Genus Theorem, and Genus-Zero Unknot Detection

`PaperLib.KnotTheory.FloerHomology.SliceConcordance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/SliceConcordance.lean) · 39 public theorems · 0 definitions · 837 lines

Flags: **1 megatheorem** (stated, not proved) · 20 results depend on megatheorems

This module records the canonical missing-pillar megatheorem for the Ozsváth–Szabó `τ` smooth slice-genus bound, proves the genus-zero unknot characterization in `S³` under standard Lean axioms, and develops invariance helpers, base-case witnesses, hypothesis-sharpness counterexamples, and formal consequences:

1. **Ozsváth–Szabó `τ`-Invariant Smooth Slice-Genus Bound (2003)** (`PaperLib.KnotTheory.FloerHomology.SliceConcordance.ozsvathSzabo_tau_sliceGenus_bound`): for every knot grid diagram `G` presenting a smooth knot `K : S¹ → S³` (`hG.Presents K`) and every field `R` of characteristic `2` (in any universe), the concordance invariant `hG.tau R` satisfies `|(hG.tau R)| ≤ sliceGenus K` in `ℕ∞`.
2. **Genus-Zero Unknot Characterization in `S³`** (`smoothAmbientIsotopic_unknot_of_seifertGenus_eq_zero`, proved under standard Lean axioms via surface classification, boundary inward pushing, and smooth disk ambient isotopy): every smooth knot `K : S¹ → S³` with `seifertGenus K = 0` is smoothly ambient isotopic to `TauCeti.unknot`.

**Megatheorems (literature results taken as axioms)**

- `ozsvathSzabo_tau_sliceGenus_bound` — Ozsváth–Szabó `τ`-Invariant Smooth Slice-Genus Bound (2003) [Ozsváth & Szabó 2003; Manolescu, Ozsváth, Szabó & Thurston 2007; Ozsváth, Stipsicz & Szabó 2015]

**Main results**

- All public declarations live in `namespace PaperLib.KnotTheory.FloerHomology.SliceConcordance`.
- ### Declarations under standard Lean axioms
- `SmoothEmbedding.SmoothAmbientIsotopic.seifertGenus_eq`, `seifertGenus_mirror`, `nonempty_compl_homeomorph_of_smoothAmbientIsotopic`, `seifertGenus_eq_zero_of_smoothAmbientIsotopic_unknot`, `not_smoothAmbientIsotopic_unknot_of_seifertGenus_ne_zero`, `isSmoothlySlice_of_smoothAmbientIsotopic_unknot`, `sliceGenus_eq_zero_of_smoothAmbientIsotopic_unknot`, `sliceGenus_eq_zero_of_concordant_unknot`, `topologicalSliceGenus_eq_zero_of_concordant_unknot`: Seifert and slice invariance helpers.
- `GridDiagram.tau_twoByTwo`, `tau_sliceGenus_bound_sharpness_drop_presents`, `tau_sliceGenus_bound_sharpness_torusLink_one_two_mul`: base-case computation and sharpness counterexamples for `ozsvathSzabo_tau_sliceGenus_bound`.
- `seifertGenus_zero_sharpness_drop_eq_zero`: sharpness counterexample for `smoothAmbientIsotopic_unknot_of_seifertGenus_eq_zero`.
- `smoothAmbientIsotopic_unknot_of_seifertGenus_eq_zero`, `seifertGenus_eq_zero_iff_smoothAmbientIsotopic_unknot`, `seifertGenus_pos_of_not_smoothAmbientIsotopic_unknot`, `seifertGenus_rightHandedTrefoil_pos`, `isFiberedKnot_of_seifertGenus_eq_zero`, `isSmoothlySlice_of_seifertGenus_eq_zero`: genus-zero unknot characterization and consequences proved under standard Lean axioms.
- ### Canonical `megatheorem` pillar
- `ozsvathSzabo_tau_sliceGenus_bound`: Ozsváth–Szabó (2003) `τ` smooth slice-genus bound.
- ### `@[megatheorem_corollary]` consequences
- `natAbs_tau_le_seifertGenus_of_presents`, `isSmoothlySlice_imp_tau_eq_zero`, `not_isSmoothlySlice_of_tau_ne_zero`, `concordant_unknot_imp_tau_eq_zero`, `not_concordant_unknot_of_tau_ne_zero`, `sliceGenus_pos_of_tau_ne_zero`: slice and concordance obstructions from `τ`.
- `sliceGenus_eq_of_presents_torusLink`, `sliceGenus_eq_seifertGenus_of_presents_torusLink`, `sliceGenus_eq_one_of_presents_torusLink_one_two`, `sliceGenus_eq_three_of_presents_torusLink_two_three`, `sliceGenus_eq_of_presents_torusLink_one_two_mul`, `not_isSmoothlySlice_of_presents_torusLink`, `not_concordant_unknot_of_presents_torusLink`, `sliceGenus_lt_top_of_presents`, `topologicalSliceGenus_lt_top_of_presents`, `exists_smoothSliceSurface_genus_eq_sliceGenus_of_presents`: Milnor slice-genus theorem, torus-knot non-sliceness, and slice-genus finiteness and attainment.
- `maxAlexanderDegree_eq_zero_iff_smoothAmbientIsotopic_unknot`, `alexanderDim_eq_zero_of_pos_iff_smoothAmbientIsotopic_unknot`, `seifertGenus_eq_and_isFiberedKnot_of_top_alexanderDim_eq_one`, `smoothAmbientIsotopic_unknot_of_poincareSeries_eq_one`: Ozsváth–Szabó unknot detection and top-breadth fibering criterion.

**Literature-linked results**

- *theorem, exact match* — Ozsváth–Szabó tau-invariant smooth four-ball slice-genus lower bound |tau(K)| &lt;= g_s(K), stated for combinatorial grid presentations. (1 declaration; Ozsváth & Szabó 2003; Manolescu, Ozsváth, Szabó & Thurston 2007; Ozsváth, Stipsicz & Szabó 2015)
- *theorem, exact match* — Milnor slice-genus theorem g_s(T_{p+1, q+1}) = pq/2 = g(T_{p+1, q+1}) and vanishing of tau for smoothly slice knots. (3 declarations; Kronheimer & Mrowka 1993; Ozsváth & Szabó 2003)

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.615), *Knot Floer homology and the four-ball genus*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*; [Kronheimer & Mrowka 1993](https://doi.org/10.1016/0040-9383(93)90051-v), *Gauge theory for embedded surfaces, I*; [Ozsváth & Szabó 2004](https://doi.org/10.2140/gt.2004.8.311), *Holomorphic disks and genus bounds*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Smooth disc isotopy in the 3-sphere

`PaperLib.KnotTheory.FloerHomology.SmoothDiscIsotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/SmoothDiscIsotopy.lean) · 1 public theorems · 18 definitions · 1,381 lines

A smooth knot `K : S¹ ↪ S³` that bounds a smoothly embedded closed 2-disc `ψ : D² ↪ S³` is smoothly ambient isotopic to the standard unknot.

**Main results**

- `TauCeti.smoothAmbientIsotopic_unknot_of_closedBall_embedding`: a smooth knot bounding a smoothly embedded closed 2-disc in `S³` is smoothly ambient isotopic to `unknot`.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Palais 1960](https://doi.org/10.1090/s0002-9939-1960-0117741-0), *Extending Diffeomorphisms*; [Cerf 1961](https://doi.org/10.24033/bsmf.1567), *Topologie de certains espaces de plongements*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*


### Smooth Recognition of `S²` from Orientability and `b₁ ≤ 1`

`PaperLib.KnotTheory.FloerHomology.SphereRecognition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/SphereRecognition.lean) · 1 public theorems · 13 definitions · 1,493 lines

This module proves that every compact, connected, orientable smooth 2-manifold `S` with `dim_ℚ H₁(S; ℚ) ≤ 1` is smoothly diffeomorphic to the unit 2-sphere `S² ⊆ ℝ³` (`TauCeti.nonempty_diffeomorph_sphere_two`).

**Public declarations** (extracted from source; the module docstring lists none)

`nonempty_diffeomorph_sphere_two`

**Sources**: [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*


### Capping a Genus-0 Compact Surface with Circle Boundary

`PaperLib.KnotTheory.FloerHomology.SurfaceCap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/SurfaceCap.lean) · 1 public theorems · 18 definitions · 1,487 lines

This module caps off a compact, connected, orientable smooth 2-manifold `M` with boundary diffeomorphic to `Circle` and `surfaceGenus M = 0` to produce a closed, connected, orientable smooth 2-manifold `Ŝ` with `dim_ℚ H₁(Ŝ; ℚ) ≤ 1`. Given a smooth diffeomorphism `Ŝ ≃ₘ S²`, it applies the 2-dimensional Palais–Cerf ambient disc theorem to extract a smooth closed 2-disc embedding `eD : closedBall (0 : E2) 1 → InteriorManifold M` whose boundary coincides with the pushed-inward boundary `F 1 '' ∂M`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_inwardDisc_of_surfaceGenus_eq_zero`

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Palais 1960](https://doi.org/10.1090/s0002-9939-1960-0117741-0), *Extending Diffeomorphisms*; [Cerf 1961](https://doi.org/10.24033/bsmf.1567), *Topologie de certains espaces de plongements*


### Inward Collar Flow-Outs for Compact Smooth Manifolds with Boundary

`PaperLib.KnotTheory.FloerHomology.SurfaceCollar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/SurfaceCollar.lean) · 7 public theorems · 1 definitions · 1,268 lines

Given a compact Hausdorff smooth `(n + 1)`-manifold `M` with boundary modelled on `EuclideanHalfSpace (n + 1)` and a smooth topological embedding `f : M → N` with everywhere invertible differential into a Hausdorff `σ`-compact boundaryless smooth `(n + 1)`-manifold `N`, this module develops the smooth inward collar flow-out construction under standard Lean axioms:

**Main results**

- `PaperLib.exists_inwardVectorField`: constructs a smooth complete vector field `X` on `N` whose pullback along `f` points strictly inward at every boundary point of `M`.
- `PaperLib.exists_neg_flow_notMem_range`: shows that flowing backwards for arbitrarily small negative time along an inward vector field starting from any boundary point exits `range f`.
- `PaperLib.exists_collarFlowOut_boundary`: builds an intrinsic two-sided smooth collar flow-out `Ψ : ℝ × ∂M → N` which is a local diffeomorphism, injective on `(-ε, ε) × ∂M`, equals `f` at `t = 0`, maps `(-ε, 0) × ∂M` outside `range f`, and maps `(0, ε) × ∂M` into `f '' int M`.
- `PaperLib.isOpen_collaredNeighborhood`, `PaperLib.connectedSpace_collaredNeighborhood`, `PaperLib.homotopyEquiv_collaredNeighborhood`: for any sub-collar radius `0 < r < ε`, proves that the collared neighborhood `Ω_r = range f ∪ Ψ '' ((-r, r) × ∂M)` is open in `N`, connected whenever `M` is connected, and homotopy equivalent to `M`.
- `PaperLib.exists_collarFlowOut_circle`: short corollary specializing to a compact connected smooth 2-manifold `M` with boundary diffeomorphic to `Circle` pushed into `InteriorManifold M`.

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Dehn Filling Transport and Property P / Property R Symmetries (under standard Lean axioms)

`PaperLib.KnotTheory.FloerHomology.SurgeryObstructions.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/SurgeryObstructions/Basic.lean) · 13 public theorems · 5 definitions · 505 lines

This module establishes (under standard Lean axioms) Dehn-filling transport lemmas and symmetry invariances for `TauCeti.HasPropertyP` and `TauCeti.HasPropertyR`:

- Circle reparametrization and range-only dependence of Property P and Property R (`TauCeti.hasPropertyP_comp_circleHomeomorph_iff`, `TauCeti.hasPropertyP_congr_range`, `TauCeti.hasPropertyR_comp_circleHomeomorph_iff`, `TauCeti.hasPropertyR_congr_range`).
- Ambient homeomorphism, ambient diffeomorphism, and smooth ambient isotopy invariance of Property R (`TauCeti.hasPropertyR_comp_homeomorph_iff`, `TauCeti.hasPropertyR_transDiffeomorph_iff`, `TauCeti.hasPropertyR_congr_smoothAmbientIsotopic`).
- Mirror reflection, orientation reversal, and circle rotation invariance of both Property P and Property R (`TauCeti.hasPropertyP_mirror_iff`, `TauCeti.hasPropertyP_reverse_iff`, `TauCeti.hasPropertyP_rotate_iff`, `TauCeti.hasPropertyR_mirror_iff`, `TauCeti.hasPropertyR_reverse_iff`, `TauCeti.hasPropertyR_rotate_iff`).

**Main declarations**

- `TauCeti.hasPropertyP_comp_circleHomeomorph_iff`, `TauCeti.hasPropertyP_congr_range`, `TauCeti.hasPropertyP_mirror_iff`, `TauCeti.hasPropertyP_reverse_iff`, `TauCeti.hasPropertyP_rotate_iff`.
- `TauCeti.hasPropertyR_comp_circleHomeomorph_iff`, `TauCeti.hasPropertyR_congr_range`, `TauCeti.hasPropertyR_comp_homeomorph_iff`, `TauCeti.hasPropertyR_transDiffeomorph_iff`, `TauCeti.hasPropertyR_congr_smoothAmbientIsotopic`, `TauCeti.hasPropertyR_mirror_iff`, `TauCeti.hasPropertyR_reverse_iff`, `TauCeti.hasPropertyR_rotate_iff`.

**Sources**: [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Kronheimer & Mrowka 2004](https://doi.org/10.2140/gt.2004.8.295), *Witten's conjecture and Property P*; [Gabai 1987](https://doi.org/10.4310/jdg/1214441488), *Foliations and the topology of 3-manifolds. III*


### Surgery Obstruction Sharpness, Minimal Genus, and Conjecture Conditionals

`PaperLib.KnotTheory.FloerHomology.SurgeryObstructions.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/SurgeryObstructions/Witnesses.lean) · 26 public theorems · 3 definitions · 616 lines

This module establishes unconditional surgery-obstruction consequences, homological minimal-genus vanishing criteria, explicit surgery-coefficient evaluations on the unknot and right-handed trefoil, and conditional consequences of the Cosmetic Surgery and Akbulut–Kirby conjectures.

**Main results**

- All public declarations live in `namespace PaperLib.KnotTheory.FloerHomology.SurgeryObstructions`:
- **Property R on unknotted knots**: `not_hasPropertyR_of_smoothAmbientIsotopic_unknot`, `exists_zeroSurgery_circle_prod_sphere_unknot`, and `exists_zeroSurgery_circle_prod_sphere_of_smoothAmbientIsotopic_unknot`.
- **Minimal genus of `S¹ × S²` and null-homotopic `2`-spheres**: `surfaceGenus_sphere_two`, `mapFundamentalClass_circle_prod_sphere_slice_ne_zero`, `minimalGenus_mapFundamentalClass_circle_prod_sphere_slice`, `span_singleton_mapFundamentalClass_circle_prod_sphere_slice_eq_top`, `nontrivial_secondHomology_circle_prod_sphere`, `span_zero_secondHomology_circle_prod_sphere_ne_top`, `minimalGenus_circle_prod_sphere_of_span_eq_top`, `minimalGenus_zero_of_isEmbedding_homotopic_const`, `minimalGenus_zero_of_isEmbedding_solidTorus`, and `minimalGenus_zero_of_dehnFilling`.
- **Preferred framing values and cosmetic slopes**: `value_preferredFramedBoundaryTorus_meridian`, `value_preferredFramedBoundaryTorus_meridian_ne_rat`, `isPurelyCosmetic_meridian_rightHandedTrefoil`, `value_preferredFramedBoundaryTorus_unknotInvIntSlope_of_ne_zero`, and `value_preferredFramedBoundaryTorus_unknotInvIntSlope_zero`.
- **Conjecture conditionals and concordance**: `CosmeticSurgeryConjecture.not_isPurelyCosmetic_of_ne`, `CosmeticSurgeryConjecture.niWuCosmeticSurgeryTheorem`, `CosmeticSurgeryConjecture.smoothAmbientIsotopic_unknot_of_isPurelyCosmetic_of_ne`, `CosmeticSurgeryConjecture.eq_of_isPurelyCosmetic_rightHandedTrefoil`, `concordant_or_concordant_reverse_self`, `concordant_or_concordant_reverse_reverse`, `AkbulutKirbyConjecture.isSmoothlySlice_of_zeroSurgery_homeomorph_unknot`, and `AkbulutKirbyConjecture.sliceGenus_eq_zero_of_zeroSurgery_homeomorph_unknot`.

**Sources**: [Gabai 1987](https://doi.org/10.4310/jdg/1214441488), *Foliations and the topology of 3-manifolds. III*; [Ni & Wu 2015](https://doi.org/10.1515/crelle-2013-0067), *Cosmetic surgeries on knots in S^3*; [Hanselman 2023](https://doi.org/10.4171/jems/1218), *Heegaard Floer homology and cosmetic surgeries in S^3*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Kirby 1997](https://doi.org/10.1090/amsip/002.2/02), *Problems in low-dimensional topology*


### Homological Thinness and Torsion-Order Unknot Detection

`PaperLib.KnotTheory.FloerHomology.ThinGridHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/ThinGridHomology.lean) · 22 public theorems · 4 definitions · 763 lines

Flags: 5 results depend on megatheorems

This module builds on `PaperLib.Topology.FloerKnotHomology.BigradedStabilization` (re-exported publicly) to develop the bigraded specialization long exact sequence, the (Lean with standard axioms) `δ`-thinness torsion-order theorem, and `@[megatheorem_corollary]` unknot-detection theorems:

1. **Bigraded specialization long exact sequence** (under standard Lean axioms): the concrete `R`-linear specialization map `GH⁻ → G-hat` has bidegree `(0, 0)` and the concrete `R`-linear connecting homomorphism `δ : G-hat → GH⁻` has bidegree `(+1, +1)`.
2. **standard Lean axioms `δ`-thinness theorem** (under standard Lean axioms): every homologically thin knot grid (`G-hat` supported on a single diagonal `m - a = c`) satisfies vanishing of `GH⁻` above the diagonal `c`, `hG.torsionOrder K ≤ 1`, and `GH⁻(G; K) ≃ₗ[K[X]] K[X] × (K[X] / (X))^k` (together with `GridLink`-level thinness and unknot witnesses).
3. **Torsion-order, total-rank, and thin-knot unknot detection** (`@[megatheorem_corollary]`): combining universal-coefficient invariance, bigraded stabilization, marking-swap Alexander symmetry, Ozsváth--Szabó genus detection, and Ghiggini--Ni fiberedness detection yields `hG.torsionOrder R = 0 ↔ SmoothAmbientIsotopic K unknot`, `totalDim(G-hat(G, i; R)) = 1 ↔ SmoothAmbientIsotopic K unknot`, and `hG.torsionOrder R = 1` for every nontrivial homologically thin knot over every characteristic-two field `R`.

**Public declarations** (extracted from source; the module docstring lists none)

`GridDiagram.simplyBlockedSpecializationMap`, `GridDiagram.simplyBlockedSpecializationMap_unblockedHomologyClass`, `GridDiagram.exact_X_smul_simplyBlockedSpecializationMap`, `GridDiagram.simplyBlockedConnectingMap`, `GridDiagram.simplyBlockedConnectingMap_apply_of_lift`, `GridDiagram.exact_simplyBlockedConnectingMap_X_smul`, `OddComponentGridDiagram.simplyBlockedSpecializationMap_mem_bigradedHatHomologyPiece`, `OddComponentGridDiagram.simplyBlockedConnectingMap_mem_bigradedUnblockedHomologyPiece`, `GridDiagram.IsKnot.IsHomologicallyThin`, `GridDiagram.IsKnot.isHomologicallyThin_def`, `GridDiagram.IsKnot.isHomologicallyThin_iff_support`, `GridDiagram.IsKnot.IsHomologicallyThin.bigradedUnblockedHomologyPiece_eq_bot_of_gt`, `GridDiagram.IsKnot.IsHomologicallyThin.torsionOrder_le_one`, `GridDiagram.IsKnot.IsHomologicallyThin.exists_unblockedHomology_equiv_quotient_X`, `GridLink.IsKnot.IsHomologicallyThin`, `GridLink.IsKnot.isHomologicallyThin_def`, `GridDiagram.IsKnot.IsHomologicallyThin.toGridLink`, `GridLink.IsKnot.IsHomologicallyThin.torsionOrder_le_one`, `GridDiagram.IsKnot.isHomologicallyThin_of_totalDim_eq_one`, `GridDiagram.IsKnot.isHomologicallyThin_unknot`, `GridLink.IsKnot.isHomologicallyThin_unknot`, `torsionOrder_eq_zero_iff_smoothAmbientIsotopic_unknot`, `totalDim_simplyBlocked_eq_one_iff_smoothAmbientIsotopic_unknot`, `torsionOrder_eq_one_of_le_one_of_not_smoothAmbientIsotopic_unknot`, `torsionOrder_eq_one_of_isHomologicallyThin_of_not_unknot`, `thin_decomposition_index_eq_zero_iff_smoothAmbientIsotopic_unknot`

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Alishahi & Eftekhary 2020](https://doi.org/10.2140/gt.2020.24.2435), *Knot Floer homology and the unknotting number*; [Ozsváth & Szabó 2003](https://doi.org/10.2140/gt.2003.7.225), *Heegaard Floer homology and alternating knots*; [Ozsváth & Szabó 2004](https://doi.org/10.2140/gt.2004.8.311), *Holomorphic disks and genus bounds*


### Planarity, Mirror Inversion, and Trefoil Khovanov Categorification

`PaperLib.KnotTheory.FloerHomology.TrefoilKhovanov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/FloerHomology/TrefoilKhovanov.lean) · 8 public theorems · 0 definitions · 214 lines

This module establishes mirror inversion of the enhanced state sum and graded Khovanov Euler characteristic for planar oriented PD-codes, re-exports connectivity, face count, and planarity of the standard three-crossing oriented PD-code `TauCeti.rightHandedTrefoilPDCode` and its mirror from `PaperLib.KnotTheory.PDCode.Alternating`, and evaluates their graded Khovanov Euler characteristics in factored Jones-specialization and expanded Laurent forms together with trefoil chirality:

1. **Mirror inversion (`TauCeti.OrientedPDCode.enhancedStateSum_mirror`, `TauCeti.OrientedPDCode.khovanovEulerChar_mirror`)**: reflecting an oriented PD-code applies `LaurentPolynomial.invert` (`q ↦ q⁻¹`) to `enhancedStateSum` and hence to `khovanovEulerChar` over any nontrivial Noetherian commutative ring satisfying `HasRankNullity`.
2. **Planarity of the right-handed and left-handed trefoil diagrams (re-exported from `PaperLib.KnotTheory.PDCode.Alternating`: `TauCeti.faceCount_rightHandedTrefoilPDCode`, `TauCeti.isConnected_rightHandedTrefoilPDCode`, `TauCeti.isPlanar_rightHandedTrefoilPDCode`, `TauCeti.isPlanar_mirror_rightHandedTrefoilPDCode`)**: the underlying `4`-valent crossing graph of `rightHandedTrefoilPDCode` is connected with `5` faces (`3 + 2`), providing `IsPlanar` for both `rightHandedTrefoilPDCode` and its mirror.
3. **Trefoil graded Khovanov Euler characteristic and chirality (`TauCeti.OrientedPDCode.khovanovEulerChar_rightHandedTrefoilPDCode_eq_mul`, `TauCeti.OrientedPDCode.khovanovEulerChar_rightHandedTrefoilPDCode`, `TauCeti.OrientedPDCode.khovanovEulerChar_mirror_rightHandedTrefoilPDCode_eq_mul`, `TauCeti.OrientedPDCode.khovanovEulerChar_mirror_rightHandedTrefoilPDCode`, `TauCeti.OrientedPDCode.khovanovEulerChar_rightHandedTrefoilPDCode_ne_mirror`)**: explicit Laurent polynomial evaluations `(T + T⁻¹)(T² + T⁶ - T⁸) = T + T³ + T⁵ - T⁹` and `(T + T⁻¹)(T⁻² + T⁻⁶ - T⁻⁸) = T⁻¹ + T⁻³ + T⁻⁵ - T⁻⁹`, chirality `χ_q Kh(D_tref) ≠ χ_q Kh(D_tref.mirror)`, and concrete integral specialization over `ℤ`.

**Main declarations**

- `TauCeti.OrientedPDCode.enhancedStateSum_mirror`, `TauCeti.OrientedPDCode.khovanovEulerChar_mirror`: mirror inversion of the enhanced state sum and graded Khovanov Euler characteristic.
- `TauCeti.faceCount_rightHandedTrefoilPDCode`, `TauCeti.isConnected_rightHandedTrefoilPDCode`, `TauCeti.isPlanar_rightHandedTrefoilPDCode`, `TauCeti.isPlanar_mirror_rightHandedTrefoilPDCode`: re-exported from `PaperLib.KnotTheory.PDCode.Alternating` (face count, connectivity, and planarity of the right-handed trefoil diagram and its mirror).
- `TauCeti.OrientedPDCode.khovanovEulerChar_rightHandedTrefoilPDCode_eq_mul`, `TauCeti.OrientedPDCode.khovanovEulerChar_rightHandedTrefoilPDCode`, `TauCeti.OrientedPDCode.khovanovEulerChar_mirror_rightHandedTrefoilPDCode_eq_mul`, `TauCeti.OrientedPDCode.khovanovEulerChar_mirror_rightHandedTrefoilPDCode`, `TauCeti.OrientedPDCode.khovanovEulerChar_rightHandedTrefoilPDCode_ne_mirror`, `TauCeti.OrientedPDCode.khovanovEulerChar_rightHandedTrefoilPDCode_int`: factored and expanded graded Khovanov Euler characteristics and chirality of the right-handed and left-handed trefoil diagrams.

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*


