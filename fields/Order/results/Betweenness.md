# Betweenness

Area `PaperLib.Order.Betweenness` of DeepMind's PaperLib: 10 modules, 803 public theorems, 170 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HuntingtonConvexity/BetweennessMedianBridge` | 79 | Ternary Order Betweenness, Huntington–Kline Representation, and Sholander's Median Bridge |
| `MedianAlgebra/Basic` | 130 | Median Algebras: Equational Theory, Morphisms, Convexity, and Helly's Theorem |
| `MedianAlgebra/Gate` | 57 | Median Algebras: Gates, Gate-Convexity, Interval Distributive Lattices, and Median Rank |
| `MedianAlgebra/Metric` | 43 | Median Metric Spaces, Bowditch Pseudometric, and Finite-Rank Local Open-Convexity |
| `MedianAlgebra/Roller` | 33 | Metric Completion, Interval Compactness, and Roller Compactification |
| `MedianAlgebra/Separation` | 77 | Median Algebras: Half-Spaces, Walls, Separation, Transversality, and Median Closures |
| `MedianAlgebra/Topological` | 99 | Topological Median Algebras, Local Open-Convexity, Cube Characterization, and Separation |
| `MedianAlgebraGateRoller/MedianGatedHalfspace` | 79 | Median Algebras: 4-Point Associativity, Helly-2, Dress--Scharlau Gate Equivalence, and |
| `MetricModularMedianGraph/MedianGraphConvexity` | 109 | Metric Betweenness, Median Graphs, Chepoi Convexity, and Isometric Hypercube Embeddings |
| `RollerDualityPocsetCube/PocsetRollerDuality` | 97 | Roller Duality, Pocsets, and Finite Median Graph Cube Embeddings |

### Ternary Order Betweenness, Huntington–Kline Representation, and Sholander's Median Bridge

`PaperLib.Order.Betweenness.HuntingtonConvexity.BetweennessMedianBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Betweenness/HuntingtonConvexity/BetweennessMedianBridge.lean) · 79 public theorems · 19 definitions · 1,394 lines

Axiomatic theory of non-strict ternary betweenness spaces, linear order representations, and Sholander's bridge linking distributive lattices, ternary median algebras, median metric spaces, and graph trees:

1. **Axiomatic ternary betweenness & convexity**: `BetweennessSpace` (omitting outer transitivity so distributive lattices and median algebras are instances), derived identities, segments (`betweenSegment`), and `IsBetweenConvex` closure under `∅`, `{x}`, `Set.univ`, `∩`, `⋂₀`, `⋂`.
2. **Huntington–Kline linear betweenness & Helly number `2`**: `IsHuntingtonLinear`, `betweennessOfLinearOrder`, `betweennessOfLinearOrder_satisfies_huntington`, `huntingtonLinearBetweenness_induces_totalOrder` (existence + uniqueness up to exact reversal), and Helly number `2` for `IsBetweenConvex` families.
3. **Sholander's bridge**: `betweennessOfMedianAlgebra`, `betweennessOfDistribLattice`, `medianAlgebra_to_latticeBetweenness` (coincidence with `DistribLattice.toMedianAlgebra` plus pointed `SemilatticeInf`/`OrderBot` and bounded `DistribLattice` reconstruction), `betweennessOfMetricSpace` under `IsMedianMetricSpace`, and `betweennessOfTree` (path/median equivalence and tree outer transitivity).
4. **Non-vacuity witnesses**: `ℤ`, `Fin 3`, `ℝ`, `Bool × Bool`, `pathGraph 3`, and `starGraph 0`.

**Main declarations**

- `PaperLib.Order.AntisymCompareBetween.BetweennessSpace`, `PaperLib.Order.AntisymCompareBetween.betweenSegment`, `PaperLib.Order.AntisymCompareBetween.IsBetweenConvex`
- `PaperLib.Order.AntisymCompareBetween.IsHuntingtonLinear`, `PaperLib.Order.AntisymCompareBetween.betweennessOfLinearOrder`, `PaperLib.Order.AntisymCompareBetween.betweennessOfLinearOrder_satisfies_huntington`, `PaperLib.Order.AntisymCompareBetween.huntingtonLinearBetweenness_induces_totalOrder`
- `PaperLib.Order.AntisymCompareBetween.betweennessOfMedianAlgebra`, `PaperLib.Order.AntisymCompareBetween.betweennessOfDistribLattice`, `PaperLib.Order.AntisymCompareBetween.medianAlgebra_to_latticeBetweenness`, `PaperLib.Order.AntisymCompareBetween.betweennessOfMetricSpace`, `PaperLib.Order.AntisymCompareBetween.betweennessOfTree`

**Literature-linked results**

- *theorem, exact match* — Huntington–Kline representation theorem: a ternary betweenness space satisfies totality and outer transitivity if and only if it arises from a linear order unique up to order reversal. (4 declarations; Huntington & Kline 1917)
- *theorem, exact match* — Sholander's equivalence between distributive-lattice, median-algebra, median-metric, and tree betweenness relations, together with Helly number 2 for betweenness-convex sets. (8 declarations; Sholander 1952; Sholander 1954; Bandelt & Hedlíková 1983)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Huntington & Kline 1917](https://doi.org/10.1090/s0002-9947-1917-1501071-5), *Sets of Independent Postulates for Betweenness*; [Sholander 1952](https://doi.org/10.1090/s0002-9939-1952-0048405-5), *Trees, Lattices, Order, and Betweenness*; [Sholander 1954](https://doi.org/10.1090/s0002-9939-1954-0064750-3), *Medians, Lattices, and Trees*; [Bandelt & Hedlíková 1983](https://doi.org/10.1016/0012-365x(83)90173-5), *Median algebras*


### Median Algebras: Equational Theory, Morphisms, Convexity, and Helly's Theorem

`PaperLib.Order.Betweenness.MedianAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Betweenness/MedianAlgebra/Basic.lean) · 130 public theorems · 20 definitions · 1,095 lines

Foundational theory of median algebras in the equational sense of Sholander and Bandelt--Hedlíková inside `namespace PaperLib`:

1. **Axioms and equational calculus**: `PaperLib.MedianAlgebra` (symmetry, majority `median_self_left`, five-variable distributivity `median_distrib`), derived majority/rotation/absorption laws, and `median_distrib_right` / `median_distrib_three`.
2. **Morphisms and equivalences**: `PaperLib.MedianHom` (`FunLike`) and `PaperLib.MedianEquiv` (`EquivLike`).
3. **Canonical instances and subalgebras**: `Bool`, `ZMod 2`, `PaperLib.boolMedianEquivZMod2`, `Pi`, `Prod`, the non-instance `PaperLib.DistribLattice.toMedianAlgebra`, and `PaperLib.IsMedianSubalgebra`.
4. **Intervals, convexity, and Helly's theorem**: `PaperLib.MedianAlgebra.interval`, `PaperLib.MedianAlgebra.IsConvex`, three-interval intersection uniqueness, and Helly's finite-intersection theorem (`sInter_finset_nonempty_of_pairwise_nonempty_inter` and `iInter_nonempty_of_pairwise_nonempty_inter`).
5. **Nontrivial positive and negative witnesses**: Subcube and diagonal witnesses on `Fin 2 → Bool` separating `IsMedianSubalgebra` from `IsConvex`, non-median XOR on `Bool`, and the singleton-empty boundary witness for Helly's theorem.

**Main declarations**

- `PaperLib.MedianAlgebra`, `PaperLib.MedianAlgebra.median`, `PaperLib.MedianAlgebra.ext`, `PaperLib.MedianAlgebra.median_self_right`, `PaperLib.MedianAlgebra.median_self_mid`, `PaperLib.MedianAlgebra.median_rotate`, `PaperLib.MedianAlgebra.median_comm_outer`, `PaperLib.MedianAlgebra.median_distrib_right`, `PaperLib.MedianAlgebra.median_distrib_three`
- `PaperLib.MedianHom`, `PaperLib.MedianEquiv`
- `PaperLib.Bool.instMedianAlgebra`, `PaperLib.ZMod.instMedianAlgebraTwo`, `PaperLib.boolMedianEquivZMod2`, `PaperLib.Pi.instMedianAlgebra`, `PaperLib.Pi.projMedianHom`, `PaperLib.Pi.medianHomPi`, `PaperLib.Prod.instMedianAlgebra`, `PaperLib.Prod.fstMedianHom`, `PaperLib.Prod.sndMedianHom`, `PaperLib.DistribLattice.toMedianAlgebra`
- `PaperLib.IsMedianSubalgebra`, `PaperLib.Subtype.instMedianAlgebra`, `PaperLib.IsMedianSubalgebra.subtypeHom`, `PaperLib.IsMedianSubalgebra.univ`, `PaperLib.IsMedianSubalgebra.inter`, `PaperLib.IsMedianSubalgebra.preimage`, `PaperLib.IsMedianSubalgebra.image`, `PaperLib.IsMedianSubalgebra.range`
- `PaperLib.MedianAlgebra.interval`, `PaperLib.MedianAlgebra.interval_subset_of_mem`, `PaperLib.MedianAlgebra.mem_interval_iff_inter_eq`, `PaperLib.MedianAlgebra.IsConvex`, `PaperLib.MedianAlgebra.isConvex_interval`, `PaperLib.MedianAlgebra.IsConvex.isMedianSubalgebra`, `PaperLib.MedianAlgebra.sInter_finset_nonempty_of_pairwise_nonempty_inter`, `PaperLib.MedianAlgebra.iInter_nonempty_of_pairwise_nonempty_inter`

**Literature-linked results**

- *theorem, exact match* — Equational median algebra axioms (symmetry, majority, five-variable distributivity), homomorphisms/isomorphisms, distributive-lattice median, subalgebras, intervals, and convexity. (7 declarations; Sholander 1954; Sholander 1954; Isbell 1980; Bandelt & Hedlíková 1983)
- *theorem, exact match* — Derived median equational calculus, three-interval intersection uniqueness, convexity of intervals, and agreement with order intervals [x, y] in distributive lattices. (13 declarations; Sholander 1954; Isbell 1980; Bandelt & Hedlíková 1983; van de Vel 1993)
- *theorem, exact match* — Helly's theorem (Helly number 2) for finite families of pairwise-intersecting convex subsets of a median algebra. (4 declarations; Bandelt & Hedlíková 1983; van de Vel 1993; Roller 2016)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Sholander 1954](https://doi.org/10.1090/s0002-9939-1954-0064750-3), *Medians, Lattices, and Trees*; [Sholander 1954](https://doi.org/10.1090/s0002-9939-1954-0064749-7), *Medians and Betweenness*; [Isbell 1980](https://doi.org/10.1090/s0002-9947-1980-0574784-8), *Median Algebra*; [Bandelt & Hedlíková 1983](https://doi.org/10.1016/0012-365x(83)90173-5), *Median algebras*; [Roller 2016](https://doi.org/10.48550/arxiv.1607.07747), *Poc Sets, Median Algebras and Group Actions*


### Median Algebras: Gates, Gate-Convexity, Interval Distributive Lattices, and Median Rank

`PaperLib.Order.Betweenness.MedianAlgebra.Gate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Betweenness/MedianAlgebra/Gate.lean) · 57 public theorems · 10 definitions · 764 lines

Foundational gate-projection and rank theory of median algebras inside `namespace PaperLib`, extending `PaperLib.Order.Betweenness.MedianAlgebra.Basic`:

1. **Product and Boolean equivalences**: `PaperLib.Bool.notMedianEquiv` and `PaperLib.Pi.medianEquiv`.
2. **Gates and gate-convexity**: `PaperLib.MedianAlgebra.IsGate`, `PaperLib.MedianAlgebra.IsGateConvex`, `PaperLib.MedianAlgebra.gateProj`, `PaperLib.MedianAlgebra.gateProj_median`, `PaperLib.MedianAlgebra.gateProjHom`, convex-image preservation under gate projections, intersection stability of gate-convexity, commutativity of gate projections onto intersecting gate-convex sets, and subset composition.
3. **Interval distributive lattices and finite median rank**: `PaperLib.MedianAlgebra.intervalDistribLattice`, `PaperLib.MedianAlgebra.intervalBoundedOrder`, agreement of `PaperLib.DistribLattice.toMedianAlgebra` with `PaperLib.Subtype.instMedianAlgebra`, and `PaperLib.MedianAlgebra.HasFiniteMedianRank` with its exact value on `Fin n → Bool` and its characterization via pairwise `⊓`-disjoint families in intervals.
4. **Nontrivial positive and negative witnesses**: Subcube gate-projection witnesses on `Fin 2 → Bool`, eventually-false sequences in `ℕ → Bool` separating convexity from gate-convexity, and exact median rank witnesses on `Fin 2 → Bool`.

**Main declarations**

- `PaperLib.Bool.notMedianEquiv`, `PaperLib.Pi.medianEquiv`
- `PaperLib.MedianAlgebra.IsGate`, `PaperLib.MedianAlgebra.IsGateConvex`, `PaperLib.MedianAlgebra.gateProj`, `PaperLib.MedianAlgebra.gateProj_median`, `PaperLib.MedianAlgebra.gateProjHom`, `PaperLib.MedianAlgebra.IsConvex.image_gateProj`, `PaperLib.MedianAlgebra.IsConvex.image_gateProj_eq_inter`, `PaperLib.MedianAlgebra.IsGateConvex.inter`, `PaperLib.MedianAlgebra.gateProj_inter_comm`, `PaperLib.MedianAlgebra.gateProj_subset_comp`
- `PaperLib.MedianAlgebra.intervalDistribLattice`, `PaperLib.MedianAlgebra.intervalBoundedOrder`, `PaperLib.MedianAlgebra.intervalDistribLattice_toMedianAlgebra_eq`, `PaperLib.MedianAlgebra.HasFiniteMedianRank`, `PaperLib.MedianAlgebra.hasFiniteMedianRank_fin_bool`, `PaperLib.MedianAlgebra.hasFiniteMedianRank_iff_no_disjoint_family`

**Literature-linked results**

- *theorem, exact match* — Gates, gate-convex sets, gate projection morphisms, bounded distributive lattice structure on intervals, and finite median rank. (7 declarations; van de Vel 1993; Roller 2016; Fioravanti 2020; Bandelt & Hedlíková 1983)
- *theorem, exact match* — Uniqueness and median-preservation of gate projections, convex image preservation, intersection stability of gate-convexity, and commutativity of gate projections onto intersecting gate-convex sets. (11 declarations; van de Vel 1993; Roller 2016; Fioravanti 2020)
- *theorem, exact match* — Compatibility of the interval distributive lattice with the subtype median, exact rank of Boolean cubes, and pairwise meet-disjoint characterization of finite median rank. (4 declarations; Sholander 1954; Bandelt & Hedlíková 1983; Bowditch 2013; Fioravanti 2020)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Roller 2016](https://doi.org/10.48550/arxiv.1607.07747), *Poc Sets, Median Algebras and Group Actions*; [Fioravanti 2020](https://doi.org/10.2140/agt.2020.20.1325), *Roller boundaries for median spaces and algebras*; [Bandelt & Hedlíková 1983](https://doi.org/10.1016/0012-365x(83)90173-5), *Median algebras*; [Sholander 1954](https://doi.org/10.1090/s0002-9939-1954-0064750-3), *Medians, Lattices, and Trees*; [Bowditch 2013](https://doi.org/10.2140/pjm.2013.261.53), *Coarse median spaces and groups*


### Median Metric Spaces, Bowditch Pseudometric, and Finite-Rank Local Open-Convexity

`PaperLib.Order.Betweenness.MedianAlgebra.Metric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Betweenness/MedianAlgebra/Metric.lean) · 43 public theorems · 6 definitions · 1,424 lines

Metric geometry of median algebras inside `namespace PaperLib`, extending `PaperLib.Order.Betweenness.MedianAlgebra.Topological`:

1. **Median metric spaces**: `PaperLib.MedianAlgebra.IsMedianMetricSpace` (interval additivity `dist x y = dist x (median x y z) + dist (median x y z) y`), full API (`isMedianMetricSpace_def`, `isMedianMetricSpace_iff`, `dist_eq_add_median_left`, `dist_eq_add_median_right`, `dist_eq_add_median_outer`, `mem_interval_iff_dist_eq`, `eq_median_of_isMetricMedian`, `PaperLib.Subtype.instIsMedianMetricSpace`), and canonical instances on `ℝ`, `unitInterval`, and `PiLp 1`.
2. **Wall weights and 1-Lipschitz median**: `PaperLib.MedianAlgebra.isSeparatingWalls_univ`, exact additive wall-weight decomposition on finite median metric spaces, `PaperLib.MedianAlgebra.dist_median_le_sum`, `PaperLib.MedianAlgebra.lipschitzWith_median_right`, `PaperLib.MedianAlgebra.uniformContinuous_median`, `PaperLib.MedianAlgebra.continuousMedian_of_isMedianMetricSpace`.
3. **Bowditch pseudometric**: `PaperLib.MedianAlgebra.bowditchDist` (`σ`), metric axioms (`bowditchDist_nonneg`, `bowditchDist_self`, `bowditchDist_comm`, `bowditchDist_triangle`, `bowditchDist_le_dist`), `PaperLib.MedianAlgebra.bowditchBall`, `PaperLib.MedianAlgebra.isOpen_bowditchBall`, and `PaperLib.MedianAlgebra.isConvex_bowditchBall`.
4. **Finite-rank `l¹` interval embeddings and local open-convexity**: Dilworth chain-partition bound via join-prime minimal elements of half-spaces, `PaperLib.MedianAlgebra.exists_l1_isometry_finite_subset_interval`, Tychonoff compactness lifting to `PaperLib.MedianAlgebra.dist_le_mul_bowditchDist`, `PaperLib.MedianAlgebra.locallyOpenConvexMedian_of_hasFiniteMedianRank`, and `PaperLib.MedianAlgebra.locallyOpenConvexMedian_interval_of_hasFiniteMedianRank`.
5. **Nontrivial witnesses**: Positive witnesses on `ℝ`, `unitInterval` (with rank `1`), and `PiLp 1 (fun _ : Fin 2 ↦ ℝ)` (with rank `2`), together with the negative witness `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `PaperLib.WithLp.instMedianAlgebra`, `PaperLib.MedianAlgebra.IsMedianMetricSpace`, `PaperLib.MedianAlgebra.isMedianMetricSpace_def`, `PaperLib.MedianAlgebra.isMedianMetricSpace_iff`, `PaperLib.MedianAlgebra.dist_eq_add_median_left`, `PaperLib.MedianAlgebra.dist_eq_add_median_right`, `PaperLib.MedianAlgebra.dist_eq_add_median_outer`, `PaperLib.MedianAlgebra.mem_interval_iff_dist_eq`, `PaperLib.MedianAlgebra.eq_median_of_isMetricMedian`, `PaperLib.Subtype.instIsMedianMetricSpace`, `PaperLib.MedianAlgebra.real_isMedianMetricSpace`, `PaperLib.MedianAlgebra.unitInterval_isMedianMetricSpace`, `PaperLib.PiLp.instIsMedianMetricSpaceOne`, `PaperLib.MedianAlgebra.piLp_one_real_isMedianMetricSpace`
- `PaperLib.MedianAlgebra.isSeparatingWalls_univ`, `PaperLib.MedianAlgebra.dist_median_le_sum`, `PaperLib.MedianAlgebra.lipschitzWith_median_right`, `PaperLib.MedianAlgebra.uniformContinuous_median`, `PaperLib.MedianAlgebra.continuousMedian_of_isMedianMetricSpace`
- `PaperLib.MedianAlgebra.bowditchDist`, `PaperLib.MedianAlgebra.bowditchDist_nonneg`, `PaperLib.MedianAlgebra.bowditchDist_self`, `PaperLib.MedianAlgebra.bowditchDist_comm`, `PaperLib.MedianAlgebra.bowditchDist_triangle`, `PaperLib.MedianAlgebra.bowditchDist_le_dist`, `PaperLib.MedianAlgebra.bowditchBall`, `PaperLib.MedianAlgebra.isOpen_bowditchBall`, `PaperLib.MedianAlgebra.isConvex_bowditchBall`
- `PaperLib.MedianAlgebra.exists_l1_isometry_finite_subset_interval`, `PaperLib.MedianAlgebra.dist_le_mul_bowditchDist`, `PaperLib.MedianAlgebra.locallyOpenConvexMedian_of_hasFiniteMedianRank`, `PaperLib.MedianAlgebra.locallyOpenConvexMedian_interval_of_hasFiniteMedianRank`
- `PaperLib.MedianAlgebra.hasFiniteMedianRank_one_of_linearOrder`, `PaperLib.MedianAlgebra.unitInterval_hasFiniteMedianRank_one`, `PaperLib.MedianAlgebra.piLp_one_real_hasFiniteMedianRank`, `PaperLib.MedianAlgebra.not_isMedianMetricSpace_euclideanSpace`

**Literature-linked results**

- *theorem, close match* — Median metric spaces via geodesic interval additivity along the median, and Bowditch's pseudometric σ(x, y) = sup_f |f(x) - f(y)| over 1-Lipschitz median homomorphisms f : X → ℝ. (3 declarations; van de Vel 1993; Bowditch 2013; Fioravanti 2020)
- *theorem, exact match* — Coincidence of median and metric intervals, uniqueness of the metric median, 1-Lipschitz coordinate bounds, and uniform continuity of the ternary median. (9 declarations; van de Vel 1993; Bowditch 2013; Fioravanti 2020)
- *theorem, close match* — Open convexity of Bowditch balls, isometric ℓ¹ embedding of finite subsets of intervals in rank ≤ r, bi-Lipschitz bound dist(x, y) ≤ r · σ(x, y), and local open-convexity of finite-rank median metric spaces. (8 declarations; Bowditch 2013; Fioravanti 2020)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Bowditch 2013](https://doi.org/10.2140/pjm.2013.261.53), *Coarse median spaces and groups*; [Fioravanti 2020](https://doi.org/10.2140/agt.2020.20.1325), *Roller boundaries for median spaces and algebras*


### Metric Completion, Interval Compactness, and Roller Compactification

`PaperLib.Order.Betweenness.MedianAlgebra.Roller` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Betweenness/MedianAlgebra/Roller.lean) · 33 public theorems · 6 definitions · 991 lines

Roller compactification theory for finite-rank median metric spaces and combinatorial CAT(0) square complexes inside `namespace PaperLib`, extending `PaperLib.Order.Betweenness.MedianAlgebra.Metric`, `PaperLib.Order.Betweenness.MedianAlgebra.Topological`, and `PaperLib.Combinatorics.SimpleGraph.SquareComplex.Median`:

1. **Metric completion of median metric spaces**: Extension of the uniformly continuous ternary median to `UniformSpace.Completion X` via `Completion.cPkg.prod (Completion.cPkg.prod Completion.cPkg)`, yielding `PaperLib.UniformSpace.Completion.instMedianAlgebra`, `PaperLib.UniformSpace.Completion.median_coe`, `PaperLib.UniformSpace.Completion.continuousMedian`, `PaperLib.UniformSpace.Completion.instIsMedianMetricSpace`, and rank preservation `PaperLib.MedianAlgebra.HasFiniteMedianRank.completion`.
2. **Compactness of intervals and Roller compactification**: Tychonoff `l¹` interval isometry `PaperLib.MedianAlgebra.exists_isometry_interval_piLp_one`, compactness of intervals in complete finite-rank median metric spaces (`PaperLib.MedianAlgebra.isCompact_interval_of_completeSpace`), the continuous injective embedding `PaperLib.MedianAlgebra.rollerEmbed` / `PaperLib.MedianAlgebra.rollerEmbedContinuousHom`, and `PaperLib.MedianAlgebra.RollerCompactification` with `IsMedianSubalgebra`, `IsClosed`, `LocallyOpenConvexMedian`, `CompactSpace`, `T2Space`, `ContinuousMedian`, `SecondCountableTopology`, and `IsSclocc`.
3. **Roller compactification of CAT(0) square complexes**: Canonical median algebra structure `PaperLib.SquareComplex.medianAlgebra` on the vertex type `V`, injective homomorphism `PaperLib.SquareComplex.hyperplaneEmbedMedianHom`, `PaperLib.SquareComplex.RollerCompactification`, `IsMedianSubalgebra`, `IsClosed`, `CompactSpace`, `T2Space`, `ContinuousMedian`, `LocallyOpenConvexMedian`, hyperplane countability `PaperLib.SquareComplex.countable_hyperplane`, and `PaperLib.SquareComplex.isSclocc_rollerCompactification`.

**Main declarations**

- `PaperLib.UniformSpace.Completion.instMedianAlgebra`, `PaperLib.UniformSpace.Completion.median_coe`, `PaperLib.UniformSpace.Completion.continuousMedian`, `PaperLib.UniformSpace.Completion.instIsMedianMetricSpace`, `PaperLib.MedianAlgebra.HasFiniteMedianRank.completion`
- `PaperLib.MedianAlgebra.exists_isometry_interval_piLp_one`, `PaperLib.MedianAlgebra.isCompact_interval_of_completeSpace`, `PaperLib.MedianAlgebra.rollerEmbed`, `PaperLib.MedianAlgebra.rollerEmbed_injective`, `PaperLib.MedianAlgebra.rollerEmbedContinuousHom`, `PaperLib.MedianAlgebra.rollerEmbedContinuousHom_injective`, `PaperLib.MedianAlgebra.RollerCompactification`, `PaperLib.MedianAlgebra.isMedianSubalgebra_rollerCompactification`, `PaperLib.MedianAlgebra.isClosed_rollerCompactification`, `PaperLib.MedianAlgebra.continuousMedian_rollerCompactification`, `PaperLib.MedianAlgebra.t2Space_rollerCompactification`, `PaperLib.MedianAlgebra.compactSpace_rollerCompactification`, `PaperLib.MedianAlgebra.locallyOpenConvexMedian_rollerCompactification`, `PaperLib.MedianAlgebra.secondCountableTopology_rollerCompactification`, `PaperLib.MedianAlgebra.isSclocc_rollerCompactification`
- `PaperLib.SquareComplex.medianAlgebra`, `PaperLib.SquareComplex.hyperplaneEmbedMedianHom`, `PaperLib.SquareComplex.hyperplaneEmbedMedianHom_injective`, `PaperLib.SquareComplex.RollerCompactification`, `PaperLib.SquareComplex.isMedianSubalgebra_rollerCompactification`, `PaperLib.SquareComplex.isClosed_rollerCompactification`, `PaperLib.SquareComplex.compactSpace_rollerCompactification`, `PaperLib.SquareComplex.t2Space_rollerCompactification`, `PaperLib.SquareComplex.continuousMedian_rollerCompactification`, `PaperLib.SquareComplex.locallyOpenConvexMedian_rollerCompactification`, `PaperLib.SquareComplex.countable_hyperplane`, `PaperLib.SquareComplex.isSclocc_rollerCompactification`
- `PaperLib.nat_isMedianMetricSpace`

**Literature-linked results**

- *theorem, close match* — Roller embedding and Roller compactification of finite-rank median metric spaces (as closure inside products of completion intervals) and of combinatorial CAT(0) square complexes via hyperplane embeddings. (6 declarations; Roller 2016; Fioravanti 2020; Sageev 1995)
- *theorem, close match* — Preservation of median rank under metric completion, isometric ℓ¹ interval embeddings, compactness of intervals in complete finite-rank median metric spaces, and compact Hausdorff locally open-convex (sclocc) structure of the Roller compactification. (12 declarations; Fioravanti 2020; Roller 2016; Bowditch 2013)
- *theorem, close match* — Injective hyperplane embedding of a CAT(0) square complex and compact Hausdorff locally open-convex structure of its Roller compactification. (5 declarations; Sageev 1995; Roller 2016; Fioravanti 2020)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Roller 2016](https://doi.org/10.48550/arxiv.1607.07747), *Poc Sets, Median Algebras and Group Actions*; [Fioravanti 2020](https://doi.org/10.2140/agt.2020.20.1325), *Roller boundaries for median spaces and algebras*; [Sageev 1995](https://doi.org/10.1112/plms/s3-71.3.585), *Ends of Group Pairs and Non-Positively Curved Cube Complexes*; [Bowditch 2013](https://doi.org/10.2140/pjm.2013.261.53), *Coarse median spaces and groups*


### Median Algebras: Half-Spaces, Walls, Separation, Transversality, and Median Closures

`PaperLib.Order.Betweenness.MedianAlgebra.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Betweenness/MedianAlgebra/Separation.lean) · 77 public theorems · 19 definitions · 1,040 lines

Foundational half-space and wall theory of median algebras inside `namespace PaperLib`, extending `PaperLib.Order.Betweenness.MedianAlgebra.Gate`:

1. **Half-spaces and walls**: `PaperLib.MedianAlgebra.IsHalfSpace`, `PaperLib.MedianAlgebra.HalfSpace`, `PaperLib.MedianAlgebra.halfSpaceComplSetoid`, `PaperLib.MedianAlgebra.Wall`, `PaperLib.MedianAlgebra.wallEvalHom`, and section-independence for evaluation morphisms into cubes `W → Bool`.
2. **Separation theorems**: `PaperLib.MedianAlgebra.Separates`, `PaperLib.MedianAlgebra.sepHalfSpaces`, half-space separation of disjoint nonempty convex sets via Zorn's lemma (`PaperLib.MedianAlgebra.nonempty_sepHalfSpaces_of_disjoint`), and point-reduction for separation from a gate-convex set (`PaperLib.MedianAlgebra.exists_sepHalfSpaces_eq_singleton`).
3. **Separating and transverse wall families**: `PaperLib.MedianAlgebra.IsSeparatingWalls`, `PaperLib.MedianAlgebra.IsTransverseWalls`, `PaperLib.MedianAlgebra.AreTransverseWalls`, the four-quadrant characterization, and finite pairwise transversality via Helly's theorem (`PaperLib.MedianAlgebra.isTransverseWalls_finite_iff_pairwise`).
4. **Finite Boolean cubes and finite median closures**: Complete classification of half-spaces and walls on `Fin n → Bool` (`PaperLib.MedianAlgebra.isHalfSpace_fin_bool_iff`, `PaperLib.MedianAlgebra.isSeparatingWalls_univ_fin_bool`, `PaperLib.MedianAlgebra.areTransverseWalls_fin_bool`), together with `PaperLib.MedianAlgebra.medianClosure` and `PaperLib.MedianAlgebra.finite_medianClosure`.
5. **Nontrivial positive and negative witnesses**: Separating coordinate half-spaces on `Fin 2 → Bool`, non-half-space convex sets, transverse versus non-transverse walls on `Fin 2 → Bool` and the 3-chain `Fin 3`, and the `Empty` boundary witness for `IsTransverseWalls ∅`.

**Main declarations**

- `PaperLib.MedianAlgebra.IsHalfSpace`, `PaperLib.MedianAlgebra.HalfSpace`, `PaperLib.MedianAlgebra.halfSpaceComplSetoid`, `PaperLib.MedianAlgebra.Wall`, `PaperLib.MedianAlgebra.HalfSpace.toWall`, `PaperLib.MedianAlgebra.Wall.mk_eq_mk_iff`, `PaperLib.MedianAlgebra.wallEvalHom`
- `PaperLib.MedianAlgebra.Separates`, `PaperLib.MedianAlgebra.sepHalfSpaces`, `PaperLib.MedianAlgebra.nonempty_sepHalfSpaces_of_disjoint`, `PaperLib.MedianAlgebra.exists_sepHalfSpaces_eq_singleton`
- `PaperLib.MedianAlgebra.IsSeparatingWalls`, `PaperLib.MedianAlgebra.IsTransverseWalls`, `PaperLib.MedianAlgebra.AreTransverseWalls`, `PaperLib.MedianAlgebra.isTransverseWalls_finite_iff_pairwise`
- `PaperLib.MedianAlgebra.halfSpaceCoord`, `PaperLib.MedianAlgebra.isHalfSpace_fin_bool_iff`, `PaperLib.MedianAlgebra.isSeparatingWalls_univ_fin_bool`, `PaperLib.MedianAlgebra.areTransverseWalls_fin_bool`, `PaperLib.MedianAlgebra.isTransverseWalls_univ_fin_bool`
- `PaperLib.MedianAlgebra.medianClosure`, `PaperLib.MedianAlgebra.finite_medianClosure`

**Literature-linked results**

- *theorem, exact match* — Half-spaces, complementary-pair walls, cube evaluation morphisms, separating half-spaces, separating/transverse wall families, and median subalgebra closures. (11 declarations; Bandelt & Hedlíková 1983; van de Vel 1993; Roller 2016)
- *theorem, exact match* — Roller's half-space separation theorem for disjoint nonempty convex sets, point-reduction for gate-convex separation, finite pairwise transversality, coordinate half-space classification on finite cubes, and local finiteness of median algebras. (5 declarations; Roller 2016; van de Vel 1993; Bandelt & Hedlíková 1983)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Bandelt & Hedlíková 1983](https://doi.org/10.1016/0012-365x(83)90173-5), *Median algebras*; [Roller 2016](https://doi.org/10.48550/arxiv.1607.07747), *Poc Sets, Median Algebras and Group Actions*


### Topological Median Algebras, Local Open-Convexity, Cube Characterization, and Separation

`PaperLib.Order.Betweenness.MedianAlgebra.Topological` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Betweenness/MedianAlgebra/Topological.lean) · 99 public theorems · 23 definitions · 1,237 lines

Foundational theory of topological median algebras inside `namespace PaperLib`, extending `PaperLib.Order.Betweenness.MedianAlgebra.Separation`:

1. **Topological median algebras and morphisms**: `PaperLib.MedianAlgebra.ContinuousMedian`, `PaperLib.Continuous.median`, coordinate projections, instances on `Bool`, `ZMod 2`, `Pi`, `Prod`, order topologies, and subalgebras, `PaperLib.ContinuousMedianHom`, and `PaperLib.ContinuousMedianEquiv`.
2. **Local convexity, local open-convexity, and sclocc spaces**: `PaperLib.MedianAlgebra.LocallyConvexMedian`, `PaperLib.MedianAlgebra.LocallyOpenConvexMedian`, `PaperLib.MedianAlgebra.IsSclocc`, permanence under products, subalgebras, and equivalences, closure stability, closed convex neighborhood bases, and cubes.
3. **Closed intervals, gate projections, and clopen half-spaces**: `PaperLib.MedianAlgebra.isClosed_interval`, `PaperLib.MedianAlgebra.IsGateConvex.isClosed`, `PaperLib.MedianAlgebra.IsConvex.isGateConvex_of_isClosed`, `PaperLib.MedianAlgebra.continuous_gateProj`, `PaperLib.MedianAlgebra.IsAdmissibleHalfSpace`, `PaperLib.MedianAlgebra.IsClopenHalfSpace`, `PaperLib.MedianAlgebra.clopenWalls`, `PaperLib.MedianAlgebra.countable_clopenWalls`, and clopen half-spaces/walls on cubes `I → Bool`.
4. **Cube characterization and separation**: `PaperLib.MedianAlgebra.isTransverseWalls_clopen_iff_pairwise`, `PaperLib.MedianAlgebra.exists_continuousMedianEquiv_cube_iff`, `PaperLib.MedianAlgebra.exists_countable_continuousMedianEquiv_cube_iff`, `PaperLib.MedianAlgebra.exists_isOpen_sepHalfSpace`, and `PaperLib.MedianAlgebra.exists_isAdmissible_sepHalfSpace`.
5. **Nontrivial witnesses**: `IsSclocc (ℕ → Bool)`, `IsSclocc unitInterval` with an admissible non-clopen half-space, non-compactness of discrete `ℕ`, and a non-clopen half-space on `ℕ → Bool`.

**Main declarations**

- `PaperLib.MedianAlgebra.ContinuousMedian`, `PaperLib.Continuous.median`, `PaperLib.ContinuousMedianHom`, `PaperLib.ContinuousMedianEquiv`
- `PaperLib.MedianAlgebra.LocallyConvexMedian`, `PaperLib.MedianAlgebra.LocallyOpenConvexMedian`, `PaperLib.MedianAlgebra.IsSclocc`, `PaperLib.MedianAlgebra.IsConvex.closure`, `PaperLib.IsMedianSubalgebra.closure`, `PaperLib.MedianAlgebra.exists_isClosed_isConvex_nhd_subset`, `PaperLib.MedianAlgebra.IsSclocc.pi`, `PaperLib.MedianAlgebra.isSclocc_pi_bool`, `PaperLib.MedianAlgebra.IsSclocc.closedSubalgebra`
- `PaperLib.MedianAlgebra.isClosed_interval`, `PaperLib.MedianAlgebra.IsGateConvex.isClosed`, `PaperLib.MedianAlgebra.IsConvex.isGateConvex_of_isClosed`, `PaperLib.MedianAlgebra.continuous_gateProj`, `PaperLib.MedianAlgebra.IsAdmissibleHalfSpace`, `PaperLib.MedianAlgebra.IsClopenHalfSpace`, `PaperLib.MedianAlgebra.clopenWalls`, `PaperLib.MedianAlgebra.countable_clopenWalls`, `PaperLib.MedianAlgebra.isClopen_halfSpace_pi_bool_iff`, `PaperLib.MedianAlgebra.isSeparatingWalls_clopenWalls_pi_bool`, `PaperLib.MedianAlgebra.areTransverseWalls_clopenWalls_pi_bool`
- `PaperLib.MedianAlgebra.isTransverseWalls_clopen_iff_pairwise`, `PaperLib.MedianAlgebra.wallEvalContinuousEquiv`, `PaperLib.MedianAlgebra.continuousMedianEquiv_wall_of_separating_transverse`, `PaperLib.MedianAlgebra.exists_continuousMedianEquiv_cube_iff`, `PaperLib.MedianAlgebra.exists_countable_continuousMedianEquiv_cube_iff`, `PaperLib.MedianAlgebra.exists_isOpen_sepHalfSpace`, `PaperLib.MedianAlgebra.exists_isAdmissible_sepHalfSpace`

**Literature-linked results**

- *theorem, close match* — Topological median algebras, continuous morphisms/isomorphisms, local (open-)convexity, second-countable compact Hausdorff locally open-convex (sclocc) spaces, and admissible/clopen half-spaces and walls. (11 declarations; Bandelt & van de Vel 1989; van de Vel 1993; Fioravanti 2020)
- *theorem, close match* — Equivalence of gate-convexity with closed convexity in compact Hausdorff topological median algebras, continuity of gate projections, open and admissible half-space separation, and clopen-wall cube characterizations. (14 declarations; Bandelt & van de Vel 1989; van de Vel 1993; Fioravanti 2020)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Bandelt & van de Vel 1989](https://doi.org/10.1112/plms/s3-58.3.439), *Embedding Topological Median Algebras in Products of Dendrons*; [Fioravanti 2020](https://doi.org/10.2140/agt.2020.20.1325), *Roller boundaries for median spaces and algebras*


### Median Algebras: 4-Point Associativity, Helly-2, Dress--Scharlau Gate Equivalence, and

`PaperLib.Order.Betweenness.MedianAlgebraGateRoller.MedianGatedHalfspace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Betweenness/MedianAlgebraGateRoller/MedianGatedHalfspace.lean) · 79 public theorems · 16 definitions · 1,344 lines

**Main declarations**

- `PaperLib.Order.MedianGateCutCompare.IsMedianAlgebra`, `PaperLib.Order.MedianGateCutCompare.IsMedianAlgebra.toMedianAlgebra`, `PaperLib.Order.MedianGateCutCompare.MedianAlgebra.isMedianAlgebra`, `PaperLib.Order.MedianGateCutCompare.isMedianAlgebra_iff_medianAlgebra`
- `PaperLib.Order.MedianGateCutCompare.medianAlgebra_convex_twoHellyProperty`, `PaperLib.Order.MedianGateCutCompare.isMedianAlgebra_convex_twoHellyProperty`
- `PaperLib.Order.MedianGateCutCompare.gatedSubset_uniqueGateProjection_hom`, `PaperLib.Order.MedianGateCutCompare.isGateConvex_iff_exists_gateRetraction`, `PaperLib.Order.MedianGateCutCompare.dressScharlauGateProjEquiv`
- `PaperLib.Order.MedianGateCutCompare.isbellKakutani_halfspaceSeparation_embed`, `PaperLib.Order.MedianGateCutCompare.wallSection_halfspaceSeparation_embed`, `PaperLib.Order.MedianGateCutCompare.PocSet`, `PaperLib.Order.MedianGateCutCompare.HalfSpaceOrientation`, `PaperLib.Order.MedianGateCutCompare.finiteMedianEquivHalfSpaceOrientation`

**Literature-linked results**

- *theorem, exact match* — Equivalence of four-point associative and self-distributive median axiomatizations, distributive lattice structure on median intervals, and the 2-Helly intersection property for convex subsets. (5 declarations; Isbell 1980; Bandelt & Hedlíková 1983; Sholander 1954)
- *theorem, exact match* — Gated retraction endomorphism characterization and Dress–Scharlau mutual gate-projection isomorphism between the mutual projections of two gated subsets. (6 declarations; Dress & Scharlau 1987; Bandelt & Hedlíková 1983)
- *theorem, exact match* — Isbell–Kakutani half-space separation embedding into Boolean cubes and Roller's bijection between finite median algebras and coherent half-space orientations. (6 declarations; Isbell 1980; Roller 2016)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Isbell 1980](https://doi.org/10.1090/s0002-9947-1980-0574784-8), *Median Algebra*; [Bandelt & Hedlíková 1983](https://doi.org/10.1016/0012-365x(83)90173-5), *Median algebras*; [Dress & Scharlau 1987](https://doi.org/10.1007/bf01840131), *Gated sets in metric spaces*; [Roller 2016](https://doi.org/10.48550/arxiv.1607.07747), *Poc Sets, Median Algebras and Group Actions*; [Sholander 1954](https://doi.org/10.1090/s0002-9939-1954-0064750-3), *Medians, Lattices, and Trees*


### Metric Betweenness, Median Graphs, Chepoi Convexity, and Isometric Hypercube Embeddings

`PaperLib.Order.Betweenness.MetricModularMedianGraph.MedianGraphConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Betweenness/MetricModularMedianGraph/MedianGraphConvexity.lean) · 109 public theorems · 18 definitions · 1,409 lines

Foundational metric-betweenness theory of median graphs (Avann, Mulder, Bandelt--Hedlíková, Bandelt--van de Vel, Chepoi) on Mathlib's `SimpleGraph` carrier under standard Lean axioms:

1. **Metric intervals and median graphs**: geodesic intervals `metricInterval G u v`, strict metric betweenness laws, `IsMedianGraph G` (equivalent to `PaperLib.SimpleGraph.IsMedianGraph`), canonical `median`, bipartiteness, triangle-freeness, `K_{2,3}`-freeness, and the quadrangle condition.
2. **Products, trees, grids, and hypercubes**: `metricInterval_boxProd`, `IsMedianGraph.boxProd`, arbitrary trees (`IsMedianGraph.of_isTree`), grids, and finite hypercubes `hypercubeGraph ι`.
3. **Geodesic convexity, gated sets, and gated amalgamation**: `IsGeodesicallyConvex`, `IsGate`, `IsGated`, `gateProj`, and `isMedianGraph_of_gatedAmalgamation`.
4. **Edge half-spaces, median-algebra distributivity, and Djoković--Winkler `Θ`-classes**: geodesic convexity of `halfspaceLeft G a b`, five-variable distributivity `median_distrib`, gatedness of intervals, and the equivalence relation `DjokovicWinklerTheta` (`thetaSetoid`).
5. **Kakutani separation and isometric hypercube embedding `Q_{|E/Θ|}`**: separation of disjoint convex sets and gated-vs-convex pairs (`medianGraph_gatedConvexHalfspace_separation`), and the exact Hamming isometry `thetaCubeEmbed` into `Q_{|E/Θ|}`.
6. **Witnesses**: `pathGraph 3`, `cycleGraph 4` (median), `completeGraph (Fin 3)`, `cycleGraph 6`, and `completeBipartiteGraph (Fin 2) (Fin 3)` (non-median).

**Public declarations** (extracted from source; the module docstring lists none)

`metricInterval`, `mem_metricInterval_iff_edist`, `mem_metricInterval_iff_of_connected`, `metricInterval_comm`, `metricInterval_self`, `left_mem_metricInterval`, `right_mem_metricInterval`, `metricInterval_subset_of_mem`, `mem_metricInterval_right_of_mem_left`, `metricInterval_inter_eq_singleton_of_mem`, `strictMetricBetween`, `strictMetricBetween_symm`, `strictMetricBetween_right_asymm`, `strictMetricBetween_innerRightTrans`, `strictMetricBetween_innerMidTrans`, `IsMedianGraph`, `isMedianGraph_iff_simpleGraphIsMedianGraph`, `IsMedianGraph.median`, `IsMedianGraph.median_comm_left`, `IsMedianGraph.median_comm_right`, `IsMedianGraph.median_rotate`, `IsMedianGraph.median_self_left`, `IsMedianGraph.median_self_right`, `IsMedianGraph.median_self_mid`, `IsMedianGraph.mem_metricInterval_iff_median_eq`, `IsMedianGraph.mem_metricInterval_iff_inter_eq`, `IsMedianGraph.isMedianGraph_of_iso`, `IsMedianGraph.isBipartite`, `IsMedianGraph.triangle_free`, `IsMedianGraph.no_k23`, `IsMedianGraph.quadrangle_condition`, `metricInterval_boxProd`, `IsMedianGraph.boxProd`, `IsMedianGraph.of_isTree`, `isMedianGraph_pathGraph`, `isMedianGraph_gridGraph`, `hypercubeGraph`, `hypercubeGraph_connected`, `hypercubeGraph_dist_eq_hammingDist`, `isMedianGraph_hypercubeGraph` …

**Literature-linked results**

- *theorem, exact match* — Bipartiteness, K_{2,3}-freeness, quadrangle condition, Cartesian-product and tree/hypercube closure, and Mulder's gated amalgamation theorem for median graphs. (6 declarations; Mulder 1978; Bandelt & Barthélemy 1984)
- *theorem, exact match* — Geodesic convexity of edge half-spaces, transitivity of Djoković's Θ-relation, separation of gated subsets by edge half-spaces, and isometric embedding of finite median graphs into hypercubes. (6 declarations; Djoković 1973; Mulder 1978; Chepoi 1994)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Mulder 1978](https://doi.org/10.1016/0012-365x(78)90199-1), *The structure of median graphs*; [Djoković 1973](https://doi.org/10.1016/0095-8956(73)90010-5), *Distance-preserving subgraphs of hypercubes*; [Bandelt & Barthélemy 1984](https://doi.org/10.1016/0166-218x(84)90096-9), *Medians in median graphs*; [Chepoi 1994](https://doi.org/10.1007/bf01222661), *Separation of two convex sets in convexity structures*


### Roller Duality, Pocsets, and Finite Median Graph Cube Embeddings

`PaperLib.Order.Betweenness.RollerDualityPocsetCube.PocsetRollerDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Betweenness/RollerDualityPocsetCube/PocsetRollerDuality.lean) · 97 public theorems · 33 definitions · 1,430 lines

Develops Kakutani–Chepoi half-space separation, abstract pocsets and Sageev–Roller duality, the $\mathrm{CAT}(0)$ four-cycle square complex and median algebra equivalence for median graphs, Helly gated convexity, canonical isometric hypercube embeddings into `{0, 1}^{|ℋ|/2}`, and a concrete $5$-vertex tree witness under standard Lean axioms.

**Main declarations**

- **Separation**: `PaperLib.Order.PreorderRollerMacNeille.medianAlgebra_primeConvexHalfspace_separation`, `separates_point_convex`, `isConvex_iff_eq_iInter_halfSpace`.
- **Pocsets & duality**: `Pocset`, `PocsetHom`, `PocsetEquiv`, `halfSpacePocset`, `PocsetUltrafilter`, `exists_pocsetUltrafilter_of_consistent`, `evalHalfSpace_surjective_of_finite`, `pocsetUltrafilter_sageevRoller_medianDualEquiv`.
- **CAT(0) & embeddings**: `fourCycleSquareComplex`, `isMedianGraph_iff_isCATZero_fourCycleSquareComplex`, `medianAlgebraOfIsMedianGraph`, `isGateConvex_of_isConvex_of_finite`, `isGateConvex_iInter_of_pairwise_nonempty_inter`, `finiteMedianGraph_isometricEmbed_hypercube`.
- **Witness**: `fiveTreeGraph`.

**Literature-linked results**

- *theorem, exact match* — Kakutani–Chepoi prime convex half-space separation and Sageev–Roller contravariant duality between finite nonempty median algebras and finite pocsets. (8 declarations; Chepoi 1994; Sageev 1995; Roller 2016)
- *theorem, exact match* — Chepoi's theorem that a graph is median if and only if its 4-cycle square complex is combinatorially CAT(0), together with gated Helly intersection and isometric hypercube embedding via walls. (5 declarations; Chepoi 2000; Mulder 1978; Djoković 1973)

**Sources**: [van de Vel 1993](https://doi.org/10.1016/s0924-6509(09)x7015-7), *Theory of Convex Structures*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Sageev 1995](https://doi.org/10.1112/plms/s3-71.3.585), *Ends of Group Pairs and Non-Positively Curved Cube Complexes*; [Roller 2016](https://doi.org/10.48550/arxiv.1607.07747), *Poc Sets, Median Algebras and Group Actions*; [Chepoi 2000](https://doi.org/10.1006/aama.1999.0677), *Graphs of Some CAT(0) Complexes*; [Chepoi 1994](https://doi.org/10.1007/bf01222661), *Separation of two convex sets in convexity structures*; [Mulder 1978](https://doi.org/10.1016/0012-365x(78)90199-1), *The structure of median graphs*; [Djoković 1973](https://doi.org/10.1016/0095-8956(73)90010-5), *Distance-preserving subgraphs of hypercubes*


