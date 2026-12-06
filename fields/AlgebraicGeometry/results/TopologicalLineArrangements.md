# Topological Line Arrangements

Area `PaperLib.AlgebraicGeometry.TopologicalLineArrangements` of DeepMind's PaperLib: 14 modules, 399 public theorems, 99 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CellularDecomposition` | 58 | Cellular Decompositions of Surfaces and the Hemi-Octahedron |
| `ChirotopeOrder` | 22 | Rank-3 Chirotope Zero-Loci, Acyclic Reorientation, and Initial Wire Order |
| `ChirotopeSweep` | 2 | Rank-3 Chirotope Sweep and Wiring Diagram Construction |
| `Crossing` | 22 | Crossing Pseudolines and Crossing Pseudoline Arrangements |
| `CsimaSawyer` | 12 | The Csima–Sawyer Theorem for Crossing Pseudoline Arrangements |
| `FolkmanLawrence` | 15 | The Folkman–Lawrence Topological Representation Theorem in Rank 3 |
| `Incidence` | 51 | Projective Incidence Line Arrangements, Multiplicities, and the De Bruijn–Erdős Theorem |
| `KellyMoser` | 22 | Combinatorial Isomorphism and the Kelly–Moser 7-Line Configuration |
| `Melchior` | 50 | Melchior's Inequality, Levi's Triangle Theorem, and the Roberts–Zaslavsky Formula |
| `ProjectiveExamples` | 18 | Projective Orthogonal Line Arrangements, the Fano Plane, and Separation Witnesses |
| `Pseudoline` | 59 | Pseudolines, Topological Line Arrangements, and Projective Realizations |
| `PseudolineInequalities` | 31 | Melchior–Grünbaum Cellulation Existence and Shnurnikov's $t_k$ Inequality for Pseudolines |
| `WiringDiagram` | 27 | Projective Wiring Diagrams and Piecewise-Linear Wire Functions |
| `WiringRealization` | 10 | Projective Crossing Pseudoline Realization of Wiring Diagrams |

### Cellular Decompositions of Surfaces and the Hemi-Octahedron

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.CellularDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/CellularDecomposition.lean) · 58 public theorems · 9 definitions · 927 lines

This module develops vertex degrees and dart-edge double counting on finite Serre graphs, $m$-gon face counts and corner-side decompositions on finite polygonal complexes, closed-surface handshake and Melchior/Levi-weighted Euler--Cauchy identities on polygonal surface models, projective arrangement cellulations of the real projective plane, and the concrete hemi-octahedral cellulation of $\mathbb{RP}^2$ together with negative separation witnesses on standard surface models.

**Main declarations**

- `TauCeti.SerreGraph.vertexDegree`, `TauCeti.SerreGraph.instFiniteGeomEdge`, `TauCeti.SerreGraph.card_dart_eq_two_mul_card_geomEdge`, `TauCeti.SerreGraph.finsum_vertexDegree_eq_card_dart`, `TauCeti.SerreGraph.finsum_vertexDegree_eq_two_mul_card_geomEdge`: vertex degrees and dart/edge handshake identities on Serre graphs.
- `TauCeti.PolygonalComplex.faceCountOfSides`, `TauCeti.PolygonalComplex.card_corner_eq_finsum_sides`, `TauCeti.PolygonalComplex.card_face_eq_sum_faceCountOfSides`, `TauCeti.PolygonalComplex.finsum_sides_eq_sum_mul_faceCountOfSides`: $m$-gon counts and level-set decompositions of face and corner counts.
- `TauCeti.SurfaceModel.card_corner_eq_two_mul_card_geomEdge`, `TauCeti.SurfaceModel.card_corner_eq_card_dart`, `TauCeti.SurfaceModel.finsum_sides_eq_two_mul_card_geomEdge`, `TauCeti.SurfaceModel.finsum_vertexDegree_eq_two_mul_card_geomEdge`, `TauCeti.SurfaceModel.finsum_six_sub_vertexDegree_add_finsum_six_sub_two_mul_sides`, `TauCeti.SurfaceModel.finsum_four_sub_vertexDegree_add_finsum_four_sub_sides`: closed-surface handshake identities and Melchior/Levi-weighted Euler identities.
- `TauCeti.SurfaceModel.IsProjectiveArrangementCellulation`, `TauCeti.SurfaceModel.lineMultiplicity`, `TauCeti.SurfaceModel.vertexCountOfMultiplicity`, `TauCeti.SurfaceModel.card_geomEdge_eq_finsum_lineMultiplicity`, `TauCeti.SurfaceModel.card_face_eq_one_add_finsum_lineMultiplicity_sub_one`, `TauCeti.SurfaceModel.card_geomEdge_add_three_le_three_mul_card_vertex`, `TauCeti.SurfaceModel.card_geomEdge_add_three_eq_three_mul_card_vertex_iff`: projective arrangement cellulations, line multiplicities, cellular face counts, and simplicial triangulation rigidity.
- `TauCeti.SurfaceModel.hemiOctahedron`, `TauCeti.SurfaceModel.isProjectiveArrangementCellulation_hemiOctahedron`, `TauCeti.SurfaceModel.not_isProjectiveArrangementCellulation_projectivePlane`, `TauCeti.SurfaceModel.not_isProjectiveArrangementCellulation_sphere`, `TauCeti.SurfaceModel.not_isProjectiveArrangementCellulation_torus`, `TauCeti.SurfaceModel.not_isProjectiveArrangementCellulation_disc`: the hemi-octahedral cellulation of $\mathbb{RP}^2$ and separation of axioms across the minimal surface models.

**Literature-linked results**

- *theorem, exact match* — Non-orientability and projective arrangement cellulation property of the hemi-octahedron, contrasted with sphere and torus models. (4 declarations; Grünbaum 1972)

**Sources**: [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*


### Rank-3 Chirotope Zero-Loci, Acyclic Reorientation, and Initial Wire Order

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.ChirotopeOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/ChirotopeOrder.lean) · 22 public theorems · 3 definitions · 805 lines

This module develops the 3-element Grassmann–Plücker sign calculus, the chirotope zero-locus characterization of hyperplanes in simple rank-`3` matroids, and the acyclic reorientation and initial bottom-to-top wire ordering of any simple rank-`3` chirotope on `Fin (n + 1)` (`2 ≤ n`) relative to a chosen element `g = Fin.last n` at infinity.

**Main declarations**

- `LineArrangement.chi3`, `LineArrangement.chi3_gp`, `LineArrangement.chi3_gp_zero`, `LineArrangement.chi3_gp_pos_left`: rank-`3` chirotope evaluation and strict 3-term Grassmann–Plücker propagation.
- `LineArrangement.lineSet`, `LineArrangement.lineSet_eq_of_mem`, `LineArrangement.isHyperplane_iff_exists_lineSet`: chirotope zero-locus flats and exact hyperplane characterization for simple rank-`3` chirotopes.
- `LineArrangement.exists_min_of_strictTotalOrderOn`: finite nonempty minimum under any strict total order on a `Finset`.
- `LineArrangement.normalizedSortedChirotope`: reorients and sorts any simple rank-`3` chirotope on `Fin (n + 1)` (`2 ≤ n`) so that `slopeLt` is transitive and invariant under parallelism `parG` and `Fin n`'s standard order agrees with the asymptotic order at $x = -\infty$.
- `LineArrangement.exists_normalizedSortedChirotope_id3`: concrete `Fin 3` non-vacuity witness.

**Literature-linked results**

- *theorem, exact match* — Identification of matroid hyperplanes with chirotope zero-loci and existence of normalized sorted reorientations. (3 declarations; Björner, Las Vergnas, Sturmfels et al. 1999; Folkman & Lawrence 1978)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*


### Rank-3 Chirotope Sweep and Wiring Diagram Construction

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.ChirotopeSweep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/ChirotopeSweep.lean) · 2 public theorems · 0 definitions · 1,373 lines

This module proves the combinatorial core of the rank-`3` Folkman–Lawrence topological representation theorem: every rank-`3` Grassmann–Plücker chirotope `χ₀` on `Fin (n + 1)` (`2 ≤ n`) whose underlying matroid `χ₀.toMatroid` is simple admits a projective wiring diagram `W : LineArrangement.WiringDiagram n`, a ground permutation `eL : Fin (n + 1) ≃ Fin (n + 1)`, and a bijection `eH` from the hyperplanes of `χ₀.toMatroid` onto `W.VertexIndex` preserving point–line incidence.

**Main declarations**

- `LineArrangement.exists_wiringDiagram_of_simple_chirotope`: constructs `(W, eL, eH)` with exact point–line incidence for any simple rank-`3` chirotope on `Fin (n + 1)` (`2 ≤ n`).
- `LineArrangement.exists_wiringDiagram_vectorChirotope_id3`: concrete `Fin 3` non-vacuity witness.

**Literature-linked results**

- *theorem, exact match* — Existence of a combinatorial wiring diagram realizing every simple rank-3 oriented-matroid chirotope. (2 declarations; Folkman & Lawrence 1978; Björner, Las Vergnas, Sturmfels et al. 1999; Goodman 1980)

**Sources**: [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Goodman 1980](https://doi.org/10.1016/0012-365x(80)90096-5), *Proof of a conjecture of Burr, Grünbaum, and Sloane*


### Crossing Pseudolines and Crossing Pseudoline Arrangements

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.Crossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/Crossing.lean) · 22 public theorems · 4 definitions · 589 lines

This module refines topological line arrangements in `PaperLib` by introducing local transverse crossing coordinates (`TopologicalSpace.CrossesAt`) and crossing pseudoline arrangements on spaces homeomorphic to $\mathbb{RP}^2$ (`TopologicalSpace.IsCrossingPseudolineArrangement`).

**Main declarations**

- `TopologicalSpace.CrossesAt`, `TopologicalSpace.crossesAt_def`, `TopologicalSpace.crossesAt_iff`, `TopologicalSpace.CrossesAt.mem_left`, `TopologicalSpace.CrossesAt.mem_right`, `TopologicalSpace.CrossesAt.symm`: local flat-crossing predicate for pairs of subsets at a point and its basic API.
- `TopologicalSpace.not_crossesAt_tangent_axis_parabola`: negative non-crossing witness in $\mathbb{R}^2$ showing that the axis $\{v_1 = 0\}$ and tangent parabola $\{v_1 = v_0^2\}$ do not cross at $0$.
- `Homeomorph.crossesAt_image`, `Homeomorph.crossesAt_image_iff`, `Homeomorph.isCrossingPseudolineArrangement_image`, `Homeomorph.isCrossingPseudolineArrangement_image_iff`: ambient homeomorphism invariance of local crossing and crossing pseudoline arrangements.
- `Projectivization.crossesAt_orthogonalLine`, `Projectivization.isCrossingPseudolineArrangement_image_orthogonalLine`, `TopologicalSpace.isCrossingPseudolineArrangement_image_greatCircleLine`: transverse crossing of distinct straight projective lines in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ and great-circle lines in $\mathbb{RP}^2$.
- `TopologicalSpace.IsCrossingPseudolineArrangement`, `TopologicalSpace.not_isCrossingPseudolineArrangement_of_finite`, `TopologicalSpace.not_isCrossingPseudolineArrangement_fanoArrangement`: crossing pseudoline arrangements on $\mathbb{RP}^2$-homeomorphic carriers and separation from the finite Fano plane arrangement over $\mathbb{F}_2$.

**Literature-linked results**

- *theorem, exact match* — Non-realizability of the Fano plane as a crossing pseudoline arrangement, homeomorphism invariance, and realizability of real projective line arrangements. (4 declarations; Grünbaum 1972; Björner, Las Vergnas, Sturmfels et al. 1999)

**Sources**: [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*; [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*


### The Csima–Sawyer Theorem for Crossing Pseudoline Arrangements

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.CsimaSawyer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/CsimaSawyer.lean) · 12 public theorems · 0 definitions · 317 lines

This module proves the Csima–Sawyer bound (`PaperLib.LineArrangement.csima_sawyer_crossing_pseudoline_bound`) for finite non-pencil crossing pseudoline arrangements not combinatorially isomorphic to the $7$-line Kelly–Moser configuration, derives quantitative ordinary-vertex corollaries, and verifies unconditional base-case and hypothesis-sharpness witnesses, all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.LineArrangement.csima_sawyer_crossing_pseudoline_bound`: asserts $6 |\mathcal{A}| \le 13\, t_2(\mathcal{A})$ for every finite non-pencil crossing pseudoline arrangement $\mathcal{A}$ not combinatorially isomorphic to `LineArrangement.kellyMoserArrangement`.
- `PaperLib.LineArrangement.six_mul_ncard_le_thirteen_mul_pointCount_of_eight_le`, `PaperLib.LineArrangement.four_le_pointCountOfMultiplicity_two_of_seven_le_of_not_isCombIso`, `PaperLib.LineArrangement.three_le_pointCountOfMultiplicity_two_of_seven_le`, `PaperLib.LineArrangement.ordinaryVertices_nonempty_of_not_isPencil`: quantitative consequences for $|\mathcal{A}| \ge 8$, $|\mathcal{A}| \ge 7$, and Sylvester–Gallai ordinary vertex existence.
- `PaperLib.LineArrangement.three_le_ncard_of_isCrossingPseudolineArrangement_of_not_isPencil`, `PaperLib.LineArrangement.isCrossingPseudolineArrangement_coordinateTriangleArrangement`, `PaperLib.LineArrangement.not_isCombIso_coordinateTriangleArrangement_kellyMoserArrangement`, `PaperLib.LineArrangement.csima_sawyer_bound_coordinateTriangleArrangement`, `PaperLib.LineArrangement.not_csima_sawyer_bound_kellyMoserArrangement`, `PaperLib.LineArrangement.exists_isCrossingPseudolineArrangement_isPencil_not_csima_sawyer`, `PaperLib.LineArrangement.not_csima_sawyer_bound_fanoArrangement`: theorems establishing the $|\mathcal{A}| = 3$ base case and sharpness of every hypothesis in the Csima–Sawyer bound.

**Literature-linked results**

- *theorem, exact match* — Csima-Sawyer bound 6 |A| &lt;= 13 t_2(A) for finite non-pencil crossing pseudoline arrangements not combinatorially isomorphic to the 7-line Kelly-Moser configuration, proved unconditionally under standard Lean axioms. (1 declaration; Csima & Sawyer 1993; Kelly & Moser 1958)
- *theorem, exact match* — Coordinate-triangle verification and sharpness witnesses showing the necessity of excluding the Kelly-Moser 7-line configuration, pencils, and the Fano plane. (4 declarations; Kelly & Moser 1958; Csima & Sawyer 1993)

**Sources**: [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*; [Kelly & Moser 1958](https://doi.org/10.4153/cjm-1958-024-6), *On the Number of Ordinary Lines Determined by n Points*; [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*


### The Folkman–Lawrence Topological Representation Theorem in Rank 3

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.FolkmanLawrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/FolkmanLawrence.lean) · 15 public theorems · 3 definitions · 740 lines

This module proves the rank-`3` Folkman–Lawrence topological representation theorem (`LineArrangement.folkman_lawrence_rank_three_representation`) under standard Lean axioms for simple rank-`3` oriented matroids (Grassmann–Plücker chirotopes `χ : OrientedMatroid.Chirotope E 3` with `χ.toMatroid.Simple`), bridges `Matroid.IsOrientable` to crossing pseudoline arrangements and to `PaperLib.LineArrangement.csima_sawyer_crossing_pseudoline_bound` and Kelly–Moser's bound under standard Lean axioms, and proves base-case and `Simple`-sharpness witnesses under standard Lean axioms.

**Main declarations**

- `LineArrangement.folkman_lawrence_rank_three_representation`: proves under standard Lean axioms that every rank-`3` chirotope `χ : OrientedMatroid.Chirotope E 3` whose underlying matroid `χ.toMatroid` is simple admits a finite non-pencil crossing pseudoline arrangement `𝒜` in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ with incidence-preserving bijections `E ≃ ↥𝒜` and `↥{H : Set E | χ.toMatroid.IsHyperplane H} ≃ ↥(vertices 𝒜)`.
- `LineArrangement.ncard_indepHyperplane_eq_pointCount_of_rep`, `LineArrangement.isOrientable_simple_rank_three_exists_crossingArrangement`: incidence-preserving bijection counting lemma and transported Folkman–Lawrence theorem for simple rank-`3` orientable matroids, proved under standard Lean axioms.
- `LineArrangement.rank_three_orientable_simple_six_mul_ncard_le_thirteen_mul_indep_hyperplane`, `LineArrangement.rank_three_orientable_simple_three_mul_ncard_le_seven_mul_indep_hyperplane`, `LineArrangement.rank_three_orientable_simple_exists_indep_hyperplane`: unconditional bridges from orientability of simple rank-`3` matroids to lower bounds on independent hyperplanes via `PaperLib.LineArrangement.csima_sawyer_crossing_pseudoline_bound`.
- `LineArrangement.coordinateTriangleChirotope`, `LineArrangement.coordinateTriangleChirotope_simple`, `LineArrangement.coordinateTriangleChirotope_folkman_lawrence_witness`: unconditional $3$-element base case proved under standard Lean axioms on `LineArrangement.coordinateTriangleArrangement`.
- `LineArrangement.parallelPairRankThreeMatrix`, `LineArrangement.parallelPairRankThreeChirotope`, `LineArrangement.not_simple_parallelPairRankThreeChirotope`, `LineArrangement.not_exists_crossingArrangement_rep_parallelPairRankThree`: sharpness witness proved under standard Lean axioms demonstrating that `χ.toMatroid.Simple` cannot be dropped from `folkman_lawrence_rank_three_representation`.

**Literature-linked results**

- *theorem, exact match* — Representation witness for the coordinate triangle and necessity of simplicity via the parallel-pair obstruction. (3 declarations; Folkman & Lawrence 1978; Björner, Las Vergnas, Sturmfels et al. 1999)

**Sources**: [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*


### Projective Incidence Line Arrangements, Multiplicities, and the De Bruijn–Erdős Theorem

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.Incidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/Incidence.lean) · 51 public theorems · 12 definitions · 812 lines

This module develops the purely incidence-theoretic combinatorics of line arrangements in an arbitrary carrier `X`, isolating the unique pairwise-intersection axiom shared by topological pseudoline arrangements in $\mathbb{RP}^2$ and algebraic line arrangements in $\mathbb{P}^2(K)$ over arbitrary fields $K$ (including finite fields $\mathbb{F}_q$ and $\mathbb{C}$):

- Incidence line arrangements (`LineArrangement.IsLineArrangement`), intersection vertex sets (`LineArrangement.vertices`), point multiplicities (`LineArrangement.multiplicity`), multiplicity strata (`LineArrangement.verticesOfMultiplicity`, `LineArrangement.pointCountOfMultiplicity`), ordinary vertices (`LineArrangement.ordinaryVertices`), pencils (`LineArrangement.IsPencil`), and simple arrangements (`LineArrangement.IsSimple`).
- Finiteness and multiplicity stratification of the vertex set, line-restricted multiplicity sums in both subtraction-free and guarded difference forms, quadratic pair-counting incidence identities, and cardinality characterizations of simple arrangements and pencils.
- The dual De Bruijn–Erdős theorem for finite non-pencil line arrangements via finite `Configuration.HasPoints` / `Configuration.HasLines` duality: `3 ≤ 𝒜.ncard`, at least two vertices on every line, off-line vertex existence, `multiplicity 𝒜 p + 1 ≤ 𝒜.ncard`, `𝒜.ncard ≤ (vertices 𝒜).ncard`, and the equality characterization requiring every pair of distinct vertices to be joined by a line of `𝒜`.
- Concise non-vacuity and separation witnesses on `ℤ` distinguishing simple non-pencil arrangements, concurrent pencils, and non-arrangements.

**Main declarations**

- `LineArrangement.IsLineArrangement`, `LineArrangement.vertices`, `LineArrangement.multiplicity`, `LineArrangement.verticesOfMultiplicity`, `LineArrangement.pointCountOfMultiplicity`, `LineArrangement.ordinaryVertices`, `LineArrangement.IsPencil`, `LineArrangement.IsSimple`: core incidence invariants and predicates for subset families `𝒜 : Set (Set X)`.
- `LineArrangement.finite_vertices`, `LineArrangement.mem_vertices_iff_two_le_multiplicity`, `LineArrangement.ncard_vertices_eq_sum_pointCountOfMultiplicity`, `LineArrangement.ncard_add_ncard_vertices_inter_eq`, `LineArrangement.ncard_sub_one_eq_finsum_multiplicity_sub_one`, `LineArrangement.choose_two_ncard_eq_finsum_choose_two_multiplicity`, `LineArrangement.choose_two_ncard_eq_sum_choose_two_mul_pointCount`, `LineArrangement.ncard_vertices_le_choose_two`, `LineArrangement.isSimple_iff_ncard_vertices_eq_choose_two`, `LineArrangement.isPencil_iff_ncard_vertices_eq_one`: multiplicity stratification, line-restricted identities, quadratic incidence formulas, and simplicity/pencil characterizations.
- `LineArrangement.three_le_ncard_of_not_isPencil`, `LineArrangement.two_le_ncard_vertices_inter_of_not_isPencil`, `LineArrangement.exists_mem_vertices_notMem_of_not_isPencil`, `LineArrangement.multiplicity_add_one_le_ncard_of_not_isPencil`, `LineArrangement.pointCountOfMultiplicity_ncard_eq_zero_of_not_isPencil`, `LineArrangement.ncard_le_ncard_vertices_of_not_isPencil`, `LineArrangement.ncard_vertices_eq_ncard_iff_forall_exists_mem_of_not_isPencil`: non-pencil structural bounds, dual De Bruijn–Erdős inequality, and equality characterization.
- `LineArrangement.exists_int_isSimple_not_isPencil`, `LineArrangement.exists_int_isPencil`, `LineArrangement.exists_int_not_isLineArrangement`: positive and negative witnesses on `ℤ`.

**Literature-linked results**

- *theorem, exact match* — De Bruijn-Erdos theorem |A| &lt;= |V(A)| for non-pencil line arrangements and projective-plane characterization of equality. (3 declarations; de Bruijn & Erdős 1948; Grünbaum 1972)

**Sources**: [de Bruijn & Erdős 1948](https://openalex.org/W2134754301), *On a combinatorial problem*; [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*


### Combinatorial Isomorphism and the Kelly–Moser 7-Line Configuration

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.KellyMoser` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/KellyMoser.lean) · 22 public theorems · 9 definitions · 504 lines

This module defines combinatorial isomorphism of line arrangements (`LineArrangement.IsCombIso`), establishes its equivalence-relation properties and preservation of line counts, vertex counts, point multiplicities, multiplicity strata counts, and concurrent pencils, and constructs the dual $7$-line Kelly–Moser configuration in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ with its $9$ intersection vertices ($t_2 = 3$, $t_3 = 6$).

**Main declarations**

- `LineArrangement.IsCombIso`, `LineArrangement.isCombIso_def`, `LineArrangement.isCombIso_iff`, `LineArrangement.IsCombIso.refl`, `LineArrangement.IsCombIso.symm`, `LineArrangement.IsCombIso.trans`, `LineArrangement.IsCombIso.ncard_eq`, `LineArrangement.IsCombIso.ncard_vertices_eq`, `LineArrangement.IsCombIso.pointCountOfMultiplicity_eq`, `LineArrangement.IsCombIso.isPencil_iff`: combinatorial isomorphism of arrangements and invariance of incidence invariants.
- `LineArrangement.kellyMoserPoints`, `LineArrangement.kellyMoserArrangement`, `LineArrangement.kellyMoserPoints_injective`, `LineArrangement.finite_kellyMoserArrangement`, `LineArrangement.ncard_kellyMoserArrangement`, `LineArrangement.isCrossingPseudolineArrangement_kellyMoserArrangement`, `LineArrangement.not_isPencil_kellyMoserArrangement`: construction and core topological and incidence properties of the dual Kelly–Moser $7$-line configuration.
- `LineArrangement.vertices_kellyMoserArrangement`, `LineArrangement.ncard_vertices_kellyMoserArrangement`, `LineArrangement.pointCountOfMultiplicity_kellyMoserArrangement_two`, `LineArrangement.pointCountOfMultiplicity_kellyMoserArrangement_three`: complete vertex enumeration and multiplicity spectrum ($t_2 = 3$, $t_3 = 6$) of the Kelly–Moser arrangement.

**Literature-linked results**

- *theorem, exact match* — Exact line count 7, crossing pseudoline realizability, and vertex counts t_2 = 3 and t_3 = 6 for the Kelly-Moser configuration. (4 declarations; Kelly & Moser 1958)

**Sources**: [Kelly & Moser 1958](https://doi.org/10.4153/cjm-1958-024-6), *On the Number of Ordinary Lines Determined by n Points*; [Csima & Sawyer 1993](https://doi.org/10.1007/bf02189318), *There exist 6n/13 ordinary points*; [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*


### Melchior's Inequality, Levi's Triangle Theorem, and the Roberts–Zaslavsky Formula

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.Melchior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/Melchior.lean) · 50 public theorems · 3 definitions · 891 lines

This module establishes the cellular and arrangement-level Euler–Cauchy extremal theorems for projective arrangement cellulations and topological line arrangements, culminating in Melchior's inequality, Levi's triangle theorem, the topological Sylvester–Gallai theorem, the Roberts–Zaslavsky region count formula, and simultaneous sharpness on the coordinate-line triangle arrangement cellulated by the hemi-octahedron.

**Main declarations**

- `TauCeti.SurfaceModel.melchior_eq`, `TauCeti.SurfaceModel.three_add_sum_le_vertexCountOfMultiplicity_two`, `TauCeti.SurfaceModel.vertexCountOfMultiplicity_two_eq_three_iff`, `TauCeti.SurfaceModel.levi_triangle_eq`, `TauCeti.SurfaceModel.four_add_two_mul_sum_le_faceCountOfSides_three`, `TauCeti.SurfaceModel.faceCountOfSides_three_eq_four_iff`: cellular Melchior and Levi identities, inequalities, and sharpness characterizations.
- `TopologicalSpace.IsTopologicalLineArrangement.isLineArrangement`, `LineArrangement.HasProjectiveCellulation`, `LineArrangement.melchior_inequality`, `LineArrangement.ordinaryVertices_nonempty_of_hasProjectiveCellulation`, `LineArrangement.card_face_eq_one_add_finsum_multiplicity_sub_one_of_hasProjectiveCellulation`, `LineArrangement.card_face_eq_one_add_sum_pointCountOfMultiplicity`, `LineArrangement.card_face_eq_one_add_choose_two_of_isSimple`: topological-to-incidence bridge, arrangement Melchior inequality, Sylvester–Gallai theorem, and Roberts–Zaslavsky formulas.
- `LineArrangement.coordinatePoint`, `LineArrangement.coordinateTriangleArrangement`, `LineArrangement.hasProjectiveCellulation_coordinateTriangleArrangement_hemiOctahedron`, `LineArrangement.not_hasProjectiveCellulation_empty_hemiOctahedron`: coordinate-line triangle arrangement in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$, simultaneous sharpness witness, and negative separation witness.

**Literature-linked results**

- *theorem, exact match* — Hemi-octahedron cellulation of the coordinate triangle, sharpness of Melchior's inequality (t_2 = 3), and Roberts-Zaslavsky face count. (3 declarations; Grünbaum 1972; Zaslavsky 1975)

**Sources**: [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*; [Zaslavsky 1975](https://doi.org/10.1090/memo/0154), *Facing up to arrangements: face-count formulas for partitions of space by hyperplanes*; [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*


### Projective Orthogonal Line Arrangements, the Fano Plane, and Separation Witnesses

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.ProjectiveExamples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/ProjectiveExamples.lean) · 18 public theorems · 6 definitions · 424 lines

This module connects projective orthogonal lines `Projectivization.orthogonalLine` in `ℙ K (Fin 3 → K)` over an arbitrary field `K` to the abstract incidence combinatorics of `LineArrangement`, constructs the seven-line Fano plane arrangement over `ZMod 2` attaining equality `7 = 7` in the dual De Bruijn–Erdős inequality with zero ordinary vertices (`t_2 = 0`, `t_3 = 7`), and provides separation witnesses in `ℙ ℝ (Fin 3 → ℝ)` distinguishing concurrent pencils, simple non-pencil arrangements, near-pencils, and non-arrangements.

**Main declarations**

- `LineArrangement.isLineArrangement_image_orthogonalLine`, `LineArrangement.ncard_image_orthogonalLine`, `LineArrangement.multiplicity_image_orthogonalLine`: general `[Field K]` bridge lemmas for families `Projectivization.orthogonalLine '' S` in `ℙ K (Fin 3 → K)`.
- `LineArrangement.fanoArrangement`, `LineArrangement.finite_fanoArrangement`, `LineArrangement.isLineArrangement_fanoArrangement`, `LineArrangement.ncard_fanoArrangement`, `LineArrangement.not_isPencil_fanoArrangement`, `LineArrangement.ncard_vertices_fanoArrangement`, `LineArrangement.pointCountOfMultiplicity_fanoArrangement_three`, `LineArrangement.pointCountOfMultiplicity_fanoArrangement_two`, `LineArrangement.ordinaryVertices_fanoArrangement`, `LineArrangement.not_isSimple_fanoArrangement`: the seven-line Fano plane arrangement over `ZMod 2` and its multiplicity spectrum.
- `LineArrangement.exists_real_isPencil`, `LineArrangement.exists_real_isSimple_not_isPencil`, `LineArrangement.exists_real_nearPencil`, `LineArrangement.exists_real_not_isLineArrangement`: separation witnesses in `ℙ ℝ (Fin 3 → ℝ)` constructed via `Projectivization.orthogonalLine`.

**Literature-linked results**

- *theorem, exact match* — Absence of ordinary points (t_2 = 0, t_3 = 7) in the Fano plane and real near-pencil/simple witnesses. (4 declarations; Grünbaum 1972)

**Sources**: [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*; [de Bruijn & Erdős 1948](https://openalex.org/W2134754301), *On a combinatorial problem*


### Pseudolines, Topological Line Arrangements, and Projective Realizations

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.Pseudoline` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/Pseudoline.lean) · 59 public theorems · 5 definitions · 753 lines

This module formalizes pseudolines and topological line arrangements on arbitrary topological spaces, establishes their intrinsic compactness, connectedness, cardinality, and homeomorphism invariance properties, constructs homeomorphisms of projectivizations induced by continuous linear equivalences, and proves that every family of orthogonal projective lines in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ and great-circle projective lines in $\mathbb{RP}^2$ forms a topological line arrangement.

**Main declarations**

- `TopologicalSpace.IsPseudoline`: predicate characterizing a subset $L \subseteq X$ homeomorphic to the unit circle $S^1$ (`Circle`) whose complement $X \setminus L$ is connected.
- `TopologicalSpace.IsTopologicalLineArrangement`: predicate characterizing a family $\mathcal{A}$ of pseudolines in $X$ any two distinct members of which intersect in a unique point.
- `Homeomorph.isPseudoline_image_iff`, `Homeomorph.isPseudoline_preimage_iff`, `Homeomorph.isTopologicalLineArrangement_image_iff`: invariance of pseudolines and topological line arrangements under ambient homeomorphisms.
- `Projectivization.mapHomeomorph`: homeomorphism $\mathbb{P}_K(V) \simeq_{\mathrm{top}} \mathbb{P}_K(W)$ induced by a continuous $K$-linear equivalence $V \simeq_L W$.
- `Projectivization.orthogonalLine`, `Projectivization.existsUnique_mem_orthogonalLine_inter`, `Projectivization.orthogonalLine_injective`: dual orthogonal projective lines in $\mathbb{P}_K(K^3)$, their unique pairwise intersections, and injectivity of $v \mapsto \ell(v)$.
- `Projectivization.isPseudoline_orthogonalLine`, `Projectivization.isTopologicalLineArrangement_image_orthogonalLine`: every orthogonal projective line in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ is a pseudoline, and every family of orthogonal projective lines is a topological line arrangement.
- `TauCeti.RealProjectiveSpace.greatCircleLine`, `TauCeti.RealProjectiveSpace.isPseudoline_greatCircleLine`, `TauCeti.RealProjectiveSpace.isTopologicalLineArrangement_image_greatCircleLine`: great-circle projective lines and their topological line arrangements in $\mathbb{RP}^2$.

**Literature-linked results**

- *theorem, exact match* — Verification that great circles in RP^2 are pseudolines forming topological line arrangements. (3 declarations; Grünbaum 1972)

**Sources**: [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*; [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*


### Melchior–Grünbaum Cellulation Existence and Shnurnikov's $t_k$ Inequality for Pseudolines

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.PseudolineInequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/PseudolineInequalities.lean) · 31 public theorems · 12 definitions · 865 lines

This module bridges projective topological line arrangements in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ to the cellular Euler–Cauchy theory of `Melchior` by proving the Melchior–Grünbaum projective cellulation existence theorem unconditionally under standard Lean axioms (via stereographic antipodal crosscut reduction, Theta-curve hemisphere sweep to a projective wiring diagram, and projective cell surgery), derives Melchior's inequality and its Sylvester–Gallai and Harbourne-index consequences unconditionally, proves Shnurnikov's sharper $t_k$-inequality unconditionally under standard Lean axioms for arrangements without $(k-1)$- or $(k-2)$-points (via `WiringProjectiveModel` and the discharging proof in `ShnurnikovDischarging`), derives the repaired $-\frac{15}{4}$ lower bound on the negated sum of vertex multiplicities, and supplies standard-axiom concrete witnesses establishing sharpness, equality, and hypothesis tightness.

**Main declarations**

- `LineArrangement.melchior_grunbaum_projectiveCellulation_exists`: every finite non-pencil topological line arrangement in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ with at least `2` pseudolines admits a projective cellulation `S : TauCeti.SurfaceModel.{0, 0, 0}` (proved under standard Lean axioms).
- `LineArrangement.pseudoline_finsum_multiplicity_add_three_le`, `LineArrangement.pseudoline_melchior_inequality`, `LineArrangement.pseudoline_three_le_pointCountOfMultiplicity_two`, `LineArrangement.pseudoline_neg_finsum_multiplicity_ge`: unconditional standard-Lean-axiom consequences of Melchior's inequality and the average multiplicity bound (`-3 + 3/f_0`) for all non-pencil pseudoline arrangements in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$.
- `LineArrangement.shnurnikov_pseudoline_inequality`: Shnurnikov's $t_k$ inequality $8 + \sum_{r=4}^k (2r - 15/2) t_r \le t_2 + \frac{3}{2} t_3$ for arrangements of $k \ge 3$ pseudolines with maximal multiplicity at most $k - 3$ (proved under standard Lean axioms).
- `LineArrangement.neg_sum_multiplicity_shnurnikov_bound`, `LineArrangement.five_le_ncard_of_shnurnikov_hyp`: repaired $-\frac{15}{4}$ lower bound $4 + \frac{5}{4} t_2 - \frac{15}{4} f_0 \le -f_1$ and minimum line-count bound `5 ≤ 𝒜.ncard`.
- `LineArrangement.sevenLineQuadruplePair`, `LineArrangement.fiveLineDoubleTripleArrangement`, and associated standard-axiom witnesses: exact Shnurnikov equality (`9 = 9`), exact `-15/4` bound equality (`-26 = -26`), refutation of the literal `-3.725` constant (`-26 ≥ -25.725` fails), failure of Shnurnikov when `k = 3` or when multiplicity reaches `k - 2 = 3`, and the hemi-octahedron base-case witness.

**Literature-linked results**

- *theorem, exact match* — Shnurnikov's inequality t_2 + (3/2) t_3 >= 8 + sum_{r=4}^k (2r - 15/2) t_r for arrangements of k >= 3 pseudolines in RP^2 with max multiplicity &lt;= k - 3. proved as a PaperLib theorem. (1 declaration; Shnurnikov 2015)
- *theorem, exact match* — Failure of Shnurnikov's inequality when the maximal-multiplicity hypothesis max_m &lt;= k - 3 is violated. (2 declarations; Shnurnikov 2015)

**Sources**: [Shnurnikov 2015](https://doi.org/10.1007/s00454-015-9744-4), *A t_k Inequality for Arrangements of Pseudolines*; [Grünbaum 1972](https://doi.org/10.1090/cbms/010), *Arrangements and Spreads*


### Projective Wiring Diagrams and Piecewise-Linear Wire Functions

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.WiringDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/WiringDiagram.lean) · 27 public theorems · 13 definitions · 689 lines

This module formalizes combinatorial projective wiring diagrams on `Fin n` (supporting parallel asymptotic slope classes and arbitrary multi-wire crossings via contiguous interval reversals) and constructs their compactly-supported piecewise-linear wire height functions $f_i : \mathbb{R} \to \mathbb{R}$, establishing global disjointness of parallel wires and unique midpoint intersections for crossing wires.

**Main declarations**

- `LineArrangement.reverseIntervalPerm`: involutive permutation of `Fin n` reversing a contiguous discrete interval `[l, r]`.
- `LineArrangement.stepPermAux`, `LineArrangement.WiringDiagram`, `LineArrangement.WiringDiagram.permAt`, `LineArrangement.WiringDiagram.inEvent`: combinatorial specification of a projective wiring diagram with antitone integer slopes, contiguous interval-reversal events, parallel disjointness, and unique pairwise crossings for non-parallel wires.
- `LineArrangement.wireOffset`, `LineArrangement.WiringDiagram.wireDelta`, `LineArrangement.WiringDiagram.wireFun`: asymptotic separation offsets, compactly-supported piecewise-linear perturbations, and wire height functions.
- `LineArrangement.WiringDiagram.wireFun_lt_of_parallel`, `LineArrangement.WiringDiagram.wireFun_eq_iff_of_not_parallel`: global separation of parallel wires and exact midpoint intersection characterization for non-parallel wires.
- `LineArrangement.triangleWiringDiagram`, `LineArrangement.wireFun_triangleWiringDiagram_eq_iff`: concrete `2`-wire witness.

**Literature-linked results**

- *theorem, exact match* — Unique crossing characterization for non-parallel wires and disjointness of parallel wires in a wiring diagram. (3 declarations; Goodman 1980; Björner, Las Vergnas, Sturmfels et al. 1999)

**Sources**: [Goodman 1980](https://doi.org/10.1016/0012-365x(80)90096-5), *Proof of a conjecture of Burr, Grünbaum, and Sloane*; [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*


### Projective Crossing Pseudoline Realization of Wiring Diagrams

`PaperLib.AlgebraicGeometry.TopologicalLineArrangements.WiringRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/TopologicalLineArrangements/WiringRealization.lean) · 10 public theorems · 20 definitions · 979 lines

This module embeds any combinatorial `LineArrangement.WiringDiagram n` as a finite non-pencil crossing pseudoline arrangement in $\mathbb{P}_{\mathbb{R}}(\mathbb{R}^3)$ via compactly-supported projective shear homeomorphisms, and establishes exact point–line incidence bijections on lines and vertices.

**Main declarations**

- `TopologicalSpace.CrossesAt.congr_nhds`: locality of transverse crossings under agreement on an open neighborhood.
- `LineArrangement.infinityLine`, `LineArrangement.WiringDiagram.wireLine`, `LineArrangement.WiringDiagram.lineOf`, `LineArrangement.WiringDiagram.arrangement`: projective pseudoline family realizing a wiring diagram.
- `LineArrangement.WiringDiagram.finite_arrangement`, `LineArrangement.WiringDiagram.isCrossingPseudolineArrangement`, `LineArrangement.WiringDiagram.not_isPencil_arrangement`: finiteness, transverse crossing pseudoline property, and non-pencil property of `W.arrangement`.
- `LineArrangement.WiringDiagram.lineEquiv`, `LineArrangement.WiringDiagram.VertexIndex`, `LineArrangement.WiringDiagram.vertexPt`, `LineArrangement.WiringDiagram.vertexEquiv`, `LineArrangement.WiringDiagram.mem_vertexEquiv_iff`: canonical line and vertex bijections with complete incidence characterization.
- `LineArrangement.isCrossingPseudolineArrangement_triangleWiringDiagram`: concrete `3`-pseudoline non-vacuity witness.

**Literature-linked results**

- *theorem, exact match* — Verification that the projective embedding of a wiring diagram yields a non-pencil crossing pseudoline arrangement in RP^2. (3 declarations; Goodman 1980; Folkman & Lawrence 1978)

**Sources**: [Goodman 1980](https://doi.org/10.1016/0012-365x(80)90096-5), *Proof of a conjecture of Burr, Grünbaum, and Sloane*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*


