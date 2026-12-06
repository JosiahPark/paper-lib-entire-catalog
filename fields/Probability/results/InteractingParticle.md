# Interacting Particle

Area `PaperLib.Probability.InteractingParticle` of DeepMind's PaperLib: 16 modules, 762 public theorems, 178 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianSandpile/Basic` | 96 | Abelian Sandpile Graphs, Reduced Laplacians, and the Least Action Principle |
| `AbelianSandpile/BurningBijection` | 57 | Rooted Spanning Trees and the Abelian Sandpile Burning Bijection |
| `AbelianSandpile/Divisible` | 71 | Divisible Sandpiles, Discrete Minimum Principle, and Least Action Principle |
| `AbelianSandpile/MarkovChain` | 58 | Abelian Sandpile Markov Chain, Dhar's Burning Criterion, and Sandpile Group |
| `CellularAutomaton/Basic` | 107 | Configuration Spaces, Cylinder Weak Convergence, and Probabilistic Cellular Automata |
| `CellularAutomaton/Ergodicity` | 60 | Stationary Measures, Krylov–Bogolyubov Averaging, and Ergodicity of Cellular Automata |
| `CutDistMeanFieldInterop/MeanFieldBridge` | 49 | Graphon Cut Distance and Mean-Field Spin/Voter Energy Bridge |
| `ExclusionClockSpace` | 34 | Canonical Poisson Bond-Clock Probability Space for Symmetric Exclusion Processes |
| `ExclusionFiniteVolume` | 11 | Finite-Volume Exclusion Process: Markov Property, Dynkin Martingales, Time-Reversal, and $L^4$ BDG |
| `ExclusionGraphicalPath` | 12 | Càdlàg Graphical Exclusion Path, Canonical Law, and Finite-Volume Convergence |
| `ExclusionKipnisVaradhan` | 6 | Symmetric Exclusion Process: Kipnis–Varadhan Inequality and Infinite-Volume Path Laws |
| `ExclusionRingChains` | 20 | Monotone Ring Chains, Good Clock Events, and Finite-Volume Estimates for Exclusion Processes |
| `ExclusionSemigroup` | 31 | Symmetric Exclusion Semigroup, Generator, Resolvent, and Variational Energy Bound |
| `ExclusionStirring` | 33 | Graphical Stirring Bijections and Finite-Volume Stabilization |
| `GibbsIsing/DobrushinUniquenessGKS` | 52 | Dobrushin Uniqueness, Glauber Rapid Mixing, Ising GKS Inequalities, and Pressure Bounds |
| `PMFFinsuppProdChainInterop/ProductChainBridge` | 65 | Cross-Silo Bridges for `PMF.eventProb`, `Finsupp.l1Norm`, and `piWeight` |

### Abelian Sandpile Graphs, Reduced Laplacians, and the Least Action Principle

`PaperLib.Probability.InteractingParticle.AbelianSandpile.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/AbelianSandpile/Basic.lean) · 96 public theorems · 20 definitions · 1,064 lines

Flags: 3 formalization caveats

Combinatorial, linear-algebraic, and variational foundations of the Abelian sandpile model on finite loopless multigraphs with a distinguished sink vertex (`none : Option V`), including positive definiteness and the discrete minimum principle for `reducedLapMatrix`, Abelian toppling commutativity, unique odometer and stabilization via the Least Action Principle, and Abelian addition commutation `(σ° + τ)° = (σ + τ)°`.

**Main declarations**

- `PaperLib.ProbabilityTheory.SandpileGraph`, `PaperLib.ProbabilityTheory.SandpileGraph.supportGraph`, `PaperLib.ProbabilityTheory.SandpileGraph.ofSimpleGraph`, `PaperLib.SimpleGraph.wiredSandpileGraph`.
- `PaperLib.ProbabilityTheory.SandpileGraph.deg`, `PaperLib.ProbabilityTheory.SandpileGraph.deg_some_pos`, `PaperLib.ProbabilityTheory.SandpileGraph.lapMatrix`, `PaperLib.ProbabilityTheory.SandpileGraph.reducedLapMatrix`, `PaperLib.ProbabilityTheory.SandpileGraph.reducedLapMatrix_isSymm`, `PaperLib.ProbabilityTheory.SandpileGraph.reducedLapMatrix_mulVec_one`, `PaperLib.ProbabilityTheory.SandpileGraph.reducedLapMatrix_posDef`, `PaperLib.ProbabilityTheory.SandpileGraph.reducedLapMatrix_det_pos`, `PaperLib.ProbabilityTheory.SandpileGraph.reducedLapMatrix_mulVec_injective`, `PaperLib.ProbabilityTheory.SandpileGraph.nonneg_of_reducedLapMatrix_mulVec_nonneg`, `PaperLib.ProbabilityTheory.SandpileGraph.exists_pos_reducedLapMatrix_mulVec`.
- `PaperLib.ProbabilityTheory.SandpileGraph.topple`, `PaperLib.ProbabilityTheory.SandpileGraph.topple_comm`, `PaperLib.ProbabilityTheory.SandpileGraph.IsStable`, `PaperLib.ProbabilityTheory.SandpileGraph.StableConfig`, `PaperLib.ProbabilityTheory.SandpileGraph.maxConfig`, `PaperLib.ProbabilityTheory.SandpileGraph.natTopple`, `PaperLib.ProbabilityTheory.SandpileGraph.applySeq`, `PaperLib.ProbabilityTheory.SandpileGraph.IsLegalTopplingSeq`, `PaperLib.ProbabilityTheory.SandpileGraph.IsStabilizing`, `PaperLib.ProbabilityTheory.SandpileGraph.exists_isStabilizing`, `PaperLib.ProbabilityTheory.SandpileGraph.count_le_of_isLegalTopplingSeq_of_isStabilizing`, `PaperLib.ProbabilityTheory.SandpileGraph.exists_complete_legalTopplingSeq`, `PaperLib.ProbabilityTheory.SandpileGraph.odometer`, `PaperLib.ProbabilityTheory.SandpileGraph.stabilize`, `PaperLib.ProbabilityTheory.SandpileGraph.odometer_isStabilizing`, `PaperLib.ProbabilityTheory.SandpileGraph.odometer_le_of_isStabilizing`, `PaperLib.ProbabilityTheory.SandpileGraph.avalanche`, `PaperLib.ProbabilityTheory.SandpileGraph.stabilize_add_left`, `PaperLib.ProbabilityTheory.SandpileGraph.odometer_add_left`, `PaperLib.ProbabilityTheory.triangleSandpileGraph`.

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Dhar 1990](https://doi.org/10.1103/physrevlett.64.1613), *Self-organized critical state of sandpile automaton models*; [Dhar 1999](https://doi.org/10.1016/s0378-4371(98)00493-2), *The Abelian sandpile and related models*; [Holroyd, Levine, Mészáros et al. 2008](https://doi.org/10.1007/978-3-7643-8786-0_17), *Chip-Firing and Rotor-Routing on Directed Graphs*


### Rooted Spanning Trees and the Abelian Sandpile Burning Bijection

`PaperLib.Probability.InteractingParticle.AbelianSandpile.BurningBijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/AbelianSandpile/BurningBijection.lean) · 57 public theorems · 23 definitions · 1,161 lines

Combinatorial and probabilistic theory of the Majumdar–Dhar and Levine–Peres burning bijection on `PaperLib.ProbabilityTheory.SandpileGraph V` under standard Lean axioms. For any local family of strict linear orders on incident darts, we construct an explicit bijection between sink-rooted spanning trees `G.RootedSpanningTree` and Dhar's burning configurations `{η : G.StableConfig // G.stabilize (fun v ↦ η.1 v + G.mult (some v) none) = η}`, identify the parallel-wave burning shells of `G.treeSandpile ord T` with level sets of tree distance to the sink, bridge `G.RootedSpanningTree` to `G.supportGraph.spanningTrees` on unit-multiplicity graphs, and push forward the uniform law on rooted spanning trees to the uniform law on burning states.

**Main declarations**

- `PaperLib.ProbabilityTheory.SandpileGraph.Dart`, `PaperLib.ProbabilityTheory.SandpileGraph.RootedSpanningTree`, `PaperLib.ProbabilityTheory.SandpileGraph.RootedSpanningTree.treeDist`, `PaperLib.ProbabilityTheory.SandpileGraph.RootedSpanningTree.toSupportSpanningTree`, `PaperLib.ProbabilityTheory.SandpileGraph.rootedSpanningTreeEquivSpanningTrees`.
- `PaperLib.ProbabilityTheory.SandpileGraph.defaultDartOrder`, `PaperLib.ProbabilityTheory.SandpileGraph.RootedSpanningTree.burningExcessA`, `PaperLib.ProbabilityTheory.SandpileGraph.RootedSpanningTree.burningExcessB`, `PaperLib.ProbabilityTheory.SandpileGraph.treeSandpile`, `PaperLib.ProbabilityTheory.SandpileGraph.treeSandpile_eq_deg_sub_one_iff`.
- `PaperLib.ProbabilityTheory.SandpileGraph.burningVisited`, `PaperLib.ProbabilityTheory.SandpileGraph.burningShell`, `PaperLib.ProbabilityTheory.SandpileGraph.iUnion_burningShell_eq_univ_iff`, `PaperLib.ProbabilityTheory.SandpileGraph.burningShell_treeSandpile`, `PaperLib.ProbabilityTheory.SandpileGraph.burningEquiv`, `PaperLib.ProbabilityTheory.SandpileGraph.map_treeSandpile_uniformOn_univ`, `PaperLib.ProbabilityTheory.triangleSandpileGraph_card_rootedSpanningTree`, `PaperLib.ProbabilityTheory.triangleChainTree`, `PaperLib.ProbabilityTheory.triangleSandpileGraph_treeSandpile_chain`.

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Majumdar & Dhar 1992](https://doi.org/10.1016/0378-4371(92)90447-x), *Equivalence between the Abelian sandpile model and the q→0 limit of the Potts model*; [Dhar 1990](https://doi.org/10.1103/physrevlett.64.1613), *Self-organized critical state of sandpile automaton models*


### Divisible Sandpiles, Discrete Minimum Principle, and Least Action Principle

`PaperLib.Probability.InteractingParticle.AbelianSandpile.Divisible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/AbelianSandpile/Divisible.lean) · 71 public theorems · 7 definitions · 864 lines

Flags: 3 formalization caveats

For a locally finite simple graph `G : SimpleGraph W`, this module defines the unnormalized combinatorial graph Laplacians on integer-valued and real-valued vertex functions (`PaperLib.SimpleGraph.intLaplacian` and `PaperLib.SimpleGraph.realLaplacian`), proves the discrete minimum and comparison principles on finite subsets of connected locally finite infinite graphs, and develops the divisible sandpile toppling dynamics together with its Least Action Principle.

**Main declarations**

- `PaperLib.SimpleGraph.intLaplacian`, `PaperLib.SimpleGraph.realLaplacian`, `PaperLib.SimpleGraph.cast_intLaplacian`, `PaperLib.SimpleGraph.realLaplacian_eq_sum_sub`, `PaperLib.SimpleGraph.neg_realLaplacian_eq_sum_sub`, `PaperLib.SimpleGraph.realLaplacian_single_one`: discrete graph Laplacians and point-mass evaluations.
- `PaperLib.SimpleGraph.nonneg_on_of_neg_realLaplacian_nonpos`, `PaperLib.SimpleGraph.nonneg_on_of_realLaplacian_nonneg`, `PaperLib.SimpleGraph.le_on_of_realLaplacian_le`, `PaperLib.SimpleGraph.nonneg_on_of_neg_intLaplacian_nonpos`: discrete minimum and comparison principles.
- `PaperLib.ProbabilityTheory.divTopple`, `PaperLib.ProbabilityTheory.divConfigSeq`, `PaperLib.ProbabilityTheory.divOdometerSeq`, `PaperLib.ProbabilityTheory.IsDivStabilizing`, `PaperLib.ProbabilityTheory.divOdometer`: divisible sandpile toppling, trajectories, and minimal odometer.
- `PaperLib.ProbabilityTheory.divOdometerSeq_succ`, `PaperLib.ProbabilityTheory.divConfigSeq_eq_sub_realLaplacian`, `PaperLib.ProbabilityTheory.divOdometerSeq_le_of_isDivStabilizing`, `PaperLib.ProbabilityTheory.IsDivStabilizing.inf`, `PaperLib.ProbabilityTheory.isDivStabilizing_divOdometer`, `PaperLib.ProbabilityTheory.exists_fair_seq`, `PaperLib.ProbabilityTheory.tendsto_divOdometerSeq`, `PaperLib.ProbabilityTheory.tendsto_divConfigSeq`, `PaperLib.ProbabilityTheory.exists_seq_tendsto_divOdometer`: mass conservation and Least Action Principle.
- `PaperLib.ProbabilityTheory.divOdometer_top_fin_three_single`, `PaperLib.ProbabilityTheory.exists_nontrivial_divOdometer_top_fin_three`, `PaperLib.SimpleGraph.exists_connected_locallyFinite_nat`: concrete non-vacuity benchmarks.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Levine & Peres 2008](https://doi.org/10.1007/s11118-008-9104-6), *Strong Spherical Asymptotics for Rotor-Router Aggregation and the Divisible Sandpile*; [Holroyd, Levine, Mészáros et al. 2008](https://doi.org/10.1007/978-3-7643-8786-0_17), *Chip-Firing and Rotor-Routing on Directed Graphs*


### Abelian Sandpile Markov Chain, Dhar's Burning Criterion, and Sandpile Group

`PaperLib.Probability.InteractingParticle.AbelianSandpile.MarkovChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/AbelianSandpile/MarkovChain.lean) · 58 public theorems · 15 definitions · 1,039 lines

Flags: 1 formalization caveat

Develops the Abelian sandpile Markov chain, Dhar's burning criterion, the sandpile group on recurrent configurations, and the unique uniform stationary probability measure on a finite sandpile multigraph `G : PaperLib.ProbabilityTheory.SandpileGraph V` under standard Lean axioms.

**Main declarations**

- `PaperLib.ProbabilityTheory.SandpileGraph.burningVector`, `PaperLib.ProbabilityTheory.SandpileGraph.sandpileAdd`, `PaperLib.ProbabilityTheory.SandpileGraph.zeroConfig`, `PaperLib.ProbabilityTheory.SandpileGraph.addParticle`, `PaperLib.ProbabilityTheory.SandpileGraph.SandpileReachable`, `PaperLib.ProbabilityTheory.SandpileGraph.IsRecurrentConfig`, `PaperLib.ProbabilityTheory.SandpileGraph.RecurrentConfig`.
- `PaperLib.ProbabilityTheory.SandpileGraph.IsBurningConfig`, `PaperLib.ProbabilityTheory.SandpileGraph.isBurningConfig_iff_odometer_eq_one`, `PaperLib.ProbabilityTheory.SandpileGraph.dhar_odometer_eq`, `PaperLib.ProbabilityTheory.SandpileGraph.dhar_stabilize_eq`, `PaperLib.ProbabilityTheory.SandpileGraph.isRecurrentConfig_iff_isBurningConfig`.
- `PaperLib.ProbabilityTheory.SandpileGraph.instAddCommGroupRecurrentConfig`, `PaperLib.ProbabilityTheory.SandpileGraph.recurrentConfigAddEquivQuotient`, `PaperLib.ProbabilityTheory.SandpileGraph.addParticleRecurrentEquiv`, `PaperLib.ProbabilityTheory.SandpileGraph.card_recurrentConfig`, `PaperLib.ProbabilityTheory.SandpileGraph.markovKernel`, `PaperLib.ProbabilityTheory.SandpileGraph.stationaryMeasure`, `PaperLib.ProbabilityTheory.SandpileGraph.markovKernel_invariant_stationaryMeasure`, `PaperLib.ProbabilityTheory.SandpileGraph.eq_stationaryMeasure_of_invariant`.

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Meyn & Tweedie 1993](https://doi.org/10.1007/978-1-4471-3267-7), *Markov Chains and Stochastic Stability*; [Dhar 1990](https://doi.org/10.1103/physrevlett.64.1613), *Self-organized critical state of sandpile automaton models*; [Dhar 1999](https://doi.org/10.1016/s0378-4371(98)00493-2), *The Abelian sandpile and related models*; [Holroyd, Levine, Mészáros et al. 2008](https://doi.org/10.1007/978-3-7643-8786-0_17), *Chip-Firing and Rotor-Routing on Directed Graphs*


### Configuration Spaces, Cylinder Weak Convergence, and Probabilistic Cellular Automata

`PaperLib.Probability.InteractingParticle.CellularAutomaton.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/CellularAutomaton/Basic.lean) · 107 public theorems · 26 definitions · 1,482 lines

This module develops general discrete-time probabilistic cellular automata (PCA) on lattice configuration spaces `I → A` over countable index sets `I` and finite alphabets `A`:

1. **Configuration spaces and cylinder sets**: `PaperLib.ProbabilityTheory.configCylinder`, `PaperLib.ProbabilityTheory.configEqCylinder`, and `PaperLib.ProbabilityTheory.configAt`, together with clopenness, measurability, continuous indicator observables (`PaperLib.ProbabilityTheory.configCylinderIndicator`, `PaperLib.ProbabilityTheory.configEqCylinderIndicator`), Stone–Weierstrass approximation of continuous functions on `I → A` by finite-coordinate functions and cylinder indicator spans, cylinder uniqueness (`PaperLib.ProbabilityTheory.probabilityMeasure_eq_of_forall_cylinder_eq`), and weak convergence (`PaperLib.ProbabilityTheory.tendsto_probabilityMeasure_iff_forall_cylinder`).
2. **PCA kernels and pushforwards**: `PaperLib.ProbabilityTheory.pmfOfStochasticRow`, `PaperLib.ProbabilityTheory.caNoiseRule`, `PaperLib.ProbabilityTheory.pcaSiteLaw`, `PaperLib.ProbabilityTheory.pcaKernel` (via `Measure.infinitePi` and π-system measurability), `PaperLib.ProbabilityTheory.pcaStep`, cylinder evaluation formulas as Bochner integrals and finite sums over neighborhood stencils (`PaperLib.ProbabilityTheory.pcaStencil`), and weak continuity `PaperLib.ProbabilityTheory.continuous_pcaStep`.
3. **Spatial translations and reflection invariance**: `PaperLib.ProbabilityTheory.configShift`, `PaperLib.ProbabilityTheory.configShiftHomeomorph`, `PaperLib.ProbabilityTheory.IsShiftInvariant`, `PaperLib.ProbabilityTheory.configReflect`, `PaperLib.ProbabilityTheory.configReflectHomeomorph`, `PaperLib.ProbabilityTheory.IsReflectInvariant`, topological closedness, closure under binary and finite convex averages (`PaperLib.ProbabilityTheory.probConvexAvg`), equivariance `PaperLib.ProbabilityTheory.pcaStep_map_configShift`, and reflection commutation `PaperLib.ProbabilityTheory.pcaStep_map_configReflect_of_symm`.
4. **Symmetry separation on `ℤ → Bool`**: `PaperLib.ProbabilityTheory.exists_nontrivial_shift_and_reflect_separation` (separating shift-and-reflection invariance, reflection-only invariance, and non-invariance), together with an internal three-neighbor noisy PCA non-vacuity check.

**Main declarations**

- `PaperLib.ProbabilityTheory.configCylinder`, `PaperLib.ProbabilityTheory.configEqCylinder`, `PaperLib.ProbabilityTheory.configAt`, `PaperLib.ProbabilityTheory.configCylinderIndicator`, `PaperLib.ProbabilityTheory.configEqCylinderIndicator`: cylinder sets and continuous indicators.
- `PaperLib.ProbabilityTheory.exists_comp_restrict_near_continuousMap`, `PaperLib.ProbabilityTheory.exists_linear_comb_configEqCylinderIndicator_near`, `PaperLib.ProbabilityTheory.probabilityMeasure_eq_of_forall_cylinder_eq`, `PaperLib.ProbabilityTheory.tendsto_probabilityMeasure_iff_forall_cylinder`: Stone–Weierstrass approximation, cylinder uniqueness, and weak-convergence characterization on `I → A`.
- `PaperLib.ProbabilityTheory.pmfOfStochasticRow`, `PaperLib.ProbabilityTheory.caNoiseRule`, `PaperLib.ProbabilityTheory.pcaSiteLaw`, `PaperLib.ProbabilityTheory.pcaKernel`, `PaperLib.ProbabilityTheory.pcaStep`, `PaperLib.ProbabilityTheory.pcaStencil`, `PaperLib.ProbabilityTheory.pcaStep_cylinder_real`, `PaperLib.ProbabilityTheory.pcaStep_cylinder_real_sum`, `PaperLib.ProbabilityTheory.continuous_pcaStep`: PCA transition kernels, single-step pushforwards, and weak continuity.
- `PaperLib.ProbabilityTheory.configShift`, `PaperLib.ProbabilityTheory.IsShiftInvariant`, `PaperLib.ProbabilityTheory.configReflect`, `PaperLib.ProbabilityTheory.IsReflectInvariant`, `PaperLib.ProbabilityTheory.probConvexAvg`, `PaperLib.ProbabilityTheory.pcaStep_map_configShift`, `PaperLib.ProbabilityTheory.pcaStep_map_configReflect_of_symm`: shift and reflection symmetries.
- `PaperLib.ProbabilityTheory.exists_nontrivial_shift_and_reflect_separation`: symmetry separation on `ℤ → Bool`.

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Lebowitz, Maes & Speer 1990](https://doi.org/10.1007/bf01015566), *Statistical mechanics of probabilistic cellular automata*


### Stationary Measures, Krylov–Bogolyubov Averaging, and Ergodicity of Cellular Automata

`PaperLib.Probability.InteractingParticle.CellularAutomaton.Ergodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/CellularAutomaton/Ergodicity.lean) · 60 public theorems · 5 definitions · 867 lines

Flags: 1 formalization caveat

This module develops stationary probability measures, ergodicity, and Krylov–Bogolyubov Cesàro averaging for discrete-time probabilistic cellular automata (PCA) on product configuration spaces `I → A` over countable index sets `I` and finite discrete alphabets `A`:

1. **Stationary measures**: `PaperLib.ProbabilityTheory.IsPCAStationary`, fixed-point iteration, cylinder characterization, shift equivariance of stationarity, and weak closedness `PaperLib.ProbabilityTheory.isClosed_isPCAStationary`.
2. **Ergodicity and automatic spatial symmetries**: `PaperLib.ProbabilityTheory.IsPCAErgodic`, equivalence with universal weak convergence of iterates (`PaperLib.ProbabilityTheory.isPCAErgodic_iff_exists_forall_tendsto`), canonical stationary-measure extraction (`PaperLib.ProbabilityTheory.IsPCAErgodic.stationaryMeasure`), and automatic translation and reflection invariance (`PaperLib.ProbabilityTheory.IsPCAErgodic.isShiftInvariant_of_stationary`, `PaperLib.ProbabilityTheory.IsPCAErgodic.isReflectInvariant_of_stationary_of_symm`).
3. **Krylov–Bogolyubov Cesàro averaging and invariant closed subsets**: convex linearity `PaperLib.ProbabilityTheory.pcaStep_probConvexAvg`, Cesàro averages `PaperLib.ProbabilityTheory.pcaCesaroAvg`, telescoping `2 / (n + 1)` cylinder discrepancy bounds, stationarity of weak cluster points (`PaperLib.ProbabilityTheory.isPCAStationary_of_mapClusterPt_pcaCesaroAvg`), compactness existence (`PaperLib.ProbabilityTheory.exists_clusterPt_pcaCesaroAvg`, `PaperLib.ProbabilityTheory.exists_isPCAStationary`, `PaperLib.ProbabilityTheory.exists_isPCAStationary_mem_of_isClosed`), observable and cylinder bound transfer at cluster points, and jointly shift- and reflection-invariant stationary measures (`PaperLib.ProbabilityTheory.exists_shift_and_reflect_invariant_stationary_of_symm`).
4. **Concrete witnesses and sharpness on `ℤ → Bool`**: ergodicity of memoryless product rules (`PaperLib.ProbabilityTheory.isPCAErgodic_const`, `PaperLib.ProbabilityTheory.exists_isPCAErgodic_bool`) versus universal stationarity, non-ergodicity, and non-shift-invariant stationarity for the deterministic single-site identity rule (`PaperLib.ProbabilityTheory.pcaStep_identity`, `PaperLib.ProbabilityTheory.isPCAStationary_identity`, `PaperLib.ProbabilityTheory.not_isPCAErgodic_identity_bool`, `PaperLib.ProbabilityTheory.exists_stationary_not_isShiftInvariant_identity_bool`).

**Main declarations**

- `PaperLib.ProbabilityTheory.IsPCAStationary`, `PaperLib.ProbabilityTheory.isClosed_isPCAStationary`: stationarity under `pcaStep` and weak closedness of the stationary locus.
- `PaperLib.ProbabilityTheory.IsPCAErgodic`, `PaperLib.ProbabilityTheory.isPCAErgodic_iff_exists_forall_tendsto`, `PaperLib.ProbabilityTheory.IsPCAErgodic.isShiftInvariant_of_stationary`, `PaperLib.ProbabilityTheory.IsPCAErgodic.isReflectInvariant_of_stationary_of_symm`: ergodicity, universal iterate convergence, and automatic spatial symmetries.
- `PaperLib.ProbabilityTheory.pcaStep_probConvexAvg`, `PaperLib.ProbabilityTheory.pcaCesaroAvg`, `PaperLib.ProbabilityTheory.abs_pcaStep_pcaCesaroAvg_cylinder_real_sub_le`, `PaperLib.ProbabilityTheory.isPCAStationary_of_mapClusterPt_pcaCesaroAvg`, `PaperLib.ProbabilityTheory.exists_clusterPt_pcaCesaroAvg`, `PaperLib.ProbabilityTheory.exists_isPCAStationary`, `PaperLib.ProbabilityTheory.exists_isPCAStationary_mem_of_isClosed`, `PaperLib.ProbabilityTheory.le_integral_of_mapClusterPt_pcaCesaroAvg`, `PaperLib.ProbabilityTheory.exists_shift_and_reflect_invariant_stationary_of_symm`: Krylov–Bogolyubov Cesàro theory and invariant closed-subset existence.
- `PaperLib.ProbabilityTheory.isPCAErgodic_const`, `PaperLib.ProbabilityTheory.pcaStep_identity`, `PaperLib.ProbabilityTheory.exists_isPCAErgodic_bool`, `PaperLib.ProbabilityTheory.not_isPCAErgodic_identity_bool`, `PaperLib.ProbabilityTheory.exists_stationary_not_isShiftInvariant_identity_bool`: ergodic and non-ergodic separation witnesses on `ℤ → Bool`.

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Lebowitz, Maes & Speer 1990](https://doi.org/10.1007/bf01015566), *Statistical mechanics of probabilistic cellular automata*


### Graphon Cut Distance and Mean-Field Spin/Voter Energy Bridge

`PaperLib.Probability.InteractingParticle.CutDistMeanFieldInterop.MeanFieldBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/CutDistMeanFieldInterop/MeanFieldBridge.lean) · 49 public theorems · 6 definitions · 1,343 lines

Flags: 3 formalization caveats

This module establishes a bridge between dense graph limit theory (graphons, cut norm, and cut distance), finite-graph regularity partitions (`SimpleGraph.steppedCount` and `SimpleGraph.cutDiscrepancy`), combinatorial coloring discrepancy (`Discrepancy.signVecOfBool`, `Discrepancy.colorDiscrepancy`, and `Discrepancy.relColorDiscrepancy`), and mean-field Ising and voter spin energies.

**Main Results**

- `Combinatorics.GraphonCutColorDiscInterop.meanFieldInteraction`, `Combinatorics.GraphonCutColorDiscInterop.meanFieldIsingEnergy`, `Combinatorics.GraphonCutColorDiscInterop.meanFieldIsingSupEnergy`, and `Combinatorics.GraphonCutColorDiscInterop.meanFieldVoterSupEnergy`: quadratic mean-field spin/voter interaction functionals and variational supremum energies on graphons.
- `Combinatorics.GraphonCutColorDiscInterop.coupling_unitBound_energyDiff`: explicit coupling-level comparison between quadratic interaction energies on two graphons.
- `Combinatorics.GraphonCutColorDiscInterop.cutDist_symm_unitBound_energyDiff`: conditional-expectation projection along near-optimal couplings transferring any measurable `[-1, 1]`-valued spin profile between graphons with preserved magnetization and interaction error bounded by `4 * cutDist U W + ε`.
- `Combinatorics.GraphonCutColorDiscInterop.cutDist_meanFieldInteraction_lipschitz`: exact `2 * |J|`-Lipschitz continuity of the variational mean-field Ising supremum energy with respect to `cutDist` (and `(|J| / 2)`-Lipschitz continuity for `[0, 1]`-valued voter profiles).
- `Combinatorics.GraphonCutColorDiscInterop.steppedCount_empiricalMagnetization_eq`: exact algebraic decomposition of the signed `steppedCount` energy in terms of block `empiricalMagnetization`, together with exact coloring-discrepancy identities, specializations to `P = ⊤` and `P = ⊥` (`graphIsingHamiltonian`), discrepancy bounds via `SimpleGraph.cutDiscrepancy`, and graphon identification via `finiteGraphGraphonOnFin`.
- `Combinatorics.GraphonCutColorDiscInterop.balancedBipartite_cutDist_const_half_witness` and `Combinatorics.GraphonCutColorDiscInterop.balancedBipartite_fourVertex_witness`: concrete `K₂` and `K₂,₂ = C₄` witnesses demonstrating exact sharpness of the `2 * |J|` Lipschitz constant and exact bipartite stepped-count magnetization identities.
- All proofs rely solely on standard Lean axioms.

**Literature-linked results**

- *theorem, related* — Mean-field interaction bilinear form, Ising/voter supremum energy functionals, and empirical cluster magnetizations. (12 declarations; Borgs, Chayes, Lovász et al. 2008; Lovász & Szegedy 2006)
- *theorem, related* — Mean-field interaction bilinear form, Ising/voter supremum energy functionals, and empirical cluster magnetizations. (12 declarations; Borgs, Chayes, Lovász et al. 2008; Lovász & Szegedy 2006)
- *theorem, related* — Mean-field interaction bilinear form, Ising/voter supremum energy functionals, and empirical cluster magnetizations. (10 declarations; Borgs, Chayes, Lovász et al. 2008; Lovász & Szegedy 2006)
- *theorem, related* — Graphon cut-distance Lipschitz continuity and convergence bridges for mean-field spin and voter energies. (15 declarations; Borgs, Chayes, Lovász et al. 2008; Borgs, Chayes, Lovász et al. 2012; Frieze & Kannan 1999)

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; [Borgs, Chayes, Lovász et al. 2008](https://doi.org/10.1016/j.aim.2008.07.008), *Convergent sequences of dense graphs I: Subgraph frequencies, metric properties and testing*; [Lovász & Szegedy 2006](https://doi.org/10.1016/j.jctb.2006.05.002), *Limits of dense graph sequences*; [Borgs, Chayes, Lovász et al. 2012](https://doi.org/10.4007/annals.2012.176.1.2), *Convergent sequences of dense graphs II. Multiway cuts and statistical physics*; [Frieze & Kannan 1999](https://doi.org/10.1007/s004930050052), *Quick Approximation to Matrices and Applications*


### Canonical Poisson Bond-Clock Probability Space for Symmetric Exclusion Processes

`PaperLib.Probability.InteractingParticle.ExclusionClockSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/ExclusionClockSpace.lean) · 34 public theorems · 13 definitions · 608 lines

Flags: 1 formalization caveat

This file constructs the canonical Poisson bond-clock probability space for symmetric exclusion processes on an arbitrary site type `S` with jump-rate kernel `c : S → S → ℝ`, built directly on `TauCeti.Probability.Renewal` under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.exclusionStreamCoord`: coordinate evaluation on a unit-rate inter-arrival stream `ℕ → ℝ≥0`.
- `PaperLib.ProbabilityTheory.exclusionStreamMeasure`: unit-rate Poisson inter-arrival stream measure `Measure.infinitePi (fun _ ↦ nnrealExpMeasure 1)`.
- `PaperLib.ProbabilityTheory.exclusionStreamArrival`: `n`-th scaled arrival time of a unit-rate stream at rate `r` (defaulting to `-1` for `r ≤ 0`).
- `PaperLib.ProbabilityTheory.ExclusionClockSample`: canonical bond-clock sample space `(S × S) → (ℕ → ℝ≥0)`.
- `PaperLib.ProbabilityTheory.exclusionClockMeasure`: product probability measure assigning an independent unit-rate stream to every ordered bond `p : S × S`.
- `PaperLib.ProbabilityTheory.exclusionArrival`: `n`-th ring time of ordered bond `p` at rate `c p.1 p.2 / 2`.
- `PaperLib.ProbabilityTheory.HasExclusionRing`: predicate that bond `p` rings at time `t`.
- `PaperLib.ProbabilityTheory.bondOtherSite` and `PaperLib.ProbabilityTheory.IsIncidentTo`: bond endpoint and incidence helpers.
- `PaperLib.ProbabilityTheory.exclusionStreamShift` and `PaperLib.ProbabilityTheory.exclusionStreamTrunc`: single-stream exponential restart and past truncation at time `t : ℝ≥0`.
- `PaperLib.ProbabilityTheory.exclusionShiftClock` and `PaperLib.ProbabilityTheory.exclusionTruncClock`: coordinatewise time shift and past truncation on `ExclusionClockSample S`.

**Main results**

- `PaperLib.ProbabilityTheory.iIndepFun_exclusionStreamCoord`, `PaperLib.ProbabilityTheory.hasLaw_exclusionStreamCoord_expMeasure`, `PaperLib.ProbabilityTheory.ae_pos_exclusionStreamMeasure`, and `PaperLib.ProbabilityTheory.ae_tendsto_arrival_exclusionStreamMeasure`: basic almost-sure and distributional properties of the unit-rate stream measure.
- `PaperLib.ProbabilityTheory.exclusionStreamMeasure_arrival_eq_zero`: atomlessness of scaled positive-rate arrival times.
- `PaperLib.ProbabilityTheory.measurePreserving_exclusionStreamShift`, `PaperLib.ProbabilityTheory.indepFun_exclusionStreamTrunc_exclusionStreamShift`, `PaperLib.ProbabilityTheory.measurePreserving_exclusionShiftClock`, and `PaperLib.ProbabilityTheory.indepFun_exclusionTruncClock_exclusionShiftClock`: stationarity and past-future independence of time shift and past truncation.
- `PaperLib.ProbabilityTheory.hasExclusionRing_exclusionTruncClock_iff` and `PaperLib.ProbabilityTheory.hasExclusionRing_exclusionShiftClock_iff`: ring-set characterizations under past truncation and time shift.
- `PaperLib.ProbabilityTheory.lintegral_tsum_exclusionStreamArrival`: one-dimensional Poisson intensity (Campbell) identity for scaled arrival times.

**Literature-linked results**

- *theorem, related* — Poisson bond-clock product space, cumulative arrival times, shift/truncation maps, and exclusion ring predicates. (16 declarations; Griffeath 1979; Liggett 1999)
- *theorem, related* — Poisson bond-clock product space, cumulative arrival times, shift/truncation maps, and exclusion ring predicates. (16 declarations; Griffeath 1979; Liggett 1999)
- *theorem, related* — Independence, exponential inter-arrival laws, non-explosion/positivity almost everywhere, and shift/truncation measure preservation. (2 declarations; Liggett 1972; Liggett 1999)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Griffeath 1979](https://doi.org/10.1007/bfb0067306), *Additive and Cancellative Interacting Particle Systems*; [Liggett 1999](https://doi.org/10.1007/978-3-662-03990-8), *Stochastic Interacting Systems: Contact, Voter and Exclusion Processes*; [Liggett 1972](https://doi.org/10.1090/s0002-9947-1972-0309218-7), *Existence theorems for infinite particle systems*


### Finite-Volume Exclusion Process: Markov Property, Dynkin Martingales, Time-Reversal, and $L^4$ BDG

`PaperLib.Probability.InteractingParticle.ExclusionFiniteVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/ExclusionFiniteVolume.lean) · 11 public theorems · 8 definitions · 1,499 lines

Finite-volume Markov property, Dynkin martingales, time-reversal invariance, and pure-jump $L^4$ Burkholder–Davis–Gundy bound for the symmetric exclusion process, under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.truncDynkinMartingale`, `PaperLib.ProbabilityTheory.truncQuadVar`

**Main results**

- `PaperLib.ProbabilityTheory.setIntegral_eval_exclusionGraphicalLaw_truncRate`: Markov property.
- `PaperLib.ProbabilityTheory.martingale_truncDynkinMartingale`, `PaperLib.ProbabilityTheory.martingale_truncDynkinMartingale_sq_sub_truncQuadVar`
- `PaperLib.ProbabilityTheory.map_timeRevConfig_exclusionGraphicalLaw_truncRate`: time-reversal.
- `PaperLib.ProbabilityTheory.integral_exclusionDynkinMartingale_pow_four_le_truncRate`: $L^4$ BDG.

**Literature-linked results**

- *theorem, related* — Finite-volume Dynkin martingale and predictable quadratic variation functionals for exclusion observables. (4 declarations; Liggett 1985; Kipnis & Varadhan 1986)
- *theorem, related* — Cylinder-set Markov property, martingale characterizations, time-reversal invariance, and finite-volume Kipnis–Varadhan estimates. (7 declarations; Kipnis & Varadhan 1986; Kipnis, Olla & Varadhan 1989; Liggett 1985)

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Kipnis & Varadhan 1986](https://doi.org/10.1007/bf01210789), *Central limit theorem for additive functionals of reversible Markov processes and applications to simple exclusions*; [Kipnis, Olla & Varadhan 1989](https://doi.org/10.1002/cpa.3160420202), *Hydrodynamics and large deviation for simple exclusion processes*


### Càdlàg Graphical Exclusion Path, Canonical Law, and Finite-Volume Convergence

`PaperLib.Probability.InteractingParticle.ExclusionGraphicalPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/ExclusionGraphicalPath.lean) · 12 public theorems · 3 definitions · 848 lines

Flags: 1 formalization caveat

Constructs the càdlàg graphical exclusion path `exclusionGraphicalPath` and its canonical stationary probability law `exclusionGraphicalLaw` on `SkorokhodIcc T (S → Bool)`, establishes single-time Bernoulli stationarity and the almost-sure single-bond jump structure, and proves uniform finite-volume convergence of continuous observables, Dynkin martingales, and predictable quadratic variations along `truncRate c (F n) → c` under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.exclusionGraphicalPath`: càdlàg graphical exclusion path on `SkorokhodIcc T (S → Bool)`.
- `PaperLib.ProbabilityTheory.exclusionGraphicalLaw`: canonical stationary probability law of the symmetric exclusion process on `SkorokhodIcc T (S → Bool)`.

**Main results**

- `PaperLib.ProbabilityTheory.measurable_exclusionGraphicalPath`: Borel measurability of the graphical exclusion path on countable site spaces.
- `PaperLib.ProbabilityTheory.map_eval_exclusionGraphicalLaw`: single-time Bernoulli stationarity of `exclusionGraphicalLaw`.
- `PaperLib.ProbabilityTheory.ae_jump_swapCoord_exclusionGraphicalLaw`: almost-sure single-bond jump structure of `exclusionGraphicalLaw`.
- `PaperLib.ProbabilityTheory.tendstoUniformly_continuous_exclusionGraphicalPath_truncRate`, `PaperLib.ProbabilityTheory.tendsto_exclusionDynkinMartingale_truncRate`, `PaperLib.ProbabilityTheory.tendsto_exclusionQuadVar_truncRate`: uniform finite-volume convergence of continuous observables, Dynkin martingales, and predictable quadratic variations.

**Literature-linked results**

- *theorem, related* — Càdlàg Skorokhod exclusion paths constructed from graphical stirring maps and their induced path laws. (10 declarations; Griffeath 1979; Liggett 1972)
- *theorem, related* — Measurability, pointwise right-continuity/left-limits, and weak/pathwise finite-volume convergence of graphical laws. (2 declarations; Liggett 1972; Liggett 1985)

**Sources**: [Liggett 1999](https://doi.org/10.1007/978-3-662-03990-8), *Stochastic Interacting Systems: Contact, Voter and Exclusion Processes*; [Griffeath 1979](https://doi.org/10.1007/bfb0067306), *Additive and Cancellative Interacting Particle Systems*; [Liggett 1972](https://doi.org/10.1090/s0002-9947-1972-0309218-7), *Existence theorems for infinite particle systems*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*


### Symmetric Exclusion Process: Kipnis–Varadhan Inequality and Infinite-Volume Path Laws

`PaperLib.Probability.InteractingParticle.ExclusionKipnisVaradhan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/ExclusionKipnisVaradhan.lean) · 6 public theorems · 2 definitions · 1,422 lines

Establishes the finite-volume Kipnis–Varadhan maximal inequality for time-averaged continuous observables via the Lyons–Zheng forward–backward martingale decomposition, and passes to the infinite-volume limit along monotone finite-volume exhaustions for countable site spaces `S`.

**Main results**

- In namespace `PaperLib.ProbabilityTheory`:
- `integral_iSup_sq_le_truncRate`: finite-volume Kipnis–Varadhan maximal inequality with constant `20 T`.
- `martingale_exclusionDynkinMartingale_exclusionGraphicalLaw`: infinite-volume linear-field Dynkin martingale property.
- `martingale_exclusionDynkinMartingale_sq_sub_quadVar_exclusionGraphicalLaw`: infinite-volume predictable quadratic-variation martingale property.
- `memLp_four_exclusionDynkinMartingale_exclusionGraphicalLaw`: $L^4$ integrability of the infinite-volume Dynkin martingale.
- `integral_exclusionDynkinMartingale_pow_four_le_exclusionGraphicalLaw`: infinite-volume pure-jump $L^4$ Burkholder–Davis–Gundy inequality.
- `integral_iSup_sq_le_exclusionGraphicalLaw`: infinite-volume Kipnis–Varadhan maximal inequality with variational $H^{-1}$ bound `80 T B`.

**Literature-linked results**

- *theorem, related* — Kipnis–Varadhan L2 maximal inequality for symmetric exclusion path laws and infinite-volume Dynkin martingale estimates. (6 declarations; Kipnis & Varadhan 1986; Dittrich & Gärtner 1991; Kipnis 1986)

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Kipnis & Varadhan 1986](https://doi.org/10.1007/bf01210789), *Central limit theorem for additive functionals of reversible Markov processes and applications to simple exclusions*; [Dittrich & Gärtner 1991](https://doi.org/10.1002/mana.19911510107), *A Central Limit Theorem for the Weakly Asymmetric Simple Exclusion Process*; [Kipnis 1986](https://doi.org/10.1214/aop/1176992523), *Central Limit Theorems for Infinite Series of Queues and Applications to Simple Exclusion*


### Monotone Ring Chains, Good Clock Events, and Finite-Volume Estimates for Exclusion Processes

`PaperLib.Probability.InteractingParticle.ExclusionRingChains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/ExclusionRingChains.lean) · 20 public theorems · 16 definitions · 1,230 lines

This file builds on the canonical Poisson bond-clock space in `PaperLib.Probability.InteractingParticle.ExclusionClockSpace` to prove exponential-series tail bounds for forward and backward monotone ring chains, construct the canonical full-measure good clock event on countable site spaces, and establish exact short-time zero-, single-, and multi-ring probability estimates on finite volumes under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.HasFwdRingChain` and `PaperLib.ProbabilityTheory.HasBwdRingChain`: existence of strictly increasing or strictly decreasing `k`-step bond-ring chains in `(s, t]` starting from a site `x`.
- `PaperLib.ProbabilityTheory.exclusionGoodClocks`: full-measure good clock event requiring positive non-explosive inter-arrivals, absence of simultaneous rings, local finiteness of incident rings, and finite forward/backward causal depth.
- `PaperLib.ProbabilityTheory.truncRate` and `PaperLib.ProbabilityTheory.truncTotalRate`: finite-volume truncation of a jump-rate kernel `c` to `F × F` and its total bond-ring intensity.
- `PaperLib.ProbabilityTheory.silentRingsEvent`, `PaperLib.ProbabilityTheory.singleRingEvent`, and `PaperLib.ProbabilityTheory.multiRingEvent`: short-time zero-, single-, and multi-ring events on a finite volume `F` during `(s, s + h]`.

**Main results**

- `PaperLib.ProbabilityTheory.measurableSet_hasFwdRingChain` and `PaperLib.ProbabilityTheory.measurableSet_hasBwdRingChain`: measurability of forward and backward ring-chain events on countable site spaces.
- `PaperLib.ProbabilityTheory.exclusionClockMeasure_hasFwdRingChain_le` and `PaperLib.ProbabilityTheory.exclusionClockMeasure_hasBwdRingChain_le`: exponential-series tail bounds `(M * T) ^ k / k!` for forward and backward `k`-step ring chains in `(0, T]`.
- `PaperLib.ProbabilityTheory.ae_noRingAt`: almost-sure absence of rings at a prescribed time.
- `PaperLib.ProbabilityTheory.measurableSet_exclusionGoodClocks` and `PaperLib.ProbabilityTheory.ae_mem_exclusionGoodClocks`: measurability and full measure of `exclusionGoodClocks c` on countable site spaces.
- `PaperLib.ProbabilityTheory.isSymmetricExclusionRate_truncRate` and `PaperLib.ProbabilityTheory.exclusionGoodClocks_subset_truncRate`: preservation of symmetric exclusion rates and good clock realizations under finite-volume truncation.
- `PaperLib.ProbabilityTheory.measureReal_silentRingsEvent`, `PaperLib.ProbabilityTheory.measureReal_singleRingEvent`, and `PaperLib.ProbabilityTheory.measureReal_multiRingEvent_le`: exact short-time zero- and single-ring probabilities and the quadratic multi-ring bound on finite volumes.

**Literature-linked results**

- *theorem, related* — Forward/backward graphical ring-chain events and the global good-clock set on countable bond graphs. (4 declarations; Griffeath 1979; Liggett 1972)
- *theorem, related* — Measurability, exponential tail bounds for long ring chains, and full clock measure of good-clock sample paths. (16 declarations; Griffeath 1979; Liggett 1972; Kipnis & Landim 1999)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Griffeath 1979](https://doi.org/10.1007/bfb0067306), *Additive and Cancellative Interacting Particle Systems*; [Liggett 1972](https://doi.org/10.1090/s0002-9947-1972-0309218-7), *Existence theorems for infinite particle systems*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*


### Symmetric Exclusion Semigroup, Generator, Resolvent, and Variational Energy Bound

`PaperLib.Probability.InteractingParticle.ExclusionSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/ExclusionSemigroup.lean) · 31 public theorems · 9 definitions · 1,362 lines

Flags: 2 formalization caveats

Constructs the finite-volume generator `truncExclusionGen`, carré du champ `truncExclusionCarreDuChamp`, Markov semigroup `truncExclusionSemigroup`, and resolvent `truncExclusionResolvent` for the symmetric exclusion process on an arbitrary countable site space `S`, together with their infinite-volume graphical limits `exclusionSemigroup` and `exclusionResolvent`. Establishes `L²(ν_b)`-symmetry and Dirichlet-form identities, the Chapman–Kolmogorov semigroup property, Kolmogorov forward/backward equations, `L²(ν_b)` self-adjointness, the resolvent equation and Dirichlet energy identity, monotone exhaustion convergence along `F n ↑ S`, and the variational resolvent energy bound `∫ f · R_λ f dν_b ≤ 4 B`, under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.truncExclusionGen`, `PaperLib.ProbabilityTheory.truncExclusionCarreDuChamp`: finite-volume exclusion generator and carré du champ.
- `PaperLib.ProbabilityTheory.truncExclusionSemigroup`, `PaperLib.ProbabilityTheory.exclusionSemigroup`: finite- and infinite-volume symmetric exclusion Markov semigroups.
- `PaperLib.ProbabilityTheory.truncExclusionResolvent`, `PaperLib.ProbabilityTheory.exclusionResolvent`: finite- and infinite-volume exclusion resolvents.

**Main results**

- `PaperLib.ProbabilityTheory.truncExclusionSemigroup_add`: Chapman–Kolmogorov semigroup identity.
- `PaperLib.ProbabilityTheory.integral_mul_truncExclusionSemigroup`: `L²(ν_b)` self-adjointness of the finite-volume exclusion semigroup.
- `PaperLib.ProbabilityTheory.hasDerivWithinAt_truncExclusionSemigroup`: Kolmogorov forward equation.
- `PaperLib.ProbabilityTheory.truncExclusionResolvent_eq`, `PaperLib.ProbabilityTheory.truncExclusionResolvent_energy_eq`: finite-volume resolvent equation and Dirichlet energy identity.
- `PaperLib.ProbabilityTheory.tendsto_truncExclusionSemigroup`, `PaperLib.ProbabilityTheory.tendsto_truncExclusionResolvent`: monotone exhaustion convergence.
- `PaperLib.ProbabilityTheory.integral_mul_exclusionResolvent_le`: variational resolvent energy bound.

**Literature-linked results**

- *theorem, related* — Finite- and infinite-volume exclusion generators, carré du champ, graphical Markov semigroups, and resolvents. (16 declarations; Liggett 1985; Liggett 1975)
- *theorem, related* — Finite- and infinite-volume exclusion generators, carré du champ, graphical Markov semigroups, and resolvents. (15 declarations; Liggett 1985; Liggett 1975)

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Liggett 1975](https://doi.org/10.1090/s0002-9947-1975-0410986-7), *Ergodic theorems for the asymmetric simple exclusion process*


### Graphical Stirring Bijections and Finite-Volume Stabilization

`PaperLib.Probability.InteractingParticle.ExclusionStirring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/ExclusionStirring.lean) · 33 public theorems · 12 definitions · 1,356 lines

Flags: 4 formalization caveats

Constructs the deterministic graphical stirring bijections (`stirBwd`, `stirBwdStrict`, `stirFwd`, `stirFwdStrict`) on `ExclusionClockSample S` from the local good-clock event `GoodClocksOn`, and establishes their two-sided inverse and cocycle identities, shift-truncation compatibility, measurability, uniform finite-volume stabilization along monotone exhaustions `F n ↑ S`, and right/left constancy with single-bond jump decomposition, under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.GoodClocksOn`: local good-clock event on `(0, T]`.
- `PaperLib.ProbabilityTheory.stirBwdStrictFuel`, `PaperLib.ProbabilityTheory.stirFwdStrictFuel`: bounded-fuel open-interval backward and forward stirring maps.
- `PaperLib.ProbabilityTheory.stirBwdStrict`, `PaperLib.ProbabilityTheory.stirBwd`, `PaperLib.ProbabilityTheory.stirFwdStrict`, `PaperLib.ProbabilityTheory.stirFwd`: full graphical stirring bijections on `S`.

**Main results**

- `PaperLib.ProbabilityTheory.bijective_stirBwd`, `PaperLib.ProbabilityTheory.stirBwd_cocycle`: bijectivity and cocycle identities for backward stirring.
- `PaperLib.ProbabilityTheory.ae_stirBwd_add`: almost-sure past-future clock factorization.
- `PaperLib.ProbabilityTheory.measurable_stirBwd`: measurability of backward stirring on countable site spaces.
- `PaperLib.ProbabilityTheory.exists_stabilize_stirBwd_truncRate`: uniform finite-volume stabilization on `[0, T]` along any monotone exhaustion `F n ↑ S`.
- `PaperLib.ProbabilityTheory.stirBwd_eventually_nhdsGT`, `PaperLib.ProbabilityTheory.stirBwd_eventually_nhdsLT`, `PaperLib.ProbabilityTheory.stirBwd_jump_eq_or_swap`: right-constancy, left-constancy, and single-bond jump decomposition.

**Literature-linked results**

- *theorem, related* — Local good-clock events, bounded-fuel stirring recursions, and full forward/backward graphical stirring bijections. (13 declarations; Griffeath 1979; Liggett 1972)
- *theorem, related* — Local good-clock events, bounded-fuel stirring recursions, and full forward/backward graphical stirring bijections. (13 declarations; Griffeath 1979; Liggett 1972)
- *theorem, related* — Two-sided inverse/cocycle identities, past-future clock factorization, measurability, and uniform finite-volume stabilization. (7 declarations; Griffeath 1979; Liggett 1972; Liggett 1999)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Griffeath 1979](https://doi.org/10.1007/bfb0067306), *Additive and Cancellative Interacting Particle Systems*; [Liggett 1972](https://doi.org/10.1090/s0002-9947-1972-0309218-7), *Existence theorems for infinite particle systems*; [Liggett 1999](https://doi.org/10.1007/978-3-662-03990-8), *Stochastic Interacting Systems: Contact, Voter and Exclusion Processes*


### Dobrushin Uniqueness, Glauber Rapid Mixing, Ising GKS Inequalities, and Pressure Bounds

`PaperLib.Probability.InteractingParticle.GibbsIsing.DobrushinUniquenessGKS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/GibbsIsing/DobrushinUniquenessGKS.lean) · 52 public theorems · 11 definitions · 1,472 lines

Flags: 2 formalization caveats

Canonical foundations for interacting Gibbs specifications and finite-volume Ising models:

1. General-site Dobrushin interdependence matrices (`dobrushinInterdependenceMatrix`) and the finite-product conditional-law bridge (`dobrushinMatrix`).
2. Finite couplings (`IsFiniteCoupling`), maximal/glued couplings, and Hamming–Wasserstein $W_1$ metric structure (`hammingWasserstein1`), triangle inequality, and Markov convexity.
3. General-site DLR uniqueness, finite-site $(1 - \alpha)^{-1}$ comparison and $W_1$ uniqueness (`dobrushin_highTemp_wasserstein_uniqueness`), and resolvent decay (`dobrushinResolvent_exp_decay`).
4. $O(n \log(n / \varepsilon))$ rapid mixing of heat-bath Glauber dynamics via path coupling (`glauberDynamics_dobrushin_rapidMixing`).
5. Sharp $\tanh$ Dobrushin bound (`dobrushinMatrix_isingGibbsVec_le_tanh`) and Ising Glauber mixing.
6. Ginibre duplicate-spin identity/positivity and GKS-I, GKS-II, and monotonicity inequalities (`ferromagneticIsing_gksFirst_and_second`).
7. Ising pressure joint convexity, Lipschitz stability, high-temperature correlation decay (`isingPressure_convex_highTemp_decay`), and nontrivial `Fin 2` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`dobrushinInterdependenceMatrix`, `dobrushinInterdependenceMatrix_def`, `dobrushinInterdependenceMatrix_apply`, `dobrushinInterdependenceMatrix_nonneg`, `dobrushinInterdependenceMatrix_le_one`, `dobrushinInterdependenceMatrix_diag`, `probTvDist_le_dobrushinInterdependenceMatrix`, `satisfiesDobrushin_iff_dobrushinInterdependenceMatrix`, `siteCondKernel`, `siteCondKernel_apply`, `isBoundaryOnlySiteKernel_siteCondKernel`, `dobrushinInterdependenceMatrix_siteCondKernel_eq`, `finProdCoupling`, `finProdCoupling_apply`, `finDiagCoupling`, `finDiagCoupling_apply`, `IsFiniteCoupling`, `isFiniteCoupling_def`, `isFiniteCoupling_iff`, `IsFiniteCoupling.swap`, `IsFiniteCoupling.isProbDist`, `isFiniteCoupling_finProdCoupling`, `isFiniteCoupling_finDiagCoupling`, `finMaximalCoupling`, `finMaximalCoupling_apply`, `finMaximalCoupling_diag`, `isFiniteCoupling_finMaximalCoupling`, `sum_offDiag_finMaximalCoupling`, `finGlueCoupling`, `finGlueCoupling_apply`, `isFiniteCoupling_finGlueCoupling`, `hammingWasserstein1`, `hammingWasserstein1_def`, `hammingWasserstein1_le_of_isFiniteCoupling`, `hammingWasserstein1_nonneg`, `hammingWasserstein1_self`, `hammingWasserstein1_comm`, `hammingWasserstein1_le_card`, `tvDistVec_le_hammingWasserstein1`, `hammingWasserstein1_eq_zero_iff` …

**Literature-linked results**

- *theorem, related* — Dobrushin interdependence matrices, site conditional kernels, finite couplings, and Hamming–Wasserstein W1 metric. (12 declarations; Dobruschin 1968; Dobrushin 1970)
- *theorem, related* — Dobrushin interdependence matrices, site conditional kernels, finite couplings, and Hamming–Wasserstein W1 metric. (12 declarations; Dobruschin 1968; Dobrushin 1970)
- *theorem, related* — Dobrushin interdependence matrices, site conditional kernels, finite couplings, and Hamming–Wasserstein W1 metric. (10 declarations; Dobruschin 1968; Dobrushin 1970)
- *theorem, related* — Dobrushin interdependence matrices, site conditional kernels, finite couplings, and Hamming–Wasserstein W1 metric. (3 declarations; Dobruschin 1968; Dobrushin 1970)
- *theorem, related* — Dobrushin DLR/W1 uniqueness, resolvent exponential decay, and O(n log(n/eps)) path-coupling Glauber rapid mixing. (5 declarations; Dobrushin 1970; Bubley & Dyer 2002)
- *theorem, related* — Ginibre duplicate-spin identities, ferromagnetic Ising GKS-I/GKS-II inequalities, and high-temperature pressure decay. (10 declarations; Griffiths 1967; Kelly & Sherman 1968; Ginibre 1970)

**Sources**: [Friedli & Velenik 2017](https://doi.org/10.1017/9781316882603), *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*; [Dobruschin 1968](https://doi.org/10.1137/1113026), *The Description of a Random Field by Means of Conditional Probabilities and Conditions of Its Regularity*; [Dobrushin 1970](https://doi.org/10.1137/1115049), *Prescribing a System of Random Variables by Conditional Distributions*; [Bubley & Dyer 2002](https://doi.org/10.1109/sfcs.1997.646111), *Path coupling: A technique for proving rapid mixing in Markov chains*; [Griffiths 1967](https://doi.org/10.1063/1.1705219), *Correlations in Ising Ferromagnets. I*; [Kelly & Sherman 1968](https://doi.org/10.1063/1.1664600), *General Griffiths' Inequalities on Correlations in Ising Ferromagnets*; [Ginibre 1970](https://doi.org/10.1007/bf01646537), *General formulation of Griffiths' inequalities*


### Cross-Silo Bridges for `PMF.eventProb`, `Finsupp.l1Norm`, and `piWeight`

`PaperLib.Probability.InteractingParticle.PMFFinsuppProdChainInterop.ProductChainBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticle/PMFFinsuppProdChainInterop/ProductChainBridge.lean) · 65 public theorems · 2 definitions · 1,139 lines

This module unifies three discrete probability representations across `PaperLib` under standard Lean axioms:

1. **Carrier equivalence and total-variation / $\ell^1$ transport**: canonical equivalence `probDistEquivFinsuppProbMeasure` between `{p : X → ℝ // ProbabilityTheory.IsProbDist p}` and `{η : X →₀ ℝ // η.IsProbMeasure}` on a finite type `X`, compatibility with `IsProbDist.toPMF`, `Finsupp.IsProbMeasure.toPMF`, `PMF.toProbDist`, `PMF.toFinsupp`, `Convexity.StdSimplex`, and `MeasureTheory.tvDist`, together with the exact complement-overlap identity `tvDist = 1 - ∑ x, min (p x) (q x)`.
2. **Event-probability and expectation bridges (`distProb`, `PMF.eventProb`, `distExpect`)**: `@[simp]` normalization from `PaperLib.ProbabilityTheory.distProb` on `PMF.toProbDist` and `fun x ↦ (P x).toReal` to `PMF.eventProb`, finite-filter and complement bridges, and support sums via `Finsupp`.
3. **Zero-net-mass `Finsupp` decomposition and Scheffé's identity**: for any `δ : X →₀ ℝ` with `Finsupp.massLinear δ = 0` (without requiring `[Fintype X]`), `(δ ⊔ 0).mass = ((-δ) ⊔ 0).mass = (1 / 2) * δ.l1Norm` (`finsuppMassLinear_zero_posNegPart_balance`), yielding Scheffé's variational characterization `finsuppL1Norm_half_eq_supEventProb_diff`.
4. **Product-chain marginal projections and Dobrushin tensor subadditivity**: exact `@[simp]` coordinate projections `piWeight_marginalEventProb_proj_simp`, cylinder factorization `piWeight_cylinderEventProb_prod`, single-coordinate update TV identity `piWeight_update_tvDist_eq`, Dobrushin subadditivity `piWeight_tensorTV_dobrushin_subadditivity`, multiplicative overlap coupling bound `piWeight_tensorTV_one_sub_prod_le`, and a non-degenerate `Fin 2 → Fin 2` witness.

**Main declarations**

- `Probability.PMFFinsuppProdTVInterop.probDistEquivFinsuppProbMeasure`: canonical equivalence between `IsProbDist` and `Finsupp.IsProbMeasure` on `[Fintype X]`.
- `Probability.PMFFinsuppProdTVInterop.distProb_eq_pmfEventProb_toReal_simp`: `@[simp]` bridge between `PaperLib.ProbabilityTheory.distProb` and `PMF.eventProb`.
- `Probability.PMFFinsuppProdTVInterop.finsuppMassLinear_zero_posNegPart_balance`: positive and negative mass balance `(δ ⊔ 0).mass = ((-δ) ⊔ 0).mass = (1 / 2) * δ.l1Norm` when `Finsupp.massLinear δ = 0`.
- `Probability.PMFFinsuppProdTVInterop.finsuppL1Norm_half_eq_supEventProb_diff`: Scheffé's identity equating `(1 / 2) * (η₁ - η₂).l1Norm` to `sup_B |P(B) - Q(B)|`.
- `Probability.PMFFinsuppProdTVInterop.piWeight_marginalEventProb_proj`, `Probability.PMFFinsuppProdTVInterop.piWeight_marginalEventProb_proj_simp`: coordinate marginal event probability projection for `PaperLib.ProbabilityTheory.piWeight`.
- `Probability.PMFFinsuppProdTVInterop.piWeight_tensorTV_dobrushin_subadditivity`: Dobrushin telescoping subadditivity `TV(⊗ u_i, ⊗ v_i) ≤ ∑ i, TV(u_i, v_i)`.
- `Probability.PMFFinsuppProdTVInterop.exists_nontrivial_pmf_finsupp_prodChain_bridge_witness`: non-degenerate `Fin 2 → Fin 2` witness exhibiting all bridged identities simultaneously.

**Literature-linked results**

- *theorem, related* — Canonical equivalences between discrete IsProbDist, Finsupp measures, and PMF event probabilities. (15 declarations; Levin & Peres 2017; Dobrushin 1956)
- *theorem, related* — Canonical equivalences between discrete IsProbDist, Finsupp measures, and PMF event probabilities. (14 declarations; Levin & Peres 2017; Dobrushin 1956)
- *theorem, related* — Zero-net-mass positive/negative balance and Scheffé's variational total-variation identity. (6 declarations; Levin & Peres 2017; Dobrushin 1956)
- *theorem, related* — Product-chain marginal projections, cylinder factorizations, and Dobrushin tensor TV subadditivity. (15 declarations; Dobrushin 1956; Bubley & Dyer 2002)
- *theorem, related* — Product-chain marginal projections, cylinder factorizations, and Dobrushin tensor TV subadditivity. (15 declarations; Dobrushin 1956; Bubley & Dyer 2002)

**Sources**: [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*; [Dobrushin 1956](https://doi.org/10.1137/1101006), *Central Limit Theorem for Nonstationary Markov Chains. I*; [Bubley & Dyer 2002](https://doi.org/10.1109/sfcs.1997.646111), *Path coupling: A technique for proving rapid mixing in Markov chains*


