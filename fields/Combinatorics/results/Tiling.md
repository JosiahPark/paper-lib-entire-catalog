# Tiling

Area `PaperLib.Combinatorics.Tiling` of DeepMind's PaperLib: 18 modules, 683 public theorems, 230 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DelaneyDress/Symbol` | 86 | 2-Dimensional Chamber Complexes, Delaney–Dress Symbols, and Invertible GLUE/SPLIT Operations |
| `DelaneyDress/Tiling` | 56 | Topological and Equivariant Tilings, Subgroup Restriction, and Dirichlet Tilings |
| `FanChamberComplex` | 28 | Triangulated Fan Chamber Complexes and Frieze Chamber Quiddities |
| `FiniteGrid` | 53 | Finite-Grid Domino Tiling Systems, Boundary Collapses, and Encodings |
| `KasteleynDominoConway/BrickTiling` | 37 | de Bruijn's Cyclotomic Coloring and Klarner–de Bruijn Brick Tilings |
| `KasteleynDominoConway/DominoCosineFormula` | 5 | Kasteleyn–Temperley–Fisher Exact Domino Tiling Formula |
| `KasteleynDominoConway/DominoGridTiling` | 4 | Rectangular Grid Domino Tilings and Kasteleyn Pfaffian Orientation |
| `KasteleynDominoConway/KasteleynPfaffian` | 39 | Kasteleyn Pfaffian Orientations and Perfect Matching Determinants |
| `Lozenge/DiscreteHeatKernel` | 42 | Discrete Heat Kernel, Complex Gamma Kernels, and Contour Integral Evaluation |
| `Lozenge/KasteleynCorrelation` | 24 | Kasteleyn Determinantal Correlation Kernel and Boundary Recursion for Lozenge Tilings |
| `Lozenge/KernelAsymptotics` | 29 | Uniform Stirling Asymptotics for the Tiling Kernels $P$ and $Q$ |
| `Lozenge/Lattice` | 80 | Planar Triangular Lattice Lozenges, Kasteleyn Gauge Weights, and Height Functions |
| `Lozenge/SurfaceTension` | 46 | Lozenge Surface Tension, Admissible Continuum Heights, Obstacles, and Complex Slope |
| `Lozenge/SurfaceTensionConcavity` | 8 | Continuity and Strict Concavity of the Lozenge Surface Tension |
| `Lozenge/VariationalExistence` | 12 | Existence of Continuum Entropy Maximizers for Planar Lozenge Tilings |
| `Lozenge/VariationalPillars` | 6 | Lozenge Variational Principle, Kenyon–Okounkov Regularity, and Polygonal Arctic Pillars |
| `Lozenge/VariationalPrinciple` | 4 | Continuum Variational Principle for Planar Lozenge Tilings |
| `Sl2Tiling/Basic` | 124 | $\mathrm{SL}_2$-Tilings, Dodgson Condensation, and Tame Rank Bounds |

### 2-Dimensional Chamber Complexes, Delaney–Dress Symbols, and Invertible GLUE/SPLIT Operations

`PaperLib.Combinatorics.Tiling.DelaneyDress.Symbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/DelaneyDress/Symbol.lean) · 86 public theorems · 40 definitions · 1,270 lines

Flags: 1 formalization caveat

This module develops the combinatorial theory of 2-dimensional chamber complexes and Delaney–Dress symbols (Dress 1987; Dress–Huson 1987; Delgado-Friedrichs 2003; Blatov–O'Keeffe–Proserpio 2010), including morphisms, isomorphisms, cusp-aware Delaney–Dress curvature, continuous-family invariance, and mutually inverse `GLUE` and `SPLIT` operations on `{s₀, s₂}`-invariant chamber subsets. All results are formalized under standard Lean axioms.

**Main declarations**

- `PaperLib.ChamberComplex`: a 2-dimensional chamber complex on a chamber set `D`, given by three involutions `s₀, s₁, s₂ : Equiv.Perm D` with `s₀ * s₂` involutive (equivalently `s₀` and `s₂` commute).
- `PaperLib.ChamberComplex.monodromyGroup`, `PaperLib.ChamberComplex.tileOrbit`, `PaperLib.ChamberComplex.edgeOrbit`, `PaperLib.ChamberComplex.vertexOrbit`, `PaperLib.ChamberComplex.IsConnected`, `PaperLib.ChamberComplex.IsMirror`: monodromy subgroups, tile/edge/vertex chamber orbits, connectedness, and boundary/mirror chambers.
- `PaperLib.ChamberHom`, `PaperLib.ChamberEquiv`: structure-preserving chamber morphisms and equivalences.
- `PaperLib.DelaneySymbol`: a `PaperLib.ChamberComplex D` decorated with orbit-constant degree functions `m₀₁, m₁₂ : D → ℕ` (where `m₁₂ d = 0` canonically encodes an ideal cusp $\infty$) satisfying `((s₀ * s₁) ^ m₀₁ d) d = d` and `((s₁ * s₂) ^ m₁₂ d) d = d`.
- `PaperLib.DelaneyEquiv`: isomorphism of Delaney–Dress symbols.
- `PaperLib.DelaneySymbol.degreeTerm`, `PaperLib.DelaneySymbol.tendsto_degreeTerm_atTop`, `PaperLib.DelaneySymbol.curvature`, `PaperLib.DelaneyEquiv.curvature_eq`, `PaperLib.DelaneySymbol.tendsto_curvature_cuspApprox`: the rational Delaney–Dress curvature invariant (with explicit cusp limit $\lim_{n \to \infty} \frac{1}{2n} = 0$) and its invariance under isomorphism.
- `PaperLib.ChamberComplex.eq_of_continuous_family`, `PaperLib.DelaneySymbol.eq_of_continuous_family`, `PaperLib.DelaneySymbol.nonempty_delaneyEquiv_of_continuous_family`: constancy of continuous families of chamber complexes and Delaney–Dress symbols over preconnected parameter spaces.
- `PaperLib.ChamberComplex.glue`, `PaperLib.ChamberComplex.split`, `PaperLib.ChamberComplex.split_glue`, `PaperLib.ChamberComplex.glue_split`, `PaperLib.ChamberComplex.equiv_iff_glue_equiv`, `PaperLib.ChamberComplex.equiv_iff_split_equiv`: mutually inverse `GLUE` and `SPLIT` operations on `{s₀, s₂}`-invariant chamber sets, preserving and reflecting chamber equivalence.
- `PaperLib.ChamberComplex.polygonChamberComplex`, `PaperLib.ChamberComplex.mirrorPolygonChamberComplex`, `PaperLib.DelaneySymbol.polygonDelaneySymbol`, `PaperLib.DelaneySymbol.cuspPolygonDelaneySymbol`: concrete finite nontrivial chamber complexes, curvature computations, and non-isomorphic symbol witnesses.

**Literature-linked results**

- *theorem, related* — Mutually inverse GLUE and SPLIT chamber operations and closed polygon curvature evaluation. (86 declarations; Dress 1987; Dress & Huson 1987; Delgado-Friedrichs 2003)

**Sources**: [Coxeter & Moser 1980](https://doi.org/10.1007/978-3-662-21943-0), *Generators and Relations for Discrete Groups*; [Sadun 2008](https://doi.org/10.1090/ulect/046), *Topology of Tiling Spaces*; [Dress 1987](https://doi.org/10.1016/0001-8708(87)90053-3), *Presentations of discrete groups, acting on simply connected manifolds, in terms of parametrized systems of Coxeter matrices—A systematic approach*; [Dress & Huson 1987](https://doi.org/10.1007/bf00181602), *On tilings of the plane*; [Blatov, O'Keeffe & Proserpio 2009](https://doi.org/10.1039/b910671e), *Vertex-, face-, point-, Schläfli-, and Delaney-symbols in nets, polyhedra and tilings: recommended terminology*; [Delgado-Friedrichs 2003](https://doi.org/10.1016/s0304-3975(02)00500-5), *Data structures and algorithms for tilings I*


### Topological and Equivariant Tilings, Subgroup Restriction, and Dirichlet Tilings

`PaperLib.Combinatorics.Tiling.DelaneyDress.Tiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/DelaneyDress/Tiling.lean) · 56 public theorems · 18 definitions · 927 lines

Flags: 1 formalization caveat

This module develops the general theory of topological tilings and group-equivariant tilings on arbitrary topological spaces, together with subgroup restriction, tile-transitivity index formulas, conjugation of tile stabilizers, and the canonical bridge from `TauCeti.dirichletDomain` to locally finite fundamental equivariant tilings. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.TopologicalTiling`: a covering of a topological space `X` by closed tiles with nonempty, pairwise disjoint interiors.
- `PaperLib.TopologicalTiling.IsLocallyFinite`, `PaperLib.TopologicalTiling.vertices`, `PaperLib.TopologicalTiling.edges`: local finiteness, planar tiling vertices (points meeting at least three tiles), and pairwise tile overlaps (intersections of distinct tiles, proved closed with empty interior).
- `PaperLib.EquivariantTiling`: a topological tiling invariant under a group action `MulAction G X`.
- `PaperLib.EquivariantTiling.tileStabilizer`, `PaperLib.EquivariantTiling.tileStabilizer_smul`: the stabilizer of a tile in `G` and its conjugation law under translation.
- `PaperLib.EquivariantTiling.IsTileTransitive`, `PaperLib.EquivariantTiling.IsTileKTransitive`, `PaperLib.EquivariantTiling.IsFundamentalTiling`: tile transitivity, finite-orbit tile-$k$-transitivity, and fundamental tilings.
- `PaperLib.EquivariantTiling.restrictSubgroup`, `PaperLib.EquivariantTiling.IsFundamentalTiling.restrictSubgroupOrbitEquivQuotient`, `PaperLib.EquivariantTiling.IsFundamentalTiling.isTileKTransitive_restrictSubgroup`: restriction of an equivariant tiling to a subgroup `H ≤ G`, the bijection between `H`-tile orbits and cosets `G ⧸ H`, and the index-$k$ transitivity theorem.
- `PaperLib.EquivariantTiling.dirichletTiling`, `PaperLib.EquivariantTiling.isLocallyFinite_dirichletTiling`, `PaperLib.EquivariantTiling.isFundamentalTiling_dirichletTiling`, `PaperLib.EquivariantTiling.dirichletTiling_smul_eq`: canonical bridge proving that the translates of `TauCeti.dirichletDomain G p` form a locally finite fundamental equivariant tiling.
- `PaperLib.EquivariantTiling.intIntervalTiling`, `PaperLib.EquivariantTiling.zmulSubgroup`, `PaperLib.EquivariantTiling.dihedralIntervalTiling`: concrete examples on `ℝ` exhibiting fundamental, tile-$k$-transitive ($k \ge 1$), and reflection-stabilized non-fundamental equivariant tilings.

**Literature-linked results**

- *theorem, related* — Index-transitivity under finite-index subgroup restriction and fundamental vs. non-fundamental symmetry witnesses. (56 declarations; Dress & Huson 1987; Dress 1987)

**Sources**: [Sadun 2008](https://doi.org/10.1090/ulect/046), *Topology of Tiling Spaces*; [Coxeter & Moser 1980](https://doi.org/10.1007/978-3-662-21943-0), *Generators and Relations for Discrete Groups*; [Dress & Huson 1987](https://doi.org/10.1007/bf00181602), *On tilings of the plane*; [Dress 1987](https://doi.org/10.1016/0001-8708(87)90053-3), *Presentations of discrete groups, acting on simply connected manifolds, in terms of parametrized systems of Coxeter matrices—A systematic approach*


### Triangulated Fan Chamber Complexes and Frieze Chamber Quiddities

`PaperLib.Combinatorics.Tiling.FanChamberComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/FanChamberComplex.lean) · 28 public theorems · 8 definitions · 567 lines

This module constructs the triangulated fan chamber complex `fanChamberComplex m` of an `(m + 3)`-gon with internal diagonal gluing and studies frieze chamber quiddities `friezeChamberQuiddity F c` on polygonal chamber complexes together with their Euler–Gauss–Bonnet curvature conservation law.

**Main definitions**

- `PaperLib.Combinatorics.Tiling.polyVertexFin`: vertex index in `Fin (m + 3)` attached to a chamber of `polygonChamberComplex (m + 3)` (unfolded by `polyVertexFin_def`, `polyVertexFin_true`, `polyVertexFin_false`).
- `PaperLib.Combinatorics.Tiling.friezeChamberQuiddity`: triangle-incidence count (quiddity) assigned to each polygonal chamber by a classical frieze pattern `F` (unfolded by `friezeChamberQuiddity_def`).
- `PaperLib.Combinatorics.Tiling.fanChamberComplex`: explicit connected triangulated fan chamber complex on `Fin (m + 1) × ZMod 3 × Bool` with evaluation lemmas `fanChamberComplex_s₀`, `fanChamberComplex_s₁`, `fanChamberComplex_s₂_zero_of_pos`, `fanChamberComplex_s₂_zero_zero`, `fanChamberComplex_s₂_one`, `fanChamberComplex_s₂_two_of_lt`, `fanChamberComplex_s₂_two_last`.
- `PaperLib.Combinatorics.Tiling.fanChamberVertex`: vertex projection `Fin (m + 1) × ZMod 3 × Bool → Fin (m + 3)` (unfolded by `fanChamberVertex_def`).

**Main results**

- **Frieze chamber quiddities and curvature conservation**: `polyVertexFin_s₁`, `friezeChamberQuiddity_pos`, `friezeChamberQuiddity_s₁`, `friezeChamberQuiddity_mirror_s₂`, `friezeChamberQuiddity_shift_one`, `sum_quiddityFin_eq`, `sum_friezeChamberQuiddity`, `polygonDelaneySymbol_curvature_add_quiddity_sum`, `exists_friezeChamberQuiddity_eq_one`, and `exists_two_friezeChamberQuiddity_eq_one`.
- **Fan chamber complex structure**: `fanChamberComplex_triangle_order_three`, `fanChamberComplex_isConnected`, `fanChamberVertex_s₁`, `fanChamberVertex_s₂`, `fanChamberVertex_ne_s₀`, and `isEmpty_delaneyEquiv_polygon_cuspPolygon_five`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.Combinatorics.Tiling.FanChamberComplex`: Chamber-indexed quiddity sequences on polygon Delaney-Dress complexes, curvature-quiddity sum identities, ear existence, fan triangulation chamber complexes, and non-isomorphism of regular and cusped pentagon symbols. (28 declarations; Dress & Huson 1987; Dress 1987; Delgado-Friedrichs 2003; Blatov, O'Keeffe & Proserpio 2009)

**Sources**: [Dress & Huson 1987](https://doi.org/10.1007/bf00181602), *On tilings of the plane*; [Dress 1987](https://doi.org/10.1016/0001-8708(87)90053-3), *Presentations of discrete groups, acting on simply connected manifolds, in terms of parametrized systems of Coxeter matrices—A systematic approach*; [Delgado-Friedrichs 2003](https://doi.org/10.1016/s0304-3975(02)00500-5), *Data structures and algorithms for tilings I*; [Blatov, O'Keeffe & Proserpio 2009](https://doi.org/10.1039/b910671e), *Vertex-, face-, point-, Schläfli-, and Delaney-symbols in nets, polyhedra and tilings: recommended terminology*; [Conway & Coxeter 1973](https://doi.org/10.2307/3615561), *Triangulated polygons and frieze patterns*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*


### Finite-Grid Domino Tiling Systems, Boundary Collapses, and Encodings

`PaperLib.Combinatorics.Tiling.FiniteGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/FiniteGrid.lean) · 53 public theorems · 20 definitions · 1,013 lines

This module formalizes finite-grid tiling systems over an arbitrary tile alphabet `T : Type u`:

- **Point-boundary finite-grid tiling systems (`Tiling.FiniteGridTiling`, `Tiling.FiniteGridTiling.HasSolution`)**: structures `(origin, topEdge, rightEdge, horiz, vert)` with horizontal and vertical matching relations `SetRel T T` and existential solvability over positive grid dimensions `0 < n, 0 < m`, including subtraction-form boundary equivalence (`hasSolution_iff_sub`), equivalence invariance (`HasSolution.of_equiv`), transpose symmetry (`HasSolution.flip_iff`), and the exact characterization of strict single-tile boundary conditions (`FiniteGridTiling.hasSolution_iff_origin_eq` and `not_exists_two_by_two_isSolution`).
- **Set-boundary finite-grid tiling systems (`Tiling.BorderedGridTiling`, `Tiling.BorderedGridTiling.HasSolution`)**: generalizations equipping `topEdge, rightEdge : Set T` as boundary predicates so that corner cells `(n - 1, m - 1)` may lie in `topEdge ∩ rightEdge`, embedding `FiniteGridTiling` via singletons (`BorderedGridTiling.ofFiniteGridTiling`) while admitting non-degenerate $n \times m$ solutions for all $n, m \ge 1$.
- **Decidable finite-type concrete systems and primitive-recursive codings (`Tiling.FinGridTiling`, `Tiling.FinBorderedGridTiling`)**: explicit `Fin numTiles` systems with `Bool`-valued matching relations, decidable grid-solution checkers (`IsSolutionBool`), and `Primcodable` instances via `ℕ × ℕ × ℕ × ℕ × List Bool × List Bool`.
- **Positive and negative witnesses**: concrete $1 \times 1$ and $2 \times 2$ solved systems as well as negative non-solvability witnesses with separated origin/edge tiles, empty vertical matching, and forbidden origin transitions.

**Main declarations**

- `Tiling.FiniteGridTiling`, `Tiling.FiniteGridTiling.IsSolution`, `Tiling.FiniteGridTiling.HasSolution`: point-boundary finite-grid tiling systems and solutions.
- `Tiling.FiniteGridTiling.hasSolution_iff_sub`, `Tiling.FiniteGridTiling.HasSolution.of_equiv`, `Tiling.FiniteGridTiling.HasSolution.flip_iff`, `Tiling.FiniteGridTiling.hasSolution_iff_origin_eq`: structural equivalences and single-tile boundary collapse.
- `Tiling.BorderedGridTiling`, `Tiling.BorderedGridTiling.IsSolution`, `Tiling.BorderedGridTiling.HasSolution`, `Tiling.BorderedGridTiling.ofFiniteGridTiling`: set-boundary finite-grid tiling systems supporting general $n \times m$ grids.
- `Tiling.FinGridTiling`, `Tiling.FinBorderedGridTiling`, `Tiling.FinBorderedGridTiling.IsSolutionBool`: decidable concrete systems and `Primcodable` instances.

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*; [Temperley & Fisher 1961](https://doi.org/10.1080/14786436108243366), *Dimer problem in statistical mechanics-an exact result*; [Robertson, Seymour & Thomas 1999](https://doi.org/10.2307/121059), *Permanents, Pfaffian Orientations, and Even Directed Circuits*


### de Bruijn's Cyclotomic Coloring and Klarner–de Bruijn Brick Tilings

`PaperLib.Combinatorics.Tiling.KasteleynDominoConway.BrickTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/KasteleynDominoConway/BrickTiling.lean) · 37 public theorems · 8 definitions · 649 lines

Formalization of axis-aligned tilings of an `M × N` integer rectangle `Fin M × Fin N` by `a × b` bricks (with `90°` rotations allowed), proving de Bruijn's cyclotomic root-of-unity impossibility theorem and the full Klarner–de Bruijn divisibility and nonnegative linear combination characterization. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Combinatorics.Tiling.Brick`: an axis-aligned `a × b` or `b × a` brick inside `Fin M × Fin N`, with dimensions `Brick.height`, `Brick.width`, covered cell set `Brick.cells`, brick-side swap `Brick.flip`, and grid transpose `Brick.transpose`.
- `PaperLib.Combinatorics.Tiling.IsBrickTiling`: predicate that a finite set of bricks forms a pairwise disjoint cover of `Fin M × Fin N`.
- `PaperLib.Combinatorics.Tiling.IsBrickTileable`: existence of a brick tiling of `Fin M × Fin N` by `a × b` bricks.

**Main results**

- `PaperLib.Combinatorics.Tiling.Brick.card_cells`, `PaperLib.Combinatorics.Tiling.IsBrickTiling.card_mul_eq`, `PaperLib.Combinatorics.Tiling.mul_dvd_mul_of_isBrickTileable`: area formula and divisibility condition `a * b ∣ M * N` for brick tilings.
- `PaperLib.Combinatorics.Tiling.dvd_or_dvd_of_isBrickTileable`, `PaperLib.Combinatorics.Tiling.deBruijn_harmonicColoring_brickImpossibility`: de Bruijn's harmonic coloring divisibility and impossibility theorem (`a ∣ M ∨ a ∣ N` and `b ∣ M ∨ b ∣ N`).
- `PaperLib.Combinatorics.Tiling.exists_linear_comb_of_isBrickTileable`: boundary column-slice decomposition expressing `M = a * x + b * y` in `ℕ`.
- `PaperLib.Combinatorics.Tiling.isBrickTileable_iff`: full Klarner–de Bruijn characterization of brick-tileable rectangles for `1 ≤ a, b, M, N`, together with the concrete examples `PaperLib.Combinatorics.Tiling.isBrickTileable_two_three_six_five` and `PaperLib.Combinatorics.Tiling.not_isBrickTileable_two_three_five_five`.

**Sources**: Golomb 1994, *Polyominoes: Puzzles, Patterns, Problems, and Packings*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*


### Kasteleyn–Temperley–Fisher Exact Domino Tiling Formula

`PaperLib.Combinatorics.Tiling.KasteleynDominoConway.DominoCosineFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/KasteleynDominoConway/DominoCosineFormula.lean) · 5 public theorems · 7 definitions · 852 lines

This module establishes the exact trigonometric product formula of Kasteleyn (1961) and Temperley–Fisher (1961) for the number of domino tilings (perfect matchings) of an `m × n` rectangular grid graph `Combinatorics.Grid.rectGridGraph m n`, proved via explicit discrete sine diagonalization of the squared Kasteleyn skew-adjacency matrix.

**Main results**

- `PaperLib.Combinatorics.Tiling.rectangularGrid_perfectMatching_pow_four`: universal fourth-power spectral product formula for the number of perfect matchings of `Combinatorics.Grid.rectGridGraph m n` for all `m, n : ℕ`.
- `PaperLib.Combinatorics.Tiling.rectangularGrid_dominoTiling_cosineFormula`: the Kasteleyn–Temperley–Fisher exact cosine product formula whenever `Even m ∨ Even n`.
- `PaperLib.Combinatorics.Tiling.rectangularGrid_perfectMatching_card_of_odd`: vanishing of the number of perfect matchings when `Odd m ∧ Odd n`.
- `PaperLib.Combinatorics.Tiling.rectGridGraph_two_two_perfectMatching_card`, `PaperLib.Combinatorics.Tiling.rectGridGraph_three_two_perfectMatching_card`: exact small-grid evaluations yielding `2` domino tilings for `2 × 2` and `3` domino tilings for `3 × 2`.

**Sources**: [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*; [Temperley & Fisher 1961](https://doi.org/10.1080/14786436108243366), *Dimer problem in statistical mechanics-an exact result*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*


### Rectangular Grid Domino Tilings and Kasteleyn Pfaffian Orientation

`PaperLib.Combinatorics.Tiling.KasteleynDominoConway.DominoGridTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/KasteleynDominoConway/DominoGridTiling.lean) · 4 public theorems · 16 definitions · 1,407 lines

Formalization of Kasteleyn's alternating-row Pfaffian orientation on the canonical `m × n` rectangular grid graph `Combinatorics.Grid.rectGridGraph m n` on `Fin m × Fin n`, proving that every alternating cycle encloses an odd-parity sum of interior cells and hence has edge-sign product `-1`.

**Main declarations**

- `Combinatorics.KasteleynConleyBellman.gridKasteleynSign`, `Combinatorics.KasteleynConleyBellman.gridKasteleynSign_def`, `Combinatorics.KasteleynConleyBellman.gridKasteleynSign_apply`: alternating-row Kasteleyn sign assignment on `Combinatorics.Grid.rectGridGraph m n`.
- `Combinatorics.KasteleynConleyBellman.isSkewOrientation_gridKasteleynSign`: proof that `gridKasteleynSign m n` is a skew orientation of `Combinatorics.Grid.rectGridGraph m n`.
- `Combinatorics.KasteleynConleyBellman.isPfaffianOrientation_rectGridGraph`: proof that `gridKasteleynSign m n` is a Pfaffian orientation of `Combinatorics.Grid.rectGridGraph m n` via `ZMod 2` cycle-boundary homological parity.

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*; [Temperley & Fisher 1961](https://doi.org/10.1080/14786436108243366), *Dimer problem in statistical mechanics-an exact result*; [Robertson, Seymour & Thomas 1999](https://doi.org/10.2307/121059), *Permanents, Pfaffian Orientations, and Even Directed Circuits*


### Kasteleyn Pfaffian Orientations and Perfect Matching Determinants

`PaperLib.Combinatorics.Tiling.KasteleynDominoConway.KasteleynPfaffian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/KasteleynDominoConway/KasteleynPfaffian.lean) · 39 public theorems · 15 definitions · 1,199 lines

Formalization of Kasteleyn's Pfaffian orientation theory on finite simple graphs, proving that the determinant of the Kasteleyn skew-adjacency matrix equals the square of the number of perfect matchings, together with the bipartite reduction and a concrete non-vacuity witness on `SimpleGraph.cycleGraph 4`.

**Main declarations**

- `Combinatorics.KasteleynConleyBellman.IsSkewOrientation`, `Combinatorics.KasteleynConleyBellman.kasteleynSkewAdjacency`, `Combinatorics.KasteleynConleyBellman.kasteleynSkewAdjacency_transpose`: skew orientations and skew-adjacency matrices on simple graphs.
- `Combinatorics.KasteleynConleyBellman.IsAlternatingCycle`, `Combinatorics.KasteleynConleyBellman.IsPfaffianOrientation`, `Combinatorics.KasteleynConleyBellman.isPfaffianOrientation_map_iso_iff`, `Combinatorics.KasteleynConleyBellman.isPfaffianOrientation_gauge_iff`: alternating cycles, Pfaffian orientations, graph-isomorphism invariance, and vertex-sign gauge invariance.
- `Combinatorics.KasteleynConleyBellman.kasteleynSkewAdjacency_det_eq_matchingSq`: Kasteleyn's determinant theorem `det K(G, σ) = (#PerfectMatchings(G)) ^ 2`.
- `Combinatorics.KasteleynConleyBellman.bipartiteKasteleynMatrix`, `Combinatorics.KasteleynConleyBellman.kasteleynSkewAdjacency_det_eq_bipartite_det_sq`, `Combinatorics.KasteleynConleyBellman.abs_bipartiteKasteleynMatrix_det_eq_matching`: bipartite Kasteleyn matrix and `|det B| = #PerfectMatchings(G)`.
- `Combinatorics.KasteleynConleyBellman.cycle4Sign`, `Combinatorics.KasteleynConleyBellman.isPfaffianOrientation_cycle4Sign`, `Combinatorics.KasteleynConleyBellman.cycle4_kasteleynSkewAdjacency_det`, `Combinatorics.KasteleynConleyBellman.cycle4_perfectMatching_card`: explicit Pfaffian witness on `SimpleGraph.cycleGraph 4`.

**Sources**: [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*; [Temperley & Fisher 1961](https://doi.org/10.1080/14786436108243366), *Dimer problem in statistical mechanics-an exact result*; [Robertson, Seymour & Thomas 1999](https://doi.org/10.2307/121059), *Permanents, Pfaffian Orientations, and Even Directed Circuits*


### Discrete Heat Kernel, Complex Gamma Kernels, and Contour Integral Evaluation

`PaperLib.Combinatorics.Tiling.Lozenge.DiscreteHeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/Lozenge/DiscreteHeatKernel.lean) · 42 public theorems · 14 definitions · 1,411 lines

Flags: 4 formalization caveats

This module develops the discrete Pascal heat kernel `discreteHeatKernel`, the complex Gamma kernels `gammaKernelP` and `gammaKernelQ` for planar lozenge tilings, their forward/backward recursions, rational simplification, pole/zero classification, holomorphicity, large-`|z|` decay, and exact vertical-line Bromwich contour evaluation via partial fractions and the Chu–Vandermonde identity:

1. **Discrete heat kernel**: defines `discreteHeatKernel ds dx` as $\binom{ds}{dx}$ for $0 \le ds, 0 \le dx$ and $0$ otherwise, and proves the unconditional discrete Green identity `discreteHeatKernel_pascal` across all $(x, s, y, t) \in \mathbb{Z}^4$.
2. **Complex Gamma kernels $P_m(w, x)$ and $Q_m(z, y)$**: defines `gammaKernelP` and `gammaKernelQ`, bridges `gammaKernelP` at integer differences to `discreteHeatKernel`, and proves the forward and backward heat-type recursions (`gammaKernelP_succ`, `gammaKernelQ_succ`).
3. **Rational representation, poles/zeros, holomorphicity, and asymptotics**: simplifies `gammaKernelP ns z nx * gammaKernelQ nt z ny` into the explicit rational function `integrandRational ns nt nx ny z` away from the Gamma-pole cancellation rays, classifies poles and zeros across all four regimes of $(nx \ge ny)$ and $(ny - nt \ge nx - ns)$, proves holomorphicity away from `[nx - ns, ny - nt] ∪ [ny, nx]`, and proves $O(\|z\|^{nt - ns - 2})$ decay as $\|z\| \to \infty$ (hence $O(\|z\|^{-2})$ and `Complex.VerticalIntegrable` when $nt \le ns$).
4. **Vertical-line integral evaluation**: evaluates `verticalLineIntegral E` of `gammaKernelP ns z nx * gammaKernelQ nt z ny` for $1 \le nt \le ns$ and $\max(nx - ns, ny - nt) < E < \min(nx, ny)$, obtaining $\mathbf{1}_{nx \ge ny} \binom{ns - nt}{nx - ny}$ via Lagrange partial fractions, elementary Cauchy vertical integrals, and the alternating Chu–Vandermonde identity.

**Main declarations**

- `Combinatorics.LozengeTiling.discreteHeatKernel`, `Combinatorics.LozengeTiling.discreteHeatKernel_pascal`: binomial discrete heat kernel and unconditional Green/Pascal identity.
- `Combinatorics.LozengeTiling.gammaKernelP`, `Combinatorics.LozengeTiling.gammaKernelQ`, `Combinatorics.LozengeTiling.gammaKernelP_succ`, `Combinatorics.LozengeTiling.gammaKernelQ_succ`: complex Gamma kernels and forward/backward recursions.
- `Combinatorics.LozengeTiling.integrandRational`, `Combinatorics.LozengeTiling.poleFinset`, `Combinatorics.LozengeTiling.gammaKernelP_mul_gammaKernelQ_eq_rational`, `Combinatorics.LozengeTiling.differentiableOn_integrandRational`, `Combinatorics.LozengeTiling.differentiableOn_gammaKernelP_mul_gammaKernelQ`, `Combinatorics.LozengeTiling.isBigO_integrandRational`, `Combinatorics.LozengeTiling.isBigO_gammaKernelP_mul_gammaKernelQ`: rational simplification, pole/zero classification, holomorphicity, and large-`|z|` bounds.
- `Combinatorics.LozengeTiling.verticalLineIntegral_gammaKernelP_mul_gammaKernelQ`: exact Bromwich vertical-line evaluation via Chu–Vandermonde.

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Petrov 2013](https://doi.org/10.1007/s00440-013-0532-x), *Asymptotics of random lozenge tilings via Gelfand–Tsetlin schemes*; [Petrov 2014](https://doi.org/10.1214/12-aop823), *Asymptotics of uniformly random lozenge tilings of polygons. Gaussian free field*; [Kenyon 2008](https://doi.org/10.1007/s00220-008-0511-8), *Height Fluctuations in the Honeycomb Dimer Model*


### Kasteleyn Determinantal Correlation Kernel and Boundary Recursion for Lozenge Tilings

`PaperLib.Combinatorics.Tiling.Lozenge.KasteleynCorrelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/Lozenge/KasteleynCorrelation.lean) · 24 public theorems · 21 definitions · 1,476 lines

Flags: 2 formalization caveats

This module proves Kasteleyn's enumeration theorem, the determinantal edge-correlation kernel formula, and the inverse Kasteleyn boundary-value recursion for planar lozenge-tiling domains under standard Lean axioms:

- `Combinatorics.LozengeTiling.LozengeDomain`, `Combinatorics.LozengeTiling.DimerCovering`, `Combinatorics.LozengeTiling.LozengeDomain.IsTileable`, `Combinatorics.LozengeTiling.LozengeDomain.IsHeightCompatible`, `Combinatorics.LozengeTiling.LozengeDomain.IsBoundaryHeightCoherent`: finite lozenge domains, dimer matchings, and boundary height coherence.
- `Combinatorics.LozengeTiling.perm_sign_eq_one_of_height_eq_on_boundary`, `Combinatorics.LozengeTiling.LozengeDomain.kasteleynMatrix`, `Combinatorics.LozengeTiling.isKasteleynDimerSigning_kasteleynMatrix`, `Combinatorics.LozengeTiling.abs_det_kasteleynMatrix_eq_card_dimerCovering`: Thurston unit-hexagon flip parity and Kasteleyn's enumeration theorem.
- `Combinatorics.LozengeTiling.LozengeDomain.inverseKasteleyn`, `Combinatorics.LozengeTiling.kasteleynMatrix_mul_inverseKasteleyn`, `Combinatorics.LozengeTiling.inverseKasteleyn_mul_kasteleynMatrix`, `Combinatorics.LozengeTiling.dimerEdgeProbability_eq_mul_det_inverseKasteleyn`: canonical inverse Kasteleyn matrix and determinantal correlation kernel theorem.
- `Combinatorics.LozengeTiling.LozengeDomain.IsBlueBoundaryTriangle`, `Combinatorics.LozengeTiling.LozengeDomain.extendedInverseKasteleyn`, `Combinatorics.LozengeTiling.extendedInverseKasteleyn_unique_of_recursion`: blue boundary triangles and unique boundary-recursion characterization.
- `Combinatorics.LozengeTiling.unitHexagonDomain`, `Combinatorics.LozengeTiling.unitHexagonDomain_witness`, `Combinatorics.LozengeTiling.puncturedClusterDomain_counterexample`: positive unit-hexagon witness and topological sharpness counterexample (`det K = 0 ≠ 2`).

**Public declarations** (extracted from source; the module docstring lists none)

`LozengeDomain`, `ofVertices`, `mem_whiteTriangles_ofVertices`, `mem_blueTriangles_ofVertices`, `vertices`, `subset_vertices_of_mem_white`, `subset_vertices_of_mem_blue`, `IsInteriorVertex`, `boundaryVertices`, `mem_boundaryVertices`, `DimerCovering`, `IsTileable`, `isTileable_iff`, `IsHeightCompatible`, `isHeightCompatible_iff`, `IsHeightCompatible.add_const`, `IsBoundaryHeightCoherent`, `isBoundaryHeightCoherent_iff`, `perm_sign_eq_one_of_height_eq_on_boundary`, `intKasteleynMatrix`, `kasteleynMatrix`, `intKasteleynMatrix_apply`, `kasteleynMatrix_apply`, `exists_kasteleynDimerSigning_and_det`, `isKasteleynDimerSigning_kasteleynMatrix`, `abs_det_kasteleynMatrix_eq_card_dimerCovering`, `inverseKasteleyn`, `kasteleynMatrix_mul_inverseKasteleyn`, `inverseKasteleyn_mul_kasteleynMatrix`, `dimerEdgeProbability_eq_mul_det_inverseKasteleyn`, `IsVerticalBlueBoundaryTriangle`, `IsUnitSlopeBlueBoundaryTriangle`, `IsHorizontalBlueBoundaryTriangle`, `IsBlueBoundaryTriangle`, `isBlueBoundaryTriangle_iff`, `extendedInverseKasteleyn`, `extendedInverseKasteleyn_of_mem`, `extendedInverseKasteleyn_of_notMem_blue`, `extendedInverseKasteleyn_unique_of_recursion`, `unitHexagonDomain` …

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Petrov 2013](https://doi.org/10.1007/s00440-013-0532-x), *Asymptotics of random lozenge tilings via Gelfand–Tsetlin schemes*; [Petrov 2014](https://doi.org/10.1214/12-aop823), *Asymptotics of uniformly random lozenge tilings of polygons. Gaussian free field*; [Kenyon 2008](https://doi.org/10.1007/s00220-008-0511-8), *Height Fluctuations in the Honeycomb Dimer Model*


### Uniform Stirling Asymptotics for the Tiling Kernels $P$ and $Q$

`PaperLib.Combinatorics.Tiling.Lozenge.KernelAsymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/Lozenge/KernelAsymptotics.lean) · 29 public theorems · 7 definitions · 685 lines

This module derives the uniform slit-plane Stirling asymptotics for the complex lozenge-tiling kernels `gammaKernelP` and `gammaKernelQ` away from the real branch cuts $(-\infty, x - s] \cup [x, \infty)$ and $(-\infty, y - t] \cup [y, \infty)$:

1. **Uniform slit-plane Spira Stirling bound**: building on the order-$2$ periodic Bernoulli integral representation `Complex.stirlingRemainder_eq_integral` (`SectorialStirling.lean`) and the sectorial Stirling framework `TauCeti.norm_logGamma_sub_stirling_le` / `Complex.norm_logGamma_sub_stirlingApprox_le`, proves `norm_logGamma_sub_stirling_le_of_dist`: for every $\zeta \in \mathbb{C} \setminus (-\infty, 0]$ at distance at least $d > 0$ from $(-\infty, 0]$, $\|\mathrm{logGamma}(\zeta) - ((\zeta - 1/2) \log \zeta - \zeta + \tfrac{1}{2}\log(2\pi))\| \le 4 / d$, together with the shifted form for $\mathrm{logGamma}(\zeta + 1)$.
2. **Branch alignment and logarithmic Stirling expansions**: defines the holomorphic branches `logGammaKernelP` and `logGammaKernelQ` via `TauCeti.logGamma` on `Complex.slitPlane`, proves exact exponentiation identities to `realGammaKernelP`/`gammaKernelP` and `realGammaKernelQ`/`gammaKernelQ`, and establishes explicit $O(1/(n s) + 1/(n \delta))$ (and $O(1/(\delta n))$ for $\delta \le s$, resp. $\delta \le t$) bounds on the logarithmic expansions.
3. **Multiplicative uniform Stirling bounds**: deduces explicit relative multiplicative error bounds for `realGammaKernelP`, `gammaKernelP`, `realGammaKernelQ`, and `gammaKernelQ` when $\delta n$ is sufficiently large, together with concrete numerical evaluation and slit-boundary sharpness witnesses.

**Main declarations**

- `Combinatorics.LozengeTiling.norm_logGamma_sub_stirling_le_of_dist`, `Combinatorics.LozengeTiling.norm_logGamma_add_one_sub_stirling_le_of_dist`: uniform slit-plane Stirling error bounds controlled by $\mathrm{dist}(\zeta, (-\infty, 0])$.
- `Combinatorics.LozengeTiling.stirlingAction`, `Combinatorics.LozengeTiling.stirlingLogP`, `Combinatorics.LozengeTiling.stirlingLogQ`, `Combinatorics.LozengeTiling.logGammaKernelP`, `Combinatorics.LozengeTiling.logGammaKernelQ`: holomorphic action and Stirling branches.
- `Combinatorics.LozengeTiling.exp_logGammaKernelP`, `Combinatorics.LozengeTiling.exp_logGammaKernelQ`, `Combinatorics.LozengeTiling.exp_logGammaKernelP_eq_gammaKernelP`, `Combinatorics.LozengeTiling.exp_logGammaKernelQ_eq_gammaKernelQ`: slit-plane branch alignment identities.
- `Combinatorics.LozengeTiling.norm_logGammaKernelP_sub_stirlingLogP_le`, `Combinatorics.LozengeTiling.norm_logGammaKernelQ_sub_stirlingLogQ_le`: explicit additive logarithmic Stirling bounds.
- `Combinatorics.LozengeTiling.norm_realGammaKernelP_div_exp_stirlingLogP_sub_one_le`, `Combinatorics.LozengeTiling.norm_gammaKernelP_div_exp_stirlingLogP_sub_one_le`, `Combinatorics.LozengeTiling.norm_realGammaKernelQ_div_exp_stirlingLogQ_sub_one_le`, `Combinatorics.LozengeTiling.norm_gammaKernelQ_div_exp_stirlingLogQ_sub_one_le`: explicit multiplicative Stirling bounds.

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Petrov 2013](https://doi.org/10.1007/s00440-013-0532-x), *Asymptotics of random lozenge tilings via Gelfand–Tsetlin schemes*; [Petrov 2014](https://doi.org/10.1214/12-aop823), *Asymptotics of uniformly random lozenge tilings of polygons. Gaussian free field*; [Kenyon 2008](https://doi.org/10.1007/s00220-008-0511-8), *Height Fluctuations in the Honeycomb Dimer Model*


### Planar Triangular Lattice Lozenges, Kasteleyn Gauge Weights, and Height Functions

`PaperLib.Combinatorics.Tiling.Lozenge.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/Lozenge/Lattice.lean) · 80 public theorems · 15 definitions · 987 lines

This module builds reusable combinatorial infrastructure on top of `SimpleGraph.triangularLatticeGraph` ($\mathbb{Z} \times \mathbb{Z}$) for planar lozenge tilings and dimer coverings:

1. **Shifted real embedding and triangular real norm**: `toShiftedReal` embeds each lattice vertex $(x, s) \in \mathbb{Z} \times \mathbb{Z}$ as $(x - 1/2, s) \in \mathbb{R} \times \mathbb{R}$, and `triangularRealNorm` bridges `Combinatorics.Grid.triangularNorm` and `Combinatorics.Grid.triangularDist` to $\mathbb{R} \times \mathbb{R}$.
2. **Blue and white triangles, dual adjacency, and lozenge types**: encodes the bicolored triangular faces `blueTriangleVertices` and `whiteTriangleVertices`, the bipartite dual adjacency relation `DualAdj` (equivalent to sharing two vertices), explicit $3$-element `dualNeighbors`, the three tile orientations `LozengeType` (`typeI | typeII | typeIII`), and the $4$-vertex lozenge vertex sets `lozengeVertices`.
3. **Kasteleyn weights, exact gauge factorization, and 6-cycle sign condition**: defines the signed Kasteleyn weight `kasteleynWeight` ($+1$ for `typeIII`, $-1$ for `typeI`/`typeII`, $0$ otherwise), proves the exact gauge factorization `kasteleynWeight w b = (w.2.negOnePow : ℤ) * (b.2.negOnePow : ℤ)` on dual edges, deduces unit product $+1$ on arbitrary closed bipartite dual cycles and on the $6$-cycle `vertexDualCycle v` around any vertex $v$ ($4$ edges of weight $-1$ and $2$ edges of weight $+1$), and proves the discrete Kasteleyn operator identity.
4. **Discrete height functions and matching compatibility**: defines `IsDiscreteHeightOn` and `IsLozengeHeightCompatible`, proves edge-increment `_iff` characterizations for all three lozenge types, and verifies positive and negative witnesses on the unit hexagon `Combinatorics.Grid.triangularBall (0, 0) 1`.

**Main declarations**

- `Combinatorics.LozengeTiling.toShiftedReal`, `Combinatorics.LozengeTiling.triangularRealNorm`, `Combinatorics.LozengeTiling.triangularNorm_cast_eq_triangularRealNorm`, `Combinatorics.LozengeTiling.triangularLatticeGraph_adj_iff_toShiftedReal`: shifted real embedding and norm/distance bridge.
- `Combinatorics.LozengeTiling.blueTriangleVertices`, `Combinatorics.LozengeTiling.whiteTriangleVertices`, `Combinatorics.LozengeTiling.DualAdj`, `Combinatorics.LozengeTiling.dualNeighbors`, `Combinatorics.LozengeTiling.dualAdj_iff_card_inter_eq_two`: bicolored triangular faces and bipartite dual adjacency.
- `Combinatorics.LozengeTiling.LozengeType`, `Combinatorics.LozengeTiling.blueOfLozengeType`, `Combinatorics.LozengeTiling.lozengeTypeOf`, `Combinatorics.LozengeTiling.lozengeVertices`, `Combinatorics.LozengeTiling.card_lozengeVertices_eq_four_iff`: lozenge orientations and $4$-vertex rhombi.
- `Combinatorics.LozengeTiling.kasteleynWeight`, `Combinatorics.LozengeTiling.kasteleynWeight_eq_negOnePow_mul`, `Combinatorics.LozengeTiling.kasteleynWeight_cast_eq_neg_one_zpow`, `Combinatorics.LozengeTiling.vertexDualCycle`, `Combinatorics.LozengeTiling.vertexDualCycle_count_neg_one`, `Combinatorics.LozengeTiling.vertexDualCycle_prod_weights`, `Combinatorics.LozengeTiling.kasteleynWeight_closed_walk_prod_eq_one`, `Combinatorics.LozengeTiling.sum_dualNeighbors_kasteleynWeight_mul`: Kasteleyn weights, gauge factorization, and face/cycle sign identities.
- `Combinatorics.LozengeTiling.IsDiscreteHeightOn`, `Combinatorics.LozengeTiling.IsLozengeHeightCompatible`, `Combinatorics.LozengeTiling.isDiscreteHeightOn_lozengeVertices_of_compatible`: discrete height functions, lozenge edge-increment equivalences, and unit-hexagon witnesses.

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Lovász & Plummer 2009](https://doi.org/10.1090/chel/367), *Matching Theory*; [Kasteleyn 1961](https://doi.org/10.1016/0031-8914(61)90063-5), *The statistics of dimers on a lattice*; [Cohn, Kenyon & Propp 2000](https://doi.org/10.1090/s0894-0347-00-00355-6), *A variational principle for domino tilings*; [Kenyon & Okounkov 2007](https://doi.org/10.1007/s11511-007-0021-0), *Limit shapes and the complex Burgers equation*


### Lozenge Surface Tension, Admissible Continuum Heights, Obstacles, and Complex Slope

`PaperLib.Combinatorics.Tiling.Lozenge.SurfaceTension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/Lozenge/SurfaceTension.lean) · 46 public theorems · 20 definitions · 1,181 lines

Flags: 4 formalization caveats · states conjecture(s)

This module develops the continuum variational and complex-slope calculus for planar lozenge tilings under standard Lean axioms:

1. **Slope triangles and asymmetric slope gauge**: defines the open liquid slope triangle `liquidSlopeTriangle` (`0 < s < 1`, `-1 < t < 0`, `0 < s + t`), the closed slope triangle `closedSlopeTriangle`, the three frozen vertices `frozenSlopeVertices = {(0, 0), (1, 0), (1, -1)}`, and the asymmetric continuum gauge `asymmetricSlopeGauge v = max 0 (max v.1 (v.1 - v.2))` (`sup_{p ∈ closedSlopeTriangle} ⟨p, v⟩`).
2. **Admissible continuum heights, canonical obstacles, and unit-hexagon witness**: defines `IsAdmissibleHeight`, `admissibleExtensions`, `lowerObstacle`, `upperObstacle`, and `obstacleTrivialSet`; proves Rademacher admissibility for globally `asymmetricSlopeGauge`-bounded functions (`isAdmissibleHeight_of_asymmetricSlopeGauge`), obstacle sandwich bounds and trivial-set freezing, and an explicit continuum unit-hexagon witness with empty trivial set (`obstacleTrivialSet = ∅`).
3. **Lobachevsky surface tension and entropy functional**: defines `lozengeSurfaceTension` via `HyperbolicSurface.lobachevsky` and `lozengeEntropy`, proves reflection and boundary vanishing of `lozengeSurfaceTension` on `closedSlopeTriangle \ liquidSlopeTriangle`, and computes exact partial derivatives on `liquidSlopeTriangle`.
4. **Kenyon–Okounkov complex slope, characteristic map, and complex Burgers equivalence**: defines `complexSlopeOfGradient : ℝ × ℝ → ℂ` taking `liquidSlopeTriangle` into `{z : ℂ | z.im < 0}`, proves the argument characterizations `arg (f p) = -π p.1` and `arg (f p + 1) = π p.2` together with `log ‖f p + 1‖ = ∂₁σ(p)` and `log ‖f p‖ = ∂₂σ(p)`, proves global injectivity of `characteristicMap` on the liquid region, proves the equivalence between the Euler–Lagrange + curl-free PDE system and the complex Burgers equation `∂_s f + ∂_x f * (f / (f + 1)) = 0`, and records `KenyonOkounkovGFFConjecture`.

**Main declarations**

- `Combinatorics.LozengeTiling.liquidSlopeTriangle`, `Combinatorics.LozengeTiling.closedSlopeTriangle`, `Combinatorics.LozengeTiling.frozenSlopeVertices`, `Combinatorics.LozengeTiling.asymmetricSlopeGauge`: slope triangles and support gauge.
- `Combinatorics.LozengeTiling.IsAdmissibleHeight`, `Combinatorics.LozengeTiling.admissibleExtensions`, `Combinatorics.LozengeTiling.lowerObstacle`, `Combinatorics.LozengeTiling.upperObstacle`, `Combinatorics.LozengeTiling.obstacleTrivialSet`, `Combinatorics.LozengeTiling.obstacleTrivialSet_continuumUnitHexagon_eq_empty`: continuum admissible heights, canonical obstacles, and non-degenerate hexagon witness.
- `Combinatorics.LozengeTiling.lozengeSurfaceTension`, `Combinatorics.LozengeTiling.lozengeEntropy`, `Combinatorics.LozengeTiling.lozengeSurfaceTension_eq_zero_of_boundary`, `Combinatorics.LozengeTiling.hasDerivAt_lozengeSurfaceTension_fst`, `Combinatorics.LozengeTiling.hasDerivAt_lozengeSurfaceTension_snd`: Lobachevsky surface tension, boundary vanishing, and gradient formulas.
- `Combinatorics.LozengeTiling.complexSlopeOfGradient`, `Combinatorics.LozengeTiling.characteristicSlope`, `Combinatorics.LozengeTiling.characteristicMap`, `Combinatorics.LozengeTiling.characteristicMap_injOn`, `Combinatorics.LozengeTiling.HasComplexBurgers`, `Combinatorics.LozengeTiling.hasComplexBurgers_iff_eulerLagrange`, `Combinatorics.LozengeTiling.KenyonOkounkovGFFConjecture`: Kenyon–Okounkov complex slope, characteristic injectivity, complex Burgers equivalence, and open GFF distribution conjecture.

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Cohn, Kenyon & Propp 2000](https://doi.org/10.1090/s0894-0347-00-00355-6), *A variational principle for domino tilings*; [Kenyon & Okounkov 2007](https://doi.org/10.1007/s11511-007-0021-0), *Limit shapes and the complex Burgers equation*; [De Silva & Savin 2010](https://doi.org/10.1215/00127094-2010-004), *Minimizers of convex functionals arising in random surfaces*; [Kenyon 2008](https://doi.org/10.1007/s00220-008-0511-8), *Height Fluctuations in the Honeycomb Dimer Model*; [Petrov 2014](https://doi.org/10.1214/12-aop823), *Asymptotics of uniformly random lozenge tilings of polygons. Gaussian free field*


### Continuity and Strict Concavity of the Lozenge Surface Tension

`PaperLib.Combinatorics.Tiling.Lozenge.SurfaceTensionConcavity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/Lozenge/SurfaceTensionConcavity.lean) · 8 public theorems · 1 definitions · 539 lines

This module establishes the regularity and concavity properties of the planar lozenge-tiling surface tension `Combinatorics.LozengeTiling.lozengeSurfaceTension` under standard Lean axioms:

- Global continuity of `lozengeSurfaceTension` on `ℝ × ℝ` via the continuity of the Lobachevsky integral `lobachevsky`.
- Strict concavity of `lozengeSurfaceTension` on `liquidSlopeTriangle`, proved by computing the second directional derivative along segments in `liquidSlopeTriangle` and verifying that the Hessian quadratic form is strictly negative definite via the triangle-angle cotangent identity.
- Concavity and nonnegativity on `closedSlopeTriangle`, unique global maximization at the barycenter `(2 / 3, -1 / 3)`, and the exact equality characterization for midpoint concavity.

**Main results**

- `PaperLib.Combinatorics.Tiling.Lozenge.continuous_lozengeSurfaceTension`
- `PaperLib.Combinatorics.Tiling.Lozenge.strictConcaveOn_lozengeSurfaceTension`
- `PaperLib.Combinatorics.Tiling.Lozenge.concaveOn_lozengeSurfaceTension`
- `PaperLib.Combinatorics.Tiling.Lozenge.lozengeSurfaceTension_nonneg`
- `PaperLib.Combinatorics.Tiling.Lozenge.lozengeSurfaceTension_lt_barycenter`
- `PaperLib.Combinatorics.Tiling.Lozenge.lozengeSurfaceTension_le_barycenter`
- `PaperLib.Combinatorics.Tiling.Lozenge.lozengeSurfaceTension_barycenter_pos`
- `PaperLib.Combinatorics.Tiling.Lozenge.lozengeSurfaceTension_midpoint_eq_cases`

**Literature-linked results**

- *theorem, close match* — Proves continuity, strict concavity on the liquid slope triangle, concavity on the closed slope triangle, nonnegativity, strict maximization at the barycenter, and midpoint-equality dichotomy for planar lozenge surface tension. (8 declarations; Cohn, Kenyon & Propp 2000; De Silva & Savin 2010)

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Cohn, Kenyon & Propp 2000](https://doi.org/10.1090/s0894-0347-00-00355-6), *A variational principle for domino tilings*; [De Silva & Savin 2010](https://doi.org/10.1215/00127094-2010-004), *Minimizers of convex functionals arising in random surfaces*


### Existence of Continuum Entropy Maximizers for Planar Lozenge Tilings

`PaperLib.Combinatorics.Tiling.Lozenge.VariationalExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/Lozenge/VariationalExistence.lean) · 12 public theorems · 2 definitions · 1,417 lines

This module proves the existence half of the continuum Cohn–Kenyon–Propp / De Silva–Savin variational principle for planar lozenge-tiling height functions under standard Lean axioms:

1. **Local gauge characterization and closure of admissible extensions**: proves via Rademacher's theorem, Tonelli's theorem, and one-dimensional absolute-continuity FTC that `IsAdmissibleHeight` is equivalent on open domains to local `asymmetricSlopeGauge` control, deducing closure of `admissibleExtensions R h` under pointwise limits, `min`, `max`, and convex combinations.
2. **Upper semicontinuity and existence**: proves via box-averaged gradients, Jensen's inequality, Fubini's theorem, the Lebesgue differentiation theorem, and the Arzelà–Ascoli theorem that `lozengeEntropy R` attains its maximum on `admissibleExtensions R h`.

**Main results**

- `PaperLib.Combinatorics.Tiling.Lozenge.exists_entropy_maximizer`: existence of an entropy maximizer in `admissibleExtensions R h` on any nonempty bounded open domain `R ⊆ ℝ × ℝ`.
- `PaperLib.Combinatorics.Tiling.Lozenge.min_mem_admissibleExtensions`, `PaperLib.Combinatorics.Tiling.Lozenge.max_mem_admissibleExtensions`, `PaperLib.Combinatorics.Tiling.Lozenge.convex_comb_isAdmissibleHeight`: lattice and convexity closure of admissible height functions.
- `PaperLib.Combinatorics.Tiling.Lozenge.eq_sub_of_ae_gradientPair_eq_ball`: local constancy of differences of Lipschitz height functions with a.e. equal gradients.

**Literature-linked results**

- *theorem, close match* — Proves closure properties of admissible continuum height functions, upper semicontinuity of lozenge entropy, and existence of an entropy maximizer on nonempty bounded open planar domains. (12 declarations; Cohn, Kenyon & Propp 2000; De Silva & Savin 2010)

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Cohn, Kenyon & Propp 2000](https://doi.org/10.1090/s0894-0347-00-00355-6), *A variational principle for domino tilings*; [De Silva & Savin 2010](https://doi.org/10.1215/00127094-2010-004), *Minimizers of convex functionals arising in random surfaces*


### Lozenge Variational Principle, Kenyon–Okounkov Regularity, and Polygonal Arctic Pillars

`PaperLib.Combinatorics.Tiling.Lozenge.VariationalPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/Lozenge/VariationalPillars.lean) · 6 public theorems · 7 definitions · 504 lines

Flags: **2 megatheorems** (stated, not proved) · 1 result depend on megatheorems · 1 formalization caveat

This module provides the continuum polygon domain carrier `LozengePolygon`, unmarked theorems proved under standard Lean axioms (strict positivity of liquid surface tension, the frozen-plane base case, and the full Cohn–Kenyon–Propp / De Silva–Savin unique variational entropy maximizer theorem), and the remaining atomic peer-reviewed megatheorem pillars for lozenge-tiling limit shapes:

1. **Standard-Lean-axioms theorems**:
- `lozengeSurfaceTension_barycenter_pos`: proves `0 < lozengeSurfaceTension (2 / 3, -1 / 3)` via the exact first-derivative monotonicity along `s ↦ (s, -1 / 3)` on `[1 / 3, 2 / 3]`.
- `unique_admissible_and_maximizer_unitSquare_typeI`: proves that on the open unit square `(0, 1) ×ˢ (0, 1)` with type-I frozen affine boundary data `u ↦ u.1 + c`, every admissible extension agrees identically with `u ↦ u.1 + c` on `[0, 1] ×ˢ [0, 1]` and is the unique maximizer of `lozengeEntropy` (with zero entropy and empty liquid region).
- `cohn_kenyon_propp_unique_entropy_maximizer` (Cohn–Kenyon–Propp 2001 *J. Amer. Math. Soc.* Sec. 2; De Silva–Savin 2010 *Duke Math. J.* Prop. 4.5): proved under standard Lean axioms via `PaperLib.Combinatorics.Tiling.Lozenge.exists_unique_entropy_maximizer`.
2. **Polygonal domain carrier (`LozengePolygon`), natural boundary slopes, and mesh convergence**:
- `HasCyclicLozengeEdgeSlope`: simply connected bounded open polygon formed by `3 * d` (`1 ≤ d`) counterclockwise segments cycling through slopes `0`, `1`, and `∞`.
- `HasPolygonEdgeBoundarySlope`: natural frozen (extremal-slope) boundary-height condition along the `3 * d` boundary segments (`h u - h v = u.1 - v.1` on horizontal edges and `h u = h v` on unit-slope and vertical edges).
- `ConvergesToContinuumDomain`: discrete domain and boundary-height convergence (`n⁻¹ R_n ⊆ R`, `Hausdorff/infDist → 0`, `n⁻¹ h_n(n v_n) → h(v)`).
3. **Published megatheorem pillars** (each atomic with `< 8` top-level `∧` clauses) and deductive `@[megatheorem_corollary]`:
- `kenyon_okounkov_liquid_analytic_euler_lagrange` (Kenyon–Okounkov 2007 *Acta Math.* Thm. 1 & Cor. 1; De Silva–Savin 2010 *Duke Math. J.* Thm. 1.2) + deductive `@[megatheorem_corollary]` `kenyon_okounkov_complex_burgers` proved via `hasComplexBurgers_iff_eulerLagrange` and `characteristicMap_injOn`.
- `astala_duse_prause_zhong_polygonal_arctic_and_obstacles` (Astala–Duse–Prause–Zhong 2026 *Comm. Pure Appl. Math.* Thms. 6.13, 7.5 & 8.2; Kenyon–Okounkov 2007 *Acta Math.* Thm. 2) under `HasPolygonEdgeBoundarySlope`.

**Megatheorems (literature results taken as axioms)**

- `kenyon_okounkov_liquid_analytic_euler_lagrange` — Kenyon–Okounkov Real-Analyticity, Euler–Lagrange Criticality, and Local Characteristic Relation [Kenyon & Okounkov 2007; De Silva & Savin 2010]
- `astala_duse_prause_zhong_polygonal_arctic_and_obstacles` — Astala–Duse–Prause–Zhong / Kenyon–Okounkov Polygonal Obstacles and Arctic Boundary Theorem [Astala, Duse, Prause & Zhong 2025; Kenyon & Okounkov 2007]

**Main declarations**

- `PaperLib.Combinatorics.LozengeTiling.LozengePolygon`, `PaperLib.Combinatorics.LozengeTiling.HasPolygonEdgeBoundarySlope`, `PaperLib.Combinatorics.LozengeTiling.ConvergesToContinuumDomain`, `PaperLib.Combinatorics.LozengeTiling.liquidRegionOf`, `PaperLib.Combinatorics.LozengeTiling.HasLozengeEulerLagrange`, `PaperLib.Combinatorics.LozengeTiling.variationalMaximizer`: polygonal domains, natural frozen boundary slopes, discrete-to-continuum domain convergence, liquid region, Euler–Lagrange criticality, and canonical variational maximizer.
- `PaperLib.Combinatorics.LozengeTiling.lozengeSurfaceTension_barycenter_pos`, `PaperLib.Combinatorics.LozengeTiling.unique_admissible_and_maximizer_unitSquare_typeI`, `PaperLib.Combinatorics.LozengeTiling.cohn_kenyon_propp_unique_entropy_maximizer`: unmarked theorems under standard Lean axioms.
- `PaperLib.Combinatorics.LozengeTiling.kenyon_okounkov_liquid_analytic_euler_lagrange`, `PaperLib.Combinatorics.LozengeTiling.kenyon_okounkov_complex_burgers`, `PaperLib.Combinatorics.LozengeTiling.astala_duse_prause_zhong_polygonal_arctic_and_obstacles`: published complex-Burgers and polygonal arctic-boundary pillars.

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Cohn, Kenyon & Propp 2000](https://doi.org/10.1090/s0894-0347-00-00355-6), *A variational principle for domino tilings*; [Kenyon & Okounkov 2007](https://doi.org/10.1007/s11511-007-0021-0), *Limit shapes and the complex Burgers equation*; [De Silva & Savin 2010](https://doi.org/10.1215/00127094-2010-004), *Minimizers of convex functionals arising in random surfaces*; [Astala, Duse, Prause & Zhong 2025](https://doi.org/10.1002/cpa.70014), *Dimer models and conformal structures*


### Continuum Variational Principle for Planar Lozenge Tilings

`PaperLib.Combinatorics.Tiling.Lozenge.VariationalPrinciple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/Lozenge/VariationalPrinciple.lean) · 4 public theorems · 0 definitions · 779 lines

This module completes the proof of the continuum Cohn–Kenyon–Propp / De Silva–Savin variational principle for planar lozenge-tiling height functions under standard Lean axioms by proving uniqueness of the entropy maximizer on `closure R` and combining it with `PaperLib.Combinatorics.Tiling.Lozenge.exists_entropy_maximizer`:

1. **Stampacchia's lemma** (`ae_gradientPair_eq_of_eqOn`): via the Lebesgue density theorem (`IsUnifLocDoublingMeasure.ae_tendsto_measure_inter_div`), two `2`-Lipschitz height functions on `closure R` that agree on a measurable subset `E ⊆ R` have equal gradients a.e. on `E`.
2. **Modular lattice identity** (`lozengeEntropy_min_add_max`): for any two admissible extensions `H₁, H₂ ∈ admissibleExtensions R h`, `lozengeEntropy R (min H₁ H₂) + lozengeEntropy R (max H₁ H₂) = lozengeEntropy R H₁ + lozengeEntropy R H₂`.
3. **Uniqueness on `closure R`** (`eqOn_closure_of_isEntropyMaximizer`): reducing to ordered maximizers `H₁ ≤ H₂`, concavity forces a.e. equality of surface tension with the midpoint `H_mid = (H₁ + H₂) / 2`. If `∇ H₁ = ∇ H₂` a.e. on `W = {u ∈ R | H₁ u < H₂ u}`, local constancy on a connected component of `W` contradicts the boundary condition on `frontier R`; otherwise a small barycenter-tilt competitor `G_ε = max H₁ (min H₂ ((1 - ε) H_mid + ε A))` strictly increases entropy, contradicting maximality.

**Main results**

- `PaperLib.Combinatorics.Tiling.Lozenge.ae_gradientPair_eq_of_eqOn`: Stampacchia's lemma for `2`-Lipschitz height functions on open domains in `ℝ × ℝ`.
- `PaperLib.Combinatorics.Tiling.Lozenge.lozengeEntropy_min_add_max`: modular entropy identity for pointwise `min` and `max`.
- `PaperLib.Combinatorics.Tiling.Lozenge.eqOn_closure_of_isEntropyMaximizer`: any two entropy maximizers in `admissibleExtensions R h` agree identically on `closure R`.
- `PaperLib.Combinatorics.Tiling.Lozenge.exists_unique_entropy_maximizer`: existence and uniqueness on `closure R` of the continuum variational entropy maximizer on any nonempty bounded open domain `R ⊆ ℝ × ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves Stampacchia's lemma, the modular lattice entropy identity, uniqueness of entropy maximizers on `closure R`, and the Cohn–Kenyon–Propp / De Silva–Savin continuum variational principle under standard Lean axioms. (4 declarations; Cohn, Kenyon & Propp 2000; De Silva & Savin 2010)

**Sources**: [Gorin 2021](https://doi.org/10.1017/9781108921183), *Lectures on Random Lozenge Tilings*; [Cohn, Kenyon & Propp 2000](https://doi.org/10.1090/s0894-0347-00-00355-6), *A variational principle for domino tilings*; [De Silva & Savin 2010](https://doi.org/10.1215/00127094-2010-004), *Minimizers of convex functionals arising in random surfaces*


### $\mathrm{SL}_2$-Tilings, Dodgson Condensation, and Tame Rank Bounds

`PaperLib.Combinatorics.Tiling.Sl2Tiling.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Tiling/Sl2Tiling/Basic.lean) · 124 public theorems · 11 definitions · 953 lines

Algebraic and linear-algebraic foundations of bi-infinite $\mathrm{SL}_2$-tilings `M : Matrix ℤ ℤ R` over arbitrary commutative rings, integral domains, and fields, following Assem–Reutenauer–Smith and Bergeron–Reutenauer: local `2 × 2`, `3 × 3`, and `m × n` blocks and rank deficiency; tame and wild entries and tilings with dihedral, sign, and ring-homomorphism symmetries; the canonical anti-periodic identity tiling; division-free `3 × 3` Dodgson condensation, corner-sum determinants, and zero neighborhoods; three-term linear recurrences, two-row span, and the universal `rank ≤ 2` bound for tame submatrices over fields; and the single-defect wild integer separation witness of rank `3` over `ℚ`.

**Main declarations**

- `PaperLib.Matrix.sl2Block2x2`, `PaperLib.Matrix.centeredBlock3x3`, `PaperLib.Matrix.contiguousBlock`, `PaperLib.Matrix.rankDeficiency`
- `PaperLib.Matrix.IsSl2Tiling`, `PaperLib.Matrix.IsTameEntry`, `PaperLib.Matrix.IsWildEntry`, `PaperLib.Matrix.IsTameSl2Tiling`, `PaperLib.Matrix.IsWildSl2Tiling`, `PaperLib.Matrix.antiPeriodicIdTiling`
- `PaperLib.Matrix.IsSl2Tiling.mul_det_centeredBlock3x3_eq_zero`, `PaperLib.Matrix.IsSl2Tiling.det_centeredBlock3x3_eq`, `PaperLib.Matrix.IsSl2Tiling.orthogonal_mul_of_eq_zero`, `PaperLib.Matrix.IsSl2Tiling.int_orthogonal_of_eq_zero`, `PaperLib.Matrix.IsSl2Tiling.eq_zero_of_isWildEntry`, `PaperLib.Matrix.IsSl2Tiling.exists_diag_ne_zero_of_isWildEntry`
- `PaperLib.Matrix.IsTameSl2Tiling.exists_row_recurrence`, `PaperLib.Matrix.IsTameSl2Tiling.row_mem_span_pair`, `PaperLib.Matrix.IsTameSl2Tiling.rank_submatrix_le_two`, `PaperLib.Matrix.IsTameSl2Tiling.rank_contiguousBlock_map_le_two`
- `PaperLib.Matrix.singleDefectSl2Tiling`, `PaperLib.Matrix.isSl2Tiling_singleDefectSl2Tiling`, `PaperLib.Matrix.isWildSl2Tiling_singleDefectSl2Tiling`, `PaperLib.Matrix.rank_contiguousBlock_singleDefectSl2Tiling_eq_three`

**Literature-linked results**

- *theorem, close match* — Formalized theorems, structural lemmas, and inequalities for SL2-tilings of the plane, unimodular 2x2 diamond determinants, and Conway-Coxeter frieze patterns. (124 declarations; Morier-Genoud 2015; Assem & Dupont 2011; Abeles 2008; Coxeter 1971)

**Sources**: [Gekhtman, Shapiro & Vainshtein 2010](https://doi.org/10.1090/surv/167), *Cluster Algebras and Poisson Geometry*; [van Lint & Wilson 2001](https://doi.org/10.1017/cbo9780511987045), *A Course in Combinatorics*; [Morier-Genoud 2015](https://doi.org/10.1112/blms/bdv070), *Coxeter's frieze patterns at the crossroads of algebra, geometry and combinatorics*; [Assem & Dupont 2011](https://doi.org/10.1016/j.jpaa.2010.12.013), *Friezes and a construction of the Euclidean cluster variables*; [Abeles 2008](https://doi.org/10.1016/j.laa.2007.11.022), *Dodgson condensation: The historical and mathematical development of an experimental method*; [Coxeter 1971](https://doi.org/10.4064/aa-18-1-297-310), *Frieze patterns*


