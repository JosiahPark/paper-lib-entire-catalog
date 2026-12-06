# Polytope — UniqueSinkOrientation – UnitTransitFlow

Area `PaperLib.Combinatorics.Polytope` of DeepMind's PaperLib: 93 modules, 3,339 public theorems, 875 definitions. This file is part 2 of 2 (3 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `UniqueSinkOrientation/Basic` | 53 | Unique Sink Orientations of the Boolean Hypercube: Foundations |
| `UniqueSinkOrientation/Decomposable` | 18 | Decomposable Cube Orientations, Linear Orientations, and Separation Witnesses |
| `UnitTransitFlow/BoardTilingFlow` | 22 | Unit Transit Flows on Ordered Digraphs and One-Dimensional Board Tilings |

### Unique Sink Orientations of the Boolean Hypercube: Foundations

`PaperLib.Combinatorics.Polytope.UniqueSinkOrientation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polytope/UniqueSinkOrientation/Basic.lean) · 53 public theorems · 14 definitions · 709 lines

This module develops the foundational definitions and structural API for orientations, subcubes, unique sink orientations (USOs), and decomposable (combed) orientations of the $n$-dimensional Boolean hypercube $\{0, 1\}^n$:

1. **Bit-flipping (`PaperLib.BooleanCube.flipBit`)**: flipping coordinate `i : Fin n` of a Boolean configuration `v : Fin n → Bool`, involution and injectivity lemmas, and compatibility `PaperLib.BooleanCube.euclidVertex_flipBit` with `PaperLib.BooleanCube.flipCoord`.
2. **Cube orientations (`PaperLib.BooleanCube.CubeOrientation`)**: edge-consistent orientations of the $n$-cube represented by `pointsUp : (Fin n → Bool) → Fin n → Bool` invariant under flipping coordinate `i`, together with the directed adjacency relation `PaperLib.BooleanCube.CubeOrientation.Adj`, asymmetry, edge totality, irreflexivity, and computable decidability.
3. **Orientations from injective vertex functions (`PaperLib.BooleanCube.CubeOrientation.ofInjOn`)**: orientations induced by functions `f` injective on `PaperLib.BooleanCube.hypercubeVertices (Fin n)` directing each edge `{v, flipBit v i}` toward the strictly larger endpoint value.
4. **Subcubes (`PaperLib.BooleanCube.Subcube`)**: nonempty faces of $\{0, 1\}^n$ parameterized by a free coordinate finset `free : Finset (Fin n)` and normalized fixed coordinates `fixedVal`, equipped with `SetLike`, `PaperLib.BooleanCube.Subcube.ext_carrier`, `PaperLib.BooleanCube.Subcube.univ`, coordinate restriction `PaperLib.BooleanCube.Subcube.restrict`, nonemptiness, and free-dimension drop `PaperLib.BooleanCube.Subcube.card_free_restrict`.
5. **Sinks, USOs, and decomposability**: `PaperLib.BooleanCube.CubeOrientation.IsSinkIn`, `PaperLib.BooleanCube.CubeOrientation.IsUniqueSinkOrientation`, `PaperLib.BooleanCube.CubeOrientation.IsCombedOn`, and `PaperLib.BooleanCube.CubeOrientation.IsDecomposable`, together with `_def` and `_iff` APIs.

**Main declarations**

- `PaperLib.BooleanCube.flipBit`, `PaperLib.BooleanCube.flipBit_def`, `PaperLib.BooleanCube.flipBit_apply_self`, `PaperLib.BooleanCube.flipBit_apply_of_ne`, `PaperLib.BooleanCube.flipBit_flipBit`, `PaperLib.BooleanCube.flipBit_ne_self`, `PaperLib.BooleanCube.euclidVertex_flipBit`: bit-flip operation on `Fin n → Bool`.
- `PaperLib.BooleanCube.CubeOrientation`, `PaperLib.BooleanCube.CubeOrientation.Adj`, `PaperLib.BooleanCube.CubeOrientation.adj_flipBit_iff`, `PaperLib.BooleanCube.CubeOrientation.adj_asymm`, `PaperLib.BooleanCube.CubeOrientation.adj_total_on_edge`, `PaperLib.BooleanCube.CubeOrientation.adj_irrefl`: orientations of the $n$-cube and directed adjacency.
- `PaperLib.BooleanCube.CubeOrientation.ofInjOn`, `PaperLib.BooleanCube.CubeOrientation.ofInjOn_adj_flipBit_iff`, `PaperLib.BooleanCube.CubeOrientation.ofInjOn_adj_iff`: orientations induced by injective vertex maps.
- `PaperLib.BooleanCube.Subcube`, `PaperLib.BooleanCube.Subcube.ext_carrier`, `PaperLib.BooleanCube.Subcube.univ`, `PaperLib.BooleanCube.Subcube.restrict`, `PaperLib.BooleanCube.Subcube.nonempty`, `PaperLib.BooleanCube.Subcube.mem_restrict_iff`, `PaperLib.BooleanCube.Subcube.card_free_restrict`: nonempty subcubes of $\{0, 1\}^n$.
- `PaperLib.BooleanCube.CubeOrientation.IsSinkIn`, `PaperLib.BooleanCube.CubeOrientation.isSinkIn_iff_forall_adj`, `PaperLib.BooleanCube.CubeOrientation.IsUniqueSinkOrientation`, `PaperLib.BooleanCube.CubeOrientation.IsCombedOn`, `PaperLib.BooleanCube.CubeOrientation.IsDecomposable`: subcube sinks, unique sink orientations, and combed/decomposable orientations.

**Literature-linked results**

- *theorem, close match* — Establishes closure of unique sink orientations under reversal, coordinate permutation, and subcube restriction, together with combed-orientation characterizations. (53 declarations; Szabó & Welzl 2001; Gärtner, Morris & Rüst 2007; Schurr & Szabó 2004; Matoušek 2006)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Szabó & Welzl 2001](https://doi.org/10.1109/sfcs.2001.959931), *Unique sink orientations of cubes*; [Gärtner, Morris & Rüst 2007](https://doi.org/10.1007/s00453-007-9090-x), *Unique Sink Orientations of Grids*; [Matoušek 2006](https://doi.org/10.1007/s00493-006-0007-0), *The Number of Unique-Sink Orientations of the Hypercube*; [Schurr & Szabó 2004](https://doi.org/10.1007/s00454-003-0813-8), *Finding the Sink Takes Some Time: An Almost Quadratic Lower Bound for Finding the Sink of Unique Sink Oriented Cubes*


### Decomposable Cube Orientations, Linear Orientations, and Separation Witnesses

`PaperLib.Combinatorics.Polytope.UniqueSinkOrientation.Decomposable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polytope/UniqueSinkOrientation/Decomposable.lean) · 18 public theorems · 4 definitions · 327 lines

This module proves that every decomposable orientation of the $n$-dimensional Boolean hypercube $\{0, 1\}^n$ is a unique sink orientation (USO), establishes uniqueness of the global sink, shows that every nondegenerate linear functional induces a decomposable orientation (and hence a USO), and provides explicit low-dimensional non-vacuity and sharpness witnesses:

1. **Decomposable orientations are USOs (`PaperLib.BooleanCube.CubeOrientation.IsDecomposable.isUniqueSinkOrientation`)**: proved by strong induction on `S.free.card` via coordinate restriction `PaperLib.BooleanCube.Subcube.restrict` and edge-direction asymmetry `PaperLib.BooleanCube.CubeOrientation.adj_asymm`.
2. **Global sink uniqueness (`PaperLib.BooleanCube.CubeOrientation.IsUniqueSinkOrientation.existsUnique_globalSink`)**: specializing a USO to `PaperLib.BooleanCube.Subcube.univ n` yields a unique vertex of out-degree zero.
3. **Linear orientations (`PaperLib.BooleanCube.CubeOrientation.ofLinear`)**: every linear functional `x ↦ c ⬝ᵥ x` with `∀ i, c i ≠ 0` induces a decomposable orientation (`PaperLib.BooleanCube.CubeOrientation.isDecomposable_ofLinear`), and hence a USO (`PaperLib.BooleanCube.CubeOrientation.isUniqueSinkOrientation_ofLinear`).
4. **Low-dimensional witnesses**:
- `PaperLib.BooleanCube.CubeOrientation.exists_isDecomposable_fin3`: an explicit decomposable $3$-cube USO.
- `PaperLib.BooleanCube.CubeOrientation.szaboWelzl3USO`: the $3$-cube Szabó–Welzl orientation with global source `(0, 0, 0)`, global sink `(1, 1, 1)`, and a directed $6$-cycle on the weight-$1$ and weight-$2$ vertices, which is a USO (`PaperLib.BooleanCube.CubeOrientation.isUniqueSinkOrientation_szaboWelzl3USO`) yet fails to be decomposable (`PaperLib.BooleanCube.CubeOrientation.not_isDecomposable_szaboWelzl3USO`).
- `PaperLib.BooleanCube.CubeOrientation.cyclic2Orientation`: a directed $4$-cycle on the $2$-cube that is not a USO (`PaperLib.BooleanCube.CubeOrientation.not_isUniqueSinkOrientation_cyclic2Orientation`).

**Main declarations**

- `PaperLib.BooleanCube.CubeOrientation.IsDecomposable.isUniqueSinkOrientation`: every decomposable cube orientation is a unique sink orientation.
- `PaperLib.BooleanCube.CubeOrientation.IsUniqueSinkOrientation.existsUnique_globalSink`: every unique sink orientation admits a unique global sink.
- `PaperLib.BooleanCube.CubeOrientation.ofLinear`, `PaperLib.BooleanCube.CubeOrientation.ofLinear_adj_flipBit_iff`, `PaperLib.BooleanCube.CubeOrientation.isDecomposable_ofLinear`, `PaperLib.BooleanCube.CubeOrientation.isUniqueSinkOrientation_ofLinear`: linear cube orientations are decomposable and USOs.
- `PaperLib.BooleanCube.CubeOrientation.exists_isDecomposable_fin3`, `PaperLib.BooleanCube.CubeOrientation.szaboWelzl3USO`, `PaperLib.BooleanCube.CubeOrientation.isUniqueSinkOrientation_szaboWelzl3USO`, `PaperLib.BooleanCube.CubeOrientation.not_isDecomposable_szaboWelzl3USO`, `PaperLib.BooleanCube.CubeOrientation.cyclic2Orientation`, `PaperLib.BooleanCube.CubeOrientation.not_isUniqueSinkOrientation_cyclic2Orientation`: low-dimensional non-vacuity and separation witnesses.

**Literature-linked results**

- *theorem, close match* — Proves that every decomposable orientation of the n-cube is a unique sink orientation with a unique global sink, while proving the Szabo-Welzl 3-USO is not decomposable and linear orientations are combed. (18 declarations; Szabó & Welzl 2001; Schurr & Szabó 2004; Gärtner, Morris & Rüst 2007)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Szabó & Welzl 2001](https://doi.org/10.1109/sfcs.2001.959931), *Unique sink orientations of cubes*; [Schurr & Szabó 2004](https://doi.org/10.1007/s00454-003-0813-8), *Finding the Sink Takes Some Time: An Almost Quadratic Lower Bound for Finding the Sink of Unique Sink Oriented Cubes*; [Matoušek 2006](https://doi.org/10.1007/s00493-006-0007-0), *The Number of Unique-Sink Orientations of the Hypercube*; [Gärtner, Morris & Rüst 2007](https://doi.org/10.1007/s00453-007-9090-x), *Unique Sink Orientations of Grids*


### Unit Transit Flows on Ordered Digraphs and One-Dimensional Board Tilings

`PaperLib.Combinatorics.Polytope.UnitTransitFlow.BoardTilingFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Polytope/UnitTransitFlow/BoardTilingFlow.lean) · 22 public theorems · 8 definitions · 810 lines

Flags: 1 formalization caveat

This module develops unit source-to-sink transit flows on ordered digraphs, proves exact `{0, 1}` edge-cut bounds, establishes canonical bijections between `Λ`-board tilings of `[n]` and nonnegative/positive unit transit flows on restricted complete ordered digraphs, derives the Fibonacci recurrence for `{1, 2}`-restricted weighted flow sums, and verifies compatibility of adjacent tile merging with shortcut-edge reduction under standard Lean axioms.

**Main declarations**

- **Unit transit net flow and cut bounds**: `unitTransitNetFlow`, `prefix_sum_unitTransitNetFlow`, `nonnegFlow_unitTransit_cut_sum_eq_one`, `nonnegFlow_unitTransit_edge_le_one`, and `nonnegFlow_unitTransit_edge_eq_zero_or_one`.
- **Board tiling bijections and tile-merge compatibility**: `boardTilingEquivUnitPathFlow`, `boardTilingRestrictedEquivNonnegFlow`, `card_boardTilings_eq_weightedFlowSum_one`, `boardTilingCount_one_two_eq_weightedFlowSum`, `weightedFlowSum_one_two_recurrence`, `boardTilingEquivPosFlow`, `weightedPosFlowSum_boardTilings_eq_card`, `mergeAdjacentTiles`, `mergeAdjacentTiles_flow_compatible`, and `completeOrderedDigraphFour_boardTiling_example`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural properties for unit-transit integer flow polytopes, contiguous linear board tiling bijections, and weighted flow-sum recurrences. (15 declarations; Stanley 2011; Mészáros 2014)
- *theorem, close match* — Proved theorems and structural properties for unit-transit integer flow polytopes, contiguous linear board tiling bijections, and weighted flow-sum recurrences. (7 declarations; Stanley 2011; Mészáros 2014)

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Mészáros 2014](https://doi.org/10.1090/s0002-9939-2014-12182-4), *Product formulas for volumes of flow polytopes*


