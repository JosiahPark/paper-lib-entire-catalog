# Hypercube Tiling

Area `PaperLib.Geometry.HypercubeTiling` of DeepMind's PaperLib: 1 modules, 104 public theorems, 21 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 104 | Euclidean Hypercube Tilings, Signed-Permutation Symmetries, and Matrix Lattices |

### Euclidean Hypercube Tilings, Signed-Permutation Symmetries, and Matrix Lattices

`PaperLib.Geometry.HypercubeTiling.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HypercubeTiling/Basic.lean) · 104 public theorems · 21 definitions · 1,383 lines

Flags: states conjecture(s)

Foundational Euclidean geometry, measure theory, and symmetry-group theory for axis-aligned hypercubes and hypercube tilings of `Fin n → ℝ` (with Lebesgue product measure `volume`):

1. **Axis-aligned hypercubes**: `closedHypercube`, `openHypercube`, `cornerHypercube`, and `halfOpenCornerHypercube`, closure/interior identities, exact Lebesgue volumes, zero-measure overlap characterization (`volume_closedHypercube_inter_eq_zero_iff`), translation equivariance, and contact relations (`HypercubesShareFullFacet`, `HypercubesProperlyTouch`, `HypercubesShareCorner`).
2. **Signed-permutation matrix group `B'_n`**: `IsSignedPermMatrix`, entrywise characterization, group closure, orthogonality, determinant `±1`, hypercube action, norm preservation, and exact cardinality `2 ^ n * n.factorial` (`card_signedPermMatrix_eq`).
3. **Hypercube tilings, matrix lattices, and Bölcskei's conjecture**: `IsHypercubeTiling` (`countable`, `finite_inter_bounded`), `IsUnilateralHypercubeTiling`, `hypercubeTilingSymmetry`, `IsEquitransitiveHypercubeTiling`, `matrixLattice` (including the covering-plus-volume fundamental-domain criterion `isAddFundamentalDomain_matrixLattice_of_covers_of_volume_le`), `IsLatticeHypercubeTiling` (`isEquitransitive`), `BolcskeiConjectureAt`, `BolcskeiConjecture`, and concrete non-vacuity witnesses (`standardUnitCubeTiling`, `isSignedPermMatrix_rot90_fin2`).

**Main declarations**

- `EuclideanGeometry.closedHypercube`, `EuclideanGeometry.openHypercube`, `EuclideanGeometry.cornerHypercube`, `EuclideanGeometry.halfOpenCornerHypercube`, `EuclideanGeometry.volume_closedHypercube`, `EuclideanGeometry.volume_closedHypercube_inter_eq_zero_iff`, `EuclideanGeometry.HypercubesShareFullFacet`, `EuclideanGeometry.HypercubesProperlyTouch`, `EuclideanGeometry.HypercubesShareCorner`.
- `EuclideanGeometry.IsSignedPermMatrix`, `EuclideanGeometry.isSignedPermMatrix_iff_entries`, `EuclideanGeometry.card_signedPermMatrix_eq`.
- `EuclideanGeometry.IsHypercubeTiling`, `EuclideanGeometry.IsHypercubeTiling.countable`, `EuclideanGeometry.IsHypercubeTiling.finite_inter_bounded`, `EuclideanGeometry.IsUnilateralHypercubeTiling`, `EuclideanGeometry.hypercubeTilingSymmetry`, `EuclideanGeometry.IsEquitransitiveHypercubeTiling`, `EuclideanGeometry.matrixLattice`, `EuclideanGeometry.isAddFundamentalDomain_matrixLattice`, `EuclideanGeometry.isAddFundamentalDomain_matrixLattice_of_covers_of_volume_le`, `EuclideanGeometry.IsLatticeHypercubeTiling`, `EuclideanGeometry.IsLatticeHypercubeTiling.isEquitransitive`, `EuclideanGeometry.BolcskeiConjectureAt`, `EuclideanGeometry.BolcskeiConjecture`, `EuclideanGeometry.standardUnitCubeTiling`.

**Literature-linked results**

- *conjecture, exact match* — Bolcskei's conjecture in a fixed dimension n: existence and uniqueness (up to signed-permutation affine symmetry) of equitransitive unilateral hypercube tilings with two distinct cube sizes. (1 declaration; Zong 2005; Stein & Szabó 1994)
- *conjecture, exact match* — Universal formulation of Bolcskei's conjecture across dimensions. (1 declaration; Zong 2005; Stein & Szabó 1994)
- *theorem, exact match* — Equitransitivity of lattice hypercube tilings and verification that the standard integer unit-cube tiling is a non-unilateral lattice tiling. (4 declarations; Stein & Szabó 1994; Zong 2005)

**Sources**: [Stein & Szabó 1994](https://doi.org/10.5948/upo9781614440246), *Algebra and Tiling*; [Zong 2005](https://doi.org/10.1090/s0273-0979-05-01050-5), *What is known about unit cubes*; [Minkowski 1907](https://doi.org/10.1007/978-3-663-16055-7), *Diophantische Approximationen*; [Keller 1930](https://doi.org/10.1515/crll.1930.163.231), *Über die lückenlose Erfüllung des Raumes mit Würfeln.*


