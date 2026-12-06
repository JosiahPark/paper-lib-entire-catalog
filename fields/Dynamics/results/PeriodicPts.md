# Periodic Pts

Area `PaperLib.Dynamics.PeriodicPts` of DeepMind's PaperLib: 20 modules, 804 public theorems, 120 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CircleOrbit` | 40 | Circle Orbit Homeomorphisms and Trajectory Averaging |
| `CompactIterateStability` | 39 | $C^0$-Perturbation Balls and Uniform Iterate Stability on Compact Sets |
| `EpsteinPeriodicFlow` | 23 | Epstein's Periodic Flow Theorem on Compact Three-Manifolds |
| `FiniteFunctionalGraph` | 84 | Finite Functional Graphs, Rooted-Tree Basins, and Component Cycle-Tree Decompositions |
| `FlowPeriod` | 72 | Flow Periods and Minimal Positive Periods |
| `FurstenbergReturn` | 25 | Furstenberg Return Times on Finite Functional Graphs |
| `GrandOrbit` | 54 | Grand Orbits of Endomorphism Semigroups, Left Ore Partitions, and Subgroup-Coset Return Sets |
| `HomotopyPeriodicTrace` | 13 | Extra-Dimension Product Stabilization, Linear Trace Invariance, and Periodic Homotopy Traces |
| `InjectiveFunctionalGraph` | 62 | Functional Graph Component Trichotomy for Injective Self-Maps |
| `MaxDifference/Basic` | 56 | Max-Type Difference Equations: Reversibility, State Space, and Invariants |
| `MaxDifference/Golomb` | 18 | Golomb $(3k - 1)$-Periodicity, Low-Order Classifications, and Open Conjectures |
| `OmegaLimitLyapunov` | 26 | Discrete-Time Lyapunov Vanishing on $\omega$-Limit Sets |
| `OrbitClass` | 38 | Orbit Classes, Cycles, and Preperiodic-Divergent Trichotomy for Discrete Dynamical Systems |
| `PeriodicIncrement` | 68 | Periodic-Increment Maps on $\mathbb{Z}$, Positive-Drift Orbits, and Crossing-Window Partitions |
| `PermOrbit` | 30 | Discrete Permutation Orbits, Minimal Periods, and First Return Times |
| `PingPong` | 23 | Ping-Pong Families and Klein's Ping-Pong Theorem for Semigroups |
| `PreperiodicSet` | 22 | Single-Map Preperiodic Loci and Commuting Iterate Invariance |
| `RelativePeriod` | 42 | Symmetry-Resolved Relative Periods in Equivariant Discrete Systems |
| `SemigroupPreperiodic` | 62 | Endomorphism Word Semigroups and Semigroup Preperiodicity |
| `TransitiveInterval` | 7 | Vellekoop--Berglund Theorem: Topological Transitivity Implies Devaney Chaos on Intervals |

### Circle Orbit Homeomorphisms and Trajectory Averaging

`PaperLib.Dynamics.PeriodicPts.CircleOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/CircleOrbit.lean) · 40 public theorems · 7 definitions · 456 lines

Flags: 2 formalization caveats

This module establishes the canonical circle orbit quotient map, bijection, and homeomorphism $\mathbb{R} / T \mathbb{Z} \simeq_t \mathcal{O}(x)$ for periodic $\mathbb{R}$-flows, Bochner interval-integral trajectory averaging along periodic orbits, and Epstein reparametrized circle actions.

**Main declarations**

- `Dynamics.leafCircleQuotientMap`, `Dynamics.leafCircleEquiv`, `Dynamics.leafCircleHomeomorph`: descended circle quotient map, canonical bijection, and canonical homeomorphism onto a periodic flow orbit.
- `Dynamics.trajDeriv`, `Dynamics.averageTrajectory`, `Dynamics.averageTrajectory_flow`, `Dynamics.trajDeriv_averageTrajectory`: directional derivative along a flow and Bochner trajectory averaging over variable periods.
- `Dynamics.reparamFlow`, `Dynamics.reparamCircleAct`, `Dynamics.reparamCircleAct_zero`, `Dynamics.reparamCircleAct_add`, `Dynamics.isMinimalPeriod_of_reparamCircleAct_trivial_stabilizer`: Epstein reparametrized circle action and minimal-period criterion from trivial circle stabilizer.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Epstein 1972](https://doi.org/10.2307/1970854), *Periodic Flows on Three-Manifolds*


### $C^0$-Perturbation Balls and Uniform Iterate Stability on Compact Sets

`PaperLib.Dynamics.PeriodicPts.CompactIterateStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/CompactIterateStability.lean) · 39 public theorems · 3 definitions · 590 lines

This module formalizes global and local $C^0$-perturbation balls (`PaperLib.Dynamics.c0Ball`, `PaperLib.Dynamics.c0BallOn`) on general topological domains bridged to `BoundedContinuousFunction` metric balls, straight-line homotopies via `AffineMap.lineMap`, uniform displacement lower bounds on compact sets disjoint from fixed and periodic points, uniform $C^0$-stability of iterates $g^{[k]}$ on compact sets in proper normed spaces (deriving global stability directly from compact-domain stability), strictly decreasing preorder dynamics without periodic points, and the unbounded 1D shift counterexample $f(x) = x - (1 + x^2)^{-1}$ (`PaperLib.Dynamics.unboundedShiftMap`) witnessing the necessity of compactness. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.c0Ball`, `PaperLib.Dynamics.c0BallOn`: global and local $C^0$-perturbation balls for maps $X \to E$.
- `PaperLib.Dynamics.unboundedShiftMap`: the 1D shift counterexample $x \mapsto x - (1 + x^2)^{-1}$ on $\mathbb{R}$.

**Main results**

- `PaperLib.Dynamics.coe_mem_c0Ball_of_mem_ball`, `PaperLib.Dynamics.coe_mem_c0Ball_iff_mem_ball`, `PaperLib.Dynamics.convex_c0Ball`, `PaperLib.Dynamics.convex_c0BallOn`, `PaperLib.Dynamics.lineMap_mem_c0Ball`, `PaperLib.Dynamics.lineMap_mem_c0BallOn`, `PaperLib.Dynamics.continuous_lineMap`, `PaperLib.Dynamics.continuousOn_lineMap`: `BoundedContinuousFunction` metric ball bridges, convexity, and joint continuity of `AffineMap.lineMap`.
- `PaperLib.Dynamics.exists_pos_le_norm_sub_of_disjoint`, `PaperLib.Dynamics.exists_pos_le_norm_sub_iterate_Icc_of_disjoint`, `PaperLib.Dynamics.exists_isCompact_and_pos_norm_iterate_sub_lt`, `PaperLib.Dynamics.exists_pos_norm_iterate_sub_lt`, `PaperLib.Dynamics.exists_isCompact_and_pos_forall_Icc_norm_iterate_sub_lt`, `PaperLib.Dynamics.exists_pos_forall_Icc_norm_iterate_sub_lt`, `PaperLib.Dynamics.biUnion_fixedPoints_iterate_inter_closure_subset_of_norm_iterate_sub_lt`, `PaperLib.Dynamics.exists_isCompact_c0BallOn_biUnion_fixedPoints_iterate_subset`, `PaperLib.Dynamics.exists_c0Ball_biUnion_fixedPoints_iterate_subset`, `PaperLib.Dynamics.exists_c0BallOn_fixedPoints_subset_of_isCompact`: uniform displacement lower bounds and compact-domain / global $C^0$-stability of iterates and periodic loci.
- `PaperLib.Dynamics.iterate_lt_self_of_forall_lt`, `PaperLib.Dynamics.fixedPoints_iterate_eq_empty_of_forall_lt`, `PaperLib.Dynamics.periodicPts_eq_empty_of_forall_lt`, `PaperLib.Dynamics.continuous_unboundedShiftMap`, `PaperLib.Dynamics.fixedPoints_iterate_unboundedShiftMap`, `PaperLib.Dynamics.periodicPts_unboundedShiftMap`, `PaperLib.Dynamics.exists_fixedPoint_unboundedShiftMap_add`: strictly decreasing preorder maps without periodic points and the 1D shift counterexample on $\mathbb{R}$.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*


### Epstein's Periodic Flow Theorem on Compact Three-Manifolds

`PaperLib.Dynamics.PeriodicPts.EpsteinPeriodicFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/EpsteinPeriodicFlow.lean) · 23 public theorems · 6 definitions · 735 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module formalizes D. B. A. Epstein's theorem (*Periodic flows on three-manifolds*, Ann. of Math. (2) **95** (1972), 68–82) asserting that every smooth $\mathbb{R}$-flow on a compact Hausdorff boundaryless $C^\infty$ $3$-manifold whose orbits are all periodic circles arises, up to a strictly positive orbit-preserving smooth time reparametrization, from a smooth circle action $\mathbb{R} / T_0 \mathbb{Z} \times M \to M$. Alongside the canonical missing-pillar `megatheorem` declaration, this module develops:

1. **Smooth flow & circle-action interfaces and Epstein reparametrization (under standard Lean axioms)**:
- `PaperLib.Dynamics.flowGenerator`: infinitesimal generator of a map $\psi : \mathbb{R} \to M \to M$ on a manifold modeled on $(E, H, I)$, with explicit `mfderiv` evaluation on `𝓘(ℝ, E)` and vanishing on stationary flows;
- `PaperLib.Dynamics.circleActionFlow`: the $\mathbb{R}$-flow $(t, x) \mapsto [t] +_{\mathrm{v}} x$ induced by an `AddCircle T₀`-action, its group-action and periodicity laws, quotient-map descent to `ContinuousVAdd (AddCircle T₀) M`, and compactness of circle-action orbits;
- `PaperLib.Dynamics.reparamAddAction` and `PaperLib.Dynamics.smooth_epstein_reparametrization`: standard Lean axioms smooth Epstein reparametrization packaging a smooth positive $\psi$-invariant period function $\tau : M \to (0, \infty)$ into a smooth `AddCircle T₀`-action with generator scaling $(\tau(x) / T_0) \cdot X_\psi(x)$, identical orbits, and proper stabilizers.
2. **Base-case (under standard Lean axioms) witness and hypothesis-sharpness counterexamples**:
- private base-case witness on the $3$-dimensional compact connected Hausdorff boundaryless smooth manifold $S^2 \times (\mathbb{R} / T_0 \mathbb{Z})$ satisfying all hypotheses and the full conclusion of `PaperLib.Dynamics.epstein_periodic_flow_three` under standard Lean axioms;
- `PaperLib.Dynamics.stationary_sphere_prod_addCircle_sharpness`: sharpness of `Dynamics.HasPeriodicOrbits` versus mere existence of positive periods ($\forall x, \exists T > 0, \psi_T(x) = x$) via the stationary flow on $S^2 \times (\mathbb{R} / \mathbb{Z})$;
- `PaperLib.Dynamics.real_prod_sphere_translation_sharpness`: sharpness of periodicity / compact orbits via the fixed-point-free smooth translation flow on the boundaryless $3$-manifold $\mathbb{R} \times S^2$.
3. **Canonical `megatheorem` pillar and `@[megatheorem_corollary]` consequences**:
- `PaperLib.Dynamics.epstein_periodic_flow_three`;
- `PaperLib.Dynamics.epstein_periodic_flow_three_modelWithCornersSelf` and `PaperLib.Dynamics.epstein_periodic_flow_three_continuousVAdd`.

**Megatheorems (literature results taken as axioms)**

- `epstein_periodic_flow_three` — Epstein's periodic flow theorem on compact three-manifolds [Epstein 1972]

**Main declarations**

- **Interfaces and smooth Epstein reparametrization (under standard Lean axioms)**: `PaperLib.Dynamics.flowGenerator`, `PaperLib.Dynamics.flowGenerator_def`, `PaperLib.Dynamics.flowGenerator_modelWithCornersSelf`, `PaperLib.Dynamics.flowGenerator_const`, `PaperLib.Dynamics.circleActionFlow`, `PaperLib.Dynamics.circleActionFlow_def`, `PaperLib.Dynamics.circleActionFlow_zero`, `PaperLib.Dynamics.circleActionFlow_add`, `PaperLib.Dynamics.circleActionFlow_add_period`, `PaperLib.Dynamics.circleActionFlow_period`, `PaperLib.Dynamics.setOf_exists_vadd_eq_flowOrbit_circleActionFlow`, `PaperLib.Dynamics.continuousVAdd_of_continuous_circleActionFlow`, `PaperLib.Dynamics.isCompact_orbit_of_continuous_circleActionFlow`, `PaperLib.Dynamics.stabilizer_ne_top_of_orbit_eq_of_hasMinimalPeriod`, `PaperLib.Dynamics.reparamAddAction`, `PaperLib.Dynamics.reparamAddAction_vadd_coe`, `PaperLib.Dynamics.circleActionFlow_reparamAddAction`, `PaperLib.Dynamics.contMDiff_circleActionFlow_reparamAddAction`, `PaperLib.Dynamics.flowGenerator_circleActionFlow_reparamAddAction`, `PaperLib.Dynamics.orbit_reparamAddAction_eq_flowOrbit`, `PaperLib.Dynamics.smooth_epstein_reparametrization`.
- **Base-case (under standard Lean axioms) witness and sharpness counterexamples**: `PaperLib.Dynamics.sphereCircleAddAction`, `PaperLib.Dynamics.sphereCircleFlow`, `PaperLib.Dynamics.stationary_sphere_prod_addCircle_sharpness`, `PaperLib.Dynamics.realSphereTranslationFlow`, `PaperLib.Dynamics.not_isCompact_flowOrbit_realSphereTranslationFlow`, `PaperLib.Dynamics.real_prod_sphere_translation_sharpness`.
- **Canonical `megatheorem` pillar**: `PaperLib.Dynamics.epstein_periodic_flow_three`.
- **Tagged `@[megatheorem_corollary]` consequences**: `PaperLib.Dynamics.epstein_periodic_flow_three_modelWithCornersSelf`, `PaperLib.Dynamics.epstein_periodic_flow_three_continuousVAdd`.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Epstein 1972](https://doi.org/10.2307/1970854), *Periodic Flows on Three-Manifolds*


### Finite Functional Graphs, Rooted-Tree Basins, and Component Cycle-Tree Decompositions

`PaperLib.Dynamics.PeriodicPts.FiniteFunctionalGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/FiniteFunctionalGraph.lean) · 84 public theorems · 13 definitions · 869 lines

This module develops the combinatorial orbit structure of an arbitrary self-map $T : V \to V$ on a finite vertex type $V$. Every forward orbit enters `Function.periodicPts` at a canonical least iterate `Dynamics.cycleEntryTime` and entry point `Dynamics.cycleEntry`, decomposing $V$ globally into a permutation `Dynamics.periodicPerm` of pairwise disjoint Bergeron--Labelle--Leroux rooted-tree basins `Dynamics.cycleBasinFinset`, and componentwise across `Dynamics.funcGraphSetoid` into a transitive central cycle `Dynamics.compCycleFinset` together with pairwise disjoint attached transient trees `Dynamics.attachedTreeFinset` indexed by `Dynamics.attachedRoots`.

**Main declarations**

- `Dynamics.periodicFinset`, `Dynamics.periodicPerm`, `Dynamics.exists_iterate_mem_periodicPts`: periodic locus finset, periodic permutation, and finite-type eventual periodicity.
- `Dynamics.cycleEntryTime`, `Dynamics.cycleEntry`, `Dynamics.cycleEntryTime_eq_zero_iff`, `Dynamics.cycleEntryTime_apply_add_one`, `Dynamics.cycleEntry_apply_of_notMem_periodicPts`: canonical least cycle-entry time and cycle-entry map with one-step recurrences.
- `Dynamics.cycleBasinFinset`, `Dynamics.biUnion_cycleBasinFinset_eq_univ`, `Dynamics.pairwiseDisjoint_cycleBasinFinset`, `Dynamics.cycleBasinParent`, `Dynamics.isTree_graphOfParentMap_cycleBasinParent`: cycle-basin partition and basin trees.
- `Dynamics.compFinset`, `Dynamics.compRestrict`, `Dynamics.compCycleFinset`, `Dynamics.isCycleComponent_compCycleFinset`, `Dynamics.attachedRoots`, `Dynamics.attachedTreeFinset`, `Dynamics.biUnion_attachedTreeFinset`, `Dynamics.card_compFinset_eq`, `Dynamics.attachedTreeMap`, `Dynamics.isTree_graphOfParentMap_attachedTreeMap`: component central cycles and attached trees.
- `Dynamics.finSixFuncGraphMap`: concrete six-vertex witness on `Fin 6`.

**Sources**: [Bergeron, Labelle & Leroux 1997](https://doi.org/10.1017/cbo9781107325913), *Combinatorial Species and Tree-like Structures*


### Flow Periods and Minimal Positive Periods

`PaperLib.Dynamics.PeriodicPts.FlowPeriod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/FlowPeriod.lean) · 72 public theorems · 10 definitions · 627 lines

This module develops the theory of periodic $\mathbb{R}$-flows, minimal positive periods, bridges to `Flow.periods` and `Flow.minimalPeriod` for continuous flows on $T_1$ spaces, Euclidean division of periods, the $T_1$ infimum characterization of minimal periods, compactness of periodic flow orbits, and translation-flow witnesses on additive circles and $\mathbb{R}$.

**Main declarations**

- `Dynamics.IsPeriod`, `Dynamics.IsFlowPeriod`, `Dynamics.IsMinimalPeriod`, `Dynamics.HasMinimalPeriod`, `Dynamics.HasPeriodicOrbits`, `Dynamics.HasCommonMinimalPeriod`: flow periods, positive flow periods, minimal positive periods, and global periodic-orbit predicates.
- `Dynamics.mem_periods_iff_isPeriod`, `Dynamics.isMinimalPeriod_minimalPeriod_of_pos`, `Dynamics.IsMinimalPeriod.eq_flow_minimalPeriod`: bridges between `Dynamics.IsPeriod` / `Dynamics.IsMinimalPeriod` and `Flow.periods` / `Flow.minimalPeriod` on continuous flows.
- `Dynamics.IsMinimalPeriod.exists_int_mul_eq_of_isPeriod`, `Dynamics.hasMinimalPeriod_iff_exists_isFlowPeriod_and_not_fixed`: Euclidean division of periods and topological $T_1$ infimum characterization of minimal periods.
- `Dynamics.flowOrbit`, `Dynamics.flowOrbitTrajectory`, `Dynamics.compact_orbit_of_isMinimalPeriod`, `Dynamics.addCircleTranslationFlow`, `Dynamics.realAddFlow`: flow orbits, orbit-valued trajectories, compactness of periodic orbits, and concrete circle/line translation flows.

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Hubbard & West 1991](https://doi.org/10.1007/978-1-4612-0937-9), *Differential Equations: A Dynamical Systems Approach*; [Busenberg, Fisher & Martelli 1989](https://doi.org/10.1080/00029890.1989.11972137), *Minimal Periods of Discrete and Smooth Orbits*


### Furstenberg Return Times on Finite Functional Graphs

`PaperLib.Dynamics.PeriodicPts.FurstenbergReturn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/FurstenbergReturn.lean) · 25 public theorems · 0 definitions · 538 lines

This module characterizes return-time sets and recurrence notions for periodic points and finite functional graphs in terms of Furstenberg families (`furstenbergSyndetic`, `furstenbergInfinite`) and central cycles (`Dynamics.cycleEntry`, `Dynamics.compCycleFinset`).

**Main results**

- **Periodic permutations and syndetic gap bounds**: `PaperLib.Dynamics.periodicPerm_iterate_val`, `PaperLib.Dynamics.periodicPerm_minimalPeriod_eq`, `PaperLib.Dynamics.periodicPerm_minimalPeriod_pos`, `PaperLib.Dynamics.periodicPerm_syndeticReturn_gap_le`, `PaperLib.Dynamics.periodicPerm_cycleTarget_syndeticReturn_gap_le`, `PaperLib.Dynamics.returnTimes_mem_furstenbergSyndetic_of_mem_periodicPts`, and `PaperLib.Dynamics.returnTimesL_mem_furstenbergSyndetic_of_mem_periodicPts`.
- **Eventually periodic functional graphs**: `PaperLib.Dynamics.iterate_add_cycleEntryTime`, `PaperLib.Dynamics.returnTimes_preimage_add_cycleEntryTime`, `PaperLib.Dynamics.returnTimes_inter_Ici_cycleEntryTime`, `PaperLib.Dynamics.finiteFuncGraph_syndetic_shift_gap_le`, `PaperLib.Dynamics.finiteFuncGraph_returnSet_mem_furstenberg`, `PaperLib.Dynamics.returnTimes_mem_furstenbergInfinite_iff`, `PaperLib.Dynamics.returnTimes_mem_furstenbergSyndetic_iff`, `PaperLib.Dynamics.returnTimes_mem_furstenberg_iff_between`, and `PaperLib.Dynamics.returnTimes_mem_iff_compCycleFinset_inter_nonempty`.
- **Chromatic and discrete topological recurrence**: `PaperLib.Dynamics.chromaticallyRecurrent_periodic_returnTimes`, `PaperLib.Dynamics.isTopologicallyLARecurrent_discrete_finite_iff`, `PaperLib.Dynamics.isUniformlyRecurrentPt_discrete_finite_iff`, and `PaperLib.Dynamics.dense_recurrentSet_discrete_finite_iff`.
- **Concrete evaluations**: `PaperLib.Dynamics.finSixFuncGraphMap_returnTimes_four_one_syndetic`, `PaperLib.Dynamics.finSixFuncGraphMap_returnTimes_four_one_gap_le`, `PaperLib.Dynamics.finSixFuncGraphMap_returnTimes_four_zero_not_infinite`, `PaperLib.Dynamics.not_isTopologicallyRecurrent_finSixFuncGraphMap`, and `PaperLib.Dynamics.isMultiplyRecurrentSystem_zmod3_shift`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.Dynamics.PeriodicPts.FurstenbergReturn`: Furstenberg return-time sets on finite functional graphs, syndetic gap bounds from periodic cycle lengths, recurrence characterizations on finite discrete spaces, and concrete finite dynamical witnesses. (25 declarations; Furstenberg 1981; Akin 1997; Bergeron, Labelle & Leroux 1997)

**Sources**: [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Akin 1997](https://doi.org/10.1007/978-1-4757-2668-8), *Recurrence in Topological Dynamics*; [Bergeron, Labelle & Leroux 1997](https://doi.org/10.1017/cbo9781107325913), *Combinatorial Species and Tree-like Structures*


### Grand Orbits of Endomorphism Semigroups, Left Ore Partitions, and Subgroup-Coset Return Sets

`PaperLib.Dynamics.PeriodicPts.GrandOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/GrandOrbit.lean) · 54 public theorems · 10 definitions · 735 lines

This module develops grand orbits of discrete endomorphism semigroups (`PaperLib.Dynamics.SameGrandOrbit`, `PaperLib.Dynamics.grandOrbit`), left Ore endomorphism semigroups (`PaperLib.Dynamics.IsLeftOreSemigroup`) under which grand orbits form an equivalence relation and partition the phase space, explicit realizations for commuting endomorphism families and affine homothety-translation semigroups on modules over commutative domains (`PaperLib.Dynamics.homothetySubmoduleGen`), non-Ore transitivity sharpness on a three-element phase space (`PaperLib.Dynamics.nonOreWitnessGen`), and shifted subgroup-coset subsets of $\mathbb{N}^r$ (`PaperLib.Dynamics.natSubgroupCoset`, `PaperLib.Dynamics.IsFiniteUnionNatSubgroupCoset`) governing return-time sets of commuting multi-endomorphism systems (`PaperLib.Dynamics.commutingReturnSet`).

**Main definitions**

- `PaperLib.Dynamics.SameGrandOrbit`, `PaperLib.Dynamics.grandOrbit`: grand-orbit relation and grand-orbit set $\{y \in V \mid \exists u, v,\, \Phi_\varphi(u)(x) = \Phi_\varphi(v)(y)\}$ of a generator family $\varphi : \alpha \to V \to V$.
- `PaperLib.Dynamics.IsLeftOreSemigroup`, `PaperLib.Dynamics.grandOrbitSetoid`: left Ore common-multiple condition on `Dynamics.generatedSemigroup` and induced grand-orbit setoid.
- `PaperLib.Dynamics.homothetySubmoduleGen`: semigroup generators on an $R$-module $M$ given by nonzero scalar homotheties and translations from a submodule $\Lambda \le M$.
- `PaperLib.Dynamics.nonOreWitnessGen`: finite sharpness generator family on `Fin 3` witnessing failure of grand-orbit transitivity without the left Ore property.
- `PaperLib.Dynamics.natSubgroupCoset`, `PaperLib.Dynamics.IsFiniteUnionNatSubgroupCoset`: Bell–Ghioca–Tucker shifted subgroup-coset subsets $\gamma + (H \cap \mathbb{N}^r) \subseteq \mathbb{N}^r$ and finite unions thereof.
- `PaperLib.Dynamics.commutingIter`, `PaperLib.Dynamics.commutingReturnSet`: multi-iterate operator $(\Phi_0^{[n_0]} \circ \cdots \circ \Phi_{r-1}^{[n_{r-1}]})(\alpha)$ and return-time set in $\mathbb{N}^r$.

**Main results**

- `PaperLib.Dynamics.SameGrandOrbit.trans_of_isLeftOreSemigroup`, `PaperLib.Dynamics.equivalence_sameGrandOrbit`, `PaperLib.Dynamics.grandOrbit_eq_grandOrbit_iff`, `PaperLib.Dynamics.disjoint_grandOrbit_of_notMem`: equivalence and partition properties of grand orbits under `PaperLib.Dynamics.IsLeftOreSemigroup`.
- `PaperLib.Dynamics.evalWord_comp_comm`, `PaperLib.Dynamics.isLeftOreSemigroup_of_commute`: pairwise commutativity of generators implies the left Ore condition.
- `PaperLib.Dynamics.not_trans_sameGrandOrbit_nonOreWitnessGen`, `PaperLib.Dynamics.not_isLeftOreSemigroup_nonOreWitnessGen`: non-Ore transitivity sharpness on `Fin 3`.
- `PaperLib.Dynamics.mem_generatedSemigroup_homothetySubmoduleGen_iff`, `PaperLib.Dynamics.isLeftOreSemigroup_homothetySubmoduleGen`, `PaperLib.Dynamics.sameGrandOrbit_homothetySubmoduleGen_iff`: affine dilation characterization, left Ore property, and linear-relation grand-orbit criterion for `PaperLib.Dynamics.homothetySubmoduleGen`.
- `PaperLib.Dynamics.IsFiniteUnionNatSubgroupCoset.of_finite`, `PaperLib.Dynamics.isFiniteUnionNatSubgroupCoset_iUnion`, `PaperLib.Dynamics.commutingIter_add_of_commute`, `PaperLib.Dynamics.isFiniteUnionNatSubgroupCoset_commutingReturnSet_of_finite`: closure properties of shifted subgroup cosets, finite-set inclusion, additive iteration law for commuting tuples, and finite return-time membership.

**Sources**: [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Extra-Dimension Product Stabilization, Linear Trace Invariance, and Periodic Homotopy Traces

`PaperLib.Dynamics.PeriodicPts.HomotopyPeriodicTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/HomotopyPeriodicTrace.lean) · 13 public theorems · 3 definitions · 474 lines

This module formalizes product extensions $\bar{f}(x, y) = (f(x), y_0)$ with constant dynamics in extra dimensions (`Dynamics.extraDimMap`, `Dynamics.extraDimHomotopy`), their `Prod.map` bridge, periodic-point factorization, minimal-period invariance, Fréchet derivative block structure, and invariance of linear trace (`LinearMap.trace`) and Lefschetz determinant $\det(\mathrm{id} - L)$ under stabilization, together with $k$-periodic homotopy trace sets (`Dynamics.generalizedHomotopyFixedPts`), closedness and compactness criteria, slice decompositions via `Prod.mk` preimages, Wallace tube neighborhoods around compact slices, and global constancy of locally constant invariants on preconnected sets and closed intervals $[a, b]$.

**Main declarations**

- `Dynamics.extraDimMap`, `Dynamics.extraDimMap_def`, `Dynamics.extraDimMap_apply`, `Dynamics.extraDimMap_eq_prod_map`, `Dynamics.iterate_extraDimMap`, `Dynamics.fixedPoints_iterate_extraDimMap`, `Dynamics.biUnion_fixedPoints_iterate_extraDimMap`, `Dynamics.periodicPts_extraDimMap`, `Dynamics.minimalPeriod_extraDimMap`: product extension $\bar{f}(x, y) = (f(x), y_0)$, `Prod.map` bridge, periodic-point factorization, and minimal-period stabilization.
- `Dynamics.hasFDerivAt_extraDimMap`, `Dynamics.trace_prodMap_zero`, `Dynamics.det_id_sub_prodMap_zero`, `Dynamics.trace_fderiv_extraDimMap`, `Dynamics.det_id_sub_fderiv_extraDimMap`: Fréchet derivative and invariance of linear trace and Lefschetz determinant under extra-dimension product stabilization.
- `Dynamics.extraDimHomotopy`, `Dynamics.extraDimHomotopy_def`, `Dynamics.extraDimHomotopy_apply`, `Dynamics.continuous_uncurry_extraDimHomotopy`, `Dynamics.generalizedHomotopyFixedPts`, `Dynamics.generalizedHomotopyFixedPts_def`, `Dynamics.mem_generalizedHomotopyFixedPts`, `Dynamics.mem_generalizedHomotopyFixedPts_extraDimHomotopy`, `Dynamics.isClosed_generalizedHomotopyFixedPts`, `Dynamics.isCompact_generalizedHomotopyFixedPts`, `Dynamics.isCompact_generalizedHomotopyFixedPts_of_isBounded`: lifted homotopies and closedness/compactness of $k$-periodic homotopy trace loci.
- `Dynamics.mem_generalizedHomotopyFixedPts_sub`, `Dynamics.mem_closure_prod_Ioo_add_one`, `Dynamics.notMem_generalizedHomotopyFixedPts_sub`, `Dynamics.exists_closedBall_prod_subset_of_isCompact`, `Dynamics.apply_eq_of_isPreconnected_nhdsWithin`, `Dynamics.eq_of_locally_constant_Icc`: example homotopy trace evaluations on $\mathbb{R}$, Wallace tube neighborhoods on metric parameter spaces, and preconnected constancy.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*


### Functional Graph Component Trichotomy for Injective Self-Maps

`PaperLib.Dynamics.PeriodicPts.InjectiveFunctionalGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/InjectiveFunctionalGraph.lean) · 62 public theorems · 8 definitions · 761 lines

This module formalizes the functional graph equivalence relation and connected components of a self-map $\tau : I \to I$, the trichotomy of functional graph components for injective self-maps into finite cycles, one-sided $\mathbb{N}$-chains, and two-sided $\mathbb{Z}$-chains, componentwise and orbit-size characterizations of aperiodicity bridged to `Function.periodicPts`, and existence of periodic points on finite nonempty sets together with non-degenerate transposition and shift witnesses.

**Main declarations**

- `Dynamics.FuncGraphRel`, `Dynamics.equivalence_funcGraphRel`, `Dynamics.funcGraphSetoid`, `Dynamics.funcGraphComp`, `Dynamics.HasPeriodicPoint`, `Dynamics.hasPeriodicPoint_iff_periodicPts_nonempty`, `Dynamics.IsCycleComponent`, `Dynamics.IsNatChainComponent`, `Dynamics.IsIntChainComponent`, `Dynamics.funcGraphComp_trichotomy`, `Dynamics.not_hasPeriodicPoint_iff_forall_funcGraphComp_chain`, `Dynamics.not_hasPeriodicPoint_iff_forall_quotient_chain`, `Dynamics.funcGraphComp_cycle_or_intChain_of_bijective`, `Dynamics.not_hasPeriodicPoint_iff_forall_orbit_infinite_of_injective`, `Dynamics.not_hasPeriodicPoint_iff_forall_zpow_orbit_infinite`, `Dynamics.hasPeriodicPoint_of_finite`: functional graph equivalence classes of injective maps, component trichotomy into finite cycles, $\mathbb{N}$-chains, and $\mathbb{Z}$-chains, equivalence of aperiodicity with all components being $\mathbb{N}$- or $\mathbb{Z}$-chains (and with all forward and two-sided orbits being infinite), and existence of periodic points on finite nonempty sets.

**Sources**: [Bergeron, Labelle & Leroux 1997](https://doi.org/10.1017/cbo9781107325913), *Combinatorial Species and Tree-like Structures*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Max-Type Difference Equations: Reversibility, State Space, and Invariants

`PaperLib.Dynamics.PeriodicPts.MaxDifference.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/MaxDifference/Basic.lean) · 56 public theorems · 10 definitions · 1,213 lines

This module develops the core theory of the autonomous $k$-th order max-type difference equation \[ x_{n+k} = \max\{x_{n+k-1}, \dots, x_{n+1}, 0\} - x_n, \qquad n \in \mathbb{N}, \] over $\mathbb{R}$, including sliding window maxima, uniqueness from initial $k$-tuples, equivalence of eventual and pure periodicity, the invertible state-space evolution map `PaperLib.Dynamics.maxDiffStepEquiv`, bilateral $\mathbb{Z}$-indexed orbits, general-order period structure ($1$, $2$, $2k$), sign windows around cycle maxima, and the Barbeau--Tanny piecewise-linear invariant guaranteeing global boundedness of every orbit.

**Main definitions**

- `PaperLib.Dynamics.seqWindowMax`, `PaperLib.Dynamics.IsMaxDiffSol`, `PaperLib.Dynamics.IsEventuallyPeriodic`: sliding window maxima, solutions of the order-$k$ max-type difference equation, and eventual periodicity.
- `PaperLib.Dynamics.stateWindowMax`, `PaperLib.Dynamics.invWindowMax`, `PaperLib.Dynamics.maxDiffStepEquiv`, `PaperLib.Dynamics.maxDiffSol`, `PaperLib.Dynamics.maxDiffBilateralSol`, `PaperLib.Dynamics.maxDiffPeriods`: invertible state-space evolution map on $\mathbb{R}^k$, bilateral $\mathbb{Z}$-extension, and the minimal period set $\mathrm{Per}(F_k)$.
- `PaperLib.Dynamics.maxDiffLyapunov`: Barbeau--Tanny piecewise-linear Lyapunov invariant.

**Main results**

- `PaperLib.Dynamics.IsMaxDiffSol.eq_of_eq_on_lt`, `PaperLib.Dynamics.IsMaxDiffSol.periodic_of_eventually_periodic`, `PaperLib.Dynamics.IsMaxDiffSol.exists_periodic_of_isEventuallyPeriodic`: uniqueness from initial $k$-tuples and equivalence of eventual and pure periodicity.
- `PaperLib.Dynamics.unshiftedInverse_not_rightInverse`, `PaperLib.Dynamics.seqPeriod_maxDiffSol_eq_minimalPeriod`, `PaperLib.Dynamics.mem_maxDiffPeriods_iff_minimalPeriod`: sharpness of the coordinate shift, minimal period correspondence, and period-set characterization.
- `PaperLib.Dynamics.IsMaxDiffSol.const_eq_zero`, `PaperLib.Dynamics.two_mul_mem_maxDiffPeriods`, `PaperLib.Dynamics.IsMaxDiffSol.seqPeriod_eq_two_iff`, `PaperLib.Dynamics.two_mem_maxDiffPeriods_iff_odd`, `PaperLib.Dynamics.IsMaxDiffSol.sign_window_of_isMax`: equilibria, period $2k$ ($k \ge 4$), period-$2$ characterization ($k \ge 3$), and cycle-maximum sign windows.
- `PaperLib.Dynamics.maxDiffLyapunov_step_eq`, `PaperLib.Dynamics.IsMaxDiffSol.exists_abs_le`: exact invariance of the Barbeau--Tanny Lyapunov functional and global boundedness of every orbit.

**Sources**: [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Grove & Ladas 2005](https://doi.org/10.1201/9781420037722), *Periodicities in Nonlinear Difference Equations*; [Berenhaut, Foley & Stević 2006](https://doi.org/10.1080/10236190600949766), *Boundedness character of positive solutions of a max difference equation*; [Stefanidou & Papaschinopoulos 2006](https://doi.org/10.1016/j.ins.2006.02.006), *The periodic nature of the positive solutions of a nonlinear fuzzy max-difference equation*


### Golomb $(3k - 1)$-Periodicity, Low-Order Classifications, and Open Conjectures

`PaperLib.Dynamics.PeriodicPts.MaxDifference.Golomb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/MaxDifference/Golomb.lean) · 18 public theorems · 3 definitions · 717 lines

This module builds on `PaperLib.Dynamics.PeriodicPts.MaxDifference.Basic` to establish Golomb's universal $(3k - 1)$-periodicity on monotone non-negative initial cones, exact minimal period sets for orders $k = 2$ and $k = 3$, the canonical Linero-Bas and Nieves-Roldán period-set conjecture, and logarithmic conjugacy resolving the $A = 1$ case of the multiplicative Grove--Ladas conjecture.

**Main definitions**

- `PaperLib.Dynamics.GolombMaxPeriodConjecture`: the Linero-Bas and Nieves-Roldán period-set conjecture for the $k$-th order max-type difference equation.
- `PaperLib.Dynamics.IsGroveLadasSol`, `PaperLib.Dynamics.GroveLadasConjecture`: positive solutions of the multiplicative Grove--Ladas recurrence and its non-convergence conjecture.

**Main results**

- `PaperLib.Dynamics.IsMaxDiffSol.periodic_three_mul_sub_one_of_antitone_nonneg`, `PaperLib.Dynamics.IsMaxDiffSol.seqPeriod_eq_three_mul_sub_one_of_antitone_pos`, `PaperLib.Dynamics.IsMaxDiffSol.periodic_three_mul_sub_one_of_monotone_nonneg`, `PaperLib.Dynamics.three_mul_sub_one_mem_maxDiffPeriods`: Golomb's $(3k - 1)$-periodicity theorem on monotone non-negative initial cones and realization $3k - 1 \in \mathrm{Per}(F_k)$ ($k \ge 2$).
- `PaperLib.Dynamics.iterate_five_maxDiffStepEquiv_two`, `PaperLib.Dynamics.isMaxDiffSol_two_periodic_five`, `PaperLib.Dynamics.maxDiffPeriods_two`, `PaperLib.Dynamics.isMaxDiffSol_three_periodic_eight`, `PaperLib.Dynamics.iterate_eight_maxDiffStepEquiv_three`, `PaperLib.Dynamics.four_notMem_maxDiffPeriods_three`, `PaperLib.Dynamics.maxDiffPeriods_three`: global periodicity ($5$ and $8$) and exact minimal period classifications $\mathrm{Per}(F_2) = \{1, 5\}$ and $\mathrm{Per}(F_3) = \{1, 2, 8\}$.
- `PaperLib.Dynamics.golombMaxPeriodConjecture_two`, `PaperLib.Dynamics.golombMaxPeriodConjecture_three`: unconditional verifications of the period-set conjecture at $k = 2, 3$.
- `PaperLib.Dynamics.isGroveLadasSol_one_iff_isMaxDiffSol_three_log`, `PaperLib.Dynamics.not_exists_tendsto_of_isGroveLadasSol_one`: logarithmic conjugacy for the multiplicative Grove--Ladas recurrence and non-convergence of every non-constant solution at $A = 1$.

**Sources**: [Elaydi 2005](https://doi.org/10.1007/0-387-27602-5), *An Introduction to Difference Equations*; [Linero-Bas & Nieves-Roldán 2022](https://arxiv.org/abs/2111.01651), *Periods of a max-type equation*; [Grove & Ladas 2005](https://doi.org/10.1201/9781420037722), *Periodicities in Nonlinear Difference Equations*; [Papaschinopoulos & Hatzifilippidis 2001](https://doi.org/10.1006/jmaa.2000.7377), *On a Max Difference Equation*


### Discrete-Time Lyapunov Vanishing on $\omega$-Limit Sets

`PaperLib.Dynamics.PeriodicPts.OmegaLimitLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/OmegaLimitLyapunov.lean) · 26 public theorems · 1 definitions · 390 lines

This module develops discrete-time Lyapunov vanishing on $\omega$-limit sets and total discrete limit sets (`Dynamics.discreteLimitSet`) in arbitrary topological spaces, together with metric and normed periodic-point and $k$-iterate fixed-point exclusion laws and a period-$2$ obstruction for negation on nontrivial real normed spaces.

**Main definitions**

- `Dynamics.discreteLimitSet`: total discrete limit set $\bigcup_{x \in X} \omega_f(x)$ of a self-map $f : X \to X$ on a topological space.

**Main results**

- `Dynamics.discreteLimitSet_def`, `Dynamics.mem_discreteLimitSet_iff`, `Dynamics.discreteOmegaLimit_subset_discreteLimitSet`, `Dynamics.mem_discreteOmegaLimit_self_of_isPeriodicPt`, `Dynamics.mem_discreteLimitSet_of_isPeriodicPt`, `Dynamics.periodicPts_subset_discreteLimitSet`, `Dynamics.fixedPoints_subset_discreteLimitSet`: basic membership and containment properties $\mathrm{Fix}(f) \subseteq \mathrm{Per}(f) \subseteq L(f)$.
- `Dynamics.monotone_comp_iterate_of_nonneg_le`, `Dynamics.le_sub_iterate_of_lt`: monotonicity and telescoping along forward iterates under $0 \le g(z) \le V(f(z)) - V(z)$.
- `Dynamics.eq_zero_of_mem_discreteOmegaLimit_of_continuousAt`, `Dynamics.eq_zero_of_mem_discreteLimitSet_of_continuous`: Lyapunov vanishing on $\omega_f(x)$ and on `Dynamics.discreteLimitSet` in arbitrary topological spaces without continuity of $f$, Hausdorff separation, or first-countability.
- `Dynamics.mem_fixedPoints_iterate_of_mem_discreteOmegaLimit`, `Dynamics.discreteLimitSet_subset_fixedPoints_iterate_of_continuous`, `Dynamics.periodicPts_subset_fixedPoints_iterate_of_continuous`, `Dynamics.minimalPeriod_dvd_of_mem_periodicPts_of_continuous`, `Dynamics.minimalPeriod_dvd_of_mem_discreteLimitSet_of_continuous`, `Dynamics.periodicPts_eq_fixedPoints_of_continuous`, `Dynamics.discreteLimitSet_eq_fixedPoints_of_continuous` (and their `[NormedAddCommGroup]` `*_norm` specializations): $k$-iterate fixed-point containment, minimal-period divisibility, and $k = 1$ collapse onto `Function.fixedPoints`.
- `Dynamics.not_exists_lyapunov_neg`: period-$2$ Lyapunov obstruction for the reflection $x \mapsto -x$ on any nontrivial real normed space.

**Sources**: [Perko 2001](https://doi.org/10.1007/978-1-4613-0003-8), *Differential Equations and Dynamical Systems*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*


### Orbit Classes, Cycles, and Preperiodic-Divergent Trichotomy for Discrete Dynamical Systems

`PaperLib.Dynamics.PeriodicPts.OrbitClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/OrbitClass.lean) · 38 public theorems · 15 definitions · 743 lines

This module develops the orbit-equivalence and cycle decomposition theory for discrete dynamical systems `f : X → X`, together with the preperiodic-divergent trichotomy on normed spaces whose norm-bounded subsets are finite (including integer lattices `Fin d → ℤ` equipped with the supremum norm):

1. **Tail-equivalence and orbit classes**: `Dynamics.orbitRel`, `Dynamics.orbitSetoid`, `Dynamics.irreducibleOrbitClass`, `Dynamics.IsOrbitClass`, `Dynamics.IsReducibleOrbitClass`, and `Dynamics.IsIrreducibleOrbitClass`, including the characterization `IsOrbitClass f V ↔ f ⁻¹' V = V`, equivalence between irreducibility and single `orbitRel`-equivalence classes, and the countable partition of a countable state space into irreducible orbit classes.
2. **Cycles and attracting versus isolated behavior**: `Dynamics.forwardOrbit`, `Dynamics.IsCycle`, `Dynamics.IsAttractingCycle`, `Dynamics.IsIsolatedCycle`, and `Dynamics.IsPreperiodicInto`, establishing finiteness of cycles, exact cardinality `Ω.ncard = Function.minimalPeriod f x`, bijectivity of `f` on `Ω`, invariance `Ω ⊆ f ⁻¹' Ω`, and uniqueness of a cycle inside any irreducible orbit class.
3. **Divergent trajectories and trichotomy on proper discrete spaces**: `Dynamics.IsDivergentPt`, `Dynamics.IsDivergentOrbit`, `Dynamics.IsAttractingOrbitClass`, `Dynamics.IsIsolatedOrbitClass`, and `Dynamics.IsDivergentOrbitClass`, proving the dichotomy between `singlePreperiodicSet` and `IsDivergentPt` when closed balls are finite, the exact three-way classification of irreducible orbit classes, and concrete specialization to `Fin d → ℤ`.

**Main declarations**

- `Dynamics.orbitRel`, `Dynamics.orbitSetoid`: grand-orbit tail-equivalence `∃ m n, f^[m] x = f^[n] y`.
- `Dynamics.irreducibleOrbitClass`: the equivalence class `{y | orbitRel f x y}`.
- `Dynamics.IsOrbitClass`, `Dynamics.isOrbitClass_iff_preimage_eq`: unions of irreducible orbit classes, characterized by `f ⁻¹' V = V`.
- `Dynamics.IsReducibleOrbitClass`, `Dynamics.IsIrreducibleOrbitClass`, `Dynamics.isIrreducibleOrbitClass_iff_exists_eq`: reducible vs. irreducible orbit classes.
- `Dynamics.IsCycle`, `Dynamics.IsCycle.finite`, `Dynamics.IsCycle.minimalPeriod_eq_ncard`, `Dynamics.IsCycle.bijOn`: finite periodic cycles and their structural properties.
- `Dynamics.IsAttractingCycle`, `Dynamics.IsIsolatedCycle`, `Dynamics.IsPreperiodicInto`: attracting and isolated cycles and basin membership.
- `Dynamics.IsDivergentPt`, `Dynamics.IsDivergentOrbit`, `Dynamics.mem_singlePreperiodicSet_or_isDivergentPt`: norm divergence when bounded sets are finite.
- `Dynamics.IsAttractingOrbitClass`, `Dynamics.IsIsolatedOrbitClass`, `Dynamics.IsDivergentOrbitClass`, `Dynamics.irreducibleOrbitClass_trichotomy`, `Dynamics.point_orbit_trichotomy`: complete three-way classification of irreducible orbit classes and individual trajectories, specialized to `Fin d → ℤ` via `Dynamics.finite_norm_le_intPi`.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*


### Periodic-Increment Maps on $\mathbb{Z}$, Positive-Drift Orbits, and Crossing-Window Partitions

`PaperLib.Dynamics.PeriodicPts.PeriodicIncrement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/PeriodicIncrement.lean) · 68 public theorems · 10 definitions · 1,188 lines

Flags: 1 formalization caveat

This module develops the general theory of periodic-increment maps $f(x) = x + s(x)$ on $\mathbb{Z}$, where the increment function $s : \mathbb{Z} \to \mathbb{Z}$ is periodic with positive integer period $L > 0$.

**Main declarations**

- `PaperLib.Dynamics.periodicIncrementMap`, `PaperLib.Dynamics.IsPeriodicIncrement`, `PaperLib.Dynamics.periodicStepOfList`, `PaperLib.Dynamics.residueStepMap`: periodic-increment maps, periodicity predicates, list-generated periodic step functions, and induced residue maps on `ZMod L`.
- `PaperLib.Dynamics.periodicIncrementMap_add_mul`, `PaperLib.Dynamics.iterate_periodicIncrementMap_add_mul`, `PaperLib.Dynamics.bijective_periodicIncrementMap_iff_residueStepMap`, `PaperLib.Dynamics.periodicIncrementEquiv`: translation equivariance and the bijectivity equivalence with `residueStepMap`.
- `PaperLib.Dynamics.HasPositiveDriftDividing`, `PaperLib.Dynamics.hasPositiveDriftDividing_of_fin_cycles`, `PaperLib.Dynamics.hasPositiveDriftDividing_of_fin_return`, `PaperLib.Dynamics.returnStep_unique`, `PaperLib.Dynamics.orbitReturnStep`: positive-drift orbits, finite-residue sufficient criteria, unique return steps, and forward/backward orbit unboundedness.
- `PaperLib.Dynamics.IsThresholdInvariant`, `PaperLib.Dynamics.crossingSet`, `PaperLib.Dynamics.crossingWindow`, `PaperLib.Dynamics.finite_crossingSet`, `PaperLib.Dynamics.nodup_crossingWindow`, `PaperLib.Dynamics.mem_Ioc_of_mem_crossingWindow`, `PaperLib.Dynamics.disjoint_crossingWindow`, `PaperLib.Dynamics.existsUnique_crossingSet_mem_crossingWindow`, `PaperLib.Dynamics.biUnion_crossingWindow_eq_Ioc`, `PaperLib.Dynamics.sum_length_crossingWindow_eq`, `PaperLib.Dynamics.crossingWindow_partition_Ioc`: threshold-invariant crossing sets and the crossing-window partition of $(p, p + T]$.
- `PaperLib.Dynamics.card_filter_Ioc_zmod_eq`, `PaperLib.Dynamics.card_filter_Ioc_emod_eq`: exact residue equidistribution on $(p, p + T]$ modulo $L$.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*


### Discrete Permutation Orbits, Minimal Periods, and First Return Times

`PaperLib.Dynamics.PeriodicPts.PermOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/PermOrbit.lean) · 30 public theorems · 5 definitions · 372 lines

This module formalizes $\sigma$-orbits (`Equiv.Perm.orbitSet`), the orbit quotient (`Equiv.Perm.OrbitQuotient`) and its canonical projection (`Equiv.Perm.mkOrbitQuotient`) built directly on `Equiv.Perm.SameCycle` and `Equiv.Perm.SameCycle.setoid`, orbit minimal periods (`Equiv.Perm.orbitMinPeriod`) built on `Function.minimalPeriod`, bridges to `MulAction.orbit` and `MulAction.period`, the orbit cardinality and orbit-period sum identities (`Equiv.Perm.card_orbitSet_eq_minimalPeriod`, `Equiv.Perm.sum_orbitMinPeriod_eq_card`) on finite spaces, and first return times to subsets under positive permutation iterates (`Equiv.Perm.IsFirstReturnTime`).

**Main declarations**

- `Equiv.Perm.orbitSet`, `Equiv.Perm.orbitSet_eq_mulAction_orbit`, `Equiv.Perm.OrbitQuotient`, `Equiv.Perm.mkOrbitQuotient`: discrete permutation orbits, `MulAction.orbit` identification, and orbit quotients over `Equiv.Perm.SameCycle`.
- `Equiv.Perm.minimalPeriod_coe_eq_mulAction_period`, `Equiv.Perm.orbitMinPeriod`, `Equiv.Perm.card_orbitSet_eq_minimalPeriod`, `Equiv.Perm.sum_orbitMinPeriod_eq_card`: orbit minimal periods lifting `Function.minimalPeriod` (`MulAction.period`), orbit cardinalities, and the orbit-period sum identity $\sum_{o \in X / {\sim_\sigma}} p_\sigma(o) = |X|$.
- `Equiv.Perm.IsFirstReturnTime`, `Equiv.Perm.isFirstReturnTime_iff`, `Equiv.Perm.IsFirstReturnTime.pos`, `Equiv.Perm.IsFirstReturnTime.pow_mem`, `Equiv.Perm.IsFirstReturnTime.not_mem_of_lt`, `Equiv.Perm.IsFirstReturnTime.unique`: first return times to subsets under permutation iterates and their uniqueness.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### Ping-Pong Families and Klein's Ping-Pong Theorem for Semigroups

`PaperLib.Dynamics.PeriodicPts.PingPong` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/PingPong.lean) · 23 public theorems · 1 definitions · 290 lines

This module defines Ping-Pong families of self-maps (`Dynamics.IsPingPongFamily`) with pairwise disjoint trapping domains $U : \alpha \to \mathrm{Set}\,V$ and basepoint $x_0 \in V$, and proves Klein's Ping-Pong theorem for endomorphism semigroups: orbit trapping inside $\{x_0\} \cup \bigcup_j U(j)$, injectivity of the basepoint word-evaluation map $w \mapsto \Phi_\phi(w)(x_0)$, free-semigroup generation (`Dynamics.IsFreeSemigroup`), infinitude of the basepoint semigroup orbit over nonempty alphabets, absence of semigroup preperiodic and map-preperiodic points throughout the basepoint orbit, and concrete positive and negative Ping-Pong witnesses on $\mathbb{N}$.

**Main declarations**

- `Dynamics.IsPingPongFamily`: Ping-Pong family predicate on $(\phi, U, x_0)$.
- `Dynamics.IsPingPongFamily.injective_evalWord_apply`, `Dynamics.IsPingPongFamily.isFreeSemigroup`, `Dynamics.IsPingPongFamily.infinite_semigroupOrbit`: Klein's Ping-Pong theorem for basepoint orbit injectivity, free endomorphism semigroup generation, and orbit infinitude.
- `Dynamics.IsPingPongFamily.not_isPreperiodic_of_mem_semigroupOrbit`, `Dynamics.IsPingPongFamily.not_isPreperiodic_basepoint`, `Dynamics.IsPingPongFamily.not_isPreperiodicMap_of_mem_semigroupOrbit`: preperiodicity avoidance along the basepoint semigroup orbit.

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Single-Map Preperiodic Loci and Commuting Iterate Invariance

`PaperLib.Dynamics.PeriodicPts.PreperiodicSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/PreperiodicSet.lean) · 22 public theorems · 1 definitions · 318 lines

This module defines the single-map preperiodic locus $\mathrm{Prep}(f)$ (`Dynamics.singlePreperiodicSet`) of a self-map $f : V \to V$ and proves its characterizations via periodic-point tails (`Function.periodicPts`) and forward-orbit finiteness, complete invariance $f^{-1}(\mathrm{Prep}(f)) = \mathrm{Prep}(f)$, iterate invariance $\mathrm{Prep}(f^{[a]}) = \mathrm{Prep}(f)$ for $a \ge 1$, equality $\mathrm{Prep}(f) = \mathrm{Prep}(g)$ for finite preperiodic loci under commuting iterates, totality on finite types, and concrete strictly preperiodic and non-preperiodic witnesses on $\mathbb{N}$.

**Main declarations**

- `Dynamics.singlePreperiodicSet`: single-map preperiodic locus $\mathrm{Prep}(f)$.
- `Dynamics.mem_singlePreperiodicSet_iff_exists_iterate_mem_periodicPts`, `Dynamics.mem_singlePreperiodicSet_iff_finite_range`, `Dynamics.singlePreperiodicSet_eq_setOf_finite_range`: periodic-tail and finite-orbit characterizations of $\mathrm{Prep}(f)$.
- `Dynamics.mapsTo_singlePreperiodicSet`, `Dynamics.preimage_singlePreperiodicSet`, `Dynamics.singlePreperiodicSet_iterate`, `Dynamics.singlePreperiodicSet_eq_of_commute_iterate_of_finite`: forward/backward invariance, iterate invariance, and equality under commuting positive iterates.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### Symmetry-Resolved Relative Periods in Equivariant Discrete Systems

`PaperLib.Dynamics.PeriodicPts.RelativePeriod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/RelativePeriod.lean) · 42 public theorems · 5 definitions · 957 lines

Flags: 2 formalization caveats

This module develops symmetry-resolved relative period theory for equivariant discrete-time dynamical systems $F : X \to X$ commuting with a group action of $\Gamma$ on $X$:

1. **Periodic-orbit integer indexing (`Dynamics.orbitPoint`)**: integer-indexed evaluation along a periodic orbit via `Int.natMod`, supporting positive and negative shifts and group-action equivariance.
2. **Relative periods & period subgroups (`Dynamics.subgroupRelPeriod`, `Dynamics.relPeriodSubgroup`, `Dynamics.quotientMap`)**: minimal positive return time $T_H(x)$ of $F^{[k]}(x)$ into the $H$-orbit $H \cdot x$, the period subgroup $\{k \in \mathbb{Z} \mid \exists h \in H,\, \mathrm{orbitPoint}_F(x, k) = h \cdot x\} = T_H(x)\mathbb{Z}$, divisibility into `Function.minimalPeriod`, subgroup monotonicity, orbit-point invariance, and identification of $T_\Gamma(x)$ with `Function.minimalPeriod` on the orbit quotient `MulAction.orbitRel.Quotient`.
3. **Relative periodic orbit factorization**: given $F^{[T_H(x)]}(x) = h \cdot x$ with $h \in H$, iterate power formula $F^{[k T_H(x)]}(x) = h^k \cdot x$, factorization $\mathrm{minimalPeriod}_F(x) = T_H(x) \cdot \mathrm{period}_h(x)$ via `MulAction.period`, divisibility into `orderOf`, equality when `Subgroup.zpowers` is disjoint from `MulAction.stabilizer`, and the prime-order subgroup dichotomy.
4. **Sequence periods & coordinate LCM (`Dynamics.seqPeriod`)**: least positive period of sequences `ℕ → Y`, divisibility for $H$-invariant and finite-exponent $H$-equivariant observables, finite-product coordinate LCM factorization, drift-permutation invariance, and cyclic-shift time-average balance over `ZMod d`.
5. **Concrete `[Nontrivial]` witnesses**: separation examples on `ZMod 6` with cyclic subgroup actions illustrating $1 < T_H(x) < \mathrm{minimalPeriod}_F(x)$, full `orderOf` realization under trivial stabilizer, and strict `MulAction.period < orderOf` under nontrivial stabilizer.

**Main declarations**

- `Dynamics.orbitPoint`, `Dynamics.orbitPoint_zero`, `Dynamics.orbitPoint_natCast`, `Dynamics.orbitPoint_add`, `Dynamics.orbitPoint_smul`: periodic-orbit integer indexing.
- `Dynamics.subgroupRelPeriod`, `Dynamics.relPeriodSubgroup`, `Dynamics.quotientMap`, `Dynamics.relPeriod_dvd_minimalPeriod`, `Dynamics.relPeriod_dvd_of_le`, `Dynamics.relPeriod_iterate`, `Dynamics.relPeriod_top_eq_minimalPeriod_quotient`: relative periods, integer period subgroups, and orbit-quotient minimal periods.
- `Dynamics.iterate_mul_relPeriod`, `Dynamics.minimalPeriod_eq_relPeriod_mul_period`, `Dynamics.mulAction_period_dvd_orderOf`, `Dynamics.mulAction_period_eq_orderOf_of_disjoint_stabilizer`, `Dynamics.minimalPeriod_dvd_card_mul_relPeriod`: relative orbit factorization and prime-order dichotomy.
- `Dynamics.seqPeriod`, `Dynamics.seqPeriod_invariant_observable_dvd_relPeriod`, `Dynamics.seqPeriod_equivariant_observable_dvd`, `Dynamics.finset_lcm_seqPeriod_eq_minimalPeriod`, `Dynamics.seqPeriod_coord_perm_invariant`, `Dynamics.sum_range_cyclic_shift_eq_const`, `Dynamics.sum_range_cyclic_shift_eq_mul`: sequence periods, observable/coordinate divisibility, and cyclic-shift time-average balance.

**Sources**: [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### Endomorphism Word Semigroups and Semigroup Preperiodicity

`PaperLib.Dynamics.PeriodicPts.SemigroupPreperiodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/SemigroupPreperiodic.lean) · 62 public theorems · 9 definitions · 579 lines

This module formalizes composite word evaluation (`Dynamics.evalWord`) for families of self-maps $\phi : \alpha \to (V \to V)$, the generated endomorphism semigroup (`Dynamics.generatedSemigroup`) and its word-length filtrations (`Dynamics.mapsOfLength`, `Dynamics.mapsOfLengthLe`), total semigroup orbits (`Dynamics.semigroupOrbit`), free endomorphism semigroups (`Dynamics.IsFreeSemigroup`), and semigroup preperiodic and map-preperiodic points (`Dynamics.IsPreperiodic`, `Dynamics.IsPreperiodicMap`), including their orbit-and-stratum characterizations, equivalence under freeness, bridge from single-generator preperiodicity (`Dynamics.singlePreperiodicSet`), and concrete non-vacuity and separation witnesses on $\mathbb{N}$ and $\mathbb{Z}$.

**Main declarations**

- `Dynamics.evalWord`, `Dynamics.generatedSemigroup`, `Dynamics.mapsOfLength`, `Dynamics.mapsOfLengthLe`, `Dynamics.semigroupOrbit`: composite word evaluation, generated endomorphism monoid, word-length filtrations, and total semigroup orbits.
- `Dynamics.IsFreeSemigroup`, `Dynamics.IsFreeSemigroup.disjoint_mapsOfLength`, `Dynamics.IsFreeSemigroup.infinite_generatedSemigroup`: free endomorphism semigroups, disjoint homogeneous length strata, and infinitude over nonempty alphabets.
- `Dynamics.IsPreperiodic`, `Dynamics.IsPreperiodicMap`, `Dynamics.IsFreeSemigroup.isPreperiodicMap_iff_isPreperiodic`, `Dynamics.isPreperiodic_of_mem_singlePreperiodicSet`: semigroup preperiodicity, map-preperiodicity, equivalence under freeness, and single-map preperiodic inclusion.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Howie 1995](https://doi.org/10.1093/oso/9780198511946.001.0001), *Fundamentals of Semigroup Theory*


### Vellekoop--Berglund Theorem: Topological Transitivity Implies Devaney Chaos on Intervals

`PaperLib.Dynamics.PeriodicPts.TransitiveInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PeriodicPts/TransitiveInterval.lean) · 7 public theorems · 0 definitions · 728 lines

This module proves the Vellekoop--Berglund theorem (Sharkovsky, Auslander--Yorke / Vellekoop--Berglund): every continuous, topologically transitive self-map of a nondegenerate real interval (any order-connected subset $L \subseteq \mathbb{R}$ with nonempty interior) has a dense set of periodic points and is therefore Devaney chaotic. The proof avoids Baire category arguments by decomposing the forward orbit of a periodic-point-free open interval into finitely many cyclic connected components and analyzing the induced first-return map on the closure of the initial component.

**Main declarations**

- `Dynamics.not_isOpen_singleton_of_ordConnected_interior_nonempty`: no point of an order-connected real subset with nonempty interior is isolated in the subspace topology.
- `Dynamics.isTopologicallyTransitive_iff_pos_iterate`, `Dynamics.IsTopologicallyTransitive.exists_pos_iterate_image_inter_nonempty`: equivalence and extraction of strictly positive hitting times ($n > 0$) on Hausdorff spaces with no isolated points.
- `Dynamics.dense_periodicPts_of_isTopologicallyTransitive`: every continuous, topologically transitive self-map of an order-connected subset $L \subseteq \mathbb{R}$ with nonempty interior has dense periodic points.
- `Dynamics.isDevaneyChaotic_of_isTopologicallyTransitive`: every continuous, topologically transitive self-map of such $L \subseteq \mathbb{R}$ is Devaney chaotic.
- `Dynamics.dense_periodicPts_of_isTopologicallyTransitive_Icc`, `Dynamics.isDevaneyChaotic_of_isTopologicallyTransitive_Icc`: specializations to compact nondegenerate intervals $[a, b]$ with $a < b$.

**Sources**: [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Vellekoop & Berglund 1994](https://doi.org/10.1080/00029890.1994.11996955), *On Intervals, Transitivity = Chaos*; [Banks, Brooks, Cairns et al. 1992](https://doi.org/10.1080/00029890.1992.11995856), *On Devaney's Definition of Chaos*


