# Local Graph Topology

Area `PaperLib.Combinatorics.LocalGraphTopology` of DeepMind's PaperLib: 7 modules, 300 public theorems, 137 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Completeness` | 13 | Completeness, Separability, Ball-Tree Structure, and Compactness in Local Graph Topology |
| `LocalMetric` | 52 | Benjamini–Schramm Local Metric, Ball Trees, and Path-Limit Closure |
| `LocalWeakConvergence` | 66 | Inverse-Radius Local Metric, Empirical Root Measures, and Local Weak Convergence |
| `PlanarTree` | 10 | Locally Finite Planarity of Locally Finite Trees |
| `RootedBall` | 96 | Locally Finite Graphs, Rooted Balls, Pointed Morphisms, and Countable Rooted Classes |
| `Unimodular` | 39 | Doubly-Rooted Graphs and Their Complete Local Ultrametric Space |
| `UnimodularSpectral` | 24 | Doubly-Rooted Borel Structure, Mass-Transport Unimodularity, and Weak Limits |

### Completeness, Separability, Ball-Tree Structure, and Compactness in Local Graph Topology

`PaperLib.Combinatorics.LocalGraphTopology.Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LocalGraphTopology/Completeness.lean) · 13 public theorems · 2 definitions · 525 lines

Completes the theory of the Benjamini–Schramm local ultrametric on `LocallyFiniteRootedClass` and the ball tree `ballTree 𝒢`:

- **Projective limits**: every coherent sequence of finite rooted balls determines a unique `LocallyFiniteRootedClass` whose closed `r`-balls recover the sequence (`existsUnique_locallyFiniteRootedClass_of_coherent`).
- **Ultrametricity, completeness, and separability**: `LocallyFiniteRootedClass` satisfies the ultrametric inequality (`LocallyFiniteRootedClass.dist_triangle_max`), sequential convergence equals eventual agreement on every closed `r`-ball (`LocallyFiniteRootedClass.tendsto_atTop_iff`), and `LocallyFiniteRootedClass` is a complete separable metric space with countable dense subset of finite rooted graphs (`instCompleteSpaceLocallyFiniteRootedClass`, `dense_finite_locallyFiniteRootedClass`, `instSeparableSpaceLocallyFiniteRootedClass`).
- **Ball-tree structure and bounded-degree planarity**: distance from `ballTreeRoot` equals depth (`ballTree_dist_root`), uniform degree bounds imply finite levels, local finiteness, and locally finite planarity (`ballTree_level_finite_of_degree_le`, `ballTree_isLocallyFinite_of_degree_le`, `ballTree_isLocallyFinitePlanar_of_degree_le`), while unbounded degree can yield non-locally-finite ball trees (`exists_ballTree_not_isLocallyFinite`).
- **Closure characterization and compactness**: for locally finite families `𝒢`, level rays in `ballTree 𝒢` are in canonical bijection with `closure 𝒢` (`ballTreeRayClosureEquiv`, `mem_closure_locallyFiniteRootedClass_tfae`), and uniformly bounded-degree classes form a compact subset of `LocallyFiniteRootedClass` (`isCompact_locallyFiniteRootedClass_degree_le`).

**Main declarations**

- `SimpleGraph.existsUnique_locallyFiniteRootedClass_of_coherent`
- `SimpleGraph.LocallyFiniteRootedClass.dist_triangle_max`, `SimpleGraph.LocallyFiniteRootedClass.tendsto_atTop_iff`, `SimpleGraph.instCompleteSpaceLocallyFiniteRootedClass`, `SimpleGraph.dense_finite_locallyFiniteRootedClass`, `SimpleGraph.instSeparableSpaceLocallyFiniteRootedClass`
- `SimpleGraph.ballTree_dist_root`, `SimpleGraph.ballTree_level_finite_of_degree_le`, `SimpleGraph.ballTree_isLocallyFinite_of_degree_le`, `SimpleGraph.ballTree_isLocallyFinitePlanar_of_degree_le`, `SimpleGraph.exists_ballTree_not_isLocallyFinite`
- `SimpleGraph.ballTreeRayClosureEquiv`, `SimpleGraph.ballTreeRayClosureEquiv_apply`, `SimpleGraph.ballTreeRayClosureEquiv_symm_apply`, `SimpleGraph.mem_closure_locallyFiniteRootedClass_tfae`
- `SimpleGraph.isCompact_locallyFiniteRootedClass_degree_le`

**Literature-linked results**

- *theorem, close match* — Completeness, separability, Polish space structure, and degree-bounded compactness of the Benjamini-Schramm local ultrametric. (13 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007; Elek 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Benjamini & Schramm 2001](https://doi.org/10.1214/ejp.v6-96), *Recurrence of Distributional Limits of Finite Planar Graphs*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*; [Elek 2007](https://doi.org/10.1007/s00493-007-2214-8), *Note on limits of finite graphs*


### Benjamini–Schramm Local Metric, Ball Trees, and Path-Limit Closure

`PaperLib.Combinatorics.LocalGraphTopology.LocalMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LocalGraphTopology/LocalMetric.lean) · 52 public theorems · 23 definitions · 972 lines

Flags: 1 formalization caveat

Local topology on isomorphism classes of rooted countable connected simple graphs:

- **Benjamini–Schramm ultrametric**: `localDist c₁ c₂ = exp(-r)` where `r` is the largest radius at which the closed `r`-balls of `c₁` and `c₂` coincide (and `0` if they agree at all radii), yielding a `PseudoMetricSpace` on `RootedCountableClass`, a `MetricSpace` on `LocallyFiniteRootedClass`, and clopen radius-`r` cylinder sets.
- **Ball tree `T(𝒢)`**: vertex set `ballTreeVerts 𝒢 = {(B, r) | ∃ c ∈ 𝒢, c.ballClass r = B}` distinguishing isomorphic balls at distinct radii, with adjacency joining `(c.ballClass r, r)` and `(c.ballClass (r + 1), r + 1)`; `ballTree 𝒢` is a tree for nonempty `𝒢` and countable when `𝒢` consists of locally finite classes.
- **Level rays, direct limits, and closure**: every level-increasing ray `p` in `ballTree 𝒢` yields a rooted countable direct-limit graph `pathLimit p hp` whose closed `r`-ball is `(p r).1.1`, characterizing `closure 𝒢` via level rays (and via `pathLimit` for locally finite classes).

**Main declarations**

- `SimpleGraph.RootedCountableClass.rootBallClass`, `SimpleGraph.RootedCountableClass.ballClass_zero`, `SimpleGraph.RootedCountableClass.ballClass_zero_eq`, `SimpleGraph.RootedCountableClass.ballClass_eq_of_le`, `SimpleGraph.RootedCountableClass.ballClass_finite_rep`, `SimpleGraph.RootedCountableClass.isLocallyFinite_iff_forall_ballClass_finite`.
- `SimpleGraph.agreesUpTo`, `SimpleGraph.localDist`, `SimpleGraph.localDist_ultrametric`, `SimpleGraph.instPseudoMetricSpaceRootedCountableClass`, `SimpleGraph.LocallyFiniteRootedClass`, `SimpleGraph.instMetricSpaceLocallyFiniteRootedClass`, `SimpleGraph.localDist_le_exp_neg_iff`, `SimpleGraph.localDist_lt_exp_neg_iff`, `SimpleGraph.isOpen_eq_ballClass`, `SimpleGraph.isClosed_eq_ballClass`, `SimpleGraph.mem_closure_iff_forall_ballClass`.
- `SimpleGraph.ballTreeVerts`, `SimpleGraph.ballTree`, `SimpleGraph.ballTreeRoot`, `SimpleGraph.ballTreeParent`, `SimpleGraph.ballTree_isTree`, `SimpleGraph.ballTree_countable_of_locallyFinite`.
- `SimpleGraph.IsBallTreeRay`, `SimpleGraph.isBallTreeRay_iff_injective`, `SimpleGraph.pathLimitGraph`, `SimpleGraph.pathLimit`, `SimpleGraph.pathLimit_ballClass`, `SimpleGraph.pathLimit_isLocallyFinite`, `SimpleGraph.pathLimit_mem_closure`, `SimpleGraph.mem_closure_iff_exists_levelRay`, `SimpleGraph.mem_closure_iff_exists_pathLimit`.

**Literature-linked results**

- *theorem, close match* — Ultrametric triangle inequality, ball-tree parent characterizations, and path-limit convergence in local graph topology. (52 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007; Elek 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Benjamini & Schramm 2001](https://doi.org/10.1214/ejp.v6-96), *Recurrence of Distributional Limits of Finite Planar Graphs*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*; [Elek 2007](https://doi.org/10.1007/s00493-007-2214-8), *Note on limits of finite graphs*


### Inverse-Radius Local Metric, Empirical Root Measures, and Local Weak Convergence

`PaperLib.Combinatorics.LocalGraphTopology.LocalWeakConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LocalGraphTopology/LocalWeakConvergence.lean) · 66 public theorems · 17 definitions · 1,465 lines

Extends the local graph topology on `RootedCountableClass` and `LocallyFiniteRootedClass` with the rational inverse-radius ultrametric, continuous local observables, the Borel locus of infinite rooted graphs, and Benjamini–Schramm local weak convergence of finite graphs:

- **Inverse-radius local metric**: `invLocalDist c₁ c₂ = sInf {1 / (1 + R) | c₁.ballClass R = c₂.ballClass R}`, its sharp threshold equivalences (`invLocalDist_le_inv_add_one_iff`, `invLocalDist_lt_inv_add_one_iff`), ultrametricity (`invLocalDist_ultrametric`), and uniform equivalence with `localDist` on `LocallyFiniteRootedClass` (`uniformContinuous_invLocalDist`, `invLocalDist_tendsto_iff_localDist_tendsto`).
- **Root degree, ball cardinalities, clopen cylinders, and infinite-graph Borel locus**: `LocallyFiniteRootedClass.rootDegree`, `LocallyFiniteRootedClass.ballCard`, clopen cylinders `LocallyFiniteRootedClass.ballCylinder R b`, local constancy and measurability of `R`-local maps (`isLocallyConstant_ballClass`, `isLocallyConstant_rootDegree`, `isLocallyConstant_ballCard`), and the `Gδ` Borel locus `InfiniteLocallyFiniteRootedClass`.
- **Empirical root measures and Benjamini–Schramm local weak convergence**: connected-component rooted classes (`componentRootedClass`), empirical root probability measures (`empiricalRootMeasure`, `empiricalRootProbabilityMeasure`), local weak convergence (`TendstoLocallyWeakly`), convergence of expectations of bounded `R`-local observables (`TendstoLocallyWeakly.tendsto_integral_of_isLocalObservable`), the clopen-cylinder Portmanteau characterization (`tendsto_probabilityMeasure_iff_forall_ballCylinder`, `tendstoLocallyWeakly_iff_forall_ballCylinder`), and convergence of cycle graphs to the bi-infinite line graph on `ℤ` (`zLineGraph`, `zLineRootedClass`, `tendstoLocallyWeakly_cycleGraph_dirac_zLine`).

**Main declarations**

- `SimpleGraph.invLocalDist`, `SimpleGraph.invLocalDist_def`, `SimpleGraph.invLocalDist_nonneg`, `SimpleGraph.invLocalDist_le_one`, `SimpleGraph.invLocalDist_self`, `SimpleGraph.invLocalDist_comm`, `SimpleGraph.invLocalDist_le_inv_add_one_iff`, `SimpleGraph.invLocalDist_lt_inv_add_one_iff`, `SimpleGraph.invLocalDist_eq_zero_iff`, `SimpleGraph.invLocalDist_ultrametric`, `SimpleGraph.invLocalDist_triangle`, `SimpleGraph.eq_of_invLocalDist_eq_zero`, `SimpleGraph.uniformContinuous_invLocalDist`, `SimpleGraph.invLocalDist_tendsto_iff_localDist_tendsto`, `SimpleGraph.tendsto_locallyFiniteRootedClass_iff_invLocalDist`.
- `SimpleGraph.instMeasurableSpaceRootedCountableClass`, `SimpleGraph.instBorelSpaceRootedCountableClass`, `SimpleGraph.LocallyFiniteRootedClass.rootDegree`, `SimpleGraph.LocallyFiniteRootedClass.ballCard`, `SimpleGraph.LocallyFiniteRootedClass.ballCard_zero`, `SimpleGraph.LocallyFiniteRootedClass.ballCard_one`, `SimpleGraph.LocallyFiniteRootedClass.ballCylinder`, `SimpleGraph.isOpen_ballCylinder`, `SimpleGraph.isClosed_ballCylinder`, `SimpleGraph.isClopen_ballCylinder`, `SimpleGraph.measurableSet_ballCylinder`, `SimpleGraph.isLocallyConstant_ballClass`, `SimpleGraph.isLocallyConstant_rootDegree`, `SimpleGraph.isLocallyConstant_ballCard`, `SimpleGraph.continuous_rootDegree`, `SimpleGraph.continuous_ballCard`, `SimpleGraph.measurable_rootDegree`, `SimpleGraph.measurable_ballCard`, `SimpleGraph.InfiniteLocallyFiniteRootedClass`, `SimpleGraph.mem_infiniteLocallyFiniteRootedClass_iff_infinite`, `SimpleGraph.isGδ_infiniteLocallyFiniteRootedClass`, `SimpleGraph.measurableSet_infiniteLocallyFiniteRootedClass`.
- `SimpleGraph.componentRootedClass`, `SimpleGraph.componentRootedClass_ballClass_eq_iff`, `SimpleGraph.ballClass_componentRootedClass`, `SimpleGraph.empiricalRootMeasure`, `SimpleGraph.isProbabilityMeasure_empiricalRootMeasure`, `SimpleGraph.empiricalRootProbabilityMeasure`, `SimpleGraph.empiricalRootMeasure_apply`, `SimpleGraph.integral_empiricalRootMeasure`, `SimpleGraph.IsLocalObservable`, `SimpleGraph.IsLocalObservable.isLocallyConstant`, `SimpleGraph.IsLocalObservable.continuous`, `SimpleGraph.IsLocalObservable.measurable`, `SimpleGraph.TendstoLocallyWeakly`, `SimpleGraph.TendstoLocallyWeakly.tendsto_integral_of_isLocalObservable`, `SimpleGraph.TendstoLocallyWeakly.tendsto_measureReal_ballCylinder`, `SimpleGraph.tendsto_probabilityMeasure_iff_forall_ballCylinder`, `SimpleGraph.tendstoLocallyWeakly_iff_forall_ballCylinder`, `SimpleGraph.zLineGraph`, `SimpleGraph.zLineRootedClass`, `SimpleGraph.tendstoLocallyWeakly_cycleGraph_dirac_zLine`.

**Literature-linked results**

- *theorem, close match* — Topological equivalence of local metrics, Borel measurability, and weak convergence criteria for finite graph sequences. (66 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007; Csikvári & Frenkel 2015)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Benjamini & Schramm 2001](https://doi.org/10.1214/ejp.v6-96), *Recurrence of Distributional Limits of Finite Planar Graphs*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*; [Csikvári & Frenkel 2015](https://doi.org/10.1016/j.ejc.2015.07.009), *Benjamini–Schramm continuity of root moments of graph polynomials*


### Locally Finite Planarity of Locally Finite Trees

`PaperLib.Combinatorics.LocalGraphTopology.PlanarTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LocalGraphTopology/PlanarTree.lean) · 10 public theorems · 12 definitions · 684 lines

Every locally finite tree `T` (connected, acyclic, with finite `T.neighborSet v` at every vertex `v`) admits a locally finite topological planar drawing in `ℂ`, hence is topologically planar and Kuratowski-planar.

**Main declarations**

- `SimpleGraph.IsTree.isLocallyFinitePlanar`: every locally finite tree admits a locally finite planar drawing in `ℂ`.
- `SimpleGraph.IsTree.isTopologicallyPlanar`: every locally finite tree is topologically planar.
- `SimpleGraph.IsTree.isKuratowskiPlanar`: every locally finite tree is Kuratowski-planar.
- `SimpleGraph.binaryTreeGraph`, `SimpleGraph.binaryTreeGraph_def`, `SimpleGraph.binaryTreeGraph_adj`: the infinite rooted binary tree on `List Bool`.
- `SimpleGraph.binaryTreeGraph_isTree`, `SimpleGraph.binaryTreeGraph_neighborSet_finite`: verification that `binaryTreeGraph` is a locally finite tree.
- `SimpleGraph.binaryTreeGraph_isLocallyFinitePlanar`, `SimpleGraph.binaryTreeGraph_isTopologicallyPlanar`, `SimpleGraph.binaryTreeGraph_isKuratowskiPlanar`: concrete infinite locally finite planar tree witnesses.

**Literature-linked results**

- *theorem, close match* — Proof that every locally finite tree admits a locally finite topological planar drawing. (10 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Benjamini & Schramm 2001](https://doi.org/10.1214/ejp.v6-96), *Recurrence of Distributional Limits of Finite Planar Graphs*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*


### Locally Finite Graphs, Rooted Balls, Pointed Morphisms, and Countable Rooted Classes

`PaperLib.Combinatorics.LocalGraphTopology.RootedBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LocalGraphTopology/RootedBall.lean) · 96 public theorems · 43 definitions · 1,035 lines

Foundational infrastructure for local graph topology on arbitrary and countable simple graphs: `Prop`-valued local finiteness (`IsLocallyFinite`), closed-ball induced subgraphs (`closedBallGraph`, `closedBallRoot`), universe-polymorphic pointed morphisms (`PointedCopy`, `PointedEmbedding`, `PointedIso`, `IsPointedIso`), König compactness for global pointed embeddings and isomorphisms from finite balls, and small `Type 0` carriers (`CountableGraph`, `RootedCountableGraph`, `RootedCountableClass`) with finiteness/countability of finite classes.

**Main declarations**

- `SimpleGraph.IsLocallyFinite`, `SimpleGraph.isLocallyFinite_iff_nonempty_locallyFinite`, `SimpleGraph.IsLocallyFinite.finite_closedBallSet`, `SimpleGraph.Connected.countable_of_isLocallyFinite`, `SimpleGraph.ncard_closedBallSet_le_of_degree_le`.
- `SimpleGraph.closedBallGraph`, `SimpleGraph.closedBallRoot`, `SimpleGraph.edist_closedBallGraph_root`, `SimpleGraph.connected_closedBallGraph`, `SimpleGraph.closedBallGraph_zero_subsingleton`.
- `SimpleGraph.PointedCopy`, `SimpleGraph.PointedEmbedding`, `SimpleGraph.PointedIso`, `SimpleGraph.IsPointedIso`, `SimpleGraph.PointedIso.restrictClosedBall`, `SimpleGraph.nestedClosedBallPointedIso`, `SimpleGraph.IsPointedIso.closedBall_of_le`, `SimpleGraph.PointedEmbedding.closedBallOfLe`.
- `SimpleGraph.exists_pointedEmbedding_of_forall_closedBall`, `SimpleGraph.exists_pointedIso_of_forall_closedBall_iso`.
- `SimpleGraph.CountableGraph`, `SimpleGraph.RootedCountableGraph`, `SimpleGraph.RootedCountableClass`, `SimpleGraph.RootedCountableClass.ballClass`, `SimpleGraph.RootedCountableClass.ballClass_ballClass`, `SimpleGraph.finite_rootedCountableClass_card_le`, `SimpleGraph.countable_finite_rootedCountableClass`.

**Literature-linked results**

- *theorem, close match* — Pointed isomorphism functoriality, radius-projection compatibility, and neighborhood cardinality bounds for rooted balls. (96 declarations; Benjamini & Schramm 2001; Aldous & Lyons 2007; Elek 2007)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Benjamini & Schramm 2001](https://doi.org/10.1214/ejp.v6-96), *Recurrence of Distributional Limits of Finite Planar Graphs*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*; [Elek 2007](https://doi.org/10.1007/s00493-007-2214-8), *Note on limits of finite graphs*


### Doubly-Rooted Graphs and Their Complete Local Ultrametric Space

`PaperLib.Combinatorics.LocalGraphTopology.Unimodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LocalGraphTopology/Unimodular.lean) · 39 public theorems · 30 definitions · 1,151 lines

Develops the quotient space `SimpleGraph.DoublyLocallyFiniteRootedClass` of doubly-rooted connected locally finite countable graphs modulo doubly-pointed graph isomorphism, the root-swap involution and forgetful root projections, the radius-`R` agreement relation, and completeness of the doubly-rooted local ultrametric `SimpleGraph.doublyLocalDist`:

- **Doubly-rooted graphs and isomorphism classes**: `DoublyRootedGraph`, doubly-pointed isomorphisms (`DoublyPointedIso`, `IsDoublyPointedIso`), isomorphism classes (`DoublyRootedClass`, `DoublyLocallyFiniteRootedClass`), the root-swap involution `rootSwap`, forgetful root projections `fstRoot` and `sndRoot`, and inter-root distance `rootDist`.
- **Radius-`R` agreement and doubly-rooted local ultrametric**: `GraphAgreesUpTo`, `DoublyRootedClass.AgreesUpTo`, the ultrametric `doublyLocalDist`, its threshold equivalence `doublyLocalDist_le_half_pow_iff`, ultrametric inequality `doublyLocalDist_ultrametric`, separation of points `eq_of_forall_agreesUpTo`, and completeness of `DoublyLocallyFiniteRootedClass` (`instMetricSpaceDoublyLocallyFiniteRootedClass`, `instCompleteSpaceDoublyLocallyFiniteRootedClass`).

**Main declarations**

- `SimpleGraph.DoublyRootedGraph`, `SimpleGraph.DoublyPointedIso`, `SimpleGraph.IsDoublyPointedIso`, `SimpleGraph.DoublyRootedClass`, `SimpleGraph.DoublyLocallyFiniteRootedClass`, `SimpleGraph.DoublyLocallyFiniteRootedClass.rootSwap`, `SimpleGraph.DoublyLocallyFiniteRootedClass.fstRoot`, `SimpleGraph.DoublyLocallyFiniteRootedClass.sndRoot`, `SimpleGraph.DoublyRootedClass.rootDist`.
- `SimpleGraph.GraphAgreesUpTo`, `SimpleGraph.DoublyRootedClass.AgreesUpTo`, `SimpleGraph.doublyLocalDist`, `SimpleGraph.eq_of_forall_agreesUpTo`, `SimpleGraph.doublyLocalDist_le_half_pow_iff`, `SimpleGraph.doublyLocalDist_ultrametric`, `SimpleGraph.instMetricSpaceDoublyLocallyFiniteRootedClass`, `SimpleGraph.instCompleteSpaceDoublyLocallyFiniteRootedClass`.

**Literature-linked results**

- *theorem, close match* — Completeness of the doubly-rooted local ultrametric space and continuity of root-swap and projection maps. (39 declarations; Aldous & Lyons 2007; Benjamini & Schramm 2001; Soardi & Woess 1990)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*; [Benjamini & Schramm 2001](https://doi.org/10.1214/ejp.v6-96), *Recurrence of Distributional Limits of Finite Planar Graphs*; [Soardi & Woess 1990](https://doi.org/10.1007/bf02571256), *Amenability, unimodularity, and the spectral radius of random walks on infinite graphs*


### Doubly-Rooted Borel Structure, Mass-Transport Unimodularity, and Weak Limits

`PaperLib.Combinatorics.LocalGraphTopology.UnimodularSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LocalGraphTopology/UnimodularSpectral.lean) · 24 public theorems · 10 definitions · 1,413 lines

Develops the Borel measurable structure on `SimpleGraph.DoublyLocallyFiniteRootedClass`, component-wise doubly-rooted vertex sums, mass-transport unimodularity on `SimpleGraph.LocallyFiniteRootedClass`, weak-limit preservation of unimodularity, Salez's full-measure component propagation lemma, and unimodularity of finite-graph empirical root measures:

- **Doubly-rooted Borel structure and projections**: scoped `MeasurableSpace` and `BorelSpace` instances on `DoublyLocallyFiniteRootedClass`, together with continuity and Borel measurability of `fstRoot`, `sndRoot`, `rootSwap`, and `rootDist`.
- **Embeddings and doubly-rooted vertex sums**: embeddings `DoublyLocallyFiniteRootedClass.mkOfRooted` and `DoublyLocallyFiniteRootedClass.ofComponent`, the component vertex sum `LocallyFiniteRootedClass.vertexDoublySum`, and Borel measurability `measurable_vertexDoublySum`.
- **Unimodularity, weak limits, Salez's lemma, and finite empirical measures**: `IsUnimodular`, weak-limit stability `isUnimodular_of_tendsto` ([Bor16, Lemma 2.1]), almost-sure component propagation `ae_forall_sndRoot_mem_of_isUnimodular` and `ae_forall_component_mem_of_isUnimodular` ([Salez, Lemma 3]), and `isUnimodular_empiricalRootMeasure`.

**Main declarations**

- `SimpleGraph.instMeasurableSpaceDoublyLocallyFiniteRootedClass`, `SimpleGraph.instBorelSpaceDoublyLocallyFiniteRootedClass`, `SimpleGraph.continuous_fstRoot`, `SimpleGraph.continuous_rootSwap`, `SimpleGraph.continuous_sndRoot`, `SimpleGraph.measurable_fstRoot`, `SimpleGraph.measurable_rootSwap`, `SimpleGraph.measurable_sndRoot`, `SimpleGraph.isLocallyConstant_rootDist`, `SimpleGraph.continuous_rootDist`, `SimpleGraph.measurable_rootDist`.
- `SimpleGraph.DoublyLocallyFiniteRootedClass.mkOfRooted`, `SimpleGraph.DoublyLocallyFiniteRootedClass.ofComponent`, `SimpleGraph.LocallyFiniteRootedClass.vertexDoublySum`, `SimpleGraph.LocallyFiniteRootedClass.vertexDoublySum_componentRootedClass`, `SimpleGraph.measurable_vertexDoublySum`.
- `SimpleGraph.IsUnimodular`, `SimpleGraph.isUnimodular_def`, `SimpleGraph.isUnimodular_iff`, `SimpleGraph.isUnimodular_of_tendsto`, `SimpleGraph.ae_forall_sndRoot_mem_of_isUnimodular`, `SimpleGraph.ae_forall_component_mem_of_isUnimodular`, `SimpleGraph.isUnimodular_empiricalRootMeasure`.

**Literature-linked results**

- *theorem, close match* — Weak-limit preservation of unimodularity and Salez's full-measure component propagation principle. (24 declarations; Aldous & Lyons 2007; Salez 2019; Bordenave & Lelarge 2010; Soardi & Woess 1990)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Aldous & Lyons 2007](https://doi.org/10.1214/ejp.v12-463), *Processes on Unimodular Random Networks*; [Salez 2019](https://doi.org/10.4171/jems/923), *Spectral atoms of unimodular random trees*; [Bordenave & Lelarge 2010](https://doi.org/10.1002/rsa.20313), *Resolvent of large random graphs*; [Soardi & Woess 1990](https://doi.org/10.1007/bf02571256), *Amenability, unimodularity, and the spectral radius of random walks on infinite graphs*


