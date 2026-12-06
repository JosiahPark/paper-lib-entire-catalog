# Concordance

Area `PaperLib.KnotTheory.Concordance` of DeepMind's PaperLib: 11 modules, 477 public theorems, 93 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Amphichiral` | 97 | Amphichiral Smooth Links, Key-Chain Links, and Fox–Milnor Cancellation |
| `ConnectedSum/Basic` | 63 | Algebraic and Isotopy Properties of Knot Connected Sum, Turnover, and Reverse Mirror |
| `ConnectedSum/CapSum` | 64 | Planar Sliding, Cap Superposition, and Smooth-Isotopy Associativity of Connected Sums |
| `ConnectedSum/Concordance` | 66 | Algebra of Connected-Sum Concordances, Conformal Sphere Boosts, and Slice Invariants |
| `GridChainXHomotopyInterop/BlockedMaslovBridge` | 50 | Grid Blocked Complex, X-Marking Homotopy, and Maslov Grading Bridge |
| `LevineAlgebraicGroup/MetabolicSeifertTristramLevineHom` | 108 | Metabolic Seifert Matrices, Levine's Algebraic Concordance Group, and Signature Homomorphisms |
| `LevineMetabolicGroup/AlgebraicWittGroup` | 5 | Levine's Abelian Witt Theorem, Order Witnesses, and Fox--Milnor Normalization |
| `LevineMetabolicGroup/AlgebraicWittStructure` | 5 | Transpose Invariance and Witt Structure on Levine's Algebraic Concordance Group |
| `LevineMetabolicGroup/LevineConcordanceGroup` | 8 | Levine--Tristram Signature Vanishing and Nullity Additivity on Canonical `𝒢_ℤ` |
| `LevineMetabolicGroup/MetabolicWittSaturation` | 9 | PID Metabolic Characterization, Block Sums, and S-Equivalence Invariance |
| `LevineMetabolicGroup/WittTransposeCancel` | 2 | Transpose Concordance for Integral Seifert Matrices |

### Amphichiral Smooth Links, Key-Chain Links, and Fox–Milnor Cancellation

`PaperLib.KnotTheory.Concordance.Amphichiral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Concordance/Amphichiral.lean) · 97 public theorems · 46 definitions · 1,336 lines

**Main definitions**

- `PaperLib.KnotTheory.IsOrientationPreservingSphereDiff`, `PaperLib.KnotTheory.IsOrientationReversingSphereDiff`: orientation-preserving and orientation-reversing `C^∞` self-diffeomorphisms of `S³`.
- `PaperLib.KnotTheory.diagSignIsometry`, `PaperLib.KnotTheory.reflectionCoordOneDiff`, `PaperLib.KnotTheory.pointFixedInvolutionDiff`, `PaperLib.KnotTheory.mirrorSphereDiff`: explicit diagonal orientation-reversing involutions on `S³` fixing `S²`, `S⁰`, or `unknot`.
- `PaperLib.KnotTheory.IsSignedAmphichiralMap`, `PaperLib.KnotTheory.IsSignedAmphichiral`, `PaperLib.KnotTheory.IsStronglySignedAmphichiral`, `PaperLib.KnotTheory.IsWeaklySignedAmphichiral`, `PaperLib.KnotTheory.IsNegativeAmphichiralMap`, `PaperLib.KnotTheory.IsNegativeAmphichiral`, `PaperLib.KnotTheory.IsStronglyNegativeAmphichiral`, `PaperLib.KnotTheory.IsWeaklyNegativeAmphichiral`, `PaperLib.KnotTheory.IsPositiveAmphichiralMap`, `PaperLib.KnotTheory.IsPositiveAmphichiral`, `PaperLib.KnotTheory.IsStronglyPositiveAmphichiral`, `PaperLib.KnotTheory.IsWeaklyPositiveAmphichiral`, `PaperLib.KnotTheory.pqSign`, `PaperLib.KnotTheory.IsPQAmphichiralMap`, `PaperLib.KnotTheory.IsPQAmphichiral`, `PaperLib.KnotTheory.IsStronglyPQAmphichiral`, `PaperLib.KnotTheory.IsWeaklyPQAmphichiral`, and their `PaperLib.KnotTheory.SmoothCircleEmbedding.*` specializations for knots.
- `PaperLib.KnotTheory.seifertFiberedLinkCore`, `PaperLib.KnotTheory.firstAxisCircleSet`, `PaperLib.KnotTheory.secondAxisCircleSet`, `PaperLib.KnotTheory.complexToEuclideanFour₂`, `PaperLib.KnotTheory.secondAxisCircle`, `PaperLib.KnotTheory.seifertFiberedLinkSet`, `PaperLib.KnotTheory.keyChainMeridianCircle`, `PaperLib.KnotTheory.keyChainLink`, `PaperLib.KnotTheory.keyChainLinkSet`: Seifert-fibered link sets `S(p, q | X)` and `(n + 1)`-component key-chain links `Hⁿ` in `S³`.
- `PaperLib.KnotTheory.trefoilAlexanderLaurent`, `PaperLib.KnotTheory.figureEightAlexanderLaurent`: symmetrized Alexander Laurent polynomials of the trefoil `3₁` and figure-eight knot `4₁`.

**Main results**

- `PaperLib.KnotTheory.IsOrientationReversingSphereDiff.pow_of_odd`, `PaperLib.KnotTheory.isOrientationReversingSphereDiff_of_unitSphereDiffeomorph_det_neg`: parity closure and orthogonal determinant criterion on `Diff(S³)`.
- `PaperLib.KnotTheory.IsSignedAmphichiralMap.exists_odd_pow_order_two_pow`: odd-power `2`-primary order reduction for finite-order signed amphichiral diffeomorphisms, together with `unknot` amphichirality witnesses.
- `PaperLib.KnotTheory.linkingNumber_eq_zero_of_sign_eq`: linking-number parity obstruction.
- `PaperLib.KnotTheory.not_isFoxMilnorLaurent_trefoilAlexanderLaurent`, `PaperLib.KnotTheory.not_isFoxMilnorLaurent_figureEightAlexanderLaurent`, `PaperLib.KnotTheory.isFoxMilnorLaurent_trefoilSq_mul_iff`: Fox–Milnor determinant-square obstructions and trefoil-square cancellation.

**Literature-linked results**

- *theorem, exact match* — 2-primary reduction for finite-order signed amphichiral diffeomorphisms: raising f to an odd power preserves signed amphichirality and produces a map of prime-power order 2^k. (4 declarations; Hartley 1980; Kawauchi 1996)
- *theorem, exact match* — Explicit involution witnesses showing the smooth unknot is both strongly positive and strongly negative amphichiral (including point-fixed symmetry) and hence neither weakly positive nor weakly negative. (10 declarations; Hartley 1980; Kawauchi 1996)
- *theorem, exact match* — Linking-number obstruction for 2-component amphichiral links: equal orientation-signs (+,+ or -,-) force linkingNumber = 0, whereas opposite signs (+,-) admit nonzero and odd linking numbers. (4 declarations; Kawauchi 1996; Lickorish 1997)
- *theorem, exact match* — Fox-Milnor determinant square condition |Delta(-1)| = k^2 applied to the trefoil (3_1, det = 3) and strongly negative amphichiral figure-eight knot (4_1, det = 5), proving that the Fox-Milnor polynomial obstruction fails for the Alexander polynomials of 3_1, 4_1, and 3_1 # 3_1 # 4_1. (10 declarations; Fox & Milnor 1966; Lickorish 1997; Kawauchi 1996)

**Sources**: [Kawauchi 1996](https://doi.org/10.1007/978-3-0348-9227-8), *A Survey of Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Hartley 1980](https://doi.org/10.1007/bf01420117), *Invertible amphicheiral knots*; [Hartley & Kawauchi 1979](https://doi.org/10.1007/bf01420207), *Polynomials of amphicheiral knots*; [Burde & Murasugi 1970](https://doi.org/10.1215/s0012-7094-70-03713-0), *Links and Seifert fiber spaces*; [Eisenbud & Neumann 1986](https://doi.org/10.1515/9781400881925), *Three-Dimensional Link Theory and Invariants of Plane Curve Singularities*; [Fox & Milnor 1966](https://doi.org/10.18910/7307), *Singularities of 2-spheres in 4-space and cobordism of knots*


### Algebraic and Isotopy Properties of Knot Connected Sum, Turnover, and Reverse Mirror

`PaperLib.KnotTheory.Concordance.ConnectedSum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Concordance/ConnectedSum/Basic.lean) · 63 public theorems · 0 definitions · 647 lines

This file develops the involutive, equivariant, ambient-isotopy, and slice-invariant algebra of the knot connected sum `TauCeti.SmoothCircleEmbedding.connectedSum`, the half-turn operation `TauCeti.SmoothCircleEmbedding.turnOver`, and the reverse-mirror operation `TauCeti.SmoothCircleEmbedding.reverseMirror` for smooth knots in the unit sphere of a real inner product space `E` of dimension `n + 1`.

**Main results**

- `PaperLib.SmoothCircleEmbedding.isConnectedSumPosition_iff`: logical characterization of `IsConnectedSumPosition ι K` by local agreement with `greatCircle ι` on `Im z ≤ 0` and positive vertical inner product on `Im z > 0`.
- `PaperLib.SmoothCircleEmbedding.IsConnectedSumPosition.inner_pos_iff`, `PaperLib.SmoothCircleEmbedding.IsConnectedSumPosition.inner_eq_zero_iff`, `PaperLib.SmoothCircleEmbedding.IsConnectedSumPosition.inner_eq_zero_iff_eq_one_or_neg_one`, `PaperLib.SmoothCircleEmbedding.IsConnectedSumPosition.inner_nonneg_iff`, `PaperLib.SmoothCircleEmbedding.IsConnectedSumPosition.inner_nonpos_iff`, `PaperLib.SmoothCircleEmbedding.IsConnectedSumPosition.inner_neg_iff`: exact sign and antipodal equator comparisons for the vertical coordinate `⟪K z, ι i⟫` of a knot in connected-sum position.
- `PaperLib.SmoothCircleEmbedding.not_isConnectedSumPosition_reverse_greatCircle`, `PaperLib.SmoothCircleEmbedding.exists_isConnectedSumPosition_and_not`: non-tautology and non-vacuity witnesses for `IsConnectedSumPosition`.
- `PaperLib.SmoothCircleEmbedding.turnOver_turnOver`, `PaperLib.SmoothCircleEmbedding.turnOver_greatCircle`, `PaperLib.SmoothCircleEmbedding.turnOver_rotate`, `PaperLib.SmoothCircleEmbedding.turnOver_reverse`, `PaperLib.SmoothCircleEmbedding.smoothAmbientIsotopic_turnOver`, `PaperLib.SmoothCircleEmbedding.cobordismDistance_turnOver`: involutivity, equivariant, and smooth ambient isotopy algebra of `turnOver`, together with invariance of smooth/topological sliceness, slice genera, and cobordism distance.
- `PaperLib.SmoothCircleEmbedding.coe_reverseMirror_eq_reflection_one`, `PaperLib.SmoothCircleEmbedding.reverseMirror_reverseMirror`, `PaperLib.SmoothCircleEmbedding.reverseMirror_turnOver`, `PaperLib.SmoothCircleEmbedding.isConnectedSumPosition_reverseMirror_iff`, `PaperLib.SmoothCircleEmbedding.smoothAmbientIsotopic_reverseMirror_reverse_mirror`, `PaperLib.SmoothCircleEmbedding.reverseMirror_connectedSum`: hyperplane-reflection formula, involutivity, iff-preservation of connected-sum position, smooth ambient isotopy to `K.reverse.mirror`, and homomorphism property of `reverseMirror` across `connectedSum`.
- `PaperLib.SmoothCircleEmbedding.inner_connectedSum_pos_iff`, `PaperLib.SmoothCircleEmbedding.inner_connectedSum_eq_zero_iff_eq_one_or_neg_one`, `PaperLib.SmoothCircleEmbedding.greatCircle_connectedSum_eq_turnOver`, `PaperLib.SmoothCircleEmbedding.smoothAmbientIsotopic_greatCircle_connectedSum`, `PaperLib.SmoothCircleEmbedding.smoothAmbientIsotopic_connectedSum_comm`, `PaperLib.SmoothCircleEmbedding.cobordismDistance_connectedSum_comm_eq_zero`: equator separation, left-unit, and commutativity properties of `connectedSum` up to smooth ambient isotopy, and their consequences for sliceness, slice genera, and cobordism distance.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Fox & Milnor 1966](https://doi.org/10.18910/7307), *Singularities of 2-spheres in 4-space and cobordism of knots*


### Planar Sliding, Cap Superposition, and Smooth-Isotopy Associativity of Connected Sums

`PaperLib.KnotTheory.Concordance.ConnectedSum.CapSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Concordance/ConnectedSum/CapSum.lean) · 64 public theorems · 11 definitions · 1,083 lines

Public theory of planar sliding (`PaperLib.SmoothCircleEmbedding.planeSlide`), small-cap concentration (`PaperLib.SmoothCircleEmbedding.IsCapPosition`), disjoint $m$-cap configurations (`PaperLib.SmoothCircleEmbedding.IsCapConfiguration`), and cap superposition (`PaperLib.SmoothCircleEmbedding.capSum`) for knots in the unit sphere of $E$ ($\dim_{\mathbb{R}} E = n + 1$) along `TauCeti.SmoothCircleEmbedding.greatCircle ι` ($\iota : \mathbb{C} \hookrightarrow E$), upgrading connected-sum associativity to `TauCeti.SmoothIsotopic` and `TauCeti.SmoothEmbedding.SmoothAmbientIsotopic`:

**Main declarations**

- `PaperLib.SmoothCircleEmbedding.planeSlide`, `PaperLib.SmoothCircleEmbedding.planeSlideEquiv`, `PaperLib.SmoothCircleEmbedding.smoothIsotopic_planeSlide`, `PaperLib.SmoothCircleEmbedding.smoothAmbientIsotopic_planeSlide`, `PaperLib.SmoothCircleEmbedding.concordant_planeSlide`, `PaperLib.SmoothCircleEmbedding.IsCapPosition`, `PaperLib.SmoothCircleEmbedding.IsConnectedSumPosition.eventually_isCapPosition_boost`, `PaperLib.SmoothCircleEmbedding.IsCapConfiguration`, `PaperLib.SmoothCircleEmbedding.IsCapConfiguration.pairwise_disjoint_arc`, `PaperLib.SmoothCircleEmbedding.IsCapConfiguration.pairwise_disjoint_cap`, `PaperLib.SmoothCircleEmbedding.capSum`, `PaperLib.SmoothCircleEmbedding.smoothIsotopic_capSum`, `PaperLib.SmoothCircleEmbedding.smoothAmbientIsotopic_capSum`, `PaperLib.SmoothCircleEmbedding.concordant_capSum`, `PaperLib.SmoothCircleEmbedding.connectedSum_eq_capSum`, `PaperLib.SmoothCircleEmbedding.connectedSum_capSum_eq`, `PaperLib.SmoothCircleEmbedding.connectedSum_capSum_eq'`, `PaperLib.SmoothCircleEmbedding.smoothIsotopic_connectedSum_boost`, `PaperLib.SmoothCircleEmbedding.smoothAmbientIsotopic_connectedSum_boost`, `PaperLib.SmoothCircleEmbedding.exists_smoothIsotopic_connectedSum_assoc`, `PaperLib.SmoothCircleEmbedding.exists_smoothAmbientIsotopic_connectedSum_assoc`, `PaperLib.SmoothCircleEmbedding.exists_concordant_connectedSum_assoc`, `PaperLib.SmoothCircleEmbedding.exists_connectedSum_assoc`.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Rolfsen 1976](https://openalex.org/W1607742244), *Knots and Links*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*


### Algebra of Connected-Sum Concordances, Conformal Sphere Boosts, and Slice Invariants

`PaperLib.KnotTheory.Concordance.ConnectedSum.Concordance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Concordance/ConnectedSum/Concordance.lean) · 66 public theorems · 4 definitions · 989 lines

This module develops the functorial, equivariant, and one-parameter boost algebra of smooth knot concordances in connected-sum position (`TauCeti.SmoothEmbedding.Concordance.IsConnectedSumPosition` and `TauCeti.SmoothEmbedding.Concordance.connectedSum`), together with slice-knot, slice-genus, and cobordism-distance consequences across connected sums:

1. **Connected-sum position, turnover, interchange law, equivariance, and witnesses**: characterization and functoriality of `TauCeti.SmoothEmbedding.Concordance.IsConnectedSumPosition`, positive/negative witnesses, `PaperLib.SmoothEmbedding.Concordance.turnOver`, the middle-four interchange law `trans_connectedSum`, hemisphere sign separation `sign_inner_connectedSum`, endpoint reindexing `congrEndpoints`, unit and turnover-commutativity laws, and ambient isometry / mirroring equivariance.
2. **One-parameter boost group and positioning**: additive group laws (`boost_zero`, `boost_boost`, `boostEquiv`), nonnegative boost closure (`IsConnectedSumPosition.boost`), filter-eventual boost positioning (`eventually_isConnectedSumPosition_boost`), and first-order arc-straightened connected-sum concordances (`concordant_connectedSum_left_of_mfderiv_eq`, `concordant_connectedSum_right_of_mfderiv_eq`).
3. **Unknot positioning and slice / cobordism transfer**: ambient-isotopy positioning in $S^3$, closure of sliceness and vanishing slice genera, unit cancellation, and both-sided congruence of `TauCeti.cobordismDistance` across connected-sum concordances.

**Main definitions**

- `PaperLib.SmoothEmbedding.Concordance.congrEndpoints`, `PaperLib.SmoothEmbedding.Concordance.turnOver`, `PaperLib.SmoothEmbedding.Concordance.mirror`: endpoint reindexing, half-turn turnover, and hyperplane mirror reflection of smooth concordances.
- `PaperLib.SmoothCircleEmbedding.boostEquiv`: self-equivalence of smooth knots in `Sⁿ` induced by a conformal sphere boost of rapidity `a`.

**Main results**

- `PaperLib.SmoothEmbedding.Concordance.isConnectedSumPosition_iff`, `PaperLib.SmoothEmbedding.Concordance.isConnectedSumPosition_refl_iff`, `PaperLib.SmoothEmbedding.Concordance.isConnectedSumPosition_symm_iff`, `PaperLib.SmoothEmbedding.Concordance.exists_concordance_isConnectedSumPosition_and_not`: characterizations and positive/negative witnesses on unit spheres.
- `PaperLib.SmoothEmbedding.Concordance.trans_connectedSum`, `PaperLib.SmoothEmbedding.Concordance.sign_inner_connectedSum`, `PaperLib.SmoothEmbedding.Concordance.connectedSum_refl_greatCircle`, `PaperLib.SmoothEmbedding.Concordance.refl_greatCircle_connectedSum`, `PaperLib.SmoothEmbedding.Concordance.turnOver_connectedSum`, `PaperLib.SmoothEmbedding.Concordance.transDiffeomorph_connectedSum`, `PaperLib.SmoothEmbedding.Concordance.mirror_connectedSum`: functoriality, middle-four interchange, units, turnover commutativity, and equivariance of glued concordances.
- `PaperLib.SmoothCircleEmbedding.boost_zero`, `PaperLib.SmoothCircleEmbedding.boost_boost`, `PaperLib.SmoothCircleEmbedding.IsConnectedSumPosition.boost`, `PaperLib.SmoothEmbedding.Concordance.boost_zero`, `PaperLib.SmoothEmbedding.Concordance.boost_boost`, `PaperLib.SmoothEmbedding.Concordance.IsConnectedSumPosition.boost`, `PaperLib.SmoothCircleEmbedding.eventually_isConnectedSumPosition_boost`, `PaperLib.SmoothCircleEmbedding.concordant_connectedSum_left_of_mfderiv_eq`, `PaperLib.SmoothCircleEmbedding.concordant_connectedSum_right_of_mfderiv_eq`: boost group and positioning.
- `PaperLib.SmoothCircleEmbedding.exists_smoothAmbientIsotopic_isConnectedSumPosition_unknot`, `PaperLib.SmoothCircleEmbedding.concordant_greatCircle_connectedSum_of_concordance`, `PaperLib.SmoothCircleEmbedding.isSmoothlySlice_connectedSum_of_concordance_greatCircle`, `PaperLib.SmoothCircleEmbedding.concordant_connectedSum_of_concordance_greatCircle_left`, `PaperLib.SmoothCircleEmbedding.concordant_connectedSum_of_concordance_greatCircle_right`, `PaperLib.SmoothCircleEmbedding.cobordismDistance_connectedSum_congr`, `PaperLib.SmoothCircleEmbedding.cobordismDistance_connectedSum_congr_right`: slice and cobordism laws.

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Livingston 2005](https://doi.org/10.1016/b978-044451452-3/50008-3), *A Survey of Classical Knot Concordance*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Fox & Milnor 1966](https://doi.org/10.18910/7307), *Singularities of 2-spheres in 4-space and cobordism of knots*


### Grid Blocked Complex, X-Marking Homotopy, and Maslov Grading Bridge

`PaperLib.KnotTheory.Concordance.GridChainXHomotopyInterop.BlockedMaslovBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Concordance/GridChainXHomotopyInterop/BlockedMaslovBridge.lean) · 50 public theorems · 8 definitions · 1,091 lines

This module establishes the interoperability bridge among the fully blocked, simply blocked, and unblocked grid chain complexes under standard Lean axioms:

1. **Blocked / simply blocked / unblocked specialization bridge**: categorical differential compatibility for `fullyBlockedComplex`, `unblockedComplex`, and `simplyBlockedComplex` via `simplyBlockedChainEquiv`; constant-coefficient specialization `simplyBlockedToFullyBlocked` from `GridChainHat (ZMod 2) n i` to `GridChain (ZMod 2) n`; factorization through `simplyBlockedSpecialization`; differential intertwining; cycle/boundary preservation; and the induced `ZMod 2`-linear map `simplyBlockedToFullyBlockedHomologyMap`.
2. **`X`-action chain homotopies and bigrading shifts**: unification of `XHomotopyRectangles`, `XHomotopyCoefficient`, `XHomotopy`, and `XHomotopyDecompositions`; the Maslov--Alexander shift `xHomotopy_maslov_alexander_shift`; the bidegree `(-1, -1)` shift theorems `xHomotopy_mem_bigradedChainMinusPiece` and `simplyBlockedXHomotopy_mem_bigradedChainHatPiece`; off-diagonal decomposition cancellation `xHomotopyDecompositions_offDiag_sum_zero`; commutator identity `xHomotopy_commutator_unblockedDifferential`; homology-level nullhomotopy `xHomotopy_nullhomotopic_on_homology`; and knot specialization `xHomotopy_isKnot_homology_action`.
3. **Maslov drop by 1 and Ch. 4 short-exact filtration**: `fullyBlockedDiff_maslovDrop_one` (and its rectangle-level and `OddComponentGridDiagram` counterparts) together with `unblocked_simplyBlocked_shortExact_and_triangle` packaging the short exact sequence of complexes, the three homology exact-triangle identities, and the bigraded chain-level short exact sequence.
4. **Graded Euler-characteristic compatibility, transpose invariance, and witnesses**: `simplyBlockedChainEquiv_eulerChar_eq` and `simplyBlockedChainEquiv_poincareSeries_eq`; transpose invariance `bigradedSimplyBlockedHomologyPoincareSeries_transpose` and `gradedSimplyBlockedHomologyEulerChar_transpose` via `simplyBlockedTransposeEquiv`; `gradedFullyBlockedComplex_eulerChar_compat`; and concrete witnesses on `GridDiagram.twoByTwo`, `GridDiagram.unknot 1`, and `GridDiagram.torusLink 1 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`fullyBlockedChainEquiv`, `unblockedChainEquiv`, `fullyBlockedComplex_d_via_chainEquiv`, `fullyBlockedComplex_d_single`, `unblockedComplex_d_via_chainEquiv`, `simplyBlockedComplex_d_via_chainEquiv`, `simplyBlockedChainEquiv_symm_differential`, `simplyBlockedSpecialization_comm_complex_d`, `simplyBlockedToFullyBlocked`, `simplyBlockedToFullyBlocked_def`, `simplyBlockedToFullyBlocked_apply`, `simplyBlockedToFullyBlocked_single`, `simplyBlockedToFullyBlocked_surjective`, `simplyBlockedToFullyBlocked_X_smul`, `simplyBlockedToFullyBlocked_comp_simplyBlockedSpecialization`, `simplyBlockedToFullyBlocked_comm_differential`, `fullyBlockedDifferentialOnGenerator_eq_constantCoeff_simplyBlocked`, `simplyBlockedToFullyBlocked_mem_fullyBlockedCycles`, `simplyBlockedToFullyBlocked_mem_fullyBlockedBoundaries`, `simplyBlockedComplex_d_to_fullyBlockedComplex_d`, `simplyBlockedToFullyBlockedHomologyMap`, `simplyBlockedToFullyBlockedHomologyMap_oneVariableSpecializationHomologyClass`, `simplyBlockedToFullyBlockedHomologyMap_smul`, `simplyBlockedToFullyBlockedHomologyMap_X_smul`, `xHomotopyRectangles_mem_iff`, `xHomotopyRectangles_disjoint_unblocked`, `xHomotopyCoefficient_eq_sum`, `xHomotopy_single_apply`, `xHomotopy_apply_apply`, `xHomotopyDecompositions_mem_iff`, `xHomotopy_maslov_alexander_shift`, `xHomotopy_monomialBidegree_shift`, `xHomotopy_mem_bigradedChainMinusPiece`, `simplyBlockedXHomotopy_mem_bigradedChainHatPiece`, `xHomotopyDecompositions_offDiag_sum_zero`, `xHomotopy_commutator_unblockedDifferential`, `xHomotopy_unblocked_homotopy_of_sameCycle`, `xHomotopy_unblocked_homology_eq_of_sameCycle`, `xHomotopy_nullhomotopic_on_homology`, `xHomotopy_isKnot_homology_action` …

**Sources**: [Ozsváth, Stipsicz & Szabó 2015](https://doi.org/10.1090/surv/208), *Grid Homology for Knots and Links*; [Manolescu, Ozsváth, Szabó & Thurston 2007](https://doi.org/10.2140/gt.2007.11.2339), *On combinatorial link Floer homology*


### Metabolic Seifert Matrices, Levine's Algebraic Concordance Group, and Signature Homomorphisms

`PaperLib.KnotTheory.Concordance.LevineAlgebraicGroup.MetabolicSeifertTristramLevineHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Concordance/LevineAlgebraicGroup/MetabolicSeifertTristramLevineHom.lean) · 108 public theorems · 23 definitions · 1,388 lines

Develops Levine's algebraic knot concordance group `AlgebraicConcordanceGroup`, metabolicity criteria over fields and `ℤ` (saturation and Levine cancellation), `S`-equivalence invariance, the Fox–Milnor factorization theorem, and the Tristram–Levine averaged signature and jump group homomorphisms `tristramLevineSignatureHom` and `tristramLevineJumpHom`, together with order-`2` (`4₁`, `negAmphicheiral a` for `a ≠ 0`), slice (`6₁`), and infinite-order (`3₁`) witnesses under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsMetabolicSeifertMatrix`, `isMetabolicSeifertMatrix_def`, `isMetabolicSeifertMatrix_iff`, `IsMetabolicSeifertMatrix.exists_card_eq_two_mul`, `IsMetabolicSeifertMatrix.card_even`, `isMetabolicSeifertMatrix_iff_exists_isCompl_metabolizer`, `isMetabolicSeifertMatrix_iff_exists_halfRank_isotropic`, `isMetabolicSeifertMatrix_of_isEmpty`, `isMetabolicSeifertMatrix_zero_of_even`, `isMetabolicSeifertMatrix_submatrix_equiv_iff`, `isMetabolicSeifertMatrix_congr`, `isMetabolicSeifertMatrix_congr_iff`, `isMetabolicSeifertMatrix_map`, `isMetabolicSeifertMatrix_transpose_iff`, `isMetabolicSeifertMatrix_neg_iff`, `isMetabolicSeifertMatrix_fromBlocks_zero`, `isMetabolicSeifertMatrix_fromBlocks_neg_self`, `isMetabolicSeifertMatrix_iff_map_rat`, `isMetabolicSeifertMatrix_fin_iff_map_rat`, `isMetabolicSeifertMatrix_of_fromBlocks_zero`, `isMetabolicSeifertMatrix_of_fromBlocks_zero_int`, `isMetabolicSeifertMatrix_enlargeColumn_iff`, `isMetabolicSeifertMatrix_enlargeRow_iff`, `isMetabolicSeifertMatrix_enlargeColumnFin_iff`, `isMetabolicSeifertMatrix_enlargeRowFin_iff`, `isMetabolicSeifertMatrix_iff_of_isMove`, `isMetabolicSeifertMatrix_iff_of_sEquivalent`, `isAlgebraicallySlice_iff_isMetabolicSeifertMatrix_of_det_ne_zero`, `negAmphicheiralMatrix`, `negAmphicheiralMatrix_def`, `negAmphicheiralMatrix_apply`, `map_negAmphicheiralMatrix`, `isKnotSeifertMatrix_negAmphicheiralMatrix`, `even_of_det_sub_transpose_eq_one`, `KnotSeifertMatrix`, `ofMatrix`, `ofMatrix_val`, `zero`, `zero_val`, `isKnot_orthogonalSum` …

**Sources**: [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Burde & Zieschang 2003](https://doi.org/10.1515/9783110198034), *Knots*; [Livingston 2005](https://doi.org/10.1016/b978-044451452-3/50008-3), *A Survey of Classical Knot Concordance*; [Levine 1969](https://doi.org/10.1007/bf02564525), *Knot cobordism groups in codimension two*; [Fox & Milnor 1966](https://doi.org/10.18910/7307), *Singularities of 2-spheres in 4-space and cobordism of knots*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*


### Levine's Abelian Witt Theorem, Order Witnesses, and Fox--Milnor Normalization

`PaperLib.KnotTheory.Concordance.LevineMetabolicGroup.AlgebraicWittGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Concordance/LevineMetabolicGroup/AlgebraicWittGroup.lean) · 5 public theorems · 0 definitions · 135 lines

Establishes universe-polymorphic `IsKnotSeifertMatrix` Fox--Milnor factorization, non-metabolicity of `3₁`, infinite `ℤ`-order of `[3₁]` in canonical `AlgebraicConcordanceGroup`, Levine's combined abelian Witt theorem including transpose invariance `[Xᵀ] = [X]` and `-[X] = [-Xᵀ]`, and the normalized Fox--Milnor theorem distinguishing `4₁` from the slice knot `6₁` under standard Lean axioms.

**Main results**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.IsMetabolicSeifertMatrix.foxMilnor_factorization` and `PaperLib.KnotTheory.ConcordanceUnknotLegend.foxMilnor_metabolicAlexander_normFactor`: Fox--Milnor factorization `Δ_V(T) = f(T) * f(T⁻¹)` with `f(1)^2 = 1` separating `4₁` from `6₁`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.exists_knotSeifertMatrix_nonmetabolic` and `PaperLib.KnotTheory.ConcordanceUnknotLegend.trefoil_infinite_order`: non-metabolic and infinite `ℤ`-order witnesses on canonical `KnotSeifertMatrix` and `AlgebraicConcordanceGroup`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.algebraicConcordanceGroup_abelianWitt`: combined Levine abelian Witt theorem.

**Sources**: [Fox & Milnor 1966](https://doi.org/10.18910/7307), *Singularities of 2-spheres in 4-space and cobordism of knots*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*; [Murasugi 1965](https://doi.org/10.1090/s0002-9947-1965-0171275-5), *On a Certain Numerical Invariant of Link Types*


### Transpose Invariance and Witt Structure on Levine's Algebraic Concordance Group

`PaperLib.KnotTheory.Concordance.LevineMetabolicGroup.AlgebraicWittStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Concordance/LevineMetabolicGroup/AlgebraicWittStructure.lean) · 5 public theorems · 1 definitions · 96 lines

Extends the canonical `KnotTheory.ConcordanceTorusVassiliev.KnotSeifertMatrix` and `KnotTheory.ConcordanceTorusVassiliev.AlgebraicConcordanceGroup` carriers with knot Seifert transposition `knotSeifertTranspose`, proving transpose concordance `[Xᵀ] = [X]` and the inverse formula `-[X] = [-Xᵀ]` via `WittTransposeCancel` under standard Lean axioms.

**Main definitions**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.knotSeifertTranspose`: transposition on the canonical `KnotTheory.ConcordanceTorusVassiliev.KnotSeifertMatrix` carrier.

**Main results (in `PaperLib.KnotTheory.ConcordanceUnknotLegend`)**

- `algebraicConcordant_knotSeifertTranspose`, `mk_knotSeifertTranspose`, and `neg_mk_eq_neg_knotSeifertTranspose`: transpose invariance `[Xᵀ] = [X]` and `-[X] = [-Xᵀ]` in `AlgebraicConcordanceGroup`.
- `isMetabolicSeifertMatrix_figureEight_add_self`: metabolicity of `4₁ ⊕ 4₁`.

**Sources**: [Levine 1969](https://doi.org/10.1007/bf02564525), *Knot cobordism groups in codimension two*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Levine--Tristram Signature Vanishing and Nullity Additivity on Canonical `𝒢_ℤ`

`PaperLib.KnotTheory.Concordance.LevineMetabolicGroup.LevineConcordanceGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Concordance/LevineMetabolicGroup/LevineConcordanceGroup.lean) · 8 public theorems · 0 definitions · 195 lines

Extends the canonical `KnotTheory.ConcordanceTorusVassiliev.tristramLevineSignatureHom` concordance homomorphism with orthogonal-sum additivity of Tristram--Levine nullities on canonical `KnotSeifertMatrix`, metabolic vanishing of both averaged and unaveraged signatures, `S`-equivalence invariance of nullities, prime-power coincidence, and trefoil/figure-eight separation witnesses under standard Lean axioms.

**Main results (in `PaperLib.KnotTheory.ConcordanceUnknotLegend`)**

- `tristramLevineNullity_knotAdd`: orthogonal-sum additivity of Tristram--Levine nullities on `KnotTheory.ConcordanceTorusVassiliev.KnotSeifertMatrix`.
- `averagedTristramLevineSignature_eq_zero_of_isMetabolic` and `tristramLevineSignature_eq_zero_of_isMetabolic`: metabolic signature vanishing on canonical knot Seifert matrices.
- `levineTristramSignature_metabolicZero_hom`: combined metabolic vanishing, nullity invariance/additivity, prime-power homomorphism law, and `3₁`/`4₁` separation.

**Sources**: [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*; [Tristram 1969](https://doi.org/10.1017/s0305004100044947), *Some cobordism invariants for links*; [Livingston 2005](https://doi.org/10.1016/b978-044451452-3/50008-3), *A Survey of Classical Knot Concordance*


### PID Metabolic Characterization, Block Sums, and S-Equivalence Invariance

`PaperLib.KnotTheory.Concordance.LevineMetabolicGroup.MetabolicWittSaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Concordance/LevineMetabolicGroup/MetabolicWittSaturation.lean) · 9 public theorems · 0 definitions · 220 lines

This module provides a PID direct-summand characterization of `IsMetabolicSeifertMatrix`, even-size for integral square matrices with `(V - Vᵀ).det ≠ 0`, block orthogonal-sum characterization for `IsKnotSeifertMatrix` over `ℤ`, enlargement cancellation for integer metabolic matrices without determinant hypotheses, and `S`-equivalence invariance of metabolicity and algebraic sliceness over `ℤ`.

**Main results**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.isMetabolicSeifertMatrix_iff_exists_metabolizer`: PID direct-summand metabolizer characterization.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.even_card_of_det_sub_transpose_ne_zero` and `PaperLib.KnotTheory.ConcordanceUnknotLegend.isKnotSeifertMatrix_fromBlocks_zero_int_iff`: even-size for `(V - Vᵀ).det ≠ 0` and block orthogonal-sum characterization for integral knot Seifert matrices.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.isMetabolicSeifertMatrix_enlargeColumn_int_iff`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.isMetabolicSeifertMatrix_enlargeRow_int_iff`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.isMetabolicSeifertMatrix_enlargeColumnFin_int_iff`, `PaperLib.KnotTheory.ConcordanceUnknotLegend.isMetabolicSeifertMatrix_enlargeRowFin_int_iff`: enlargement cancellation for integer metabolic matrices without determinant hypotheses.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.sEquivalent_isMetabolicSeifertMatrix_iff` and `PaperLib.KnotTheory.ConcordanceUnknotLegend.isAlgebraicallySlice_iff_isMetabolicSeifertMatrix`: `S`-equivalence invariance of metabolicity and algebraic sliceness over `ℤ`.

**Sources**: [Levine 1969](https://doi.org/10.1007/bf02564525), *Knot cobordism groups in codimension two*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Transpose Concordance for Integral Seifert Matrices

`PaperLib.KnotTheory.Concordance.LevineMetabolicGroup.WittTransposeCancel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Concordance/LevineMetabolicGroup/WittTransposeCancel.lean) · 2 public theorems · 0 definitions · 344 lines

This module proves Levine's transpose concordance theorem showing that `V ⊕ (-Vᵀ)` is metabolic whenever `V : Matrix ι ι ℤ` has nondegenerate alternating Seifert intersection form `(V - Vᵀ).det ≠ 0`, and deduces that every such integral square matrix is algebraically concordant to its transpose under standard Lean axioms.

**Main results**

- `PaperLib.KnotTheory.ConcordanceUnknotLegend.isMetabolicSeifertMatrix_fromBlocks_neg_transpose`: metabolicity of `Matrix.fromBlocks V 0 0 (-Vᵀ)` when `(V - Vᵀ).det ≠ 0`.
- `PaperLib.KnotTheory.ConcordanceUnknotLegend.algebraicallyConcordant_transpose`: transpose concordance for any integral square matrix with `(X.2 - X.2ᵀ).det ≠ 0`.

**Sources**: [Levine 1969](https://doi.org/10.1007/bf02564525), *Knot cobordism groups in codimension two*; [Levine 1969](https://doi.org/10.1007/bf01404613), *Invariants of knot cobordism*


