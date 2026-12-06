# Planar Unit Distance Density

Area `PaperLib.Combinatorics.PlanarUnitDistanceDensity` of DeepMind's PaperLib: 3 modules, 136 public theorems, 28 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ACMVZBound` | 16 | The Ambrus–Csiszárik–Matolcsi–Varga–Zsámboki Upper Bound |
| `Basic` | 90 | Planar Unit-Distance Independence Ratios and Measurable Upper Densities |
| `Croft` | 30 | Croft's Turtle Construction and Lower Bounds on Unit-Distance-Free Density |

### The Ambrus–Csiszárik–Matolcsi–Varga–Zsámboki Upper Bound

`PaperLib.Combinatorics.PlanarUnitDistanceDensity.ACMVZBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarUnitDistanceDensity/ACMVZBound.lean) · 16 public theorems · 1 definitions · 428 lines

Flags: **1 megatheorem** (stated, not proved) · 4 results depend on megatheorems

Registers the planar unit-distance upper-density bound of Ambrus, Csiszárik, Matolcsi, Varga, and Zsámboki (`Math. Program.` 2023, `doi:10.1007/s10107-023-02012-9`; `arXiv:2207.14179`) as a canonical `PaperLib` megatheorem pillar, derives the `m₁ < 1 / 4` corollaries, and provides unmarked base cases and hypothesis-sharpness witnesses (under standard Lean axioms):

1. **Base cases (under standard Lean axioms)**: `0 ≤ m1BallReal ≤ 2 / 7` (from Moser's spindle), `upperDensityBallReal A ≤ 2 / 7` for measurable unit-distance-free planar sets, and `upperDensityBallReal A = 0` for any bounded planar set `A` (in particular `Metric.ball c (1 / 2)`).
2. **Sharpness counterexamples (standard axioms)**:
- Dropping `IsUnitDistFree`: `Set.univ : Set (EuclideanSpace ℝ (Fin 2))` is null-measurable and has `upperDensityBallReal Set.univ = 1 > 247 / 1000`.
- Dimension sharpness (`Fin 1` vs `Fin 2`): on `EuclideanSpace ℝ (Fin 1)`, the periodic unit-interval union `periodicUnitFreeOneD` is measurable, avoids unit distances, and has 1D ball upper density `1 / 2 > 247 / 1000`.
3. **Canonical ACMVZ megatheorem and corollaries**: `acmvz_planarUnitDistanceFree_upperDensity_le` (`upperDensityBallReal A ≤ 247 / 1000`), `m1BallReal_le_acmvz`, `m1BallNat_le_acmvz`, and `m1BallReal_lt_quarter` (`m1BallReal < 1 / 4`).

**Megatheorems (literature results taken as axioms)**

- `acmvz_planarUnitDistanceFree_upperDensity_le` — Ambrus–Csiszárik–Matolcsi–Varga–Zsámboki upper bound [Ambrus, Csiszárik, Matolcsi et al. 2023; Keleti, Matolcsi, de Oliveira Filho & Ruzsa 2016; Larman & Rogers 1972]

**Main declarations**

- `EuclideanGeometry.m1BallReal_nonneg_and_le_two_sevenths`, `EuclideanGeometry.upperDensityBallReal_le_two_sevenths`, `EuclideanGeometry.upperDensityBallReal_eq_zero_of_isBounded`, `EuclideanGeometry.upperDensityBallReal_ball_half_witness`
- `EuclideanGeometry.upperDensityBallReal_univ`, `EuclideanGeometry.acmvz_sharpness_drop_isUnitDistFree`
- `EuclideanGeometry.periodicUnitFreeOneD`, `EuclideanGeometry.measurableSet_periodicUnitFreeOneD`, `EuclideanGeometry.periodicUnitFreeOneD_unitDistFree`, `EuclideanGeometry.periodicUnitFreeOneD_upperDensity_eq_half`, `EuclideanGeometry.acmvz_sharpness_dim_one`
- `EuclideanGeometry.acmvz_planarUnitDistanceFree_upperDensity_le` (`megatheorem`), `EuclideanGeometry.m1BallReal_le_acmvz`, `EuclideanGeometry.m1BallNat_le_acmvz`, `EuclideanGeometry.m1BallReal_lt_quarter`, `EuclideanGeometry.m1BallNat_lt_quarter`
- - (`\label{subsec:pudd-acmvz}`):
- `\label{thm:pudd-acmvz}` (Ambrus, Csiszárik, Matolcsi, Varga, and Zsámboki, *The density of planar sets avoiding unit distances*, Math. Program., 2023, `doi:10.1007/s10107-023-02012-9`, `arXiv:2207.14179`): `acmvz_planarUnitDistanceFree_upperDensity_le`, `m1BallReal_le_acmvz`, `m1BallNat_le_acmvz`, `m1BallReal_lt_quarter`, `m1BallNat_lt_quarter`.
- `\label{prop:pudd-acmvz-sharpness}`: `m1BallReal_nonneg_and_le_two_sevenths`, `upperDensityBallReal_le_two_sevenths`, `upperDensityBallReal_eq_zero_of_isBounded`, `upperDensityBallReal_ball_half_witness`, `acmvz_sharpness_drop_isUnitDistFree`, `acmvz_sharpness_dim_one`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. States the Ambrus–Csiszárik–Matolcsi–Varga–Zsámboki 0.247 upper bound on the real-radius ball upper density of null-measurable unit-distance-free subsets of the Euclidean plane. (1 declaration; Ambrus, Csiszárik, Matolcsi et al. 2023; Keleti, Matolcsi, de Oliveira Filho & Ruzsa 2016; Larman & Rogers 1972)
- *theorem, close match* — Proves Moser-spindle 2/7 upper bounds, bounded-set zero upper density, sharpness witnesses, and the m1 &lt; 1/4 corollaries resolving Erdős's planar unit-distance density problem. (16 declarations; Ambrus, Csiszárik, Matolcsi et al. 2023; Keleti, Matolcsi, de Oliveira Filho & Ruzsa 2016; Larman & Rogers 1972)

**Sources**: [Soifer 2009](https://doi.org/10.1007/978-0-387-74642-5), *The Mathematical Coloring Book*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Ambrus, Csiszárik, Matolcsi et al. 2023](https://doi.org/10.1007/s10107-023-02012-9), *The density of planar sets avoiding unit distances*; [Larman & Rogers 1972](https://doi.org/10.1112/s0025579300004903), *The realization of distances within sets in Euclidean space*; [Keleti, Matolcsi, de Oliveira Filho & Ruzsa 2016](https://doi.org/10.1007/s00454-015-9751-5), *Better Bounds for Planar Sets Avoiding Unit Distances*


### Planar Unit-Distance Independence Ratios and Measurable Upper Densities

`PaperLib.Combinatorics.PlanarUnitDistanceDensity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarUnitDistanceDensity/Basic.lean) · 90 public theorems · 14 definitions · 1,138 lines

Flags: 10 formalization caveats

Finite-to-measurable bridge for planar unit-distance independence on `EuclideanSpace ℝ (Fin 2)`:

1. **Unit-distance subgraphs and unit-distance-free sets**: `unitDistSubgraph`, `IsUnitDistFree`, translation invariance, and small-ball witnesses.
2. **Minimum finite independence number and worst finite ratio**: `minUnitDistIndepNum` (`f(n)`), `worstFiniteIndepRatio` (`α*`), exact values (`f(0) = 0`, `f(1) = 1`, `f(2) = 1`), and Moser's spindle bound `α* ≤ 2 / 7`.
3. **Asymptotic convergence**: `worstFiniteIndepRatio_mul_le_minUnitDistIndepNum` and `tendsto_minUnitDistIndepNum_div_nat` (`f(n) / n → α*`).
4. **Window densities and Larman–Rogers inequality**: `planarBall` (`B(0, r)`) and `planarSquare` (`[-r, r]²`) with exact volumes; four upper-density functionals (`upperDensityBallReal`, `upperDensityBallNat`, `upperDensitySquareReal`, `upperDensitySquareNat`) guarded on `[0, 1]`; supremal densities (`m1BallReal`, `m1BallNat`, `m1SquareReal`, `m1SquareNat`) with null-measurable/Borel equality; and Larman–Rogers bounds `δ̄_W(A) * |P| ≤ α(P)` and `m₁^W ≤ α* ≤ 2 / 7`.

**Main declarations**

- `EuclideanGeometry.unitDistSubgraph`, `EuclideanGeometry.IsUnitDistFree`, `EuclideanGeometry.isUnitDistFree_ball_half`
- `EuclideanGeometry.minUnitDistIndepNum`, `EuclideanGeometry.minUnitDistIndepNum_zero`, `EuclideanGeometry.exists_finset_card_eq_indepNum_eq`, `EuclideanGeometry.minUnitDistIndepNum_le_indepNum`, `EuclideanGeometry.minUnitDistIndepNum_one`, `EuclideanGeometry.minUnitDistIndepNum_two`, `EuclideanGeometry.worstFiniteIndepRatio`, `EuclideanGeometry.worstFiniteIndepRatio_nonneg`, `EuclideanGeometry.worstFiniteIndepRatio_le_one`, `EuclideanGeometry.worstFiniteIndepRatio_mul_card_le_indepNum`, `EuclideanGeometry.worstFiniteIndepRatio_le_two_sevenths`
- `EuclideanGeometry.worstFiniteIndepRatio_mul_le_minUnitDistIndepNum`, `EuclideanGeometry.tendsto_minUnitDistIndepNum_div_nat`
- `EuclideanGeometry.planarBall`, `EuclideanGeometry.volume_planarBall`, `EuclideanGeometry.planarSquare`, `EuclideanGeometry.volume_planarSquare`
- `EuclideanGeometry.upperDensityBallReal`, `EuclideanGeometry.upperDensityBallNat`, `EuclideanGeometry.upperDensitySquareReal`, `EuclideanGeometry.upperDensitySquareNat`, `EuclideanGeometry.upperDensityBallNat_le_upperDensityBallReal`, `EuclideanGeometry.upperDensitySquareNat_le_upperDensitySquareReal`, `EuclideanGeometry.m1BallReal`, `EuclideanGeometry.m1BallNat`, `EuclideanGeometry.m1SquareReal`, `EuclideanGeometry.m1SquareNat`, `EuclideanGeometry.m1BallReal_eq_sSup_measurableSet`, `EuclideanGeometry.m1BallNat_eq_sSup_measurableSet`, `EuclideanGeometry.m1SquareReal_eq_sSup_measurableSet`, `EuclideanGeometry.m1SquareNat_eq_sSup_measurableSet`, `EuclideanGeometry.m1BallNat_le_m1BallReal`, `EuclideanGeometry.m1SquareNat_le_m1SquareReal`
- `EuclideanGeometry.upperDensityBallReal_mul_card_le_indepNum`, `EuclideanGeometry.upperDensityBallNat_mul_card_le_indepNum`, `EuclideanGeometry.upperDensitySquareReal_mul_card_le_indepNum`, `EuclideanGeometry.upperDensitySquareNat_mul_card_le_indepNum`, `EuclideanGeometry.m1BallReal_le_worstFiniteIndepRatio`, `EuclideanGeometry.m1BallNat_le_worstFiniteIndepRatio`, `EuclideanGeometry.m1SquareReal_le_worstFiniteIndepRatio`, `EuclideanGeometry.m1SquareNat_le_worstFiniteIndepRatio`, `EuclideanGeometry.m1BallReal_le_two_sevenths`, `EuclideanGeometry.m1BallNat_le_two_sevenths`, `EuclideanGeometry.m1SquareReal_le_two_sevenths`, `EuclideanGeometry.m1SquareNat_le_two_sevenths`

**Literature-linked results**

- *theorem, close match* — Proves subadditive ratio convergence, Moser-spindle 2/7 bounds, window-volume formulas, and the Larman–Rogers inequality bounding measurable upper densities by finite independence ratios. (90 declarations; Larman & Rogers 1972; Spencer, Szemerédi & Trotter 1984)

**Sources**: [Soifer 2009](https://doi.org/10.1007/978-0-387-74642-5), *The Mathematical Coloring Book*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Larman & Rogers 1972](https://doi.org/10.1112/s0025579300004903), *The realization of distances within sets in Euclidean space*; [Spencer, Szemerédi & Trotter 1984](https://openalex.org/W170892534), *Unit distances in the Euclidean plane*


### Croft's Turtle Construction and Lower Bounds on Unit-Distance-Free Density

`PaperLib.Combinatorics.PlanarUnitDistanceDensity.Croft` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarUnitDistanceDensity/Croft.lean) · 30 public theorems · 13 definitions · 995 lines

Formalization of Croft's 1967 planar unit-distance-free set construction (`croftTile` and `croftSet`) in `EuclideanSpace ℝ (Fin 2)` and the resulting explicit density lower bound `0.22936`:

1. **Croft's turtle tile and hexagonal lattice**: `croftHalfWidth` (`h = 483 / 1000`), the three strip directions `croftDir` (`(1, 0)`, `(1/2, √3/2)`, `(-1/2, √3/2)`), the open truncated disc `croftTile`, the hexagonal lattice step `croftLatticeStep` (`L = 1 + 2 h`), basis vectors `croftVec₀`, `croftVec₁`, and the periodic open set `croftSet`.
2. **Openness, measurability, disjointness, and unit-distance-freeness**: `isOpen_croftTile`, `isOpen_croftSet`, `measurableSet_croftSet`, `pairwise_disjoint_croftTile_translates` (using the Eisenstein norm `a² + ab + b² ≥ 1`), and `isUnitDistFree_croftSet` (handling `a² + ab + b² = 0`, `= 1`, and `≥ 3` since `2` is not represented).
3. **Volume lower bound on Croft's tile**: sixfold `π / 3`-rotational decomposition `B(0, 1/2) ⊆ croftTile ∪ ⋃ k, rot_k '' cap₀`, Tonelli integration of the circular cap `cap₀`, quadratic upper bound `√(1/4 - x²) ≤ t^(1/2) - (1/2) t^(3/2)` (`t = 1/2 - x`), and numerical verification `volume croftTile / ((√3 / 2) L²) > 22936 / 100000`.
4. **Upper density and finite independence ratio lower bounds**: fundamental-parallelogram covering inside `planarBall` and `planarSquare` yields `22936 / 100000 ≤ upperDensityBallNat croftSet` and `22936 / 100000 ≤ upperDensitySquareNat croftSet`, whence `croft_le_m1BallNat`, `croft_le_m1BallReal`, `croft_le_m1SquareNat`, `croft_le_m1SquareReal`, `croft_le_worstFiniteIndepRatio`, and `croft_mul_le_minUnitDistIndepNum`.

**Main declarations**

- `EuclideanGeometry.croftHalfWidth`, `EuclideanGeometry.croftDir`, `EuclideanGeometry.croftTile`, `EuclideanGeometry.croftLatticeStep`, `EuclideanGeometry.croftVec₀`, `EuclideanGeometry.croftVec₁`, `EuclideanGeometry.croftSet`
- `EuclideanGeometry.isOpen_croftTile`, `EuclideanGeometry.isOpen_croftSet`, `EuclideanGeometry.measurableSet_croftSet`
- `EuclideanGeometry.pairwise_disjoint_croftTile_translates`, `EuclideanGeometry.isUnitDistFree_croftSet`
- `EuclideanGeometry.croftTile_volume_gt`, `EuclideanGeometry.croftTile_density_gt`
- `EuclideanGeometry.croft_le_upperDensityBallNat`, `EuclideanGeometry.croft_le_upperDensitySquareNat`
- `EuclideanGeometry.croft_le_m1BallNat`, `EuclideanGeometry.croft_le_m1BallReal`, `EuclideanGeometry.croft_le_m1SquareNat`, `EuclideanGeometry.croft_le_m1SquareReal`, `EuclideanGeometry.croft_le_worstFiniteIndepRatio`, `EuclideanGeometry.croft_mul_le_minUnitDistIndepNum`

**Literature-linked results**

- *theorem, close match* — Proves tile disjointness via Eisenstein norms, unit-distance-freeness of the periodic Croft set, and explicit lower bounds above 0.22936 on planar unit-distance-free upper density. (30 declarations; Keleti, Matolcsi, de Oliveira Filho & Ruzsa 2016; Larman & Rogers 1972; Spencer, Szemerédi & Trotter 1984)

**Sources**: [Soifer 2009](https://doi.org/10.1007/978-0-387-74642-5), *The Mathematical Coloring Book*; [Brass, Moser & Pach 2005](https://doi.org/10.1007/0-387-29929-7), *Research Problems in Discrete Geometry*; [Keleti, Matolcsi, de Oliveira Filho & Ruzsa 2016](https://doi.org/10.1007/s00454-015-9751-5), *Better Bounds for Planar Sets Avoiding Unit Distances*; [Larman & Rogers 1972](https://doi.org/10.1112/s0025579300004903), *The realization of distances within sets in Euclidean space*; [Spencer, Szemerédi & Trotter 1984](https://openalex.org/W170892534), *Unit distances in the Euclidean plane*


