# Hyperspace

Area `PaperLib.Topology.Hyperspace` of DeepMind's PaperLib: 36 modules, 2,286 public theorems, 334 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AttouchWets` | 67 | The Attouch–Wets Metric and Hypertopology on Closed Subsets |
| `BoundedCloseds` | 24 | Extensions, Countably Compact Intersections, and Discrete Witnesses on `NonemptyBoundedCloseds` |
| `CantorSubsets` | 82 | Generic Cantor Subsets and the Kuratowski–Mycielski Independent Compacta Theorem |
| `Chabauty` | 122 | The Chabauty–Fell Topology on Closed Subsets and Closed Subgroups |
| `ChabautyConvergence` | 38 | Sequential Kuratowski–Painlevé Convergence and Chabauty Dynamical Flows |
| `ChabautyOrbit/Basic` | 46 | The Chabauty Orbit Space and Functorial Fusion Maps |
| `ChabautyOrbit/Cotoral` | 31 | The Cotoral Subgroup Order and Cotoral Conjugacy-Class Partial Order |
| `ChabautyOrbit/Witnesses` | 33 | Chabauty Orbit Examples on `Circle` and `Equiv.Perm (Fin 3)` |
| `ChabautyOrbit/Zariski` | 53 | Zariski Topology on the Chabauty Orbit Space and Dominated Block Partitions |
| `ClosedRelations` | 133 | Hyperspaces of Closed Binary Relations, Induced Actions, and Graph Embeddings |
| `CompactLimits` | 36 | Kuratowski Sequential Set Limits and Compact Tail Unions |
| `CompactUniformity` | 8 | Zero-Dimensionality, Hausdorff Uniformity, and Fiber Embeddings on Compact Hyperspaces |
| `ConnectedLimits` | 41 | Connectedness of Hyperspace Limits, Blaschke Compactness, and Proper Covering Lifts |
| `DistanceTopology` | 88 | Distance, Proximal, Wijsman, and Bounded-Hausdorff Hypertopologies |
| `ExactFiniteSubset` | 54 | Exact-$k$ Finite Subset Hyperspaces with the Vietoris Topology |
| `FiniteSubset` | 111 | Finite Subset Hyperspaces and Closed Cardinality Strata |
| `FiniteSubsetBoundary` | 36 | Open Top Stratum, Configuration Homeomorphism, and Cardinality-Stratum Boundaries |
| `Fuzzy/BillingsleyMetric` | 60 | Billingsley Metric on Normal Fuzzy Sets and Polishness of `FuzzySkorokhodSpace` |
| `Fuzzy/NormalFuzzy` | 48 | Normal Upper-Semicontinuous Fuzzy Sets and Zadeh Extensions |
| `Fuzzy/SkorokhodMetric` | 72 | Skorokhod Metric on Normal Fuzzy Sets |
| `Fuzzy/SupMetric` | 37 | Supremum Metric Space on Normal Fuzzy Sets |
| `Ganea` | 83 | Coordinate-Set Quotients, Symmetric Powers, and Ganea's Homeomorphism |
| `GapTopology` | 91 | Gap Distance, Strict Inclusion, and Gap Hypertopologies |
| `Hausdorff` | 69 | Excess Quasipseudometrics, Hausdorff Hypertopologies, and Vietoris Comparisons |
| `HausdorffContinuity` | 66 | Hausdorff Metric Continuity, Diameter Lipschitzness, Dilations, and Ball Approximations |
| `HitMissTopology` | 92 | Hit-and-Miss Hypertopologies on Nonempty Closed and Compact Subsets |
| `NonemptyChabauty` | 113 | Nonempty Chabauty–Fell Hyperspace, Polish Structure, Kuratowski Limits, and Hausdorff Bridges |
| `NonemptyCloseds` | 73 | Nonempty Closed Hyperspaces in the Vietoris and Fell Topologies |
| `OrderArc` | 40 | Hyperspace of Subcontinua, Whitney Maps, Order Arcs, and Clopen Component Approximation |
| `PartialMap` | 82 | Hyperspaces of Partial Continuous Maps and Partial Homeomorphisms |
| `Polish` | 51 | Metrizability, Polish Hyperspaces, and Coanalyticity of Countable Hyperspaces |
| `UpperFell` | 27 | The Upper Fell and Upper Vietoris Topologies on Closed Subsets |
| `Vietoris` | 156 | Vietoris Hit-and-Miss Calculus, Bases, Lattices, and Incidence |
| `VietorisCloseds` | 70 | The Full Vietoris Hyperspace of Nonempty Closed Subsets |
| `VietorisClosure` | 32 | Closures, Interiors, and Boundaries of Vietoris Sets |
| `Wijsman` | 21 | Wijsman Hypertopology, Full Fell Topology, and Painlevé–Kuratowski Convergence |

### The Attouch–Wets Metric and Hypertopology on Closed Subsets

`PaperLib.Topology.Hyperspace.AttouchWets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/AttouchWets.lean) · 67 public theorems · 7 definitions · 962 lines

Flags: 2 formalization caveats

This module develops the reusable Sakai–Yaguchi formulation of the Attouch–Wets (bounded-Hausdorff) metric and hypertopology on `TopologicalSpace.NonemptyCloseds X` ($\mathrm{CL}(X)$) and its subspace `TopologicalSpace.NonemptyCompacts X` ($\mathcal{K}^*(X)$).

**Main declarations**

- `Metric.ballInfDistSup`: uniform discrepancy $\Delta_r^{x_0}(A, B)$ of point-to-set distances on the open ball `Metric.ball x₀ r`, with boundedness, monotonicity, closure invariance, and the triangle inequality.
- `Metric.attouchWetsDist`: Sakai–Yaguchi Attouch–Wets distance $d_{\mathrm{AW}}^{x_0}(A, B)$ on `Set X`, with metric axioms, Hausdorff upper bound `Metric.attouchWetsDist_le_hausdorffDist`, and pointwise/ball extraction bounds.
- `Metric.exists_pnat_inv_lt_le`, `Metric.attouchWetsDist_lt_iff`, `Metric.attouchWetsDist_le_of_ballInfDistSup_le`: sharp single-ball characterization of $d_{\mathrm{AW}}^{x_0}(A, B) < \varepsilon$.
- `Metric.attouchWetsDist_lt_of_basepoint_lt`, `Metric.exists_delta_attouchWetsDist_lt`: quantitative uniform comparison of Attouch–Wets metrics across distinct basepoints.
- `TopologicalSpace.NonemptyCloseds.attouchWetsPseudoMetricSpace`, `TopologicalSpace.NonemptyCloseds.attouchWetsMetricSpace`, `TopologicalSpace.NonemptyCloseds.attouchWets`, `TopologicalSpace.NonemptyCompacts.attouchWetsMetricSpace`, `TopologicalSpace.NonemptyCompacts.attouchWets`: explicit non-instance Attouch–Wets metric spaces and canonical basepoint-free hypertopologies, with uniform/topological basepoint independence and convergence/continuity criteria.
- `Metric.inter_ball_nonempty_of_lt`, `Metric.infDist_eq_infDist_inter_ball`, `Metric.ballInfDistSup_inter_ball`: distance invariance under open-ball truncation $C \cap B(x_0, L)$ for $L > 2 j + d(x_0, C)$.
- `Metric.attouchWetsDist_singleton_zero_one_real`, `Metric.attouchWetsDist_singleton_zero_pair_five_real`, `TopologicalSpace.NonemptyCloseds.attouchWetsDist_singleton_pair_real`: concrete evaluations on `ℝ`.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Attouch & Wets 1991](https://doi.org/10.1090/s0002-9947-1991-1018570-0), *Quantitative stability of variational systems. I. The epigraphical distance*; [Banakh, Kurihara & Sakai 2003](https://doi.org/10.1023/a:1021981321137), *Hyperspaces of Normed Linear Spaces with the Attouch–Wets Topology*; [Lowen & Sioen 1996](https://doi.org/10.1016/0166-8641(95)00096-8), *The Wijsman and Attouch-Wets topologies on hyperspaces revisited*


### Extensions, Countably Compact Intersections, and Discrete Witnesses on `NonemptyBoundedCloseds`

`PaperLib.Topology.Hyperspace.BoundedCloseds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/BoundedCloseds.lean) · 24 public theorems · 5 definitions · 369 lines

Extending the canonical Hausdorff metric space `TopologicalSpace.NonemptyBoundedCloseds` ($\mathcal{B}(\alpha)$) from `PaperLib.Topology.FixedPoint.Nadler` (via `Metric.ClosedBoundeds`) and the canonical `{0, 1}`-discrete metric space `PaperLib.Metric.DiscreteZeroOne` from `PaperLib.Topology.TopologicalGroup.PolishIsometryGroup.Basic`, this module supplies:

- The bundled ambient top element `NonemptyBoundedCloseds.univBounded` under `[BoundedSpace α] [Nonempty α]`, the bundled closure constructor `NonemptyBoundedCloseds.closure`, and order embeddings `NonemptyBoundedCloseds.toNonemptyClosedsOrderEmbedding` and `NonemptyBoundedCloseds.ofNonemptyCompactsOrderEmbedding`.
- Point-to-set Hausdorff Lipschitz bounds (`lipschitz_infDist_const`, `lipschitz_infDist`).
- Countably compact metric closed-intersection lemmas (`Metric.isCompact_iInter_of_antitone_isClosed`, `Metric.nonempty_iInter_of_antitone_isClosed`).
- Boundedness and discrete-separation extensions for `PaperLib.Metric.DiscreteZeroOne`, together with concrete witnesses on `ℕ` separating $\mathcal{K}(\mathbb{N})$ from $\mathcal{B}(\mathbb{N})$ and demonstrating the sharpness of compactness in antitone Hausdorff convergence.

**Main declarations**

- `TopologicalSpace.NonemptyBoundedCloseds.univBounded`, `TopologicalSpace.NonemptyBoundedCloseds.closure`, `TopologicalSpace.NonemptyBoundedCloseds.toNonemptyCloseds`, `TopologicalSpace.NonemptyBoundedCloseds.toNonemptyClosedsOrderEmbedding`, `TopologicalSpace.NonemptyBoundedCloseds.ofNonemptyCompactsOrderEmbedding`: bounded-space ambient element, closure constructor, and order-embedding maps into `TopologicalSpace.NonemptyCloseds α` and from `TopologicalSpace.NonemptyCompacts α`.
- `TopologicalSpace.NonemptyBoundedCloseds.lipschitz_infDist_const`, `TopologicalSpace.NonemptyBoundedCloseds.lipschitz_infDist`: $1$- and $2$-Lipschitz bounds for point-to-set infimum distance `Metric.infDist`.
- `Metric.isCompact_iInter_of_antitone_isClosed`, `Metric.nonempty_iInter_of_antitone_isClosed`: compactness and nonemptiness of decreasing closed intersections in countably compact metric spaces.
- `PaperLib.Metric.DiscreteZeroOne.boundedSpace`, `PaperLib.Metric.DiscreteZeroOne.dist_ofVal_eq_ite`, `TopologicalSpace.NonemptyBoundedCloseds.exists_mem_notMem_range_ofNonemptyCompacts_nat`, `TopologicalSpace.NonemptyBoundedCloseds.exists_antitone_iInter_eq_empty_not_tendsto_nat`: extensions on `PaperLib.Metric.DiscreteZeroOne` and separation / non-convergence witnesses on `ℕ`.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; Engelking 1989, *General Topology*


### Generic Cantor Subsets and the Kuratowski–Mycielski Independent Compacta Theorem

`PaperLib.Topology.Hyperspace.CantorSubsets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/CantorSubsets.lean) · 82 public theorems · 6 definitions · 1,388 lines

This module develops Baire-category genericity of Cantor subsets and relational independence in the Vietoris hyperspace `TopologicalSpace.NonemptyCompacts X`, establishes the Kuratowski–Mycielski theorem constructing independent Cantor sets inside arbitrary nonempty open subsets of completely metrizable spaces without isolated points, and applies it to construct $\mathbb{Q}$-linearly independent and rationally-difference-independent Cantor subsets of $\mathbb{R}$.

**Main declarations**

- `Descriptive.IsIndependentFor`, `Descriptive.IsIndependentTuple`, `Descriptive.IsIndependentRel`: finitary and binary relational independence predicates with `_def`, `_iff`, monotonicity, and structural API.
- `IsOpen.exists_isCantorSet_subset`, `TopologicalSpace.NonemptyCompacts.isGδ_setOf_preperfect`, `TopologicalSpace.NonemptyCompacts.isGδ_setOf_isTotallyDisconnected`, `TopologicalSpace.NonemptyCompacts.dense_setOf_isTotallyDisconnected`, `TopologicalSpace.NonemptyCompacts.isGδ_setOf_isCantorSet`, `TopologicalSpace.NonemptyCompacts.dense_setOf_preperfect`, `TopologicalSpace.NonemptyCompacts.dense_setOf_isCantorSet`, `TopologicalSpace.NonemptyCompacts.mem_residual_setOf_isCantorSet`: Cantor-set genericity in `NonemptyCompacts X`.
- `TopologicalSpace.NonemptyCompacts.isOpen_setOf_forall_range_subset_notMem`, `TopologicalSpace.NonemptyCompacts.isOpen_setOf_isIndependentTuple_of_injective`, `TopologicalSpace.NonemptyCompacts.isGδ_setOf_isIndependentTuple_of_isClosed`, `TopologicalSpace.NonemptyCompacts.dense_setOf_isIndependentTuple_of_isNowhereDense`, `TopologicalSpace.NonemptyCompacts.mem_residual_setOf_isIndependentTuple_of_isNowhereDense`, `TopologicalSpace.NonemptyCompacts.mem_residual_setOf_isIndependentTuple_of_isMeagre`, `TopologicalSpace.NonemptyCompacts.mem_residual_setOf_isIndependentFor`: generic independence in `NonemptyCompacts X`.
- `TopologicalSpace.NonemptyCompacts.mem_residual_setOf_isCantorSet_and_isIndependentFor`, `TopologicalSpace.NonemptyCompacts.dense_setOf_isCantorSet_and_isIndependentFor`, `IsOpen.exists_isCantorSet_subset_and_isIndependentFor`, `Descriptive.exists_isCantorSet_and_isIndependentFor`, `IsOpen.exists_isCantorSet_subset_isIndependentRel`, `Descriptive.exists_isCantorSet_isIndependentRel`, `Descriptive.exists_isCantorSet_pairwise_not_mem`: Kuratowski–Mycielski theorem and binary relation specialization.
- `Descriptive.exists_isCantorSet_subset_linearIndependent_rat_real`, `Descriptive.exists_isCantorSet_linearIndependent_rat_real`, `Descriptive.exists_isCantorSet_ratDiff_independent_real`, `TopologicalSpace.NonemptyCompacts.setOf_preperfect_rat_eq_empty`, `TopologicalSpace.NonemptyCompacts.setOf_preperfect_nat_eq_empty`, `TopologicalSpace.NonemptyCompacts.not_isOpen_setOf_isIndependentTuple_closed_real`: applications on $\mathbb{R}$ and sharpness/non-vacuity witnesses.
- `TopologicalSpace.CantorSubsets`, `TopologicalSpace.CantorSubsets.homeomorphSubtype`, `TopologicalSpace.CantorSubsets.instIsCompletelyMetrizableSpace`, `TopologicalSpace.CantorSubsets.instPolishSpace`, `TopologicalSpace.CantorSubsets.baireSpace`, `TopologicalSpace.CantorSubsets.dense_setOf_of_dense_isGδ`, `TopologicalSpace.CantorSubsets.mem_residual_setOf_of_mem_residual`, `TopologicalSpace.CantorSubsets.not_completeSpace_cantorSubsets_real`: bundled Cantor hyperspace $\mathcal{C}(X)$, Polish/Baire structure, comeagre restriction, and Hausdorff non-completeness over $\mathbb{R}$.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kuratowski 1966](https://doi.org/10.1016/c2013-0-11022-7), *Topology. Vol. I*; [Mycielski 1964](https://doi.org/10.4064/fm-55-2-139-147), *Independent sets in topological algebras*


### The Chabauty–Fell Topology on Closed Subsets and Closed Subgroups

`PaperLib.Topology.Hyperspace.Chabauty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/Chabauty.lean) · 122 public theorems · 15 definitions · 1,375 lines

This module develops the **Chabauty–Fell topology** on the hyperspace `TopologicalSpace.ChabautyCloseds Y` ($2^Y$) of closed subsets of a topological space `Y`, the semi-continuity and Kuratowski generic-continuity theory for closed-set-valued maps `φ : X → ChabautyCloseds Y`, the **Chabauty space** `TopologicalGroup.ChabautySubgroups G` ($\mathrm{Sub}(G)$) of closed subgroups of a topological group `G` with its continuous conjugation action, and the equivariant upper semi-continuous **stabilizer map** `TopologicalGroup.stabilizerMap G : X → ChabautySubgroups G` of a continuous group action.

**Main declarations**

- `TopologicalSpace.ChabautyCloseds`, `TopologicalSpace.ChabautyCloseds.orderIsoCloseds`, `TopologicalSpace.ChabautyCloseds.chabautyMiss`, `TopologicalSpace.ChabautyCloseds.chabautyHit`, `TopologicalSpace.ChabautyCloseds.chabautyBasic`, `TopologicalSpace.ChabautyCloseds.instTopologicalSpace`, `TopologicalSpace.ChabautyCloseds.isTopologicalBasis_chabautyBasic`, `TopologicalSpace.ChabautyCloseds.mem_nhds_iff`, `TopologicalSpace.ChabautyCloseds.tendsto_nhds_iff`, `TopologicalSpace.ChabautyCloseds.singleton`, `TopologicalSpace.ChabautyCloseds.continuous_singleton`: complete lattice of closed subsets, miss ($O_K$) and hit ($O^U$) subbasic sets, finite basic neighborhoods, and filter convergence.
- `TopologicalSpace.ChabautyCloseds.instCompactSpace`, `TopologicalSpace.ChabautyCloseds.instT2Space`, `TopologicalSpace.ChabautyCloseds.isClosed_le`, `TopologicalSpace.ChabautyCloseds.instSecondCountableTopology`, `TopologicalSpace.ChabautyCloseds.instMetrizableSpace`: universal compactness, Hausdorff separation, closed inclusion relation, second countability, and Urysohn metrizability.
- `TopologicalSpace.ChabautyCloseds.IsUpperSemicontinuous`, `TopologicalSpace.ChabautyCloseds.IsLowerSemicontinuous`, `TopologicalSpace.ChabautyCloseds.continuous_iff_isUpperSemicontinuous_and_isLowerSemicontinuous`, `TopologicalSpace.ChabautyCloseds.isLowerSemicontinuous_iff_of_isTopologicalBasis`, `TopologicalSpace.ChabautyCloseds.isLowerSemicontinuous_iff_forall_isOpen_isCompact_closure`, `TopologicalSpace.ChabautyCloseds.isOpen_compl_frontier_hitClosure`, `TopologicalSpace.ChabautyCloseds.IsUpperSemicontinuous` (`.le_of_tendsto`, `.isClosed_hitClosure`, `.dense_compl_frontier_hitClosure`, `.continuousAt_of_mem_iInter_compl_frontier`, `.mem_residual_continuousAt`, `.dense_setOf_continuousAt`, `.isGδ_and_dense_and_mem_residual_continuousAt`), `TopologicalSpace.ChabautyCloseds.isGδ_setOf_continuousAt`: semi-continuity criteria, upper semi-continuous limit bound, and Kuratowski's theorem.
- `TopologicalGroup.ChabautySubgroups`, `TopologicalGroup.ChabautySubgroups.orderIsoClosedSubgroup`, `TopologicalGroup.ChabautySubgroups.toChabautyCloseds`, `TopologicalGroup.ChabautySubgroups.isInducing_toChabautyCloseds`, `TopologicalGroup.ChabautySubgroups.isEmbedding_toChabautyCloseds`, `TopologicalGroup.ChabautySubgroups.isClosed_range_toChabautyCloseds`, `TopologicalGroup.ChabautySubgroups.isClosedEmbedding_toChabautyCloseds`, `TopologicalGroup.ChabautySubgroups.instCompactSpace`, `TopologicalGroup.ChabautySubgroups.instT2Space`, `TopologicalGroup.ChabautySubgroups.instSecondCountableTopology`, `TopologicalGroup.ChabautySubgroups.instMetrizableSpace`, `TopologicalGroup.ChabautySubgroups.isClosed_le_chabautySubgroups`, `TopologicalGroup.ChabautySubgroups.instMulAction`, `TopologicalGroup.ChabautySubgroups.instContinuousSMul`, `TopologicalGroup.stabilizerMap`, `TopologicalGroup.stabilizerMap_smul`, `TopologicalGroup.isUpperSemicontinuous_stabilizerMap`, `TopologicalGroup.continuous_stabilizerMap_iff_isLowerSemicontinuous`, `TopologicalGroup.continuous_stabilizerMap_iff_forall_isOpen_isCompact_closure`, `TopologicalGroup.mem_residual_continuousAt_stabilizerMap`, `TopologicalGroup.isGδ_setOf_continuousAt_stabilizerMap`, `TopologicalGroup.dense_setOf_continuousAt_stabilizerMap`, `TopologicalGroup.isGδ_and_dense_and_mem_residual_continuousAt_stabilizerMap`: Chabauty space of closed subgroups, continuous conjugation, stabilizer map, and Kuratowski corollaries.
- `TopologicalSpace.ChabautyCloseds.zeroSpike`, `TopologicalSpace.ChabautyCloseds.nonZeroSupport`, `TopologicalSpace.ChabautyCloseds.nontrivial_real`, `TopologicalGroup.ChabautySubgroups.nontrivial_multiplicative_real`: witnesses on `ℝ`.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Chabauty 1950](https://doi.org/10.24033/bsmf.1412), *Limite d'ensembles et géométrie des nombres*; [Fell 1962](https://doi.org/10.1090/s0002-9939-1962-0139135-6), *A Hausdorff Topology for the Closed Subsets of a Locally Compact Non-Hausdorff Space*; [de la Harpe 2008](https://doi.org/10.48550/arxiv.0807.2030), *Spaces of closed subgroups of locally compact groups*


### Sequential Kuratowski–Painlevé Convergence and Chabauty Dynamical Flows

`PaperLib.Topology.Hyperspace.ChabautyConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/ChabautyConvergence.lean) · 38 public theorems · 6 definitions · 702 lines

Sequential Kuratowski–Painlevé convergence criteria in `TopologicalSpace.ChabautyCloseds Y` over first-countable locally compact spaces (in both eventually-in and everywhere-in forms, and for arbitrary divergent index sequences `Tendsto φ atTop atTop`), continuous right-inverse translation on closed subsets of locally compact topological groups, and the dynamical Chabauty flow space `TopologicalSpace.ChabautyFlow G` together with its compact metrizable orbit-closure subflows `TopologicalSpace.ChabautyFlow.orbitClosure`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TopologicalSpace.ChabautyCloseds.rightInvTranslate`: right-inverse translation `(g, P) ↦ P * g⁻¹ = (· * g) ⁻¹' P` on `ChabautyCloseds G`.
- `TopologicalSpace.ChabautyFlow`: dynamical Chabauty flow space of closed subsets of a topological group `G` equipped with the Chabauty–Fell topology and right-inverse translation.
- `TopologicalSpace.ChabautyFlow.homeomorphChabautyCloseds`: canonical homeomorphism `ChabautyFlow G ≃ₜ ChabautyCloseds G`.
- `TopologicalSpace.ChabautyFlow.orbitClosureSet`, `TopologicalSpace.ChabautyFlow.orbitClosure`: orbit-closure subflow `closure (MulAction.orbit G P₀)` in `ChabautyFlow G`.
- `TopologicalSpace.ChabautyFlow.nonnegRay`: the closed nonnegative ray in `ChabautyFlow (Multiplicative ℝ)`.

**Main results**

- `TopologicalSpace.ChabautyCloseds.tendsto_atTop_iff_kuratowski_tendsto`, `TopologicalSpace.ChabautyCloseds.tendsto_atTop_iff_kuratowski`, `TopologicalSpace.ChabautyCloseds.tendsto_atTop_iff_kuratowski_of_nonempty`: sequential Kuratowski–Painlevé convergence criteria on `ChabautyCloseds Y`.
- `TopologicalSpace.ChabautyCloseds.continuous_rightInvTranslate_const`, `TopologicalSpace.ChabautyCloseds.continuous_rightInvTranslate`: continuity of translation for a fixed element and joint continuity on locally compact topological groups.
- `TopologicalSpace.ChabautyFlow.instCompactSpace`, `TopologicalSpace.ChabautyFlow.instT2Space`, `TopologicalSpace.ChabautyFlow.instSecondCountableTopology`, `TopologicalSpace.ChabautyFlow.instMetrizableSpace`, `TopologicalSpace.ChabautyFlow.instMulAction`, `TopologicalSpace.ChabautyFlow.instContinuousSMul`: compactness, Hausdorffness, second countability, metrizability, and continuous `G`-action on `ChabautyFlow G` (and on `ChabautyFlow.orbitClosure P₀`).
- `TopologicalSpace.ChabautyFlow.tendsto_atTop_iff_kuratowski_tendsto`, `TopologicalSpace.ChabautyFlow.tendsto_atTop_iff_kuratowski`, `TopologicalSpace.ChabautyFlow.tendsto_atTop_iff_kuratowski_of_nonempty`: sequential Kuratowski–Painlevé convergence criteria on `ChabautyFlow G`.
- `TopologicalSpace.ChabautyFlow.tendsto_neg_nat_smul_nonnegRay_bot`, `TopologicalSpace.ChabautyFlow.tendsto_nat_smul_nonnegRay_top`, `TopologicalSpace.ChabautyFlow.nontrivial_orbitClosure_nonnegRay`: Kuratowski–Painlevé convergence and nontriviality witnesses on `Multiplicative ℝ`.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Chabauty 1950](https://doi.org/10.24033/bsmf.1412), *Limite d'ensembles et géométrie des nombres*; [Fell 1962](https://doi.org/10.1090/s0002-9939-1962-0139135-6), *A Hausdorff Topology for the Closed Subsets of a Locally Compact Non-Hausdorff Space*; [Bridson, de la Harpe & Kleptsyn 2009](https://doi.org/10.2140/pjm.2009.240.1), *The Chabauty space of closed subgroups of the three-dimensional Heisenberg group*


### The Chabauty Orbit Space and Functorial Fusion Maps

`PaperLib.Topology.Hyperspace.ChabautyOrbit.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/ChabautyOrbit/Basic.lean) · 46 public theorems · 9 definitions · 560 lines

This module builds the foundational Chabauty orbit space $\mathfrak{X}_G = \mathrm{Sub}(G) / G$ on top of `TopologicalGroup.ChabautySubgroups`:

- subgroup coercions (`ChabautySubgroups.toSubgroup`), unconditional continuity of conjugation by fixed elements (`ChabautySubgroups.instContinuousConstSMul`), and topological/closed pushforward embeddings (`ChabautySubgroups.mapIncl`) along closed subgroup inclusions;
- the Chabauty orbit space `TopologicalGroup.ChabautyOrbitSpace` ($\mathfrak{X}_G$), its open quotient projection (`mk`), compactness, Hausdorffness, second countability, metrizability, and Polishness for compact second-countable groups, abelian homeomorphism `homeomorphChabautySubgroupsOfIsMulCommutative`, finite-Weyl locus `finiteWeylLocus`, and functorial fusion maps `ChabautyOrbitSpace.mapIncl`.

**Main declarations**

- `TopologicalGroup.ChabautySubgroups.toSubgroup`, `TopologicalGroup.ChabautySubgroups.instContinuousConstSMul`, `TopologicalGroup.ChabautySubgroups.mapIncl`, `TopologicalGroup.ChabautySubgroups.isEmbedding_mapIncl`, `TopologicalGroup.ChabautySubgroups.isClosedEmbedding_mapIncl`.
- `TopologicalGroup.ChabautyOrbitSpace`, `TopologicalGroup.ChabautyOrbitSpace.mk`, `TopologicalGroup.ChabautyOrbitSpace.mk_eq_mk_iff`, `TopologicalGroup.ChabautyOrbitSpace.isOpenQuotientMap_mk`, `TopologicalGroup.ChabautyOrbitSpace.isClosedMap_mk`, `TopologicalGroup.ChabautyOrbitSpace.isProperMap_mk`, `TopologicalGroup.ChabautyOrbitSpace.instCompactSpace`, `TopologicalGroup.ChabautyOrbitSpace.instT2Space`, `TopologicalGroup.ChabautyOrbitSpace.instSecondCountableTopology`, `TopologicalGroup.ChabautyOrbitSpace.instMetrizableSpace`, `TopologicalGroup.ChabautyOrbitSpace.instPolishSpace`, `TopologicalGroup.ChabautyOrbitSpace.homeomorphChabautySubgroupsOfIsMulCommutative`, `TopologicalGroup.ChabautyOrbitSpace.toOrbitType`, `TopologicalGroup.ChabautyOrbitSpace.HasFiniteWeylGroup`, `TopologicalGroup.ChabautyOrbitSpace.finiteWeylLocus`, `TopologicalGroup.ChabautyOrbitSpace.mapIncl`.

**Sources**: [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Barthel, Greenlees & Hausmann 2019](https://doi.org/10.1112/s0010437x19007656), *On the Balmer spectrum for compact Lie groups*; [de la Harpe 2008](https://doi.org/10.48550/arxiv.0807.2030), *Spaces of closed subgroups of locally compact groups*


### The Cotoral Subgroup Order and Cotoral Conjugacy-Class Partial Order

`PaperLib.Topology.Hyperspace.ChabautyOrbit.Cotoral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/ChabautyOrbit/Cotoral.lean) · 31 public theorems · 5 definitions · 1,236 lines

This module defines the **cotoral relation** $K \le_{\mathrm{ct}} H$ on subgroups and closed subgroups of a topological group $G$, proves its transitivity on compact (and commutative) groups via Pontryagin character separation, proves closedness of $\{K \in \mathrm{Sub}(G) \mid K \le_{\mathrm{ct}} H\}$ via Van Dantzig's open-subgroup theorem, and establishes the induced **cotoral partial order** `cotoralPartialOrder` on the Chabauty orbit space `TopologicalGroup.ChabautyOrbitSpace G` using Poincaré recurrence of powers.

**Main declarations**

- `Subgroup.IsCotoral`, `Subgroup.isCotoral_def`, `Subgroup.IsCotoral.refl`, `Subgroup.IsCotoral.antisymm`, `Subgroup.IsCotoral.map_continuousMulEquiv`, `Subgroup.IsCotoral.map_conj`, `Subgroup.isCotoral_iff_eq_of_finite`, `Subgroup.IsCotoral.trans_of_normal_of_isMulCommutative`, `Subgroup.IsCotoral.trans_of_isMulCommutative`, `Subgroup.IsCotoral.trans_of_compactSpace`.
- `TopologicalGroup.ChabautySubgroups.IsCotoral`, `TopologicalGroup.ChabautySubgroups.isCotoral_def`, `TopologicalGroup.ChabautySubgroups.isCotoral_iff`, `TopologicalGroup.ChabautySubgroups.IsCotoral.refl`, `TopologicalGroup.ChabautySubgroups.IsCotoral.antisymm`, `TopologicalGroup.ChabautySubgroups.IsCotoral.smul`, `TopologicalGroup.ChabautySubgroups.IsCotoral.trans`, `TopologicalGroup.ChabautySubgroups.IsCotoral.trans_of_isMulCommutative`, `TopologicalGroup.ChabautySubgroups.IsCotoral.mapIncl`, `TopologicalGroup.ChabautySubgroups.isClosed_setOf_isCotoral_right`.
- `TopologicalGroup.ChabautyOrbitSpace.IsCotoralClass`, `TopologicalGroup.ChabautyOrbitSpace.isCotoralClass_def`, `TopologicalGroup.ChabautyOrbitSpace.isCotoralClass_mk_iff`, `TopologicalGroup.ChabautyOrbitSpace.isCotoralClass_mk_iff_right`, `TopologicalGroup.ChabautyOrbitSpace.IsCotoralClass.refl`, `TopologicalGroup.ChabautyOrbitSpace.IsCotoralClass.trans`, `TopologicalGroup.ChabautyOrbitSpace.smul_eq_of_smul_le`, `TopologicalGroup.ChabautyOrbitSpace.IsCotoralClass.antisymm`, `TopologicalGroup.ChabautyOrbitSpace.cotoralPartialOrder`, `TopologicalGroup.ChabautyOrbitSpace.IsCotoralClass.mapIncl`.

**Sources**: [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Barthel, Greenlees & Hausmann 2019](https://doi.org/10.1112/s0010437x19007656), *On the Balmer spectrum for compact Lie groups*


### Chabauty Orbit Examples on `Circle` and `Equiv.Perm (Fin 3)`

`PaperLib.Topology.Hyperspace.ChabautyOrbit.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/ChabautyOrbit/Witnesses.lean) · 33 public theorems · 2 definitions · 468 lines

This module provides concrete examples and counterexamples for the Chabauty orbit space, cotoral partial order, Zariski topology, and dominated block decompositions developed in `PaperLib.Topology.Hyperspace.ChabautyOrbit.Zariski`:

- On the compact connected abelian circle group `Circle`: finite cyclic subgroups `circleOrderNChabauty n`, convergence `circleOrderNChabauty (n + 1) → ⊤`, exact identification of `finiteWeylLocus Circle = {mk ⊤}`, separation of $h$-closedness, cotoral downward-closure, Zariski closedness, and Zariski clopenness, and the $1$-block dominated partition `admitsBlockPartition_circle`.
- On the finite nonabelian symmetric group `Equiv.Perm (Fin 3)`: non-injectivity of the orbit projection `mk` via conjugate transposition subgroups, coincidence of `IsCotoralClass` with equality, discreteness of `zariskiTopology`, and a finite dominated block partition.

**Main declarations**

- `TopologicalGroup.ChabautyOrbitSpace.circleOrderNChabauty`, `TopologicalGroup.ChabautyOrbitSpace.tendsto_mk_circleOrderNChabauty_top`, `TopologicalGroup.ChabautyOrbitSpace.finiteWeylLocus_circle`, `TopologicalGroup.ChabautyOrbitSpace.not_isZariskiClosed_singleton_mk_top_circle`, `TopologicalGroup.ChabautyOrbitSpace.not_isClosed_range_circleOrderNChabauty`, `TopologicalGroup.ChabautyOrbitSpace.not_isZariskiClopen_singleton_mk_bot_circle`, `TopologicalGroup.ChabautyOrbitSpace.admitsBlockPartition_circle`.
- `TopologicalGroup.ChabautyOrbitSpace.not_injective_mk_perm_fin3`, `TopologicalGroup.ChabautyOrbitSpace.isCotoralClass_perm_fin3_iff`, `TopologicalGroup.ChabautyOrbitSpace.zariskiTopology_perm_fin3_eq_bot`, `TopologicalGroup.ChabautyOrbitSpace.admitsBlockPartition_perm_fin3`.

**Sources**: [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Folland 2016](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Barthel, Greenlees & Hausmann 2019](https://doi.org/10.1112/s0010437x19007656), *On the Balmer spectrum for compact Lie groups*


### Zariski Topology on the Chabauty Orbit Space and Dominated Block Partitions

`PaperLib.Topology.Hyperspace.ChabautyOrbit.Zariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/ChabautyOrbit/Zariski.lean) · 53 public theorems · 8 definitions · 506 lines

This module defines the **cotoral specialization closure** $\Lambda_{\mathrm{ct}}$, the **Zariski topology** `zariskiTopology` on `TopologicalGroup.ChabautyOrbitSpace G`, the finite-Weyl dominated **block** predicate `IsBlockDominatedBy`, and **finite dominated block partitions** `AdmitsBlockPartition`.

**Main declarations**

- `TopologicalGroup.ChabautyOrbitSpace.cotoralClosure`, `TopologicalGroup.ChabautyOrbitSpace.cotoralClosure_idem`, `TopologicalGroup.ChabautyOrbitSpace.isClosed_cotoralClosure_singleton`.
- `TopologicalGroup.ChabautyOrbitSpace.IsZariskiClosed`, `TopologicalGroup.ChabautyOrbitSpace.zariskiTopology`, `TopologicalGroup.ChabautyOrbitSpace.compactSpace_zariskiTopology`, `TopologicalGroup.ChabautyOrbitSpace.specializes_zariskiTopology_iff`, `TopologicalGroup.ChabautyOrbitSpace.cotoralClosure_eq_specializationClosure_zariski`, `TopologicalGroup.ChabautyOrbitSpace.t0Space_zariskiTopology`, `TopologicalGroup.ChabautyOrbitSpace.continuous_mapIncl_zariskiTopology`.
- `TopologicalGroup.ChabautyOrbitSpace.IsZariskiClopen`, `TopologicalGroup.ChabautyOrbitSpace.IsFiniteWeylSet`, `TopologicalGroup.ChabautyOrbitSpace.IsBlockDominatedBy`, `TopologicalGroup.ChabautyOrbitSpace.isBlockDominatedBy_iff_nhds_inter`, `TopologicalGroup.ChabautyOrbitSpace.IsBlockPartition`, `TopologicalGroup.ChabautyOrbitSpace.AdmitsBlockPartition`, `TopologicalGroup.ChabautyOrbitSpace.isCotoralClass_iff_eq_of_finite`, `TopologicalGroup.ChabautyOrbitSpace.zariskiTopology_eq_bot_of_finite`, `TopologicalGroup.ChabautyOrbitSpace.admitsBlockPartition_of_finite`.

**Sources**: Engelking 1989, *General Topology*; [Arhangel'skii & Tkachenko 2008](https://doi.org/10.2991/978-94-91216-35-0), *Topological Groups and Related Structures*; [Barthel, Greenlees & Hausmann 2019](https://doi.org/10.1112/s0010437x19007656), *On the Balmer spectrum for compact Lie groups*


### Hyperspaces of Closed Binary Relations, Induced Actions, and Graph Embeddings

`PaperLib.Topology.Hyperspace.ClosedRelations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/ClosedRelations.lean) · 133 public theorems · 29 definitions · 1,422 lines

This module develops induced continuous group actions and involutive-conjugate actions on the Vietoris hyperspace `TopologicalSpace.Compacts X`, the involutive monoid and coordinate actions of closed binary relations `TopologicalSpace.Compacts (X × X)` on compact Hausdorff spaces, proper surjective pushforwards and sharpness counterexamples for Vietoris continuity and multiplicativity, and the topological/Roelcke-uniform graph embedding `G → Compacts (X × X)` under standard Lean axioms.

**Main declarations**

- `TopologicalSpace.Compacts.smulMap`, `TopologicalSpace.Compacts.continuous_smulMap`, `TopologicalSpace.Compacts.involutiveConjSMul`, `TopologicalSpace.Compacts.involutiveConjSmulMap`, `TopologicalSpace.Compacts.map_smulMap_map_eq_involutiveConjSmulMap`, `TopologicalSpace.Compacts.map_involutive_comm`, `TopologicalSpace.Compacts.surjective_map_of_surjective`, `TopologicalSpace.Compacts.isProperMap_map_of_compact`: induced hyperspace action on `Compacts X` (with `scoped[ClosedRelations]` `MulAction`, `ContinuousSMul`, and `FaithfulSMul` instances), conjugation by continuous involutions, surjectivity, properness, and equivariance.
- `TopologicalSpace.Compacts.relComp`, `TopologicalSpace.Compacts.relDiag`, `TopologicalSpace.Compacts.relSwap`: composition, diagonal identity, and converse involution on compact relations, with `scoped[ClosedRelations]` `Monoid`, `StarMul`, and `ContinuousStar` instances on `Compacts (X × X)`.
- `TopologicalSpace.Compacts.smulProdLeft`, `TopologicalSpace.Compacts.smulProdRight`, `TopologicalSpace.Compacts.relSmulLeft`, `TopologicalSpace.Compacts.relSmulRight`, `TopologicalSpace.Compacts.relSwap_relSmulRight_relSwap`: left and right coordinate actions on `X × Y` and `Compacts (X × Y)` and swap-conjugation duality on `Compacts (X × X)`.
- `TopologicalSpace.Compacts.surjective_map_prodMap_of_surjective`, `TopologicalSpace.Compacts.isProperMap_map_prodMap_of_compact`, `TopologicalSpace.Compacts.map_prodMap_relDiag_of_surjective`, `TopologicalSpace.Compacts.map_prodMap_relSwap`, `TopologicalSpace.Compacts.map_prodMap_relComp_le`, `TopologicalSpace.Compacts.map_prodMap_relComp_of_injective`: functoriality and submultiplicativity of `Compacts.map (Prod.map φ φ)`.
- `TopologicalSpace.Compacts.exists_not_continuous_relComp_right_unitInterval`, `TopologicalSpace.Compacts.exists_not_continuous_relComp_left_unitInterval`, `TopologicalSpace.Compacts.not_continuous_relComp_unitInterval`, `TopologicalSpace.Compacts.exists_surjective_map_prodMap_relComp_ne`: sharpness witnesses showing that relation composition on `unitInterval` fails both left and right Vietoris continuity and that non-injective continuous surjections `Fin 3 → Fin 2` need not strictly preserve relation composition.
- `TopologicalSpace.Compacts.graphMap`, `TopologicalSpace.Compacts.isEmbedding_graphMap`, `TopologicalSpace.Compacts.actionToContinuousMap`, `TopologicalSpace.Compacts.graphRel`, `TopologicalSpace.Compacts.isEmbedding_graphRel`, `TopologicalSpace.Compacts.uniformContinuous_graphRel_roelcke`, `TopologicalSpace.Compacts.uniformContinuous_graphRel_roelcke_of_compactT2`, `TopologicalSpace.Compacts.graphEntourage`, `TopologicalSpace.Compacts.hasBasis_comap_graphRel_uniformity`: compact graph map on `C(X, Y)` and group graph embedding `G → Compacts (X × X)`, algebraic/equivariance laws, compact-open topological embedding, Roelcke uniform continuity, and pullback uniformity basis.

**Sources**: [Roelcke & Dierolf 1982](https://openalex.org/W1560400777), *Uniform Structures on Topological Groups and Their Quotients*; Engelking 1989, *General Topology*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*; [Kuratowski 1968](https://doi.org/10.1016/c2013-0-11023-9), *Topology. Vol. II*


### Kuratowski Sequential Set Limits and Compact Tail Unions

`PaperLib.Topology.Hyperspace.CompactLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/CompactLimits.lean) · 36 public theorems · 3 definitions · 431 lines

This module develops Kuratowski sequential lower and upper set limits on arbitrary topological spaces (with pseudometric `Metric.infDist` and first-countable sequential characterizations) and compact tail unions for Vietoris-convergent sequences in `TopologicalSpace.Compacts X`.

**Main declarations**

- `TopologicalSpace.seqSetLiminf`, `TopologicalSpace.seqSetLimsup`: Kuratowski sequential lower and upper set limits with definitional, membership, inclusion, closedness, monotonicity, constant-sequence, and closure-invariance APIs.
- `TopologicalSpace.mem_seqSetLiminf_iff_eventually_nonempty_and_infDist_lt`, `TopologicalSpace.seqSetLiminf_eq_setOf_tendsto_infDist_zero`: pseudometric `Metric.infDist` characterization explicitly guarding `Metric.infDist x ∅ = 0`.
- `TopologicalSpace.mem_seqSetLiminf_iff_exists_tendsto`, `TopologicalSpace.mem_seqSetLimsup_iff_exists_subseq`: sequential and subsequential characterizations on first-countable spaces.
- `TopologicalSpace.Compacts.tailUnion`, `TopologicalSpace.Compacts.isCompact_tailUnion`, `TopologicalSpace.Compacts.iInter_tailUnion_eq`, `TopologicalSpace.Compacts.tendsto_measure_tailUnion`, `TopologicalSpace.Compacts.exists_isOpen_sandwich_of_mem_nhds`, `TopologicalSpace.Compacts.seqSetLiminf_eq_of_tendsto`, `TopologicalSpace.Compacts.seqSetLimsup_eq_of_tendsto`: compact tail unions, finite-measure continuity, open sandwich neighborhoods, and Kuratowski limit identification in `Compacts X`.
- Separation and non-vacuity witnesses on $\mathbb{R}$: `TopologicalSpace.seqSetLiminf_ne_seqSetLimsup_real_witness`, `TopologicalSpace.exists_notMem_seqSetLiminf_tendsto_infDist_zero_real`, and `TopologicalSpace.Compacts.exists_tendsto_tailUnion_real_witness`.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; Engelking 1989, *General Topology*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*


### Zero-Dimensionality, Hausdorff Uniformity, and Fiber Embeddings on Compact Hyperspaces

`PaperLib.Topology.Hyperspace.CompactUniformity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/CompactUniformity.lean) · 8 public theorems · 0 definitions · 232 lines

This module establishes the zero-dimensionality and total disconnectedness of Vietoris hyperspaces over zero-dimensional spaces, equicontinuity and entourage-ball transfer for the canonical Hausdorff uniformity on `TopologicalSpace.NonemptyCompacts X`, and the closed embedding property of open-map fiber maps:

1. **Zero-dimensionality of Vietoris hyperspaces**: if `X` is zero-dimensional, then `TopologicalSpace.NonemptyCompacts X` is zero-dimensional (`TopologicalSpace.NonemptyCompacts.zeroDimensionalSpace`); if `X` is also Hausdorff, then `TopologicalSpace.NonemptyCompacts X` is totally disconnected.
2. **Hausdorff uniformity and equicontinuity transfer**: leveraging Mathlib's canonical uniformity on `TopologicalSpace.NonemptyCompacts X`, we establish direct membership criteria, pointwise closeness lifting for `NonemptyCompacts.map`, and preservation of uniform equicontinuity.
3. **Closed fiber embeddings**: for any open continuous surjection `π : X → Y` from a compact Hausdorff space to a Hausdorff space, `Topology.nonemptyCompactFiberMap π` is a closed topological embedding into `NonemptyCompacts X`.

**Main declarations**

- `TopologicalSpace.NonemptyCompacts.isClopen_vietorisBasic`, `TopologicalSpace.NonemptyCompacts.zeroDimensionalSpace`, `TopologicalSpace.NonemptyCompacts.instZeroDimensionalSpace`, `TopologicalSpace.NonemptyCompacts.totallyDisconnectedSpace`: zero-dimensionality and total disconnectedness of `NonemptyCompacts X`.
- `TopologicalSpace.NonemptyCompacts.mem_preimage_hausdorffEntourage_iff`, `TopologicalSpace.NonemptyCompacts.mem_uniformity_iff_hausdorff`, `TopologicalSpace.NonemptyCompacts.map_mem_preimage_hausdorffEntourage`, `TopologicalSpace.NonemptyCompacts.uniformEquicontinuous_map`: Hausdorff entourage membership criteria, closeness transfer, and uniform equicontinuity of induced hyperspace maps.
- `TopologicalSpace.NonemptyCompacts.isClosedEmbedding_nonemptyCompactFiberMap`: closed embedding of `Y` into `NonemptyCompacts X` via fibers of an open continuous surjection.

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*


### Connectedness of Hyperspace Limits, Blaschke Compactness, and Proper Covering Lifts

`PaperLib.Topology.Hyperspace.ConnectedLimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/ConnectedLimits.lean) · 41 public theorems · 2 definitions · 772 lines

This module develops connectedness preservation for Vietoris and Hausdorff-metric limits of compact connected subsets in `TopologicalSpace.NonemptyCompacts X` and `TopologicalSpace.Compacts X`, Blaschke cluster-point and subsequential extraction inside compact subsets, the isolated-endpoint obstruction for closed sets and continuous fibers accumulating compact continua, finite-fiber covering and clopen-range theorems for proper local homeomorphisms, and unique path lifting, path-component range invariance, and endpoint closing for lifts of nullhomotopic loops along covering maps, together with concrete positive and negative witnesses on `ℝ` and `AddCircle (1 : ℝ)`.

**Main declarations**

- `TopologicalSpace.NonemptyCompacts.isConnected_coe_iff`, `TopologicalSpace.NonemptyCompacts.isClosed_setOf_isPreconnected`, `TopologicalSpace.NonemptyCompacts.isClosed_setOf_isConnected`, `TopologicalSpace.Compacts.isClosed_setOf_isConnected`, `TopologicalSpace.Compacts.isClosed_setOf_isPreconnected`, `TopologicalSpace.NonemptyCompacts.isConnected_of_clusterPt`, `TopologicalSpace.NonemptyCompacts.isConnected_of_tendsto`, `TopologicalSpace.NonemptyCompacts.isConnected_seqSetLiminf_of_tendsto`, `TopologicalSpace.NonemptyCompacts.isConnected_seqSetLimsup_of_tendsto`, `TopologicalSpace.NonemptyCompacts.tendsto_iff_tendsto_hausdorffDist`, `TopologicalSpace.NonemptyCompacts.isConnected_of_tendsto_hausdorffDist`: closedness of compact continua in the Vietoris topology over Hausdorff spaces and preservation of connectedness under Vietoris cluster points, Vietoris limits, Kuratowski sequential limits, and `Metric.hausdorffDist` limits.
- `TopologicalSpace.NonemptyCompacts.exists_clusterPt_of_subset_isCompact`, `TopologicalSpace.NonemptyCompacts.exists_isConnected_clusterPt_of_subset_isCompact`, `TopologicalSpace.NonemptyCompacts.exists_subseq_tendsto_of_subset_isCompact`, `TopologicalSpace.NonemptyCompacts.exists_isConnected_subseq_tendsto_hausdorffDist`: Blaschke cluster-point extraction in arbitrary and Hausdorff topological spaces, and Blaschke subsequential extraction in metrizable and metric spaces.
- `TopologicalSpace.NonemptyCompacts.mem_of_clusterPt_of_tendsto`, `IsConnected.not_exists_isOpen_inter_eq_singleton`, `TopologicalSpace.NonemptyCompacts.exists_connected_limit_subset_inter`, `TopologicalSpace.NonemptyCompacts.not_isolated_endpoints_of_connected_limit`, `TopologicalSpace.NonemptyCompacts.not_isolated_endpoints_fiber_of_connected_limit`: pointwise incidence along Vietoris cluster points and the isolated-endpoint topological obstruction for closed sets and continuous fibers accumulating compact continua.
- `IsLocalHomeomorph.finite_fiber_of_isProperMap`, `IsLocalHomeomorph.isClopen_range_of_isProperMap`, `IsLocalHomeomorph.surjective_of_isProperMap`, `IsLocalHomeomorph.isCoveringMap_of_isCompact_preimage`, `IsCoveringMap.isClopen_range_of_isProperMap`, `IsCoveringMap.exists_unique_path_lift`, `IsCoveringMap.hasPathLiftingProperty`, `IsCoveringMap.mem_range_of_joined`, `IsCoveringMap.mem_range_iff_of_joined`, `IsCoveringMap.lift_endpoint_eq_of_homotopic`, `IsCoveringMap.lift_endpoint_eq_of_homotopic_refl`: proper local homeomorphisms as finite-fiber covering maps with clopen range, unique path lifting, path-component invariance of covering ranges, and endpoint closing for lifts of nullhomotopic loops.
- `TopologicalSpace.NonemptyCompacts.shrinkingUnitInterval`, `TopologicalSpace.NonemptyCompacts.unitIntervalCompact`, `TopologicalSpace.NonemptyCompacts.tendsto_shrinkingUnitInterval`, `TopologicalSpace.NonemptyCompacts.not_isConnected_twoPointReal`, `TopologicalSpace.NonemptyCompacts.not_exists_tendsto_twoPointReal_of_isConnected`, `AddCircle.isProperMap_and_isCoveringMap_two_nsmul`, `not_isProperMap_subtypeVal_Ioo_zero_one`, `isLocalHomeomorph_and_not_isCoveringMap_subtypeVal_Ioo_zero_one`: concrete positive and negative witnesses on `ℝ` and `AddCircle (1 : ℝ)`.

**Sources**: [Illanes & Nadler 1999](https://openalex.org/W572983041), *Hyperspaces: Fundamentals and Recent Advances*; [Blaschke 1916](https://doi.org/10.1515/9783112392348), *Kreis und Kugel*; [Kuratowski 1968](https://doi.org/10.1016/c2013-0-11023-9), *Topology. Vol. II*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*


### Distance, Proximal, Wijsman, and Bounded-Hausdorff Hypertopologies

`PaperLib.Topology.Hyperspace.DistanceTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/DistanceTopology.lean) · 88 public theorems · 18 definitions · 880 lines

This module develops, under standard Lean axioms, the general distance topologies $\tau_{d, \mathcal{S}}^+$, $\tau_{d, \mathcal{S}}^-$, and $\tau_{d, \mathcal{S}}$ and the upper proximal topology $\mu_{\mathcal{S}}^{++}$ for $\mathcal{S} \subseteq \mathcal{P}(X)$ on a pseudometric space $X$, together with their induced topologies on `NonemptyCloseds X`, canonical specializations (`upperWijsman`, `upperAttouchWets`, `upperHausdorffDist`), bridges to `upperHausdorff` and `attouchWets`, and separation witnesses on `ℝ`.

**Public declarations** (extracted from source; the module docstring lists none)

`NonemptySubsets`, `ext`, `coe_mk`, `mem_mk`, `nonempty`, `coe_ne_empty`, `coe_injective`, `coe_sup`, `coe_top`, `singleton`, `singleton_def`, `coe_singleton`, `mem_singleton`, `singleton_injective`, `ofFinite`, `ofFinite_def`, `coe_ofFinite`, `mem_ofFinite`, `toNonemptySubsets`, `toNonemptySubsets_def`, `coe_toNonemptySubsets`, `mem_toNonemptySubsets`, `toNonemptySubsets_injective`, `toNonemptySubsets_inj`, `upperDistTopology`, `isOpen_upperDistTopology_iff`, `mem_nhds_upperDistTopology_iff`, `mem_nhds_upperDistTopology_iff_single`, `tendsto_upperDistTopology_iff`, `upperDistTopology_anti`, `lowerDistTopology`, `isOpen_lowerDistTopology_iff`, `mem_nhds_lowerDistTopology_iff`, `mem_nhds_lowerDistTopology_iff_single`, `tendsto_lowerDistTopology_iff`, `lowerDistTopology_anti`, `distTopology`, `distTopology_def`, `mem_nhds_distTopology_iff`, `mem_nhds_distTopology_iff_single` …

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Lowen & Sioen 1996](https://doi.org/10.1016/0166-8641(95)00096-8), *The Wijsman and Attouch-Wets topologies on hyperspaces revisited*


### Exact-$k$ Finite Subset Hyperspaces with the Vietoris Topology

`PaperLib.Topology.Hyperspace.ExactFiniteSubset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/ExactFiniteSubset.lean) · 54 public theorems · 14 definitions · 960 lines

This module develops the exact-$k$ finite subset hyperspace $\mathcal{F}_k(X)$ (`TopologicalSpace.ExactFiniteSubsets X k`) of compact subsets $K \subseteq X$ of exact finite cardinality $|K| = k$, endowed with the subspace Vietoris topology inherited from `TopologicalSpace.Compacts X`, together with its canonical API, separation and countability instances, $\sigma$-locally finite open bases and metrizability, closed box subsets and product homeomorphisms, and $\sigma$-locally finite closed box covers on $\mathcal{F}_k(X)$ and its finite powers $(\mathcal{F}_k(X))^m$.

**Main declarations**

- `TopologicalSpace.ExactFiniteSubsets`: the exact-$k$ finite subset hyperspace $\mathcal{F}_k(X) = \{K \in \mathcal{K}(X) \mid K \text{ finite, } |K| = k\}$ with the induced Vietoris topology, `SetLike` / `PartialOrder` / `CanLift` instances, extensionality (`ExactFiniteSubsets.ext`, `ExactFiniteSubsets.coe_injective`), canonical embeddings (`ExactFiniteSubsets.toCompacts`, `ExactFiniteSubsets.toNonemptyCompacts`, `ExactFiniteSubsets.toFiniteSubsets`), degree-$1$ homeomorphism (`ExactFiniteSubsets.singletonHomeomorph`), and separation / countability instances (`T0Space`, `T1Space`, `T2Space`, `RegularSpace`, `T3Space`, `SecondCountableTopology`).
- `TopologicalSpace.MetrizableSpace.exists_sigmaLocallyFinite_isOpen_basis`: every metrizable topological space admits a $\sigma$-locally finite open basis `ℬ : ℕ → ι → Set X`.
- `TopologicalSpace.ExactFiniteSubsets.instMetrizableSpace`: `ExactFiniteSubsets X k` is metrizable whenever $X$ is metrizable.
- `TopologicalSpace.ExactFiniteSubsets.box`, `TopologicalSpace.ExactFiniteSubsets.isClosed_box`, `TopologicalSpace.ExactFiniteSubsets.isClosed_box'`, `TopologicalSpace.ExactFiniteSubsets.finsetRange`, `TopologicalSpace.ExactFiniteSubsets.boxHomeomorph`: closed box sets $\mathrm{box}(U) = \{A \in \mathcal{F}_k(X) \mid \forall i,\, (A \cap \overline{U_i}) \neq \emptyset\}$ and the homeomorphism $\prod_{i < k} \overline{U_i} \simeq_t \mathrm{box}(U)$ when the closures $\overline{U_i}$ are pairwise disjoint.
- `TopologicalSpace.ExactFiniteSubsets.exists_sigmaLocallyFinite_isClosed_cover_box`, `TopologicalSpace.ExactFiniteSubsets.finPiProdHomeomorph`, `TopologicalSpace.ExactFiniteSubsets.piBoxClosedTarget`, `TopologicalSpace.ExactFiniteSubsets.piBoxHomeomorph`, `TopologicalSpace.ExactFiniteSubsets.exists_sigmaLocallyFinite_isClosed_cover_pi_box`: $\sigma$-locally finite closed box covers of `ExactFiniteSubsets X k` and of finite powers `Fin m → ExactFiniteSubsets X k` whose pieces are homeomorphic to closed subsets of `(Fin m → Fin k → X) ≃ₜ (Fin (m * k) → X)`.

**Sources**: [Illanes & Nadler 1999](https://openalex.org/W572983041), *Hyperspaces: Fundamentals and Recent Advances*; Engelking 1989, *General Topology*; [Borsuk & Ulam 1931](https://doi.org/10.1090/s0002-9904-1931-05290-3), *On symmetric products of topological spaces*


### Finite Subset Hyperspaces and Closed Cardinality Strata

`PaperLib.Topology.Hyperspace.FiniteSubset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/FiniteSubset.lean) · 111 public theorems · 13 definitions · 972 lines

This module formalizes the $n$-th finite subset hyperspace $\mathrm{Exp}_n(X)$ (`TopologicalSpace.FiniteSubsets X n`) of nonempty subsets of $X$ of cardinality at most $n$, its filtration, singleton, and direct-image operations, its intrinsic Vietoris finite basis of hit-and-miss sets of length at most $n$, its subspace embeddings into `TopologicalSpace.NonemptyCompacts X` and `TopologicalSpace.Compacts X`, its separation and second-countability equivalences, and the closedness of bounded-cardinality strata over Hausdorff spaces.

**Main declarations**

- `TopologicalSpace.FiniteSubsets`, `TopologicalSpace.FiniteSubsets.castLe`, `TopologicalSpace.FiniteSubsets.singleton`, `TopologicalSpace.FiniteSubsets.map`, `TopologicalSpace.FiniteSubsets.equivCongr`: the $n$-th finite subset hyperspace $\mathrm{Exp}_n(X) = \{A \subseteq X \mid A \text{ finite, } 1 \le |A| \le n\}$ (without any topology on $X$) and its filtration, singleton, and direct-image operations.
- `TopologicalSpace.FiniteSubsets.toNonemptyCompacts`, `TopologicalSpace.FiniteSubsets.toCompacts`, `TopologicalSpace.FiniteSubsets.vietorisBasic`, `TopologicalSpace.FiniteSubsets.vietorisBasis`, `TopologicalSpace.FiniteSubsets.instTopologicalSpace`, `TopologicalSpace.FiniteSubsets.isTopologicalBasis_vietorisBasis`: canonical inclusions into `NonemptyCompacts X` and `Compacts X`, basic Vietoris sets, and the Vietoris finite topology generated by hit-and-miss sets of length $1 \le k \le n$.
- `TopologicalSpace.FiniteSubsets.isEmbedding_toNonemptyCompacts`, `TopologicalSpace.FiniteSubsets.isEmbedding_toCompacts`, `TopologicalSpace.FiniteSubsets.isEmbedding_castLe`, `TopologicalSpace.FiniteSubsets.isEmbedding_singleton`, `TopologicalSpace.FiniteSubsets.singletonHomeomorph`, `TopologicalSpace.FiniteSubsets.continuous_map`, `TopologicalSpace.FiniteSubsets.isEmbedding_map`, `TopologicalSpace.FiniteSubsets.mapHomeomorph`: subspace embeddings, the homeomorphism $X \simeq_t \mathrm{Exp}_1(X)$, and functoriality.
- `TopologicalSpace.FiniteSubsets.discreteTopology_iff`, `TopologicalSpace.FiniteSubsets.t1Space_iff`, `TopologicalSpace.FiniteSubsets.t2Space_iff`, `TopologicalSpace.FiniteSubsets.regularSpace_iff`, `TopologicalSpace.FiniteSubsets.t3Space_iff`, `TopologicalSpace.FiniteSubsets.secondCountableTopology_iff`: lifting and $1 \le n$ equivalences for separation axioms and second-countability.
- `TopologicalSpace.Compacts.finiteStratum`, `TopologicalSpace.NonemptyCompacts.finiteStratum`, `TopologicalSpace.Compacts.isClosed_finiteStratum`, `TopologicalSpace.NonemptyCompacts.isClosed_finiteStratum`, `TopologicalSpace.FiniteSubsets.isClosedEmbedding_toNonemptyCompacts`, `TopologicalSpace.FiniteSubsets.isClosedEmbedding_toCompacts`, `TopologicalSpace.FiniteSubsets.isClosedEmbedding_castLe`, `TopologicalSpace.FiniteSubsets.isClosedEmbedding_singleton`: closedness of bounded-cardinality strata and closed embeddings over Hausdorff spaces.

**Sources**: [Illanes & Nadler 1999](https://openalex.org/W572983041), *Hyperspaces: Fundamentals and Recent Advances*; Engelking 1989, *General Topology*; [Borsuk & Ulam 1931](https://doi.org/10.1090/s0002-9904-1931-05290-3), *On symmetric products of topological spaces*; [Ganea 1954](https://doi.org/10.1002/mana.19540110409), *Symmetrische Potenzen topologischer Räume*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*


### Open Top Stratum, Configuration Homeomorphism, and Cardinality-Stratum Boundaries

`PaperLib.Topology.Hyperspace.FiniteSubsetBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/FiniteSubsetBoundary.lean) · 36 public theorems · 4 definitions · 727 lines

This module studies the open top cardinality stratum $\mathrm{Exp}_n^{\circ}(X)$ (`TopologicalSpace.FiniteSubsets.openStratum X n`) of $n$-element subsets inside the $n$-th finite subset hyperspace `TopologicalSpace.FiniteSubsets X n`, its homeomorphism with the unordered configuration space `PaperLib.Topology.UnorderedConfigurationSpace X (Fin n)` over Hausdorff spaces, the density and topological frontier of all cardinality strata over $T_1$ and Hausdorff spaces with no isolated points, and sharpness witnesses on $\mathbb{R}$, $\mathrm{Unit} \oplus \mathbb{R}$, and $(\mathrm{Bool}, \top)$.

**Main declarations**

- `TopologicalSpace.FiniteSubsets.openStratum`, `TopologicalSpace.FiniteSubsets.openStratum_def`, `TopologicalSpace.FiniteSubsets.mem_openStratum_iff`, `TopologicalSpace.FiniteSubsets.openStratum_zero`, `TopologicalSpace.FiniteSubsets.openStratum_one`, `TopologicalSpace.FiniteSubsets.openStratum_eq_compl_range_castLe`, `TopologicalSpace.FiniteSubsets.mem_openStratum_ofFn_iff`, `TopologicalSpace.FiniteSubsets.preimage_ofFn_openStratum`, `TopologicalSpace.FiniteSubsets.openStratum_eq_image_ofFn_orderedConfig`, `TopologicalSpace.FiniteSubsets.isOpen_openStratum`: the top cardinality stratum $\mathrm{Exp}_n^{\circ}(X) = \{A \in \mathrm{Exp}_n(X) \mid |A| = n\}$, its identification with the complement of $\mathrm{Exp}_{n-1}(X)$ and with the image of injective $n$-tuples under `FiniteSubsets.ofFn`, and its openness over Hausdorff spaces.
- `TopologicalSpace.FiniteSubsets.lowerStratum`, `TopologicalSpace.FiniteSubsets.lowerStratum_def`, `TopologicalSpace.FiniteSubsets.mem_lowerStratum_iff`, `TopologicalSpace.FiniteSubsets.lowerStratum_self`, `TopologicalSpace.FiniteSubsets.lowerStratum_eq_sdiff_range_castLe`, `TopologicalSpace.FiniteSubsets.lowerStratum_eq_image_castLe`, `TopologicalSpace.FiniteSubsets.preimage_castLe_lowerStratum`: intermediate exact-cardinality strata $\mathrm{Exp}_i^{\circ}(X) \subseteq \mathrm{Exp}_n(X)$ and their set-theoretic filtrations and pullbacks along `FiniteSubsets.castLe`.
- `TopologicalSpace.FiniteSubsets.openStratumHomeomorphUnorderedConfig`, `TopologicalSpace.FiniteSubsets.openStratumHomeomorphUnorderedConfig_def`, `TopologicalSpace.FiniteSubsets.openStratumHomeomorphUnorderedConfig_mk`, `TopologicalSpace.FiniteSubsets.coe_openStratumHomeomorphUnorderedConfig_mk`, `TopologicalSpace.FiniteSubsets.coe_openStratumHomeomorphUnorderedConfig_apply`, `TopologicalSpace.FiniteSubsets.openStratumHomeomorphUnorderedConfig_symm_apply_ofFn`: canonical homeomorphism $C_n(X) \simeq_t \mathrm{Exp}_n^{\circ}(X)$ over Hausdorff spaces for $1 \le n$.
- `TopologicalSpace.FiniteSubsets.isInfinite_of_isOpen_nonempty`, `TopologicalSpace.FiniteSubsets.exists_fin_injective_mem_of_isOpen_nonempty`, `TopologicalSpace.FiniteSubsets.dense_openStratum`, `TopologicalSpace.FiniteSubsets.closure_openStratum`, `TopologicalSpace.FiniteSubsets.frontier_openStratum`, `TopologicalSpace.FiniteSubsets.frontier_openStratum_eq_compl`, `TopologicalSpace.FiniteSubsets.dense_subtype_lowerStratum`, `TopologicalSpace.FiniteSubsets.closure_lowerStratum`, `TopologicalSpace.FiniteSubsets.frontier_subtype_lowerStratum`, `TopologicalSpace.FiniteSubsets.interior_lowerStratum_eq_empty`, `TopologicalSpace.FiniteSubsets.frontier_lowerStratum_of_lt`: infinitude of nonempty open sets in $T_1$ spaces without isolated points, density of `openStratum X n`, exact frontier formula $\partial \mathrm{Exp}_n^{\circ}(X) = \iota_{n-1, n}(\mathrm{Exp}_{n-1}(X))$ over Hausdorff spaces without isolated points, and subspace density/frontier and ambient closure/frontier for intermediate strata.
- `TopologicalSpace.FiniteSubsets.not_isOpen_singleton_real`, `TopologicalSpace.FiniteSubsets.real_two_openStratum_witness`, `TopologicalSpace.FiniteSubsets.not_discreteTopology_unit_sum_real`, `TopologicalSpace.FiniteSubsets.singleton_inl_notMem_closure_openStratum_unit_sum_real`, `TopologicalSpace.FiniteSubsets.not_isOpen_openStratum_bool_top`: positive non-vacuity witness on $\mathbb{R}$ ($n = 2$), negative sharpness counterexample on $\mathrm{Unit} \oplus \mathbb{R}$ separating no-isolated-points from non-discreteness, and $T_2$-necessity witness on $(\mathrm{Bool}, \top)$.

**Sources**: [Illanes & Nadler 1999](https://openalex.org/W572983041), *Hyperspaces: Fundamentals and Recent Advances*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Borsuk & Ulam 1931](https://doi.org/10.1090/s0002-9904-1931-05290-3), *On symmetric products of topological spaces*; [Ganea 1954](https://doi.org/10.1002/mana.19540110409), *Symmetrische Potenzen topologischer Räume*


### Billingsley Metric on Normal Fuzzy Sets and Polishness of `FuzzySkorokhodSpace`

`PaperLib.Topology.Hyperspace.Fuzzy.BillingsleyMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/Fuzzy/BillingsleyMetric.lean) · 60 public theorems · 11 definitions · 1,120 lines

This module introduces the group `FuzzySet.TimeIsoLip` of bi-Lipschitz order automorphisms of `unitInterval` equipped with Billingsley's logarithmic-slope norm `logSlopeNorm` and piecewise-linear interpolation `pwLinearTimeIsoLip`, defines the complete Billingsley metric $d_1$ on `FuzzySet.NormalFuzzySet X` packaged via `FuzzySet.FuzzyBillingsleySpace X`, proves topological equivalence `FuzzyBillingsleySpace X ≃ₜ FuzzySkorokhodSpace X`, establishes completeness of `FuzzyBillingsleySpace X` whenever $X$ is complete, deduces `IsCompletelyMetrizableSpace` and `PolishSpace` for `FuzzySkorokhodSpace X`, and gives a concrete `[Nontrivial]` witness on $\mathbb{R}$.

**Main definitions**

- `FuzzySet.TimeIsoLip`: bi-Lipschitz order automorphisms of `unitInterval` with `Group`, `logSlopeNorm`, and piecewise-linear interpolation `pwLinearTimeIsoLip`.
- `FuzzySet.billingsleyCost`, `FuzzySet.billingsleyDist`: Billingsley transport cost and metric $d_1$ on `NormalFuzzySet X`.
- `FuzzySet.FuzzyBillingsleySpace`: wrapper type carrying $d_1$ with `MetricSpace`, `equivFuzzySkorokhodSpace`, `equivNormalFuzzySet`, and `homeomorphSkorokhod : FuzzyBillingsleySpace X ≃ₜ FuzzySkorokhodSpace X`.

**Main results**

- `FuzzySet.TimeIsoLip.logSlopeNorm_nonneg`, `FuzzySet.TimeIsoLip.logSlopeNorm_one`, `FuzzySet.TimeIsoLip.logSlopeNorm_inv`, `FuzzySet.TimeIsoLip.logSlopeNorm_mul_le`, `FuzzySet.TimeIsoLip.abs_sub_le_exp_logSlopeNorm_sub_one`, `FuzzySet.TimeIsoLip.pwLinearTimeIsoLip_apply_node`, `FuzzySet.TimeIsoLip.logSlopeNorm_pwLinearTimeIsoLip_le`: norm, deviation, and interpolation bounds for `TimeIsoLip`.
- `FuzzySet.billingsleyDist_le_supDist`, `FuzzySet.billingsleyDist_comm`, `FuzzySet.billingsleyDist_triangle`, `FuzzySet.eq_of_billingsleyDist_eq_zero`, `FuzzySet.skorokhodDist_le_exp_billingsleyDist_sub_one`: metric axioms and comparison $d_0 \le \exp(d_1) - 1$.
- `FuzzySet.FuzzyBillingsleySpace.instCompleteSpace`, `FuzzySet.FuzzySkorokhodSpace.instIsCompletelyMetrizableSpace`, `FuzzySet.FuzzySkorokhodSpace.instPolishSpace`, `FuzzySet.FuzzyBillingsleySpace.instPolishSpace`: completeness of `FuzzyBillingsleySpace X` and Polishness of `FuzzySkorokhodSpace X` and `FuzzyBillingsleySpace X`.
- `FuzzySet.exists_nontrivial_isCompletelyMetrizable_fuzzySkorokhodSpace`: `[Nontrivial]` Polish witness on $\mathbb{R}$.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Diamond & Kloeden 1994](https://doi.org/10.1142/2326), *Metric Spaces of Fuzzy Sets: Theory and Applications*; [Joo & Kim 2000](https://doi.org/10.1016/s0165-0114(98)00185-7), *The Skorokhod topology on space of fuzzy numbers*; [Huang 2021](https://doi.org/10.1016/j.fss.2021.04.004), *Some properties of Skorokhod metric on fuzzy sets*


### Normal Upper-Semicontinuous Fuzzy Sets and Zadeh Extensions

`PaperLib.Topology.Hyperspace.Fuzzy.NormalFuzzy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/Fuzzy/NormalFuzzy.lean) · 48 public theorems · 7 definitions · 598 lines

This module formalizes normal upper-semicontinuous compactly-supported fuzzy sets on a topological space $X$ (`FuzzySet.NormalFuzzySet`) together with their $\alpha$-level cuts in `Set X` and `TopologicalSpace.NonemptyCompacts X`, crisp characteristic embeddings, finite weighted maxima of nonempty compact sets, the Zadeh extension principle for continuous self-maps on Hausdorff spaces, and concrete `[Nontrivial]` positive and independence witnesses on $\mathbb{R}$.

**Main declarations**

- `FuzzySet.NormalFuzzySet`: upper-semicontinuous $u : X \to [0, 1]$ with compact zero-cut $\mathrm{cl}(\{x \mid 0 < u(x)\})$ and nonempty $1$-core, with `FunLike`, `ext`, `coe_mk`, `upperSemicontinuous`, `isCompact_zeroCut`, and `nonempty_oneCut`.
- `FuzzySet.NormalFuzzySet.zeroCut`, `FuzzySet.NormalFuzzySet.levelCut`, `FuzzySet.NormalFuzzySet.levelCompact`: closed compact level cuts $u_\alpha$, antitonicity, nonemptiness, cut-extensionality (`ext_levelCut_iff`, `ext_levelCut_forall_iff`, `ext_levelCompact_iff`), and `zeroCut_eq_closure_iUnion`.
- `FuzzySet.NormalFuzzySet.ofCompact`, `FuzzySet.NormalFuzzySet.maxWeighted`: crisp characteristic sets $\chi_K$ and finite weighted maxima $\max_i \alpha_i \chi_{K_i}$ in Hausdorff spaces, with `levelCut_ofCompact`, `levelCompact_ofCompact`, `levelCut_maxWeighted`, and `levelCompact_maxWeighted`.
- `FuzzySet.NormalFuzzySet.zadehMap`: Zadeh extension $\widehat{f}(u)(y) = \sup u(f^{-1}(\{y\}))$ on Hausdorff spaces, with `levelCut_zadehMap`, `levelCompact_zadehMap`, `zadehMap_ofCompact`, `zadehMap_id`, `zadehMap_comp`, and `zadehMap_iterate`.
- `FuzzySet.exists_nontrivial_normalFuzzySet`, `FuzzySet.exists_nontrivial_not_upperSemicontinuous`, `FuzzySet.exists_nontrivial_not_isCompact_zeroCut`, `FuzzySet.exists_nontrivial_not_nonempty_oneCut`: `[Nontrivial]` witnesses on $\mathbb{R}$.

**Sources**: [Diamond & Kloeden 1994](https://doi.org/10.1142/2326), *Metric Spaces of Fuzzy Sets: Theory and Applications*


### Skorokhod Metric on Normal Fuzzy Sets

`PaperLib.Topology.Hyperspace.Fuzzy.SkorokhodMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/Fuzzy/SkorokhodMetric.lean) · 72 public theorems · 12 definitions · 1,351 lines

This module equips `FuzzySet.NormalFuzzySet X` on a metric space $X$ with the Skorokhod metric $d_0(u, v) = \inf_{\xi} \max(\sup_\alpha |\xi(\alpha) - \alpha|, d_\infty(u, \xi \circ v))$ over order-preserving homeomorphisms $\xi : [0, 1] \to [0, 1]$, packaged via the wrapper space `FuzzySet.FuzzySkorokhodSpace X`, together with piecewise-linear interpolation on $[0, 1]$, isometric embedding of `TopologicalSpace.NonemptyCompacts X`, continuity of Zadeh's extension and its singleton converse, separability of `FuzzySkorokhodSpace X` when $X$ is separable, and concrete `[Nontrivial]` witnesses on $\mathbb{R}$.

**Main declarations**

- `FuzzySet.orderIsoContinuous`, `FuzzySet.orderIsoToHomeomorph`: continuity of order automorphisms of `unitInterval` and equivalence with `{ξ : unitInterval ≃ₜ unitInterval // StrictMono ξ}`.
- `FuzzySet.NormalFuzzySet.compIso`: post-composition of a normal fuzzy set by `ξ : unitInterval ≃o unitInterval`, with `compIso_def`, `compIso_apply`, `levelCut_compIso`, `levelCompact_compIso`, `compIso_refl`, `compIso_trans`, `compIso_ofCompact`, `compIso_zadehMap`, and `supDist_compIso`.
- `FuzzySet.timeIsoDist`, `FuzzySet.skorokhodCost`, `FuzzySet.skorokhodDist`: uniform deviation of order isomorphisms, Skorokhod transport cost, and Skorokhod metric $d_0$ on `NormalFuzzySet X`, with `skorokhodDist_eq_sInf`, `skorokhodDist_eq_sInf_homeomorph`, `skorokhodDist_le_supDist`, `skorokhodDist_ofCompact_right`, `skorokhodDist_ofCompact_left`, `dist_levelCompact_one_le_skorokhodDist`, and metric axioms.
- `FuzzySet.FuzzySkorokhodSpace`: wrapper type over `NormalFuzzySet X` with `MetricSpace`, `ofCompact`, `isometry_ofCompact`, `zadehMap`, `continuous_supToSkorokhod`, `continuous_zadehMap`, `continuous_of_continuous_ofCompact_singleton`, and `instSeparableSpace`.
- `FuzzySet.pwLinearOrderIso`, `FuzzySet.pwLinearOrderIso_apply_node`, `FuzzySet.pwLinearOrderIso_sub_bds`, `FuzzySet.timeIsoDist_pwLinearOrderIso_le`: piecewise-linear order-isomorphism interpolation on `unitInterval`.
- `FuzzySet.exists_nontrivial_skorokhodDist_lt_supDist`, `FuzzySet.exists_nontrivial_continuous_zadehMap_fuzzySkorokhodSpace`: `[Nontrivial]` witnesses on $\mathbb{R}$.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Diamond & Kloeden 1994](https://doi.org/10.1142/2326), *Metric Spaces of Fuzzy Sets: Theory and Applications*; [Joo & Kim 2000](https://doi.org/10.1016/s0165-0114(98)00185-7), *The Skorokhod topology on space of fuzzy numbers*; [Huang 2021](https://doi.org/10.1016/j.fss.2021.04.004), *Some properties of Skorokhod metric on fuzzy sets*


### Supremum Metric Space on Normal Fuzzy Sets

`PaperLib.Topology.Hyperspace.Fuzzy.SupMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/Fuzzy/SupMetric.lean) · 37 public theorems · 5 definitions · 948 lines

This module equips `FuzzySet.NormalFuzzySet X` on a metric space $X$ with the supremum metric $d_\infty(u, v) = \sup_{\alpha \in [0, 1]} d_H(u_\alpha, v_\alpha)$, packaged via the wrapper type `FuzzySet.FuzzySupSpace X`, together with the isometric embedding of `TopologicalSpace.NonemptyCompacts X`, continuity of Zadeh's extension $\widehat{f}$ (and its converse via singletons), the finite level-cut $\varepsilon$-approximation partition lemma, completeness of `FuzzySupSpace X` for complete $X$, non-separability for nontrivial $X$, and concrete `[Nontrivial]` witnesses on $\mathbb{R}$.

**Main declarations**

- `FuzzySet.FuzzySupSpace`: wrapper type over `NormalFuzzySet X` carrying the supremum metric, with `ofNormal`, `toNormal`, `FunLike`, `ext`, `toNormal_ofNormal`, `ofNormal_toNormal`, `ofNormal_injective`, `toNormal_injective`, and `equivNormalFuzzySet`.
- `FuzzySet.supDist`: supremum Hausdorff distance $\sup_{\alpha \in [0, 1]} d_H(u_\alpha, v_\alpha)$ on `NormalFuzzySet X`, with `supDist_def`, `bddAbove_range_dist_levelCompact`, `dist_levelCompact_le_supDist`, `supDist_le`, `supDist_nonneg`, `supDist_self`, `supDist_comm`, `supDist_triangle`, and `eq_of_supDist_eq_zero`.
- `FuzzySet.FuzzySupSpace.instMetricSpace`: `MetricSpace (FuzzySupSpace X)` with `dist_eq`, `dist_levelCompact_le_dist`, and `dist_le_of_forall`.
- `FuzzySet.FuzzySupSpace.ofCompact`, `FuzzySet.FuzzySupSpace.isometry_ofCompact`: isometric embedding of `TopologicalSpace.NonemptyCompacts X` into `FuzzySupSpace X`.
- `FuzzySet.FuzzySupSpace.zadehMap`, `FuzzySet.FuzzySupSpace.continuous_zadehMap`, `FuzzySet.FuzzySupSpace.continuous_of_continuous_ofCompact_singleton`: Zadeh extension on `FuzzySupSpace X`, algebraic laws (`toNormal_zadehMap`, `zadehMap_ofCompact`, `zadehMap_id`, `zadehMap_comp`, `zadehMap_iterate`), and equivalence between continuity of $f$ and continuity of $\widehat{f}$ in $d_\infty$.
- `FuzzySet.NormalFuzzySet.exists_levelPartition_dist_lt`: finite partition $0 = \alpha_0 < \alpha_1 < \dots < \alpha_N = 1$ approximating level cuts within $\varepsilon$.
- `FuzzySet.FuzzySupSpace.instCompleteSpace`, `FuzzySet.FuzzySupSpace.not_separableSpace`: completeness of `FuzzySupSpace X` when $X$ is complete, and non-separability whenever $X$ has at least two distinct points.
- `FuzzySet.exists_nontrivial_supDist_pos`, `FuzzySet.exists_nontrivial_continuous_zadehMap_fuzzySupSpace`: `[Nontrivial]` witnesses on $\mathbb{R}$.

**Sources**: [Diamond & Kloeden 1994](https://doi.org/10.1142/2326), *Metric Spaces of Fuzzy Sets: Theory and Applications*


### Coordinate-Set Quotients, Symmetric Powers, and Ganea's Homeomorphism

`PaperLib.Topology.Hyperspace.Ganea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/Ganea.lean) · 83 public theorems · 14 definitions · 1,111 lines

This module develops the coordinate-set quotient $\widetilde{F}_n(X)$ (`TopologicalSpace.CoordSetQuotient X n`) of ordered $n$-tuples $X^n = (\mathrm{Fin}\,n \to X)$ by equality of coordinate sets, its symmetric-power factor map $q_n \colon \mathrm{Sym}^n(X) \to \widetilde{F}_n(X)$ (`Sym.toCoordSetQuotient`), positive-degree coordinate-range and comparison maps $r_n \colon X^n \to \mathrm{Exp}_n(X)$ (`TopologicalSpace.FiniteSubsets.ofFn`), $\Phi_n \colon \widetilde{F}_n(X) \to \mathrm{Exp}_n(X)$ (`TopologicalSpace.CoordSetQuotient.ganeaMap`, with compatibility alias `TopologicalSpace.CoordSetQuotient.toFiniteSubsets`), and $\Psi_n \colon \mathrm{Sym}^n(X) \to \mathrm{Exp}_n(X)$ (`Sym.toFiniteSubsets`), Ganea's homeomorphism $\widetilde{F}_n(X) \simeq_t \mathrm{Exp}_n(X)$ over Hausdorff spaces, global compactness, connectedness, path-connectedness, separability, and Polishness invariants of `TopologicalSpace.FiniteSubsets X n`, low-degree identifications at $n = 2$, multiplicity collapse for $n \ge 3$, and the factorization bridge distinguishing `CoordSetQuotient.ganeaMap` (a bijection $\widetilde{F}_n(X) \xrightarrow{\sim} \mathrm{Exp}_n(X)$) from the exact-cardinality subspace embedding `TopologicalSpace.ExactFiniteSubsets.toFiniteSubsets` ($\mathcal{F}_n(X) \hookrightarrow \mathrm{Exp}_n(X)$, which is not surjective for $n \ge 2$).

**Main declarations**

- `TopologicalSpace.coordSetSetoid`, `TopologicalSpace.CoordSetQuotient`, `TopologicalSpace.CoordSetQuotient.mk`, `Sym.toCoordSetQuotient`, `TopologicalSpace.FiniteSubsets.ofFn`, `TopologicalSpace.CoordSetQuotient.ganeaMap`, `TopologicalSpace.CoordSetQuotient.toFiniteSubsets`, `TopologicalSpace.CoordSetQuotient.equivFiniteSubsets`, `Sym.toFiniteSubsets`: coordinate-set equivalence relation and quotient $\widetilde{F}_n(X)$, symmetric-power factor map, coordinate-range map, descended Ganea comparison bijection (and compatibility alias), and symmetric-power-to-hyperspace map.
- `Sym.isQuotientMap_toCoordSetQuotient`, `TopologicalSpace.FiniteSubsets.continuous_ofFn`, `TopologicalSpace.CoordSetQuotient.continuous_ganeaMap`, `TopologicalSpace.CoordSetQuotient.isOpenMap_ganeaMap`, `TopologicalSpace.CoordSetQuotient.ganeaHomeomorph`, `TopologicalSpace.FiniteSubsets.isQuotientMap_ofFn`, `Sym.isQuotientMap_toFiniteSubsets`: unconditional continuity and quotient properties, Ganea's openness theorem and homeomorphism $\widetilde{F}_n(X) \simeq_t \mathrm{Exp}_n(X)$ over Hausdorff spaces, and quotient presentations of $\mathrm{Exp}_n(X)$.
- `TopologicalSpace.FiniteSubsets.instCompactSpace`, `TopologicalSpace.FiniteSubsets.instPreconnectedSpace`, `TopologicalSpace.FiniteSubsets.instConnectedSpace`, `TopologicalSpace.FiniteSubsets.instPathConnectedSpace`, `TopologicalSpace.FiniteSubsets.instSeparableSpace`, `TopologicalSpace.FiniteSubsets.instPolishSpace`: lifting instances and $1 \le n$ equivalences (`compactSpace_iff`, `preconnectedSpace_iff`, `connectedSpace_iff`, `separableSpace_iff`, `polishSpace_iff`).
- `Sym.toCoordSetQuotient_two_bijective`, `Sym.homeomorphCoordSetQuotientTwo`, `Sym.homeomorphFiniteSubsetsTwo`, `Sym2.homeomorphFiniteSubsetsTwo`, `Sym.not_injective_toCoordSetQuotient`, `Sym.not_injective_toFiniteSubsets`: degree-$2$ homeomorphisms $\mathrm{Sym}^2(X) \simeq_t \widetilde{F}_2(X)$ and (over Hausdorff $X$) $\mathrm{Sym}^2(X) \simeq_t \mathrm{Exp}_2(X) \simeq_t \mathrm{Sym}_2(X)$, contrasted with non-injectivity in degrees $n \ge 3$ over nontrivial carriers.
- `TopologicalSpace.ExactFiniteSubsets.toCoordSetQuotient`, `TopologicalSpace.ExactFiniteSubsets.ganeaMap_toCoordSetQuotient`, `TopologicalSpace.ExactFiniteSubsets.isEmbedding_toCoordSetQuotient`, `TopologicalSpace.ExactFiniteSubsets.not_surjective_toFiniteSubsets`, `TopologicalSpace.ExactFiniteSubsets.not_surjective_toCoordSetQuotient`: factorization of the exact-cardinality embedding `ExactFiniteSubsets.toFiniteSubsets` through `CoordSetQuotient.ganeaMap` and non-surjectivity distinction for $n \ge 2$.

**Sources**: [Illanes & Nadler 1999](https://openalex.org/W572983041), *Hyperspaces: Fundamentals and Recent Advances*; Engelking 1989, *General Topology*; [Ganea 1954](https://doi.org/10.1002/mana.19540110409), *Symmetrische Potenzen topologischer Räume*; [Borsuk & Ulam 1931](https://doi.org/10.1090/s0002-9904-1931-05290-3), *On symmetric products of topological spaces*


### Gap Distance, Strict Inclusion, and Gap Hypertopologies

`PaperLib.Topology.Hyperspace.GapTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/GapTopology.lean) · 91 public theorems · 11 definitions · 1,207 lines

Flags: 1 formalization caveat

This module develops, under standard Lean axioms, the set-to-set gap distance `Metric.gapDist` ($d_{\mathrm{gap}}(A, B) = \inf_{a \in A,\, b \in B} d(a, b)$) and the $\mathcal{S}$-strict inclusion relation `Metric.IsStrictlyIncluded` ($A \ll_{\mathcal{S}} C$) on a pseudometric space $X$, together with the upper, lower, and two-sided $\mathcal{S}$-gap topologies on `TopologicalSpace.NonemptySubsets X` ($\mathcal{P}_0(X)$) and `TopologicalSpace.NonemptyCloseds X` ($\mathrm{CL}(X)$), Beer--Costantini--Levi convergence, coincidence of the lower gap topology with `lowerVietoris`, coincidence of the finite-set and singleton upper gap topologies with `upperWijsman`, and concrete separation witnesses on `ℝ`.

**Main declarations**

- `Metric.gapDist`, `Metric.gapDist_le_dist_of_mem`, `Metric.le_gapDist_iff`, `Metric.gapDist_lt_iff`, `Metric.gapDist_eq_sInf_infDist`, `Metric.gapDist_mono`, `Metric.gapDist_closure`, `Metric.le_gapDist_iff_disjoint_thickening`, `Metric.lt_gapDist_iff_exists_disjoint_thickening`: gap distance between subsets and open-thickening disjointness bridges.
- `Metric.IsStrictlyIncluded`, `Metric.IsStrictlyIncluded.thickening_subset`, `Metric.IsStrictlyIncluded.subset`, `Metric.IsStrictlyIncluded.mono_left`, `Metric.IsStrictlyIncluded.mono_right`, `Metric.IsStrictlyIncluded.mono_family`: finite $\mathcal{S}$-thickening strict inclusion and monotonicity laws.
- `TopologicalSpace.NonemptySubsets.upperGapTopology`, `TopologicalSpace.NonemptySubsets.lowerGapTopology`, `TopologicalSpace.NonemptySubsets.gapTopology`, `TopologicalSpace.NonemptySubsets.upperGapTopology_le_iff_lowerSemicontinuous`, `TopologicalSpace.NonemptySubsets.lowerGapTopology_le_iff_upperSemicontinuous`, `TopologicalSpace.NonemptySubsets.gapTopology_le_iff_continuous`, `TopologicalSpace.NonemptySubsets.gapBasicOpen`, `TopologicalSpace.NonemptySubsets.upperGapBasis`, `TopologicalSpace.NonemptySubsets.isTopologicalBasis_upperGapBasis`, `TopologicalSpace.NonemptySubsets.mem_nhds_upperGapTopology_iff`, `TopologicalSpace.NonemptySubsets.tendsto_upperGapTopology_iff`, `TopologicalSpace.NonemptySubsets.tendsto_upperGapTopology_iff_disjoint_thickening`, `TopologicalSpace.NonemptySubsets.tendsto_lowerGapTopology_iff`, `TopologicalSpace.NonemptySubsets.tendsto_gapTopology_iff`, `TopologicalSpace.NonemptySubsets.upperGapTopology_eq_generateFrom_strictlyIncluded`, `TopologicalSpace.NonemptySubsets.upperGapTopology_le_upperProximalTopology`: gap topologies on $\mathcal{P}_0(X)$, semicontinuity universal properties, positive-radius basis, thickening convergence, and strict-inclusion representation.
- `TopologicalSpace.NonemptyCloseds.upperGapTopology`, `TopologicalSpace.NonemptyCloseds.lowerGapTopology`, `TopologicalSpace.NonemptyCloseds.gapTopology`, `TopologicalSpace.NonemptyCloseds.lowerGapTopology_eq_lowerVietoris`, `TopologicalSpace.NonemptyCloseds.upperGapTopology_singleton_eq_upperWijsman`, `TopologicalSpace.NonemptyCloseds.upperGapTopology_finite_eq_upperWijsman`, `TopologicalSpace.NonemptyCloseds.gapTopology_finite_eq_wijsman`: induced gap topologies on $\mathrm{CL}(X)$, equality of the lower gap and lower Vietoris topologies, and coincidence of the finite-set gap topology with the Wijsman topology.
- `Metric.gapDist_Icc_real`, `Metric.isStrictlyIncluded_Icc_Ioo_real`, `TopologicalSpace.NonemptyCloseds.tendsto_singleton_inv_gapTopology_real`, `TopologicalSpace.NonemptyCloseds.tendsto_pair_zero_succ_gapTopology_bounded_real`, `TopologicalSpace.NonemptyCloseds.not_tendsto_pair_zero_succ_upperGapTopology_univ_real`, `TopologicalSpace.NonemptyCloseds.upperGapTopology_univ_ne_upperGapTopology_bounded_real`, `TopologicalSpace.NonemptyCloseds.not_tendsto_pair_zero_succ_upperVietoris_real`, `TopologicalSpace.NonemptyCloseds.upperGapTopology_finite_ne_upperVietoris_real`: concrete evaluation, convergence, and strict separation witnesses on `ℝ`.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*


### Excess Quasipseudometrics, Hausdorff Hypertopologies, and Vietoris Comparisons

`PaperLib.Topology.Hyperspace.Hausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/Hausdorff.lean) · 69 public theorems · 15 definitions · 860 lines

This module develops the asymmetric extended excess `Metric.excess`, a general quasi-emetric topology constructor `TopologicalSpace.ofQuasiEMetric`, the lower/upper/full Hausdorff hypertopologies on `TopologicalSpace.NonemptyCloseds X` ($\mathrm{CL}(X)$) and `TopologicalSpace.NonemptyCompacts X` ($\mathcal{K}(X)$), the metric hyperspace `Metric.BoundedCloseds X` ($\mathrm{BC}(X)$) of nonempty closed bounded subsets, and the five Vietoris–Hausdorff comparison theorems.

**Main declarations**

- `Metric.excess`, `TopologicalSpace.ofQuasiEMetric`, `TopologicalSpace.NonemptyCloseds.lowerHausdorff`, `TopologicalSpace.NonemptyCloseds.upperHausdorff`, `TopologicalSpace.NonemptyCloseds.hausdorff`, `TopologicalSpace.NonemptyCompacts.lowerHausdorff`, `TopologicalSpace.NonemptyCompacts.upperHausdorff`, `TopologicalSpace.NonemptyCompacts.hausdorff`: extended excess $e(A, B)$, general quasi-emetric topology constructor, and lower/upper/full Hausdorff hypertopologies.
- `Metric.BoundedCloseds`, `Metric.BoundedCloseds.map`, `Metric.BoundedCloseds.lowerHausdorff`, `Metric.BoundedCloseds.upperHausdorff`, `Metric.BoundedCloseds.hausdorff`, `Metric.BoundedCloseds.instMetricSpace`: nonempty closed bounded subsets $\mathrm{BC}(X)$ with Hausdorff metric and split topologies.
- `TopologicalSpace.NonemptyCloseds.lowerHausdorff_le_lowerVietoris`, `TopologicalSpace.NonemptyCloseds.upperVietoris_le_upperHausdorff`, `TopologicalSpace.NonemptyCompacts.lowerHausdorff_eq_lowerVietoris`, `TopologicalSpace.NonemptyCompacts.upperHausdorff_eq_upperVietoris`, `TopologicalSpace.NonemptyCompacts.hausdorff_eq_vietoris`: the five comparison relations between Vietoris and Hausdorff topologies on $\mathrm{CL}(X)$ and $\mathcal{K}(X)$.
- `Metric.BoundedCloseds.nontrivial_real`, `Metric.excess_unitInterval_twoPoint_real`: concrete nontriviality and evaluation witnesses on `ℝ`.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; Engelking 1989, *General Topology*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*


### Hausdorff Metric Continuity, Diameter Lipschitzness, Dilations, and Ball Approximations

`PaperLib.Topology.Hyperspace.HausdorffContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/HausdorffContinuity.lean) · 66 public theorems · 4 definitions · 804 lines

This module develops quantitative Hausdorff-metric and Vietoris-topological continuity on `TopologicalSpace.NonemptyCompacts X` (extending `Mathlib.Topology.MetricSpace.Closeds` and `Mathlib.Topology.MetricSpace.Bounded` while avoiding duplication with `PaperLib.Geometry.Convex.Blaschke`): epsilon-neighborhood characterizations of Hausdorff distance, density of finite nonempty subsets, diameter `2`-Lipschitzness and openness of non-singleton sets, isometric functoriality, scalar dilations, compact closed balls and the diameter-half ball approximation, and concrete `[Nontrivial]` and `ℝ` positive/sharpness witnesses. All results hold unconditionally under standard Lean axioms.

**Main declarations**

- `PaperLib.TopologicalSpace.NonemptyCompacts.hausdorffEDist_ne_top`, `hausdorffDist_lt_iff`, `hausdorffDist_le_iff`, `exists_mem_dist_le_hausdorffDist`, `hausdorffDist_le_iff_exists`, `hausdorffDist_lt_iff_exists`, `dist_lt_iff`, `dist_le_iff`, `exists_mem_dist_le`, `dist_le_iff_exists`, `dist_lt_iff_exists`
- `PaperLib.TopologicalSpace.NonemptyCompacts.ofFinset`, `exists_finset_subset_dist_lt`, `exists_finite_dist_lt`, `denseRange_ofFinset`, `dense_setOf_finite_of_metric`
- `PaperLib.TopologicalSpace.NonemptyCompacts.exists_mem_dist_eq_diam`, `abs_diam_sub_diam_le_hausdorffDist`, `abs_diam_sub_diam_le`, `lipschitzWith_two_diam`, `uniformContinuous_diam`, `continuous_diam`, `diam_pos_iff_nontrivial`, `diam_eq_zero_iff_subsingleton`, `isOpen_setOf_nontrivial`
- `PaperLib.TopologicalSpace.NonemptyCompacts.isometry_map`, `diam_map_isometry`, `smul`, `dist_smul`, `diam_smul`, `tendsto_smul_singleton_zero`, `tendsto_inv_nat_smul_singleton_zero`, `closedBall`, `convex_closedBall`, `dist_closedBall_le`, `lipschitzWith_two_closedBall`, `continuous_closedBall`, `dist_closedBall_diam_half_le`
- `PaperLib.TopologicalSpace.NonemptyCompacts.icc`, `diam_icc`, `exists_dist_pos_and_diam_sup_pos`, `dist_singleton_zero_one_le_one`, `not_dist_singleton_zero_one_lt_one`, `dist_icc_zero_one_zero_three_eq_two`, `abs_diam_singleton_zero_sub_closedBall_one`, `dist_ofFinset_half_icc_zero_one_lt`, `tendsto_inv_nat_smul_icc_zero_two`, `dist_icc_zero_two_closedBall_zero_one`

**Literature-linked results**

- *theorem, exact match* — Finite-set embedding, scalar dilation, closed balls, and compact real intervals in NonemptyCompacts. (4 declarations; Burago, Burago & Ivanov 2001)
- *theorem, exact match* — Hausdorff distance characterization, density of finite subsets in the Hausdorff metric, 2-Lipschitzness of diameter and closed-ball maps, and isometric functoriality. (6 declarations; Burago, Burago & Ivanov 2001; Munkres 2000)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; Munkres 2000, *Topology*; Engelking 1989, *General Topology*


### Hit-and-Miss Hypertopologies on Nonempty Closed and Compact Subsets

`PaperLib.Topology.Hyperspace.HitMissTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/HitMissTopology.lean) · 92 public theorems · 15 definitions · 685 lines

This module equips `TopologicalSpace.NonemptyCloseds X` ($\mathrm{CL}(X)$) and `TopologicalSpace.NonemptyCompacts X` ($\mathcal{K}(X)$) with the lower Vietoris, upper Vietoris, Vietoris, upper Fell, and Fell hypertopologies, induced closed-closure maps `TopologicalSpace.NonemptyCloseds.map`, hit and miss families `hit` and `miss`, Fell basic neighborhood extraction, continuity criteria, and $T_0$/$T_1$ separation theorems.

**Main declarations**

- `TopologicalSpace.NonemptyCloseds.pair`, `TopologicalSpace.NonemptyCloseds.insert`, `TopologicalSpace.NonemptyCloseds.map`, `TopologicalSpace.NonemptyCompacts.toNonemptyCloseds`: $T_1$ pair/insert constructors, the induced map $\widetilde{f}(A) = \overline{f(A)}$, and the canonical inclusion from `NonemptyCompacts X` into `NonemptyCloseds X`.
- `TopologicalSpace.NonemptyCloseds.hit`, `TopologicalSpace.NonemptyCloseds.miss`: hit sets $Q^- = \{A \mid (A \cap Q).\mathrm{Nonempty}\}$ and miss sets $Q^+ = \{A \mid A \subseteq Q\}$ with Boolean duality and preimage laws.
- `TopologicalSpace.NonemptyCloseds.lowerVietoris`, `TopologicalSpace.NonemptyCloseds.upperVietoris`, `TopologicalSpace.NonemptyCloseds.vietoris`, `TopologicalSpace.NonemptyCloseds.upperFell`, `TopologicalSpace.NonemptyCloseds.fell`, `TopologicalSpace.NonemptyCloseds.exists_fellBasic_subset_of_isOpen`, `TopologicalSpace.NonemptyCloseds.t0Space_lowerVietoris`, `TopologicalSpace.NonemptyCloseds.t0Space_upperFell`, `TopologicalSpace.NonemptyCloseds.t0Space_upperVietoris`, `TopologicalSpace.NonemptyCloseds.t1Space_vietoris`, `TopologicalSpace.NonemptyCloseds.t1Space_fell`, `TopologicalSpace.NonemptyCompacts.lowerVietoris`, `TopologicalSpace.NonemptyCompacts.upperVietoris`, `TopologicalSpace.NonemptyCompacts.upperFell`, `TopologicalSpace.NonemptyCompacts.fell`: explicit non-instance hypertopologies, Fell basic neighborhoods, continuity criteria, and $T_0$/$T_1$ separation theorems.
- `TopologicalSpace.NonemptyCloseds.nontrivial_real`, `TopologicalSpace.NonemptyCloseds.unitInterval_hit_and_miss_real`: concrete nontriviality and evaluation witnesses on `ℝ`.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; Engelking 1989, *General Topology*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*; [Fell 1962](https://doi.org/10.1090/s0002-9939-1962-0139135-6), *A Hausdorff Topology for the Closed Subsets of a Locally Compact Non-Hausdorff Space*


### Nonempty Chabauty–Fell Hyperspace, Polish Structure, Kuratowski Limits, and Hausdorff Bridges

`PaperLib.Topology.Hyperspace.NonemptyChabauty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/NonemptyChabauty.lean) · 113 public theorems · 13 definitions · 1,248 lines

This module develops the **nonempty Chabauty–Fell hyperspace** `NonemptyChabautyCloseds Y` ($\mathcal{F}'(Y) = \{F \in 2^Y \mid F \neq \emptyset\}$) of nonempty closed subsets of a topological space `Y`, equipped with the subspace topology inherited from `TopologicalSpace.ChabautyCloseds Y`:

1. **Carrier, order, and canonical embeddings**: defines `TopologicalSpace.NonemptyChabautyCloseds Y` with `SetLike`, `Coe` into `ChabautyCloseds Y`, binary join `SemilatticeSup`, conditional top and nonempty-join structure (`OrderTop`, `SupSet`, `ConditionallyCompletePartialOrderSup` under `[Nonempty Y]`, together with a proof that no `CompleteSemilatticeSup` compatible with inclusion exists on nontrivial $T_1$ spaces because `sSup ∅` would be a bottom element), and canonical constructors `ofClosed`, `singleton`, and `ofNonemptyCompacts` (with `OrderEmbedding` and `Coe`).
2. **Open embedding, local compactness, Polishness, and Borel structure**: proves that `toChabautyCloseds : NonemptyChabautyCloseds Y → ChabautyCloseds Y` is an open embedding onto `chabautyHit Set.univ` (and a closed embedding when `[CompactSpace Y]`), deduces `T2Space`, `LocallyCompactSpace`, `SecondCountableTopology`, `MetrizableSpace`, `PolishSpace` (under `[LocallyCompactSpace Y] [R1Space Y] [SecondCountableTopology Y]`), `BorelSpace` (hence `StandardBorelSpace`), closedness of inclusion, continuity of binary union (`ContinuousSup`), and continuity of `singleton` and `ofNonemptyCompacts` under `[T2Space Y]`.
3. **Kuratowski sequential convergence characterization**: proves `TopologicalSpace.seqSetLimsup_subset_iff_forall_isCompact_disjoint` and `TopologicalSpace.subset_seqSetLiminf_iff_forall_isOpen_inter_nonempty`, yielding `NonemptyChabautyCloseds.tendsto_iff_seqSetLiminf_and_seqSetLimsup` and `NonemptyChabautyCloseds.tendsto_iff_seqSetLiminf_eq_and_seqSetLimsup_eq` over locally compact spaces (in particular locally compact Hausdorff spaces).
4. **Hausdorff distance bridges**: proves `subset_seqSetLiminf_of_tendsto_hausdorffEDist_zero`, `subset_seqSetLiminf_of_tendsto_hausdorffDist_zero` (via `Metric.infDist` and finite `hausdorffEDist` guards), `NonemptyChabautyCloseds.tendsto_of_tendsto_hausdorffEDist_zero`, `NonemptyChabautyCloseds.tendsto_of_tendsto_hausdorffDist_zero`, and the unguarded `NonemptyCompacts` corollary `tendsto_ofNonemptyCompacts_of_tendsto_hausdorffDist_zero`.
5. **Concrete examples on `ℝ` and `ℂ`**: exhibits nontriviality, Polishness, standard Borel structure, and non-compactness on `ℝ` (and Polishness/nontriviality on `ℂ`), the escaping-point sequence `{0, n} → {0}` in `NonemptyChabautyCloseds ℝ` with `hausdorffDist {0, n} {0} = n → ∞`, an alternating example with `seqSetLimsup = F` failing Chabauty convergence, and a `{0}` vs `Set.univ` example demonstrating sharpness of the `hausdorffEDist ≠ ⊤` guard.

**Main declarations**

- `TopologicalSpace.NonemptyChabautyCloseds`, `TopologicalSpace.NonemptyChabautyCloseds.ofClosed`, `TopologicalSpace.NonemptyChabautyCloseds.singleton`, `TopologicalSpace.NonemptyChabautyCloseds.ofNonemptyCompacts`, `TopologicalSpace.NonemptyChabautyCloseds.ofNonemptyCompactsOrderEmbedding`, `TopologicalSpace.NonemptyChabautyCloseds.toChabautyClosedsOrderEmbedding`, `TopologicalSpace.NonemptyChabautyCloseds.isLUB_sSup_of_nonempty`, `TopologicalSpace.NonemptyChabautyCloseds.not_completeSemilatticeSup`
- `TopologicalSpace.NonemptyChabautyCloseds.isOpenEmbedding_toChabautyCloseds`, `TopologicalSpace.NonemptyChabautyCloseds.tendsto_nhds_iff`, `TopologicalSpace.NonemptyChabautyCloseds.instT2Space`, `TopologicalSpace.NonemptyChabautyCloseds.instLocallyCompactSpace`, `TopologicalSpace.NonemptyChabautyCloseds.instSecondCountableTopology`, `TopologicalSpace.NonemptyChabautyCloseds.instMetrizableSpace`, `TopologicalSpace.NonemptyChabautyCloseds.instPolishSpace`, `TopologicalSpace.NonemptyChabautyCloseds.instBorelSpace`, `TopologicalSpace.NonemptyChabautyCloseds.continuous_singleton`, `TopologicalSpace.NonemptyChabautyCloseds.continuous_ofNonemptyCompacts`, `TopologicalSpace.NonemptyChabautyCloseds.homeomorphNonemptyCompacts`
- `TopologicalSpace.subset_seqSetLiminf_iff_forall_isOpen_inter_nonempty`, `TopologicalSpace.seqSetLimsup_subset_iff_forall_isCompact_disjoint`, `TopologicalSpace.NonemptyChabautyCloseds.tendsto_iff_seqSetLiminf_and_seqSetLimsup`, `TopologicalSpace.NonemptyChabautyCloseds.tendsto_iff_seqSetLiminf_eq_and_seqSetLimsup_eq`
- `TopologicalSpace.closure_subset_seqSetLiminf_of_tendsto_hausdorffEDist_zero`, `TopologicalSpace.closure_subset_seqSetLiminf_of_tendsto_hausdorffDist_zero`, `TopologicalSpace.NonemptyChabautyCloseds.tendsto_of_tendsto_hausdorffEDist_zero`, `TopologicalSpace.NonemptyChabautyCloseds.tendsto_of_tendsto_hausdorffDist_zero`, `NonemptyChabautyCloseds.tendsto_ofNonemptyCompacts_of_tendsto_hausdorffDist_zero`
- `TopologicalSpace.NonemptyChabautyCloseds.zeroNatPair`, `TopologicalSpace.NonemptyChabautyCloseds.tendsto_zeroNatPair_and_tendsto_hausdorffDist_atTop`, `TopologicalSpace.NonemptyChabautyCloseds.evenPairOddZero`, `TopologicalSpace.NonemptyChabautyCloseds.not_tendsto_evenPairOddZero`, `TopologicalSpace.NonemptyChabautyCloseds.not_tendsto_singleton_zero_top_real`, `TopologicalSpace.NonemptyChabautyCloseds.not_compactSpace_real`, `TopologicalSpace.NonemptyChabautyCloseds.polishSpace_complex`

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Fell 1962](https://doi.org/10.1090/s0002-9939-1962-0139135-6), *A Hausdorff Topology for the Closed Subsets of a Locally Compact Non-Hausdorff Space*


### Nonempty Closed Hyperspaces in the Vietoris and Fell Topologies

`PaperLib.Topology.Hyperspace.NonemptyCloseds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/NonemptyCloseds.lean) · 73 public theorems · 19 definitions · 835 lines

This module develops the hyperspace `TopologicalSpace.NonemptyCloseds X` ($\mathrm{CL}(X)$) of nonempty closed subsets of a topological space $X$ together with its canonical Vietoris and Fell subspace types `TopologicalSpace.NonemptyCloseds.VietorisSubspace Δ` and `TopologicalSpace.NonemptyCloseds.FellSubspace Δ` for any subfamily $\Delta \subseteq \mathrm{CL}(X)$.

**Main declarations**

- `TopologicalSpace.NonemptyCloseds`: nonempty closed subsets of $X$, with `SetLike`, `PartialOrder`, `SemilatticeSup`, `CanLift`, `toCloseds`, `toChabautyCloseds`, `singleton` (over `T1Space`), `nonempty`, `isClosed`, and `isOpen_compl`.
- `TopologicalSpace.NonemptyCloseds.upper`, `TopologicalSpace.NonemptyCloseds.lower`, `TopologicalSpace.NonemptyCloseds.vietorisBasic`, `TopologicalSpace.NonemptyCloseds.fellBasic`: hit, miss, basic Vietoris, and basic Fell families on `NonemptyCloseds X`.
- `TopologicalSpace.NonemptyCloseds.compacts`, `TopologicalSpace.NonemptyCloseds.finites`, `TopologicalSpace.NonemptyCloseds.convSeqs`: the standard subfamilies $\mathbb{K}(X)$, $\mathbb{F}(X)$, and $\mathbb{CS}(X)$ of $\mathrm{CL}(X)$, with inclusions $\mathbb{F}(X) \subseteq \mathbb{CS}(X) \subseteq \mathbb{K}(X) \subseteq \mathrm{CL}(X)$ and closure under singletons and finite unions.
- `TopologicalSpace.NonemptyCloseds.VietorisSubspace`, `TopologicalSpace.NonemptyCloseds.FellSubspace`: genuine subspace types carrying the induced Vietoris and Chabauty--Fell topologies, with `basicOpen` families, topological basis theorems `VietorisSubspace.isTopologicalBasis_basicOpen` and `FellSubspace.isTopologicalBasis_basicOpen`, and the Hausdorff homeomorphism `VietorisSubspace.compactsHomeomorphNonemptyCompacts`.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; Engelking 1989, *General Topology*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*; [Fell 1962](https://doi.org/10.1090/s0002-9939-1962-0139135-6), *A Hausdorff Topology for the Closed Subsets of a Locally Compact Non-Hausdorff Space*


### Hyperspace of Subcontinua, Whitney Maps, Order Arcs, and Clopen Component Approximation

`PaperLib.Topology.Hyperspace.OrderArc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/OrderArc.lean) · 40 public theorems · 4 definitions · 869 lines

This module develops four interconnected constructions on hyperspaces of compact spaces and compact metric spaces:

1. **Hyperspace of subcontinua (`TopologicalSpace.Subcontinua X`)**: the hyperspace of nonempty compact connected subsets of a topological space `X`, equipped with its `SetLike`, `PartialOrder` (by subset inclusion), induced Vietoris `TopologicalSpace`, induced Hausdorff `MetricSpace` (when `X` is a metric space), singleton embedding `Subcontinua.singleton`, and compactness `Subcontinua.instCompactSpace` over compact Hausdorff spaces via `NonemptyCompacts.isClosed_setOf_isConnected`.
2. **Whitney maps (`TopologicalSpace.IsWhitneyMap`, `NonemptyCompacts.exists_whitneyMap`)**: explicit construction of a `4`-Lipschitz continuous Whitney map `μ : NonemptyCompacts X → ℝ` on any compact metric space `X` satisfying `μ {x} = 0`, `0 ≤ μ A`, and strict monotonicity `A < B → μ A < μ B`, together with its restriction to `Subcontinua X`.
3. **Boundary bumping and the Order Arc Theorem (`Subcontinua.exists_strict_between`, `Subcontinua.exists_orderArc`, `IsContinuum.exists_orderArc`)**: for any compact metric space `X`, strict inclusion `K₁ < K₂` in `Subcontinua X` admits a strictly intermediate subcontinuum `M` (`K₁ < M < K₂`) by compact-Hausdorff Šura-Bura clopen separation; combining this with Zorn's lemma, closedness of maximal chains in `Subcontinua X`, and a Whitney map yields a continuous inclusion-monotone order arc `κ : unitInterval → Subcontinua X` from `Subcontinua.singleton a` to `A` for every `A : Subcontinua X` and `a ∈ A`.
4. **Countable decreasing clopen approximation of connected components (`TopologicalSpace.exists_antitone_isClopen_iInter_eq_connectedComponent`)**: in any compact metric space `X`, every connected component `connectedComponent x` is the intersection of a decreasing sequence of clopen subsets of `X`.

**Main definitions**

- `TopologicalSpace.Subcontinua`: the hyperspace of subcontinua (nonempty compact connected subsets) of `X`, with `SetLike`, `PartialOrder`, `Subcontinua.instTopologicalSpace`, `Subcontinua.instMetricSpace`, `Subcontinua.ofIsContinuum`, and `Subcontinua.singleton`.
- `TopologicalSpace.IsWhitneyMap`: Whitney map predicate on `NonemptyCompacts X` (continuous, vanishing on singletons, strictly monotone under strict inclusion).

**Main results**

- `TopologicalSpace.Subcontinua.isClosedEmbedding_toNonemptyCompacts`, `TopologicalSpace.Subcontinua.instCompactSpace`, `TopologicalSpace.Subcontinua.continuous_singleton`, `TopologicalSpace.Subcontinua.isometry_toNonemptyCompacts`, `TopologicalSpace.Subcontinua.isometry_singleton`: closedness, compactness, topological embedding, and Hausdorff-metric isometry properties of `Subcontinua X` and `Subcontinua.singleton`.
- `TopologicalSpace.IsWhitneyMap.nonneg`, `TopologicalSpace.NonemptyCompacts.exists_whitneyMap`, `TopologicalSpace.Subcontinua.exists_strictMono_continuous`: nonnegativity and existence of a `4`-Lipschitz Whitney map on `NonemptyCompacts X` and its restriction to `Subcontinua X` for any compact metric space `X`.
- `TopologicalSpace.Subcontinua.exists_strict_between`: intermediate-subcontinuum / boundary-bumping theorem (`K₁ < K₂ → ∃ M, K₁ < M ∧ M < K₂`) in compact metric spaces.
- `TopologicalSpace.Subcontinua.exists_orderArc_between`, `TopologicalSpace.Subcontinua.exists_orderArc`, `TopologicalSpace.NonemptyCompacts.exists_orderArc`, `TopologicalSpace.IsContinuum.exists_orderArc`: the Order Arc Theorem in compact metric spaces.
- `TopologicalSpace.exists_antitone_isClopen_iInter_eq_connectedComponent`: countable decreasing clopen approximation of connected components in compact metric spaces.
- `TopologicalSpace.NonemptyCompacts.not_exists_orderArc_twoPointReal`: counterexample showing no continuous order arc through connected compacta joins `{0}` to `{0, 1} ⊆ ℝ`.

**Sources**: [Illanes & Nadler 1999](https://openalex.org/W572983041), *Hyperspaces: Fundamentals and Recent Advances*; [Kuratowski 1968](https://doi.org/10.1016/c2013-0-11023-9), *Topology. Vol. II*; [Whitney 1933](https://doi.org/10.2307/1968202), *Regular Families of Curves*; [Kelley 1942](https://doi.org/10.1090/s0002-9947-1942-0006505-8), *Hyperspaces of a Continuum*


### Hyperspaces of Partial Continuous Maps and Partial Homeomorphisms

`PaperLib.Topology.Hyperspace.PartialMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/PartialMap.lean) · 82 public theorems · 18 definitions · 1,164 lines

This module formalizes Kuratowski's hyperspaces $P(X, Y)$ (`TopologicalSpace.CompactPartialMap`) of partial continuous maps with nonempty compact domain and $H_p(X, Y)$ (`TopologicalSpace.CompactPartialHomeo`) of partial homeomorphisms between compact subsets, equipped with the Vietoris topologies induced by their graphs in `TopologicalSpace.NonemptyCompacts (X × Y)`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TopologicalSpace.CompactPartialMap`: partial continuous maps $f$ with single-valued nonempty compact graph in $X \times Y$, equipped with `CompactPartialMap.instTopologicalSpace`, projections `dom` and `cod`, guarded evaluation `apply` on `f.dom`, `toContinuousMap`, and `ofContinuous`.
- `TopologicalSpace.CompactPartialHomeo`: partial homeomorphisms $h$ with injective nonempty compact graph, equipped with `CompactPartialHomeo.instTopologicalSpace`, involutive inversion `symm` / `symmHomeomorph`, induced homeomorphism `toHomeomorph : h.dom ≃ₜ h.cod`, and embeddings `ofHomeomorph` and `ofGlobalHomeomorph`.
- `TopologicalSpace.constZeroUnitInterval`, `TopologicalSpace.twoPointVerticalUnitInterval`: canonical separation witnesses on `unitInterval`.

**Main results**

- `TopologicalSpace.CompactPartialMap.isEmbedding_graph`, `TopologicalSpace.CompactPartialMap.continuous_dom`, `TopologicalSpace.CompactPartialMap.continuous_cod`, `TopologicalSpace.CompactPartialMap.continuous_apply`, `TopologicalSpace.CompactPartialMap.ofContinuous_toContinuousMap`: graph embedding, continuity of domain/codomain projections and evaluation over Hausdorff domains, and round-trip reconstruction.
- `TopologicalSpace.CompactPartialMap.isGδ_range_graph`, `TopologicalSpace.CompactPartialMap.instPolishSpace`, `TopologicalSpace.CompactPartialMap.polishSpace_of_compact_t2_secondCountable`: $G_\delta$ locus and Polishness of `CompactPartialMap X Y`.
- `TopologicalSpace.CompactPartialMap.tendsto_dom_of_tendsto`, `TopologicalSpace.CompactPartialMap.tendsto_apply_of_tendsto`, `TopologicalSpace.CompactPartialMap.tendsto_iff_tendsto_dom_and_apply`: Kuratowski's continuous convergence and sequential convergence equivalence on `CompactPartialMap X Y`.
- `TopologicalSpace.CompactPartialHomeo.isEmbedding_toCompactPartialMap`, `TopologicalSpace.CompactPartialHomeo.isGδ_range_toCompactPartialMap`, `TopologicalSpace.CompactPartialHomeo.instPolishSpace`, `TopologicalSpace.CompactPartialHomeo.polishSpace_of_compact_t2_secondCountable`: embedding into `CompactPartialMap X Y`, $G_\delta$ locus, and Polishness of `CompactPartialHomeo X Y`.
- `TopologicalSpace.CompactPartialHomeo.range_ofHomeomorph`, `TopologicalSpace.CompactPartialHomeo.isClosed_range_ofHomeomorph`, `TopologicalSpace.CompactPartialHomeo.isClosedEmbedding_ofHomeomorph`, `TopologicalSpace.CompactPartialHomeo.isClosedEmbedding_ofGlobalHomeomorph`, `TopologicalSpace.CompactPartialHomeo.isClosed_setOf_dom_eq_cod_and_mem`, `TopologicalSpace.CompactPartialHomeo.polishSpace_setOf_dom_eq_cod_and_mem`, `TopologicalSpace.CompactPartialHomeo.polishSpace_setOf_dom_eq_cod_and_mem_of_compact_t2`: closed embeddings of homeomorphism spaces and closed/Polish self-conjugacy loci.
- `TopologicalSpace.isClosedEmbedding_ofGlobalHomeomorph_unitInterval`, `TopologicalSpace.constZeroUnitInterval_notMem_range_toCompactPartialMap`, `TopologicalSpace.twoPointVerticalUnitInterval_notMem_range_graph`: positive embedding and strict separation witnesses on `unitInterval`.

**Sources**: [Kuratowski 1968](https://doi.org/10.1016/c2013-0-11023-9), *Topology. Vol. II*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; Engelking 1989, *General Topology*


### Metrizability, Polish Hyperspaces, and Coanalyticity of Countable Hyperspaces

`PaperLib.Topology.Hyperspace.Polish` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/Polish.lean) · 51 public theorems · 2 definitions · 734 lines

This module establishes the metrizability, complete metrizability, and Polishness equivalences for Mathlib's Vietoris compact hyperspaces `TopologicalSpace.Compacts X` and `TopologicalSpace.NonemptyCompacts X`, introduces coanalytic subsets (`MeasureTheory.CoanalyticSet`) and coanalytic topological spaces (`CoanalyticSpace`) together with their closure laws, Lusin Borel separation and Suslin Borel criteria, and Hilbert cube embedding characterization, and proves that the compact hyperspaces of every countable metrizable space (in particular $\mathbb{Q}$) are coanalytic spaces.

**Main declarations**

- `TopologicalSpace.Compacts.instPseudoMetrizableSpace`, `TopologicalSpace.NonemptyCompacts.instPseudoMetrizableSpace`, `TopologicalSpace.Compacts.pseudoMetrizableSpace_iff`, `TopologicalSpace.NonemptyCompacts.pseudoMetrizableSpace_iff`, `TopologicalSpace.Compacts.instMetrizableSpace`, `TopologicalSpace.NonemptyCompacts.instMetrizableSpace`, `TopologicalSpace.Compacts.metrizableSpace_iff`, `TopologicalSpace.NonemptyCompacts.metrizableSpace_iff`, `TopologicalSpace.Compacts.instIsCompletelyMetrizableSpace`, `TopologicalSpace.NonemptyCompacts.instIsCompletelyMetrizableSpace`, `TopologicalSpace.Compacts.isCompletelyMetrizableSpace_iff`, `TopologicalSpace.NonemptyCompacts.isCompletelyMetrizableSpace_iff`, `TopologicalSpace.Compacts.instPolishSpace`, `TopologicalSpace.NonemptyCompacts.instPolishSpace`, `TopologicalSpace.Compacts.polishSpace_iff`, `TopologicalSpace.NonemptyCompacts.polishSpace_iff`: exact equivalences between pseudometrizability, metrizability, complete metrizability, and Polishness of $X$, `Compacts X`, and `NonemptyCompacts X`, with specializations to compact Hausdorff second-countable spaces and `TopologicalSpace.HilbertCube`.
- `MeasureTheory.CoanalyticSet`: coanalytic subsets $C \subseteq X$ (subsets whose complement $C^{\mathrm{c}}$ is `MeasureTheory.AnalyticSet`), with countable and binary intersection/union closure laws, continuous preimages from Polish spaces into Hausdorff spaces, Borel-set bridges, Lusin Borel separation (`MeasureTheory.AnalyticSet.exists_measurableSet_separating`), and Suslin's Borel criterion (`MeasureTheory.AnalyticSet.measurableSet_of_coanalyticSet`, `MeasureTheory.measurableSet_iff_analyticSet_and_coanalyticSet`).
- `CoanalyticSpace`, `coanalyticSpace_iff`, `coanalyticSpace_iff_exists_embedding_hilbertCube`: topological spaces admitting a topological embedding with coanalytic range into a Polish space (equivalently into `TopologicalSpace.HilbertCube`), together with Polish-to-coanalytic lifting, second-countability, separability, metrizability, homeomorphism invariance, and binary products.
- `TopologicalSpace.Compacts.coanalyticSet_range_map_of_countable`, `TopologicalSpace.NonemptyCompacts.coanalyticSet_range_map_of_countable`, `TopologicalSpace.Compacts.coanalyticSpace_of_countable_metrizable`, `TopologicalSpace.NonemptyCompacts.coanalyticSpace_of_countable_metrizable`, `TopologicalSpace.Compacts.instCoanalyticSpaceRat`, `TopologicalSpace.NonemptyCompacts.instCoanalyticSpaceRat`, `TopologicalSpace.coanalyticSpace_compacts_rat_prod_hilbertCube`: coanalyticity of pushforward ranges and Vietoris compact hyperspaces of countable metrizable spaces, with explicit instances and product corollaries for $\mathbb{Q}$.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kuratowski 1966](https://doi.org/10.1016/c2013-0-11022-7), *Topology. Vol. I*; Engelking 1989, *General Topology*; [Hurewicz 1930](https://doi.org/10.4064/fm-15-1-4-17), *Zur Theorie der analytischen Mengen*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*


### The Upper Fell and Upper Vietoris Topologies on Closed Subsets

`PaperLib.Topology.Hyperspace.UpperFell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/UpperFell.lean) · 27 public theorems · 4 definitions · 504 lines

This module develops the **upper Fell topology** (co-compact / upper Chabauty–Fell topology) and the **upper Vietoris topology** on the hyperspace `TopologicalSpace.ChabautyCloseds Y` ($2^Y$) of closed subsets of a topological space `Y`, together with interior and frontier formulas for hit sets, countable decreasing intersections of compact hit sets, closedness of the subsingleton locus, filter convergence to `⊥` and singletons, and equality of Borel $\sigma$-algebras on locally compact second-countable Hausdorff spaces.

**Main declarations**

- `TopologicalSpace.ChabautyCloseds.upperFellSubbasis`, `TopologicalSpace.ChabautyCloseds.upperFellTopology`, `TopologicalSpace.ChabautyCloseds.fellTopology_le_upperFellTopology`, `TopologicalSpace.ChabautyCloseds.isTopologicalBasis_upperFellSubbasis`, `TopologicalSpace.ChabautyCloseds.isClosed_upperFell_iff`: subbasis of compact miss sets, upper Fell topology, coarseness relative to the Fell topology, topological basis property, and closed-set characterization via compact hit intersections.
- `TopologicalSpace.ChabautyCloseds.upperVietorisSubbasis`, `TopologicalSpace.ChabautyCloseds.upperVietorisTopology`, `TopologicalSpace.ChabautyCloseds.isTopologicalBasis_upperVietorisSubbasis`, `TopologicalSpace.ChabautyCloseds.isClosed_upperVietoris_iff`, `TopologicalSpace.ChabautyCloseds.upperVietorisTopology_le_upperFellTopology`, `TopologicalSpace.ChabautyCloseds.upperVietorisTopology_eq_upperFellTopology`: upper Vietoris topology generated by closed miss sets, basis property, closed-set characterization, and comparison with the upper Fell topology.
- `TopologicalSpace.ChabautyCloseds.interior_chabautyHit`, `TopologicalSpace.ChabautyCloseds.frontier_chabautyHit`, `TopologicalSpace.ChabautyCloseds.frontier_chabautyHit_eq`, `TopologicalSpace.ChabautyCloseds.iInter_chabautyHit_of_antitone_isCompact`, `TopologicalSpace.ChabautyCloseds.isClosed_subsingleton`: interior and boundary of hit sets in Hausdorff spaces, continuity of `chabautyHit` along antitone sequences of compact sets, and closedness of the subsingleton locus.
- `TopologicalSpace.ChabautyCloseds.tendsto_bot_iff_tendsto_upperFell`, `TopologicalSpace.ChabautyCloseds.tendsto_singleton_of_tendsto_upperFell`, `TopologicalSpace.ChabautyCloseds.borel_fell_eq_borel_upperFell`, `TopologicalSpace.ChabautyCloseds.borel_fell_eq_generateFrom_upperVietorisSubbasis`, `TopologicalSpace.ChabautyCloseds.borel_fell_eq_borel_upperVietoris`: equivalence of Fell and upper Fell convergence at `⊥` and at singletons under compact containment, and coincidence of Borel $\sigma$-algebras.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Fell 1962](https://doi.org/10.1090/s0002-9939-1962-0139135-6), *A Hausdorff Topology for the Closed Subsets of a Locally Compact Non-Hausdorff Space*


### Vietoris Hit-and-Miss Calculus, Bases, Lattices, and Incidence

`PaperLib.Topology.Hyperspace.Vietoris` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/Vietoris.lean) · 156 public theorems · 18 definitions · 1,139 lines

This module develops the set-theoretic hit-and-miss calculus of upper, lower, basic, and split Vietoris families on `Set (Set X)` together with their restriction, lattice, decomposition, basis, functoriality, pushforward-density, and Hausdorff incidence / singleton characterizations on Mathlib's canonical hyperspaces `TopologicalSpace.Compacts X` and `TopologicalSpace.NonemptyCompacts X` (extending `Mathlib.Topology.Sets.VietorisTopology` and `TauCeti.Topology.Sets.Compacts`).

**Main declarations**

- `Set.vietorisUpper`, `Set.vietorisLower`, `Set.vietorisBasic`, `Set.vietorisBasic_zero`, `Set.vietorisSplit`, `Set.vietorisSplit_zero`, `Set.vietorisSplit_univ_singleton`: set-theoretic upper ($\mathcal{V}^+(U)$), lower ($\mathcal{V}^-(U)$), basic ($\langle U_1, \dots, U_k \rangle$), and split ($\langle U_0; U_1, \dots, U_k \rangle$) Vietoris families on `Set (Set X)`, with complementation duality, lattice laws, `Fin.append` split intersections, refinement inclusion, and `Set.image` / `Set.singleton` preimage formulas (`Set.preimage_singleton_vietorisSplit`, `Set.preimage_singleton_vietorisBasic_of_pos`, `Set.preimage_singleton_vietorisBasic_zero`).
- `TopologicalSpace.Compacts.instCompleteLattice`, `TopologicalSpace.Compacts.coe_sSup`, `TopologicalSpace.Compacts.coe_sInf`, `TopologicalSpace.Compacts.homeomorphSumNonemptyCompacts`: complete lattice structure on `Compacts X` for compact Hausdorff `X` and the clopen sum decomposition `PUnit ⊕ NonemptyCompacts X ≃ₜ Compacts X` for arbitrary topological spaces `X`.
- `TopologicalSpace.Compacts.vietorisUpper`, `TopologicalSpace.Compacts.vietorisLower`, `TopologicalSpace.Compacts.vietorisBasicOpen`, `TopologicalSpace.Compacts.vietorisSplitBasis`, `TopologicalSpace.Compacts.isTopologicalBasis_vietorisSplitBasis`: indexed Vietoris upper, lower, and split basic sets and the `Fin`-indexed split topological basis on `Compacts X`.
- `TopologicalSpace.NonemptyCompacts.vietorisUpper`, `TopologicalSpace.NonemptyCompacts.vietorisLower`, `TopologicalSpace.NonemptyCompacts.vietorisBasic`, `TopologicalSpace.NonemptyCompacts.vietorisUpper_eq_vietorisBasic`, `TopologicalSpace.NonemptyCompacts.vietorisLower_eq_vietorisBasic`, `TopologicalSpace.NonemptyCompacts.preimage_toCompacts_vietorisBasicOpen_eq_cons`, `TopologicalSpace.NonemptyCompacts.vietorisBasic_inter`, `TopologicalSpace.NonemptyCompacts.vietorisBasicBasis`, `TopologicalSpace.NonemptyCompacts.isTopologicalBasis_vietorisBasicBasis`: indexed Vietoris sets, restriction/intersection laws, and `Fin`-indexed (`1 ≤ k`) basis on `NonemptyCompacts X`.
- `TopologicalSpace.Compacts.mapHomeomorph`, `TopologicalSpace.NonemptyCompacts.equiv`, `TopologicalSpace.NonemptyCompacts.mapHomeomorph`, `TopologicalSpace.Compacts.denseRange_map_iff`, `TopologicalSpace.NonemptyCompacts.denseRange_map_iff`: functorial homeomorphisms induced by `X ≃ₜ Y`, pushforward preimage/range formulas, and two-way pushforward density equivalences.
- `TopologicalSpace.Compacts.incidenceSet`, `TopologicalSpace.NonemptyCompacts.incidenceSet`, `TopologicalSpace.Compacts.isClosed_incidenceSet_iff`, `TopologicalSpace.Compacts.isClosed_incidenceSet_swap_iff`, `TopologicalSpace.NonemptyCompacts.isClosed_incidenceSet_iff`, `TopologicalSpace.NonemptyCompacts.isClosed_incidenceSet_swap_iff`, `TopologicalSpace.Compacts.isClosed_range_singleton_iff`, `TopologicalSpace.Compacts.isClosedEmbedding_singleton_iff`, `TopologicalSpace.NonemptyCompacts.isClosed_range_singleton_iff`, `TopologicalSpace.NonemptyCompacts.isClosedEmbedding_singleton_iff`, `TopologicalSpace.Compacts.tfae_t2Space`: incidence relations and `T2Space X` equivalences.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; Engelking 1989, *General Topology*; [Illanes & Nadler 1999](https://openalex.org/W572983041), *Hyperspaces: Fundamentals and Recent Advances*; [Vietoris 1922](https://doi.org/10.1007/bf01696886), *Bereiche zweiter Ordnung*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*


### The Full Vietoris Hyperspace of Nonempty Closed Subsets

`PaperLib.Topology.Hyperspace.VietorisCloseds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/VietorisCloseds.lean) · 70 public theorems · 10 definitions · 787 lines

This module develops, under standard Lean axioms, the topological theory of Vietoris subspaces `TopologicalSpace.NonemptyCloseds.VietorisSubspace Δ` and the full Vietoris hyperspace `TopologicalSpace.VietorisCloseds X` ($\exp X = (\mathrm{CL}(X), \mathbf{V})$, defined as the canonical `VietorisSubspace` over `Set.univ : Set (NonemptyCloseds X)`):

1. **Subspace embedding, hit-and-miss sets, filter convergence, and separation on `VietorisSubspace Δ`**: order structure by inclusion, embedding of the carrier coercion into `TopologicalSpace.vietoris X` (`VietorisSubspace.isEmbedding_coe`), upper, lower, and split Vietoris open/closed families (`upperOpen`, `lowerOpen`, `splitOpen`), neighborhood and filter convergence characterizations (`VietorisSubspace.mem_nhds_iff`, `VietorisSubspace.tendsto_iff`), subfamily inclusion embeddings (`VietorisSubspace.isEmbedding_inclusion`), $T_0$ separation over $T_1$ spaces (`VietorisSubspace.instT0Space`), and Hausdorff separation over regular spaces (`VietorisSubspace.instT2Space`).
2. **Lattice, order-top, and subspace identification on `VietorisCloseds X`**: canonical constructor `VietorisCloseds.ofNonemptyCloseds`, order isomorphism `VietorisCloseds.orderIsoNonemptyCloseds`, subtype homeomorphism `VietorisCloseds.subspaceHomeomorph`, continuous binary-union join-semilattice (`VietorisCloseds.instSemilatticeSup`, `VietorisCloseds.instContinuousSup`), and top/inhabited structure (`VietorisCloseds.instOrderTop`, `VietorisCloseds.instInhabited`).
3. **Singletons, finite subsets, density, and $T_2 \iff \text{Regular}$ on `VietorisCloseds X`**: closed singletons (`VietorisCloseds.singleton`) with topological and closed embedding theorems (`isEmbedding_singleton`, `isClosedEmbedding_singleton`), finite nonempty subsets (`VietorisCloseds.finset`), isolated finite sets of isolated points (`isOpen_singleton_finset_of_forall_isOpen_singleton`), density of finite subsets over $T_1$ spaces (`dense_setOfPred_finite`), and the $T_1$ equivalence `T2Space (VietorisCloseds X) ↔ RegularSpace X` (`VietorisCloseds.t2Space_iff`).
4. **Concrete witnesses on `ℕ` and `ℝ`**: isolated finite subsets of `ℕ`, non-isolated top element `⊤` on `ℕ`, non-discreteness of `VietorisCloseds ℕ`, Hausdorffness on `ℕ` and `ℝ`, and Vietoris convergence $[0, 1/(n+1)] \to \{0\}$ in `VietorisCloseds ℝ`.

**Main declarations**

- `TopologicalSpace.NonemptyCloseds.VietorisSubspace.isEmbedding_coe`, `TopologicalSpace.NonemptyCloseds.VietorisSubspace.upperOpen`, `TopologicalSpace.NonemptyCloseds.VietorisSubspace.lowerOpen`, `TopologicalSpace.NonemptyCloseds.VietorisSubspace.splitOpen`, `TopologicalSpace.NonemptyCloseds.VietorisSubspace.isTopologicalBasis_splitOpen`, `TopologicalSpace.NonemptyCloseds.VietorisSubspace.mem_nhds_iff`, `TopologicalSpace.NonemptyCloseds.VietorisSubspace.tendsto_iff`, `TopologicalSpace.NonemptyCloseds.VietorisSubspace.isEmbedding_inclusion`, `TopologicalSpace.NonemptyCloseds.VietorisSubspace.instT0Space`, `TopologicalSpace.NonemptyCloseds.VietorisSubspace.instT2Space`
- `TopologicalSpace.VietorisCloseds`, `TopologicalSpace.VietorisCloseds.ofNonemptyCloseds`, `TopologicalSpace.VietorisCloseds.orderIsoNonemptyCloseds`, `TopologicalSpace.VietorisCloseds.subspaceHomeomorph`, `TopologicalSpace.VietorisCloseds.instSemilatticeSup`, `TopologicalSpace.VietorisCloseds.instContinuousSup`, `TopologicalSpace.VietorisCloseds.instOrderTop`, `TopologicalSpace.VietorisCloseds.instInhabited`
- `TopologicalSpace.VietorisCloseds.singleton`, `TopologicalSpace.VietorisCloseds.isEmbedding_singleton`, `TopologicalSpace.VietorisCloseds.isClosedEmbedding_singleton`, `TopologicalSpace.VietorisCloseds.finset`, `TopologicalSpace.VietorisCloseds.isOpen_singleton_finset_of_forall_isOpen_singleton`, `TopologicalSpace.VietorisCloseds.dense_setOfPred_finite`, `TopologicalSpace.VietorisCloseds.t2Space_iff`
- `TopologicalSpace.VietorisCloseds.isOpen_singleton_finset_nat`, `TopologicalSpace.VietorisCloseds.discreteTopology_finiteSubsets_nat`, `TopologicalSpace.VietorisCloseds.not_isOpen_singleton_top_nat`, `TopologicalSpace.VietorisCloseds.not_discreteTopology_nat`, `TopologicalSpace.VietorisCloseds.t2Space_nat`, `TopologicalSpace.VietorisCloseds.t2Space_real`, `TopologicalSpace.VietorisCloseds.tendsto_Icc_inv_singleton_zero`

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; Engelking 1989, *General Topology*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*


### Closures, Interiors, and Boundaries of Vietoris Sets

`PaperLib.Topology.Hyperspace.VietorisClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/VietorisClosure.lean) · 32 public theorems · 0 definitions · 609 lines

This module develops closedness, closure, interior, and frontier characterizations for upper, lower, and basic Vietoris families on `TopologicalSpace.Compacts X` and `TopologicalSpace.NonemptyCompacts X` for an arbitrary topological space $X$ (with no separation, compactness, or metric assumptions), extending `PaperLib.Topology.Hyperspace.Vietoris`.

**Main declarations**

- `TopologicalSpace.Compacts.isClosed_vietorisBasicOpen`, `TopologicalSpace.Compacts.closure_vietorisUpper`, `TopologicalSpace.Compacts.closure_vietorisLower`, `TopologicalSpace.Compacts.closure_vietorisBasicOpen`, `TopologicalSpace.Compacts.closure_vietorisBasicOpen_of_subset`, `TopologicalSpace.Compacts.interior_vietorisUpper`, `TopologicalSpace.Compacts.interior_vietorisLower`, `TopologicalSpace.Compacts.interior_vietorisBasicOpen`, `TopologicalSpace.Compacts.frontier_vietorisUpper`, `TopologicalSpace.Compacts.frontier_vietorisLower`, `TopologicalSpace.Compacts.frontier_vietorisBasicOpen`: closedness, closure, interior, and frontier formulas for upper, lower, and split basic Vietoris sets on `Compacts X`.
- `TopologicalSpace.NonemptyCompacts.vietorisBasic_eq_inter`, `TopologicalSpace.NonemptyCompacts.vietorisBasic_zero`, `TopologicalSpace.NonemptyCompacts.vietorisBasic_mono`, `TopologicalSpace.NonemptyCompacts.isClosed_vietorisBasic`, `TopologicalSpace.NonemptyCompacts.closure_vietorisBasic`, `TopologicalSpace.NonemptyCompacts.closure_vietorisUpper`, `TopologicalSpace.NonemptyCompacts.closure_vietorisLower`, `TopologicalSpace.NonemptyCompacts.interior_vietorisUpper`, `TopologicalSpace.NonemptyCompacts.interior_vietorisLower`, `TopologicalSpace.NonemptyCompacts.interior_vietorisBasic`, `TopologicalSpace.NonemptyCompacts.frontier_vietorisUpper`, `TopologicalSpace.NonemptyCompacts.frontier_vietorisLower`, `TopologicalSpace.NonemptyCompacts.frontier_vietorisBasic`, `TopologicalSpace.NonemptyCompacts.frontier_vietorisBasic_of_isOpen`: closedness, closure, interior, and frontier identities for upper, lower, and basic Vietoris sets on `NonemptyCompacts X`.
- `TopologicalSpace.NonemptyCompacts.exists_mem_closure_sdiff_of_mem_closure_sdiff_vietorisBasic`, `TopologicalSpace.NonemptyCompacts.exists_mem_frontier_of_mem_frontier_vietorisBasic`: boundary-element extraction theorems showing that any compactum in `closure (vietorisBasic U) \ vietorisBasic U` (respectively, `frontier (vietorisBasic U)`) contains a point lying in `closure (U j) \ U j` (respectively, `frontier (U j)`) for some index $j$.
- `TopologicalSpace.NonemptyCompacts.closure_vietorisBasic_Ioo_real`, `TopologicalSpace.NonemptyCompacts.mem_frontier_vietorisBasic_Ioo_real`, `TopologicalSpace.NonemptyCompacts.not_interior_vietorisBasic_eq_interior_real`, `TopologicalSpace.NonemptyCompacts.exists_mem_frontier_and_notMem_frontier_vietorisBasic_real`, `TopologicalSpace.Compacts.closure_vietorisBasicOpen_ne_real`: concrete non-vacuity and sharpness witnesses on `ℝ`.

**Sources**: Engelking 1989, *General Topology*; [Illanes & Nadler 1999](https://openalex.org/W572983041), *Hyperspaces: Fundamentals and Recent Advances*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*


### Wijsman Hypertopology, Full Fell Topology, and Painlevé–Kuratowski Convergence

`PaperLib.Topology.Hyperspace.Wijsman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Hyperspace/Wijsman.lean) · 21 public theorems · 6 definitions · 473 lines

This module develops the Wijsman hypertopology $\tau_W$ on `TopologicalSpace.NonemptyCloseds M` for any pseudometric space $(M, d)$, together with the full Fell topology $\tau_F$ and Painlevé–Kuratowski convergence topology $\tau_K$ on `TopologicalSpace.Closeds X`.

**Main declarations**

- `PaperLib.TopologicalSpace.NonemptyCloseds.wijsman`: the Wijsman topology on `NonemptyCloseds M`, defined as the initial topology of the point-to-set distance maps $A \mapsto d(x, A)$ for $x \in M$.
- `PaperLib.TopologicalSpace.NonemptyCloseds.tendsto_wijsman_iff`, `PaperLib.TopologicalSpace.NonemptyCloseds.continuous_wijsman_iff`, `PaperLib.TopologicalSpace.NonemptyCloseds.isOpen_wijsman_infDist_lt`, `PaperLib.TopologicalSpace.NonemptyCloseds.isOpen_wijsman_lt_infDist`, `PaperLib.TopologicalSpace.NonemptyCloseds.isOpen_wijsman_hit`, `PaperLib.TopologicalSpace.NonemptyCloseds.isOpen_wijsman_miss_compl`: neighborhood, continuity, and hit/miss openness criteria for `NonemptyCloseds.wijsman`.
- `PaperLib.TopologicalSpace.NonemptyCloseds.wijsman_le_fell`: on every pseudometric space, every Fell-open subset of `NonemptyCloseds M` is Wijsman-open.
- `PaperLib.TopologicalSpace.Closeds.fell`, `PaperLib.TopologicalSpace.Closeds.fell_eq_induced_toCloseds`: the Fell topology on the full closed hyperspace `Closeds X` (including $\emptyset$) and its restriction to `NonemptyCloseds X`.
- `PaperLib.TopologicalSpace.Closeds.IsPainleveKuratowskiLimit`, `PaperLib.TopologicalSpace.Closeds.painleveKuratowskiTopology`, `PaperLib.TopologicalSpace.Closeds.painleveKuratowskiTopology_le_fell`: Painlevé–Kuratowski filter convergence and its associated filter/net topology $\tau_K$, which is finer than `Closeds.fell`.

**Sources**: [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Wijsman 1966](https://doi.org/10.1090/s0002-9947-1966-0196599-8), *Convergence of Sequences of Convex Sets, Cones and Functions. II*; [Fell 1962](https://doi.org/10.1090/s0002-9939-1962-0139135-6), *A Hausdorff Topology for the Closed Subsets of a Locally Compact Non-Hausdorff Space*; [Lowen & Sioen 1996](https://doi.org/10.1016/0166-8641(95)00096-8), *The Wijsman and Attouch-Wets topologies on hyperspaces revisited*


