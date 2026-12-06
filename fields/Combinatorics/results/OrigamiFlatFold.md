# Origami Flat Fold

Area `PaperLib.Combinatorics.OrigamiFlatFold` of DeepMind's PaperLib: 10 modules, 460 public theorems, 115 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 161 | Flat-Foldable Origami: Mountain--Valley Assignments, Maekawa--Justin, and Kawasaki--Justin |
| `CrimpInsert` | 38 | Flat-Foldable Single-Vertex Origami: Crimp Reduction and Insertion |
| `CrimpRestack` | 3 | Flat-Foldable Single-Vertex Origami: 3-Bucket Restacking and Exact Crimp Equivalence |
| `FaceFlip` | 55 | Face-Flip Markov Chains on Origami MV Assignments and Lazy Hypercube Mixing |
| `MiuraOri` | 48 | Miura-Ori Flat-Foldability, Face-Flip Dynamics, and Height-Function Isomorphism |
| `SingleVertex` | 35 | Flat-Foldable Single-Vertex Origami: Geometric Layering, Symmetries, and Local Minima |
| `SingleVertexBounds` | 22 | Flat-Foldable Single-Vertex Origami: Equal-Angle Runs, Maekawa, and Universal Bounds |
| `SingleVertexRecurrence` | 23 | Flat-Foldable Single-Vertex Origami: Equal-Angle Run Recurrences |
| `StampGrid` | 58 | Postage-Stamp Grid Crease Patterns and Non-Crossing Flat Layerings |
| `TriangleLattice` | 17 | Triangle-Lattice Origami Crease Patterns and the Face-Flip Mixing Conjecture |

### Flat-Foldable Origami: Mountain--Valley Assignments, Maekawa--Justin, and Kawasaki--Justin

`PaperLib.Combinatorics.OrigamiFlatFold.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrigamiFlatFold/Basic.lean) · 161 public theorems · 39 definitions · 1,098 lines

Foundational combinatorics and algebra of flat-foldable origami around a vertex: crease signs and MV assignments, Maekawa--Justin (`M - V = ±2`) and Jan Siwanowicz's flat-polygon angle sum, degree-4 structure, cyclic indexing/subwords, sector angle sequences, the Kawasaki--Justin ant-walk theorem, and interval crossing.

**Main declarations**

- `CreaseSign`, `CreaseSign.toInt`, `CreaseSign.flip`, `MVAssignment`, `MVAssignment.flip`, `MVAssignment.mvDiff`, `MVAssignment.valleyFinsetEquiv`, `MVAssignment.card_mvDiff_eq_zero_fin`, `MVAssignment.card_mvDiff_eq_toInt_fin`.
- `MVAssignment.IsPointingUp`, `MVAssignment.IsPointingDown`, `MVAssignment.SatisfiesMaekawa`, `MVAssignment.card_satisfiesMaekawa_eq_two_mul_choose`, `MVAssignment.fourthMaekawaSign`, `MVAssignment.SatisfiesSiwanowiczAngleSum`, `MVAssignment.satisfiesMaekawa_iff_exists_siwanowiczAngleSum`.
- `cyclicSucc`, `cyclicPred`, `cyclicSuccEquiv`, `cyclicSubwordFinset`, `SatisfiesKawasaki`, `foldedCreasePos`, `IsAntWalkPosition`, `IsLocallyFlatFoldable`, `isLocallyFlatFoldable_iff_satisfiesKawasaki`, `IntervalsCross`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.Basic (Flat-Foldable Origami: Mountain-Valley Assignments, Maekawa-Justin, and Kawasaki-Justin). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.Basic (Flat-Foldable Origami: Mountain-Valley Assignments, Maekawa-Justin, and Kawasaki-Justin). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.Basic (Flat-Foldable Origami: Mountain-Valley Assignments, Maekawa-Justin, and Kawasaki-Justin). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.Basic (Flat-Foldable Origami: Mountain-Valley Assignments, Maekawa-Justin, and Kawasaki-Justin). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.Basic (Flat-Foldable Origami: Mountain-Valley Assignments, Maekawa-Justin, and Kawasaki-Justin). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.Basic (Flat-Foldable Origami: Mountain-Valley Assignments, Maekawa-Justin, and Kawasaki-Justin). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.Basic (Flat-Foldable Origami: Mountain-Valley Assignments, Maekawa-Justin, and Kawasaki-Justin). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.Basic (Flat-Foldable Origami: Mountain-Valley Assignments, Maekawa-Justin, and Kawasaki-Justin). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- … 3 more in `data/results.jsonl.gz`

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Koehler 1968](https://doi.org/10.1016/s0021-9800(68)80048-1), *Folding a strip of stamps*; [Feng, Peng, Zang et al. 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103947), *Rigid foldability and mountain-valley crease assignments of square-twist origami pattern*; [Luby, Randall & Sinclair 2001](https://doi.org/10.1137/s0097539799360355), *Markov Chain Algorithms for Planar Lattice Structures*


### Flat-Foldable Single-Vertex Origami: Crimp Reduction and Insertion

`PaperLib.Combinatorics.OrigamiFlatFold.CrimpInsert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrigamiFlatFold/CrimpInsert.lean) · 38 public theorems · 7 definitions · 814 lines

Crimp reduction at a weak local minimum sector (shrinking a `2 * n`-sector vertex to `2 * (n - 1)` sectors by merging sectors `0, 1, 2` into `α 0 - α 1 + α 2` and deleting opposite-sign creases `1` and `2`), algebraic preservation of folded crease positions, Kawasaki--Justin, positivity, and Maekawa--Justin, and the forward crimp-insertion theorem (`isFoldableFlatVertex_of_crimpAtOne` and `isFoldableFlatVertex_of_crimp`).

**Main declarations**

- `crimpKeepIdx`, `crimpAnglesAtOne`, `crimpMVAtOne`, `crimpAngles`, `crimpMV`.
- `foldedCreasePos_crimpAnglesAtOne`, `alternatingAngleSum_crimpAnglesAtOne`, `satisfiesKawasaki_crimpAnglesAtOne`, `satisfiesKawasaki_crimpAngles`, `isPositiveAngleSeq_crimpAnglesAtOne`, `isPositiveAngleSeq_crimpAngles`, `mvDiff_crimpMVAtOne`, `satisfiesMaekawa_crimpMVAtOne_iff`, `mvDiff_crimpMV`, `satisfiesMaekawa_crimpMV_iff`.
- `isFoldableFlatVertex_of_crimpAtOne`, `isFoldableFlatVertex_of_crimp`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.CrimpInsert (Flat-Foldable Single-Vertex Origami: Crimp Reduction and Insertion). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.CrimpInsert (Flat-Foldable Single-Vertex Origami: Crimp Reduction and Insertion). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.CrimpInsert (Flat-Foldable Single-Vertex Origami: Crimp Reduction and Insertion). (8 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Koehler 1968](https://doi.org/10.1016/s0021-9800(68)80048-1), *Folding a strip of stamps*; [Feng, Peng, Zang et al. 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103947), *Rigid foldability and mountain-valley crease assignments of square-twist origami pattern*; [Luby, Randall & Sinclair 2001](https://doi.org/10.1137/s0097539799360355), *Markov Chain Algorithms for Planar Lattice Structures*


### Flat-Foldable Single-Vertex Origami: 3-Bucket Restacking and Exact Crimp Equivalence

`PaperLib.Combinatorics.OrigamiFlatFold.CrimpRestack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrigamiFlatFold/CrimpRestack.lean) · 3 public theorems · 0 definitions · 991 lines

Backward 3-bucket lexicographic restacking proving that every flat-foldable single-vertex layering crimps cleanly at any weak local minimum sector with opposite bounding crease signs, yielding the exact equivalences `isFoldableFlatVertex_iff_crimpAtOne` and `isFoldableFlatVertex_iff_crimp`.

**Main declarations**

- `isFoldableFlatVertex_to_crimpAtOne`, `isFoldableFlatVertex_iff_crimpAtOne`, `isFoldableFlatVertex_iff_crimp`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.CrimpRestack (Flat-Foldable Single-Vertex Origami: 3-Bucket Restacking and Exact Crimp Equivalence). (3 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Koehler 1968](https://doi.org/10.1016/s0021-9800(68)80048-1), *Folding a strip of stamps*; [Feng, Peng, Zang et al. 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103947), *Rigid foldability and mountain-valley crease assignments of square-twist origami pattern*; [Luby, Randall & Sinclair 2001](https://doi.org/10.1137/s0097539799360355), *Markov Chain Algorithms for Planar Lattice Structures*


### Face-Flip Markov Chains on Origami MV Assignments and Lazy Hypercube Mixing

`PaperLib.Combinatorics.OrigamiFlatFold.FaceFlip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrigamiFlatFold/FaceFlip.lean) · 55 public theorems · 11 definitions · 1,247 lines

Flags: 4 formalization caveats

This module develops the face-flip involution, flippable faces, the origami flip graph, and the lazy face-flip Markov chain on constrained mountain--valley (MV) assignments, together with the coordinate-flip lazy random walk on the Boolean hypercube `{0, 1}^d` and an explicit coupon-collector Hamming-distance coupling bound:

1. **Face-flip involution, flip graph, and face-flip Markov chain (`OrigamiFlatFold`)**:
- `OrigamiFlatFold.faceFlip`: sign-reversing involution on `MVAssignment E` supported on the boundary crease finset `boundary F₀` of a face `F₀ : F`.
- `OrigamiFlatFold.IsFlippableFace`, `OrigamiFlatFold.origamiFlipGraph`: flippability predicate and simple graph of valid MV assignments `Subtype P` connected by single face flips.
- `OrigamiFlatFold.faceFlipStep`, `OrigamiFlatFold.faceFlipMatrix`: involutive proposal step on `Subtype P` and lazy face-flip transition matrix, with symmetry, row-stochasticity, diagonal laziness `1 / 2 ≤ faceFlipMatrix P boundary σ σ`, detailed balance and stationarity for `uniformDist (Subtype P)`, off-diagonal formulas, and a concrete two-crease witness `OrigamiFlatFold.witness_origamiFlipGraph_two_creases`.
2. **Coordinate-flip lazy hypercube walk and coupling bound (`ProbabilityTheory`)**:
- `ProbabilityTheory.flipBoolAt`, `ProbabilityTheory.coordFlipLazyMatrix`: single-coordinate Boolean flip and lazy hypercube transition matrix on `Fin d → Bool` with parameter `n` (staying put with probability `1 - d / (2 * n)` and flipping each coordinate with probability `1 / (2 * n)`).
- Symmetry, row-stochasticity, detailed balance, stationarity for `uniformDist (Fin d → Bool)`, diagonal laziness `1 / 2 ≤ M u u`, and primitivity for `0 < n` and `d ≤ n`.
- `ProbabilityTheory.coordFlipCouplingMatrix`: explicit synchronous/anti-synchronous coupling on `(Fin d → Bool) × (Fin d → Bool)` contracting expected Hamming distance by `(1 - 1 / n)` per step, yielding `tvDistVec_coordFlipLazyMatrix_pow_le`, `maxTvDist_coordFlipLazyMatrix_pow_le`, `mixingTime_coordFlipLazyMatrix_le_of_le`, `mixingTime_coordFlipLazyMatrix_quarter_le` (`≤ 5 * n * Real.log n` for `2 ≤ n`), and the concrete witness `ProbabilityTheory.witness_coordFlipLazyMatrix_two_four` for `n = 4, d = 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`faceFlip`, `IsFlippableFace`, `origamiFlipGraph`, `faceFlipStep`, `faceFlipStep_faceFlipStep`, `faceFlipMatrix`, `isSymm_faceFlipMatrix`, `isStochasticMatrix_faceFlipMatrix`, `half_le_diag_faceFlipMatrix`, `isReversibleMeasure_faceFlipMatrix_uniformDist`, `isStationaryMeasure_faceFlipMatrix_uniformDist`, `faceFlipMatrix_apply_of_ne`, `faceFlipMatrix_apply_of_adj_inj`, `witness_origamiFlipGraph_two_creases`, `flipBoolAt`, `coordFlipLazyMatrix`, `isSymm_coordFlipLazyMatrix`, `isStochasticMatrix_coordFlipLazyMatrix`, `half_le_diag_coordFlipLazyMatrix`, `isReversibleMeasure_coordFlipLazyMatrix`, `isStationaryMeasure_coordFlipLazyMatrix`, `isPrimitive_coordFlipLazyMatrix`, `coupledFlipStep1`, `coupledFlipStep2`, `coordFlipCouplingMatrix`, `tvDistVec_coordFlipLazyMatrix_pow_le`, `maxTvDist_coordFlipLazyMatrix_pow_le`, `mixingTime_coordFlipLazyMatrix_le_of_le`, `mixingTime_coordFlipLazyMatrix_quarter_le`, `witness_coordFlipLazyMatrix_two_four`

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.FaceFlip (Face-Flip Markov Chains on Origami MV Assignments and Lazy Hypercube Mixing). (15 declarations; Luby, Randall & Sinclair 2001; Koehler 1968; Feng, Peng, Zang et al. 2020)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.FaceFlip (Face-Flip Markov Chains on Origami MV Assignments and Lazy Hypercube Mixing). (15 declarations; Luby, Randall & Sinclair 2001; Koehler 1968; Feng, Peng, Zang et al. 2020)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.FaceFlip (Face-Flip Markov Chains on Origami MV Assignments and Lazy Hypercube Mixing). (15 declarations; Luby, Randall & Sinclair 2001; Koehler 1968; Feng, Peng, Zang et al. 2020)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.FaceFlip (Face-Flip Markov Chains on Origami MV Assignments and Lazy Hypercube Mixing). (10 declarations; Luby, Randall & Sinclair 2001; Koehler 1968; Feng, Peng, Zang et al. 2020)

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Luby, Randall & Sinclair 2001](https://doi.org/10.1137/s0097539799360355), *Markov Chain Algorithms for Planar Lattice Structures*; [Koehler 1968](https://doi.org/10.1016/s0021-9800(68)80048-1), *Folding a strip of stamps*; [Feng, Peng, Zang et al. 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103947), *Rigid foldability and mountain-valley crease assignments of square-twist origami pattern*


### Miura-Ori Flat-Foldability, Face-Flip Dynamics, and Height-Function Isomorphism

`PaperLib.Combinatorics.OrigamiFlatFold.MiuraOri` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrigamiFlatFold/MiuraOri.lean) · 48 public theorems · 15 definitions · 1,321 lines

Local flat-foldability of Miura-ori degree-4 vertices with alternating complementary sector angles, angle-invariance and the 4-cycle integer sign characterization on rectangular grids, single-face flip operations and the Miura-ori flip graph, the Ginepro--Hull bijection to origin-normalized rectangular-grid height functions, the flip-graph isomorphism onto `Combinatorics.Grid.heightFlipGraph` and `Combinatorics.Grid.recoloringQuotientGraph` for `2 ≤ m ∧ 2 ≤ n` or `m * n ≤ 2`, connectedness and exact shortest-path median-dispersion metric, and the non-isomorphic `1 × 3` strip counterexample.

**Public declarations** (extracted from source; the module docstring lists none)

`miuraVertexAngles`, `isPositiveAngleSeq_miuraVertexAngles`, `satisfiesKawasaki_miuraVertexAngles`, `miuraRealVertexAngles`, `isPositiveAngleSeq_miuraRealVertexAngles`, `satisfiesKawasaki_miuraRealVertexAngles`, `isFoldableFlatVertex_miuraEven_iff`, `isFoldableFlatVertex_miuraOdd_iff`, `IsLocallyFlatFoldableMiuraOri`, `isLocallyFlatFoldableMiuraOri_iff_cycle_eq`, `isLocallyFlatFoldableMiuraOri_congr_angles`, `isLocallyFlatFoldableMiuraOri_congr_real_angles`, `IsIncidentCrease`, `miuraOriFlipAt`, `miuraOriFlipAt_involutive`, `miuraOrigamiFlipGraph`, `heightFnToMiuraMV`, `heightFnToMiuraMV_toInt_horiz`, `heightFnToMiuraMV_toInt_vert`, `isLocallyFlatFoldableMiuraOri_heightFnToMiuraMV`, `miuraOriToHeightFn`, `miuraOriToHeightFn_horiz`, `miuraOriToHeightFn_vert`, `miuraOriEquivHeightFn`, `miuraOrigamiFlipGraphIsoHeightGraph`, `miuraOrigamiFlipGraphIsoRecoloringQuotient`, `miuraOrigamiFlipGraph_connected`, `two_mul_dist_miuraOrigamiFlipGraph`, `dist_miuraOrigamiFlipGraph_eq`, `diam_miuraOrigamiFlipGraph_eq_heightFlipGraph`, `miuraOrigamiFlipGraph_one_three_eq_top`, `degree_miuraOrigamiFlipGraph_one_three`, `diam_miuraOrigamiFlipGraph_one_three`, `diam_heightFlipGraph_one_three`, `degree_heightFlipGraph_one_three_standard`, `not_isomorphic_miuraOrigamiFlipGraph_heightFlipGraph_one_three`

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.MiuraOri (Miura-Ori Flat-Foldability, Face-Flip Dynamics, and Height-Function Isomorphism). (15 declarations; Luby, Randall & Sinclair 2001; Koehler 1968; Feng, Peng, Zang et al. 2020)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.MiuraOri (Miura-Ori Flat-Foldability, Face-Flip Dynamics, and Height-Function Isomorphism). (15 declarations; Luby, Randall & Sinclair 2001; Koehler 1968; Feng, Peng, Zang et al. 2020)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.MiuraOri (Miura-Ori Flat-Foldability, Face-Flip Dynamics, and Height-Function Isomorphism). (15 declarations; Luby, Randall & Sinclair 2001; Koehler 1968; Feng, Peng, Zang et al. 2020)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.MiuraOri (Miura-Ori Flat-Foldability, Face-Flip Dynamics, and Height-Function Isomorphism). (3 declarations; Luby, Randall & Sinclair 2001; Koehler 1968; Feng, Peng, Zang et al. 2020)

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Luby, Randall & Sinclair 2001](https://doi.org/10.1137/s0097539799360355), *Markov Chain Algorithms for Planar Lattice Structures*; [Koehler 1968](https://doi.org/10.1016/s0021-9800(68)80048-1), *Folding a strip of stamps*; [Feng, Peng, Zang et al. 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103947), *Rigid foldability and mountain-valley crease assignments of square-twist origami pattern*


### Flat-Foldable Single-Vertex Origami: Geometric Layering, Symmetries, and Local Minima

`PaperLib.Combinatorics.OrigamiFlatFold.SingleVertex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrigamiFlatFold/SingleVertex.lean) · 35 public theorems · 7 definitions · 706 lines

Intrinsic geometric model of flat-folded single-vertex origami over an arbitrary ordered abelian group `R`, together with flip and cyclic shift symmetries, the degree-2 (`n = 1`) base case, and the strict local minimum crease-sign constraint.

**Main declarations**

- `IsFlatVertexLayering`, `IsFoldableFlatVertex`, `flatVertexFoldCount`, `exists_isFoldableFlatVertex_fin_four`, `exists_not_isFoldableFlatVertex_fin_four`.
- `shiftAngles`, `shiftMV`, `isFlatVertexLayering_flip_iff`, `isFoldableFlatVertex_flip_iff`, `isFlatVertexLayering_shift_one_iff`, `isFoldableFlatVertex_shift_iff`, `flatVertexFoldCount_shift`.
- `isFoldableFlatVertex_one_iff`, `isFoldableFlatVertex_one_iff_satisfiesMaekawa`, `flatVertexFoldCount_one`.
- `IsStrictLocalMin`, `IsWeakLocalMin`, `apply_ne_cyclicSucc_of_isStrictLocalMin`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.SingleVertex (Flat-Foldable Single-Vertex Origami: Geometric Layering, Symmetries, and Local Minima). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.SingleVertex (Flat-Foldable Single-Vertex Origami: Geometric Layering, Symmetries, and Local Minima). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.SingleVertex (Flat-Foldable Single-Vertex Origami: Geometric Layering, Symmetries, and Local Minima). (5 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Koehler 1968](https://doi.org/10.1016/s0021-9800(68)80048-1), *Folding a strip of stamps*; [Feng, Peng, Zang et al. 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103947), *Rigid foldability and mountain-valley crease assignments of square-twist origami pattern*; [Luby, Randall & Sinclair 2001](https://doi.org/10.1137/s0097539799360355), *Markov Chain Algorithms for Planar Lattice Structures*


### Flat-Foldable Single-Vertex Origami: Equal-Angle Runs, Maekawa, and Universal Bounds

`PaperLib.Combinatorics.OrigamiFlatFold.SingleVertexBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrigamiFlatFold/SingleVertexBounds.lean) · 22 public theorems · 2 definitions · 872 lines

Local-minimum equal-angle run definitions and API, non-constancy of creases on local-minimum runs and constant angle sequences, the geometric Maekawa--Justin theorem, characterization and exact count for constant-angle sequences, pointing-up/down symmetry and evenness, and the universal single-vertex counting bounds `2 ^ n ≤ C(α) ≤ 2 * (2 * n).choose (n - 1)`.

**Main declarations**

- `IsLocalMinEqualAngleRun`, `isLocalMinEqualAngleRun_def`, `isLocalMinEqualAngleRun_iff`, `IsLocalMinEqualAngleRun.add_two_le`, `IsLocalMinEqualAngleRun.eq_at`, `IsLocalMinEqualAngleRun.lt_pred`, `IsLocalMinEqualAngleRun.lt_after`, `exists_isLocalMinEqualAngleRun_fin_four`, `exists_not_isLocalMinEqualAngleRun_fin_four`, `isLocalMinEqualAngleRun_shiftToOne`, `isLocalMinEqualAngleRun_zero_iff_isStrictLocalMin`, `IsLocalMinEqualAngleRun.add_three_le_of_satisfiesKawasaki`, `not_all_eq_of_isLocalMinEqualAngleRun`, `exists_ne_cyclicSucc_in_run`, `exists_globalMin_run_of_not_const`.
- `exists_ne_cyclicSucc_of_const`, `satisfiesMaekawa_of_isFoldableFlatVertex`, `isFoldableFlatVertex_const_iff_satisfiesMaekawa`, `flatVertexFoldCount_const`.
- `even_flatVertexFoldCount`, `flatVertexFoldCount_eq_two_mul_pointingUp`, `flatVertexFoldCount_le_two_mul_choose`, `two_pow_le_flatVertexFoldCount`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.SingleVertexBounds (Flat-Foldable Single-Vertex Origami: Equal-Angle Runs, Maekawa, and Universal Bounds). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.SingleVertexBounds (Flat-Foldable Single-Vertex Origami: Equal-Angle Runs, Maekawa, and Universal Bounds). (7 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Koehler 1968](https://doi.org/10.1016/s0021-9800(68)80048-1), *Folding a strip of stamps*; [Feng, Peng, Zang et al. 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103947), *Rigid foldability and mountain-valley crease assignments of square-twist origami pattern*; [Luby, Randall & Sinclair 2001](https://doi.org/10.1137/s0097539799360355), *Markov Chain Algorithms for Planar Lattice Structures*


### Flat-Foldable Single-Vertex Origami: Equal-Angle Run Recurrences

`PaperLib.Combinatorics.OrigamiFlatFold.SingleVertexRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrigamiFlatFold/SingleVertexRecurrence.lean) · 23 public theorems · 9 definitions · 917 lines

Reduced angle sequences for even- and odd-parameter local-minimum equal-angle runs, equal-angle run subword mountain--valley difference constraints (`M - V = 0` for even `k`, `M - V = ±1` for odd `k`), exact recursive counting formulas, and the degree-4 fold-count classification (`C(α) ∈ {4, 6, 8}`).

**Main declarations**

- `reduceEvenRunAnglesAtOne`, `reduceEvenRunAngles`, `reduceOddRunAnglesAtOne`, `reduceOddRunAngles` (with `_def`, `_zero`, `_succ`, positivity, and Kawasaki preservation).
- `subwordMVDiff_of_isLocalMinEqualAngleRun_even`, `subwordMVDiff_of_isLocalMinEqualAngleRun_odd`.
- `flatVertexFoldCount_of_isLocalMinEqualAngleRun_even`, `flatVertexFoldCount_of_isLocalMinEqualAngleRun_odd`, `flatVertexFoldCount_fin_four_mem`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.SingleVertexRecurrence (Flat-Foldable Single-Vertex Origami: Equal-Angle Run Recurrences). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.SingleVertexRecurrence (Flat-Foldable Single-Vertex Origami: Equal-Angle Run Recurrences). (8 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Koehler 1968](https://doi.org/10.1016/s0021-9800(68)80048-1), *Folding a strip of stamps*; [Feng, Peng, Zang et al. 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103947), *Rigid foldability and mountain-valley crease assignments of square-twist origami pattern*; [Luby, Randall & Sinclair 2001](https://doi.org/10.1137/s0097539799360355), *Markov Chain Algorithms for Planar Lattice Structures*


### Postage-Stamp Grid Crease Patterns and Non-Crossing Flat Layerings

`PaperLib.Combinatorics.OrigamiFlatFold.StampGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrigamiFlatFold/StampGrid.lean) · 58 public theorems · 16 definitions · 789 lines

Combinatorial and geometric structure of flat-foldable mountain--valley assignments on an `m × n` postage-stamp grid of equal square stamps: the grid crease graph, local Maekawa--Justin validity and its `2 ^ (m * n - 1)` count, geometric non-crossing stamp layerings `(Fin m × Fin n) ≃ Fin (m * n)`, global flip and transpose symmetries, automatic local Maekawa--Justin validity, and strip counts.

**Main declarations**

- `StampCrease`, `stampCreaseEquivSum`, `card_stampCrease`, `stampVertexMV`.
- `IsLocallyMaekawaGrid`, `locallyMaekawaGridEquiv`, `card_isLocallyMaekawaGrid`, `hull_factored_grid_bound_eq`.
- `RespectsStampCreaseOrder`, `IsStampGridLayering`, `IsFoldableStampGrid`, `stampGridFoldCount`.
- `transposeCrease`, `transposeMV`, `transposeLayerEquiv`, `isStampGridLayering_flip_iff`, `isFoldableStampGrid_flip_iff`, `isStampGridLayering_transpose_iff`, `isFoldableStampGrid_transpose_iff`, `stampGridFoldCount_comm`.
- `isLocallyMaekawaGrid_of_isFoldableStampGrid`, `stampGridFoldCount_le`, `isFoldableStampGrid_one_mul`, `stampGridFoldCount_one_mul`, `stampGridFoldCount_mul_one`, `exists_isFoldableStampGrid_two_two`, `exists_not_isFoldableStampGrid_two_two`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.StampGrid (Postage-Stamp Grid Crease Patterns and Non-Crossing Flat Layerings). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.StampGrid (Postage-Stamp Grid Crease Patterns and Non-Crossing Flat Layerings). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.StampGrid (Postage-Stamp Grid Crease Patterns and Non-Crossing Flat Layerings). (15 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.StampGrid (Postage-Stamp Grid Crease Patterns and Non-Crossing Flat Layerings). (13 declarations; Koehler 1968; Feng, Peng, Zang et al. 2020; Luby, Randall & Sinclair 2001)

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Koehler 1968](https://doi.org/10.1016/s0021-9800(68)80048-1), *Folding a strip of stamps*; [Feng, Peng, Zang et al. 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103947), *Rigid foldability and mountain-valley crease assignments of square-twist origami pattern*; [Luby, Randall & Sinclair 2001](https://doi.org/10.1137/s0097539799360355), *Markov Chain Algorithms for Planar Lattice Structures*


### Triangle-Lattice Origami Crease Patterns and the Face-Flip Mixing Conjecture

`PaperLib.Combinatorics.OrigamiFlatFold.TriangleLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrigamiFlatFold/TriangleLattice.lean) · 17 public theorems · 9 definitions · 408 lines

Flags: states conjecture(s)

Combinatorial and geometric model of the finite $m \times n$ triangle-lattice crease pattern $T_{m,n}$ on a parallelogram domain tiled by $2 m n$ congruent equilateral triangles, together with the canonical formulation of the Hull--Michelen--Yap $O(m n \log(m n))$ face-flip mixing conjecture and unconditional base-case and sharpness theorems under standard Lean axioms.

**Main declarations**

- `OrigamiFlatFold.TriLatticeCrease`, `OrigamiFlatFold.triLatticeCreaseEquivSum`, `OrigamiFlatFold.card_triLatticeCrease`: interior creases of $T_{m,n}$ (horizontal, slanted, and cell-diagonal segments) and exact crease count $(m - 1) n + m (n - 1) + m n$.
- `OrigamiFlatFold.triLatticeVertexMV`, `OrigamiFlatFold.IsLocallyValidTriLattice`, `OrigamiFlatFold.isFoldableFlatVertex_sixty_iff_satisfiesMaekawa`, `OrigamiFlatFold.triLatticeBaseMV`, `OrigamiFlatFold.isLocallyValidTriLattice_triLatticeBaseMV`, `OrigamiFlatFold.nonempty_isLocallyValidTriLattice`: cyclic degree-$6$ interior vertex MV view, local flat-foldability equivalence with Maekawa's condition at equal $60^\circ$ sector angles, and explicit valid striped configuration for every $(m, n)$.
- `OrigamiFlatFold.TriLatticeFace`, `OrigamiFlatFold.card_triLatticeFace`, `OrigamiFlatFold.triLatticeFaceBoundary`: the $2 m n$ equilateral-triangle faces and their interior boundary crease sets.
- `OrigamiFlatFold.card_isLocallyValidTriLattice_one_one`, `OrigamiFlatFold.mixingTime_triLattice_one_one`: exact state count $2$ and $1 / 4$-mixing time $1$ on the $T_{1,1}$ rhombus crease pattern.
- `OrigamiFlatFold.TriangleLatticeMixingConjecture`, `OrigamiFlatFold.TriangleLatticeMixingConjecture.mixingTime_le_sq_faces`, `OrigamiFlatFold.not_exists_const_mixingTime_triLattice_without_two_le`: canonical open conjecture $t_{\mathrm{mix}}(T_{m,n}, 1/4) = O(m n \log(m n))$, conditional polynomial-in-faces bound across all $m, n \ge 1$, and base-threshold sharpness at $(m, n) = (1, 1)$.

**Literature-linked results**

- *conjecture, close match* — Open Hull-Michelen-Yap triangle-lattice face-flip mixing conjecture asserting the existence of an absolute constant C > 0 such that the 1/4-mixing time of the lazy face-flip Markov chain on the m x n triangle lattice is at most C * (m * n) * log(m * n) for all m, n >= 1 with m * n >= 2. (1 declaration; Luby, Randall & Sinclair 2001; Koehler 1968; Feng, Peng, Zang et al. 2020)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.TriangleLattice (Triangle-Lattice Origami Crease Patterns and the Face-Flip Mixing Conjecture). (15 declarations; Luby, Randall & Sinclair 2001; Koehler 1968; Feng, Peng, Zang et al. 2020)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrigamiFlatFold.TriangleLattice (Triangle-Lattice Origami Crease Patterns and the Face-Flip Mixing Conjecture). (2 declarations; Luby, Randall & Sinclair 2001; Koehler 1968; Feng, Peng, Zang et al. 2020)

**Sources**: [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Luby, Randall & Sinclair 2001](https://doi.org/10.1137/s0097539799360355), *Markov Chain Algorithms for Planar Lattice Structures*; [Koehler 1968](https://doi.org/10.1016/s0021-9800(68)80048-1), *Folding a strip of stamps*; [Feng, Peng, Zang et al. 2020](https://doi.org/10.1016/j.mechmachtheory.2020.103947), *Rigid foldability and mountain-valley crease assignments of square-twist origami pattern*


