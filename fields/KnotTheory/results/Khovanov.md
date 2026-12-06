# Khovanov

Area `PaperLib.KnotTheory.Khovanov` of DeepMind's PaperLib: 40 modules, 1,061 public theorems, 587 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange` | 26 | Scalar Extension, Flat Base Change, and Field-Characteristic Invariance of Khovanov Cohomology |
| `BoxCenterExtension` | 9 | Disjoint Center Extensions on Cube Boundaries |
| `BoxMap` | 3 | Cube-Boundary Lipschitz Extension for Little K-Box Families |
| `BoxRealization` | 46 | Little-Cubes Spatial Refinements and Box-Realization Spectra |
| `BurnsideCoherence` | 8 | Canonical Sorted Burnside Cube Spans and Cocycle Pentagon |
| `BurnsideCube` | 15 | The Burnside `2`-Category, Burnside Cube Functors, and Canonical Span Composition |
| `BurnsidePathSort` | 47 | Burnside Cube-Path Sorting and `3`-Cube Coherence Extension |
| `BurnsideSpanPentagon` | 2 | Cocycle Pentagon for Canonical Strict-Inclusion Burnside Spans |
| `CircleSplitting` | 92 | Isolated-Circle Tensor Splitting and Saddle Commutation |
| `DisjointCircle` | 57 | Adjoining Disjoint Crossing-Free Circles, Tensor Biproduct Splitting, and Marked Recovery |
| `FrobeniusCubeInterop/KhovanovEulerBridge` | 66 | Khovanov–Lee Frobenius Algebras, Cube Differentials, and Graded Euler–Jones Bridge |
| `KhovanovRozanskyHomfly` | 57 | Khovanov–Rozansky $\mathfrak{sl}_N$ Matrix-Factorization Homology and HOMFLY-PT Categorification |
| `KhovanovSkeinMirrorInterop/KhovanovResolutionConeMirrorDualityBridge` | 33 | Khovanov Resolution Cone, Skein Long Exact Sequence, and Mirror Duality Bridge |
| `LadybugBridge` | 16 | Bridge Between `TauCeti.PDCode` and Computable Ladybug Certificates |
| `LadybugCertBridge` | 6 | Three-Step Path Transport and Certificate Lifting for Planar Ladybug Coherence |
| `LadybugCerts` | 39 | Finite Combinatorial Certificates for Planar Ladybug Coherence |
| `LadybugCoherence` | 22 | Planar Diagram Edge Steps, Two-Face Fibers, and Ladybug Matchings |
| `LadybugHexagon` | 4 | Planar Three-Cube Ladybug Hexagon Coherence |
| `LadybugLifts` | 2 | Enumeration Completeness for `n = 2` Matchings and `n = 3` Ladybug Lifts |
| `LadybugTransport` | 5 | Planar Two-Face Ladybug Dichotomy and Transport |
| `LeeRasmussen` | 52 | Khovanov, Lee, and Bar-Natan Link Cohomology and Rasmussen's Slice-Genus Invariant |
| `LittleBox` | 30 | Little K-Boxes, Operadic Composition, and Cube-Boundary Lipschitz Criteria |
| `MirrorDuality` | 26 | Khovanov Mirror Duality, Universal Coefficient Exact Sequence, and Extreme-Degree Freeness |
| `OrientationTransport` | 62 | Resolution Equivalences, Planar Diagram Symmetries, and Sublink Orientation Shifts |
| `Reduced` | 59 | Reduced Khovanov Cohomology, Direct Jones Categorification, and Shumakovitch Splitting |
| `Reidemeister/AdjoinCircle` | 57 | Adjoining a Circle and Saddle Golden Identities for Khovanov Homology |
| `Reidemeister/GaussianElimination` | 11 | Gaussian Elimination and Mapping Cone Contractions for Cochain Complexes |
| `Reidemeister/Invariance` | 3 | Reidemeister Invariance of Khovanov Homology |
| `Reidemeister/MoveOne` | 8 | Saddle Contractions and Reidemeister I Invariance for Khovanov Homology |
| `Reidemeister/MoveThree` | 0 | Reidemeister III Invariance of the Khovanov Bracket |
| `Reidemeister/MoveTwo` | 0 | Reidemeister II Invariance of the Khovanov Bracket (Arc-Arc Clasp) |
| `Reidemeister/MoveTwoCircle` | 0 | Reidemeister II Invariance of the Khovanov Bracket (Circle-Arc and Two-Circle Clasps) |
| `Reidemeister/R3Algebra` | 27 | Homological Algebra for Reidemeister III Invariance |
| `Reidemeister/R3Cube` | 17 | Cube Splitting and Corner Isomorphisms for Reidemeister III |
| `Reidemeister/R3LoopCorner` | 11 | Loop Corner Combinatorics for Reidemeister III Invariance |
| `Reidemeister/R3Tangle` | 59 | Local Tangle Combinatorics for Reidemeister III Invariance |
| `Reidemeister/TwoCrossingSquare` | 9 | Two-Crossing Squares and 2×2 Clasp Contraction for Khovanov Homology |
| `ReidemeisterOne` | 17 | Invariance of Khovanov Homology Under First Reidemeister Moves |
| `Skein` | 52 | Normalized Oriented Skein Triangles and Long Exact Sequences |
| `SpatialRefinement` | 6 | Existence of Homotopy-Coherent Spatial Refinements and General Non-Degeneracy |

### Scalar Extension, Flat Base Change, and Field-Characteristic Invariance of Khovanov Cohomology

`PaperLib.KnotTheory.Khovanov.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/BaseChange.lean) · 26 public theorems · 13 definitions · 932 lines

Scalar extension along any commutative ring homomorphism $f : R \to S$ commutes naturally with forming the Khovanov cube of resolutions, its signed bracket totalization, and the normalized Khovanov cochain complex across arbitrary universes. When $S$ is flat over $R$, scalar extension is exact and induces an $S$-linear isomorphism $S \otimes_R \mathrm{Kh}^{i, j}(D; R) \cong \mathrm{Kh}^{i, j}(D; S)$ in every bidegree $(i, j) \in \mathbb{Z}^2$. Consequently, Khovanov Betti numbers over a field depend only on its characteristic and equal integral ranks in characteristic zero, while $\chi_q \mathrm{Kh}(D; R) = \chi_q \mathrm{Kh}(D; \mathbb{Z})$ over every Noetherian commutative ring satisfying rank-nullity.

**Main declarations**

- `TauCeti.PDCode.resolutionCubeExtendScalarsIso`, `TauCeti.PDCode.khovanovBracketExtendScalarsIso`, `TauCeti.PDCode.khovanovBracketBaseChangeIso`: universe-polymorphic and same-universe scalar extension isomorphisms for resolution cubes and unnormalized Khovanov brackets, with `id`/`comp` coherence and marked $X$-action naturality.
- `TauCeti.OrientedPDCode.khovanovComplexExtendScalarsIso`, `TauCeti.OrientedPDCode.khovanovComplexBaseChangeIso`, `TauCeti.OrientedPDCode.khovanovComplexXBaseChangeEquiv`: universe-polymorphic and same-universe scalar extension isomorphisms for the normalized Khovanov cochain complex, with state-summand characterization, `id`/`comp` coherence, and marked $X$-action naturality.
- `TauCeti.OrientedPDCode.khovanovHomologyExtendScalarsUliftIso`, `TauCeti.OrientedPDCode.khovanovHomologyExtendScalarsEquiv`, `TauCeti.OrientedPDCode.khovanovHomologyExtendScalarsIso`, `TauCeti.OrientedPDCode.khovanovHomologyBaseChangeEquiv`: categorical and `S`-linear flat base change for Khovanov cohomology.
- `TauCeti.OrientedPDCode.finrank_khovanovHomology_eq_of_fieldHom`, `TauCeti.OrientedPDCode.finrank_khovanovHomology_charZero`, `TauCeti.OrientedPDCode.finrank_khovanovHomology_rat_eq_int`, `TauCeti.OrientedPDCode.finrank_khovanovHomology_charZero_eq_int`, `TauCeti.OrientedPDCode.finrank_khovanovHomology_charP`, `TauCeti.OrientedPDCode.khovanovEulerChar_eq_int`: field-characteristic invariance of Khovanov Betti numbers and integral universality of $\chi_q \mathrm{Kh}$.

**Literature-linked results**

- *theorem, exact match* — Base-change naturality of Khovanov homology across commutative rings, characteristic-0/char-p rank invariance, and invariance of the graded Euler characteristic. (9 declarations; Khovanov 2000; Khovanov 2006; Weibel 1994)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Khovanov 2006](https://doi.org/10.4064/fm190-0-6), *Link homology and Frobenius extensions*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Disjoint Center Extensions on Cube Boundaries

`PaperLib.KnotTheory.Khovanov.BoxCenterExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/BoxCenterExtension.lean) · 9 public theorems · 3 definitions · 514 lines

This module constructs Lipschitz, fiberwise-disjoint extensions of center point families from the cube boundary `∂([0, 1]^r)` to the closed cube `[0, 1]^r` inside `[δ, 1 - δ]^K` whenever `1 ≤ r < K`, via radial cone extensions and a Baire category avoidance argument, working under standard Lean axioms.

**Main definitions**

- `PaperLib.KhovanovHomotopy.cubeToBall`, `PaperLib.KhovanovHomotopy.ballToCube`: inverse affine rescaling maps between the unit cube `[0, 1]^r` and the unit `ℓ^∞`-ball `[-1, 1]^r`.

**Main results**

- `PaperLib.KhovanovHomotopy.ballToCube_cubeToBall`, `PaperLib.KhovanovHomotopy.cubeToBall_ballToCube`, `PaperLib.KhovanovHomotopy.lipschitzWith_cubeToBall`, `PaperLib.KhovanovHomotopy.lipschitzWith_ballToCube`: mutual inverse identities and global bi-Lipschitz bounds (`2` and `2⁻¹`) for `cubeToBall` and `ballToCube`.
- `PaperLib.KhovanovHomotopy.cubeToBall_mem_closedBall_iff`, `PaperLib.KhovanovHomotopy.cubeToBall_mem_sphere_iff`: identifications of `PaperLib.KhovanovHomotopy.unitCubeSet r` and `PaperLib.KhovanovHomotopy.cubeBoundarySet r` (`1 ≤ r`) with the closed unit `ℓ^∞`-ball and unit `ℓ^∞`-sphere.
- `PaperLib.KhovanovHomotopy.exists_center_extension`: Lipschitz, `src`-fiberwise disjoint extension of center families from `PaperLib.KhovanovHomotopy.cubeBoundarySet r` to `PaperLib.KhovanovHomotopy.unitCubeSet r` inside `[δ, 1 - δ]^K` whenever `1 ≤ r < K`.

**Literature-linked results**

- *theorem, narrower than source* — Lipschitz fiberwise-disjoint center extension from cubeBoundarySet r to unitCubeSet r in [delta, 1 - delta]^K when 1 &lt;= r &lt; K. (1 declaration; Lawson, Lipshitz & Sarkar 2020)

**Sources**: [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*; [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*


### Cube-Boundary Lipschitz Extension for Little K-Box Families

`PaperLib.KnotTheory.Khovanov.BoxMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/BoxMap.lean) · 3 public theorems · 1 definitions · 579 lines

This module establishes Lipschitz bounds for operadic composition of little `K`-box families and proves `PaperLib.KhovanovHomotopy.exists_lipschitz_boxFamily_extension`, extending any `src`-fiberwise disjoint, Lipschitz family of little `K`-boxes on the cube boundary `∂([0, 1]^r)` to the full cube `[0, 1]^r` whenever `1 ≤ r < K`, together with a sharpness counterexample at `r = 1, K = 1`, working under standard Lean axioms.

**Main definitions**

- None; this module builds on `PaperLib.KhovanovHomotopy.LittleBox`, `PaperLib.KhovanovHomotopy.unitCubeSet`, and `PaperLib.KhovanovHomotopy.cubeBoundarySet`.

**Main results**

- `PaperLib.KhovanovHomotopy.lipschitzOnWith_littleBox_compose`: Lipschitz bound `3 * L₁ + L₂` for the lower and upper endpoint maps of a pointwise operadic composite of two Lipschitz families of little `K`-boxes.
- `PaperLib.KhovanovHomotopy.exists_lipschitz_boxFamily_extension`: Lipschitz, `src`-fiberwise disjoint extension of little `K`-box families from `∂([0, 1]^r)` to `[0, 1]^r` when `1 ≤ r < K`.
- `PaperLib.KhovanovHomotopy.lipschitz_boxFamily_extension_sharpness_one`: counterexample showing failure of Lipschitz disjoint extension at `r = 1, K = 1`.

**Literature-linked results**

- *theorem, exact match* — Operadic composition Lipschitz bound, cube-boundary Lipschitz disjoint extension of little K-box families (1 &lt;= r &lt; K), and sharpness counterexample at r = K = 1. (3 declarations; Lawson, Lipshitz & Sarkar 2020)

**Sources**: [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*; [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*


### Little-Cubes Spatial Refinements and Box-Realization Spectra

`PaperLib.KnotTheory.Khovanov.BoxRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/BoxRealization.lean) · 46 public theorems · 52 definitions · 1,488 lines

This module builds the Lawson–Lipshitz–Sarkar little-cubes box-map realization and Vogt homotopy colimit sequential spectrum `PaperLib.KhovanovHomotopy.boxRealizationSpectrum` on top of `PaperLib.KnotTheory.Khovanov.BurnsideCube`.

**Main definitions**

- `PaperLib.KhovanovHomotopy.SubBox`, `PaperLib.KhovanovHomotopy.BoxMap`, `PaperLib.KhovanovHomotopy.BoxMap.ofPos`: closed nondegenerate sub-boxes with affine rescaling, composition, and suspension, together with pairwise interior-disjoint box maps refining correspondence spans and an unconditional construction for `k ≥ 1`.
- `PaperLib.KhovanovHomotopy.StrictChain`, `PaperLib.KhovanovHomotopy.SpatialRefinement`, `PaperLib.KhovanovHomotopy.SpatialRefinement.suspend`: strictly descending cube chains and Vogt-coherent continuous families of box maps matched along `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.compSpanIso`.
- `PaperLib.KhovanovHomotopy.ConeChain`, `PaperLib.KhovanovHomotopy.HocolimRel`, `PaperLib.KhovanovHomotopy.hocolimSpace`, `PaperLib.KhovanovHomotopy.hocolimAdjointMap`, `PaperLib.KhovanovHomotopy.hocolimSpectrum`, `PaperLib.KhovanovHomotopy.boxRealizationSpectrum`: the Vogt homotopy colimit pointed space and sequential box-realization spectrum.
- `PaperLib.KhovanovHomotopy.oneEdgeTwoStateFunctor`, `PaperLib.KhovanovHomotopy.zeroCubeSingleStateFunctor`: explicit `1`-edge and `0`-cube Burnside cube functors used for non-degeneracy witnesses.

**Main results**

- `PaperLib.KhovanovHomotopy.nonempty_spatialRefinement_of_le_one`: unconditional existence of a `k`-dimensional spatial refinement for cube dimension `n ≤ 1` and `k ≥ 1`.
- `PaperLib.KhovanovHomotopy.hocolimSpace_zeroCell_ne_basepoint`, `PaperLib.KhovanovHomotopy.hocolimSpace_oneCell_ne_basepoint`, `PaperLib.KhovanovHomotopy.hocolimSpace_oneCell_ne_of_ne`, `PaperLib.KhovanovHomotopy.hocolimSpace_zeroCell_ne_oneCell`: polynomial cell-separating invariants showing unconditionally under standard Lean axioms that `PaperLib.KhovanovHomotopy.hocolimSpace` never collapses incident `0`-cells or `1`-cells.
- `PaperLib.KhovanovHomotopy.boxRealizationSpectrum_oneEdgeTwoState_nondegenerate`, `PaperLib.KhovanovHomotopy.boxRealizationSpectrum_zeroCubeSingleState_nondegenerate`: unconditional non-degeneracy of `PaperLib.KhovanovHomotopy.boxRealizationSpectrum` on `1`-edge and `0`-cube Burnside cube functors.

**Literature-linked results**

- *theorem, exact match* — Sub-box embeddings, box maps, cube chains, and spatial refinements used in the Lipshitz-Sarkar CW realization. (4 declarations; Lipshitz & Sarkar 2014; Lawson, Lipshitz & Sarkar 2020)
- *theorem, narrower than source* — Concrete 0-cube and 1-cube coherence and nondegenerate box-realization spectrum witnesses. (3 declarations; Lipshitz & Sarkar 2014; Lawson, Lipshitz & Sarkar 2020)

**Sources**: [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*; [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*; Hatcher 2002, *Algebraic topology*


### Canonical Sorted Burnside Cube Spans and Cocycle Pentagon

`PaperLib.KnotTheory.Khovanov.BurnsideCoherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/BurnsideCoherence.lean) · 8 public theorems · 13 definitions · 577 lines

This module builds canonical right-associated path-concatenation `2`-isomorphisms `pathAppendIso`, canonical sorted cube spans `cubeSpan`, and functorial composition `2`-isomorphisms `cubeCompIso` for Burnside cube functors `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor` in `PaperLib.KhovanovHomotopy.BurnsideTwoCat`, and proves the Mac Lane cocycle pentagon `cubeCompIso_assoc` under `BurnsideCubeFunctor.IsThreeCubeCoherent`, working under standard Lean axioms.

**Main definitions**

- `PaperLib.KhovanovHomotopy.pathAppendIso`: canonical `2`-isomorphism identifying fiber-product composition of path spans with list concatenation.
- `PaperLib.KhovanovHomotopy.cubeSpan`: canonical sorted correspondence span along `S ⊆ T`.
- `PaperLib.KhovanovHomotopy.cubeCompIso`: canonical composition `2`-isomorphism `cubeSpan F hMT ≫ cubeSpan F hSM ≅ cubeSpan F (hSM.trans hMT)`.
- `PaperLib.KhovanovHomotopy.cubeSpanCovByIso`: canonical `2`-isomorphism comparing `cubeSpan` with `F.edgeSpan` on covering edges.

**Main results**

- `PaperLib.KhovanovHomotopy.cubeCompIso_assoc`: cocycle pentagon for `cubeCompIso` under `3`-cube coherence.
- `PaperLib.KhovanovHomotopy.SwapReachable.cubeCompIso_comp`: swap-reachability of `cubeCompIso` after undoing path concatenation.
- `PaperLib.KhovanovHomotopy.pathAppendIso_inv_congr_left`, `PaperLib.KhovanovHomotopy.pathAppendIso_inv_singleton_rho`, `PaperLib.KhovanovHomotopy.pathAppendIso_inv_cons_conj`: inverse concatenation identities for strict-inclusion span comparison.

**Literature-linked results**

- *theorem, exact match* — Mac Lane cocycle pentagon for canonical sorted Burnside cube spans under 3-cube coherence. (1 declaration; Lawson, Lipshitz & Sarkar 2020)

**Sources**: [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*; [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*


### The Burnside `2`-Category, Burnside Cube Functors, and Canonical Span Composition

`PaperLib.KnotTheory.Khovanov.BurnsideCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/BurnsideCube.lean) · 15 public theorems · 17 definitions · 778 lines

This module develops the Burnside `(2, 1)`-category of finite sets and finite correspondence spans, Boolean cube Burnside functors with `3`-cube hexagon coherence, contravariant free-module cochain linearization, and canonical bubble-sorted span composition isomorphisms along strict inclusions in the Boolean cube, working under standard Lean axioms.

**Main definitions**

- `PaperLib.KhovanovHomotopy.BurnsideTwoCat`: objects of the Burnside `(2, 1)`-category.
- `PaperLib.KhovanovHomotopy.BurnsideSpan`, `PaperLib.KhovanovHomotopy.BurnsideSpanHom`: finite correspondence spans (`1`-morphisms) and leg-commuting apex maps (`2`-morphisms).
- `PaperLib.KhovanovHomotopy.burnsideSpanIsoOfEquiv`, `PaperLib.KhovanovHomotopy.burnsideSpanEquivOfIso`: equivalence between span `2`-isomorphisms and leg-preserving apex bijections.
- `PaperLib.KhovanovHomotopy.BurnsideSpan.cochainMap`: contravariant `ℤ`-linear cochain transpose of a finite correspondence span.
- `PaperLib.KhovanovHomotopy.CubePoset`, `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor`: opposite Boolean cube poset and unitary Burnside cube functors.
- `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.IsThreeCubeCoherent`: `3`-dimensional cube hexagon coherence predicate.
- `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.cochainCube`, `PaperLib.KhovanovHomotopy.cellularCochains`: linearized cochain cube and shifted signed cellular cochain complex.
- `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.spanOfStrict`, `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.consSpanIso`, `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.compSpanIso`: canonical composite spans along strict inclusions and bubble-sort `2`-isomorphisms.

**Main results**

- `PaperLib.KhovanovHomotopy.BurnsideSpan.cochainMap_eq_of_iso`, `PaperLib.KhovanovHomotopy.BurnsideSpan.cochainMap_id`, `PaperLib.KhovanovHomotopy.BurnsideSpan.cochainMap_comp`: `2`-isomorphism invariance and contravariant functoriality of span cochain linearization.
- `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.isThreeCubeCoherent_of_lt_three`: automatic `3`-cube hexagon coherence for `n < 3`.
- `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.spanOfStrict_covBy`, `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.spanOfStrict_eq_cons_of_min'`, `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.consSpanIso_of_eq_min'`, `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.consSpanIso_of_card_two`, `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.consSpanIso_of_card_ge_three`, `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.compSpanIso_of_card_one`, `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.compSpanIso_of_card_ge_two`: agreement of canonical composite spans with covering edges and recursive unfolding equations.

**Literature-linked results**

- *theorem, exact match* — Defines the Burnside 2-category of finite sets and correspondences together with the induced linear cochain map. (3 declarations; Lawson, Lipshitz & Sarkar 2020; Lipshitz & Sarkar 2014)
- *theorem, exact match* — Bicategory axioms on Burnside spans and associativity coherence 2-isomorphisms for Burnside cube functors. (3 declarations; Lawson, Lipshitz & Sarkar 2020)

**Sources**: [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*; [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*; [Vogt 1973](https://doi.org/10.1007/bf01219090), *Homotopy limits and colimits*


### Burnside Cube-Path Sorting and `3`-Cube Coherence Extension

`PaperLib.KnotTheory.Khovanov.BurnsidePathSort` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/BurnsidePathSort.lean) · 47 public theorems · 25 definitions · 1,192 lines

This module develops path-ordered composite spans in the Burnside `(2, 1)`-category `PaperLib.KhovanovHomotopy.BurnsideTwoCat` along descending edge paths in the Boolean cube `CubePoset n`, adjacent-swap `2`-isomorphisms built from `BurnsideCubeFunctor.faceIso`, and Newman's-lemma bubble-sort coherence proving uniqueness of swap-generated `2`-isomorphisms under `BurnsideCubeFunctor.IsThreeCubeCoherent`, working under standard Lean axioms.

**Main definitions**

- `PaperLib.KhovanovHomotopy.invCount`, `PaperLib.KhovanovHomotopy.swapAdj`: inversion count and adjacent entry swap on lists of cube coordinates.
- `PaperLib.KhovanovHomotopy.transportSpan`, `PaperLib.KhovanovHomotopy.transportSpanIso`: vertex-equality transport of `1`-morphisms and `2`-isomorphisms in `BurnsideTwoCat`.
- `PaperLib.KhovanovHomotopy.pathSpan`, `PaperLib.KhovanovHomotopy.CubePathCond`, `PaperLib.KhovanovHomotopy.pathSpanAt`: path-ordered composite spans and path validity predicates.
- `PaperLib.KhovanovHomotopy.twoStepFaceIso`, `PaperLib.KhovanovHomotopy.swapAdjSpanIso`, `PaperLib.KhovanovHomotopy.swapAdjIso`: adjacent-swap `2`-isomorphisms on path spans.
- `PaperLib.KhovanovHomotopy.pathSpanAtSortIso`, `PaperLib.KhovanovHomotopy.pathSpanSortIso`, `PaperLib.KhovanovHomotopy.pathSpanIso`: canonical bubble-sort and path-comparison `2`-isomorphisms.
- `PaperLib.KhovanovHomotopy.SwapReachable`: inductive predicate characterizing swap-generated `2`-morphisms between `pathSpanAt` spans.

**Main results**

- `PaperLib.KhovanovHomotopy.invCount_eq_zero_iff`, `PaperLib.KhovanovHomotopy.eq_sort_of_invCount_zero`: zero-inversion characterization of sorted coordinate lists.
- `PaperLib.KhovanovHomotopy.SwapReachable.eq_of_isThreeCubeCoherent`: uniqueness of swap-generated `2`-isomorphisms under `3`-cube hexagon coherence.
- `PaperLib.KhovanovHomotopy.pathSpanSortIso_swapAdj`, `PaperLib.KhovanovHomotopy.pathSpanIso_self`, `PaperLib.KhovanovHomotopy.pathSpanIso_symm`, `PaperLib.KhovanovHomotopy.pathSpanIso_trans`, `PaperLib.KhovanovHomotopy.pathSpanIso_swapAdj`: adjacent-swap invariance and groupoid laws under `3`-cube coherence.

**Literature-linked results**

- *theorem, exact match* — Uniqueness of swap-generated 2-isomorphisms and adjacent-swap compatibility of canonical path-comparison 2-isomorphisms under 3-cube coherence. (2 declarations; Lawson, Lipshitz & Sarkar 2020)

**Sources**: [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*; [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*


### Cocycle Pentagon for Canonical Strict-Inclusion Burnside Spans

`PaperLib.KnotTheory.Khovanov.BurnsideSpanPentagon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/BurnsideSpanPentagon.lean) · 2 public theorems · 7 definitions · 505 lines

This module proves the cocycle pentagon `BurnsideCubeFunctor.compSpanIso_assoc` for the canonical bubble-sorted span composition `2`-isomorphisms `BurnsideCubeFunctor.compSpanIso` on strict inclusions `S ⊂ M ⊂ L ⊂ T` in `{0, 1}^n` under `3`-cube hexagon coherence, working under standard Lean axioms.

**Main definitions**

- `PaperLib.KhovanovHomotopy.constBoolCubeFunctor`: constant `Bool`-valued Burnside cube functor on `CubePoset n` for non-vacuity and coherence witnesses.

**Main results**

- `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.compSpanIso_assoc`: cocycle pentagon for `BurnsideCubeFunctor.compSpanIso` under `F.IsThreeCubeCoherent`.

**Literature-linked results**

- *theorem, exact match* — Mac Lane cocycle pentagon for BurnsideCubeFunctor.compSpanIso along any strict 3-step chain S &lt; M &lt; L &lt; T. (1 declaration; Lawson, Lipshitz & Sarkar 2020)

**Sources**: [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*; [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*


### Isolated-Circle Tensor Splitting and Saddle Commutation

`PaperLib.KnotTheory.Khovanov.CircleSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/CircleSplitting.lean) · 92 public theorems · 16 definitions · 1,004 lines

This module formalizes the resolved-circle bijection, combinatorial marks, `R`-linear isolated-circle label inclusions (`1` of quantum degree `+1`, `X` of quantum degree `-1`) and dual coordinate projections, Frobenius pairing adjunctions, kink merge/split identities, quantum homogeneity, and saddle edge commutation under adjoining a disjoint crossing-free circle.

**Main declarations**

- `TauCeti.PDCode.adjoinCircleLastIndex`, `TauCeti.PDCode.adjoinCircleCastIndex`, `TauCeti.PDCode.adjoinCircleResolvedCircleEquiv`, `TauCeti.PDCode.adjoinCircleMark`, `TauCeti.OrientedPDCode.adjoinCircleMark`: resolved-circle bijection and combinatorial mark on the newly adjoined crossing-free circle.
- `TauCeti.Khovanov.sumUnitInlOne`, `TauCeti.Khovanov.sumUnitInrX`, `TauCeti.Khovanov.sumUnitFstOne`, `TauCeti.Khovanov.sumUnitSndX`, `TauCeti.Khovanov.sumUnitTensorEquivProd`: `R`-linear isolated-circle label inclusions, dual coordinate projections, and direct-sum splitting along an equivalence `τ ≃ σ ⊕ Unit`.
- `TauCeti.PDCode.adjoinCircleInlOne`, `TauCeti.PDCode.adjoinCircleInrX`, `TauCeti.PDCode.adjoinCircleFstOne`, `TauCeti.PDCode.adjoinCircleSndX`, `TauCeti.PDCode.adjoinCircleTensorEquivProd`: specializations to `adjoinCircle.ResolvedCircle`, together with kink merge/split identities (`TauCeti.PDCode.fiberwiseMul_adjoinCircleInlOne`, `TauCeti.PDCode.fiberwiseMul_adjoinCircleInrX`, `TauCeti.PDCode.adjoinCircleSndX_fiberwiseSplit`, `TauCeti.PDCode.adjoinCircleFstOne_fiberwiseSplit`), quantum homogeneity, and commutation with `resolutionMergeMap`, `resolutionSplitMap`, and `resolutionEdgeMap`.
- `TauCeti.Khovanov.instNontrivialCircleTensor`, `TauCeti.PDCode.exists_adjoinCircle_isPlanar_and_not_isPlanar`: `[Nontrivial]` carrier instance and planar/nonplanar diagram witnesses.

**Literature-linked results**

- *theorem, exact match* — Tensor-factor splitting under adjoining an uncrossed circle and compatibility with Khovanov merge/split saddle edge differentials. (5 declarations; Khovanov 2000; Khovanov 2003; Bar-Natan 2002)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Khovanov 2003](https://doi.org/10.1080/10586458.2003.10504505), *Patterns in Knot Cohomology, I*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*


### Adjoining Disjoint Crossing-Free Circles, Tensor Biproduct Splitting, and Marked Recovery

`PaperLib.KnotTheory.Khovanov.DisjointCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/DisjointCircle.lean) · 57 public theorems · 23 definitions · 1,081 lines

Adjoining an oriented crossing-free circle `U_o` to a planar diagram `D` appends an isolated resolved circle `c_*` at every smoothing vertex `S` without changing crossings, arcs, signs, or writhe. Partitioning enhanced-state labellings by `1` (degree `+1`) vs `X` (degree `-1`) on `c_*` splits the resolution cube, unnormalized Khovanov bracket, normalized Khovanov complex, and Khovanov cohomology canonically as a binary biproduct of `j - 1` and `j + 1` quantum shifts of `D`. Placing the diagram mark on `c_*` recovers the unreduced complex and cohomology of `D` canonically from the reduced theory of `(D.adjoinCircle o, D.adjoinCircleMark o)`. Finally, enhanced state sums and graded Khovanov Euler characteristics factor multiplicatively across arbitrary disjoint unions.

**Main declarations**

- `TauCeti.PDCode.resolutionCubeAdjoinCircleInlOne`, `resolutionCubeAdjoinCircleInrX`, `resolutionCubeAdjoinCircleFstOne`, `resolutionCubeAdjoinCircleSndX`, `resolutionCubeAdjoinCircleBiprodIso`: resolution-cube biproduct splitting.
- `TauCeti.PDCode.khovanovBracketAdjoinCircleInlOne`, `khovanovBracketAdjoinCircleInrX`, `khovanovBracketAdjoinCircleFstOne`, `khovanovBracketAdjoinCircleSndX`, `khovanovBracketAdjoinCircleBiprodIso`: unnormalized Khovanov bracket biproduct splitting.
- `TauCeti.OrientedPDCode.isPlanar_adjoinCircle`, `khovanovComplexAdjoinCircleInlOne`, `khovanovComplexAdjoinCircleInrX`, `khovanovComplexAdjoinCircleFstOne`, `khovanovComplexAdjoinCircleSndX`, `khovanovComplexAdjoinCircleBiprodIso`, `khovanovHomologyAdjoinCircleBiprodIso`, `finrank_khovanovHomology_adjoinCircle`: normalized complex/cohomology biproduct splitting and rank additivity.
- `TauCeti.OrientedPDCode.khovanovComplexAdjoinCircleInlOne_comp_markX`, `khovanovComplexAdjoinCircleInrX_comp_markX`, `khovanovComplexMarkX_adjoinCircleMark_eq`, `reducedKhovanovComplexAdjoinCircleIso`, `reducedKhovanovHomologyAdjoinCircleIso`: marked recovery of unreduced Khovanov complex and cohomology from the reduced theory.
- `TauCeti.OrientedPDCode.khovanovEulerChar_adjoinCircle`, `enhancedStateSum_disjointUnion`, `isPlanar_disjointUnion`, `khovanovEulerChar_disjointUnion`: Euler characteristic loop factor and disjoint-union multiplicativity.
- `TauCeti.OrientedPDCode.nontrivial_khovanovHomology_twoComponentUnlink_int`: active `[Nontrivial]` witness on the two-component unlink over `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Biproduct splitting Kh(D union O) = Kh(D){-1} (+) Kh(D){+1} and disjoint-circle tensor/Euler formulas. (7 declarations; Khovanov 2000; Khovanov 2003; Bar-Natan 2005)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Khovanov 2003](https://doi.org/10.1080/10586458.2003.10504505), *Patterns in Knot Cohomology, I*; [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*


### Khovanov–Lee Frobenius Algebras, Cube Differentials, and Graded Euler–Jones Bridge

`PaperLib.KnotTheory.Khovanov.FrobeniusCubeInterop.KhovanovEulerBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/FrobeniusCubeInterop/KhovanovEulerBridge.lean) · 66 public theorems · 3 definitions · 1,397 lines

This module unifies the four structural pillars of Khovanov homology over planar oriented PD-codes:

1. **Frobenius handle operators and Bar-Natan / Lee / dual-number bridge**: `barNatanHandleOp` on `QuadraticAlgebra R a b` and `khovanovHandleOp` on `R[ε]`, their explicit evaluations on generators and Lee eigenclasses, the handle-square law `H_{a,b}^2 = (b^2 + 4a) · id`, the Frobenius equivalence `QuadraticAlgebra R 0 0 ≃ₗc[R] R[ε]` intertwining `barNatanHandleOp R 0 0` with `khovanovHandleOp R`, compatibility with scalar base change (`baseChangeCoalgEquiv`), Frobenius duality and conjugation identities, characteristic-`2` split-complex equivalences, and the Lee (`a = 1, b = 0`) vs. Khovanov (`a = 0, b = 0`) handle-square and algebra-isomorphism dichotomy across `ℚ`, `ℤ`, and `ZMod 2`.
2. **Quantum grading homogeneity**: Exact `TauCeti.LinearMap.IsHomogeneous` degrees for multiplication (`-1`), comultiplication (`-1`), unit (`1`), counit (`1`), and handle operator (`-2`) on `R[ε]`, generator tables for `quantumMul`, `quantumComul`, `quantumUnit`, and `quantumCounit`, degree-`-1` homogeneity of cube saddle edge maps `resolutionEdgeMap` with vertex quantum shift `(j - #S)`, degree-`0` disjoint-union tensor splitting `disjointUnionCircleTensorEquiv`, and dual-number graded structures with Koszul twists.
3. **Cube-face commutativity, Koszul signs, and `d² = 0`**: Differential square-zero on `khovanovComplex`, `khovanovBracket`, `reducedKhovanovComplex`, the total complex `GradedObject.total`, and Shumakovitch's characteristic-`2` operator `khovanovComplexNu`, together with cube-face saddle commutativity, the Koszul-signed vertex expansion, and skein rank subadditivity across crossing resolutions.
4. **Unnormalized Jones polynomial and graded Euler bridge**: The direct Kauffman/Jones definition `unnormalizedJones`, its unconditional identification with `enhancedStateSum` and `khovanovEulerChar` over any Noetherian commutative ring satisfying `HasRankNullity`, exact computations on `empty`, `unknot`, `rightHandedTrefoilPDCode`, `rightHandedTrefoilPDCode.mirror`, `hopfLinkCode`, and `hopfLinkCode.mirror`, structural laws (`adjoinCircle`, `disjointUnion`, `mirror`, `reverse`, `ReidemeisterEquiv`, universal `-1` evaluation `(-2)^c`), field-characteristic invariance, mirror Betti duality, finite quantum support, the `reducedKhovanovEulerChar` bridge, and non-degenerate witnesses under standard Lean axioms.

**Main declarations**

- `KnotTheory.DiagramKhovanovInterop.barNatanHandleOp`, `KnotTheory.DiagramKhovanovInterop.khovanovHandleOp`, `KnotTheory.DiagramKhovanovInterop.khovanovFrobenius_to_barNatanLee`
- `KnotTheory.DiagramKhovanovInterop.khovanovFrobenius_mult_comult_degree`, `KnotTheory.DiagramKhovanovInterop.disjointUnionCircleTensorEquiv_quantum_degree_zero`
- `KnotTheory.DiagramKhovanovInterop.cubeSmoothing_differential_sq_zero`, `KnotTheory.DiagramKhovanovInterop.khovanovComplex_ι_d_comp_d`, `KnotTheory.DiagramKhovanovInterop.khovanovTotalComplex_differential_sq_zero`, `KnotTheory.DiagramKhovanovInterop.khovanovHomology_skein_rank_bound`
- `KnotTheory.DiagramKhovanovInterop.unnormalizedJones`, `KnotTheory.DiagramKhovanovInterop.unnormalizedJones_eval_neg_one`, `KnotTheory.DiagramKhovanovInterop.khovanovGradedEuler_eq_unnormalizedJones`

**Literature-linked results**

- *theorem, exact match* — Handle operator on universal quadratic Frobenius algebras (a, b), identity H^2 = (b^2 + 4a) id, and Lee (a=1, b=0) vs Khovanov (a=0, b=0) dichotomy. (6 declarations; Khovanov 2006; Bar-Natan 2005; Lee 2005)
- *theorem, exact match* — Square-zero cube differentials, direct Kauffman/Jones definition unnormalizedJones, graded Euler categorification formula, and characteristic-0 Betti invariance. (7 declarations; Khovanov 2000; Bar-Natan 2002; Khovanov 2003)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*; [Khovanov 2006](https://doi.org/10.4064/fm190-0-6), *Link homology and Frobenius extensions*; [Lee 2005](https://doi.org/10.1016/j.aim.2004.10.015), *An endomorphism of the Khovanov invariant*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Khovanov 2003](https://doi.org/10.1080/10586458.2003.10504505), *Patterns in Knot Cohomology, I*


### Khovanov–Rozansky $\mathfrak{sl}_N$ Matrix-Factorization Homology and HOMFLY-PT Categorification

`PaperLib.KnotTheory.Khovanov.KhovanovRozanskyHomfly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/KhovanovRozanskyHomfly.lean) · 57 public theorems · 22 definitions · 1,082 lines

This module develops the algebraic and combinatorial foundations of Khovanov–Rozansky $\mathfrak{sl}_N$ matrix-factorization link cohomology, Murakami–Ohtsuki–Yamada (MOY) quantum combinatorics, triply-graded HOMFLY-PT specialization, and the Bennequin / Gornik–Lobb–Wu positive-braid $s_N$-formulas under standard Lean axioms:

1. **Symmetric MOY $\mathfrak{sl}_N$ quantum combinatorics and Euler's face theorem**: `PaperLib.KnotTheory.Khovanov.moyQuantumInt`, `PaperLib.KnotTheory.Khovanov.moyQuantumFact`, and `PaperLib.KnotTheory.Khovanov.moyQuantumBinom` in `ℤ[T;T⁻¹]`, proving Laurent inversion symmetry, coefficient nonnegativity in `ℕ[q, q⁻¹]`, classical specialization at `q = 1`, the MOY bigon–digon quantum-binomial compatibility identity `PaperLib.KnotTheory.Khovanov.moyQuantumBinom_bigon_digon`, and Euler's combinatorial face-degree theorem `PaperLib.KnotTheory.Khovanov.exists_digon_or_square_of_planar_bipartite_trivalent` guaranteeing a digon or square face in every nonempty planar bipartite trivalent graph (together with a genus-one sharpness counterexample).
2. **Khovanov–Rozansky $\mathfrak{sl}_N$ circle Jacobi algebras, Gornik deformations, and Koszul arc matrix factorizations**: `PaperLib.KnotTheory.Khovanov.KhrCircleAlgebra R N` (`R[X] / (X^N)`) and `PaperLib.KnotTheory.Khovanov.GornikCircleAlgebra R N β` (`R[X] / (X^N - β^N)`), establishing exact vector-space dimension `N`, quantum graded unknot Poincaré polynomial `[N]_q`, explicit `N = 2` algebra equivalences with Khovanov and Lee `QuadraticAlgebra` Frobenius rings, generic separability of Gornik's deformed polynomial, and the rank-one Koszul arc matrix factorization `PaperLib.KnotTheory.Khovanov.khrArcFactorization` in `TauCeti.MatrixFactorization` together with its exact homotopy annihilator ideal `PaperLib.KnotTheory.Khovanov.homotopyAnnihilator_khrArcFactorization`.
3. **HOMFLY-PT $\mathfrak{sl}_N$ link polynomial specialization, triply-graded specialization, and positive-braid Bennequin / Gornik–Lobb–Wu $s_N$-formulas**: `PaperLib.KnotTheory.Khovanov.slNLinkPolynomial` and `PaperLib.KnotTheory.Khovanov.quotientSlNLinkPolynomial` on `TauCeti.MarkovBraid` and `PaperLib.MarkovQuotient`, recovering `[N]_q` on the unknot and specializing `ringHomfly` at `a = q^N, z = q - q⁻¹` on both braids and Markov equivalence classes; triply-graded HOMFLY-PT Euler specialization along `a ↦ q^N`; and braid-based Bennequin / Gornik–Lobb–Wu formulas `PaperLib.KnotTheory.Khovanov.positiveBraidSnFormula` and `PaperLib.KnotTheory.Khovanov.positiveBraidSTildeFormula` evaluated on positive braid words, two-strand torus braids, and the positive trefoil `twoStrand 3`.

**Main definitions**

- `PaperLib.KnotTheory.Khovanov.laurentTUnit`, `PaperLib.KnotTheory.Khovanov.moyQuantumInt`, `PaperLib.KnotTheory.Khovanov.moyQuantumFact`, `PaperLib.KnotTheory.Khovanov.moyQuantumBinom`.
- `PaperLib.KnotTheory.Khovanov.KhrCircleAlgebra`, `PaperLib.KnotTheory.Khovanov.khrCircleQDeg`, `PaperLib.KnotTheory.Khovanov.khrUnknotPoincare`, `PaperLib.KnotTheory.Khovanov.GornikCircleAlgebra`, `PaperLib.KnotTheory.Khovanov.gornikCircleAlgebraZeroAlgEquiv`, `PaperLib.KnotTheory.Khovanov.khrCircleAlgebraTwoAlgEquiv`, `PaperLib.KnotTheory.Khovanov.gornikCircleAlgebraTwoAlgEquiv`, `PaperLib.KnotTheory.Khovanov.khrDividedDiff`, `PaperLib.KnotTheory.Khovanov.khrArcPotential`, `PaperLib.KnotTheory.Khovanov.khrArcFactorization`.
- `PaperLib.KnotTheory.Khovanov.slNLinkPolynomial`, `PaperLib.KnotTheory.Khovanov.quotientSlNLinkPolynomial`, `PaperLib.KnotTheory.Khovanov.bigradedEulerChar`, `PaperLib.KnotTheory.Khovanov.triplyGradedHomflyPoincare`, `PaperLib.KnotTheory.Khovanov.specializeHomflySlN`, `PaperLib.KnotTheory.Khovanov.positiveBraidSnFormula`, `PaperLib.KnotTheory.Khovanov.positiveBraidSTildeFormula`.

**Main results**

- `PaperLib.KnotTheory.Khovanov.mul_moyQuantumInt`, `PaperLib.KnotTheory.Khovanov.invert_moyQuantumInt`, `PaperLib.KnotTheory.Khovanov.coeff_moyQuantumInt_nonneg`, `PaperLib.KnotTheory.Khovanov.eval_one_moyQuantumInt`, `PaperLib.KnotTheory.Khovanov.moyQuantumInt_eq_sum_jimboWeight`, `PaperLib.KnotTheory.Khovanov.moyQuantumBinom_mul_fact`, `PaperLib.KnotTheory.Khovanov.moyQuantumBinom_sub`, `PaperLib.KnotTheory.Khovanov.moyQuantumBinom_bigon_digon`, `PaperLib.KnotTheory.Khovanov.invert_moyQuantumBinom`, `PaperLib.KnotTheory.Khovanov.coeff_moyQuantumBinom_nonneg`, `PaperLib.KnotTheory.Khovanov.eval_one_moyQuantumBinom`, `PaperLib.KnotTheory.Khovanov.exists_digon_or_square_of_planar_bipartite_trivalent`, `PaperLib.KnotTheory.Khovanov.toroidal_bipartite_trivalent_sharpness`.
- `PaperLib.KnotTheory.Khovanov.finrank_khrCircleAlgebra`, `PaperLib.KnotTheory.Khovanov.finrank_gornikCircleAlgebra`, `PaperLib.KnotTheory.Khovanov.khrUnknotPoincare_eq_moyQuantumInt`, `PaperLib.KnotTheory.Khovanov.separable_gornikPolynomial`, `PaperLib.KnotTheory.Khovanov.mul_khrDividedDiff`, `PaperLib.KnotTheory.Khovanov.aeval_close_khrDividedDiff`, `PaperLib.KnotTheory.Khovanov.homotopyAnnihilator_khrArcFactorization`.
- `PaperLib.KnotTheory.Khovanov.slNLinkPolynomial_eq_of_markovEquiv`, `PaperLib.KnotTheory.Khovanov.slNLinkPolynomial_unknot`, `PaperLib.KnotTheory.Khovanov.slNLinkPolynomial_skein`, `PaperLib.KnotTheory.Khovanov.eval₂_slNLinkPolynomial_eq_eval₂_ringHomfly`, `PaperLib.KnotTheory.Khovanov.eval₂_quotientSlNLinkPolynomial_eq_eval₂_ringHomfly`, `PaperLib.KnotTheory.Khovanov.specializeHomflySlN_triplyGradedHomflyPoincare`, `PaperLib.KnotTheory.Khovanov.positiveBraidSnFormula_of_isPositive`, `PaperLib.KnotTheory.Khovanov.positiveBraidSTildeFormula_of_isPositive`, `PaperLib.KnotTheory.Khovanov.positiveBraidSnFormula_twoStrand`, `PaperLib.KnotTheory.Khovanov.positiveBraidSTildeFormula_twoStrand`, `PaperLib.KnotTheory.Khovanov.positiveBraidSnFormula_trefoil`, `PaperLib.KnotTheory.Khovanov.positiveBraidSTildeFormula_trefoil`.

**Literature-linked results**

- *theorem, exact match* — Symmetric Murakami-Ohtsuki-Yamada (MOY) quantum integers [N]_q, quantum factorials [n]_q!, and Gaussian quantum binomial coefficients. (3 declarations; Murakami & Yamada 1998; Khovanov & Rozansky 2008)
- *theorem, exact match* — MOY quantum-binomial bigon-digon compatibility identity and Euler's planar bipartite trivalent face-degree theorem guaranteeing a digon or square face. (2 declarations; Murakami & Yamada 1998; Khovanov & Rozansky 2008)
- *theorem, narrower than source* — Khovanov-Rozansky unknot/Gornik Frobenius algebras, rank-one Koszul arc matrix factorization, Markov-invariant sl_N link polynomial, and triply graded HOMFLY-PT Poincare series. (5 declarations; Khovanov & Rozansky 2008; Khovanov & Rozansky 2008; Gornik 2004)
- *theorem, exact match* — Homotopy annihilator of the Koszul arc matrix factorization, sl_N HOMFLY skein relation, universal HOMFLY-PT specialization on braids and Markov quotients, and specialization of the triply graded HOMFLY-PT polynomial to sl_N. (5 declarations; Khovanov & Rozansky 2008; Khovanov & Rozansky 2008)
- *theorem, narrower than source* — Bennequin/Gornik-Lobb-Wu positive-braid sl_N concordance formula s_N(beta) = (N - 1)(sl(beta) + 1) and N >= 2 normalized slice-torus formula s_tilde_N(beta) = s_N(beta) / (2(N - 1)) on Markov braids. (2 declarations; Wu 2009; Lobb 2009; Lewark 2014)
- *theorem, exact match* — Positive-braid word, two-strand torus braid, and right-handed trefoil evaluation formulas for the Bennequin/Gornik-Lobb-Wu invariants s_N and N >= 2 normalized s_tilde_N. (6 declarations; Lewark 2014; Lobb 2009; Wu 2009; Rasmussen 2015)

**Sources**: [Khovanov & Rozansky 2008](https://doi.org/10.4064/fm199-1-1), *Matrix factorizations and link homology*; [Khovanov & Rozansky 2008](https://doi.org/10.2140/gt.2008.12.1387), *Matrix factorizations and link homology II*; [Murakami & Yamada 1998](https://doi.org/10.5169/seals-63908), *HOMFLY POLYNOMIAL VIA AN INVARIANT OF COLORED PLANE GRAPHS*; [Lewark 2014](https://doi.org/10.1016/j.aim.2014.04.003), *Rasmussen's spectral sequences and the slN -concordance invariants*; [Gornik 2004](https://doi.org/10.48550/arxiv.math/0402266), *Note on Khovanov link cohomology*; [Wu 2009](https://doi.org/10.1016/j.aim.2008.12.003), *On the quantum filtration of the Khovanov–Rozansky cohomology*; [Lobb 2009](https://doi.org/10.1016/j.aim.2009.06.001), *A slice genus lower bound from sl(n) Khovanov–Rozansky homology*; [Rasmussen 2015](https://doi.org/10.2140/gt.2015.19.3031), *Some differentials on Khovanov–Rozansky homology*


### Khovanov Resolution Cone, Skein Long Exact Sequence, and Mirror Duality Bridge

`PaperLib.KnotTheory.Khovanov.KhovanovSkeinMirrorInterop.KhovanovResolutionConeMirrorDualityBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/KhovanovSkeinMirrorInterop/KhovanovResolutionConeMirrorDualityBridge.lean) · 33 public theorems · 23 definitions · 1,192 lines

This module unifies the hypercube face splitting at a crossing, the unnormalized Khovanov bracket skein long exact sequence, mirror-duality reversal of the resolution mapping cone, and field-level mirror duality compatibility with the skein exact sequence, all proved under standard Lean axioms.

**Main declarations**

- All public declarations live in `namespace KnotTheory.KhovanovSkeinMirrorInterop`:
- **Hypercube splitting and degreewise biproduct**:
- `resolveCrossingVertexEquiv`, `resolveCrossingCubeVertexEquiv`, `resolveCrossingCubeFaceZeroIso`, `resolveCrossingCubeFaceOneIso`, `resolveCrossingCube_hypercubeSplit`.
- `khovanovBracketDegreeXBiprodIso`, `finrank_khovanovBracket_X_skein`.
- **Unnormalized bracket skein long exact sequence**:
- `bracketSkeinInr`, `bracketSkeinProj`, `bracketSkeinConnecting`, `bracketSkeinInr_comp_proj`, `bracketSkeinProj_comp_connecting`, `bracketSkeinConnecting_comp_inr`.
- `exact_bracketSkein_at_D`, `exact_bracketSkein_at_A`, `exact_bracketSkein_at_B`, `skeinTriangle_longExactCohomology`, `finrank_khovanovBracket_homology_le_add_skein`.
- **Mirror-dual mapping cone reversal**:
- `mirror_resolveCrossing_faceSwap_true`, `mirror_resolveCrossing_faceSwap_false`.
- `mirrorBracketLinearHomComplexIso`, `mirrorBracketYonedaRegradeIso`, `mirrorDualMappingConeReversalIso`, `mirrorDual_mappingCone_reversalIso`.
- `mirrorDualMappingConeFaceDualIsoZero`, `mirrorDualMappingConeFaceDualIsoOne`.
- **Regrade-inverse comparison, field mirror duality, and dual skein exactness**:
- `regradeInverseRestrictionIso`, `regradeInverseRestrictionIso_eq_eqToIso`, `regradeInverseRestrictionIso_naturality`.
- `regradeInverseKhovanovDualFieldIso`, `regradeInverseKhovanovDualFieldIso_hom_apply`, `regradeInverse_khovanovDual_fieldIso`, `finrank_regradeInverseKhovanovDualFieldIso`.
- `dualShortComplex`, `dualShortComplexExactOfField`, `isPlanar_of_eq_resolve`, `isPlanar_mirror_of_eq_resolve`, `mirrorSkeinDualInr`, `mirrorSkeinDualProj`, `mirrorSkeinDualInr_comp_proj`, `mirrorSkein_dualExact_at_D`, `mirrorSkein_finrank_le_add_dual`.
- `nontrivial_bracketSkein_kink_rat`, `nontrivial_mirrorDual_positiveKink_rat`.

**Literature-linked results**

- *theorem, exact match* — Mapping-cone decomposition across a crossing, exact skein triangle in cohomology, and compatibility with mirror dual complexes. (6 declarations; Bar-Natan 2005; Khovanov 2000; Shumakovitch 2014)

**Sources**: [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*; [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Shumakovitch 2014](https://doi.org/10.4064/fm225-1-16), *Torsion of Khovanov homology*


### Bridge Between `TauCeti.PDCode` and Computable Ladybug Certificates

`PaperLib.KnotTheory.Khovanov.LadybugBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/LadybugBridge.lean) · 16 public theorems · 2 definitions · 845 lines

Connects normalized `TauCeti.PDCode` diagrams on `n ∈ {2, 3}` crossings (`D.halfEdge = 1`, `D.overPair = fun _ ↦ true`) to the computable `Nat`-level predicates and kernel-verified certificates in `PaperLib.KnotTheory.Khovanov.LadybugCerts`.

**Public declarations** (extracted from source; the module docstring lists none)

`edgePairsNat`, `vertexMask3`

**Sources**: [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*; [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*


### Three-Step Path Transport and Certificate Lifting for Planar Ladybug Coherence

`PaperLib.KnotTheory.Khovanov.LadybugCertBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/LadybugCertBridge.lean) · 6 public theorems · 7 definitions · 1,257 lines

This module establishes the `3`-step chain equivalence framework (`PDCodeThreePath`, `PDCodeThreeCubeCoherentAt`) for `pdLadybugMatch`, proves its closure under `S₃` crossing permutations, `ResolutionEquiv` transport, and `resolveCrossing` reduction, and lifts the kernel-verified `checkCert3` tables from `LadybugCerts` to `PDCodeThreeCubeCoherentAt` on normalized `PDCode 3` lifts.

**Public declarations** (extracted from source; the module docstring lists none)

`PDCodeThreePath`, `threePathStepBot`, `threePathStepTop`, `PDCodeThreeCubeCoherentAt`

**Sources**: [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*; [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*


### Finite Combinatorial Certificates for Planar Ladybug Coherence

`PaperLib.KnotTheory.Khovanov.LadybugCerts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/LadybugCerts.lean) · 39 public theorems · 41 definitions · 1,247 lines

Computable `Nat`-level enumeration and kernel-verified `decide` certificates supporting `PaperLib.KnotTheory.Khovanov.LadybugCoherence`:

1. Classification of all `105` perfect matchings on `8` half-edges (`n = 2`), showing that the only planar `2`-crossing ladybug diagrams (normalized with `halfEdge = 1`, `overPair = true`) are `L₀ = [(0, 4), (1, 7), (2, 6), (3, 5)]` and `L₁ = [(0, 6), (1, 5), (2, 4), (3, 7)]`.
2. Complete enumeration of all `99` lifts of `L₀` to `n = 3` crossings for each smoothing choice `t ∈ {true, false}` at crossing `0`, filtering to the `42 + 42 = 84` planar lifts, and verifying exact `3`-cube ladybug hexagon holonomy on every planar lift via pure kernel `decide`.

**Public declarations** (extracted from source; the module docstring lists none)

`pairLookupNat`, `canonPairsAux`, `canonPairs`, `isOrbitMinAux`, `orbitCountNat`, `rotSlotNat`, `slotSmoothNat`, `smoothTurn2Nat`, `smoothTurn3Nat`, `statePerm2Nat`, `statePerm3Nat`, `facePermNat`, `compCount2Nat`, `isPlanar2Nat`, `adj3Nat`, `compCount3Nat`, `isPlanar3Nat`, `removeNat`, `genMatchingsAux`, `genMatchingsNat`, `L0Pairs`, `L1Pairs`, `L0Shifted`, `check_n2_ladybug`, `allLiftsNat`, `checkRep3`, `stepMasksR`, `applyFaceR`, `checkHexR`, `checkCert3`, `all_planarTrue_cert`, `all_planarFalse_cert`, `pairLookupNat_nil`, `pairLookupNat_cons`, `canonPairsAux_nil`, `canonPairsAux_cons`, `canonPairs_def`, `isOrbitMinAux_zero`, `isOrbitMinAux_succ`, `orbitCountNat_def` …

**Sources**: [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*; [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*


### Planar Diagram Edge Steps, Two-Face Fibers, and Ladybug Matchings

`PaperLib.KnotTheory.Khovanov.LadybugCoherence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/LadybugCoherence.lean) · 22 public theorems · 11 definitions · 1,029 lines

This module establishes the foundational planar-diagram-level machinery for Lipshitz–Sarkar ladybug hexagon coherence: unconditional degenerate `3`-cube coherence for arbitrary unitary Burnside cube functors, the pure Khovanov covering-edge transition relation on enhanced circle labelings, `2`-face fibers and pure right ladybug matchings, transport across resolution equivalences and inactive-crossing resolutions, and planar diagram normalization.

**Main definitions**

- `PaperLib.KhovanovHomotopy.IsKhovanovEdgeStep`: covering-edge transition relation on enhanced circle labelings of a planar diagram code.
- `PaperLib.KhovanovHomotopy.PDCodeFaceFiber`: `2`-step fiber of intermediate circle labelings across a `2`-face of the Boolean cube of a planar diagram code.
- `PaperLib.KhovanovHomotopy.pdRightTurnSlot`, `PaperLib.KhovanovHomotopy.pdRightTurnEval`, `PaperLib.KhovanovHomotopy.pdLadybugMatch`: right-turn slot, right-turn evaluation, and pure right ladybug matching bijection on `PDCodeFaceFiber`.
- `PaperLib.KhovanovHomotopy.resolutionEquivFaceFiberEquiv`, `PaperLib.KhovanovHomotopy.resolveCircleEquiv`, `PaperLib.KhovanovHomotopy.resolveCrossingFaceFiberEquiv`: transport equivalences on resolved circles and `2`-face fibers under resolution equivalences and inactive-crossing resolutions.
- `PaperLib.KhovanovHomotopy.normalizePDCode`: normalization of a planar diagram code to `halfEdge = 1` and `overPair = true` at every crossing, preserving planarity and right-turn half-edges.

**Main results**

- `PaperLib.KhovanovHomotopy.BurnsideCubeFunctor.hexagon_of_not_pairwise_ne`: unconditional `3`-cube hexagon coherence on degenerate `3`-subcubes of any unitary Burnside cube functor.
- `PaperLib.KhovanovHomotopy.isKhovanovEdgeStep_iff_merge`, `PaperLib.KhovanovHomotopy.isKhovanovEdgeStep_iff_split`: explicit merge and split characterizations of `IsKhovanovEdgeStep` (with target/source uniqueness).
- `PaperLib.KhovanovHomotopy.card_pdCodeFaceFiber_eq`: equality of cardinalities of the two `2`-face fibers across any `2`-face of a planar diagram code.
- `PaperLib.KhovanovHomotopy.resolutionEquiv_isKhovanovEdgeStep`, `PaperLib.KhovanovHomotopy.resolveCrossing_isKhovanovEdgeStep`, `PaperLib.KhovanovHomotopy.resolveCrossing_pdRightTurnEval`: invariance of edge steps and right-turn evaluations under resolution equivalences and inactive-crossing resolutions.
- `PaperLib.KhovanovHomotopy.pdLadybugMatch_symm`: symmetry (involutivity) of the pure right ladybug matching.

**Sources**: [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*; [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*


### Planar Three-Cube Ladybug Hexagon Coherence

`PaperLib.KnotTheory.Khovanov.LadybugHexagon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/LadybugHexagon.lean) · 4 public theorems · 1 definitions · 1,457 lines

This module completes the unconditional proof (under standard Lean axioms) that the pure `PDCode`-level right ladybug matching `pdLadybugMatch` satisfies `3`-dimensional cube hexagon coherence across every non-degenerate `3`-subcube of every planar diagram code `D : PDCode n`, and provides the Burnside-cube coherence bridge `BurnsideCubeFunctor.isThreeCubeCoherent_of_pdCode`.

**Public declarations** (extracted from source; the module docstring lists none)

`pdLadybugMatch_threeCube_coherent`, `BurnsideCubeFunctor.isThreeCubeCoherent_of_pdCode`

**Sources**: [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*; [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*


### Enumeration Completeness for `n = 2` Matchings and `n = 3` Ladybug Lifts

`PaperLib.KnotTheory.Khovanov.LadybugLifts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/LadybugLifts.lean) · 2 public theorems · 0 definitions · 950 lines

Proves that every `PDCode n` canonical arc-pair list `edgePairsNat D` belongs to `genMatchingsNat (List.range (4 * n))`, and that every normalized `3`-crossing diagram `D : PDCode 3` whose crossing-`0` resolution has `edgePairsNat (D.resolveCrossing 0 t) = L0Pairs` belongs to the `99`-element lift list `allLiftsNat t` from `PaperLib.KnotTheory.Khovanov.LadybugCerts`.

**Sources**: [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*; [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*


### Planar Two-Face Ladybug Dichotomy and Transport

`PaperLib.KnotTheory.Khovanov.LadybugTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/LadybugTransport.lean) · 5 public theorems · 0 definitions · 905 lines

This module classifies planar `2`-crossing ladybug configurations using the kernel-verified certificate `check_n2_ladybug`, proves the general planar `2`-face ladybug dichotomy (crossing-order independence of `pdLadybugMatch`), and establishes transport of `pdLadybugMatch` across `ResolutionEquiv` and `resolveCrossing`.

**Main results**

- `PaperLib.KhovanovHomotopy.pdCodeFaceFiber_subsingleton_or_rightTurnEval_bijective`: every planar `2`-face fiber is either a subsingleton or a planar ladybug configuration on which right-turn evaluations at both active crossings are bijective and induce the same bijection.
- `PaperLib.KhovanovHomotopy.pdLadybugMatch_eval_eq`: evaluation of `pdLadybugMatch` via either active crossing's right-turn slot on non-subsingleton fibers.
- `PaperLib.KhovanovHomotopy.pdLadybugMatch_transport`: equivariance of `pdLadybugMatch` under any `ResolutionEquiv` preserving the right-turn half-edge at one of the two active crossings.
- `PaperLib.KhovanovHomotopy.pdLadybugMatch_resolveCrossing`: commutation of `pdLadybugMatch` with `PDCode.resolveCrossing`.

**Sources**: [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*; [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*


### Khovanov, Lee, and Bar-Natan Link Cohomology and Rasmussen's Slice-Genus Invariant

`PaperLib.KnotTheory.Khovanov.LeeRasmussen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/LeeRasmussen.lean) · 52 public theorems · 41 definitions · 1,498 lines

Flags: **1 megatheorem** (stated, not proved) · 5 results depend on megatheorems

Deformed cube-of-resolutions link cohomology over `QuadraticAlgebra R a b`, ascending quantum filtrations, Reidemeister invariance, Jones decategorification, and Rasmussen's `s`-invariant.

**Megatheorems (literature results taken as axioms)**

- `rasmussen_sliceGenus_bound` — Rasmussen's Four-Ball Slice-Genus Bound [Rasmussen 2010]

**Main definitions**

- `PaperLib.KhovanovLee.BarNatanCircleTensor`, `PaperLib.KhovanovLee.barNatanCircleDuality`, `PaperLib.KhovanovLee.barNatanFiberwiseSplit`, `PaperLib.KhovanovLee.barNatanEdgeMap`, `PaperLib.KhovanovLee.barNatanResolutionCube`, `PaperLib.KhovanovLee.barNatanComplex`, `PaperLib.KhovanovLee.leeComplex`, `PaperLib.KhovanovLee.equivariantBarNatanComplex`.
- `PaperLib.KhovanovLee.barNatanCircleFiltration`, `PaperLib.KhovanovLee.barNatanFilteredComplex`, `PaperLib.KhovanovLee.leeHomologyFiltration`, `PaperLib.KhovanovLee.rasmussenSMin`, `PaperLib.KhovanovLee.rasmussenSMax`, `PaperLib.KhovanovLee.rasmussenS`.

**Main results**

- `PaperLib.KhovanovLee.barNatanEdgeMap_comp_comm`: square-face commutativity of cube edge maps.
- `PaperLib.KhovanovLee.khovanovEulerChar_eq_of_reidemeisterEquiv`, `PaperLib.KhovanovLee.reducedKhovanovEulerChar_eq_of_reidemeisterEquiv`: Euler invariance.
- `PaperLib.KhovanovLee.leeHomologyUnknotEquiv`, `PaperLib.KhovanovLee.rasmussenS_unknot`: unknot.
- `PaperLib.KhovanovLee.khovanovHomology_reidemeisterEquiv`: Khovanov Reidemeister invariance.
- `PaperLib.KhovanovLee.rasmussen_sliceGenus_bound`: Rasmussen's slice-genus bound `|s(D)| ≤ 2 g_4(K)`.

**Literature-linked results**

- *theorem, close match* — Proved unconditionally under standard Lean axioms via Bar-Natan Gaussian elimination on the cube of resolutions. Khovanov's theorem that the bigraded cohomology groups of the cube-of-resolutions complex are invariant under Reidemeister moves; the Lean statement is over an arbitrary commutative ring and asserts linear isomorphisms in each bidegree for Reidemeister-equivalent planar diagrams. (1 declaration; Khovanov 2000)
- *theorem, close match* — Proved unconditionally under standard Lean axioms. Bar-Natan's exposition and proof of the invariance of Khovanov's bigraded homology under the three Reidemeister moves. (1 declaration; Bar-Natan 2002)
- *theorem, close match* — Axiomatized as a PaperLib megatheorem. Rasmussen's bound |s(K)| &lt;= 2 g_4(K) on the smooth four-ball genus; the Lean statement is phrased for planar diagrams Reidemeister equivalent to the diagram read off a grid presentation of the smooth knot. (1 declaration; Rasmussen 2010)

**Sources**: [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Khovanov 2006](https://doi.org/10.4064/fm190-0-6), *Link homology and Frobenius extensions*; [Rasmussen 2010](https://doi.org/10.1007/s00222-010-0275-6), *Khovanov homology and the slice genus*; [Lee 2005](https://doi.org/10.1016/j.aim.2004.10.015), *An endomorphism of the Khovanov invariant*; [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*


### Little K-Boxes, Operadic Composition, and Cube-Boundary Lipschitz Criteria

`PaperLib.KnotTheory.Khovanov.LittleBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/LittleBox.lean) · 30 public theorems · 9 definitions · 374 lines

This module develops little `K`-boxes in `(0, 1)^K`, operadic box composition and clamped affine rescaling maps, canonical disjoint base box families, and the facewise Lipschitz criterion on the cube boundary `∂([0, 1]^r)`, working under standard Lean axioms.

**Main definitions**

- `PaperLib.KhovanovHomotopy.LittleBox`, `PaperLib.KhovanovHomotopy.LittleBox.Disjoint`, `PaperLib.KhovanovHomotopy.LittleBox.compose`, `PaperLib.KhovanovHomotopy.LittleBox.contains`, `PaperLib.KhovanovHomotopy.LittleBox.rescale`: little `K`-boxes in `(0, 1)^K`, strict disjointness, operadic composition, open containment, and clamped affine rescaling.
- `PaperLib.KhovanovHomotopy.baseBoxFamily`: canonical pairwise disjoint family of little `K`-boxes indexed by a finite type when `1 ≤ K`.
- `PaperLib.KhovanovHomotopy.unitCubeSet`, `PaperLib.KhovanovHomotopy.cubeFace`, `PaperLib.KhovanovHomotopy.cubeBoundarySet`: the closed unit `r`-cube `[0, 1]^r`, its codimension-`1` faces, and its boundary `∂([0, 1]^r)`.

**Main results**

- `PaperLib.KhovanovHomotopy.LittleBox.compose_assoc`, `PaperLib.KhovanovHomotopy.LittleBox.compose_disjoint_left`, `PaperLib.KhovanovHomotopy.LittleBox.compose_disjoint_right`: associativity and disjointness preservation under operadic little-box composition.
- `PaperLib.KhovanovHomotopy.LittleBox.contains_compose_iff`, `PaperLib.KhovanovHomotopy.LittleBox.rescale_compose`: open-containment characterization and functoriality of clamped rescaling under box composition.
- `PaperLib.KhovanovHomotopy.baseBoxFamily_disjoint`: strict disjointness of distinct boxes in the canonical base family.
- `PaperLib.KhovanovHomotopy.isCompact_cubeBoundarySet`, `PaperLib.KhovanovHomotopy.lipschitzOnWith_cubeBoundary_of_faces`: compactness of `∂([0, 1]^r)` and the facewise Lipschitz criterion on cube boundaries.

**Literature-linked results**

- *theorem, exact match* — Little K-boxes, operadic box composition, clamped rescaling, and canonical disjoint base box families. (4 declarations; Lawson, Lipshitz & Sarkar 2020)
- *theorem, exact match* — Associativity and rescaling functoriality of little-box composition, disjointness of canonical base box families, and the facewise Lipschitz criterion on cube boundaries. (4 declarations; Lawson, Lipshitz & Sarkar 2020)

**Sources**: [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*; [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*


### Khovanov Mirror Duality, Universal Coefficient Exact Sequence, and Extreme-Degree Freeness

`PaperLib.KnotTheory.Khovanov.MirrorDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/MirrorDuality.lean) · 26 public theorems · 27 definitions · 873 lines

For a planar oriented diagram `D` with mirror diagram `D.mirror`, reflecting strands exchanges positive and negative crossings and identifies `C^{*, j}(D.mirror; R)` with `Hom_R(C^{*, -j}(D; R), R[0])` (`TauCeti.OrientedPDCode.khovanovComplexMirrorIso`). Comparing Mathlib's signed `Hom`-complex differential `(-1)^{i + 1} (φ ∘ d)` with the unsigned Yoneda differential on `K_{-•}` and applying the universal coefficient theorem yields: (1) sign-twisted `Hom`/Yoneda and regraded homology comparisons (`H_m(K_{-•}) ≅ H^{-m}(K^•)`); (2) an `R`-split short exact sequence `0 ⟶ Ext¹_R(Kh^{-i + 1, -j}(D; R), R) ⟶ Kh^{i, j}(D.mirror; R) ⟶ Hom_R(Kh^{-i, -j}(D; R), R) ⟶ 0` over any PID `R`; and (3) field/projective Kronecker duality and `finrank` symmetry, canonical bottom-vs-top duality over *every* commutative ring `R`, and bottom-degree freeness over any PID `R`.

**Main declarations**

- `CochainComplex.linearHomComplexSingleZeroIsoLinearYonedaObj`, `CochainComplex.regradeInverseHomologyIso`, `CochainComplex.regradeZeroInverseHomologyIso`.
- `TauCeti.OrientedPDCode.khovanovMirrorExtToHomology`, `khovanovMirrorKronecker`, `khovanovMirrorKroneckerSection`, `khovanovMirrorUctShortComplex`, `khovanovMirrorUctShortComplex_shortExact`, `khovanovMirrorUctSplitting`, `khovanovMirrorUctBiprodIso`, `khovanovMirrorUctEquiv`.
- `TauCeti.OrientedPDCode.khovanovMirrorDualEquivOfProjective`, `khovanovMirrorDualEquivField`, `finrank_khovanovHomology_mirror_field`, `finrank_khovanovHomology_mirror_pid`, `khovanovMirrorBottomDualTopEquiv`, `free_khovanovHomology_neg_negativeCrossingCount`.

**Literature-linked results**

- *theorem, exact match* — Identifies mirror Khovanov cohomology with cohomology of the dualized complex and establishes UCT splitting over PIDs and duality over fields. (6 declarations; Khovanov 2000; Shumakovitch 2014; Weibel 1994)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Shumakovitch 2014](https://doi.org/10.4064/fm225-1-16), *Torsion of Khovanov homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Resolution Equivalences, Planar Diagram Symmetries, and Sublink Orientation Shifts

`PaperLib.KnotTheory.Khovanov.OrientationTransport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/OrientationTransport.lean) · 62 public theorems · 20 definitions · 866 lines

Writhe–crossing balance and bigraded transport of normalized Khovanov cochain complexes, cohomology modules, and graded Euler characteristics along resolution equivalences `TauCeti.PDCode.ResolutionEquiv` between planar oriented link diagrams over any commutative ring.

**Main declarations**

- `PaperLib.KnotTheory.Khovanov.negativeCrossingShift`: negative-crossing shift `n₋(D₂) - n₋(D₁) : ℤ`.
- `PaperLib.KnotTheory.Khovanov.ResolutionEquiv.card_crossing_eq`, `PaperLib.KnotTheory.Khovanov.writhe_sub_writhe_eq_two_mul_negativeCrossingShift`, `PaperLib.KnotTheory.Khovanov.bracket_quantum_degree_sub_three_mul_negativeCrossingShift`: writhe–crossing balance and normalized degree alignment.
- `PaperLib.KnotTheory.Khovanov.khovanovComplexShiftTransportIso`, `PaperLib.KnotTheory.Khovanov.khovanovHomologyShiftTransportIso`, `PaperLib.KnotTheory.Khovanov.khovanovEulerChar_eq_negOnePow_smul_T_mul`: shifted transport and unconditional graded Euler characteristic shift law along `ResolutionEquiv`.
- `PaperLib.KnotTheory.Khovanov.khovanovComplexIsoOfNegEq`, `PaperLib.KnotTheory.Khovanov.khovanovHomologyIsoOfNegEq`: strict functorial unshifted transport when `n₋(D₁) = n₋(D₂)`, instantiated for `relabel`, `rotateCrossing`, and `reverse`.
- `PaperLib.KnotTheory.Khovanov.hopfLinkAntiparallelPDCode`, `PaperLib.KnotTheory.Khovanov.khovanovComplexHopfLinkShiftIso`, `PaperLib.KnotTheory.Khovanov.khovanovHomologyHopfLinkShiftIso`, `PaperLib.KnotTheory.Khovanov.khovanovEulerChar_hopfLinkPDCode_ne_antiparallel`: two-crossing Hopf link sublink-reversal shift witness built directly on `TauCeti.OrientedPDCode.hopfLinkPDCode`.

**Literature-linked results**

- *theorem, exact match* — Degree-shifted isomorphism between Khovanov complexes of diagrams sharing the same underlying unoriented PD-code, plus relabel/rotation/reversal invariance. (6 declarations; Khovanov 2000; Bar-Natan 2002)
- *theorem, narrower than source* — Hopf link vs antiparallel Hopf link orientation-shift and Euler characteristic separation witnesses. (3 declarations; Khovanov 2000; Bar-Natan 2002; Lickorish 1997)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Reduced Khovanov Cohomology, Direct Jones Categorification, and Shumakovitch Splitting

`PaperLib.KnotTheory.Khovanov.Reduced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reduced.lean) · 59 public theorems · 21 definitions · 1,090 lines

For a planar oriented diagram `D : OrientedPDCode n` with mark `p : D.toPDCode.Mark` and ring `R`, this module develops reduced Khovanov cohomology and Shumakovitch's splitting:

**Main declarations**

- `\label{def:khovanov-reduced-homology}`: `TauCeti.OrientedPDCode.reducedKhovanovHomology`, `TauCeti.OrientedPDCode.reducedKhovanovQuotientHomologyIso`, degreewise `Module.Free` and `Module.Finite` instances, bounded support, `finite_bigradedSupport_reducedKhovanovHomology`, and `TauCeti.OrientedPDCode.reducedKhovanovEulerChar`.
- `\label{thm:khovanov-reduced-les-and-jones}`: `reducedKhovanovHomologyι`, `reducedKhovanovHomologyπ`, and `reducedKhovanovHomologyδ` form a long exact sequence; `mul_reducedKhovanovEulerChar_eq_khovanovEulerChar` cancels to `reducedKhovanovEulerChar_eq_eval₂_jonesPolynomial` independently of `p`; and `unknot o` has reduced cohomology `R` in `(0, 0)` and `0` elsewhere.
- `\label{thm:khovanov-shumakovitch-char-two-splitting}`: when `(2 : R) = 0`, `TauCeti.Khovanov.circleShumakovitchNu` squares to zero, commutes with merges/splits, lifts to `TauCeti.PDCode.resolutionCubeNu` and `TauCeti.OrientedPDCode.khovanovComplexNu`, satisfies `ν ∘ X_p + X_p ∘ ν = id`, and splits `D.reducedKhovanovShortComplex p hD R j`, yielding `khovanovComplexCharTwoIso`, `khovanovHomologyCharTwoIso`, and `reducedKhovanovHomologyδ_eq_zero_of_two_eq_zero` (with witnesses over `ZMod 2` and `ℤ`).

**Literature-linked results**

- *theorem, exact match* — Defines reduced Khovanov homology at a marked component and Shumakovitch's degree-(0, -2) operator nu. (4 declarations; Shumakovitch 2014; Khovanov 2003)
- *theorem, exact match* — Reduced-vs-Jones Euler characteristic identity, vanishing of the long-exact connecting map over char 2, and direct-sum splitting Kh = KH_tilde{-1} (+) KH_tilde{+1} over Z/2. (7 declarations; Shumakovitch 2014; Khovanov 2003)

**Sources**: [Khovanov 2003](https://doi.org/10.1080/10586458.2003.10504505), *Patterns in Knot Cohomology, I*; [Shumakovitch 2014](https://doi.org/10.4064/fm225-1-16), *Torsion of Khovanov homology*; [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*


### Adjoining a Circle and Saddle Golden Identities for Khovanov Homology

`PaperLib.KnotTheory.Khovanov.Reidemeister.AdjoinCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/AdjoinCircle.lean) · 57 public theorems · 18 definitions · 1,296 lines

This module establishes the direct-sum decomposition of the Khovanov cube and unnormalized bracket under adjoining a crossing-free circle `D.adjoinCircle`, and proves the two fundamental section/retraction ("golden") identities for merging and splitting an extra circle over an arbitrary commutative ring `R`.

**Main definitions**

- `PaperLib.KhovanovReidemeister.adjoinCircleResolvedCircleEquiv`: canonical bijection `D.adjoinCircle.ResolvedCircle s ≃ D.ResolvedCircle s ⊕ Unit`.
- `PaperLib.KhovanovReidemeister.adjoinCircleProjEpsNat`, `PaperLib.KhovanovReidemeister.adjoinCircleProjOneNat`, `PaperLib.KhovanovReidemeister.adjoinCircleInclEpsNat`, `PaperLib.KhovanovReidemeister.adjoinCircleInclOneNat`: natural transformations decomposing `D.adjoinCircle.resolutionCube` into `D.resolutionCube (j + 1)` (the `X`-summand) and `D.resolutionCube (j - 1)` (the `1`-summand).
- `PaperLib.KhovanovReidemeister.adjoinCircleKhovanovBracketIso`: direct-sum isomorphism `⟦D.adjoinCircle⟧ʲ ≅ ⟦D⟧ʲ⁺¹ ⊞ ⟦D⟧ʲ⁻¹`.

**Main results**

- `PaperLib.KhovanovReidemeister.fiberwiseMul_comp_inclOneLinear`: merging an extra circle carrying `1` along any map `f : ι ⊕ Unit → ι` with `f ∘ Sum.inl = id` is the identity.
- `PaperLib.KhovanovReidemeister.projEpsLinear_comp_fiberwiseSplit`: splitting along any map `f : ι ⊕ Unit → ι` with `f ∘ Sum.inl = id` and projecting onto the `X`-coefficient of the extra circle is the identity.
- `PaperLib.KhovanovReidemeister.isPlanar_adjoinCircle` and `PaperLib.KhovanovReidemeister.crossing_adjoinCircle`: planarity and crossing-data preservation for `PDCode.adjoinCircle`.

**Literature-linked results**

- *theorem, close match* — Delooping direct-sum decomposition of the unnormalized Khovanov bracket upon adjoining a crossing-free circle. (3 declarations; Khovanov 2000; Bar-Natan 2002)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*


### Gaussian Elimination and Mapping Cone Contractions for Cochain Complexes

`PaperLib.KnotTheory.Khovanov.Reidemeister.GaussianElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/GaussianElimination.lean) · 11 public theorems · 12 definitions · 718 lines

Homotopy equivalences and triangulated-category comparisons for mapping cones of split monomorphisms, split epimorphisms, and commutative `2 × 2` squares of cochain complexes, following Bar-Natan's Gaussian elimination lemma for Khovanov homology.

**Main definitions**

- `PaperLib.KhovanovReidemeister.mappingConeIsoOfHomotopyIso`: isomorphism of mapping cones in the homotopy category induced by a commutative square of homotopy isomorphisms.
- `PaperLib.KhovanovReidemeister.mappingConeSplitMonoHomotopyEquiv`: contraction of the mapping cone of a split-monomorphic cochain map `A ⟶ B₁ ⊞ B₂` whose first component is an isomorphism.
- `PaperLib.KhovanovReidemeister.mappingConeSplitEpiHomotopyEquiv`: contraction of the mapping cone of a split-epimorphic cochain map `A₁ ⊞ A₂ ⟶ B` whose first component is an isomorphism.
- `PaperLib.KhovanovReidemeister.squareContractionHomotopyEquiv`: two-step Gaussian elimination of a commutative square of cochain complexes with a split-summand pair of isomorphisms, providing an explicit retraction and inclusion onto the surviving corner.
- `PaperLib.KhovanovReidemeister.homologyIsoOfHomotopyIso`: homology isomorphism induced by an isomorphism in the homotopy category.

**Literature-linked results**

- *theorem, close match* — Homotopy-category Gaussian elimination lemmas for split-monomorphism, split-epimorphism, and double-cone square contractions. (5 declarations; Bar-Natan 2005; Bar-Natan 2002)

**Sources**: [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*


### Reidemeister Invariance of Khovanov Homology

`PaperLib.KnotTheory.Khovanov.Reidemeister.Invariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/Invariance.lean) · 3 public theorems · 5 definitions · 360 lines

This module assembles the chain-homotopy equivalences for Reidemeister moves I, II, and III (together with crossing relabelling and slot rotation) to prove Khovanov's Reidemeister invariance theorem for `TauCeti.OrientedPDCode.khovanovHomology` over every commutative ring `R`.

**Public declarations** (extracted from source; the module docstring lists none)

`isPlanar_iff_of_isReidemeisterMove`, `isPlanar_iff_of_reidemeisterEquiv`, `khovanovHomology_reidemeisterEquiv`

**Literature-linked results**

- *theorem, close match* — Khovanov's Reidemeister invariance theorem for bigraded Khovanov homology over an arbitrary commutative ring. (3 declarations; Khovanov 2000; Bar-Natan 2002)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*


### Saddle Contractions and Reidemeister I Invariance for Khovanov Homology

`PaperLib.KnotTheory.Khovanov.Reidemeister.MoveOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/MoveOne.lean) · 8 public theorems · 7 definitions · 792 lines

This module lifts the circle-level golden identities of `PaperLib.KnotTheory.Khovanov.Reidemeister.AdjoinCircle` to cube-level natural transformations and proves homotopy invariance of the unnormalized Khovanov bracket under all four first Reidemeister moves (positive and negative kinks on an arc or on an isolated circle) over an arbitrary commutative ring `R`.

**Main definitions**

- `PaperLib.KhovanovReidemeister.resolutionEquivCubeNatIso`: natural cube isomorphism `D.resolutionCube hD R j ≅ D'.resolutionCube hD' R j` induced by a crossing-preserving `ResolutionEquiv`.
- `PaperLib.KhovanovReidemeister.reidemeisterOneBracketHomotopyIsoTrue`, `PaperLib.KhovanovReidemeister.reidemeisterOneBracketHomotopyIsoFalse`: homotopy equivalences `⟦D.reidemeisterOne h true⟧ʲ ≅ ⟦D⟧ʲ⁺¹` and `⟦D.reidemeisterOne h false⟧ʲ⟦1⟧ ≅ ⟦D⟧ʲ⁻²`.
- `PaperLib.KhovanovReidemeister.adjoinKinkBracketHomotopyIsoTrue`, `PaperLib.KhovanovReidemeister.adjoinKinkBracketHomotopyIsoFalse`: homotopy equivalences `⟦D.adjoinKink true⟧ʲ ≅ ⟦D.adjoinCircle⟧ʲ⁺¹` and `⟦D.adjoinKink false⟧ʲ⟦1⟧ ≅ ⟦D.adjoinCircle⟧ʲ⁻²`.

**Main results**

- `PaperLib.KhovanovReidemeister.inclOne_comp_conjugatedSaddle_eq_id`: cube-level merge golden identity along a crossing whose `A`-face is `E.adjoinCircle` and `B`-face is `E`.
- `PaperLib.KhovanovReidemeister.conjugatedSaddle_comp_projEps_eq_id`: cube-level split golden identity along a crossing whose `A`-face is `E` and `B`-face is `E.adjoinCircle`.

**Literature-linked results**

- *theorem, close match* — Reidemeister I chain-homotopy equivalences for positive and negative kinks on arcs and detached circles. (4 declarations; Khovanov 2000; Bar-Natan 2002)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*


### Reidemeister III Invariance of the Khovanov Bracket

`PaperLib.KnotTheory.Khovanov.Reidemeister.MoveThree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/MoveThree.lean) · 0 public theorems · 9 definitions · 1,143 lines

This module completes Bar-Natan's Gaussian-elimination proof of Reidemeister III invariance for the unnormalized Khovanov bracket `PDCode.khovanovBracket`: for any planar `PDCode n` with an acyclic R3 triangle `c : Fin 3 ↪ Fin n`, the brackets of `D` and `D.reidemeisterThree c` are isomorphic in `HomotopyCategory (ModuleCat R) (.up ℤ)` in every quantum degree `j`.

**Public declarations** (extracted from source; the module docstring lists none)

`reidemeisterThreeBracketHomotopyIso`

**Literature-linked results**

- *theorem, close match* — Reidemeister III chain-homotopy equivalence for the unnormalized Khovanov bracket across an acyclic triangle. (1 declaration; Khovanov 2000; Bar-Natan 2002; Bar-Natan 2005)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*


### Reidemeister II Invariance of the Khovanov Bracket (Arc-Arc Clasp)

`PaperLib.KnotTheory.Khovanov.Reidemeister.MoveTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/MoveTwo.lean) · 0 public theorems · 3 definitions · 795 lines

This module proves invariance of the Khovanov bracket in the homotopy category under the arc-arc form of the second Reidemeister move (`PDCode.insertClasp`):

- `insertClaspBracketHomotopyIso`: `⟦D.insertClasp p q b⟧ʲ⟦1⟧ ≅ ⟦D⟧ʲ⁻¹`.

**Public declarations** (extracted from source; the module docstring lists none)

`insertClaspBracketHomotopyIso`

**Literature-linked results**

- *theorem, close match* — Reidemeister II chain-homotopy equivalence for inserting a clasp between two distinct arcs. (1 declaration; Khovanov 2000; Bar-Natan 2002)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*


### Reidemeister II Invariance of the Khovanov Bracket (Circle-Arc and Two-Circle Clasps)

`PaperLib.KnotTheory.Khovanov.Reidemeister.MoveTwoCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/MoveTwoCircle.lean) · 0 public theorems · 4 definitions · 1,002 lines

This module proves invariance of the Khovanov bracket in the homotopy category under the two circle-involving forms of the second Reidemeister move:

- `insertCircleClaspBracketHomotopyIso`: pushing a crossing-free circle across an arc (`PDCode.insertCircleClasp`);
- `adjoinTwoCircleClaspBracketHomotopyIso`: adjoining a two-crossing clasp on two crossing-free circles (`PDCode.adjoinTwoCircleClasp`).

**Public declarations** (extracted from source; the module docstring lists none)

`insertCircleClaspBracketHomotopyIso`, `adjoinTwoCircleClaspBracketHomotopyIso`

**Literature-linked results**

- *theorem, close match* — Reidemeister II chain-homotopy equivalences for clasps involving one or two crossing-free circles. (2 declarations; Khovanov 2000; Bar-Natan 2002)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*


### Homological Algebra for Reidemeister III Invariance

`PaperLib.KnotTheory.Khovanov.Reidemeister.R3Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/R3Algebra.lean) · 27 public theorems · 17 definitions · 1,393 lines

This module proves the pure homological algebra underlying Bar-Natan's proof of Reidemeister III invariance for Khovanov homology:

- `cubeComplexMappingConeIsoAt_naturality`: naturality of `Functor.cubeComplexMappingConeIsoAt` with respect to a morphism of `(n + 1)`-cubes.
- `twoFaceMappingConeIso` and `twoFaceMappingConeIso_naturality`: canonical identification of an `(n + 2)`-cube complex shifted by `2` with the double mapping cone of its four `n`-cube corners.
- `r3RightContractionIso`: given two triple mapping cones `Cone(Φ : A ⟶ B)` and `Cone(Φ' : A' ⟶ B')` where `B` and `B'` are contractible 2×2 clasp squares with common target `T`, `A` is transposed-isomorphic to `A'`, and the two Bar-Natan corner equations hold, we have `Cone(Φ) ≅ Cone(Φ')` in `HomotopyCategory`.
- `r3LeftContractionIso`: exact dual for `Cone(Φ : B ⟶ A)` and `Cone(Φ' : B' ⟶ A')`.

**Public declarations** (extracted from source; the module docstring lists none)

`cubeFaceZeroAtMap`, `cubeFaceOneAtMap`, `cubeFaceZeroAtMap_app`, `cubeFaceOneAtMap_app`, `cubeFaceZeroAtMap_comp_cubeFaceMapAt`, `cubeComplexMappingConeIsoAt_naturality`, `twoFaceCubeSquare_comm`, `twoFaceMappingConeIso`, `twoFaceDoubleConeMap`, `twoFaceDoubleConeMap_eq`, `twoFaceMappingConeIso_naturality`, `r3RightContractionIso`, `r3LeftContractionIso`, `threeFaceMappingConeIso`, `mapCubeFunctor`, `mapCubeFunctorCubeComplexIso`, `r3LiftBit`, `r3Vert`, `r3LiftBit_mono`, `r3Vert_mono`, `mem_r3Vert_castAdd`, `mem_r3Vert_natAdd_zero`, `mem_r3Vert_natAdd_one`, `mem_r3Vert_natAdd_two`, `card_r3Vert`, `r3Vert_insert_castAdd`, `r3Vert_flip_c`, `r3Vert_flip_b`, `r3Vert_flip_a`, `cubeFaceAt`, `cubeFaceAtMap`, `r3CornerCube`, `r3CornerCube_obj`, `r3CornerCube_map_mapCubeFunctor`, `r3CornerCube_faceMap_c_mapCubeFunctor`, `r3CornerCube_faceMap_b_mapCubeFunctor`, `r3CornerCube_faceMap_a_mapCubeFunctor`, `r3FullEquiv`, `r3FullEquiv_apply_c`, `r3FullEquiv_apply_notMem` …

**Literature-linked results**

- *theorem, close match* — Triple mapping-cone decomposition of cubes and simultaneous Gaussian-elimination homotopy equivalence for Reidemeister III. (3 declarations; Bar-Natan 2002; Bar-Natan 2005)

**Sources**: [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*


### Cube Splitting and Corner Isomorphisms for Reidemeister III

`PaperLib.KnotTheory.Khovanov.Reidemeister.R3Cube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/R3Cube.lean) · 17 public theorems · 19 definitions · 1,489 lines

This module provides the cube-level infrastructure connecting the local tangle combinatorics of `R3Tangle` / `R3LoopCorner` with the algebraic triple-cone contraction of `R3Algebra`:

- `threeFaceMappingConeIso`: splits an `(m + 3)`-cube complex shifted by `3` into the triple mapping cone `mappingCone (twoFaceDoubleConeMap (F.cubeFaceMapAt (Fin.last (m + 2))))`.
- `mapCubeFunctor`, `mapCubeFunctorCubeComplexIso`: reindexes a cube functor along any crossing bijection `e : Fin n ≃ Fin m'`.
- `r3Cube`, `r3CornerCube`, `r3Sub`: reindexed `(m + 3)`-cubes for `D` (`isDp = false`) and `D.reidemeisterThree c` (`isDp = true`), placing the three R3 triangle crossings at the last three coordinates in the order prescribed by `r3CrossPerm`.
- `r3CornerNatIso`, `r3CornerNatIso_edge_comm`, `r3CornerNatIso_trans`, `r3CornerNatIso_refl`: unified natural isomorphisms between loop-free corners and their saddle-commutation laws.
- `r3LoopBiprodIso`, `r3Edge_comp_projEps_eq_cornerNat`, `r3InclOne_comp_edge_eq_cornerNat`: direct-sum splitting `B01 ≅ B00 ⊞ B11` at the unique internal-loop corner and its contraction identities.

**Public declarations** (extracted from source; the module docstring lists none)

`r3Over`, `r3Over_acyclic`, `r3Equiv`, `r3Cube`, `r3CubeComplexIso`, `r3Sub`, `r3Sub_flip_c`, `notMem_r3Sub_flip_c`, `r3Sub_flip_b`, `notMem_r3Sub_flip_b`, `r3Sub_flip_a`, `notMem_r3Sub_flip_a`, `r3CornerObjIso`, `r3CornerNatIso`, `r3CornerNatIso_edge_comm`, `r3CornerNatIso_trans`, `r3CornerNatIso_refl`, `r3LoopProjEpsNat`, `r3LoopInclEpsNat`, `r3LoopProjOneNat`, `r3LoopInclOneNat`, `r3LoopBiprodIso`, `r3LoopBiprodIso_hom_fst`, `biprod_inr_r3LoopBiprodIso_inv`, `r3Edge_comp_projEps_eq_cornerNat`, `r3InclOne_comp_edge_eq_cornerNat`, `faceMap_c_eq`, `faceMap_b_eq`, `faceMap_a_eq`

**Literature-linked results**

- *theorem, close match* — Reindexed R3 resolution cubes, corner natural isomorphisms, and naturality of loop-corner delooping. (4 declarations; Bar-Natan 2002; Bar-Natan 2005)

**Sources**: [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*


### Loop Corner Combinatorics for Reidemeister III Invariance

`PaperLib.KnotTheory.Khovanov.Reidemeister.R3LoopCorner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/R3LoopCorner.lean) · 11 public theorems · 3 definitions · 670 lines

This module handles the unique closed internal loop corner `B01` of the Reidemeister III local tangle, building the resolved-circle bijection `tangleLoopResolvedCircleEquiv` to `s_base ⊕ Unit` together with its exterior saddle commutation and the `projEpsLinear` / `inclOneLinear` clasp identities needed by `R3Algebra.r3RightContractionIso` and `R3Algebra.r3LeftContractionIso`.

**Public declarations** (extracted from source; the module docstring lists none)

`tangleLoopCrossingCircleEquiv`, `tangleLoopResolvedCircleEquiv`, `tangleLoopResolvedCircleEquiv_inl_outside`, `tangleLoopResolvedCircleEquiv_inl_extHalf`, `tangleLoopResolvedCircleEquiv_inl_loopRep`, `tangleLoopResolvedCircleEquiv_inr`, `tangleLoopResolvedCircleEquiv_symm_inl_inl_outside`, `tangleLoopResolvedCircleEquiv_symm_inl_inl_extHalf`, `tangleLoopResolvedCircleEquiv_symm_inl_inr`, `loop_resolvedCircle_cases`, `tangleLoopResolvedCircleEquiv_resolutionEdgeMap_exterior`, `projEpsLinear_comp_reindex_tangleLoop_resolutionEdgeMap`, `resolutionEdgeMap_comp_reindex_tangleLoop_symm_inclOne`

**Literature-linked results**

- *theorem, close match* — Global resolved-circle decomposition and local delooping maps at the internal loop corner of an R3 triangle. (3 declarations; Bar-Natan 2002; Bar-Natan 2005)

**Sources**: [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*


### Local Tangle Combinatorics for Reidemeister III Invariance

`PaperLib.KnotTheory.Khovanov.Reidemeister.R3Tangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/R3Tangle.lean) · 59 public theorems · 27 definitions · 1,155 lines

This module develops the finite 12-slot combinatorics and circle-set equivalences for the braid form of the third Reidemeister move (`σ₁ σ₂ σ₁ ↦ σ₂ σ₁ σ₂`, `TauCeti.PDCode.reidemeisterThree`):

- `Sm3`: a computable triple of Booleans representing local smoothing choices or over-pair indicators at the three triangle crossings.
- `r3ExtSlot`, `r3IntArc`, `r3PortOf`, `r3PortMatch`, `r3LoopFree`: finite 12-slot boundary-port matching and loop detection for the 3-crossing tangle before (`isDp = false`) and after (`isDp = true`) the move.
- `r3CrossPerm`, `r3CornerSm`, `r3TIso`: for each of the 6 acyclic over-pair triples, explicit permutations of the 3 triangle crossings placing the loop corner at `B01` and aligning the remaining 5 corners with `R3Algebra.r3RightContractionIso` (`r3TIso = true`) or `R3Algebra.r3LeftContractionIso` (`r3TIso = false`).
- `tangleResolvedCircleEquiv`: unified resolved-circle bijection between ANY two loop-free smoothings of `D` or `D.reidemeisterThree c` sharing the same exterior state and boundary-port matching.
- `tangleResolvedCircleEquiv_resolutionEdgeMap`: generic saddle-commutation theorem showing that any pair of loop-free single-crossing edges with matching boundary-port bijections intertwine their Khovanov saddle maps `resolutionEdgeMap` (covers both exterior cube edges and all interior Bar-Natan square/corner equations uniformly).
- `tangleLoopResolvedCircleEquiv`: resolved-circle bijection from the unique loop corner `B01` to `base ⊕ Unit`, together with its split-projection (`projEpsLinear`) and merge-inclusion (`inclOneLinear`) identities.

**Public declarations** (extracted from source; the module docstring lists none)

`Sm3`, `Sm3.apply`, `Sm3.ofFn`, `Sm3.apply_ofFn`, `r3SlotSm`, `r3SlotSm_eq_slotSmoothing`, `r3ExtSlot`, `r3ExtSlot_true_eq`, `r3ExtIdx`, `r3IntArc`, `r3Walk`, `r3PortOf`, `r3PortMatch`, `r3LoopFree`, `r3LoopSm`, `r3Acyclic`, `r3TIso`, `r3PosToOrig`, `r3OrigToPos`, `r3CrossPerm`, `r3CornerSm`, `Sm3.ext`, `r3Acyclic_of_imp`, `r3CrossPerm_apply`, `r3CornerSm_apply`, `r3ExtSlot_injective`, `r3ExtIdx_r3ExtSlot`, `r3ExtIdx_eq_some_iff`, `r3ExtIdx_none_iff_intArc_isSome`, `r3IntArc_symm`, `r3PortOf_r3SlotSm`, `r3PortOf_intArc`, `r3PortOf_extSlot`, `r3PortMatch_involutive`, `r3Walk_extSlot`, `r3PortOf_eq_some_of_loopFree`, `r3PortOf_loopRep`, `r3LoopSlot_connected`, `r3Corner_B01_eq_loopSm`, `r3Corner_loopFree_nonB01` …

**Literature-linked results**

- *theorem, close match* — Finite combinatorics of port matchings and internal loop corners for the six-boundary Reidemeister III tangle. (4 declarations; Bar-Natan 2002; Bar-Natan 2005)

**Sources**: [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*


### Two-Crossing Squares and 2×2 Clasp Contraction for Khovanov Homology

`PaperLib.KnotTheory.Khovanov.Reidemeister.TwoCrossingSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Reidemeister/TwoCrossingSquare.lean) · 9 public theorems · 7 definitions · 769 lines

This module decomposes the unnormalized Khovanov bracket along two crossings `(c, d)` of a planar PD-code as an iterated mapping cone of a strictly commutative square of cube complexes, proves the face-level merge golden identity along the `01 → 11` edge, and establishes Bar-Natan's 2×2 clasp-square contraction via `squareContractionHomotopyEquiv`.

**Main definitions**

- `PaperLib.KhovanovReidemeister.twoCrossingFaceSaddle`: the saddle natural transformation along `c` restricted to the `d`-face `t` of a planar diagram with `n + 2` crossings.
- `PaperLib.KhovanovReidemeister.twoCrossingMappingConeIso`: identification of the iterated mapping cone of the 2×2 cube square at `(c, d)` with `⟦D⟧ʲ⟦2⟧`.
- `PaperLib.KhovanovReidemeister.claspSquareHomotopyEquiv`: explicit homotopy equivalence `⟦D⟧ʲ⟦2⟧ ≃ ⟦D_target⟧ʲ⁻¹⟦1⟧` for any contractible 2×2 clasp square.
- `PaperLib.KhovanovReidemeister.bracketHomotopyIsoOfClaspSquare`, `PaperLib.KhovanovReidemeister.bracketHomotopyIsoOfClaspEq`: homotopy category isomorphisms `⟦D⟧ʲ⟦1⟧ ≅ ⟦D_target⟧ʲ⁻¹` for contractible 2×2 clasp squares.

**Main results**

- `PaperLib.KhovanovReidemeister.twoCrossingSquare_comm`: strict commutativity of the 2×2 cube square at `(c, d)`.
- `PaperLib.KhovanovReidemeister.inclOne_comp_conjugatedTwoCrossingFaceSaddle_eq_id`: cube-level merge golden identity along the `01 → 11` face edge of a 2×2 square.

**Literature-linked results**

- *theorem, close match* — Double mapping-cone decomposition for two crossings and abstract Reidemeister II bigon contraction. (2 declarations; Bar-Natan 2002; Bar-Natan 2005)

**Sources**: [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*


### Invariance of Khovanov Homology Under First Reidemeister Moves

`PaperLib.KnotTheory.Khovanov.ReidemeisterOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/ReidemeisterOne.lean) · 17 public theorems · 21 definitions · 949 lines

Explicit chain homotopy equivalences of normalized Khovanov cochain complexes and induced isomorphisms on Khovanov cohomology and graded Euler characteristics over every commutative ring under positive and negative first Reidemeister moves on diagram arcs and on isolated crossing-free circles.

**Main declarations**

- `OrientedPDCode.positiveCrossingCount_reidemeisterOne`, `negativeCrossingCount_reidemeisterOne`, `positiveCrossingCount_adjoinKink`, `negativeCrossingCount_adjoinKink`, `isPlanar_reidemeisterOne_iff`, `isPlanar_adjoinKink_iff`: crossing counts and planarity under first Reidemeister moves.
- `OrientedPDCode.khovanovComplexReidemeisterOneHomotopyEquiv`, `khovanovHomologyReidemeisterOneIso`, `khovanovHomologyReidemeisterOneEquiv`, `khovanovEulerChar_reidemeisterOne`: arc kink homotopy equivalence, cohomology isomorphisms, and graded Euler characteristic invariance.
- `OrientedPDCode.khovanovComplexAdjoinKinkHomotopyEquiv`, `khovanovHomologyAdjoinKinkIso`, `khovanovHomologyAdjoinKinkEquiv`, `khovanovHomologyAdjoinKinkBiprodIso`, `khovanovEulerChar_adjoinKink`: isolated kink homotopy equivalence, biproduct splitting, and graded Euler characteristic invariance.
- `nontrivial_khovanovHomology_adjoinKink_empty`, `nontrivial_khovanovHomology_arcKink`: integral non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Explicit Gaussian-elimination chain homotopy equivalence and bigraded cohomology invariance under Reidemeister I kink addition/removal. (6 declarations; Khovanov 2000; Bar-Natan 2002)

**Sources**: [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Bar-Natan 2002](https://doi.org/10.2140/agt.2002.2.337), *On Khovanov's categorification of the Jones polynomial*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*


### Normalized Oriented Skein Triangles and Long Exact Sequences

`PaperLib.KnotTheory.Khovanov.Skein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/Skein.lean) · 52 public theorems · 25 definitions · 922 lines

At a crossing $c$ of an $(n + 1)$-crossing planar oriented PD-code $D$, partitioning the cube of resolutions into its $A$- and $B$-faces identifies $\llbracket D \rrbracket^k[1]$ with the mapping cone of $\llbracket D_{0, A} \rrbracket^k \to \llbracket D_{0, B} \rrbracket^{k - 1}$. Equipping $D$, $D_A$, and $D_B$ with orientations shifts cochain and quantum degrees when comparing normalized Khovanov complexes and cohomology, both for arbitrary `PDCode.ResolutionEquiv` and for literal underlying resolutions (`PDCode.ResolutionEquiv.ofEq`).

**Main declarations**

- `TauCeti.OrientedPDCode.resolveOrientedCrossing`: canonical oriented Seifert-smoothing resolution of $D$ at crossing $c$, preserving half-edge orientations on the remaining crossings.
- `TauCeti.OrientedPDCode.skeinCochainShiftA`, `TauCeti.OrientedPDCode.skeinQuantumShiftA`, `TauCeti.OrientedPDCode.skeinCochainShiftB`, `TauCeti.OrientedPDCode.skeinQuantumShiftB`: normalized cochain and quantum shifts comparing $D$ with $D_A$ and $D_B$.
- `TauCeti.OrientedPDCode.khovanovSkeinSaddleMap`, `TauCeti.OrientedPDCode.khovanovSkeinTriangle`, `TauCeti.OrientedPDCode.khovanovSkeinMappingConeIso`, `TauCeti.OrientedPDCode.khovanovSkeinTriangle_distinguished`: normalized saddle map, mapping-cone isomorphism, and distinguished skein triangle in $K(\mathrm{Mod}_R)$.
- `TauCeti.OrientedPDCode.khovanovSkeinInr`, `TauCeti.OrientedPDCode.khovanovSkeinProj`, `TauCeti.OrientedPDCode.khovanovSkeinConnecting`, `exact_khovanovSkein_at_D`, `exact_khovanovSkein_at_DA`, `exact_khovanovSkein_at_DB`: normalized cohomology LES.
- `TauCeti.OrientedPDCode.finrank_khovanovHomology_le_add_skein`: rank subadditivity over fields.
- `TauCeti.OrientedPDCode.nontrivial_khovanovHomology_positiveKink_rat`: non-vacuity witness showing $\dim_{\mathbb{Q}} \mathrm{Kh}^{0, -1}(\mathrm{positiveKink}; \mathbb{Q}) = 1$.

**Literature-linked results**

- *theorem, exact match* — Defines the Khovanov saddle map and distinguished skein triangle in the category of cochain complexes. (2 declarations; Bar-Natan 2005; Khovanov 2000)
- *theorem, exact match* — Mapping-cone isomorphism for crossing resolutions, exactness of the Khovanov skein cohomology sequence, and Betti triangle inequality. (6 declarations; Bar-Natan 2005; Khovanov 2000)

**Sources**: [Bar-Natan 2005](https://doi.org/10.2140/gt.2005.9.1443), *Khovanov's homology for tangles and cobordisms*; [Khovanov 2000](https://doi.org/10.1215/s0012-7094-00-10131-7), *A categorification of the Jones polynomial*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Existence of Homotopy-Coherent Spatial Refinements and General Non-Degeneracy

`PaperLib.KnotTheory.Khovanov.SpatialRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Khovanov/SpatialRefinement.lean) · 6 public theorems · 12 definitions · 1,444 lines

This module proves the Lawson–Lipshitz–Sarkar spatial refinement existence theorem (Lawson–Lipshitz–Sarkar 2020, Prop. 5.22) unconditionally under standard Lean axioms: every `3`-cube coherent Burnside cube functor `F : BurnsideCubeFunctor n` admits a `k`-dimensional homotopy-coherent spatial refinement `SpatialRefinement F k` for every `k ≥ max 1 n`.

**Main results**

- `PaperLib.KhovanovHomotopy.nonempty_spatialRefinement`: existence of `SpatialRefinement F k` for every `3`-cube coherent `F : BurnsideCubeFunctor n` and every `k ≥ max 1 n`.
- `PaperLib.KhovanovHomotopy.boxRealizationSpectrum_eq_hocolimSpectrum`: for every `3`-cube coherent `F`, `boxRealizationSpectrum F shift` equals `hocolimSpectrum R shift` for an `(n + 2)`-dimensional spatial refinement `R`.
- `PaperLib.KhovanovHomotopy.hocolimSpace_topCell_ne_basepoint`, `PaperLib.KhovanovHomotopy.hocolimSpace_topCell_ne_of_ne`: universal non-collapse and separation of top-vertex cells in `hocolimSpace R` for arbitrary cube dimension `n`.
- `PaperLib.KhovanovHomotopy.boxRealizationSpectrum_topCell_nondegenerate`, `PaperLib.KhovanovHomotopy.boxRealizationSpectrum_topCell_nontrivial_of_two`: unconditional non-degeneracy of `boxRealizationSpectrum F shift` for every `3`-cube coherent `F` of arbitrary dimension `n`.

**Literature-linked results**

- *theorem, exact match* — Lawson-Lipshitz-Sarkar Prop. 5.22: every 3-cube coherent Burnside cube functor of dimension n admits a k-dimensional spatial refinement for k >= max 1 n, ensuring boxRealizationSpectrum equals hocolimSpectrum and separates top-vertex cells. (4 declarations; Lawson, Lipshitz & Sarkar 2020)

**Sources**: [Lawson, Lipshitz & Sarkar 2020](https://doi.org/10.2140/gt.2020.24.623), *Khovanov homotopy type, Burnside category and products*; [Lipshitz & Sarkar 2014](https://doi.org/10.1090/s0894-0347-2014-00785-2), *A Khovanov stable homotopy type*; [Vogt 1973](https://doi.org/10.1007/bf01219090), *Homotopy limits and colimits*


