# Dynamic Network Transport

Area `PaperLib.Optimization.DynamicNetworkTransport` of DeepMind's PaperLib: 7 modules, 147 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConnectedNetworkFlow` | 4 | Connected-Graph Feasibility and Existence for Continuous Dynamic Network Flows |
| `ContinuousFlow` | 2 | Compactness and Existence of Optimal Continuous Dynamic Network Flows |
| `ContinuousTraj` | 33 | Continuous-Time Network Kinetic Action and Continuity Trajectories |
| `ContinuousUniqueness` | 3 | Uniqueness of Finite-Action Continuous Flows and Infinite-Action Non-Uniqueness |
| `ContinuousWeakLSC` | 2 | Weak Lower Semicontinuity of Continuous Dynamic Network Actions |
| `KineticAction` | 33 | Extended-Real Perspective Functional and Discrete Dynamic Network Kinetic Action |
| `NetworkIncidence` | 70 | Discrete-Time Network Incidence Calculus and Trajectory Operators |

### Connected-Graph Feasibility and Existence for Continuous Dynamic Network Flows

`PaperLib.Optimization.DynamicNetworkTransport.ConnectedNetworkFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicNetworkTransport/ConnectedNetworkFlow.lean) · 4 public theorems · 1 definitions · 349 lines

Bidirectional walk-flux decomposition, zero-sum divergence surjectivity, and existence of finite-action optimal continuous-time Benamou--Brenier dynamic network flows on connected directed graphs:

1. **Walk-flux decomposition and nonnegative divergence surjectivity**: `Optimization.exists_nonneg_networkDivergence_eq_of_connected_bidirectional`.
2. **Connected-graph finite-action feasibility and optimality**: `Optimization.exists_finiteAction_admissibleContinuousFlows_of_pos`, `Optimization.exists_finiteAction_admissibleContinuousFlows_of_connected_pos`, and `Optimization.exists_isMinOn_continuousNetworkAction_of_connected_pos`.

**Main declarations**

- `Optimization.exists_nonneg_networkDivergence_eq_of_connected_bidirectional`, `Optimization.exists_finiteAction_admissibleContinuousFlows_of_pos`, `Optimization.exists_finiteAction_admissibleContinuousFlows_of_connected_pos`, `Optimization.exists_isMinOn_continuousNetworkAction_of_connected_pos`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.ConnectedNetworkFlow (Connected-Graph Feasibility and Existence for Continuous Dynamic Network Flows). (4 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians: Calculus of Variations, PDEs, and Modeling*; [Benamou & Brenier 2000](https://doi.org/10.1007/s002110050002), *A computational fluid mechanics solution to the Monge-Kantorovich mass transfer problem*; [Maas 2011](https://doi.org/10.1016/j.jfa.2011.06.009), *Gradient flows of the entropy for finite Markov chains*; [Balder 1987](https://doi.org/10.1016/0362-546x(87)90092-7), *Necessary and sufficient conditions for L1-strong- weak lower semicontinuity of integral functionals*


### Compactness and Existence of Optimal Continuous Dynamic Network Flows

`PaperLib.Optimization.DynamicNetworkTransport.ContinuousFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicNetworkTransport/ContinuousFlow.lean) · 2 public theorems · 0 definitions · 876 lines

Compactness of uniformly capacity-bounded trajectory families via Arzelà--Ascoli, weak-$^*$ compactness in $L^2((0, 1); \mathbb{R}^{C \times E})$, Carathéodory measurability of time-varying capacities, and existence of optimal capacity-constrained dynamic network flows:

1. `Optimization.exists_isMinOn_multiCommodityNetworkAction`: existence of a finite-action minimizer in `Optimization.AdmissibleContinuousMultiFlows` under Carathéodory regularity, concavity in density, and a uniform upper bound on capacities `Q`.
2. `Optimization.exists_isMinOn_continuousNetworkAction`: single-commodity specialization via `PUnit` reduction.

**Main declarations**

- `Optimization.exists_isMinOn_multiCommodityNetworkAction`, `Optimization.exists_isMinOn_continuousNetworkAction`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.ContinuousFlow (Compactness and Existence of Optimal Continuous Dynamic Network Flows). (2 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians: Calculus of Variations, PDEs, and Modeling*; [Benamou & Brenier 2000](https://doi.org/10.1007/s002110050002), *A computational fluid mechanics solution to the Monge-Kantorovich mass transfer problem*; [Maas 2011](https://doi.org/10.1016/j.jfa.2011.06.009), *Gradient flows of the entropy for finite Markov chains*; [Balder 1987](https://doi.org/10.1016/0362-546x(87)90092-7), *Necessary and sufficient conditions for L1-strong- weak lower semicontinuity of integral functionals*


### Continuous-Time Network Kinetic Action and Continuity Trajectories

`PaperLib.Optimization.DynamicNetworkTransport.ContinuousTraj` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicNetworkTransport/ContinuousTraj.lean) · 33 public theorems · 6 definitions · 704 lines

Continuous-time Benamou--Brenier network kinetic energy, integral continuity trajectories, and convex capacity-constrained flow sets on finite directed graphs:

1. **Instantaneous kinetic energy and action**: `Optimization.networkKineticEnergy`, `Optimization.continuousNetworkAction`, `Optimization.multiCommodityNetworkAction`, joint convexity, midpoint proportionality characterization (`Optimization.networkKineticEnergy_midpoint_eq_iff`), and lower semicontinuity (`Optimization.lowerSemicontinuous_networkKineticEnergy`).
2. **Continuous-time continuity equation on graphs**: `Optimization.IsContinuousNetworkTraj`, endpoint and continuity properties, almost-everywhere differentiability (`Optimization.IsContinuousNetworkTraj.ae_hasDerivAt`), classical Fundamental Theorem of Calculus bridges (`Optimization.IsContinuousNetworkTraj.of_hasDerivAt`, `Optimization.IsContinuousNetworkTraj.of_continuousOn_hasDerivAt`), mass conservation (`Optimization.IsContinuousNetworkTraj.sum_eq`), and linearity closure.
3. **Admissible capacity-constrained continuous flows**: `Optimization.AdmissibleContinuousMultiFlows`, `Optimization.AdmissibleContinuousFlows`, single-commodity equivalence (`Optimization.mem_admissibleContinuousFlows_iff_multi`), and convexity under concave capacities.

**Main declarations**

- `Optimization.networkKineticEnergy`, `Optimization.networkKineticEnergy_def`, `Optimization.networkKineticEnergy_zero_right`, `Optimization.networkKineticEnergy_convex_comb_le`, `Optimization.networkKineticEnergy_midpoint_eq_iff`, `Optimization.lowerSemicontinuous_networkKineticEnergy`.
- `Optimization.continuousNetworkAction`, `Optimization.continuousNetworkAction_def`, `Optimization.continuousNetworkAction_zero_right`, `Optimization.continuousNetworkAction_congr_ae`, `Optimization.continuousNetworkAction_convex_comb_le`.
- `Optimization.multiCommodityNetworkAction`, `Optimization.multiCommodityNetworkAction_def`, `Optimization.multiCommodityNetworkAction_zero_right`, `Optimization.multiCommodityNetworkAction_punit`, `Optimization.multiCommodityNetworkAction_congr_ae`, `Optimization.multiCommodityNetworkAction_convex_comb_le`.
- `Optimization.IsContinuousNetworkTraj`, `Optimization.isContinuousNetworkTraj_def`, `Optimization.isContinuousNetworkTraj_iff`, `Optimization.IsContinuousNetworkTraj.at_zero`, `Optimization.IsContinuousNetworkTraj.at_one`, `Optimization.intervalIntegrable_networkDivergence`, `Optimization.IsContinuousNetworkTraj.continuousOn`, `Optimization.IsContinuousNetworkTraj.aestronglyMeasurable`, `Optimization.IsContinuousNetworkTraj.ae_hasDerivAt`, `Optimization.IsContinuousNetworkTraj.of_hasDerivAt`, `Optimization.IsContinuousNetworkTraj.of_continuousOn_hasDerivAt`, `Optimization.IsContinuousNetworkTraj.sum_eq`, `Optimization.IsContinuousNetworkTraj.convex_comb`.
- `Optimization.AdmissibleContinuousMultiFlows`, `Optimization.AdmissibleContinuousFlows`, `Optimization.mem_admissibleContinuousFlows_iff_multi`, `Optimization.convex_admissibleContinuousMultiFlows`, `Optimization.convex_admissibleContinuousFlows`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.ContinuousTraj (Continuous-Time Network Kinetic Action and Continuity Trajectories). (15 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.ContinuousTraj (Continuous-Time Network Kinetic Action and Continuity Trajectories). (15 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.ContinuousTraj (Continuous-Time Network Kinetic Action and Continuity Trajectories). (3 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians: Calculus of Variations, PDEs, and Modeling*; [Benamou & Brenier 2000](https://doi.org/10.1007/s002110050002), *A computational fluid mechanics solution to the Monge-Kantorovich mass transfer problem*; [Maas 2011](https://doi.org/10.1016/j.jfa.2011.06.009), *Gradient flows of the entropy for finite Markov chains*; [Balder 1987](https://doi.org/10.1016/0362-546x(87)90092-7), *Necessary and sufficient conditions for L1-strong- weak lower semicontinuity of integral functionals*


### Uniqueness of Finite-Action Continuous Flows and Infinite-Action Non-Uniqueness

`PaperLib.Optimization.DynamicNetworkTransport.ContinuousUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicNetworkTransport/ContinuousUniqueness.lean) · 3 public theorems · 0 definitions · 1,172 lines

Uniqueness of finite-action minimizers via Hellinger $\varepsilon$-regularization and an explicit connected-graph counterexample showing that infinite-action minimizers need not be unique:

1. **Hellinger $\varepsilon$-regularization uniqueness**: `Optimization.unique_isMinOn_multiCommodityNetworkAction` and `Optimization.unique_isMinOn_continuousNetworkAction`.
2. **Infinite-action non-uniqueness under Greenshields capacities**: `Optimization.exists_two_infiniteAction_minimizers_continuousFlows`.

**Main declarations**

- `Optimization.unique_isMinOn_multiCommodityNetworkAction`, `Optimization.unique_isMinOn_continuousNetworkAction`.
- `Optimization.exists_two_infiniteAction_minimizers_continuousFlows`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.ContinuousUniqueness (Uniqueness of Finite-Action Continuous Flows and Infinite-Action Non-Uniqueness). (3 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians: Calculus of Variations, PDEs, and Modeling*; [Benamou & Brenier 2000](https://doi.org/10.1007/s002110050002), *A computational fluid mechanics solution to the Monge-Kantorovich mass transfer problem*; [Maas 2011](https://doi.org/10.1016/j.jfa.2011.06.009), *Gradient flows of the entropy for finite Markov chains*; [Balder 1987](https://doi.org/10.1016/0362-546x(87)90092-7), *Necessary and sufficient conditions for L1-strong- weak lower semicontinuity of integral functionals*


### Weak Lower Semicontinuity of Continuous Dynamic Network Actions

`PaperLib.Optimization.DynamicNetworkTransport.ContinuousWeakLSC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicNetworkTransport/ContinuousWeakLSC.lean) · 2 public theorems · 1 definitions · 573 lines

Dual variational representation of the extended-real kinetic perspective functional and weak-$^*$ lower semicontinuity of single- and multi-commodity continuous-time Benamou--Brenier dynamic network actions:

1. `Optimization.continuousNetworkAction_le_liminf`: weak lower semicontinuity of `Optimization.continuousNetworkAction` under pointwise a.e. convergence of uniformly bounded nonnegative vertex densities and weak-$^*$ convergence of edge momentum fluxes against bounded measurable test functions.
2. `Optimization.multiCommodityNetworkAction_le_liminf`: extension to weighted multi-commodity continuous-time network actions (with real weights clamped via `ENNReal.ofReal`).

**Main declarations**

- `Optimization.continuousNetworkAction_le_liminf`, `Optimization.multiCommodityNetworkAction_le_liminf`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.ContinuousWeakLSC (Weak Lower Semicontinuity of Continuous Dynamic Network Actions). (2 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians: Calculus of Variations, PDEs, and Modeling*; [Benamou & Brenier 2000](https://doi.org/10.1007/s002110050002), *A computational fluid mechanics solution to the Monge-Kantorovich mass transfer problem*; [Maas 2011](https://doi.org/10.1016/j.jfa.2011.06.009), *Gradient flows of the entropy for finite Markov chains*; [Balder 1987](https://doi.org/10.1016/0362-546x(87)90092-7), *Necessary and sufficient conditions for L1-strong- weak lower semicontinuity of integral functionals*


### Extended-Real Perspective Functional and Discrete Dynamic Network Kinetic Action

`PaperLib.Optimization.DynamicNetworkTransport.KineticAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicNetworkTransport/KineticAction.lean) · 33 public theorems · 3 definitions · 1,467 lines

Variational kinetic perspective functional and discrete-time Benamou--Brenier dynamic network transport on finite directed graphs:

1. **Extended-real perspective functional**: `Optimization.ennKineticTerm`, dual variational representation (`Optimization.ennKineticTerm_eq_iSup_nat`), joint convexity (`Optimization.ennKineticTerm_convex_comb_le`), midpoint equality characterization (`Optimization.ennKineticTerm_midpoint_eq_iff`), same-sign strict monotonicity (`Optimization.same_sign_of_ennKineticTerm_midpoint_eq`), lower semicontinuity (`Optimization.lowerSemicontinuous_ennKineticTerm`), and quadratic lower bound (`Optimization.ofReal_sq_div_two_le_ennKineticTerm`).
2. **Discrete dynamic network kinetic action**: `Optimization.discreteKineticAction`, `Optimization.admissibleDiscreteFlows`, convexity (`Optimization.discreteKineticAction_convex_comb_le`, `Optimization.convexOn_discreteKineticAction`), lower semicontinuity (`Optimization.lowerSemicontinuous_discreteKineticAction`), graph-connectivity feasibility (`Optimization.exists_networkDivergence_eq_of_connected`, `Optimization.connected_flow_nonempty_of_pos`), existence (`Optimization.exists_isMinOn_discreteKineticAction`, `Optimization.exists_isMinOn_discreteKineticAction_of_connected`), and uniqueness (`Optimization.eq_mul_of_isMinOn_discreteKineticAction`, `Optimization.eq_snd_of_isMinOn_discreteKineticAction_of_fst_eq`, `Optimization.eq_fst_of_isMinOn_discreteKineticAction_of_snd_eq`, `Optimization.unique_isMinOn_discreteKineticAction_of_le_one`, `Optimization.unique_isMinOn_discreteKineticAction`).

**Main declarations**

- `Optimization.ennKineticTerm`, `Optimization.ennKineticTerm_def`, `Optimization.ennKineticTerm_zero_right`, `Optimization.ennKineticTerm_of_pos`, `Optimization.ennKineticTerm_top_of_nonpos`, `Optimization.ennKineticTerm_smul_of_pos`, `Optimization.ennKineticTerm_eq_iSup_nat`, `Optimization.ennKineticTerm_convex_comb_le`, `Optimization.ennKineticTerm_midpoint_eq_iff`, `Optimization.same_sign_of_ennKineticTerm_midpoint_eq`, `Optimization.lowerSemicontinuous_ennKineticTerm`, `Optimization.ofReal_sq_div_two_le_ennKineticTerm`.
- `Optimization.discreteKineticAction`, `Optimization.admissibleDiscreteFlows`, `Optimization.convexOn_discreteKineticAction`, `Optimization.lowerSemicontinuous_discreteKineticAction`, `Optimization.isCompact_sublevelSet_discreteKineticAction`, `Optimization.exists_networkDivergence_eq_of_connected`, `Optimization.admissibleDiscreteFlows_nonempty_of_connected`, `Optimization.connected_flow_nonempty_of_pos`, `Optimization.exists_isMinOn_discreteKineticAction`, `Optimization.exists_isMinOn_discreteKineticAction_of_connected`, `Optimization.eq_mul_of_isMinOn_discreteKineticAction`, `Optimization.eq_snd_of_isMinOn_discreteKineticAction_of_fst_eq`, `Optimization.eq_fst_of_isMinOn_discreteKineticAction_of_snd_eq`, `Optimization.unique_isMinOn_discreteKineticAction_of_le_one`, `Optimization.unique_isMinOn_discreteKineticAction`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.KineticAction (Extended-Real Perspective Functional and Discrete Dynamic Network Kinetic Action). (15 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.KineticAction (Extended-Real Perspective Functional and Discrete Dynamic Network Kinetic Action). (15 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.KineticAction (Extended-Real Perspective Functional and Discrete Dynamic Network Kinetic Action). (3 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians: Calculus of Variations, PDEs, and Modeling*; [Benamou & Brenier 2000](https://doi.org/10.1007/s002110050002), *A computational fluid mechanics solution to the Monge-Kantorovich mass transfer problem*; [Maas 2011](https://doi.org/10.1016/j.jfa.2011.06.009), *Gradient flows of the entropy for finite Markov chains*; [Balder 1987](https://doi.org/10.1016/0362-546x(87)90092-7), *Necessary and sufficient conditions for L1-strong- weak lower semicontinuity of integral functionals*


### Discrete-Time Network Incidence Calculus and Trajectory Operators

`PaperLib.Optimization.DynamicNetworkTransport.NetworkIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DynamicNetworkTransport/NetworkIncidence.lean) · 70 public theorems · 21 definitions · 871 lines

Foundational graph incidence, simplex density, and discrete-time block difference/divergence infrastructure for dynamic optimal transport on finite directed networks:

1. **Graph incidence, divergence, and arrow assignments**: `Optimization.DirectedArrow`, `Optimization.toNetworkAssignment`, `Optimization.ofNetworkAssignment`, `Optimization.networkAssignmentEquiv`, `Optimization.networkGradient`, `Optimization.networkDivergence`, `Optimization.networkDivergence_eq_excessAt` (bridging to `TauCeti.excessAt`), `Optimization.dotProduct_networkDivergence`, `Optimization.sum_networkDivergence_eq_zero`, and `Optimization.underlyingSimpleGraph`.
2. **Vertex probability simplex and midpoint edge density**: `Optimization.networkSimplex` bridged to `Convexity.StdSimplex` (`Optimization.mem_networkSimplex_iff_mem_stdSimplex`), convexity, closedness, compactness, coordinate bounds, `Optimization.sum_add_networkDivergence_eq_one`, and `Optimization.midpointEdgeDensity` with `[0, 1]` bounds on `networkSimplex V`.
3. **Discrete-time trajectory and block operators**: `Optimization.fullDensityTrajectory`, `Optimization.timeStepDiff`, `Optimization.timeStepDiffLinear`, `Optimization.timeStepDiffOffset`, `Optimization.timeStepDiff_eq_linear_add`, `Optimization.blockDivergence`, `Optimization.timeStepDiffAdjoint`, `Optimization.sum_dotProduct_timeStepDiffLinear`, `Optimization.timeStepDiffAdjoint_timeStepDiffLinear_apply`, `Optimization.sum_dotProduct_timeStepDiffLinear_pos`, and `Optimization.sum_fullDensityTrajectory_eq_one_of_continuity`.
4. **Bidirectional three-vertex path graph witnesses**: `Optimization.path3Tail`, `Optimization.path3Head`, `Optimization.connected_underlyingSimpleGraph_path3`, `Optimization.not_adj_zero_two_underlyingSimpleGraph_path3`, `Optimization.networkDivergence_path3_apply`, and `Optimization.path3Flux_continuity`.

**Main declarations**

- `Optimization.DirectedArrow`, `Optimization.toNetworkAssignment`, `Optimization.ofNetworkAssignment`, `Optimization.networkAssignmentEquiv`.
- `Optimization.networkGradient`, `Optimization.networkDivergence`, `Optimization.networkDivergence_eq_excessAt`, `Optimization.dotProduct_networkDivergence`, `Optimization.sum_networkDivergence_eq_zero`, `Optimization.underlyingSimpleGraph`.
- `Optimization.networkSimplex`, `Optimization.mem_networkSimplex_iff_mem_stdSimplex`, `Optimization.convex_networkSimplex`, `Optimization.isClosed_networkSimplex`, `Optimization.isCompact_networkSimplex`, `Optimization.nonneg_of_mem_networkSimplex`, `Optimization.apply_le_one_of_mem_networkSimplex`, `Optimization.sum_add_networkDivergence_eq_one`.
- `Optimization.midpointEdgeDensity`, `Optimization.midpointEdgeDensity_nonneg`, `Optimization.midpointEdgeDensity_le_one`.
- `Optimization.fullDensityTrajectory`, `Optimization.timeStepDiff`, `Optimization.timeStepDiffLinear`, `Optimization.timeStepDiffOffset`, `Optimization.timeStepDiff_eq_linear_add`, `Optimization.blockDivergence`, `Optimization.timeStepDiffAdjoint`, `Optimization.sum_dotProduct_timeStepDiffLinear`, `Optimization.timeStepDiffAdjoint_timeStepDiffLinear_apply`, `Optimization.sum_dotProduct_timeStepDiffLinear_pos`, `Optimization.sum_fullDensityTrajectory_eq_one_of_continuity`.
- `Optimization.path3Tail`, `Optimization.path3Head`, `Optimization.connected_underlyingSimpleGraph_path3`, `Optimization.path3Flux_continuity`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.NetworkIncidence (Discrete-Time Network Incidence Calculus and Trajectory Operators). (15 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.NetworkIncidence (Discrete-Time Network Incidence Calculus and Trajectory Operators). (15 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.NetworkIncidence (Discrete-Time Network Incidence Calculus and Trajectory Operators). (15 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.NetworkIncidence (Discrete-Time Network Incidence Calculus and Trajectory Operators). (15 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DynamicNetworkTransport.NetworkIncidence (Discrete-Time Network Incidence Calculus and Trajectory Operators). (10 declarations; Benamou & Brenier 2000; Maas 2011; Balder 1987)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians: Calculus of Variations, PDEs, and Modeling*; [Benamou & Brenier 2000](https://doi.org/10.1007/s002110050002), *A computational fluid mechanics solution to the Monge-Kantorovich mass transfer problem*; [Maas 2011](https://doi.org/10.1016/j.jfa.2011.06.009), *Gradient flows of the entropy for finite Markov chains*; [Balder 1987](https://doi.org/10.1016/0362-546x(87)90092-7), *Necessary and sufficient conditions for L1-strong- weak lower semicontinuity of integral functionals*


