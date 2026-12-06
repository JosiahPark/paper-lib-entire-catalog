# Borsuk Ulam

Area `PaperLib.Topology.BorsukUlam` of DeepMind's PaperLib: 38 modules, 1,830 public theorems, 418 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AntipodalSphere` | 36 | Antipodal Spheres and Coordinate Decompositions |
| `ChartBallMetric` | 78 | Adapted Chart-Ball Metrics on Topological Manifolds |
| `ClassicalLevel` | 50 | Antipodal Disks, Non-Constant Borsuk–Ulam, and Dai–Lam Classical Levels |
| `ComparableChainComplex` | 37 | Equivariant Simplicial Chain Complex on Comparable Poset Tuples |
| `ConnectedEquivariantMap` | 12 | Equivariant Sphere Maps into $k$-Connected $\mathbb{Z}/2\mathbb{Z}$-Spaces |
| `ConsensusSplitting` | 78 | Multi-Cut Interval Partitions and Compactness Reduction for Consensus Division |
| `CubicalOddZero` | 3 | Cubical Kuhn--Freudenthal Borsuk--Ulam Odd-Map Zero Theorem |
| `CutPartition` | 50 | Finite Cut Partitions and Single-Cut Consensus Divisions of the Unit Interval |
| `DoldTheorem` | 6 | Dold's Theorem and Equivariant Topological Index of Iterated Joins |
| `EquivariantHomotopy` | 130 | Equivariant Maps, Homotopies, Homotopy Classes, and Subgroup Restrictions |
| `HigherLevel` | 78 | Stable Level Non-Constancy Obstructions and Stolz–Furuta–Kametani Higher Borsuk–Ulam Bounds |
| `HyperoctahedralStiefel` | 78 | Hyperoctahedral Actions on Stiefel Manifolds and Weight Representations |
| `HyperoctahedralZero` | 20 | Equivariant Zero Theorem on Stiefel Manifolds and Sharpness Witnesses |
| `InvarianceDomain` | 52 | Brouwer's Invariance of Domain, Antilipschitz Bijectivity, and Manifold Dimension Invariance |
| `JoinIndex` | 12 | Equivariant Topological Index, Coset Retractions, and Integer Translation |
| `KuhnParity` | 44 | Kuhn–Freudenthal Cubical Triangulation, Ky Fan Parity, and General-Dimension Borsuk–Ulam |
| `LevelPosetSubdivision` | 14 | Barycentric Level Posets and Chain Subdivision Weights |
| `NecklaceSplitting` | 55 | Discrete Necklace Splitting and Interval Cut Rounding |
| `OctahedralTucker` | 75 | Classical Euclidean Borsuk–Ulam Coincidence and the Octahedral Tucker Lemma |
| `OrthogonalEquivariantZero` | 52 | Equivariant Zeros of Hyperoctahedral Maps on Orthonormal Frames |
| `ProductSphere` | 7 | Multi-Sphere $(\mathbb{Z}/2\mathbb{Z})^S$-Equivariant Borsuk–Ulam and Walsh Balance Theorems |
| `ProjectiveLevel` | 37 | Classical Levels of Odd Real and Quaternionic-Involutive Complex Projective Spaces |
| `PuncturedManifold` | 40 | Connectedness of Finitely Punctured Euclidean Sets and Manifolds |
| `QuaternionicHopf` | 71 | Equivariant Projective Projections and Quaternionic Hopf Fibrations |
| `QuaternionicProjective` | 104 | Odd Real Projective Spaces and Quaternionic-Involutive Complex Projective Spaces |
| `RayBoundaryComponent` | 5 | Phragmén–Brouwer Unicoherence and Ray-Intersecting Boundary Components |
| `SignCharacter` | 29 | The $\mathbb{Z}/2\mathbb{Z}$ Sign Character and Real Sign Indicator |
| `SimplexJoin` | 31 | Simplex Quotient Presentations of Iterated Topological Joins |
| `SimplicialDold` | 10 | Simplicial Dold's Theorem |
| `SmithChain` | 1 | Combinatorial Smith Chain Obstruction on Barycentric Level Posets |
| `SmoothUtility` | 37 | Symmetric-Difference Continuous Set Functions and Lebesgue-Smooth Utilities |
| `SphereCap` | 85 | Antipodal Sphere Poles, Equatorial Inclusions, and the Northern-Cap Contraction |
| `SphereLabeling` | 58 | Cubical-to-Sphere Projections, Ky Fan Sphere Labels, and Alternating Chains |
| `StableLevel` | 36 | Equivariant Sphere-Join Homeomorphisms and Dai–Lam–Milgram Stable Levels |
| `StolzFormula` | 114 | Stolz, Furuta–Kametani, and John Jones Arithmetic Level Formulas |
| `TopologicalJoin` | 73 | Topological Joins, Dai–Lam–Milgram Links, and Stable Equivariant Levels |
| `TuckerCube` | 83 | Borsuk's Antipodal Zero Theorem, Tucker's Cubical Lemma, and the Three-Shell Homotopy |
| `WindingDegree` | 49 | Low-Dimensional Borsuk–Ulam via Discrete Winding Degree |

### Antipodal Spheres and Coordinate Decompositions

`PaperLib.Topology.BorsukUlam.AntipodalSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/AntipodalSphere.lean) · 36 public theorems · 5 definitions · 352 lines

This module equips the unit Euclidean sphere $S^{n-1} \subset \mathbb{R}^n$ (`AntipodalSphere`) with its compact Hausdorff subspace topology and jointly continuous, free, fixed-point-free antipodal $\mathbb{Z}/2\mathbb{Z}$-action (`Multiplicative (ZMod 2)`), bridges this action to `TauCeti`'s integer-unit sphere action (`TauCeti.Sphere.instMulActionIntUnitsSphere`), develops the Euclidean head-and-tail coordinate operations (`AntipodalSphere.euclideanCons`, `AntipodalSphere.euclideanTail`), and constructs the continuous $\mathbb{Z}/2\mathbb{Z}$-equivariant sign map on $S^0 \subset \mathbb{R}^1$ (`AntipodalSphere.sphereToZMod2Fun`).

**Main declarations**

- `AntipodalSphere`, `AntipodalSphere.instT2SpaceSubtype`, `AntipodalSphere.instCompactSpaceSubtype`, `AntipodalSphere.isFreeAction_zmod2`, and `AntipodalSphere.isFixedPointFreeAction_zmod2`: the unit sphere $S^{n-1} \subset \mathbb{R}^n$ with its compact Hausdorff topology and free, fixed-point-free antipodal $\mathbb{Z}/2\mathbb{Z}$-action.
- `zmod2MulEquivIntUnits` and `AntipodalSphere.val_smul_eq_intUnits_smul`: multiplicative isomorphism `Multiplicative (ZMod 2) ≃* ℤˣ` and comparison with `TauCeti`'s `ℤˣ`-action on `Metric.sphere`.
- `AntipodalSphere.euclideanCons`, `AntipodalSphere.euclideanTail`, and `AntipodalSphere.sphereToZMod2Fun`: Euclidean head/tail coordinate operations and the $\mathbb{Z}/2\mathbb{Z}$-equivariant sign map on $S^0$.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


### Adapted Chart-Ball Metrics on Topological Manifolds

`PaperLib.Topology.BorsukUlam.ChartBallMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/ChartBallMetric.lean) · 78 public theorems · 20 definitions · 966 lines

Flags: 1 formalization caveat

Given a metric space $M$ charted on $\mathbb{R}^n$ (`EuclideanSpace ℝ (Fin n)`) and $x_0 \in M$, this module constructs a compatible metric on $M$ (matching its topology, and its uniformity when $M$ is compact) whose open balls of radius $0 < r \le \nu_0$ around $x_0$ are isometric to $B(0, r) \subseteq \mathbb{R}^n$ via centered chart coordinates, and deduces the metrizable case.

**Main declarations**

- `ChartedSpace.adaptedChartRadius`, `ChartedSpace.adaptedChartPsi`, `ChartedSpace.adaptedChartChi`, `ChartedSpace.adaptedDist`, `ChartedSpace.adaptedBall`, `ChartedSpace.adaptedMetricSpace`, `ChartedSpace.adaptedBallHomeomorph`, `ChartedSpace.adaptedBallIsometryEquiv`, `ChartedSpace.metrizableAdaptedMetricSpace`, `ChartedSpace.metrizableAdaptedBallIsometryEquiv`.
- `ChartedSpace.WithChartBallMetric`, `ChartedSpace.WithChartBallMetric.ballIsometryEquiv`, `ChartedSpace.WithChartBallMetric.ballHomeomorph`, `ChartedSpace.WithChartBallMetric.ballEuclideanHomeomorph`, `ChartedSpace.WithChartBallMetric.closure_ball_basepoint`, `ChartedSpace.WithChartBallMetric.frontier_ball_basepoint`.

**Sources**: [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Kirby & Siebenmann 1977](https://doi.org/10.1515/9781400881505), *Foundational Essays on Topological Manifolds, Smoothings, and Triangulations*


### Antipodal Disks, Non-Constant Borsuk–Ulam, and Dai–Lam Classical Levels

`PaperLib.Topology.BorsukUlam.ClassicalLevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/ClassicalLevel.lean) · 50 public theorems · 7 definitions · 689 lines

Flags: 2 formalization caveats

This module develops closed Euclidean unit disks `AntipodalDisk` with their compact Hausdorff antipodal $\mathbb{Z}/2\mathbb{Z}$-action, proves the unconditional all-dimension non-constant Borsuk–Ulam theorem (`AntipodalSphere.not_restrictionHitsConstant_self_succ` and `AntipodalSphere.borsukUlamNonConstantFor_succ`) via collar-cap suspension of putative nullhomotopies (`AntipodalSphere.extendNullhomotopicSphereFun`), and introduces the Dai–Lam classical level and colevel invariants in `EReal` (`EquivariantBorsukUlam.classicalLevel` and `EquivariantBorsukUlam.classicalColevel`, exported at root) together with their threshold characterizations, functoriality, and exact evaluations on disks, $\mathbb{Z}/2\mathbb{Z}$, and spheres of every dimension.

**Main declarations**

- `AntipodalDisk`, `not_isFixedPointFreeAction_antipodalDisk`, `not_isFreeAction_antipodalDisk`, and `restrictionHitsConstant_antipodalDisk`: closed unit disk $D^n \subset \mathbb{R}^n$ with compact Hausdorff antipodal $\mathbb{Z}/2\mathbb{Z}$-action fixed at `0`.
- `AntipodalSphere.BorsukUlamNonConstantFor`, `AntipodalSphere.extendNullhomotopicSphereFun`, `AntipodalSphere.not_restrictionHitsConstant_self_succ`, and `AntipodalSphere.borsukUlamNonConstantFor_succ`: collar-cap suspension of putative nullhomotopies and the unconditional non-constant Borsuk–Ulam theorem in all dimensions.
- `EquivariantBorsukUlam.classicalLevel`, `EquivariantBorsukUlam.classicalColevel`, `EquivariantBorsukUlam.classicalLevel_antipodalSphere`, and `EquivariantBorsukUlam.classicalColevel_antipodalSphere` (all exported at root): Dai–Lam classical level and colevel in `EReal`, threshold equivalences, functoriality, and exact evaluations on disks, $\mathbb{Z}/2\mathbb{Z}$, and spheres of every dimension.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Dai & Lam 1984](https://doi.org/10.1007/bf02566358), *Levels in algebra and topology*; [Dai, Lam & Peng 1980](https://doi.org/10.1090/s0273-0979-1980-14826-0), *Levels in algebra and topology*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


### Equivariant Simplicial Chain Complex on Comparable Poset Tuples

`PaperLib.Topology.BorsukUlam.ComparableChainComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/ComparableChainComplex.lean) · 37 public theorems · 18 definitions · 881 lines

Given a preordered or partially ordered set `P`, let `ComparableChain P k` denote the type of pairwise comparable `(k + 1)`-tuples `Fin (k + 1) → P`. Working with `ZMod p`-valued chains (`ComparableChain P k → ZMod p`), this module builds the standard equivariant simplicial boundary complex, conical chain homotopies, barycentric subdivision chain map `ComparableChain.sd` into `OrderChain P`, comparability-preserving pushforwards `mapChain`, alternating cochains `IsAlt`, and the coboundary operator preserving strict alternation. All results are proved under standard Lean axioms.

**Main declarations**

- `SmithChain.ComparableChain`, `SmithChain.ComparableChain.face`, `SmithChain.ComparableChain.perm`, `SmithChain.ComparableChain.const`: pairwise comparable `(k + 1)`-tuples with face, permutation, and constant constructors.
- `SmithChain.cSmul`, `SmithChain.cUnit`, `SmithChain.chainLift`, `SmithChain.chainHom_ext`, `SmithChain.chainLift_cSmul`: equivariant `ZMod p`-linear extension from basis chains.
- `SmithChain.boundary`, `SmithChain.boundary_cSmul`, `SmithChain.boundary_boundary`, `SmithChain.aug_boundary_zero`: simplicial boundary operator and augmentation vanishing.
- `SmithChain.coneWithSign`, `SmithChain.coneWithSign_zero`, `SmithChain.coneWithSign_succ`: cone operator contracting cycles supported below a vertex.
- `SmithChain.barycenter`, `SmithChain.sd`, `SmithChain.sd_cSmul`, `SmithChain.boundary_sd`: equivariant barycentric subdivision chain map into `OrderChain P`.
- `SmithChain.mapChain`, `SmithChain.mapChain_cSmul`, `SmithChain.boundary_mapChain`: induced chain map for comparability-preserving poset maps.
- `SmithChain.IsAlt`, `SmithChain.coboundary`, `SmithChain.chainLift_coboundary`, `SmithChain.isAlt_coboundary`: alternating cochains and alternation-preserving coboundary.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Dold 1983](https://doi.org/10.1090/conm/019/711043), *Simple proofs of some Borsuk-Ulam results*


### Equivariant Sphere Maps into $k$-Connected $\mathbb{Z}/2\mathbb{Z}$-Spaces

`PaperLib.Topology.BorsukUlam.ConnectedEquivariantMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/ConnectedEquivariantMap.lean) · 12 public theorems · 2 definitions · 496 lines

This module develops equivariant extension of sphere maps into $k$-connected topological spaces equipped with continuous antipodal $\mathbb{Z}/2\mathbb{Z}$-actions, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Low-dimensional sphere nullhomotopy** (`PaperLib.TopologicalSpace.IsNConnected.sphereMap_nullhomotopic`): every continuous map $S^m \to Y$ into a $k$-connected topological space $Y$ ($m \le k$) is nullhomotopic.
2. **Equivariant suspension extension** (`PaperLib.AntipodalSphere.extendNullhomotopicEquivariantMap`): given a continuous $\mathbb{Z}/2\mathbb{Z}$-equivariant map $f \colon S^m \to Y$ and a nullhomotopy $F$ contracting $f$ to a point $c_0 \in Y$, equivariantly suspending $F$ along the head coordinate produces a continuous $\mathbb{Z}/2\mathbb{Z}$-equivariant map $S^{m+1} \to Y$ agreeing at $y = (y_0, y') \in S^{m+1}$ with $f(\nu(y))$ on the equatorial collar and with $\sigma(y_0) \cdot c_0$ on the polar caps.
3. **Inductive equivariant map existence and sharpness** (`PaperLib.AntipodalSphere.nonempty_equivariantMap_of_sphereMap_nullhomotopic`, `PaperLib.AntipodalSphere.nonempty_equivariantMap_of_isNConnected`, `PaperLib.AntipodalSphere.nonempty_equivariantMap_antipodalSphere_self_of_isNConnected`, `PaperLib.AntipodalSphere.not_isNConnected_antipodalSphere_self`): every $k$-connected $\mathbb{Z}/2\mathbb{Z}$-space $Y$ admits a continuous $\mathbb{Z}/2\mathbb{Z}$-equivariant map $S^{k+1} \to Y$; instantiating on $S^{k+1}$ gives a self-map witness, and combining with the Borsuk–Ulam theorem shows that $S^k$ is not $k$-connected.

**Main definitions**

- `PaperLib.AntipodalSphere.extendNullhomotopicEquivariantMap`: extends a nullhomotopic `Multiplicative (ZMod 2)`-equivariant map `AntipodalSphere (m + 1) → Y` to a `Multiplicative (ZMod 2)`-equivariant map `AntipodalSphere (m + 2) → Y`.

**Main results**

- `PaperLib.TopologicalSpace.IsNConnected.sphereMap_nullhomotopic`: every continuous map `AntipodalSphere (m + 1) → Y` into a `k`-connected space (`m ≤ k`) is nullhomotopic.
- `PaperLib.AntipodalSphere.extendNullhomotopicEquivariantMap_of_abs_le`, `PaperLib.AntipodalSphere.extendNullhomotopicEquivariantMap_sphereInlFun`, `PaperLib.AntipodalSphere.extendNullhomotopicEquivariantMap_of_le_abs`, `PaperLib.AntipodalSphere.extendNullhomotopicEquivariantMap_northPole`, `PaperLib.AntipodalSphere.extendNullhomotopicEquivariantMap_southPole`: equatorial collar, equator, polar-cap, and pole evaluations of `extendNullhomotopicEquivariantMap`.
- `PaperLib.AntipodalSphere.nonempty_equivariantMap_of_sphereMap_nullhomotopic`: every nonempty `Multiplicative (ZMod 2)`-space `Y` in which every continuous sphere map `AntipodalSphere (m + 1) → Y` (`m ≤ k`) is nullhomotopic admits a continuous `Multiplicative (ZMod 2)`-equivariant map `AntipodalSphere (k + 2) → Y`.
- `PaperLib.AntipodalSphere.nonempty_equivariantMap_of_isNConnected`: every `k`-connected `Multiplicative (ZMod 2)`-space `Y` admits a continuous `Multiplicative (ZMod 2)`-equivariant map `AntipodalSphere (k + 2) → Y`.
- `PaperLib.AntipodalSphere.nonempty_equivariantMap_antipodalSphere_self_of_isNConnected`: non-degenerate witness instantiating `nonempty_equivariantMap_of_isNConnected` on `AntipodalSphere (k + 2)`.
- `PaperLib.AntipodalSphere.not_isNConnected_antipodalSphere_self`: combining `nonempty_equivariantMap_of_isNConnected` with the Borsuk–Ulam theorem shows that `AntipodalSphere (k + 1)` is not `k`-connected.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Multi-Cut Interval Partitions and Compactness Reduction for Consensus Division

`PaperLib.Topology.BorsukUlam.ConsensusSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/ConsensusSplitting.lean) · 78 public theorems · 6 definitions · 986 lines

This module develops multi-cut interval partitions of $[0, 1]$ and the compactness reduction for consensus $1/k$-division, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Coordinate bounds, convexity, closedness, compactness, and `Convexity.StdSimplex` weight-range characterization of the standard barycentric simplex `PaperLib.Convexity.barycentricSimplex`;
- Partial-sum cut points `PaperLib.Topology.BorsukUlam.cutPoint` and interior cut finsets `PaperLib.Topology.BorsukUlam.cutFinset`;
- Basic intervals `PaperLib.Topology.BorsukUlam.multiCutInterval` and canonical $N$-cut $k$-piece partitions `PaperLib.Topology.BorsukUlam.multiCutPartition` of $[0, 1]$, their cut-partition validity, and single-cut specialization to `singleCutTwoPiece`;
- Lipschitz measure stability in the $L^\infty$ width metric, uniform continuity and continuity of smooth utilities on $\Delta^N$ and `Convexity.StdSimplex`, and zero-width label invariance;
- The consensus discrepancy `PaperLib.Topology.BorsukUlam.multiCutDiscrepancy`, global minimization on $\Delta^N$, and the compactness reduction from $\varepsilon$-consensus partitions to exact consensus $1/k$-divisions.

**Main definitions**

- `PaperLib.Convexity.barycentricSimplex`: standard barycentric simplex in `ι → 𝕜`, bridged to `Convexity.StdSimplex`.
- `PaperLib.Topology.BorsukUlam.cutPoint`, `PaperLib.Topology.BorsukUlam.cutFinset`, `PaperLib.Topology.BorsukUlam.multiCutInterval`, `PaperLib.Topology.BorsukUlam.multiCutPartition`: canonical parameterization of $N$-cut $k$-piece interval partitions of $[0, 1]$.
- `PaperLib.Topology.BorsukUlam.multiCutDiscrepancy`: total pairwise utility discrepancy across agents and partition pieces.

**Main results**

- `PaperLib.Convexity.barycentricSimplex_eq_range_weights`, `PaperLib.Convexity.convex_barycentricSimplex`, `PaperLib.Convexity.isClosed_barycentricSimplex`, `PaperLib.Convexity.isCompact_barycentricSimplex`: simplex equivalence, convexity, closedness, and compactness of `PaperLib.Convexity.barycentricSimplex`.
- `PaperLib.Topology.BorsukUlam.isCutPartitionWith_multiCutPartition`, `PaperLib.Topology.BorsukUlam.isCutPartition_multiCutPartition`, `PaperLib.Topology.BorsukUlam.multiCutPartition_two_one_eq_singleCutTwoPiece`: cut-partition validity and $N = 1$ specialization.
- `PaperLib.Topology.BorsukUlam.volume_real_symmDiff_multiCutPartition_le`, `PaperLib.Topology.BorsukUlam.IsSmoothUtility.uniformContinuousOn_multiCutPartition`, `PaperLib.Topology.BorsukUlam.IsSmoothUtility.continuousOn_multiCutPartition`, `PaperLib.Topology.BorsukUlam.IsSmoothUtility.continuous_multiCutPartition_stdSimplex`, `PaperLib.Topology.BorsukUlam.volume_real_symmDiff_multiCutPartition_eq_zero_of_eq_of_ne_zero`, `PaperLib.Topology.BorsukUlam.IsSmoothUtility.multiCutPartition_congr`: Lipschitz measure stability, continuity on $\Delta^N$, and zero-width label invariance.
- `PaperLib.Topology.BorsukUlam.exists_min_multiCutDiscrepancy_on_barycentricSimplex`, `PaperLib.Topology.BorsukUlam.exists_isConsensusDivision_multiCutPartition_of_forall_pos`, `PaperLib.Topology.BorsukUlam.exists_isConsensusDivision_of_forall_pos`: compactness reduction to exact consensus division.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Alon 1987](https://doi.org/10.1016/0001-8708(87)90055-7), *Splitting necklaces*; [Hobby & Rice 1965](https://doi.org/10.2307/2033900), *A Moment Problem in L1 Approximation*


### Cubical Kuhn--Freudenthal Borsuk--Ulam Odd-Map Zero Theorem

`PaperLib.Topology.BorsukUlam.CubicalOddZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/CubicalOddZero.lean) · 3 public theorems · 17 definitions · 979 lines

Self-contained lightweight proof of the Borsuk--Ulam odd-map zero theorem on Euclidean unit spheres under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), via the Kuhn--Freudenthal cubical subdivision of $[-N, N]^k$ and discrete Ky Fan--Tucker $\mathbb{Z}/2\mathbb{Z}$ parity.

**Main declarations**

- `EuclideanSpace.exists_zero_of_continuous_odd_sphere`, `EuclideanSpace.exists_zero_of_continuousOn_odd_sphere`, and `EuclideanSpace.exists_odd_nonzero_sphere_self`: odd-map zero theorems ($m < d$) and sharpness.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*; [Kuhn 1960](https://doi.org/10.1147/rd.45.0518), *Some Combinatorial Lemmas in Topology*; [Freudenthal 1942](https://doi.org/10.2307/1968813), *Simplizialzerlegungen von beschränkter Flachheit*; [Fan 1952](https://doi.org/10.2307/1969651), *A Generalization of Tucker's Combinatorial Lemma with Topological Applications*


### Finite Cut Partitions and Single-Cut Consensus Divisions of the Unit Interval

`PaperLib.Topology.BorsukUlam.CutPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/CutPartition.lean) · 50 public theorems · 5 definitions · 549 lines

This module develops measurable finite cut partitions of $[0, 1]$ into $k$ pieces (`IsCutPartitionWith`, `IsCutPartition`, `trivialCutPartition`), single-cut two-piece partitions (`singleCutTwoPiece`) together with existence of an equal-utility single cut for any Lebesgue-smooth utility via the intermediate value theorem (`IsSmoothUtility.exists_singleCutTwoPiece_eq`), and consensus $1/k$-divisions (`IsConsensusDivision`) with elementary zero-agent, one-agent, and two-agent witnesses.

**Main declarations**

- `IsCutPartitionWith`, `IsCutPartition`, `trivialCutPartition`: measurable partitions of $[0, 1]$ into $k$ pieces generated by a finite set $K \subseteq [0, 1]$ of at most $C$ cut points.
- `singleCutTwoPiece`, `isCutPartitionWith_singleCutTwoPiece`, `isCutPartition_singleCutTwoPiece`, `IsSmoothUtility.exists_singleCutTwoPiece_eq`: $1$-cut $2$-piece partitions of $[0, 1]$ and existence of an equal-utility cut via the intermediate value property on $[0, 1]$.
- `IsConsensusDivision`, `isConsensusDivision_zero_trivialCutPartition`, `exists_isConsensusDivision_zero`, `exists_isConsensusDivision_one_two`, `exists_isConsensusDivision_two_two`: consensus $1/k$-divisions of $[0, 1]$ using at most $C$ cuts such that $u_i(A_j) = u_i(A_\ell)$ for all $i \in \mathrm{Fin}\,n$ and $j, \ell \in \mathrm{Fin}\,k$.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Alon 1987](https://doi.org/10.1016/0001-8708(87)90055-7), *Splitting necklaces*; [Hobby & Rice 1965](https://doi.org/10.2307/2033900), *A Moment Problem in L1 Approximation*


### Dold's Theorem and Equivariant Topological Index of Iterated Joins

`PaperLib.Topology.BorsukUlam.DoldTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/DoldTheorem.lean) · 6 public theorems · 8 definitions · 474 lines

For every discrete group `G` containing a nontrivial element of finite order, there is no continuous `G`-equivariant map `TopJoin.iteratedJoin n G →_G TopJoin.iteratedJoin m G` whenever `m < n`. Equivalently, the equivariant topological index of the `(n + 1)`-fold iterated join satisfies `EquivariantMap.topIndex G (TopJoin.iteratedJoin n G) = (n : ℕ∞)`.

**Main declarations**

- `TopJoin.isEmpty_equivariantMap_iteratedJoin_zmod_prime`: Dold's theorem for prime-order cyclic groups `Multiplicative (ZMod p)`.
- `TopJoin.isEmpty_equivariantMap_iteratedJoin_of_torsion`: Dold's theorem for discrete groups containing a nontrivial element of finite order.
- `TopJoin.isEmpty_equivariantMap_iteratedJoin_of_finite`: Dold's theorem for nontrivial finite discrete groups.
- `EquivariantMap.topIndex_iteratedJoin_zmod_prime`: exact equivariant topological index `ind_{C_p}(E_n C_p) = n` for prime `p`.
- `EquivariantMap.topIndex_iteratedJoin_of_torsion`: exact equivariant topological index `ind_G(E_n G) = n` for discrete groups containing a nontrivial element of finite order.
- `EquivariantMap.topIndex_iteratedJoin_of_finite`: exact equivariant topological index `ind_G(E_n G) = n` for nontrivial finite discrete groups.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Dold 1983](https://doi.org/10.1090/conm/019/711043), *Simple proofs of some Borsuk-Ulam results*; [Fadell & Husseini 1988](https://doi.org/10.1017/s0143385700009342), *An ideal-valued cohomological index theory with applications to Borsuk–Ulam and Bourgin–Yang theorems*


### Equivariant Maps, Homotopies, Homotopy Classes, and Subgroup Restrictions

`PaperLib.Topology.BorsukUlam.EquivariantHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/EquivariantHomotopy.lean) · 130 public theorems · 32 definitions · 1,039 lines

This module develops Layer 3 equivariant homotopy infrastructure for monoid and group actions on topological spaces on top of `Mathlib.Topology.Homotopy.Basic`, `TauCeti.Topology.Homotopy.Equivariant`, and `PaperLib.Topology.BorsukUlam.SignCharacter`: free and fixed-point-free actions (`IsFreeAction`, `IsFixedPointFreeAction`), bundled continuous equivariant maps and homeomorphisms (`EquivariantMap`, `EquivariantHomeomorph`), equivariant homotopies and homotopy classes (`EquivariantHomotopy`, `EquivariantHomotopic`, `EquivariantHomotopyClasses`), constant classes (`EquivariantHomotopyClasses.IsConstantClass`), and subgroup-restriction constant-hit predicates (`RestrictionHitsConstant`) with `[Nontrivial]` witnesses.

**Main declarations**

- `IsFreeAction` and `IsFixedPointFreeAction`: freeness and fixed-point-freeness predicates for monoid actions, with `isFreeAction_iff_isCancelSMul`, `isFixedPointFreeAction_iff_fixedPoints_eq_empty`, `IsFreeAction.isFixedPointFreeAction`, `IsFreeAction.of_equivariantMap`, and `IsFixedPointFreeAction.of_equivariantMap`.
- `EquivariantMap` and `EquivariantHomeomorph`: bundled continuous `G`-equivariant maps and homeomorphisms with `EquivariantMap.constOfFixed`, `EquivariantMap.ofIsEmpty`, and `EquivariantMap.restrictSubgroup`.
- `EquivariantHomotopy`, `EquivariantHomotopic`, and `EquivariantHomotopyClasses`: equivariant homotopies, homotopy equivalence relation, quotient homotopy classes `[X, Y]^G`, and `EquivariantHomotopy.ofContraction`.
- `EquivariantHomotopyClasses.IsConstantClass` and `RestrictionHitsConstant`: constant equivariant homotopy classes and subgroup-restriction constant-hit predicate, with `RestrictionHitsConstant.mono`, `RestrictionHitsConstant.mono_bot`, `RestrictionHitsConstant.of_equivariantMap_left`, `RestrictionHitsConstant.of_equivariantMap_right`, `not_restrictionHitsConstant_bot_self`, and `not_restrictionHitsConstant_zmod2_self`.

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*


### Stable Level Non-Constancy Obstructions and Stolz–Furuta–Kametani Higher Borsuk–Ulam Bounds

`PaperLib.Topology.BorsukUlam.HigherLevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/HigherLevel.lean) · 78 public theorems · 7 definitions · 945 lines

This module completes the equivariant stable-level and higher Borsuk–Ulam hierarchy for topological group actions and $\mathbb{Z}/2\mathbb{Z}$-spaces, uniting projective Dai–Lam–Milgram evaluations, fixed-point infinite stable levels, topological-group join-pushout non-constancy obstructions on subgroup restrictions, and the higher Borsuk–Ulam bounds of Stolz, John Jones, and Furuta–Kametani. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Projective Dai–Lam–Milgram evaluations**: exact evaluations $\mathrm{level}_{\mathbb{Z}/2}(\mathbb{RP}^1) = \mathrm{slevel}_{\mathbb{Z}/2}(\mathbb{RP}^1) = 2$ and $\mathrm{level}_{\mathbb{Z}/2}(\mathbb{RP}^3) = 3$ on `RealProjectiveOdd 1` and `RealProjectiveOdd 2`, complementing the $\mathbb{CP}^1$ evaluations in `PaperLib.Topology.BorsukUlam.StableLevel`.
2. **Fixed-point persistence and infinite stable levels**: persistence of non-fixed-point-freeness across `TopJoin.iteratedJoinWith`, emptiness of $[X *_q A, *^m A]^G$ and evaluation $\mathrm{link}_A(X *_q A, A *_q A) = \mathrm{slink}_A(X, A) = \mathrm{slevel}_A(X) = \mathrm{level}_A(X) = \top$ whenever nontrivial $G$ acts freely on $A$ and non-fixed-point-freely on $X$, and $\mathrm{slink}_{\mathbb{Z}/2}(D^n, \mathbb{Z}/2) = \mathrm{level}_{\mathbb{Z}/2}(D^n) = \mathrm{slevel}_{\mathbb{Z}/2}(D^n) = \top$ on every closed Euclidean antipodal disk `AntipodalDisk n`.
3. **Subgroup-restriction non-constancy and join-extension stable level bounds**: level-$k$ subgroup-restriction constant-hit and non-constancy (`PaperLib.Topology.BorsukUlam.RestrictionHitsConstantAtLevelA`, `PaperLib.Topology.BorsukUlam.NeverHitsConstantAtLevelA`), subgroup monotonicity, equivariant functoriality, sphere transfer over $\mathbb{Z}/2\mathbb{Z}$, unstable level bounds, topological-group join-pushout stable level bounds over coset spaces $G / H$ and $G$ itself (and discrete groups with continuous constant translations), and concrete witnesses on `ComplexProjectiveQuat 1` and `AntipodalSphere n`.
4. **Stolz, John Jones, and Furuta–Kametani predicates, hierarchy, and witnesses**: space-parametrized topological bounds (`PaperLib.Topology.BorsukUlam.StolzLevelBound`, `PaperLib.Topology.BorsukUlam.JohnJonesBound`, `PaperLib.Topology.BorsukUlam.FurutaKametaniBound`, `PaperLib.Topology.BorsukUlam.FurutaKametaniStableBound`, `PaperLib.Topology.BorsukUlam.ProjectiveNonConstancyAt`), equivalence of `PaperLib.Topology.BorsukUlam.FurutaKametaniStableBound` with $(L_{\mathrm{FK}}(m) : \overline{\mathbb{R}}) \le \mathrm{slevel}_{\mathbb{Z}/2}(X)$, join-destabilization promotion from unstable to stable Furuta–Kametani bounds, logical implications and projective pushforward along $\mathbb{RP}^{4m-1} \to_{\mathbb{Z}/2} \mathbb{CP}^{2m-1}$, and positive/negative witnesses on $\mathbb{RP}^1$, $\mathbb{RP}^3$, $\mathbb{CP}^1$, $D^n$, and $S^0$.

**Main definitions**

- `PaperLib.Topology.BorsukUlam.RestrictionHitsConstantAtLevelA`, `PaperLib.Topology.BorsukUlam.NeverHitsConstantAtLevelA`: level-$k$ subgroup-restriction constant-hit and non-constancy predicates into `TopJoin.iteratedJoin k A`.
- `PaperLib.Topology.BorsukUlam.StolzLevelBound`, `PaperLib.Topology.BorsukUlam.JohnJonesBound`, `PaperLib.Topology.BorsukUlam.FurutaKametaniBound`, `PaperLib.Topology.BorsukUlam.FurutaKametaniStableBound`, `PaperLib.Topology.BorsukUlam.ProjectiveNonConstancyAt`: space-parametrized higher Borsuk–Ulam lower bound and projective non-constancy predicates.

**Main results**

- `PaperLib.Topology.BorsukUlam.levelA_zmod2_realProjectiveOdd_one`, `PaperLib.Topology.BorsukUlam.slevelA_zmod2_realProjectiveOdd_one`, `PaperLib.Topology.BorsukUlam.levelA_zmod2_realProjectiveOdd_two`: exact $\mathbb{Z}/2\mathbb{Z}$-level and stable-level evaluations on $\mathbb{RP}^1$ and $\mathbb{RP}^3$.
- `PaperLib.Topology.BorsukUlam.not_isFixedPointFreeAction_iteratedJoinWith`, `PaperLib.Topology.BorsukUlam.isEmpty_iteratedJoinWith_of_not_isFixedPointFreeAction`, `PaperLib.Topology.BorsukUlam.slink_eq_top_of_not_isFixedPointFreeAction`, `PaperLib.Topology.BorsukUlam.slevelA_eq_top_of_not_isFixedPointFreeAction`, `PaperLib.Topology.BorsukUlam.levelA_eq_top_of_not_isFixedPointFreeAction`, `PaperLib.Topology.BorsukUlam.levelA_zmod2_antipodalDisk`, `PaperLib.Topology.BorsukUlam.slevelA_zmod2_antipodalDisk`: infinite stable link and stable level on non-fixed-point-free spaces and closed Euclidean antipodal disks.
- `PaperLib.Topology.BorsukUlam.slevelA_quotient_le_of_restrictionHitsConstantAtLevelA`, `PaperLib.Topology.BorsukUlam.slevelA_le_of_restrictionHitsConstantAtLevelA`, `PaperLib.Topology.BorsukUlam.neverHitsConstantAtLevelA_of_lt_slevelA`, `PaperLib.Topology.BorsukUlam.neverHitsConstantAtLevelA_of_lt_slevelA_discrete`: topological-group join-extension stable level bounds and non-constancy obstructions.
- `PaperLib.Topology.BorsukUlam.furutaKametaniStableBound_iff_le_slevelA`, `PaperLib.Topology.BorsukUlam.furutaKametaniStableBound_of_gJoinDestabilizes`, `PaperLib.Topology.BorsukUlam.projectiveNonConstancyAt_of_furutaKametaniStableBound`, `PaperLib.Topology.BorsukUlam.furutaKametaniStableBound_complexProjectiveQuat_one`, `PaperLib.Topology.BorsukUlam.not_projectiveNonConstancyAt_cpQuat_one_two_three`: higher Borsuk–Ulam hierarchy and concrete projective, sphere, and disk witnesses.

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Dai & Lam 1984](https://doi.org/10.1007/bf02566358), *Levels in algebra and topology*; [Stolz 1989](https://doi.org/10.1007/bf02564700), *The level of real projective spaces*; [Furuta & Kametani 2005](https://doi.org/10.48550/arxiv.math/0502511), *Equivariant maps between sphere bundles over tori and KO-degree*


### Hyperoctahedral Actions on Stiefel Manifolds and Weight Representations

`PaperLib.Topology.BorsukUlam.HyperoctahedralStiefel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/HyperoctahedralStiefel.lean) · 78 public theorems · 27 definitions · 1,303 lines

Equivariant topological infrastructure for the hyperoctahedral group $\mathcal{B}_k = \mathfrak{S}_2 \wr \mathfrak{S}_k$ (`HyperoctGroup k`) acting freely by signed permutations on the Stiefel manifold `TauCeti.stiefel E k` of orthonormal $k$-frames and linearly on real signed-subset representations (`SignedSubsetRep`, `WalshRep`, `SubsetSignRep`), together with the mod-2 symmetric Euler polynomial `hyperoctEulerPoly` and the canonical direct-sum and block-splitting decompositions of `WalshRep m k n`, proved under standard Lean axioms. Here `HyperoctGroup k` is a transparent `abbrev` for `TauCeti.WreathProduct (Equiv.Perm Bool) (Fin k)` (keeping Stiefel-manifold topology decoupled from symmetric-group representation imports).

**Main declarations**

- `PaperLib.Topology.BorsukUlam.HyperoctGroup`, `PaperLib.Topology.BorsukUlam.coordSign`, `PaperLib.Topology.BorsukUlam.actFrame`, `PaperLib.Topology.BorsukUlam.actStiefel`, `PaperLib.Topology.BorsukUlam.isFree_actStiefel`: transparent wreath-product model of $\mathcal{B}_k$, coordinate sign cocycle, and continuous free left action on `TauCeti.stiefel E k`.
- `PaperLib.Topology.BorsukUlam.SignedSubsetIndex`, `PaperLib.Topology.BorsukUlam.SignedSubsetRep`, `PaperLib.Topology.BorsukUlam.SignedSubsetRep.continuous_iff`, `PaperLib.Topology.BorsukUlam.SignedSubsetRep.smul_val`: generic real signed-subset representation indexed by a `Equiv.Perm (Fin k)`-equivariant index type.
- `PaperLib.Topology.BorsukUlam.WalshIndex`, `PaperLib.Topology.BorsukUlam.WalshRep`, `PaperLib.Topology.BorsukUlam.SubsetSignRep`: $m$-fold real Walsh representations and canonical $j$-subset sign representations.
- `PaperLib.Topology.BorsukUlam.weightSubmodule`, `PaperLib.Topology.BorsukUlam.weightMult`, `PaperLib.Topology.BorsukUlam.hyperoctEulerPoly`, `PaperLib.Topology.BorsukUlam.isSymmetric_hyperoctEulerPoly`, `PaperLib.Topology.BorsukUlam.hyperoctEulerPoly_prod`, `PaperLib.Topology.BorsukUlam.hyperoctEulerPoly_pi`, `PaperLib.Topology.BorsukUlam.weightMult_signedSubsetRep`, `PaperLib.Topology.BorsukUlam.hyperoctEulerPoly_subsetSignRep`: base-subgroup weight Euler polynomials and multiplicativity across products and finite families.
- `PaperLib.Topology.BorsukUlam.WalshRep.equivDirectSum`, `PaperLib.Topology.BorsukUlam.WalshRep.linearEquivDirectSum`, `PaperLib.Topology.BorsukUlam.hyperoctEulerPoly_walshRep`, `PaperLib.Topology.BorsukUlam.WalshRep.equivSplitBlock`, `PaperLib.Topology.BorsukUlam.WalshRep.linearEquivSplitBlock`, `PaperLib.Topology.BorsukUlam.weightMult_splitBlockComplement`, `PaperLib.Topology.BorsukUlam.subsetSumFactor_mul_hyperoctEulerPoly_splitBlock`: canonical direct-sum decomposition of `WalshRep m k n` into `Fin m → ∀ j : Finset.Icc 1 n, SubsetSignRep k j.1` and general splitting of an arbitrary `(r₀, j₀)`-subset block.

**Sources**: [James 1976](https://doi.org/10.1017/cbo9780511600753), *The Topology of Stiefel Manifolds*; [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Blagojević & Karasev 2012](https://doi.org/10.48550/arxiv.1011.0869), *Extensions of theorems of Rattray and Makeev*; [Borel 1953](https://doi.org/10.2307/1969728), *Sur la cohomologie des espaces fibrés principaux et des espaces homogènes de groupes de Lie compacts*


### Equivariant Zero Theorem on Stiefel Manifolds and Sharpness Witnesses

`PaperLib.Topology.BorsukUlam.HyperoctahedralZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/HyperoctahedralZero.lean) · 20 public theorems · 3 definitions · 599 lines

Flags: **1 megatheorem** (stated, not proved)

The Borel--Milnor--Stasheff--Blagojević--Karasev equivariant zero-existence theorem for `HyperoctGroup k`-equivariant maps on the Stiefel manifold `TauCeti.stiefel E k` via the Borel ideal (`Hyperoctahedral.stiefel_equivariant_zero_of_notMem_borelIdeal`, declared as a `megatheorem`), together with the unconditional $k = 1$ Borsuk--Ulam base case and explicit nowhere-zero sharpness constructions proved under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `stiefel_equivariant_zero_of_notMem_borelIdeal` — Equivariant Zero-Existence Theorem on Stiefel Manifolds via the Borel Ideal [Blagojević & Karasev 2012; Borel 1953; Quillen 1971; Milnor & Stasheff 1974]

**Main declarations**

- `Hyperoctahedral.stiefel_equivariant_zero_of_notMem_borelIdeal`: canonical `megatheorem` for maps `TauCeti.stiefel E k → SubsetSignRep k 2 × U` outside `AlgebraicTopology.borelIdeal`.
- `Hyperoctahedral.equipartitionPoly_one_one_notMem_musinIdeal`, `Hyperoctahedral.exists_zero_fin_one`: unconditional $k = 1$ zero theorem under standard Lean axioms.
- `Hyperoctahedral.equipartitionPoly_one_one_sq_mem_musinIdeal`, `Hyperoctahedral.exists_nowhereZero_fin_one_two`, `Hyperoctahedral.equipartitionPoly_two_two_sq_mem_musinIdeal`, `Hyperoctahedral.exists_nowhereZero_fin_two_two`: sharpness constructions in $k = 1$ and $k = 2$.
- `Hyperoctahedral.DetSignPair2`, `Hyperoctahedral.weightMult_detSignPair2`, `Hyperoctahedral.hyperoctEulerPoly_detSignPair2`, `Hyperoctahedral.hyperoctEulerPoly_prod_subsetSign_detSignPair2`, `Hyperoctahedral.notMem_borelIdeal_subsetSign_two_one`, `Hyperoctahedral.exists_nowhereZero_detPair_fin_two`: sign-twisted pair representation and sharpness witness for the `SubsetSignRep k 2` factor.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem stating the Borel-ideal equivariant zero-existence theorem for hyperoctahedral maps on Stiefel manifolds. (1 declaration; Blagojević & Karasev 2012; Borel 1953; Quillen 1971; Milnor & Stasheff 1974)

**Sources**: [Milnor & Stasheff 1974](https://doi.org/10.1515/9781400881826), *Characteristic Classes*; [James 1976](https://doi.org/10.1017/cbo9780511600753), *The Topology of Stiefel Manifolds*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Blagojević & Karasev 2012](https://doi.org/10.48550/arxiv.1011.0869), *Extensions of theorems of Rattray and Makeev*; [Borel 1953](https://doi.org/10.2307/1969728), *Sur la cohomologie des espaces fibrés principaux et des espaces homogènes de groupes de Lie compacts*; [Quillen 1971](https://doi.org/10.2307/1970770), *The Spectrum of an Equivariant Cohomology Ring: I*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


### Brouwer's Invariance of Domain, Antilipschitz Bijectivity, and Manifold Dimension Invariance

`PaperLib.Topology.BorsukUlam.InvarianceDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/InvarianceDomain.lean) · 52 public theorems · 6 definitions · 799 lines

Combining Borsuk's antipodal zero principle on the unit hypercube with the three-shell homotopy (`PaperLib.Topology.BorsukUlam.TuckerCube`), this module establishes Brouwer's Invariance of Domain Theorem on $\mathbb{R}^d$ and on finite-dimensional real inner product spaces, deduces closed-range, open-map, and bijectivity theorems for continuous antilipschitz operators, and develops local Euclidean invariance of domain, manifold invariance of domain, and topological invariance of manifold dimension.

**Main declarations**

- `zero_mem_interior_image_unitCube`, `isOpenMap_of_continuous_injective_pi`, `isOpenMap_of_continuous_injective`: Brouwer's Invariance of Domain Theorem on $\mathbb{R}^d$ and on finite-dimensional real inner product spaces.
- `AntilipschitzWith.isClosed_range_of_continuous`, `AntilipschitzWith.bijective_of_continuous_of_isOpenMap`, `AntilipschitzWith.isOpenMap_of_continuous`, `AntilipschitzWith.bijective_of_continuous`, `AntilipschitzWith.surjective_of_continuous`, `antilipschitzWith_of_mul_norm_sub_le`, `injective_of_mul_norm_sub_le`, `isOpenMap_of_continuous_of_mul_norm_sub_le`, `isClosed_range_of_continuous_of_mul_norm_sub_le`, `bijective_of_continuous_of_mul_norm_sub_le`, `surjective_of_continuous_of_mul_norm_sub_le`: closed range, open-map property, and bijectivity of continuous antilipschitz maps.
- `radialBallMap`, `isOpen_range_of_continuous_injective_subtype`, `isOpenMap_of_continuous_injective_subtype`, `isOpenEmbedding_of_continuous_injective_subtype`, `homeomorphRangeOfContinuousInjective`, `isOpen_image_of_continuousOn_injOn`, `homeomorphImageOfContinuousOnInjOn`: radial ball compression and local Euclidean invariance of domain on open subsets of finite-dimensional real inner product spaces.
- `ChartedSpace.isOpen_image_of_continuousOn_injOn`, `ChartedSpace.isOpenMap_of_continuous_injective_subtype`, `ChartedSpace.isOpenEmbedding_of_continuous_injective_subtype`, `ChartedSpace.homeomorphImageOfContinuousOnInjOn`, `ChartedSpace.isOpenMap_of_continuous_injective`, `ChartedSpace.isOpenEmbedding_of_continuous_injective`, `ChartedSpace.isOpen_range_of_continuous_injective`, `ChartedSpace.homeomorphRangeOfContinuousInjective`, `ChartedSpace.isOpenMap_of_homeomorph_open`, `ChartedSpace.isOpenEmbedding_of_homeomorph_open`: invariance of domain on topological $n$-manifolds.
- `euclideanPadZero`, `ChartedSpace.not_injective_of_continuous_subtype_of_lt`, `ChartedSpace.not_exists_continuous_injective_subtype_of_lt`, `ChartedSpace.not_injOn_of_continuousOn_of_lt`, `ChartedSpace.not_exists_continuousOn_injOn_of_lt`, `ChartedSpace.eq_of_homeomorph`, `ChartedSpace.eq_of_nonempty_homeomorph`, `nontrivial_image_radialBallMap_euclideanTwo`, `isOpen_image_radialBallMap_euclideanTwo`: non-embedding across dimensions, topological invariance of manifold dimension, and concrete two-dimensional `[Nontrivial]` witnesses.

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


### Equivariant Topological Index, Coset Retractions, and Integer Translation

`PaperLib.Topology.BorsukUlam.JoinIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/JoinIndex.lean) · 12 public theorems · 8 definitions · 521 lines

Flags: 1 formalization caveat

For a group `G` acting on a topological space `X`, the equivariant topological index `ind_G(X)` is the infimum in `ℕ∞` of `n : ℕ` for which there exists a continuous `G`-equivariant map `X →_G TopJoin.iteratedJoin n G` into the `(n + 1)`-fold iterated join `E_n G`. Building on the simplex quotient presentation and join concatenation API in `PaperLib.Topology.BorsukUlam.SimplexJoin`, this module develops `EquivariantMap.topIndex`, proves monotonicity, fixed-point obstruction, join subadditivity for finite discrete `G` or compact `G`-spaces, right-coset retractions `E_n G →_H E_n H` for subgroups `H ≤ G`, and the integer translation collapse `ind_ℤ(ℝ) = ind_ℤ(E_{n+1} ℤ) = 1`. All results are proved under standard Lean axioms.

**Main declarations**

- `EquivariantMap.topIndex`, `EquivariantMap.topIndex_le_natCast_iff`, `EquivariantMap.topIndex_eq_zero_iff`, `EquivariantMap.topIndex_iteratedJoin_le`, `EquivariantMap.topIndex_le_of_equivariantMap`, `EquivariantMap.topIndex_eq_of_equivariantHomeomorph`, `EquivariantMap.topIndex_eq_top_of_not_isFixedPointFreeAction`: equivariant topological index threshold, monotonicity, homeomorphism invariance, and non-free obstruction.
- `EquivariantMap.topIndex_topJoin_le`, `EquivariantMap.topIndex_topJoin_le_of_compact`: join subadditivity `ind_G(X * Y) ≤ ind_G(X) + ind_G(Y) + 1` for finite discrete `G` or compact `X, Y`.
- `EquivariantMap.discreteSubgroupIncl`, `EquivariantMap.discreteSubgroupRetract`, `EquivariantMap.nonempty_equivariantMap_iteratedJoin_subgroup`: canonical `H`-equivariant inclusion and right-coset retraction between `E_n H` and `E_n G`.
- `TopJoin.intShiftMulActionReal`, `TopJoin.realToJoinMultiplicativeInt`, `TopJoin.iteratedJoinToRealMultiplicativeInt`, `TopJoin.topIndex_real_multiplicative_int`, `TopJoin.topIndex_iteratedJoin_multiplicative_int`: integer translation action and topological index collapse `ind_ℤ(ℝ) = ind_ℤ(E_{n+1} ℤ) = 1`.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Dold 1983](https://doi.org/10.1090/conm/019/711043), *Simple proofs of some Borsuk-Ulam results*; [Fadell & Husseini 1988](https://doi.org/10.1017/s0143385700009342), *An ideal-valued cohomological index theory with applications to Borsuk–Ulam and Bourgin–Yang theorems*


### Kuhn–Freudenthal Cubical Triangulation, Ky Fan Parity, and General-Dimension Borsuk–Ulam

`PaperLib.Topology.BorsukUlam.KuhnParity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/KuhnParity.lean) · 44 public theorems · 6 definitions · 688 lines

This module completes the proof of the general-dimension Borsuk–Ulam theorem (`borsukUlamFor` and `no_antipodal_map_sphere_succ`) for all dimensions $m \in \mathbb{N}$ via the Kuhn–Freudenthal simplicial subdivision of $[-N, N]^k$ and discrete Ky Fan–Tucker $\mathbb{Z}/2\mathbb{Z}$ alternating-chain parity induction:

1. Kuhn $k$-simplices (`AntipodalSphere.kuhnVertex`), coordinate-stabilizer permutations (`AntipodalSphere.permCastSucc`), cubical grids (`AntipodalSphere.cubeGrid`), scaled grid embeddings (`AntipodalSphere.scaleGrid`), and induced sphere grid labels (`AntipodalSphere.gridLabel`), together with internal facet swap cancellation, cyclic boundary shifts, lateral face degeneracy, and antipodal top/bottom face involution.
2. The total Kuhn–Freudenthal alternating parity sum (`AntipodalSphere.kuhnParitySum`), inductive boundary reduction proving `kuhnParitySum = 1` in $\mathbb{Z}/2\mathbb{Z}$ (`AntipodalSphere.kuhnParitySum_eq_one`), uniform-continuity mesh selection on $[-1, 1]^n$ (`AntipodalSphere.exists_grid_no_complementary_labels`), and the unconditional Borsuk–Ulam theorem $S^m \not\to_{\mathbb{Z}/2\mathbb{Z}} S^{m-1}$ (`no_antipodal_map_sphere_succ`, `AntipodalSphere.borsukUlamFor`) in every dimension $m \in \mathbb{N}$.

**Main declarations**

- `AntipodalSphere.kuhnVertex`, `AntipodalSphere.permCastSucc`, `AntipodalSphere.cubeGrid`, `AntipodalSphere.scaleGrid`, and `AntipodalSphere.gridLabel`: Kuhn–Freudenthal cubical subdivision of $[-N, N]^k$ and induced sphere grid labeling.
- `AntipodalSphere.kuhnParitySum`, `AntipodalSphere.kuhnParitySum_succ`, and `AntipodalSphere.kuhnParitySum_eq_one`: total $\mathbb{Z}/2\mathbb{Z}$ alternating-simplex parity sum and inductive boundary reduction showing it equals $1 \in \mathbb{Z}/2\mathbb{Z}$.
- `no_antipodal_map_sphere_succ` and `AntipodalSphere.borsukUlamFor` (exported as `borsukUlamFor`): unconditional Borsuk–Ulam non-existence theorem $S^m \not\to_{\mathbb{Z}/2\mathbb{Z}} S^{m-1}$ for every $m \in \mathbb{N}$.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Kuhn 1960](https://doi.org/10.1147/rd.45.0518), *Some Combinatorial Lemmas in Topology*; [Freudenthal 1942](https://doi.org/10.2307/1968813), *Simplizialzerlegungen von beschränkter Flachheit*; [Fan 1952](https://doi.org/10.2307/1969651), *A Generalization of Tucker's Combinatorial Lemma with Topological Applications*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


### Barycentric Level Posets and Chain Subdivision Weights

`PaperLib.Topology.BorsukUlam.LevelPosetSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/LevelPosetSubdivision.lean) · 14 public theorems · 8 definitions · 499 lines

For a prime `p`, let `C_p := Multiplicative (ZMod p)` act freely on the level poset `LevelPoset p n := C_p × Fin (n + 1)` with strict level order `(g, i) < (h, j) ↔ i < j`. Iterating the poset `OrderChain P` of nonempty chains ordered by inclusion produces the `r`-fold barycentric chain poset `IteratedLevelPoset p n r`, equipped with recursive barycentric vertex weights `barycentricWeight p n r : IteratedLevelPoset p n r → LevelPoset p n → ℝ` whose chain diameter shrinks by `(n / (n + 1))^r`. All results are proved under standard Lean axioms.

**Main declarations**

- `SmithChain.LevelPoset`, `SmithChain.LevelPoset.le_iff`, `SmithChain.LevelPoset.lt_iff`, `SmithChain.isFreeAction_levelPoset`: the prime-cyclic level poset `C_p × Fin (n + 1)`.
- `SmithChain.OrderChain`, `SmithChain.isFreeAction_orderChain`: poset of nonempty chains ordered by inclusion, inheriting order-preserving free group actions.
- `SmithChain.IteratedLevelPoset`, `SmithChain.isFreeAction_iteratedLevelPoset`: `r`-fold barycentric chain poset of `LevelPoset p n` with free order-preserving `C_p`-action.
- `SmithChain.barycentricWeight`, `SmithChain.barycentricWeight_nonneg`, `SmithChain.sum_barycentricWeight`, `SmithChain.isChain_support_barycentricWeight`, `SmithChain.barycentricWeight_smul`, `SmithChain.dist_barycentricWeight_le_of_comparable`: barycentric vertex coordinates in `LevelPoset p n → ℝ` and chain diameter decay `(n/(n+1))^r`.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Dold 1983](https://doi.org/10.1090/conm/019/711043), *Simple proofs of some Borsuk-Ulam results*


### Discrete Necklace Splitting and Interval Cut Rounding

`PaperLib.Topology.BorsukUlam.NecklaceSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/NecklaceSplitting.lean) · 55 public theorems · 8 definitions · 964 lines

This module formalizes ordered interval partitions of finite linearly ordered sets and establishes the **Goldberg–West Discrete Two-Thief Necklace-Splitting Theorem** (Goldberg & West 1985; Alon & West 1986) under standard Lean axioms via continuous sphere-cut bead weights, the classical Euclidean Borsuk–Ulam odd-map zero theorem (`exists_zero_of_continuous_odd_sphere`), fractional-bead weight rounding, and monotone active-piece fiber assignment, together with cut-count and disjointness sharpness counterexamples.

**Main declarations**

- `BorsukUlam.IsOrderedIntervalPartition`: predicate stating that `I : Fin m → Finset V` partitions a finite linearly ordered type `V` into `m` pairwise disjoint intervals in strict left-to-right order, together with order-convexity (`BorsukUlam.IsOrderedIntervalPartition.ordConnected`), `OrderIso` transport, and monotone fiber construction (`BorsukUlam.isOrderedIntervalPartition_fiber_of_monotone`).
- `BorsukUlam.sphereCutPos`, `BorsukUlam.beadPieceOverlap`, `BorsukUlam.signedBeadPieceWeight`, and `BorsukUlam.exists_sphere_signedBeadPieceWeight_sum_eq_zero`: continuous sphere-parameterized cumulative cut positions on $[0, n]$, bead-piece overlap lengths summing to $1$ with cross-bead active-piece monotonicity (`BorsukUlam.le_of_beadPieceOverlap_pos`), continuous strictly odd signed piece weights, and existence of a simultaneous zero on $S^k$.
- `BorsukUlam.exists_orderedIntervalPartition_necklace_splitting_fin`, `BorsukUlam.exists_orderedIntervalPartition_necklace_splitting`, `BorsukUlam.exists_orderedIntervalPartition_necklace_splitting_fintype`, and `BorsukUlam.exists_orderedIntervalPartition_partial_coloring`: the Goldberg–West two-thief discrete necklace-splitting theorem on `Fin n` and arbitrary finite linear orders `V` for $k$ (or `Fintype.card ι`) pairwise disjoint color classes and partial $k$-colorings.
- `BorsukUlam.pairedBeadColoring`, `BorsukUlam.not_exists_orderedIntervalPartition_pairedBeadColoring`, `BorsukUlam.overlappingPairColoring`, `BorsukUlam.not_exists_balanced_bipartition_overlappingPairColoring`, and `BorsukUlam.not_exists_orderedIntervalPartition_overlappingPairColoring`: cut-count sharpness ($k$ intervals do not suffice for $k \ge 1$ disjoint color pairs on `Fin (2 * k)`) and disjointness sharpness (three pairwise overlapping color pairs on `Fin 3` admit no balanced bipartition or interval partition of any size).

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Goldberg & West 1985](https://doi.org/10.1137/0606010), *Bisection of Circle Colorings*; [Alon & West 1986](https://doi.org/10.1090/s0002-9939-1986-0861764-9), *The Borsuk-Ulam Theorem and Bisection of Necklaces*; [Alon 1987](https://doi.org/10.1016/0001-8708(87)90055-7), *Splitting necklaces*


### Classical Euclidean Borsuk–Ulam Coincidence and the Octahedral Tucker Lemma

`PaperLib.Topology.BorsukUlam.OctahedralTucker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/OctahedralTucker.lean) · 75 public theorems · 12 definitions · 849 lines

Flags: 1 formalization caveat

This module derives the classical Euclidean Borsuk–Ulam coincidence and odd-map zero theorems from the general-dimension antipodal non-existence theorem (`no_antipodal_map_sphere_succ`), develops the canonical face partial order and support API for sign vectors `ι → SignType`, and proves the Octahedral Tucker Lemma under standard Lean axioms via elementary continuous tent-threshold weights.

**Main declarations**

- `exists_zero_of_continuous_odd_sphere`, `exists_antipodal_eq_of_continuous_sphere`, `exists_zero_of_continuous_odd_sphere_euclidean`, `exists_antipodal_eq_of_continuous_sphere_euclidean`, `exists_zero_of_continuous_odd_sphere_finrank`, and `exists_antipodal_eq_of_continuous_sphere_finrank`: classical Borsuk–Ulam zero and antipodal coincidence theorems on unit Euclidean spheres $S^r \subset \mathbb{R}^{r+1}$ into $\mathbb{R}^m$ and finite-dimensional real normed spaces of dimension $\le r$.
- `SignVec.FaceLE`, `SignVec.signSupport`, `SignVec.intSignVecEquiv`, and `SignVec.nonzeroIntSignVecEquiv`: the face partial order on sign vectors `ι → SignType`, finite support finsets, and explicit equivalences with $\{-1, 0, 1\}$-valued integer vectors.
- `octahedralMinPos`, `octahedralMaxZero`, `octahedralWeight`, `exists_octahedralWeight_pos`, and `faceLE_or_faceLE_of_octahedralWeight_pos`: continuous antipodally symmetric tent-threshold weights whose simultaneously active sign vectors are pairwise comparable in `SignVec.FaceLE`.
- `octahedral_tucker_succ`, `octahedral_tucker`, `octahedral_tucker_fin`, `octahedral_tucker_fin_abs`, and `octahedral_tucker_int_fin`: the Octahedral Tucker Lemma over arbitrary finite index types and `Fin N`, together with concrete `N = 2` non-vacuity and all-dimension label-bound sharpness witnesses (`SignVec.firstNonzeroLabel`).

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Fan 1952](https://doi.org/10.2307/1969651), *A Generalization of Tucker's Combinatorial Lemma with Topological Applications*; [Freund & Todd 1981](https://doi.org/10.1016/0097-3165(81)90027-3), *A constructive proof of Tucker's combinatorial lemma*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


### Equivariant Zeros of Hyperoctahedral Maps on Orthonormal Frames

`PaperLib.Topology.BorsukUlam.OrthogonalEquivariantZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/OrthogonalEquivariantZero.lean) · 52 public theorems · 10 definitions · 499 lines

Flags: states conjecture(s)

This module introduces ordered orthonormal frames `EquivariantTopology.OrthonormalFrame k` in $\mathbb{R}^k$, the left action of the hyperoctahedral group $B_k = (\mathbb{Z}/2\mathbb{Z})^k \rtimes S_k$ by coordinate sign flips and index permutations, the $\binom{k}{2}$-dimensional real pair-sign representation `EquivariantTopology.PairSignRep k`, the equivariance predicate `EquivariantTopology.IsHyperoctahedralEquivariant`, and the canonical hypothesis `EquivariantTopology.MusinOrthogonalZeroHypothesis k` for Musin's equivariant zero theorem on the orthogonal group $O(k)$.

**Main declarations**

- `EquivariantTopology.OrthonormalFrame`, `EquivariantTopology.stdOrthonormalFrame`: ordered orthonormal $k$-frames in $\mathbb{R}^k$ with the subspace topology.
- `EquivariantTopology.signFlipFrame`, `EquivariantTopology.permFrame`: continuous left actions of sign-flip vectors and permutations on `OrthonormalFrame k`, satisfying semidirect commutation.
- `EquivariantTopology.PairSignRep`, `EquivariantTopology.signFlipRep`, `EquivariantTopology.permRep`: the $\binom{k}{2}$-dimensional real $B_k$-representation indexed by $2$-element subsets of `Fin k`.
- `EquivariantTopology.IsHyperoctahedralEquivariant`: $B_k$-equivariance predicate for maps `OrthonormalFrame k → PairSignRep k`.
- `EquivariantTopology.MusinOrthogonalZeroHypothesis`: canonical `Prop` statement of Musin's equivariant zero theorem on $O(k)$ (O. R. Musin, 2026, preprint, *Borsuk–Ulam type theorem for the orthogonal group and orthogonal four-partitions*, Theorem 1.1).
- `EquivariantTopology.musinOrthogonalZeroHypothesis_zero`, `EquivariantTopology.musinOrthogonalZeroHypothesis_one`, `EquivariantTopology.musinOrthogonalZeroHypothesis_two`: unconditional proofs for $k = 0, 1, 2$ under standard Lean axioms.

**Literature-linked results**

- *conjecture, exact match* — Prop-valued hypothesis formalizing Musin's hyperoctahedral zero property on the orthogonal frame space O(k). (1 declaration; Musin 2026)

**Sources**: [James 1976](https://doi.org/10.1017/cbo9780511600753), *The Topology of Stiefel Manifolds*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Musin 2026](https://doi.org/10.48550/arxiv.2609.09688), *Borsuk-Ulam type theorem for the orthogonal group and orthogonal four-partitions*; [Blagojević & Karasev 2012](https://doi.org/10.48550/arxiv.1011.0869), *Extensions of theorems of Rattray and Makeev*


### Multi-Sphere $(\mathbb{Z}/2\mathbb{Z})^S$-Equivariant Borsuk–Ulam and Walsh Balance Theorems

`PaperLib.Topology.BorsukUlam.ProductSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/ProductSphere.lean) · 7 public theorems · 19 definitions · 1,408 lines

This module proves Guth's multi-sphere $(\mathbb{Z}/2\mathbb{Z})^S$-equivariant zero theorem on a product of unit spheres $\prod_{j : \mathrm{Fin}\ S} S^{2^j}$ (`AntipodalSphere.exists_zero_of_zmod2_equivariant_prod_sphere`) and its Walsh–Fourier hypercube equalization corollary (`AntipodalSphere.exists_walsh_balanced_prod_sphere`), together with the single-factor base case and a dimension-sharpness counterexample.

**Main declarations**

- `AntipodalSphere.boolToZMod2`: canonical map `Bool → Multiplicative (ZMod 2)` sending `false ↦ 1` and `true ↦ Multiplicative.ofAdd 1`.
- `AntipodalSphere.exists_zero_of_zmod2_equivariant_prod_sphere`: common zero theorem for $(\mathbb{Z}/2\mathbb{Z})^S$-equivariant maps on $\prod_{j : \mathrm{Fin}\ S} S^{2^j}$.
- `AntipodalSphere.exists_walsh_balanced_prod_sphere`: Walsh–Fourier hypercube equalization on $\prod_{j : \mathrm{Fin}\ S} S^{2^j}$.
- `AntipodalSphere.exists_zero_prod_sphere_one`: single-factor (`S = 1`) specialization.
- `AntipodalSphere.not_exists_zero_prod_sphere_lower_dim`: sharpness counterexample showing that lowering a sphere dimension from $S^1$ to $S^0$ invalidates the common zero property.

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


### Classical Levels of Odd Real and Quaternionic-Involutive Complex Projective Spaces

`PaperLib.Topology.BorsukUlam.ProjectiveLevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/ProjectiveLevel.lean) · 37 public theorems · 6 definitions · 501 lines

This module evaluates the Dai–Lam classical level and colevel (`PaperLib.Topology.BorsukUlam.classicalLevel`, `PaperLib.Topology.BorsukUlam.classicalColevel`) on low-dimensional odd real projective spaces $\mathbb{RP}^{2k-1}$ (`PaperLib.Topology.BorsukUlam.RealProjectiveOdd`) and quaternionic-involutive complex projective spaces $\mathbb{CP}^{2k-1}$ (`PaperLib.Topology.BorsukUlam.ComplexProjectiveQuat`), and formalizes the statement and initial cases ($k = 0, 1, 2$) of Stolz's projective level theorem (`PaperLib.Topology.BorsukUlam.StolzLevelTheoremFor`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Stolz's level theorem predicate (`PaperLib.Topology.BorsukUlam.StolzLevelTheoremFor`)**: states $\mathrm{level}(\mathbb{RP}^{2k-1}) = L_{\mathrm{Stolz}}(k)$, verified unconditionally at $k = 0$ ($\mathbb{RP}^{-1} = \emptyset$), $k = 1$ ($\mathbb{RP}^1$), and $k = 2$ ($\mathbb{RP}^3$).
2. **Equivariant homeomorphism $\mathbb{RP}^1 \cong_{\mathbb{Z}/2\mathbb{Z}} S^1$**: complex squaring $z \mapsto z^2$ on $S(\mathbb{C}^1)$ descends to a continuous $\mathbb{Z}/2\mathbb{Z}$-equivariant homeomorphism `PaperLib.Topology.BorsukUlam.realProjectiveOddOneEquivariantHomeomorphSphereTwo` onto `PaperLib.Topology.BorsukUlam.AntipodalSphere 2`, yielding `classicalLevel (RealProjectiveOdd 1) = 2` and `classicalColevel (RealProjectiveOdd 1) = 2`.
3. **Quarter-period winding obstruction and exact level of $\mathbb{RP}^3$**: the hemisphere family `PaperLib.Topology.BorsukUlam.rpThreeCapLoop` in $S(\mathbb{C}^2)$ satisfies quarter-period multiplication by $i$ along its equatorial boundary, ruling out $\mathbb{Z}/2\mathbb{Z}$-equivariant maps $\mathbb{RP}^3 \to S^1$ and proving `classicalLevel (RealProjectiveOdd 2) = 3` alongside the Hopf upper bound.
4. **Exact level and colevel of $\mathbb{CP}^1$ and general Hopf bounds**: mutual equivariant maps from `PaperLib.Topology.BorsukUlam.QuaternionicHopf` between `ComplexProjectiveQuat 1` and `AntipodalSphere 3` give `classicalLevel (ComplexProjectiveQuat 1) = 3` and `classicalColevel (ComplexProjectiveQuat 1) = 3`, while the general quaternionic Hopf map and projective quotient map establish upper bounds $\le 3k$.

**Main definitions**

- `PaperLib.Topology.BorsukUlam.StolzLevelTheoremFor`: Stolz's projective level equality `classicalLevel (RealProjectiveOdd k) = ((stolzLevelFormula k : ℕ) : EReal)`.
- `PaperLib.Topology.BorsukUlam.complexUnitSphereOneSqVec`, `PaperLib.Topology.BorsukUlam.realProjectiveOddOneToSphereTwoFun`, `PaperLib.Topology.BorsukUlam.realProjectiveOddOneToSphereTwo`, `PaperLib.Topology.BorsukUlam.realProjectiveOddOneEquivariantHomeomorphSphereTwo`: explicit $\mathbb{Z}/2\mathbb{Z}$-equivariant squaring homeomorphism $\mathbb{RP}^1 \simeq_{\mathbb{Z}/2\mathbb{Z}} S^1$.
- `PaperLib.Topology.BorsukUlam.rpThreeCapLoop`: hemisphere loop family in $S(\mathbb{C}^2)$ connecting $(1, 0)$ to a quarter-period-$i$ equatorial circle.

**Main results**

- `PaperLib.Topology.BorsukUlam.natCast_succ_le_classicalLevel_of_isEmpty`, `PaperLib.Topology.BorsukUlam.classicalLevel_realProjectiveOdd_two_mul_le_complexProjectiveQuat`, `PaperLib.Topology.BorsukUlam.classicalLevel_complexProjectiveQuat_le`, `PaperLib.Topology.BorsukUlam.classicalLevel_realProjectiveOdd_two_mul_le`: general equivariant lower bounds and Furuta–Kametani projective pushforward inequalities.
- `PaperLib.Topology.BorsukUlam.classicalLevel_realProjectiveOdd_one`, `PaperLib.Topology.BorsukUlam.classicalColevel_realProjectiveOdd_one`, `PaperLib.Topology.BorsukUlam.stolzLevelTheoremFor_zero`, `PaperLib.Topology.BorsukUlam.stolzLevelTheoremFor_one`: exact level/colevel evaluations on $\mathbb{RP}^{-1}$ and $\mathbb{RP}^1$.
- `PaperLib.Topology.BorsukUlam.isEmpty_equivariantMap_realProjectiveOdd_two_sphere_two`, `PaperLib.Topology.BorsukUlam.classicalLevel_realProjectiveOdd_two`, `PaperLib.Topology.BorsukUlam.stolzLevelTheoremFor_two`: quarter-period winding obstruction $\mathbb{RP}^3 \not\to_G S^1$ and exact evaluation $\mathrm{level}(\mathbb{RP}^3) = 3$.
- `PaperLib.Topology.BorsukUlam.classicalLevel_complexProjectiveQuat_one`, `PaperLib.Topology.BorsukUlam.classicalColevel_complexProjectiveQuat_one`, `PaperLib.Topology.BorsukUlam.isEmpty_equivariantMap_complexProjectiveQuat_one_sphere_two`: exact $\mathbb{CP}^1$ level and colevel evaluations.

**Literature-linked results**

- *theorem, exact match* — Prop-valued predicate stating Stolz's projective level formula for odd real projective spaces. (1 declaration; Stolz 1989)

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Stolz 1989](https://doi.org/10.1007/bf02564700), *The level of real projective spaces*; [Dai & Lam 1984](https://doi.org/10.1007/bf02566358), *Levels in algebra and topology*; [Dai, Lam & Peng 1980](https://doi.org/10.1090/s0273-0979-1980-14826-0), *Levels in algebra and topology*


### Connectedness of Finitely Punctured Euclidean Sets and Manifolds

`PaperLib.Topology.BorsukUlam.PuncturedManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/PuncturedManifold.lean) · 40 public theorems · 1 definitions · 691 lines

In Euclidean space $\mathbb{R}^m$ of dimension $m \ge 2$, every vector $u \in \mathbb{R}^m$ admits an explicit nonzero orthogonal vector `orthoTransverseVec` supported in the first two coordinates. Perturbing midpoints along `orthoTransverseVec` shows that removing any finite set $F$ from a nonempty open convex subset $C \subseteq \mathbb{R}^m$ preserves path-connectedness. Passing through coordinate charts (and bridging `TauCeti.isPathConnected_ball_sdiff_singleton` and `TauCeti.isPreconnected_compl_of_isDiscrete`) extends connectedness and path-connectedness to closed-discrete complements on connected topological $m$-manifolds and to finitely punctured connected open subsets of topological $m$-manifolds ($m \ge 2$).

**Main declarations**

- `orthoTransverseVec`, `orthoTransverseVec_def`, `orthoTransverseVec_apply`, `orthoTransverseVec_zero`, `inner_orthoTransverseVec_right`, `inner_orthoTransverseVec_left`, `orthoTransverseVec_ne_zero`, `right_eq_zero_of_smul_add_smul_orthoTransverseVec`, `left_eq_zero_of_smul_add_smul_orthoTransverseVec`, `linearIndependent_orthoTransverseVec`: explicit nonzero orthogonal vector in the $(e_0, e_1)$-plane of $\mathbb{R}^m$ ($2 \le m$) and its coordinate, orthogonality, and linear independence API.
- `IsOpen.isPathConnected_diff_finite`, `isPathConnected_ball_diff_finite`, `isConnected_ball_diff_finite`, `isPreconnected_ball_diff_finite`, `isPathConnected_ball_diff_singleton`, `isConnected_ball_diff_singleton`, `isPathConnected_univ_diff_finite`, `isConnected_univ_diff_finite`, `isPathConnected_compl_singleton_euclideanSpace`, `isConnected_compl_singleton_euclideanSpace`: path-connectedness and connectedness of finitely punctured nonempty open convex sets, open balls, and $\mathbb{R}^m$ ($2 \le m$).
- `ChartedSpace.exists_mem_nhds_subset_isConnected_sdiff_singleton`, `ChartedSpace.isPreconnected_compl_of_isDiscrete`, `ChartedSpace.isConnected_compl_of_isDiscrete`, `ChartedSpace.isPathConnected_compl_of_isDiscrete`, `ChartedSpace.isConnected_open_diff_singleton`, `ChartedSpace.isConnected_open_diff_finite`, `ChartedSpace.isPathConnected_open_diff_finite`, `ChartedSpace.isPathConnected_open_diff_singleton`, `ChartedSpace.isConnected_univ_diff_finite`, `ChartedSpace.isPathConnected_univ_diff_finite`, `ChartedSpace.connectedSpace_subtype_univ_diff_finite`, `ChartedSpace.isConnected_compl_singleton`, `ChartedSpace.isPathConnected_compl_singleton`, `ChartedSpace.connectedSpace_compl_singleton`: closed-discrete and finite-puncture connectedness and path-connectedness on topological $m$-manifolds ($2 \le m$).
- `nontrivial_ball_diff_pair_euclideanTwo`, `isPathConnected_ball_diff_pair_euclideanTwo`, `not_isConnected_compl_singleton_euclideanOne`: concrete `[Nontrivial]` two-dimensional witnesses and one-dimensional sharpness of $2 \le m$.

**Sources**: [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; Munkres 2000, *Topology*; Engelking 1989, *General Topology*


### Equivariant Projective Projections and Quaternionic Hopf Fibrations

`PaperLib.Topology.BorsukUlam.QuaternionicHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/QuaternionicHopf.lean) · 71 public theorems · 14 definitions · 724 lines

This module constructs three fundamental $\mathbb{Z}/2\mathbb{Z}$-equivariant maps connecting odd real projective spaces, quaternionic-involutive complex projective spaces, and antipodal Euclidean spheres:

- The canonical $\mathbb{Z}/2\mathbb{Z}$-equivariant quotient projection $\mathbb{RP}^{4k-1} \to \mathbb{CP}^{2k-1}$ (`realToComplexProjectiveQuat`, `realToComplexProjectiveQuatMap`);
- The coordinatewise normalized quaternionic Hopf map $\mathbb{CP}^{2k-1} \to S^{3k-1}$ (`complexProjectiveQuatToSphere`) and its $k = 1$ specialization $\mathbb{CP}^1 \to S^2$ (`hopfEquivariantMap`);
- The explicit hemisphere-gluing $\mathbb{Z}/2\mathbb{Z}$-equivariant map $S^2 \to \mathbb{CP}^1$ (`hopfInverseEquivariantMap`) in the opposite direction at $k = 1$.

**Main declarations**

- `complexToQuatSphere`, `realToComplexProjectiveQuat`, `realToComplexProjectiveQuatMap`: the $\mathbb{Z}/2\mathbb{Z}$-equivariant quotient projection $\mathbb{RP}^{4k-1} \to \mathbb{CP}^{2k-1}$.
- `quatImComponent`, `rawHopfVec`, `normalizedHopfToVec`, `complexProjectiveQuatToVec`, `complexProjectiveQuatSpherePt`, `complexProjectiveQuatToSphere`, `hopfEquivariantMap`: the coordinatewise quaternionic Hopf map $\mathbb{CP}^{2k-1} \to S^{3k-1}$ and its specialization $\mathbb{CP}^1 \to S^2$.
- `hopfNorthQuat`, `hopfNorthSphere`, `hopfInverseToComplexProjectiveQuat`, `hopfInverseEquivariantMap`: the explicit hemisphere-gluing $\mathbb{Z}/2\mathbb{Z}$-equivariant map $S^2 \to \mathbb{CP}^1$.

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Hopf 1964](https://doi.org/10.1007/978-3-662-25046-4_7), *Über die Abbildungen von Sphären auf Sphären niedrigerer Dimension*; [Hopf 1931](https://doi.org/10.1007/bf01457962), *Über die Abbildungen der dreidimensionalen Sphäre auf die Kugelfläche*; [Stolz 1989](https://doi.org/10.1007/bf02564700), *The level of real projective spaces*


### Odd Real Projective Spaces and Quaternionic-Involutive Complex Projective Spaces

`PaperLib.Topology.BorsukUlam.QuaternionicProjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/QuaternionicProjective.lean) · 104 public theorems · 21 definitions · 952 lines

This module develops complex-pair quaternion identifications, the quadratic quaternionic Hopf map $\eta_{\mathbb{H}}(a) = a \mathbf{i} \bar{a}$ on $\mathbb{H}$, complex unit spheres $S(\mathbb{C}^m)$ and odd real projective spaces $\mathbb{RP}^{2m-1}$ (`RealProjectiveOdd`) with their complex-structure involution, and quaternionic unit spheres $S(\mathbb{H}^k)$ and complex projective spaces $\mathbb{CP}^{2k-1}$ (`ComplexProjectiveQuat`) realized as right-$U(1)$ quotients with their quaternionic right-$\mathbf{j}$ involution. We prove compact Hausdorff topologies on all spheres and projective quotients and establish jointly continuous, free, fixed-point-free actions of `Multiplicative (ZMod 2)`.

**Main declarations**

- `quatI`, `quatJ`, `complexPairToQuat`, `quatHopf`: imaginary quaternion units $\mathbf{i}$ and $\mathbf{j}$, the $\mathbb{R}$-linear isometric identification $\psi : \mathbb{C} \times \mathbb{C} \to \mathbb{H}$ intertwining complex multiplication by $i$ with right multiplication by $\mathbf{j}$, and the pure-imaginary quadratic Hopf map $a \mapsto a \mathbf{i} \bar{a}$.
- `ComplexUnitSphere`, `complexAntipodalSetoid`, `RealProjectiveOdd`: unit spheres $S(\mathbb{C}^m)$, antipodal quotient $\mathbb{RP}^{2m-1}$ with compact Hausdorff topology, `RealProjectiveOdd.involution`, and free `Multiplicative (ZMod 2)` action (`RealProjectiveOdd.isFreeAction_zmod2`, `RealProjectiveOdd.isFixedPointFreeAction_zmod2`).
- `QuatUnitSphere`, `quatU1Setoid`, `ComplexProjectiveQuat`: quaternionic unit spheres $S(\mathbb{H}^k)$, right-$U(1)$ quotient $\mathbb{CP}^{2k-1}$ with compact Hausdorff topology, `ComplexProjectiveQuat.involution`, and free `Multiplicative (ZMod 2)` action (`ComplexProjectiveQuat.isFreeAction_zmod2`, `ComplexProjectiveQuat.isFixedPointFreeAction_zmod2`).

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Lee 2011](https://doi.org/10.1007/978-1-4419-7940-7), *Introduction to Topological Manifolds*; [Hopf 1964](https://doi.org/10.1007/978-3-662-25046-4_7), *Über die Abbildungen von Sphären auf Sphären niedrigerer Dimension*; [Stolz 1989](https://doi.org/10.1007/bf02564700), *The level of real projective spaces*; [Dai & Lam 1984](https://doi.org/10.1007/bf02566358), *Levels in algebra and topology*


### Phragmén–Brouwer Unicoherence and Ray-Intersecting Boundary Components

`PaperLib.Topology.BorsukUlam.RayBoundaryComponent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/RayBoundaryComponent.lean) · 5 public theorems · 1 definitions · 861 lines

This module proves Phragmén–Brouwer unicoherence for unit spheres in real normed spaces of rank strictly greater than `2` (`PaperLib.AntipodalSphere.isConnected_inter_of_isClosed_union_eq_sphere`), transfers unicoherence via inverse stereographic projection to the one-point compactification `OnePoint E` of any finite-dimensional real normed space of dimension at least `2` (`PaperLib.AntipodalSphere.isConnected_inter_of_isClosed_union_eq_onePoint`), and deduces that every bounded, connected, open neighborhood `U` of `0` in such a space has a connected component of `frontier U` intersecting every closed non-negative ray `{t • v | t ≥ 0}` (`v ≠ 0`) (`PaperLib.AntipodalSphere.exists_connectedComponent_frontier_ray_inter`), together with its specialization to `EuclideanSpace ℝ (Fin N)` (`PaperLib.AntipodalSphere.exists_connectedComponent_frontier_ray_inter_euclidean`) and a one-dimensional sharpness counterexample on `ℝ` (`PaperLib.AntipodalSphere.not_exists_connectedComponent_frontier_ray_inter_real`).

**Main results**

- `PaperLib.AntipodalSphere.isConnected_inter_of_isClosed_union_eq_sphere`: Phragmén–Brouwer unicoherence for `Metric.sphere (0 : E) 1` when `2 < Module.rank ℝ E`.
- `PaperLib.AntipodalSphere.isConnected_inter_of_isClosed_union_eq_onePoint`: Phragmén–Brouwer unicoherence for `OnePoint E` when `FiniteDimensional ℝ E` and `2 ≤ Module.finrank ℝ E`.
- `PaperLib.AntipodalSphere.exists_connectedComponent_frontier_ray_inter`: existence of a connected component of `frontier U` meeting every non-negative ray from `0` for any bounded, connected, open `U : Set E` with `0 ∈ U` and `2 ≤ Module.finrank ℝ E`.
- `PaperLib.AntipodalSphere.exists_connectedComponent_frontier_ray_inter_euclidean`: specialization to `EuclideanSpace ℝ (Fin N)` for `2 ≤ N`.
- `PaperLib.AntipodalSphere.not_exists_connectedComponent_frontier_ray_inter_real`: counterexample on `ℝ` (`U = Set.Ioo (-1 : ℝ) 1`) showing sharpness of `2 ≤ Module.finrank ℝ E`.

**Sources**: [Whyburn 1942](https://doi.org/10.1090/coll/028), *Analytic Topology*; Munkres 2000, *Topology*; Engelking 1989, *General Topology*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


### The $\mathbb{Z}/2\mathbb{Z}$ Sign Character and Real Sign Indicator

`PaperLib.Topology.BorsukUlam.SignCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/SignCharacter.lean) · 29 public theorems · 3 definitions · 269 lines

This module develops the integer and real multiplicative sign characters on `Multiplicative (ZMod 2)` (`SignCharacter.zmod2SignInt`, `zmod2Sign`) together with the real sign indicator map $\mathbb{R} \to \mathbb{Z}/2\mathbb{Z}$ (`realSignToZMod2`). We establish nontriviality and two-element classification of `Multiplicative (ZMod 2)`, multiplicativity, involution, norm recovery, injectivity, continuity away from $0$, and $\mathbb{Z}/2\mathbb{Z}$-equivariance.

**Main declarations**

- `nontrivial_zmod2` and `eq_ofAdd_one_of_ne_one`: nontriviality and generator characterization of non-identity elements in `Multiplicative (ZMod 2)`.
- `SignCharacter.zmod2SignInt` and `zmod2Sign`: integer and real sign characters on `Multiplicative (ZMod 2)` sending `1` to `1` and the generator to `-1`.
- `realSignToZMod2`: real sign indicator `ℝ → Multiplicative (ZMod 2)` sending nonnegative reals to `1` and negative reals to `Multiplicative.ofAdd 1`.
- `SignCharacter.zmod2SignInt_mul`, `zmod2Sign_mul`, `SignCharacter.zmod2Sign_realSignToZMod2`, `realSignToZMod2_zmod2Sign`, `SignCharacter.continuousAt_realSignToZMod2`, and `realSignToZMod2_zmod2Sign_mul`: multiplicativity, absolute-value recovery, left-inverse retraction, continuity away from zero, and $\mathbb{Z}/2\mathbb{Z}$-equivariance.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; Munkres 2000, *Topology*


### Simplex Quotient Presentations of Iterated Topological Joins

`PaperLib.Topology.BorsukUlam.SimplexJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/SimplexJoin.lean) · 31 public theorems · 19 definitions · 1,273 lines

For a discrete topological space `A`, the `(n + 1)`-fold iterated topological join `TopJoin.iteratedJoin n A` admits a canonical surjective quotient presentation from the locally compact Hausdorff product `Convexity.StdSimplex ℝ (Fin (n + 1)) × (Fin (n + 1) → A)`. This module constructs that simplex quotient presentation, its barycentric coordinate weight functions and disjoint open stars, Hausdorffness of `TopJoin.iteratedJoin n A`, compact-range factorization into finite subsets of `A`, and join concatenation homeomorphisms `E_m A * E_n A ≃ₜ_G E_{m+n+1} A` for finite `A` together with compact-parameterized join continuity for arbitrary discrete `A`. All results are proved under standard Lean axioms.

**Main declarations**

- `TopJoin.simplexConeMap`, `TopJoin.simplexQuot`, `TopJoin.iteratedWeight`, `TopJoin.openStar`, `TopJoin.joinSeg`: simplex cone quotient, iterated-join simplex quotient map, barycentric coordinate weights, open stars, and segment join concatenation.
- `TopJoin.isQuotientMap_simplexQuot`, `TopJoin.simplexQuot_eq_iff`, `TopJoin.isOpen_openStar`, `TopJoin.disjoint_openStar`, `TopJoin.iUnion_openStar`, `TopJoin.exists_finset_of_continuous_iteratedJoin`, `TopJoin.continuous_joinIterated_seg_of_compact`, `TopJoin.joinIteratedEquivariantHomeomorph`: quotient property, fiber characterization, open-star covering, compact-range finiteness, and join concatenation.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Dold 1983](https://doi.org/10.1090/conm/019/711043), *Simple proofs of some Borsuk-Ulam results*


### Simplicial Dold's Theorem

`PaperLib.Topology.BorsukUlam.SimplicialDold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/SimplicialDold.lean) · 10 public theorems · 3 definitions · 662 lines

This module proves the **simplicial Dold theorem**: for any nontrivial finite group `G`, any `d`-connected topological `G`-space `X` (`TopologicalSpace.IsConnBelow (d + 1) X`, equivalently `TopologicalSpace.IsNConnected d X`) with continuous `G`-translations, and any abstract simplicial complex `K` of dimension at most `d` equipped with a simplicial `G`-action acting freely on `|K|`, there is no continuous `G`-equivariant map `X → |K|`.

**Main declarations**

- `AbstractSimplicialComplex.IsSimplicialAction.isFreeAction_realization_of_trivial_stabilizer`: freeness on `|K|` from trivial simplex stabilizers.
- `AbstractSimplicialComplex.isEmpty_equivariantMap_realization`: simplicial Dold theorem for `IsConnBelow (d + 1) X` and `IsFreeAction G K.Realization`.
- `AbstractSimplicialComplex.isEmpty_equivariantMap_realization_of_isFreeSimplicialAction`: specialization for `[K.IsFreeSimplicialAction G]`.
- `AbstractSimplicialComplex.isEmpty_equivariantMap_realization_of_isNConnected`: formulation with `TopologicalSpace.IsNConnected d X`.
- `AbstractSimplicialComplex.lt_dimension_of_equivariantMap_realization`: dimension lower bound `(d : WithBot ℕ∞) < K.dimension` from an equivariant map `X → |K|`.
- Witness infrastructure and sharpness witnesses (`zmod2JoinMulAction`, `zmod2Join_isSimplicialAction`, `bot_isSimplicialAction`, `isEmpty_equivariantMap_indexedJoin_fin2_bot`, `nonempty_equivariantMap_indexedJoin_fin2_self`, `nonempty_equivariantMap_indexedJoin_fin1_bot`).

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Dold 1983](https://doi.org/10.1090/conm/019/711043), *Simple proofs of some Borsuk-Ulam results*; [Fadell & Husseini 1988](https://doi.org/10.1017/s0143385700009342), *An ideal-valued cohomological index theory with applications to Borsuk–Ulam and Bourgin–Yang theorems*


### Combinatorial Smith Chain Obstruction on Barycentric Level Posets

`PaperLib.Topology.BorsukUlam.SmithChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/SmithChain.lean) · 1 public theorems · 15 definitions · 597 lines

For a prime `p` and integers `m < n`, let `C_p := Multiplicative (ZMod p)` act freely on `LevelPoset p n := C_p × Fin (n + 1)` and on its `r`-fold barycentric chain poset `IteratedLevelPoset p n r`. Comparing the minimal `2`-periodic `C_p`-resolution of `ZMod p` against an inductive strictly alternating chain projection on `ComparableChain (LevelPoset p m)`, this module proves `SmithChain.false_of_equivariant_comparable_map`: no `C_p`-equivariant map `IteratedLevelPoset p n r → LevelPoset p m` can send every comparable pair to a comparable pair. All results are proved under standard Lean axioms.

**Main declarations**

- `SmithChain.false_of_equivariant_comparable_map`: combinatorial Smith-chain no-map theorem between `IteratedLevelPoset p n r` and `LevelPoset p m` for `m < n`.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Dold 1983](https://doi.org/10.1090/conm/019/711043), *Simple proofs of some Borsuk-Ulam results*; [Fadell & Husseini 1988](https://doi.org/10.1017/s0143385700009342), *An ideal-valued cohomological index theory with applications to Borsuk–Ulam and Bourgin–Yang theorems*


### Symmetric-Difference Continuous Set Functions and Lebesgue-Smooth Utilities

`PaperLib.Topology.BorsukUlam.SmoothUtility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/SmoothUtility.lean) · 37 public theorems · 2 definitions · 545 lines

This module develops set functions $u : \mathcal{P}(\alpha) \to \mathbb{R}$ that are uniformly continuous with respect to the Fréchet–Nikodym symmetric-difference pseudometric $d_\mu(A, B) = \mu_{\mathbb{R}}(A \triangle B)$ on measurable subsets of a set $S \subseteq \alpha$ (`PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn`), together with their specialization to Lebesgue-smooth utility functions on $[0, 1]$ (`PaperLib.Topology.BorsukUlam.IsSmoothUtility`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn`: $\varepsilon$-$\delta$ uniform continuity of a real-valued set function with respect to $\mu_{\mathbb{R}}(A \triangle B)$ on measurable subsets of $S \subseteq \alpha$.
- `PaperLib.Topology.BorsukUlam.IsSmoothUtility`: specialization of `IsSymmDiffUniformContinuousOn` to Lebesgue measure on $[0, 1]$.

**Main results**

- `PaperLib.Topology.BorsukUlam.isSymmDiffUniformContinuousOn_iff`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.mono_set`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.eq_of_measureReal_symmDiff_eq_zero`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.eq_of_measure_symmDiff_eq_zero`: characterization, subset restriction, and null-difference invariance.
- `PaperLib.Topology.BorsukUlam.isSymmDiffUniformContinuousOn_const`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.neg`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.add`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.sub`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.const_smul`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.abs`: real vector space and lattice closure.
- `PaperLib.Topology.BorsukUlam.abs_measureReal_sub_le_symmDiff`, `PaperLib.Topology.BorsukUlam.abs_measureReal_sub_le_symmDiff_of_subset`, `PaperLib.Topology.BorsukUlam.isSymmDiffUniformContinuousOn_measureReal`, `PaperLib.Topology.BorsukUlam.isSymmDiffUniformContinuousOn_measureReal_inter`, `PaperLib.Topology.BorsukUlam.not_isSymmDiffUniformContinuousOn_indicator`: Lipschitz control of real-valued measures by symmetric differences, smoothness of restricted finite measures, and non-smoothness of point-evaluation indicators at null singletons.
- `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.uniformContinuousOn_comp`: pullback of uniform continuity along Lipschitz set-valued maps from a pseudometric space.
- `PaperLib.Topology.BorsukUlam.symmDiff_Icc_subset_union_Icc_min_max`, `PaperLib.Topology.BorsukUlam.symmDiff_Ioc_subset_union_Icc_min_max`, `PaperLib.Topology.BorsukUlam.volume_union_Icc_min_max_ne_top`, `PaperLib.Topology.BorsukUlam.volume_real_symmDiff_Icc_le`, `PaperLib.Topology.BorsukUlam.volume_real_symmDiff_Ioc_le`: four-endpoint symmetric-difference bounds for closed and left-open, right-closed intervals.
- `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.uniformContinuousOn_Icc_left`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.uniformContinuousOn_Ioc_right`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.continuousOn_Icc_left`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.continuousOn_Ioc_right`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.Icc_self_eq_empty`, `PaperLib.Topology.BorsukUlam.IsSymmDiffUniformContinuousOn.Ioc_eq_Icc`: endpoint uniform continuity and null-boundary equalities on arbitrary closed intervals $[a, b]$, together with their `[0, 1]` specializations on `IsSmoothUtility`.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Alon 1987](https://doi.org/10.1016/0001-8708(87)90055-7), *Splitting necklaces*; [Hobby & Rice 1965](https://doi.org/10.2307/2033900), *A Moment Problem in L1 Approximation*


### Antipodal Sphere Poles, Equatorial Inclusions, and the Northern-Cap Contraction

`PaperLib.Topology.BorsukUlam.SphereCap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/SphereCap.lean) · 85 public theorems · 17 definitions · 743 lines

Flags: 1 formalization caveat

This module develops the geometry of $\mathbb{Z}/2\mathbb{Z}$-equivariant equatorial and polar inclusions on unit Euclidean spheres $S^{n-1} = \mathrm{AntipodalSphere}\ n$, distinguished north and south poles, coordinate-extension inclusions, the normalized tail projection, the northern-cap radial-projection homotopy contracting the equatorial inclusion $S^{n-1} \hookrightarrow S^n$ to the north pole upon restricting to the trivial subgroup, the $\mathbb{Z}/2\mathbb{Z}$-equivariant homeomorphism $\mathbb{Z}/2\mathbb{Z} \cong_{\mathbb{Z}/2\mathbb{Z}} S^0$, and the trivial-subgroup nullhomotopy of iterated equatorial inclusions.

**Main declarations**

- `AntipodalSphere.sphereInlFun`, `AntipodalSphere.sphereInrFun`, `AntipodalSphere.northPole`, `AntipodalSphere.southPole`, `AntipodalSphere.instNontrivialSucc`, `AntipodalSphere.castLeInl`, and `AntipodalSphere.castSuccInl`: equatorial and polar inclusions, distinguished poles, nontriviality, and coordinate-extension inclusions on unit spheres.
- `AntipodalSphere.normalizedTail`, `AntipodalSphere.sphereUnjoinParam`, `AntipodalSphere.sphereCapPath`, and `AntipodalSphere.sphereCapHomotopy`: normalized tail projection, piecewise-linear unjoin parameter, and northern-cap contraction homotopy.
- `AntipodalSphere.sphereInl`, `sphereInr`, `sphereToZMod2`, and `zmod2EquivariantHomeomorphSphereOne`: bundled $\mathbb{Z}/2\mathbb{Z}$-equivariant inclusions and the equivariant homeomorphism $\mathbb{Z}/2\mathbb{Z} \cong_{\mathbb{Z}/2\mathbb{Z}} S^0$.
- `AntipodalSphere.castLe`, `AntipodalSphere.sphereInlIterated`, `AntipodalSphere.sphereInl_restrictSubgroup_bot_homotopic_const`, `AntipodalSphere.sphereInlIterated_restrictSubgroup_bot_homotopic_const`, and `AntipodalSphere.isConstantClass_restrictSubgroup_bot_postcomp_sphereInlIterated`: bundled coordinate-extension and iterated equatorial inclusions and their trivial-subgroup nullhomotopy.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


### Cubical-to-Sphere Projections, Ky Fan Sphere Labels, and Alternating Chains

`PaperLib.Topology.BorsukUlam.SphereLabeling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/SphereLabeling.lean) · 58 public theorems · 10 definitions · 706 lines

This module develops the continuous, combinatorial, and $\mathbb{Z}/2\mathbb{Z}$-chain ingredients underlying the general-dimension Borsuk–Ulam theorem:

1. Clamping retractions (`AntipodalSphere.clampOne`), cubical boundary vanishing factors (`AntipodalSphere.cubeBoundaryFactor`), and recursive cubical-to-sphere maps $\mathbb{R}^k \to S^k$ (`AntipodalSphere.cubeToSphereVec`, `AntipodalSphere.cubeToSphere`) intertwining antipodal negation on $\partial([-1, 1]^k)$.
2. Discrete Ky Fan–Tucker coordinate-sign labels $(c, s) \in \mathrm{Fin}\ n \times \mathrm{Bool}$ on $S^{n-1}$ (`AntipodalSphere.sphereLabelCoord`, `AntipodalSphere.sphereLabelSign`, `AntipodalSphere.sphereLabel`), antipodal sign negation, and Euclidean metric separation of complementary labels at distance $< 1 / n$.
3. $\mathbb{Z}/2\mathbb{Z}$-valued alternating-chain detectors (`AntipodalSphere.isBoolAlt`, `AntipodalSphere.boolAltZMod2`, `AntipodalSphere.labelAltZMod2`), permutation invariance, pigeonhole vanishing, and the Ky Fan–Tucker simplicial facet identity (`AntipodalSphere.labelAltZMod2_add_not`).

**Main declarations**

- `AntipodalSphere.clampOne`, `AntipodalSphere.cubeBoundaryFactor`, `AntipodalSphere.cubeToSphereVec`, and `AntipodalSphere.cubeToSphere`: clamping retraction, cubical boundary vanishing factor, and recursive continuous maps $\mathbb{R}^k \to S^k$.
- `AntipodalSphere.sphereLabelCoord`, `AntipodalSphere.sphereLabelSign`, `AntipodalSphere.sphereLabel`, and `AntipodalSphere.sphereLabelSign_eq_of_norm_sub_lt`: discrete Ky Fan–Tucker label on $S^{n-1}$ and Euclidean metric separation of complementary labels.
- `AntipodalSphere.isBoolAlt`, `AntipodalSphere.boolAltZMod2`, `AntipodalSphere.labelAltZMod2`, and `AntipodalSphere.labelAltZMod2_add_not`: $\mathbb{Z}/2\mathbb{Z}$ alternating-chain detector and its simplicial facet identity.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Fan 1952](https://doi.org/10.2307/1969651), *A Generalization of Tucker's Combinatorial Lemma with Topological Applications*; [Kuhn 1960](https://doi.org/10.1147/rd.45.0518), *Some Combinatorial Lemmas in Topology*


### Equivariant Sphere-Join Homeomorphisms and Dai–Lam–Milgram Stable Levels

`PaperLib.Topology.BorsukUlam.StableLevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/StableLevel.lean) · 36 public theorems · 7 definitions · 775 lines

This module bridges Dai–Lam–Milgram iterated joins and stable equivariant levels (`TopJoin`, `TopJoin.iteratedJoin`, `TopJoin.iteratedJoinWith`, `levelA`, `slevelA`) with classical antipodal Euclidean spheres (`AntipodalSphere`), Dai–Lam classical sphere levels (`classicalLevel`), and quaternionic-involutive complex projective spaces (`ComplexProjectiveQuat`).

**Main declarations**

- `TopJoin.instCompactSpace`, `TopJoin.instCompactSpaceIteratedJoinWith`: compactness of topological joins and iterated right-joins of compact spaces.
- `topJoinZMod2EquivariantHomeomorphSphere`, `iteratedJoinZMod2EquivariantHomeomorphSphere`, `sphereEquivariantHomeomorphIteratedJoinZMod2`, `sphereToIteratedJoin`, `iteratedJoinWithZMod2SphereHomeomorph`: explicit $\mathbb{Z}/2\mathbb{Z}$-equivariant homeomorphisms $S^{n-1} * \mathbb{Z}/2\mathbb{Z} \cong_{\mathbb{Z}/2\mathbb{Z}} S^n$, $*^k(\mathbb{Z}/2\mathbb{Z}) \cong_{\mathbb{Z}/2\mathbb{Z}} S^k$, and $S^{m-1} *_q \mathbb{Z}/2\mathbb{Z} \cong_{\mathbb{Z}/2\mathbb{Z}} S^{m+q-1}$.
- `restrictionHitsConstant_iteratedJoin_zmod2_iff_sphere_right`, `isEmpty_equivariantHomotopyClasses_iteratedJoin_zmod2_succ`, `slevelA_zmod2_eq_levelA_of_gJoinDestabilizes`, `levelA_zmod2_eq_classicalLevel`: subgroup constant-hit transfer between $*^k(\mathbb{Z}/2\mathbb{Z})$ and $S^k$, Borsuk–Ulam non-existence between $*^{q+1}(\mathbb{Z}/2\mathbb{Z})$ and $*^q(\mathbb{Z}/2\mathbb{Z})$, join-destabilization equality $\mathrm{slevel}_{\mathbb{Z}/2} = \mathrm{level}_{\mathbb{Z}/2}$, and agreement of $\mathrm{level}_{\mathbb{Z}/2}(X)$ with `classicalLevel X` on nonempty $\mathbb{Z}/2\mathbb{Z}$-spaces.
- `levelA_zmod2_antipodalSphere`, `slevelA_zmod2_antipodalSphere`, `levelA_zmod2_complexProjectiveQuat_one`, `slevelA_zmod2_complexProjectiveQuat_one`: exact evaluations $\mathrm{slevel}_{\mathbb{Z}/2}(S^m) = \mathrm{level}_{\mathbb{Z}/2}(S^m) = m + 1$ in all dimensions and $\mathrm{slevel}_{\mathbb{Z}/2}(\mathbb{CP}^1) = \mathrm{level}_{\mathbb{Z}/2}(\mathbb{CP}^1) = 3$.

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Dai & Lam 1984](https://doi.org/10.1007/bf02566358), *Levels in algebra and topology*; [Dai, Lam & Peng 1980](https://doi.org/10.1090/s0273-0979-1980-14826-0), *Levels in algebra and topology*; [Stolz 1989](https://doi.org/10.1007/bf02564700), *The level of real projective spaces*


### Stolz, Furuta–Kametani, and John Jones Arithmetic Level Formulas

`PaperLib.Topology.BorsukUlam.StolzFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/StolzFormula.lean) · 114 public theorems · 7 definitions · 714 lines

This module develops the arithmetic formulas and residue-offset comparisons for Stolz's $\mathbb{Z}/2\mathbb{Z}$-level of $\mathbb{RP}^{2m-1}$ (`PaperLib.Topology.BorsukUlam.unsplitStolzFormula`, `PaperLib.Topology.BorsukUlam.stolzLevelFormula`, `PaperLib.Topology.BorsukUlam.stolzOffsetFour`), the Furuta–Kametani $10/8$-theorem lower bound (`PaperLib.Topology.BorsukUlam.furutaKametaniOffset`, `PaperLib.Topology.BorsukUlam.furutaKametaniFormula`), and John Jones's conjecture for the $\mathbb{Z}/2\mathbb{Z}$-level of $\mathbb{CP}^{2k-1}$ (`PaperLib.Topology.BorsukUlam.johnJonesOffset`, `PaperLib.Topology.BorsukUlam.johnJonesFormula`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Topology.BorsukUlam.unsplitStolzFormula`, `PaperLib.Topology.BorsukUlam.stolzLevelFormula`, `PaperLib.Topology.BorsukUlam.stolzOffsetFour`: the $8$-periodic unsplit Stolz formula, the Stolz level formula incorporating the $m = 1$ value, and the $4$-periodic Stolz offset governing even indices $m = 2k$.
- `PaperLib.Topology.BorsukUlam.furutaKametaniOffset`, `PaperLib.Topology.BorsukUlam.furutaKametaniFormula`: the $4$-periodic Furuta–Kametani residue offset and arithmetic level formula $2k + \delta_{\mathrm{FK}}(k)$.
- `PaperLib.Topology.BorsukUlam.johnJonesOffset`, `PaperLib.Topology.BorsukUlam.johnJonesFormula`: the John Jones residue offset and arithmetic level formula $2k + \delta_{\mathrm{JJ}}(k)$.

**Main results**

- `PaperLib.Topology.BorsukUlam.stolzLevelFormula_two_mul`, `PaperLib.Topology.BorsukUlam.stolzLevelFormula_two_mul_le_three_mul`: reduction of the Stolz formula at even indices $2k$ to $2k + \delta_{\mathrm{Stolz}}(k)$ and upper bound $3k$.
- `PaperLib.Topology.BorsukUlam.stolzLevelFormula_two_mul_le_furutaKametaniFormula`, `PaperLib.Topology.BorsukUlam.furutaKametaniFormula_eq_stolzLevelFormula_of_mod_four_ne_zero`: exact residue-class comparison between the Furuta–Kametani and Stolz formulas (including the $+2$ shift at $k \equiv 0 \pmod 4$).
- `PaperLib.Topology.BorsukUlam.furutaKametaniFormula_le_johnJonesFormula`, `PaperLib.Topology.BorsukUlam.furutaKametaniFormula_eq_johnJonesFormula_iff`, `PaperLib.Topology.BorsukUlam.furutaKametaniFormula_lt_johnJonesFormula_iff`, `PaperLib.Topology.BorsukUlam.johnJonesFormula_eq_three_mul_iff`, `PaperLib.Topology.BorsukUlam.furutaKametaniFormula_lt_three_mul_of_four_le`: hierarchy and exact equality/strict-inequality characterizations comparing the Stolz, Furuta–Kametani, and John Jones formulas against $3k$.

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Stolz 1989](https://doi.org/10.1007/bf02564700), *The level of real projective spaces*; [Furuta & Kametani 2005](https://doi.org/10.48550/arxiv.math/0502511), *Equivariant maps between sphere bundles over tori and KO-degree*; [Dai & Lam 1984](https://doi.org/10.1007/bf02566358), *Levels in algebra and topology*


### Topological Joins, Dai–Lam–Milgram Links, and Stable Equivariant Levels

`PaperLib.Topology.BorsukUlam.TopologicalJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/TopologicalJoin.lean) · 73 public theorems · 31 definitions · 1,058 lines

Flags: 1 formalization caveat

Double-mapping-cylinder topological join `TopJoin X Y` with diagonal `G`-action and universal property, iterated joins `TopJoin.iteratedJoinWith` and `TopJoin.iteratedJoin`, Dai–Lam–Milgram equivariant invariants `links`, `link`, `slink`, `levelA`, `slevelA` in `EReal`, join destabilization `GJoinDestabilizes`, and topological-group join-pushout extensions across $X * (G / H)$ and $X * G$.

**Main declarations**

- `TopJoin`, `TopJoin.inl`, `TopJoin.inr`, `TopJoin.seg`, `TopJoin.desc`, `TopJoin.equivariantDesc`, `TopJoin.equivariantMap`, `TopJoin.equivariantHomotopy`, `TopJoin.equivariantHomeomorph`, `TopJoin.commEquivariantHomeomorph`, `IsFreeAction.topJoin`.
- `TopJoin.iteratedJoinWith`, `TopJoin.iteratedJoin`, `TopJoin.isFreeAction_iteratedJoin`, `TopJoin.iteratedInl`, `TopJoin.iteratedInlStep`, `TopJoin.iteratedJoinWithMap`, `TopJoin.iteratedJoinWithAddEquiv`, `TopJoin.nonempty_equivariantHomotopyClasses_iteratedJoinWith_add_right`, `TopJoin.nonempty_equivariantHomotopyClasses_iteratedJoinWith_add_left`.
- `links`, `link`, `slink`, `levelA`, `slevelA`, `ereal_add_one_le_add_one_iff`, `link_of_isEmpty`, `link_le_natCast_iff`, `link_le_neg_natCast_iff`, `slink_le_link`, `slevelA_le_levelA`, `levelA_le_succ_natCast_iff`, `slevelA_le_succ_natCast_iff`, `link_le_of_equivariantMap_left`, `levelA_le_of_equivariantMap`, `slevelA_le_of_equivariantMap`.
- `GJoinDestabilizes`, `GJoinDestabilizes.of_step`, `slevelA_eq_levelA_of_gJoinDestabilizes`, `isEmpty_iteratedJoinWith_succ_of_nonempty`, `nonempty_equivariantMap_topJoin_quotient_of_restrictionHitsConstant`, `nonempty_equivariantMap_topJoin_self_of_restrictionHitsConstant_bot`, `nonempty_topJoin_self_of_restrictionHitsConstant_bot`, `isEmpty_equivariantMap_topJoin_zmod2_self`, `levelA_zmod2_self`, `levelA_topJoin_zmod2_self`, `gJoinDestabilizes_zmod2_self`, `not_gJoinDestabilizes_units_int`.

**Sources**: [tom Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Dai & Lam 1984](https://doi.org/10.1007/bf02566358), *Levels in algebra and topology*; [Dai, Lam & Peng 1980](https://doi.org/10.1090/s0273-0979-1980-14826-0), *Levels in algebra and topology*


### Borsuk's Antipodal Zero Theorem, Tucker's Cubical Lemma, and the Three-Shell Homotopy

`PaperLib.Topology.BorsukUlam.TuckerCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/TuckerCube.lean) · 83 public theorems · 21 definitions · 884 lines

Flags: 1 formalization caveat

From the general-dimension Borsuk–Ulam theorem (`no_antipodal_map_sphere_succ`), this module establishes Borsuk's antipodal zero theorem on the unit hypercube $Q_d = [-1, 1]^d$, deduces Tucker's combinatorial lemma on the cubical integer grid $[-M, M]^d \cap \mathbb{Z}^d$ via continuous $\ell^\infty$ tent interpolation, and develops the three-shell continuous antipodal homotopy used in Brouwer's Invariance of Domain Theorem.

**Main declarations**

- `clampInt`, `intInfNorm`, `negSignedLabel`: symmetric integer clamping to $[-M, M]$, the integer $\ell^\infty$ norm on $\mathbb{Z}^d$, and sign-flipping on signed coordinate labels (over the closed unit hypercube `unitCube` from `PaperLib.Topology.FixedPoint.AcuteAngleZero`).
- `symmUnitCubeBoundary`, `exists_pos_le_norm_on_symmUnitCubeBoundary`, `sphereToUnitCube`, `unitCubeHemisphereMap`, `exists_zero_of_continuousOn_antipodal_unitCube`: unit-hypercube boundary geometry and Borsuk's antipodal zero theorem on $[-1, 1]^d$.
- `cubeGridPt`, `gridCubeFinset`, `gridTentWeight`, `gridTentMap`, `exists_complementary_of_antipodal`: cubical grid embedding, continuous tent interpolation, and Tucker's combinatorial principle on $[-M, M]^d \cap \mathbb{Z}^d$.
- `shellCoeffPos`, `shellCoeffNeg`, `shellCoeffY`, `shellArgPos`, `shellArgNeg`, `shellHomotopy`, `continuousOn_shellHomotopy`, `shellHomotopy_neg_of_mem_symmUnitCubeBoundary`, `shellHomotopy_ne_zero`: the three-shell continuous antipodal homotopy on $[-1, 1]^d$.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Fan 1952](https://doi.org/10.2307/1969651), *A Generalization of Tucker's Combinatorial Lemma with Topological Applications*; [Freund & Todd 1981](https://doi.org/10.1016/0097-3165(81)90027-3), *A constructive proof of Tucker's combinatorial lemma*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*


### Low-Dimensional Borsuk–Ulam via Discrete Winding Degree

`PaperLib.Topology.BorsukUlam.WindingDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/BorsukUlam/WindingDegree.lean) · 49 public theorems · 6 definitions · 590 lines

Flags: 1 formalization caveat

This module develops discrete principal-argument winding-number obstructions via `Complex.arg` along uniform partitions of $[0, 2\pi]$, proves the low-dimensional Borsuk–Ulam non-existence theorems in dimensions $0$, $1$, and $2$ without singular homology or covering-space machinery, and introduces the `AntipodalSphere.BorsukUlamFor` non-existence predicate together with its low-dimensional instances and the complementary existence theorem for $m \le n$.

**Main declarations**

- `no_antipodal_map_sphere_one_to_zero`, `sphereOneUpperSemicircle`, and `no_antipodal_map_sphere_two_to_one`: zero- and one-dimensional Borsuk–Ulam theorems.
- `windingStep`, `windingAngleSum`, `exp_windingAngleSum_mul_I`, `no_continuous_family_const_to_halfPeriod_neg`, and `no_continuous_family_const_to_quarterPeriod_neg`: discrete `Complex.arg` winding-number theory and half-period / quarter-period antipodal loop obstructions.
- `sphereOneToComplex`, `upperHemisphereLoop`, and `no_antipodal_map_sphere_three_to_two`: two-dimensional Borsuk–Ulam theorem ($S^2 \not\to_{\mathbb{Z}/2\mathbb{Z}} S^1$).
- `AntipodalSphere.BorsukUlamFor`, `AntipodalSphere.borsukUlamFor_zero`, `AntipodalSphere.borsukUlamFor_one`, `AntipodalSphere.borsukUlamFor_two`, and `nonempty_equivariantMap_sphere_of_le`: the `AntipodalSphere.BorsukUlamFor` predicate, its low-dimensional instances, and non-emptiness of equivariant sphere maps when $m \le n$.

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; Munkres 2000, *Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Borsuk 1933](https://doi.org/10.4064/fm-20-1-177-190), *Drei Sätze über die n-dimensionale euklidische Sphäre*


