# Interacting Particle System

Area `PaperLib.Probability.InteractingParticleSystem` of DeepMind's PaperLib: 42 modules, 2,083 public theorems, 391 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ActivatedRandomWalk/Abelian` | 97 | Activated Random Walk Abelian Least-Action Principle and Mass Balance |
| `ActivatedRandomWalk/ActivityCriterion` | 18 | Rolla's Finite-Volume Sleeping Activity Criterion for Activated Random Walk on `ℤ^d` |
| `ActivatedRandomWalk/ConservativeStabilization` | 22 | Conservative Finite-Graph Stabilization and Torus Universality for Activated Random Walk |
| `ActivatedRandomWalk/FlatInstructionStream` | 32 | Flat Instruction-Stream Memorylessness and Markovian Abelian Composition for ARW |
| `ActivatedRandomWalk/InfiniteVolume` | 60 | Infinite-Volume Odometers, Activity Dichotomy, and Critical Density for ARW on `ℤ^d` |
| `ActivatedRandomWalk/LatticeBox` | 68 | Lattice Boxes, Outer Boundaries, Concentric Shells, and Outward Neighbor Maps on `ℤ^d` |
| `ActivatedRandomWalk/LatticeShift` | 29 | Lattice Shift Invariance and Product Ergodicity on `ℤ^d` |
| `ActivatedRandomWalk/Stabilization` | 31 | Measurability and Almost-Sure Stabilization for Finite-Volume ARW |
| `ActivatedRandomWalk/StackMeasure` | 57 | Product Probability Measure on Activated Random Walk Instruction Stacks |
| `ActivatedRandomWalk/State` | 113 | Activated Random Walk Local State Space, Site Transitions, and Instruction Stacks |
| `ActivatedRandomWalk/SynchronousToppling` | 46 | Synchronous Parallel Toppling and Fractional Mass Transport for ARW |
| `ActivatedRandomWalk/ThresholdSharpness` | 12 | Threshold Sharpness and Universality for Activated Random Walk on `ℤ^d` |
| `ActivatedRandomWalk/TrackedInvolution` | 34 | Tracked-Particle Dynamics and Finite-Horizon Involution for Synchronous ARW |
| `ActivatedRandomWalk/TrackedWalk` | 35 | Tracked-Particle Walk Law, Conditional Fractional Mass, and Escape-Mass Bounds for ARW |
| `ActivatedRandomWalk/Truncation` | 5 | Initial-Configuration Truncation for Finite-Volume ARW |
| `ActivatedRandomWalk/WiredChain` | 32 | Driven Wired Activated Random Walk on Lattice Cubes and Wired Threshold Density |
| `ActivatedRandomWalk/WiredNonFixation` | 30 | Wired Non-Fixation and Threshold Comparison for Activated Random Walk on `ℤ^d` |
| `ActivatedRandomWalk/WiredSampling` | 17 | Commutation and Exact Sampling for Driven Wired Activated Random Walk Chains |
| `BlockShuffle` | 29 | The Block Shuffle Process on the Symmetric Group and Piras' Spectral Gap Conjecture |
| `BondSemigroup` | 18 | Finite-Interval Bond Folds, Markov Jump Semigroups, and Active-Jump Expectations |
| `ColoredTASEP` | 37 | Continuous-Time Colored TASEP, Silent-Bond Graphical Construction, and Dualities |
| `ExclusionProcess` | 76 | Symmetric Exclusion Jump Rates, Occupation Fields, Carré du Champ, and Dirichlet Forms |
| `ExclusionRealization` | 31 | Stationary Symmetric Exclusion Realization, Configuration Filtration, and Path Lifts |
| `GreenOccupation` | 66 | Absorbed Jump Semigroups, Green Occupation Potentials, and Birth--Death Hitting Times |
| `HandjaniJungreis` | 39 | Aldous's Spectral-Gap Condition and the Handjani–Jungreis Theorem |
| `HeatKernelComparison` | 19 | Heat-Kernel Comparison Inequality for Permutation Representations |
| `HeckeSorting` | 105 | Zero-Hecke Adjacent Sorting, Silent-Bond Localization, and Word-Reversal Inversion |
| `InterchangeProcess` | 154 | Interchange Process, Permutation Laplacians, and Variational Spectral Gaps |
| `JumpGenerator` | 142 | Finite-State Markov Jump Generators, Semigroups, Uniformization, and $L^2(\mu)$ Adjoint Duality |
| `LatticeFlow/Basic` | 67 | Discrete Divergence Flows on Integer Lattices: Box Kernels and Dyadic Construction |
| `LatticeFlow/Energy` | 23 | Discrete Divergence Flows on Integer Lattices: `L¹`/`L²` Energy Bounds and Smoothed Flows |
| `NetworkMeanField/Basic` | 44 | Interacting Particle Systems on Networks: Generator, Semigroup, and NIMFA Well-Posedness |
| `NetworkMeanField/Bounds` | 17 | Product Initial Conditions, Block Variance, and NIMFA Accuracy Bounds for Network IPS |
| `NetworkMeanField/Covariance` | 8 | Dobrushin Influence Propagation and Semigroup Covariance Bounds for Network IPS |
| `OctopusInequality` | 15 | Caputo–Liggett–Richthammer Octopus Inequality and Aldous's Spectral-Gap Conjecture |
| `SU11Symmetry` | 116 | $\mathfrak{su}(1,1)$ Symmetry and Gamma / Negative-Binomial Duality |
| `SpinConfiguration` | 131 | Exclusion Spin Configurations, Spatial Translations, Cylinder Support, and Bond-Swap Operators |
| `YauEntropy` | 64 | Finite-State Jump-Process Law Evolution, General Adjoint, and Yau's Relative Entropy Inequality |
| `ZeroRangeEquilibrium` | 65 | Zero-Range Process Partition Function, Mean Density, and Inverse Fugacity |
| `ZeroRangeFugacity` | 4 | Regularity and Uniform Ellipticity of Zero-Range Inverse Fugacity |
| `ZeroRangeMeasure` | 24 | Zero-Range Product Equilibrium Measures, Change of Variables, and Witnesses |
| `ZeroRangeProcess` | 51 | Zero-Range Process Dynamics, Cylinder Functions, Dirichlet Form, and Empirical Measure |

### Activated Random Walk Abelian Least-Action Principle and Mass Balance

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.Abelian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/Abelian.lean) · 97 public theorems · 17 definitions · 1,073 lines

Flags: 1 formalization caveat

Finite-volume killed toppling, local commutation, monotonicity, the Abelian least-action principle, extended and finite odometers, sleep domination, interior site-wise mass balance, global particle conservation, and shift-stack invariance for activated random walk (ARW).

**Main declarations**

- Toppling: `IsStableOn`, `initConfig`, `wordOdom`, `toppleOnFrom`, `IsLegalSeqFrom`, `toppleOn`, `IsLegalSeq`, `IsStabilizingSeq`, `StabilizesOn`, `toppleOn_append`, `isLegalSeq_append`.
- Least action: `isLegalSeq_mono`, `toppleOn_mono`, `toppleOn_eq_of_wordOdom_eq`, `wordOdom_le_of_isLegalSeq_of_isStabilizingSeq`, `wordOdom_eq_of_isStabilizingSeq`, `toppleOn_eq_of_isStabilizingSeq`.
- Extended odometers: `leastActionFlatOdometer`, `leastActionMoveOdometer`, `stabilizesOn_mono`, `stabilizesOn_iff_forall_leastActionFlatOdometer_lt_top`.
- Finite observables: `flatOdometer`, `moveOdometer`, `terminalConfig`, `sleepField`, `totalSleepingCount`, `totalSleepingCount_le_card`, `exitCount`.
- Mass balance: `toppleOn_eq_sleepy_iff_of_particleCount_eq_one`, `sleepField_le_sleepInd`, `particleCount_toppleOn_mass_balance`, `mass_balance_interior_unfiltered`, `mass_balance_interior`, `global_particle_conservation`, `exitCount_le_sum_init`.
- Shift invariance: `toppleOnFrom_blockStart_eq_shiftStack`, `stabilizesOn_iff_shiftStack`, `isLegalSeqFrom_blockStart_iff_shiftStack`, `terminalConfig_shiftStack_eq`, `sleepField_shiftStack_eq`, `totalSleepingCount_shiftStack_eq`, `flatOdometer_shiftStack_eq`, `moveOdometer_shiftStack_eq`.
- Witnesses: `exists_nontrivial_arw_stabilizing_witness`, `exists_not_stabilizesOn_witness`.

**Literature-linked results**

- *theorem, exact match* — Abelian least-action minimality of legal odometers, invariance of terminal configurations under stabilizing sequences, and interior mass balance. (5 declarations; Rolla & Sidoravicius 2011)

**Sources**: [Rolla & Sidoravicius 2011](https://doi.org/10.1007/s00222-011-0344-5), *Absorbing-state phase transition for driven-dissipative stochastic dynamics on ℤ*; [Dickman, Rolla & Sidoravicius 2010](https://doi.org/10.1007/s10955-009-9918-7), *Activated Random Walkers: Facts, Conjectures and Challenges*; [Bond & Levine 2016](https://doi.org/10.1137/15m1030984), *Abelian Networks I. Foundations and Examples*


### Rolla's Finite-Volume Sleeping Activity Criterion for Activated Random Walk on `ℤ^d`

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.ActivityCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/ActivityCriterion.lean) · 18 public theorems · 2 definitions · 1,478 lines

This module completes the Layer 3 Activated Random Walk (ARW) infrastructure on `ℤ^d` by connecting synchronous parallel toppling (`SynchronousToppling`), the infinite-volume odometer and ergodic framework (`InfiniteVolume`), and the tracked-particle Pólya escape-mass bound (`TrackedWalk`) to establish Rolla's finite-volume sleeping activity criterion and universal critical-density bounds in dimensions `1 ≤ d ≤ 2` (`[NeZero d]`, `d ≤ 2`).

**Main declarations**

- **Synchronous-vs-infinite-volume odometer identity & terminal sleep field**:
- `syncFlatOdom_le_infiniteFlatOdometer`, `syncMoveOdom_le_infiniteMoveOdometer`
- `exists_syncFlatOdom_eq_infiniteFlatOdometer_of_fixatesLocally`
- `iSup_syncFlatOdom_eq_infiniteFlatOdometer`
- `terminalSleepInd`, `terminalSleepInd_def`, `terminalSleepInd_le_one_of_fixatesLocally`, `terminalSleepInd_shift`, `measurable_terminalSleepInd`
- `particleCount_syncConfig_eventually_eq`, `terminalSleepInd_eq_sleepField_of_box_odometer_eq`
- **Mass-transport lower bound (`1 ≤ d ≤ 2`)**:
- `integral_terminalSleepInd_ge_density_of_fixatesLocally`: if an ergodic initial law `ν` of density `ζ` fixates locally almost surely under `ν ⊗ ℙ_λ` in dimension `1 ≤ d ≤ 2`, then `ζ ≤ ∫ terminalSleepInd d q.1 q.2 0 ∂(ν ⊗ ℙ_λ)`.
- **Finite-volume sleeping activity criterion & universal bounds (`1 ≤ d ≤ 2`)**:
- `staysActive_ae_of_sleeping_density_lt`: if `ℙ_λ(S(B_N) ≥ ρ |B_N|) ≤ b_N → 0` uniformly in `η₀` (eventually in `N`), then every ergodic initial law of density `ζ > ρ` stays active a.s.
- `arwCriticalDensity_le_of_sleeping_density_lt`
- `arwCriticalDensity_le_of_exp_tail`
- `staysActive_ae_of_gt_one`: every ergodic initial law of density `ζ > 1` stays active a.s.
- `arwCriticalDensity_le_one`: `arwCriticalDensity d lam ≤ 1` for all `1 ≤ d ≤ 2`, `lam : ℝ`.
- `staysActive_ae_of_arwCriticalDensity_lt_dim`: unconditional supercriticality above `arwCriticalDensity d lam` for `1 ≤ d ≤ 2`.
- **Non-vacuity witnesses**:
- `exists_nontrivial_arw_activityCriterion_witness`: explicit `d = 2` positive activity witness (constant density `2 > 1` stays active a.s.) and negative fixation witness (density `0` fixates locally a.s.).

**Literature-linked results**

- *theorem, exact match* — Monotone identification of infinite-volume flat odometers via synchronous toppling and the finite-volume sleeping density criterion implying sustained activity and critical density at most one. (4 declarations; Rolla & Sidoravicius 2011; Dickman, Rolla & Sidoravicius 2010)

**Sources**: [Rolla & Sidoravicius 2011](https://doi.org/10.1007/s00222-011-0344-5), *Absorbing-state phase transition for driven-dissipative stochastic dynamics on ℤ*; [Dickman, Rolla & Sidoravicius 2010](https://doi.org/10.1007/s10955-009-9918-7), *Activated Random Walkers: Facts, Conjectures and Challenges*; [Amir & Gurel-Gurevich 2010](https://doi.org/10.1214/ecp.v15-1536), *On Fixation of Activated Random Walks*


### Conservative Finite-Graph Stabilization and Torus Universality for Activated Random Walk

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.ConservativeStabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/ConservativeStabilization.lean) · 22 public theorems · 20 definitions · 1,467 lines

Flags: states conjecture(s)

This module develops conservative finite-graph activated random walk (ARW) on `V` (`Finset.univ`) without boundary killing, the nearest-neighbor discrete torus `Fin d → ZMod L`, and the Levine–Silvestri dense indistinguishability conjecture under standard Lean axioms.

**Main declarations**

- **Connectivity and conservative mass balance**: `IsAdjConnected`, `isAdjConnected_def`, `isAdjConnected_iff`, `sum_particleCount_toppleOn_univ`, `sum_sleepCount_toppleOn_univ_of_isStabilizingSeq`, `totalSleepingCount_univ_eq_sum`, `not_stabilizesOn_univ_of_card_lt_sum`, `exists_leastActionMoveOdometer_univ_eq_top`, `sum_leastActionMoveOdometer_univ_eq_top`, `leastActionMoveOdometer_univ_eq_top`, `leastActionFlatOdometer_univ_eq_top`.
- **Conservative stabilization and reachability**: `ae_stabilizesOn_univ_of_sum_le_card`, `measure_sleepField_univ_eq_pos`.
- **Discrete torus, conjecture, and witness**: `torusNeighbors`, `torusNeighbors_def`, `mem_torusNeighbors`, `torusNeighbors_nonempty`, `torusNeighbors_symm`, `torusNeighbors_add`, `isAdjConnected_torusNeighbors`, `torusSleepLaw`, `torusSleepLaw_def`, `instIsProbabilityMeasureTorusSleepLaw`, `ARWDenseIndistinguishableConjecture`, `arwDenseIndistinguishableConjecture_def`, `arwDenseIndistinguishableConjecture_iff`, `exists_nontrivial_conservativeStabilization_witness`.

**Literature-linked results**

- *theorem, exact match* — Almost-sure conservative stabilization on connected finite graphs whenever total initial mass does not exceed vertex cardinality and non-stabilization strictly above capacity. (3 declarations; Levine & Silvestri 2024; Rolla 2020)
- *conjecture, exact match* — Levine-Silvestri dense indistinguishability conjecture on discrete tori for equal-mass initial configurations at supercritical density below one. (1 declaration; Levine & Silvestri 2024)

**Sources**: [Levine & Silvestri 2024](https://doi.org/10.1214/24-ps25), *Universality conjectures for activated random walk*; [Rolla 2020](https://doi.org/10.1214/19-ps339), *Activated Random Walks on ℤ^d*; [Rolla & Tournier 2018](https://doi.org/10.1214/17-aihp827), *Non-fixation for biased Activated Random Walks*


### Flat Instruction-Stream Memorylessness and Markovian Abelian Composition for ARW

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.FlatInstructionStream` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/FlatInstructionStream.lean) · 32 public theorems · 8 definitions · 1,194 lines

This module develops general `ARWState` finite-volume stabilization, exact Abelian active superposition, flat instruction-stream memorylessness, and the Markovian Abelian composition law for single-site driven activated random walk (ARW) transitions under standard Lean axioms.

**Main declarations**

- **General `ARWState` stabilization and active superposition**: `arwState_le_ofNat_particleCount`, `stabilizesOn_of_stabilizesOn_particleCount`, `ae_stabilizesOn_arwState`, `toppleOn_update_addActive`, `sum_particleCount_toppleOn_le`, `terminalStateConfig`, `terminalStateConfig_initConfig`, `measurable_terminalStateConfig`, `isStableOn_terminalStateConfig`, `boolToARWConfig`, `wiredAddActive`, `terminalBoolConfig`.
- **Flat instruction-stream memorylessness and Markovian Abelian composition**: `flatStream`, `shiftFlatStack`, `measurable_shiftFlatStack`, `wiredSingleSiteMatrix`, `isStochasticMatrix_wiredSingleSiteMatrix`, `measureReal_terminalBoolConfig_update_addActive`.

**Literature-linked results**

- *theorem, exact match* — Almost-sure stabilization from active particle configurations and exact pushforward law under adding an active particle and stablizing via the single-site wired Markov transition matrix. (3 declarations; Rolla 2020; Levine & Silvestri 2024)

**Sources**: [Rolla 2020](https://doi.org/10.1214/19-ps339), *Activated Random Walks on ℤ^d*; [Levine & Silvestri 2024](https://doi.org/10.1214/24-ps25), *Universality conjectures for activated random walk*; [Bond & Levine 2016](https://doi.org/10.1137/15m1030984), *Abelian Networks I. Foundations and Examples*


### Infinite-Volume Odometers, Activity Dichotomy, and Critical Density for ARW on `ℤ^d`

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.InfiniteVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/InfiniteVolume.lean) · 60 public theorems · 8 definitions · 1,155 lines

Flags: 1 formalization caveat

Infinite-volume flat and movement odometers on `ℤ^d` with translation equivariance and joint measurability, neighbor propagation of activity, the 0-1 phase dichotomy under ergodic initial laws, ergodic initial laws of every nonnegative density, and the ARW critical density `arwCriticalDensity d lam`.

**Main declarations**

- **Infinite-volume odometers & measurability**: `infiniteFlatOdometer`, `infiniteMoveOdometer`, `infiniteFlatOdometer_def`, `infiniteMoveOdometer_def`, `infiniteFlatOdometer_mono`, `infiniteMoveOdometer_mono`, `leastActionFlatOdometer_le_infiniteFlatOdometer`, `leastActionMoveOdometer_le_infiniteMoveOdometer`, `infiniteFlatOdometer_eq_iSup_finset`, `infiniteMoveOdometer_eq_iSup_finset`, `leastActionFlatOdometer_shift`, `infiniteFlatOdometer_shift`, `infiniteMoveOdometer_shift`, `infiniteMoveOdometer_le_infiniteFlatOdometer`, `infiniteMoveOdometer_eq_top_iff_infiniteFlatOdometer_eq_top`, `infiniteMoveOdometer_lt_top_iff_infiniteFlatOdometer_lt_top`, `exists_leastActionFlatOdometer_eq_of_lt_top`, `infiniteMoveOdometer_toNat_eq_blockIndex`, `measurable_leastActionFlatOdometer_prod`, `measurable_leastActionMoveOdometer_prod`, `measurable_flatOdometer_prod`, `measurable_moveOdometer_prod`, `measurable_sleepField_prod`, `measurable_totalSleepingCount_prod`, `measurable_infiniteFlatOdometer`, `measurable_infiniteMoveOdometer`.
- **Activity, local fixation, and neighbor propagation**: `StaysActive`, `FixatesLocally`, `staysActive_iff`, `fixatesLocally_iff`, `staysActive_iff_infiniteFlatOdometer`, `fixatesLocally_iff_infiniteFlatOdometer`, `StaysActive.mono`, `FixatesLocally.anti`, `not_staysActive_and_fixatesLocally`, `fixatesLocally_zero`, `staysActive_shift_iff`, `fixatesLocally_shift_iff`, `measurableSet_staysActive`, `measurableSet_fixatesLocally`, `infiniteMoveOdometer_eq_top_of_tendsto_stepCount`, `staysActive_iff_exists_eq_top`, `staysActive_iff_origin_eq_top`, `staysActive_or_fixatesLocally`, `staysActive_iff_origin_visits_unbounded`, `ae_forall_tendsto_stepCount_latticeNeighbors`.
- **Product ergodicity, 0-1 dichotomy, ergodic initial laws, and critical density**: `arwProdShift`, `measurePreserving_arwProdShift`, `arwProd_ergodic_zero_one`, `staysActive_ae_or_fixatesLocally_ae`, `staysActive_ae_iff_not_fixatesLocally_ae`, `staysActive_ae_iff_origin_eq_top_ae`, `IsErgodicInitialLawOfDensity`, `isErgodicInitialLawOfDensity_iff`, `IsErgodicInitialLawOfDensity.density_nonneg`, `IsErgodicInitialLawOfDensity.integral_eval`, `IsErgodicInitialLawOfDensity.integral_sum_finset`, `isErgodicInitialLawOfDensity_dirac_const`, `exists_isErgodicInitialLawOfDensity_of_nonneg`, `fixatesLocally_ae_of_density_zero`, `arwCriticalDensity`, `arwCriticalDensity_def`, `arwCriticalDensity_nonneg`, `arwCriticalDensity_le_of_forall_staysActive`, `staysActive_ae_of_arwCriticalDensity_lt`, `exists_nontrivial_arw_infiniteVolume_witness`.

**Literature-linked results**

- *theorem, exact match* — Monotone exhaustion of infinite-volume odometers by finite sets and equivalence between infinite movement and infinite flat odometers. (2 declarations; Rolla, Sidoravicius & Zindy 2019)

**Sources**: [Rolla, Sidoravicius & Zindy 2019](https://doi.org/10.1007/s00023-019-00797-0), *Universality and Sharpness in Activated Random Walks*; [Rolla & Sidoravicius 2011](https://doi.org/10.1007/s00222-011-0344-5), *Absorbing-state phase transition for driven-dissipative stochastic dynamics on ℤ*; [Rolla 2020](https://doi.org/10.1214/19-ps339), *Activated Random Walks on ℤ^d*


### Lattice Boxes, Outer Boundaries, Concentric Shells, and Outward Neighbor Maps on `ℤ^d`

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.LatticeBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/LatticeBox.lean) · 68 public theorems · 10 definitions · 733 lines

Flags: 1 formalization caveat

Combinatorial geometry of `d`-dimensional `ℓ^∞` integer lattice boxes on `Fin d → ℤ` for all `d : ℕ` (assuming `[NeZero d]` where a coordinate is required), reusing `PaperLib.ProbabilityTheory.latticeSignedBasis` from `PaperLib.Probability.RandomWalk.LatticeWalk.Basic`.

**Main declarations**

- In `namespace ProbabilityTheory`:
- **Nearest neighbors**: `latticeNeighbors`, `mem_latticeNeighbors_iff`, `card_latticeNeighbors`, `latticeNeighbors_nonempty`, `latticeNeighbors_symm`, `self_not_mem_latticeNeighbors`, `latticeNeighbors_add`, `latticeNeighbors_sub`.
- **`ℓ^∞` norm and boxes**: `siteInfNorm`, `siteInfNorm_zero`, `siteInfNorm_eq_zero_iff`, `natAbs_le_siteInfNorm`, `siteInfNorm_le_iff`, `exists_natAbs_eq_siteInfNorm`, `siteInfNorm_neg`, `siteInfNorm_add_latticeSignedBasis_le`, `abs_sub_siteInfNorm_le_one_of_mem_latticeNeighbors`, `latticeBox`, `mem_latticeBox_iff`, `mem_latticeBox_iff_forall_abs`, `card_latticeBox`, `zero_mem_latticeBox`, `latticeBox_nonempty`, `latticeBox_mono`, `two_mul_pow_le_card_latticeBox`, `four_mul_sq_le_card_latticeBox_two`.
- **Outer boundary & unique interior neighbor**: `latticeBoxBoundary`, `mem_latticeBoxBoundary_iff`, `siteInfNorm_of_mem_latticeBoxBoundary`, `card_latticeBoxBoundary`, `latticeBoxInteriorNeighbor`, `latticeBoxInteriorNeighbor_mem_latticeBox`, `latticeBoxInteriorNeighbor_mem_latticeNeighbors`, `mem_latticeNeighbors_latticeBoxInteriorNeighbor`, `eq_latticeBoxInteriorNeighbor_of_mem_latticeBox`, `filter_latticeBox_mem_latticeNeighbors_eq_singleton`.
- **Concentric shells & cumulative sets**: `latticeCycle`, `latticeCumulBox`, `latticeCumulAll`, `disjoint_latticeCycle`, `biUnion_latticeCycle_eq_latticeBox`, `disjoint_latticeBoxBoundary_latticeBox`, `latticeCumulBox_eq_latticeBox`, `card_latticeCumulBox_succ`, `latticeCumulAll_zero`, `latticeCumulAll_succ`, `latticeCumulAll_N_add_one`.
- **Outward backward neighbor map**: `backwardNeighbor`, `backwardNeighbor_mem_latticeNeighbors`, `mem_latticeNeighbors_backwardNeighbor`, `siteInfNorm_backwardNeighbor`, `backwardNeighbor_injective`, `backwardNeighbor_mem_latticeBoxBoundary`, `latticeBoxInteriorNeighbor_backwardNeighbor`, `backwardNeighbor_mem_latticeCycle_pred`, `eq_of_mem_latticeNeighbors_backwardNeighbor_of_siteInfNorm_le`.
- **Equivalence, entropy bounds & witnesses**: `z2EquivFin2`, `latticeBox_entropy_arith`, `latticeBox_entropy_const_two_le`, `latticeBox_two_witness`, `latticeBoxBoundary_two_mem_witness`, `backwardNeighbor_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Nearest-neighbor cardinality 2d, symmetry, and box volume (2N + 1)^d on ℤ^d. (3 declarations; Rolla 2020)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Rolla 2020](https://doi.org/10.1214/19-ps339), *Activated Random Walks on ℤ^d*


### Lattice Shift Invariance and Product Ergodicity on `ℤ^d`

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.LatticeShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/LatticeShift.lean) · 29 public theorems · 6 definitions · 663 lines

Spatial shift actions of `ℤ^d` (`Fin d → ℤ`) on `(Fin d → ℤ) → α`, shift-invariance and ergodicity predicates, and **product ergodicity** for an ergodic law paired with `Measure.infinitePi`.

**Main declarations**

- `ProbabilityTheory.latticeShift`, `ProbabilityTheory.latticeShiftMeasurableEquiv`, `ProbabilityTheory.measurable_latticeShift`, `ProbabilityTheory.prodLatticeShift`, `ProbabilityTheory.prodLatticeShiftMeasurableEquiv`: spatial shifts and measurable automorphisms.
- `ProbabilityTheory.IsLatticeShiftInvariant`, `ProbabilityTheory.IsErgodicLatticeShift`, `ProbabilityTheory.IsErgodicLatticeShift.ae_const_of_shiftInvariant`, `ProbabilityTheory.isErgodicLatticeShift_dirac_const`: invariance, ergodicity, a.e. constancy, and Dirac witnesses.
- `ProbabilityTheory.measurePreserving_latticeShift_infinitePi`, `ProbabilityTheory.measurePreserving_prodLatticeShift`, `ProbabilityTheory.prod_infinitePi_ergodic_zero_one`: shift invariance and product ergodicity.
- `ProbabilityTheory.exists_nontrivial_latticeShift_ergodic_witness`: nontrivial witness on `((Fin 1 → ℤ) → ℕ) × ((Fin 1 → ℤ) → Bool)`.

**Literature-linked results**

- *theorem, exact match* — Almost-everywhere constancy of shift-invariant observables and product zero-one ergodicity under joint lattice translations. (3 declarations; Rolla, Sidoravicius & Zindy 2019; Liggett 1985)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Rolla, Sidoravicius & Zindy 2019](https://doi.org/10.1007/s00023-019-00797-0), *Universality and Sharpness in Activated Random Walks*


### Measurability and Almost-Sure Stabilization for Finite-Volume ARW

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.Stabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/Stabilization.lean) · 31 public theorems · 1 definitions · 737 lines

This module establishes measurability of finite-volume activated random walk (ARW) observables on an arbitrary vertex type `V` (without `[Countable V]`) and proves almost-sure stabilization under `arwStackMeasure` whenever every site in `Λ` admits a directed escape path to `V \ Λ`.

**Main declarations**

- **Measurability on finite `Λ : Finset V`**: `measurable_blockStart`, `measurable_blockIndex`, `measurable_stepCount`, `measurable_toppleOn_apply`, `measurable_toppleOn`, `measurableSet_isLegalSeq`, `measurableSet_isStabilizingSeq`, `measurableSet_stabilizesOn`, `measurable_leastActionFlatOdometer`, `measurable_leastActionMoveOdometer`, `measurable_flatOdometer`, `measurable_moveOdometer`, `measurable_terminalConfig_apply`, `measurable_terminalConfig`, `measurable_sleepField`, `measurable_totalSleepingCount`, `measurable_exitCount`.
- **Escape paths and almost-sure stabilization**: `HasEscapePaths`, `hasEscapePaths_def`, `hasEscapePaths_empty`, `hasEscapePaths_iff_exists_dist`, `exists_escape_dist_dir`, `hasEscapePaths_latticeBox`, `tendsto_stepCount_iff_forall_exists`, `stabilizesOn_of_forall_exists_stepCount`, `stabilizesOn_of_tendsto_stepCount`, `ae_stabilizesOn_arwStackMeasure`, `ae_stabilizesOn_latticeBox`.
- **Non-vacuity witness**: `exists_nontrivial_arw_stabilization_witness` on `latticeBox 2 0`.

**Literature-linked results**

- *theorem, exact match* — Measurability of finite-volume odometers, terminal configurations, and sleeping indicators together with escape-path existence on lattice boxes. (4 declarations; Rolla 2020; Dickman, Rolla & Sidoravicius 2010)

**Sources**: [Rolla 2020](https://doi.org/10.1214/19-ps339), *Activated Random Walks on ℤ^d*; [Bond & Levine 2016](https://doi.org/10.1137/15m1030984), *Abelian Networks I. Foundations and Examples*; [Dickman, Rolla & Sidoravicius 2010](https://doi.org/10.1007/s10955-009-9918-7), *Activated Random Walkers: Facts, Conjectures and Challenges*


### Product Probability Measure on Activated Random Walk Instruction Stacks

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.StackMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/StackMeasure.lean) · 57 public theorems · 10 definitions · 799 lines

Flags: 1 formalization caveat

Canonical product probability law `arwStackMeasure` on `ARWStack V` built from `Measure.infinitePi`, `uniformOn`, and `geometricMeasure`, with marginals, exact step probabilities and expectations, independence APIs, block-shift invariance and prefix-suffix independence under `shiftStack`, and spatial shift invariance via `arwStackIncrementEquiv`.

**Main declarations**

- **Parameter & measures**: `sleepSuccessProb`, `siteMoveStepMeasure`, `siteMoveStackMeasure`, `moveStackMeasure`, `siteSleepStackMeasure`, `sleepStackMeasure`, `arwStackMeasure`, and their `IsProbabilityMeasure` results.
- **Marginals & probabilities**: `map_arwStackEquiv_arwStackMeasure`, `map_move_arwStackMeasure`, `map_sleep_arwStackMeasure`, `indepFun_move_sleep_arwStackMeasure`, `measure_move_eq_inv_card`, `measure_move_eq_zero_of_notMem`, `measureReal_move_eq`, `ae_move_mem_adj`, `ae_forall_move_mem_adj_finset`, `ae_forall_move_mem_adj`, `measure_sleep_eq`, `measure_sleep_zero`, `measureReal_sleepInd_eq_one`, `integral_sleepInd_eq`.
- **Independence**: `iIndepFun_move_site_step`, `iIndepFun_move_sites`, `iIndepFun_move_uncurry`, `iIndepFun_sleep_sites`, `iIndepFun_sleep_site_step`, `iIndepFun_sleepInd_at`, `indep_comap_move_restrict_of_disjoint`, `indep_comap_move_finset_restrict_of_disjoint`.
- **Shift & prefix-suffix**: `movePrefix`, `measurable_movePrefix`, `measurable_shiftStack`, `measurePreserving_shiftStack`, `indepFun_movePrefix_shiftStack`.
- **Lattice shift & increments**: `arwStackIncrementEquiv`, `arwLatticeShift`, `map_arwStackIncrementEquiv_eq_infinitePi`, `measurePreserving_arwStackIncrementEquiv`, `arwStackIncrementEquiv_arwLatticeShift`, `measurable_arwLatticeShift`, `measurePreserving_arwLatticeShift`, `measurePreserving_arwStackIncrementEquiv_latticeNeighbors`, `measurePreserving_arwLatticeShift_latticeNeighbors`.
- **Witness**: `exists_nontrivial_arwStackMeasure_witness`.

**Literature-linked results**

- *theorem, exact match* — Probability-measure instance, independence of movement and sleep instruction stacks, and uniform neighbor transition probabilities. (3 declarations; Rolla & Sidoravicius 2011; Dickman, Rolla & Sidoravicius 2010)

**Sources**: [Rolla & Sidoravicius 2011](https://doi.org/10.1007/s00222-011-0344-5), *Absorbing-state phase transition for driven-dissipative stochastic dynamics on ℤ*; [Dickman, Rolla & Sidoravicius 2010](https://doi.org/10.1007/s10955-009-9918-7), *Activated Random Walkers: Facts, Conjectures and Challenges*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*


### Activated Random Walk Local State Space, Site Transitions, and Instruction Stacks

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.State` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/State.lean) · 113 public theorems · 25 definitions · 858 lines

Flags: 1 formalization caveat

Local state space, single-site transitions, local active commutation, monotonicity, and modified site-wise instruction stacks for activated random walk (ARW) on an arbitrary vertex set `V`.

**Main declarations**

- `ARWState` (`zero`, `sleepy`, `active n` for `n + 1` active particles) with `LinearOrder` (`0 < s < 1 < 2 < ...`), `Zero`, `Inhabited`, `Countable`, discrete `MeasurableSpace`, and `toOrdNat`, `ofNat`, `particleCount`, `activeCount`, `sleepCount`, `isActive`, `IsActive`, `addActive`, `subActive`.
- `ARWInstr`, `moveTrans`, `sleepTrans`, `applyInstr`, `outerBoundary`, `restrictConfig`, `isActive_applyInstr_of_ne`, `applyInstr_comm_of_ne`, `applyInstr_mono`, `restrictConfig_mono`, `restrictConfig_applyInstr_comm_of_mem`.
- `ARWStack`, `arwStackEquiv`, `arwStackMeasurableEquiv`, `measurable_move`, `measurable_sleep`, `sleepInd`, `stepCount`, `blockStart`, `blockIndex`, `flatInstr`, `shiftStack`.
- `exists_nontrivial_arwState_comm_witness`: non-vacuity witness on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Commutation of disjoint site instructions and order monotonicity of ARW toppling transitions. (2 declarations; Rolla 2020)

**Sources**: [Rolla 2020](https://doi.org/10.1214/19-ps339), *Activated Random Walks on ℤ^d*; [Rolla & Sidoravicius 2011](https://doi.org/10.1007/s00222-011-0344-5), *Absorbing-state phase transition for driven-dissipative stochastic dynamics on ℤ*


### Synchronous Parallel Toppling and Fractional Mass Transport for ARW

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.SynchronousToppling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/SynchronousToppling.lean) · 46 public theorems · 10 definitions · 902 lines

Flags: 2 formalization caveats

Deterministic round-by-round synchronous (parallel) activated random walk (ARW) dynamics on `Fin d → ℤ` (for all `d : ℕ`) and fractional mass transport `fracMass`, together with the increment-based stack representation `stackOfDir`, spatial shift equivariance under `arwLatticeShift`, causal-cone locality, and stabilization constancy.

**Main declarations**

- In `namespace ProbabilityTheory`:
- **Increment-based stacks & shift**: `stackOfDir`, `stackOfDir_def`, `stackOfDir_move`, `stackOfDir_sleep`, `stackOfDir_move_mem_latticeNeighbors`, `stackOfDir_injective`, `exists_unique_stackOfDir_of_mem_latticeNeighbors`, `arwLatticeShift_stackOfDir`.
- **Synchronous toppling**: `syncStep`, `syncPair`, `syncFlatOdom`, `syncConfig`, `syncInstr`, `syncMoves`, `syncInCount`, `syncMoveOdom`, `syncFlatOdom_def`, `syncConfig_def`, `syncInstr_def`, `syncMoves_def`, `syncInCount_def`, `syncMoveOdom_def`, `syncMoves_iff_exists_move`, `syncFlatOdom_mono`, `syncFlatOdom_le`, `syncMoveOdom_mono`, `syncMoveOdom_le_syncFlatOdom`, `syncMoveOdom_le`, `particleCount_syncConfig_succ`, `sync_mass_balance`, `syncConfig_eq_sleepy_iff`, `syncFlatOdom_shift`, `syncConfig_shift`, `syncMoveOdom_shift`, `sync_congr_of_move_lt_on_box`, `sync_congr_of_move_lt`, `sync_eq_of_eq_on_box`.
- **Fractional mass transport**: `fracMass`, `fracMass_zero`, `fracMass_succ`, `fracMass_nonneg`, `fracMass_eq_zero_of_siteInfNorm_sub_gt`, `sum_fracMass_origin`, `sum_fracMass_target`, `fracMass_shift`, `fracMass_const_after_stabilize`.

**Literature-linked results**

- *theorem, exact match* — Injectivity and spatial shift equivariance of increment-encoded stacks and discrete conservation of fractional mass under synchronous toppling. (3 declarations; Rolla 2020)

**Sources**: [Rolla 2020](https://doi.org/10.1214/19-ps339), *Activated Random Walks on ℤ^d*; [Rolla & Sidoravicius 2011](https://doi.org/10.1007/s00222-011-0344-5), *Absorbing-state phase transition for driven-dissipative stochastic dynamics on ℤ*


### Threshold Sharpness and Universality for Activated Random Walk on `ℤ^d`

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.ThresholdSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/ThresholdSharpness.lean) · 12 public theorems · 1 definitions · 465 lines

Flags: **1 megatheorem** (stated, not proved)

This module formalizes the Rolla–Sidoravicius–Zindy universality and threshold-sharpness theory for the absorbing-state phase transition of Activated Random Walk (ARW) on `ℤ^d` (`d ≥ 1`, `[NeZero d]`) at positive sleep rate `lam > 0`, combining:

- one published `megatheorem` pillar (`rolla_sidoravicius_zindy_criticalDensity_bounds`),
- unconditional proofs under standard Lean axioms of universal subcritical local fixation below `arwCriticalDensity d lam` (discharged via `PoissonComparison`) and supercritical sustained activity and non-fixation above `arwCriticalDensity d lam` in every dimension `d ≥ 1` (discharged via `SupercriticalDensity`),
- unconditional off-criticality equivalences and unique-threshold characterizations proved under standard Lean axioms, and
- unconditional base-case and hypothesis-sharpness theorems proved under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `rolla_sidoravicius_zindy_criticalDensity_bounds` — Non-triviality and universal upper bound of the ARW critical density on `ℤ^d` [Rolla, Sidoravicius & Zindy 2019; Stauffer & Taggi 2018; Rolla & Sidoravicius 2011; Sidoravicius & Teixeira 2017]

**Main results**

- All public declarations live in `namespace PaperLib.ProbabilityTheory`:
- **Published `megatheorem` pillar (`d ≥ 1`, `lam > 0`)**:
- `rolla_sidoravicius_zindy_criticalDensity_bounds`: `0 < arwCriticalDensity d lam` and `arwCriticalDensity d lam ≤ 1` for every dimension `d ≥ 1` and sleep rate `lam > 0`.
- **Unconditional subcritical fixation & supercritical activity (`d ≥ 1`, `lam > 0`, standard Lean axioms)**:
- `rolla_sidoravicius_zindy_subcritical_fixatesLocally`: every `ℤ^d`-ergodic initial law `ν` of density `ζ < arwCriticalDensity d lam` fixates locally almost surely under `ν.prod (arwStackMeasure (latticeNeighbors d) lam)`.
- `rolla_sidoravicius_zindy_supercritical_staysActive`: every `ℤ^d`-ergodic initial law `ν` of density `ζ > arwCriticalDensity d lam` stays active almost surely under `ν.prod (arwStackMeasure (latticeNeighbors d) lam)`.
- `rolla_sidoravicius_zindy_supercritical_not_fixatesLocally`: supercritical ergodic initial laws satisfy `¬ FixatesLocally d q.1 q.2` almost surely.
- **Unconditional threshold characterizations (`d ≥ 1`, `lam > 0`, standard Lean axioms)**:
- `staysActive_ae_iff_arwCriticalDensity_lt_of_ne` and `fixatesLocally_ae_iff_lt_arwCriticalDensity_of_ne`: exact off-criticality equivalences for `ζ ≠ arwCriticalDensity d lam`.
- `eq_arwCriticalDensity_of_ergodic_dichotomy` and `existsUnique_arwThresholdDensity`: `arwCriticalDensity d lam` is the unique real threshold separating subcritical almost-sure local fixation from supercritical almost-sure failure of local fixation across ergodic laws.
- **Unmarked base cases & hypothesis-sharpness witnesses under standard Lean axioms**:
- `arwCriticalDensity_dim_le_two_bounds`: unconditional bounds `0 ≤ arwCriticalDensity d lam ∧ arwCriticalDensity d lam ≤ 1` for `1 ≤ d ≤ 2` and `lam : ℝ`.
- `arwCriticalDensity_eq_zero_of_nonpos` and `staysActive_ae_of_nonpos_sleep_of_pos_density`: for `1 ≤ d ≤ 2` and `lam ≤ 0`, `arwCriticalDensity d lam = 0` and every positive-density ergodic law stays active almost surely, showing `0 < lam` cannot be dropped in `0 < arwCriticalDensity d lam`.
- `exists_shiftInvariant_nonErgodic_mixed_fixation` and `exists_shiftInvariant_nonErgodic_mixed_fixation_of_pos_lt_three`: explicit shift-invariant non-ergodic convex combinations failing both almost-sure fixation and almost-sure non-fixation, showing ergodicity (`IsErgodicLatticeShift`) cannot be dropped.

**Sources**: [Rolla, Sidoravicius & Zindy 2019](https://doi.org/10.1007/s00023-019-00797-0), *Universality and Sharpness in Activated Random Walks*; [Stauffer & Taggi 2018](https://doi.org/10.1214/17-aop1224), *Critical density of activated random walks on transitive graphs*; [Rolla & Sidoravicius 2011](https://doi.org/10.1007/s00222-011-0344-5), *Absorbing-state phase transition for driven-dissipative stochastic dynamics on ℤ*; [Sidoravicius & Teixeira 2017](https://doi.org/10.1214/17-ejp50), *Absorbing-state transition for Stochastic Sandpiles and Activated Random Walks*; [Rolla 2020](https://doi.org/10.1214/19-ps339), *Activated Random Walks on ℤ^d*


### Tracked-Particle Dynamics and Finite-Horizon Involution for Synchronous ARW

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.TrackedInvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/TrackedInvolution.lean) · 34 public theorems · 9 definitions · 884 lines

Flags: 2 formalization caveats

Tracked-particle trajectory `trackedPos`, move indicator `trackedMoved`, cumulative move count `trackedMoveCount`, padded direction sequence `paddedDir`, and the explicit round-by-round involution `swapRound` / `swapRoundFin` on `ℤ^d` proving that the finite-horizon padded step sequence of the tracked particle has the exact uniform `i.i.d.` simple symmetric random walk law.

**Main declarations**

- In `namespace ProbabilityTheory`:
- **Tracked particle & infinite-space involution**: `trackedPos`, `trackedPos_zero`, `trackedMoved`, `trackedMoved_def`, `trackedMoved_eq_true_iff`, `trackedPos_succ`, `siteInfNorm_trackedPos_le`, `trackedMoveCount`, `trackedMoveCount_zero`, `trackedMoveCount_succ`, `trackedMoveCount_mono`, `trackedMoveCount_le`, `trackedMoveCount_lt_of_trackedMoved`, `trackedMoved_unique`, `paddedDir`, `paddedDir_zero`, `paddedDir_succ`, `paddedDir_eq_of_trackedMoved`, `paddedDir_eq_dummy_of_le`, `tracked_congr_of_sync`, `tracked_congr_of_move_lt`, `swapRound`, `swapRound_def`, `swapRound_involutive`, `paddedDir_succ_eq_paddedDir_swapRound`.
- **Finite-space involution & uniform law**: `extendLatticeDir`, `extendLatticeDir_def`, `extendLatticeDir_apply_of_mem`, `extendDummyDir`, `extendDummyDir_def`, `extendDummyDir_apply_of_lt`, `paddedDirFin`, `paddedDirFin_def`, `paddedDirFin_zero`, `swapRoundFin`, `swapRoundFin_def`, `swapRoundFin_involutive`, `paddedDirFin_succ_eq_paddedDirFin_swapRoundFin`, `paddedDirFin_eq_paddedDir_of_eq_on_box`, `card_paddedDirFin_eq`, `card_paddedDirFin_eq_pow`, `card_paddedDirFin_ratio`.
- **Witness**: `exists_nontrivial_sync_and_swapRoundFin_witness`.

**Literature-linked results**

- *theorem, exact match* — Involutivity of the finite-horizon round-swap transformation preserving the padded walk law. (3 declarations; Rolla & Sidoravicius 2011)

**Sources**: [Rolla & Sidoravicius 2011](https://doi.org/10.1007/s00222-011-0344-5), *Absorbing-state phase transition for driven-dissipative stochastic dynamics on ℤ*; [Rolla 2020](https://doi.org/10.1214/19-ps339), *Activated Random Walks on ℤ^d*


### Tracked-Particle Walk Law, Conditional Fractional Mass, and Escape-Mass Bounds for ARW

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.TrackedWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/TrackedWalk.lean) · 35 public theorems · 7 definitions · 1,220 lines

Probability-theoretic bridge connecting synchronous ARW toppling and the finite-horizon tracked- particle involution (`TrackedInvolution`) to simple symmetric random walks (`LatticeWalk.Basic`) and Pólya recurrence (`PolyaDimension`):

1. **Uniform `[0, 1]` selection law `uniformSeqMeasure`**: builds on `ProbabilityTheory.uniformUnitMeasure` (`KmtEmpiricalBridge`), establishes measurability of the tracked-particle dynamics, and proves the exact conditional identity `fracMass d η₀ (stackOfDir dir sleep) t 0 y = (η₀ 0 : ℝ) * ℙ(trackedPos ... t = y)` together with its escape-mass corollary outside `latticeBox d R`.
2. **Direction-stack law and uniform law of `paddedDir`**: defines `dirStepMeasure`, `dirStackMeasure`, and `dummyDirMeasure`, identifies `(dirStackMeasure d).prod (sleepStackMeasure (Fin d → ℤ) lam)` under `stackOfDir` with `arwStackMeasure (latticeNeighbors d) lam`, and derives the exact i.i.d. uniform law of `paddedDir` on `Fin n → Fin d × Bool`.
3. **Origin-visit comparison, Pólya recurrence (`1 ≤ d ≤ 2`), and escape-mass bound**: proves `trackedPos t = dirWalk (paddedDir T p) (trackedMoveCount t)`, the origin-visit lower bound on `syncMoveOdom`, the Pólya vanishing of `(dummyDirMeasure d).real {w | dirWalkZeroVisits d w R ≤ L}` for `1 ≤ d ≤ 2`, and the main expectation inequality `integral_sum_fracMass_outside_le`.

**Main declarations**

- In `namespace ProbabilityTheory`:
- `uniformUnitMeasure_Iio`, `uniformUnitMeasure_real_Iio`, `uniformUnitMeasure_real_Ici`, `uniformSeqMeasure`, `uniformSeqMeasure_def`, `measurable_trackedPos_U`, `measurable_trackedMoved_U`, `measurable_trackedMoveCount_U`, `measurable_paddedDir_U`, `fracMass_zero_eq_mul_measureReal_trackedPos`, `sum_fracMass_outside_eq_mul_measureReal`.
- `dirStepMeasure`, `dirStackMeasure`, `dummyDirMeasure`, `dirStepMeasure_def`, `dirStackMeasure_def`, `dummyDirMeasure_def`, `measurable_stackOfDir`, `map_stackOfDir_eq_arwStackMeasure`, `map_paddedDir_eq_pi`, `measure_paddedDir_preimage_eq_dummyDirMeasure`.
- `dirWalk`, `dirWalk_zero`, `dirWalk_succ`, `dirWalk_eq_sum`, `siteInfNorm_dirWalk_le`, `dirWalkZeroVisits`, `dirWalkZeroVisits_def`, `trackedPos_eq_dirWalk_trackedMoveCount`, `dirWalkZeroVisits_trackedMoveCount_le_syncMoveOdom`, `dirWalkZeroVisits_le_syncMoveOdom_of_escape`, `hasLaw_dirWalk_markovChainLaw`, `ae_forall_exists_lt_dirWalkZeroVisits`, `tendsto_measureReal_dirWalkZeroVisits_le`, `measurable_syncMoveOdom`, `measurable_fracMass`, `integral_sum_fracMass_outside_le`.

**Literature-linked results**

- *theorem, exact match* — Exact conditional representation of fractional ARW mass and escape mass via tracked-particle random walk probabilities. (3 declarations; Rolla & Sidoravicius 2011)

**Sources**: [Rolla & Sidoravicius 2011](https://doi.org/10.1007/s00222-011-0344-5), *Absorbing-state phase transition for driven-dissipative stochastic dynamics on ℤ*; [Cabezas, Rolla & Sidoravicius 2014](https://doi.org/10.1007/s10955-013-0909-3), *Non-equilibrium Phase Transitions: Activated Random Walks at Criticality*; [Rolla 2020](https://doi.org/10.1214/19-ps339), *Activated Random Walks on ℤ^d*


### Initial-Configuration Truncation for Finite-Volume ARW

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.Truncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/Truncation.lean) · 5 public theorems · 4 definitions · 620 lines

This module proves the greedy block-prefix truncation theorem for finite-volume activated random walk (ARW), allowing arbitrary-set and upper-tail bounds for `totalSleepingCount` under arbitrary initial configurations `η₀ : V → ℕ` (with no total mass bound) to be deduced from configurations with at most one particle per site (hence total mass `≤ Λ.card`).

**Main declarations**

- **Arbitrary initial-configuration truncation**: `measure_totalSleepingCount_mem_le_of_unit_bound`, `measure_totalSleepingCount_ge_le_of_card_bound`, `measureReal_totalSleepingCount_mem_le_of_card_bound`, `measureReal_totalSleepingCount_ge_le_of_card_bound`.
- **Non-vacuity witness**: `exists_nontrivial_arw_truncation_witness` on `latticeBox 2 0` at `lam = 1`, `η₀ ≡ 5`, `B = 1 / 2`.

**Literature-linked results**

- *theorem, exact match* — Upper-tail stochastic domination of total sleeping counts under arbitrary initial particle configurations via unit-capacity truncation. (3 declarations; Rolla & Sidoravicius 2011)

**Sources**: [Rolla & Sidoravicius 2011](https://doi.org/10.1007/s00222-011-0344-5), *Absorbing-state phase transition for driven-dissipative stochastic dynamics on ℤ*; [Dickman, Rolla & Sidoravicius 2010](https://doi.org/10.1007/s10955-009-9918-7), *Activated Random Walkers: Facts, Conjectures and Challenges*


### Driven Wired Activated Random Walk on Lattice Cubes and Wired Threshold Density

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.WiredChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/WiredChain.lean) · 32 public theorems · 8 definitions · 541 lines

Flags: 2 formalization caveats · states conjecture(s)

This module specializes the uniformly driven wired activated random walk (ARW) Markov chain to the positive integer lattice cube `[1, L]^d ⊆ ℤ^d` under standard Lean axioms, proving escape-path existence, particle-count conservation bounds, expected sleeping-count bounds, properties of the wired threshold density, and the canonical statement of the ARW hockey-stick conjecture.

**Main declarations**

- **Positive lattice cube and uniformly driven chain law**: `posLatticeBox`, `card_posLatticeBox`, `hasEscapePaths_posLatticeBox`, `wiredUniformChainVec`, `isProbDist_wiredUniformChainVec`, `wiredUniformChainLaw`, `isProbabilityMeasure_wiredUniformChainLaw`.
- **Particle conservation, wired threshold density, and hockey-stick conjecture**: `wiredConfigCount`, `wiredUniformChainVec_eq_zero_of_lt_count`, `wiredUniformChainLaw_count_le`, `wiredExpectedSleepingCount`, `wiredExpectedSleepingCount_le_volume`, `wiredExpectedSleepingCount_le_steps`, `wiredDensityRatio`, `wiredThresholdDensity`, `wiredThresholdDensity_nonneg`, `wiredThresholdDensity_le_one`, `wiredThresholdDensity_eq_zero_of_nonpos`, `ARWHockeyStickConjecture`, `exists_nontrivial_wiredChain_witness`.

**Literature-linked results**

- *theorem, exact match* — Escape paths on positive lattice cubes, probability measure verification, and volume bound for expected wired sleeping counts. (3 declarations; Rolla & Tournier 2018)
- *conjecture, exact match* — Levine-Silvestri ARW hockey-stick conjecture asserting convergence in probability of the driven wired sleeping density on [1, L]^d to min(t, critical density). (1 declaration; Levine & Silvestri 2024)

**Sources**: [Rolla & Tournier 2018](https://doi.org/10.1214/17-aihp827), *Non-fixation for biased Activated Random Walks*; [Levine & Silvestri 2024](https://doi.org/10.1214/24-ps25), *Universality conjectures for activated random walk*; [Stauffer & Taggi 2018](https://doi.org/10.1214/17-aop1224), *Critical density of activated random walks on transitive graphs*


### Wired Non-Fixation and Threshold Comparison for Activated Random Walk on `ℤ^d`

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.WiredNonFixation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/WiredNonFixation.lean) · 30 public theorems · 0 definitions · 390 lines

Flags: 5 results depend on megatheorems

This module formalizes the Rolla–Tournier wired non-fixation comparison between the infinite-volume critical density `arwCriticalDensity d lam` and the uniformly driven wired-chain threshold density `wiredThresholdDensity d lam` on `[1, L]^d ⊆ ℤ^d` (`d ≥ 1`, `[NeZero d]`, `lam > 0`), together with subcritical wired mass-retention corollaries, supercritical infinite-volume sustained-activity corollaries, and unconditional expectation, order-theoretic, base-case, and hypothesis-sharpness theorems proved under standard Lean axioms.

**Main declarations**

- **Rolla–Tournier wired non-fixation theorem (`d ≥ 1`, `lam > 0`, standard Lean axioms)**:
- `rolla_tournier_criticalDensity_le_wiredThresholdDensity`: `arwCriticalDensity d lam ≤ wiredThresholdDensity d lam` for every dimension `d ≥ 1` and positive sleep rate `lam > 0`.
- **Unmarked expectation, threshold-order, retention & sharpness theorems (standard Lean axioms)**:
- `integrable_wiredUniformChainLaw`, `integral_wiredUniformChainLaw`, `integral_wiredConfigCount_wiredUniformChainLaw`, `integral_density_wiredUniformChainLaw`: Bochner expectation identities relating `wiredUniformChainLaw` to `wiredExpectedSleepingCount` and `wiredDensityRatio`.
- `wiredDensityRatio_eq_zero_of_nonpos`, `limsup_wiredDensityRatio_eq_zero_of_nonpos`, `limsup_wiredDensityRatio_le_self`, `limsup_wiredDensityRatio_le_one`, `limsup_wiredDensityRatio_le_min`, `limsup_wiredDensityRatio_lt_self_of_gt_one`, `isGLB_wiredThresholdDensity`, `wiredThresholdDensity_le_of_limsup_lt`, `wiredThresholdDensity_le_of_forall_gt_limsup_lt`, `wiredThresholdDensity_le_of_forall_gt_limsup_le`: unconditional asymptotic bounds, sharpness of the `[0, 1]` density range (`limsup < t` for every `t > 1`), and greatest-lower-bound criteria.
- `limsup_wiredDensityRatio_ge_of_lt_wiredThresholdDensity`, `limsup_wiredDensityRatio_eq_of_lt_wiredThresholdDensity`, `frequently_lt_wiredDensityRatio_of_lt_wiredThresholdDensity`: full asymptotic particle retention (`limsup = t`) for `0 ≤ t < wiredThresholdDensity d lam`.
- `arwCriticalDensity_eq_wiredThresholdDensity_of_nonpos` and `not_wiredThresholdDensity_pos_of_nonpos`: unconditional equality at `lam ≤ 0` (`1 ≤ d ≤ 2`) and sharpness of `0 < lam` in strict positivity of `wiredThresholdDensity`.
- `arwCriticalDensity_le_of_limsup_wiredDensityRatio_lt`, `arwCriticalDensity_le_wiredThresholdDensity_of_dim_le_two`, `wiredThresholdDensity_eq_arwCriticalDensity_of_limsup_lt`, `wiredThresholdDensity_eq_arwCriticalDensity_of_limsup_le`, `limsup_wiredDensityRatio_eq_of_lt_criticalDensity`: critical-density upper bounds, equality criteria, and subcritical wired retention (`limsup = t` for `0 ≤ t < arwCriticalDensity d lam`).
- **`@[megatheorem_corollary]` positivity & sustained-activity corollaries (`d ≥ 1`)**:
- `wiredThresholdDensity_pos`, `wiredThresholdDensity_pos_le_one`: strict positivity and `[0, 1]` bounds on `wiredThresholdDensity` via `rolla_sidoravicius_zindy_criticalDensity_bounds`.
- `staysActive_ae_of_wiredThresholdDensity_lt`, `not_fixatesLocally_ae_of_wiredThresholdDensity_lt`, `staysActive_ae_of_limsup_wiredDensityRatio_lt`: supercritical infinite-volume sustained activity from wired boundary loss via `ThresholdSharpness`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized Rolla-Tournier megatheorem: in every dimension d >= 1 and positive sleep rate, the infinite-volume ARW critical density is at most the wired-chain threshold density. (1 declaration; Rolla & Tournier 2018)
- *theorem, exact match* — Positivity and unit upper bound of the wired threshold density together with pointwise critical-density upper bounds from wired particle escape. (3 declarations; Rolla & Tournier 2018; Rolla 2020)

**Sources**: [Rolla & Tournier 2018](https://doi.org/10.1214/17-aihp827), *Non-fixation for biased Activated Random Walks*; [Stauffer & Taggi 2018](https://doi.org/10.1214/17-aop1224), *Critical density of activated random walks on transitive graphs*; [Rolla 2020](https://doi.org/10.1214/19-ps339), *Activated Random Walks on ℤ^d*


### Commutation and Exact Sampling for Driven Wired Activated Random Walk Chains

`PaperLib.Probability.InteractingParticleSystem.ActivatedRandomWalk.WiredSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ActivatedRandomWalk/WiredSampling.lean) · 17 public theorems · 6 definitions · 1,192 lines

Flags: 2 formalization caveats

This module develops the uniformly driven wired activated random walk (ARW) transition matrix, commutation of single-site driving operators, and the exact sampling theorem (both stationarity of the all-one stabilization law and Doeblin uniqueness) on arbitrary finite subsets admitting escape paths under standard Lean axioms.

**Main declarations**

- **Uniform wired transition matrix and exact-sampling law**: `wiredUniformMatrix`, `isStochasticMatrix_wiredUniformMatrix`, `wiredExactSampleLaw`, `isProbabilityMeasure_wiredExactSampleLaw`, `wiredExactSampleVec`, `isProbDist_wiredExactSampleVec`.
- **Commutation, stationarity, and Doeblin uniqueness**: `wiredSingleSiteMatrix_mul_comm`, `isStationaryMeasure_wiredSingleSite`, `isStationaryMeasure_wiredUniform`, `IsReachableIn`, `pow_card_wiredSingleSiteMatrix_pos_empty`, `pow_card_wiredUniformMatrix_pos_empty`, `eq_wiredExactSampleVec_of_isStationary_singleSite`, `eq_wiredExactSampleVec_of_isStationary_uniform`.

**Literature-linked results**

- *theorem, exact match* — Commutation of single-site driving matrices, exact stationarity, and unique invariant distribution theorem for driven wired ARW chains. (3 declarations; Rolla & Tournier 2018; Levine & Silvestri 2024)

**Sources**: [Rolla & Tournier 2018](https://doi.org/10.1214/17-aihp827), *Non-fixation for biased Activated Random Walks*; [Bond & Levine 2016](https://doi.org/10.1137/15m1030984), *Abelian Networks I. Foundations and Examples*; [Levine & Silvestri 2024](https://doi.org/10.1214/24-ps25), *Universality conjectures for activated random walk*


### The Block Shuffle Process on the Symmetric Group and Piras' Spectral Gap Conjecture

`PaperLib.Probability.InteractingParticleSystem.BlockShuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/BlockShuffle.lean) · 29 public theorems · 14 definitions · 432 lines

Flags: 2 formalization caveats · states conjecture(s)

This module defines the continuous-time block shuffle process on the symmetric group $\mathrm{Equiv.Perm}\, V$ of a finite vertex set $V$ with subset weight function $\alpha : \mathrm{Finset}\, V \to \mathbb{R}_{\ge 0}$, its right-action quotient Markov chains on the left-coset space $\mathrm{Equiv.Perm}\, V / H$, and Piras' open block-shuffle spectral gap conjecture.

**Main declarations**

- `ProbabilityTheory.euclideanJumpGenerator`: Markov jump generator $(\mathcal{L}_q f)(x) = \sum_{y \in \Omega} q(x, y)(f(y) - f(x))$ on $\ell^2(\Omega, \mathbb{C})$.
- `ProbabilityTheory.blockShuffleStepWeight`: step weight $C_G(g) = \sum_{g.\mathrm{support} \subseteq A} \alpha(A)$ for $g \ne 1$ and $C_G(1) = 0$.
- `ProbabilityTheory.blockShuffleStepWeight_inv`: inversion symmetry $C_G(g^{-1}) = C_G(g)$.
- `ProbabilityTheory.blockShuffleStepWeight_swap_of_card_gt_two_eq_zero`, `ProbabilityTheory.blockShuffleStepWeight_eq_zero_of_two_lt_support_card`: reduction to transposition weights when $\alpha(A) = 0$ for all $|A| > 2$.
- `ProbabilityTheory.blockShuffleRate`, `ProbabilityTheory.blockShuffleGenerator`, `ProbabilityTheory.blockShuffleSpectralGap`: jump rate kernel, linear generator on $\ell^2(\mathrm{Equiv.Perm}\, V, \mathbb{C})$, and variational spectral gap of the block shuffle process.
- `ProbabilityTheory.PermRightCoset`, `ProbabilityTheory.blockShuffleCosetRate`, `ProbabilityTheory.blockShuffleCosetGenerator`, `ProbabilityTheory.blockShuffleCosetSpectralGap`: right-action quotient process on left cosets $\mathrm{Equiv.Perm}\, V / H$ and its variational spectral gap.
- `ProbabilityTheory.permPointStabilizer`: the point-stabilizer subgroup $\{g \in \mathrm{Equiv.Perm}\, V \mid g(v_0) = v_0\}$.
- `ProbabilityTheory.BlockShuffleSpectralGapConjectureAt`: Piras' open conjecture asserting that for every non-negative block weight $\alpha$, every vertex $v_0 \in V$, and every subgroup $H \le \mathrm{permPointStabilizer}(v_0)$, the quotient spectral gap on $\mathrm{Equiv.Perm}\, V / H$ equals the full block-shuffle spectral gap on $\mathrm{Equiv.Perm}\, V$.

**Literature-linked results**

- *theorem, exact match* — Inversion symmetry and off-diagonal nonnegativity of block-shuffle and coset-quotient jump rate kernels. (3 declarations; Cesi 2015; Caputo, Liggett & Richthammer 2010)
- *conjecture, exact match* — Formal statement of D. Piras's 2010 Conjecture 3 (treated in Cesi) asserting spectral-gap equality between right-action coset block shuffles modulo point-stabilizer subgroups and the full block shuffle process. (1 declaration; Cesi 2015; Caputo, Liggett & Richthammer 2010)

**Sources**: [Cesi 2015](https://doi.org/10.1080/00927872.2014.975349), *A Few Remarks on the Octopus Inequality and Aldous' Spectral Gap Conjecture*; [Caputo, Liggett & Richthammer 2010](https://doi.org/10.1090/s0894-0347-10-00659-4), *Proof of Aldous' spectral gap conjecture*; [Diaconis & Shahshahani 1981](https://doi.org/10.1007/bf00535487), *Generating a random permutation with random transpositions*


### Finite-Interval Bond Folds, Markov Jump Semigroups, and Active-Jump Expectations

`PaperLib.Probability.InteractingParticleSystem.BondSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/BondSemigroup.lean) · 18 public theorems · 11 definitions · 1,446 lines

Flags: 1 formalization caveat

This module connects the graphical bond-word evolution (`ProbabilityTheory.intervalBondWord`) on the canonical Poisson graphical space `(ContactGraphicalSample ℤ, contactGraphicalMeasure ℤ)` to the analytic finite-state Markov jump operator semigroup (`ProbabilityTheory.jumpSemigroup`):

1. **Finite-interval bond folds and rate kernels**: `ProbabilityTheory.finiteBondFold` folds a bond-indexed transition map `step : ℤ → S → S` along `intervalBondWord (a - 1) (b + 1) t ω`, satisfying measurability and almost-sure past-future composition across `truncateSample` and `timeShiftSample`. Its induced rate kernel `ProbabilityTheory.finiteBondRate` satisfies `HasNonnegOffDiag` and generates `(L g)(s) = ∑ x ∈ Finset.Icc a b, (g (step x s) - g s)`.
2. **Semigroup expectation bridge**: `ProbabilityTheory.integral_finiteBondFold_eq_jumpSemigroup` proves that for every finite state space `S`, interval `[a, b]`, `0 ≤ t`, observable `f : S → ℝ`, and initial state `s₀ : S`, `∫ ω, f (finiteBondFold a b step t s₀ ω) ∂(contactGraphicalMeasure ℤ)` equals `jumpSemigroup (finiteBondRate a b step) t f s₀`.
3. **Active-jump counting and time-integrated Campbell formula**: `ProbabilityTheory.countActiveJumpsWord` and `ProbabilityTheory.countActiveJumps` count how many clock rings in `[a, b] ∩ ℤ` during `(0, t]` trigger an active state predicate `activePred : ℤ → S → Prop`, satisfying word-append additivity, integrability, and `ProbabilityTheory.integral_countActiveJumps_eq_setIntegral`: `∫ ω, (countActiveJumps a b step activePred t s₀ ω : ℝ) ∂(contactGraphicalMeasure ℤ) = ∫ u in Set.Icc 0 t, ∑ x ∈ Finset.Icc a b, (contactGraphicalMeasure ℤ).real {ω | activePred x (finiteBondFold a b step u s₀ ω)}`.

**Main declarations**

- `ProbabilityTheory.finiteBondFold`, `ProbabilityTheory.measurable_finiteBondFold`, `ProbabilityTheory.ae_finiteBondFold_add`.
- `ProbabilityTheory.finiteBondRate`, `ProbabilityTheory.hasNonnegOffDiag_finiteBondRate`, `ProbabilityTheory.jumpGenerator_finiteBondRate`.
- `ProbabilityTheory.integral_finiteBondFold_eq_jumpSemigroup`.
- `ProbabilityTheory.countActiveJumpsWord`, `ProbabilityTheory.countActiveJumpsWord_append`, `ProbabilityTheory.countActiveJumps`, `ProbabilityTheory.measurable_countActiveJumps`, `ProbabilityTheory.ae_countActiveJumps_add`, `ProbabilityTheory.integrable_countActiveJumps`, `ProbabilityTheory.integral_countActiveJumps_eq_setIntegral`.

**Literature-linked results**

- *theorem, exact match* — Semigroup expectation identity equating finite-interval Poisson bond-word evolution with the finite-state Markov jump semigroup. (3 declarations; Liggett 1985; Norris 1997)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Liggett 1999](https://doi.org/10.1007/978-3-662-03990-8), *Stochastic Interacting Systems: Contact, Voter and Exclusion Processes*; [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*


### Continuous-Time Colored TASEP, Silent-Bond Graphical Construction, and Dualities

`PaperLib.Probability.InteractingParticleSystem.ColoredTASEP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ColoredTASEP.lean) · 37 public theorems · 11 definitions · 1,471 lines

Flags: 1 formalization caveat

This module constructs the continuous-time multi-species (colored) totally asymmetric simple exclusion process (`ProbabilityTheory.coloredTASEP`) and its rainbow permutation realization (`ProbabilityTheory.rainbowTASEP`) on the infinite integer lattice $\mathbb{Z}$ from the canonical Poisson graphical probability space `(ContactGraphicalSample ℤ, contactGraphicalMeasure ℤ)` under standard Lean axioms:

1. **Silent bonds, stream independence, and the almost-sure good graphical event**: `ProbabilityTheory.IsSilentBond` records that bond $(x, x + 1)$ has no Poisson clock ring in $(0, t]$, occurring with exact probability $e^{-t}$ for $t \ge 0$. Using mutual independence of the bond streams $\omega(\mathrm{inl}\,x)$ (`ProbabilityTheory.iIndepFun_inl_contactGraphicalMeasure`), we prove that `ProbabilityTheory.goodBondSample` holds almost surely: all inter-arrivals are strictly positive and non-explosive, no mark lands at $t$, all mark times across $\mathbb{Z} \times \mathbb{N}$ are pairwise distinct, and infinitely many silent bonds occur to both the left and right of every site.
2. **Time-ordered finite-interval bond words and window restriction**: `ProbabilityTheory.intervalBondWord` extracts the chronological bond word in $(0, t]$ inside an open bond interval $(b_L, b_R)$, satisfies preimage measurability, and restricts compatibly to sub-intervals on `goodBondSample t`.
3. **Continuous-time `coloredTASEP` and `rainbowTASEP`**: localized via silent bonds using `ProbabilityTheory.heckeWordDesc`, well-defined independently of the silent window (`ProbabilityTheory.coloredTASEP_eq_heckeWordDesc`), measurable, bijectivity-preserving, and equivariant under monotone/antitone relabelings and spatial shifts.
4. **Amir–Angel–Valkó color-position symmetry and particle-hole reflection duality**: combining `ProbabilityTheory.measurePreserving_timeRevSample` with word-reversal inversion (`ProbabilityTheory.rainbowPermWord_symm_neg`) yields color-position distributional symmetry (`ProbabilityTheory.identDistrib_rainbowTASEP_colorPosition`), while spatial bond reflection $x \mapsto -x - 1$ yields particle-hole duality (`ProbabilityTheory.identDistrib_rainbowTASEP_particleHole`).

**Main declarations**

- `ProbabilityTheory.IsSilentBond`, `ProbabilityTheory.measurableSet_isSilentBond`, `ProbabilityTheory.contactGraphicalMeasure_real_isSilentBond`, `ProbabilityTheory.iIndepFun_inl_contactGraphicalMeasure`, `ProbabilityTheory.goodBondSample`, `ProbabilityTheory.measurableSet_goodBondSample`, `ProbabilityTheory.ae_mem_goodBondSample`.
- `ProbabilityTheory.intervalBondWord`, `ProbabilityTheory.measurableSet_intervalBondWord_eq`, `ProbabilityTheory.measurable_comp_intervalBondWord`, `ProbabilityTheory.intervalBondWord_filter_Ioo`, `ProbabilityTheory.intervalBondWord_truncateSample`, `ProbabilityTheory.intervalBondWord_add_eq_append`, `ProbabilityTheory.ae_intervalBondWord_add`.
- `ProbabilityTheory.coloredTASEP`, `ProbabilityTheory.coloredTASEP_of_nonpos`, `ProbabilityTheory.coloredTASEP_eq_heckeWordDesc`, `ProbabilityTheory.measurable_coloredTASEP_apply`, `ProbabilityTheory.measurable_coloredTASEP`, `ProbabilityTheory.bijective_coloredTASEP`, `ProbabilityTheory.comp_coloredTASEP_of_strictMono`, `ProbabilityTheory.comp_coloredTASEP_of_strictAnti`, `ProbabilityTheory.coloredTASEP_comap_add`.
- `ProbabilityTheory.rainbowTASEP`, `ProbabilityTheory.isSilentBond_timeRevSample_iff`, `ProbabilityTheory.intervalBondWord_timeRevSample`, `ProbabilityTheory.identDistrib_rainbowTASEP_colorPosition`, `ProbabilityTheory.identDistrib_rainbowTASEP_particleHole`, `ProbabilityTheory.identDistrib_rainbowTASEP_symm_particleHole`.

**Literature-linked results**

- *theorem, exact match* — Almost-sure well-definedness of the graphical Harris construction, Amir-Angel-Valkó color-position symmetry, and particle-hole reflection duality. (3 declarations; Amir, Angel & Valkó 2011; Ferrari & Martin 2007)

**Sources**: [Ferrari & Martin 2007](https://doi.org/10.1214/009117906000000944), *Stationary distributions of multi-type totally asymmetric exclusion processes*; [Amir, Angel & Valkó 2011](https://doi.org/10.1214/10-aop561), *The TASEP speed process*; [Liggett 1999](https://doi.org/10.1007/978-3-662-03990-8), *Stochastic Interacting Systems: Contact, Voter and Exclusion Processes*


### Symmetric Exclusion Jump Rates, Occupation Fields, Carré du Champ, and Dirichlet Forms

`PaperLib.Probability.InteractingParticleSystem.ExclusionProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ExclusionProcess.lean) · 76 public theorems · 10 definitions · 1,402 lines

Static, generator, variational, and càdlàg path-functional theory of symmetric exclusion processes on general site spaces `S`.

**Main declarations**

- `ProbabilityTheory.IsSymmetricExclusionRate`: symmetric exclusion jump rate predicate.
- `ProbabilityTheory.exclusionBondCenteredSq`: centered squared bond occupation difference.
- `ProbabilityTheory.exclusionField`: centered linear occupation field on `S → Bool`.
- `ProbabilityTheory.exclusionDriftWeight`: discrete Laplacian drift `∑' y, c x y * (w y - w x)`.
- `ProbabilityTheory.exclusionCarreDuChamp`: exclusion carré du champ operator.
- `ProbabilityTheory.exclusionBondIntegral`, `ProbabilityTheory.exclusionDirichletForm`: single-bond `L²` swap integral and symmetric exclusion Dirichlet form.
- `ProbabilityTheory.clampTimeIcc`, `ProbabilityTheory.exclusionDynkinMartingale`, `ProbabilityTheory.exclusionQuadVar`: interval clamping and càdlàg Dynkin martingale and predictable quadratic-variation path functionals.

**Literature-linked results**

- *theorem, exact match* — Centered bond-variance chaos identity under Bernoulli product measures and row summability of symmetric exclusion rates. (2 declarations; Kipnis & Landim 1999; Kipnis & Varadhan 1986)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Kipnis & Varadhan 1986](https://doi.org/10.1007/bf01210789), *Central limit theorem for additive functionals of reversible Markov processes and applications to simple exclusions*


### Stationary Symmetric Exclusion Realization, Configuration Filtration, and Path Lifts

`PaperLib.Probability.InteractingParticleSystem.ExclusionRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ExclusionRealization.lean) · 31 public theorems · 10 definitions · 1,016 lines

Natural configuration filtration, càdlàg path lifts, stopping-time pullbacks, stationary symmetric exclusion laws, finite-range stopping-time $L^2$ increment estimate, the unconditional Liggett–Kipnis–Landim–Dittrich–Gärtner realization theorem under standard Lean axioms, and zero-rate and negative-rate sharpness witnesses on `SkorokhodIcc T (S → Bool)`.

**Main definitions**

- `ProbabilityTheory.configFiltration`: natural configuration filtration on `SkorokhodIcc T (S → Bool)`.
- `ProbabilityTheory.exclusionFieldPath`, `ProbabilityTheory.exclusionDriftIntegralPath`, `ProbabilityTheory.exclusionDynkinMartingalePath`: càdlàg path lifts.
- `ProbabilityTheory.IsStationaryExclusionLaw`: stationary symmetric exclusion law predicate.
- `ProbabilityTheory.stationaryExclusionLaw`: canonical stationary symmetric exclusion probability law on `SkorokhodIcc T (S → Bool)`.

**Main results**

- `ProbabilityTheory.integral_exclusionDynkinMartingale_sub_sq_le_of_isFiniteStoppingTimeOn`: finite-range stopping-time $L^2$ increment estimate.
- `ProbabilityTheory.liggett_stationary_exclusion_process`: unconditional existence of a stationary symmetric exclusion law under standard Lean axioms.
- `ProbabilityTheory.isStationaryExclusionLaw_zero_rate` and `ProbabilityTheory.not_exists_isStationaryExclusionLaw_of_neg_rate`: zero-rate base case and negative-rate sharpness.

**Literature-linked results**

- *theorem, exact match* — Stopping-time L2 martingale increment estimate and realization theorem for stationary symmetric exclusion processes on countable site sets. (2 declarations; Liggett 1985; Kipnis & Landim 1999; Dittrich & Gärtner 1991)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Dittrich & Gärtner 1991](https://doi.org/10.1002/mana.19911510107), *A Central Limit Theorem for the Weakly Asymmetric Simple Exclusion Process*; [Kipnis & Varadhan 1986](https://doi.org/10.1007/bf01210789), *Central limit theorem for additive functionals of reversible Markov processes and applications to simple exclusions*


### Absorbed Jump Semigroups, Green Occupation Potentials, and Birth--Death Hitting Times

`PaperLib.Probability.InteractingParticleSystem.GreenOccupation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/GreenOccupation.lean) · 66 public theorems · 6 definitions · 898 lines

Flags: 4 formalization caveats

Potential-theoretic and stopping tools for continuous-time Markov jump semigroups on finite state spaces built on `ProbabilityTheory.jumpGenerator` and `ProbabilityTheory.jumpSemigroup`: absorbed jump rate kernels `ProbabilityTheory.absorbedJumpRate`, hitting probability monotonicity and subset comparison, Green occupation integrals `ProbabilityTheory.greenOccupation` and potentials `ProbabilityTheory.greenPotential`, the Dynkin/FTC identity, Foster--Lyapunov and affine Grönwall drift bounds, absorbed-hit occupation splitting, and exact resistance-formula hitting times for finite birth--death chains (`ProbabilityTheory.finBirthDeathRate`, `ProbabilityTheory.finBirthDeathWeight`, `ProbabilityTheory.finBirthDeathHitTime`).

**Main declarations**

- `ProbabilityTheory.absorbedJumpRate`, `ProbabilityTheory.HasNonnegOffDiag.absorbedJumpRate`, `ProbabilityTheory.jumpSemigroup_absorbedJumpRate_of_mem`, `ProbabilityTheory.jumpSemigroup_absorbedJumpRate_indicator_mem_mono`, `ProbabilityTheory.jumpSemigroup_absorbedJumpRate_subset_le`.
- `ProbabilityTheory.greenOccupation`, `ProbabilityTheory.greenPotential`, `ProbabilityTheory.greenOccupation_add_time`, `ProbabilityTheory.greenOccupation_semigroup_comm`, `ProbabilityTheory.jumpSemigroup_sub_eq_greenOccupation_jumpGenerator`, `ProbabilityTheory.greenOccupation_le_of_jumpGenerator_add_nonpos`, `ProbabilityTheory.greenPotential_le_of_jumpGenerator_add_nonpos`, `ProbabilityTheory.jumpSemigroup_le_of_jumpGenerator_le_neg_mul_add`, `ProbabilityTheory.greenOccupation_le_absorbed_add_semigroup`.
- `ProbabilityTheory.finBirthDeathRate`, `ProbabilityTheory.finBirthDeathWeight`, `ProbabilityTheory.finBirthDeathHitTime`, `ProbabilityTheory.jumpGenerator_absorbedJumpRate_finBirthDeathHitTime`, `ProbabilityTheory.greenOccupation_absorbedJumpRate_finBirthDeathRate_le`, `ProbabilityTheory.greenPotential_absorbedJumpRate_finBirthDeathRate_le`.

**Literature-linked results**

- *theorem, exact match* — Finite-horizon Dynkin formula via Green occupation integrals and absorbed hitting probability monotonicity. (2 declarations; Norris 1997; Levin, Peres & Wilmer 2008)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*


### Aldous's Spectral-Gap Condition and the Handjani–Jungreis Theorem

`PaperLib.Probability.InteractingParticleSystem.HandjaniJungreis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/HandjaniJungreis.lean) · 39 public theorems · 5 definitions · 984 lines

Aldous's spectral-gap equality $\gamma^{\mathrm{IP}}(q) = \gamma^{\mathrm{RW}}(q)$ for pair-rate interchange processes and finite simple graphs, exact small-system evaluations, the coset fiber bijection on symmetric groups, the Handjani–Jungreis inductive criterion, pendant-vertex monotonicity, Aldous's property for finite trees and path graphs with the $2/n^2$ path-gap lower bound, and the signed negative-rate counterexample on $\mathrm{Fin}\,3$.

**Main definitions and results**

- `ProbabilityTheory.SatisfiesAldousCondition`, `ProbabilityTheory.satisfiesAldousCondition_iff`, `ProbabilityTheory.satisfiesAldousCondition_iff_le`, `ProbabilityTheory.satisfiesAldousCondition_comap_equiv`.
- `ProbabilityTheory.rwSpectralGap_of_subsingleton`, `ProbabilityTheory.ipSpectralGap_of_subsingleton`, `ProbabilityTheory.satisfiesAldousCondition_of_subsingleton`, `ProbabilityTheory.rwSpectralGap_fin_two`, `ProbabilityTheory.ipSpectralGap_fin_two`, `ProbabilityTheory.satisfiesAldousCondition_fin_two`, `ProbabilityTheory.rwSpectralGap_of_card_eq_two`, `ProbabilityTheory.ipSpectralGap_of_card_eq_two`, `ProbabilityTheory.satisfiesAldousCondition_of_card_eq_two`.
- `ProbabilityTheory.extendPermLast`, `ProbabilityTheory.permFiberEquiv`.
- `ProbabilityTheory.satisfiesAldousCondition_of_increasing_step`, `ProbabilityTheory.satisfiesAldousCondition_forall_of_increasing_rates`, `ProbabilityTheory.satisfiesAldousCondition_of_increasing_rates`.
- `ProbabilityTheory.ipSpectralGap_const_neg_one_fin_three_le`, `ProbabilityTheory.rwSpectralGap_const_neg_one_fin_three`, `ProbabilityTheory.not_satisfiesAldousCondition_const_neg_one_fin_three`, `ProbabilityTheory.exists_not_satisfiesAldousCondition_fin_three`, `ProbabilityTheory.exists_pos_satisfiesAldousCondition_fin_two`.
- `SimpleGraph.IsAldousGraph`, `SimpleGraph.isAldousGraph_iff`, `SimpleGraph.Iso.isAldousGraph_iff`, `SimpleGraph.isAldousGraph_of_subsingleton`, `SimpleGraph.rwSpectralGap_le_comap_castSucc_of_pendant`, `SimpleGraph.isAldousGraph_of_pendant`, `SimpleGraph.IsTree.isAldousGraph`, `SimpleGraph.isAldousGraph_pathGraph`, `SimpleGraph.two_div_sq_le_rwSpectralGap_pathGraph`.

**Literature-linked results**

- *theorem, exact match* — Handjani-Jungreis inductive criterion for increasing pair rates, pendant inheritance, Aldous property for all finite trees and paths, and signed negative-rate counterexample on three vertices. (6 declarations; Handjani & Jungreis 1996)

**Sources**: [Handjani & Jungreis 1996](https://doi.org/10.1007/bf02214260), *Rate of convergence for shuffling cards by transpositions*; [Caputo, Liggett & Richthammer 2010](https://doi.org/10.1090/s0894-0347-10-00659-4), *Proof of Aldous' spectral gap conjecture*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*


### Heat-Kernel Comparison Inequality for Permutation Representations

`PaperLib.Probability.InteractingParticleSystem.HeatKernelComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/HeatKernelComparison.lean) · 19 public theorems · 2 definitions · 357 lines

Graph Laplacian matrix $L_w = -Q_w$, continuous-time heat-kernel transition matrix $H_t = \exp(-t L_w) = \exp(t Q_w)$, and the Hermon–Kozma–Salez (2026) Proposition 3 discrete-squaring and continuous-time heat-kernel comparison inequalities for arbitrary orthogonal representations of the symmetric group, deduced from the Caputo–Liggett–Richthammer octopus inequality.

**Main declarations**

- `ProbabilityTheory.graphLapMatrix`, `ProbabilityTheory.graphLapMatrix_def`, `ProbabilityTheory.graphLapMatrix_of_ne`, `ProbabilityTheory.graphLapMatrix_diag`, `ProbabilityTheory.sum_graphLapMatrix_row`, `ProbabilityTheory.graphLapMatrix_isSymm`, `ProbabilityTheory.graphLapMatrix_mulVec`.
- `ProbabilityTheory.heatKernelMatrix`, `ProbabilityTheory.heatKernelMatrix_def`, `ProbabilityTheory.heatKernelMatrix_zero`, `ProbabilityTheory.heatKernelMatrix_add`, `ProbabilityTheory.heatKernelMatrix_pow_div`, `ProbabilityTheory.heatKernelMatrix_isSymm`, `ProbabilityTheory.heatKernelMatrix_mulVec`, `ProbabilityTheory.heatKernelMatrix_apply_eq_jumpSemigroup`, `ProbabilityTheory.heatKernelMatrix_nonneg`, `ProbabilityTheory.sum_heatKernelMatrix_row`, `ProbabilityTheory.tendsto_two_pow_mul_heatKernelMatrix_div`.
- `ProbabilityTheory.stochasticMatrix_sq_representationLaplacian_le`, `ProbabilityTheory.stochasticMatrix_pow_two_pow_representationLaplacian_le`, `ProbabilityTheory.heatKernel_representationLaplacian_le`.

**Literature-linked results**

- *theorem, exact match* — Heat-kernel semigroup identity and representation-Laplacian comparison bounds deduced from the octopus inequality. (3 declarations; Caputo, Liggett & Richthammer 2010; Diaconis & Saloff-Coste 1993)

**Sources**: [Caputo, Liggett & Richthammer 2010](https://doi.org/10.1090/s0894-0347-10-00659-4), *Proof of Aldous' spectral gap conjecture*; [Diaconis & Saloff-Coste 1993](https://doi.org/10.1214/aoap/1177005359), *Comparison Theorems for Reversible Markov Chains*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*


### Zero-Hecke Adjacent Sorting, Silent-Bond Localization, and Word-Reversal Inversion

`PaperLib.Probability.InteractingParticleSystem.HeckeSorting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/HeckeSorting.lean) · 105 public theorems · 10 definitions · 932 lines

This module develops the deterministic $0$-Hecke adjacent sorting operators underlying colored exclusion processes and multi-species particle couplings on the integer lattice $\mathbb{Z}$ under standard Lean axioms:

1. **Adjacent bond swaps**: `ProbabilityTheory.bondSwap` exchanges the values of a configuration $\eta : \mathbb{Z} \to \alpha$ across an oriented nearest-neighbor bond $(x, x + 1)$, preserving bijectivity and range, commuting with pointwise post-composition and spatial shifts, and commuting across non-overlapping bonds ($|x - y| \ge 2$).
2. **Descending and ascending $0$-Hecke step and word operators**: `ProbabilityTheory.heckeDescStep` (colored exclusion jump sorting $\eta(x + 1) < \eta(x)$) and `ProbabilityTheory.heckeAscStep` (ascending jump sorting $\tau(x) < \tau(x + 1)$), folded along finite bond words $w \in \mathrm{List}\,\mathbb{Z}$ via `ProbabilityTheory.heckeWordDesc` and `ProbabilityTheory.heckeWordAsc`. We establish idempotence, far-commutation, bijectivity and range preservation, strict-monotone and strict-antitone map equivariance (exchanging descending and ascending sorting under negation), and spatial translation equivariance.
3. **Silent-bond half-line and interval localization**: whenever a bond $b$ never fires in $w$, no information crosses the cut between $(-\infty, b]$ and $(b, \infty)$. In particular, if $b_L \notin w$ and $b_R \notin w$, then on $(b_L, b_R] \cap \mathbb{Z}$ the output of `heckeWordDesc w` depends only on initial values inside $(b_L, b_R]$ and coincides with running the filtered subword of bonds strictly inside $(b_L, b_R)$.
4. **$0$-Hecke word-reversal inversion on `Equiv.Perm ℤ` and rainbow configurations**: lifting ascending sorting to `ProbabilityTheory.heckePermWord` via right $0$-Hecke action `ProbabilityTheory.heckePermRight` and commuting it with the private left $0$-Hecke action yields `(heckePermWord w)⁻¹ = heckePermWord w.reverse`. Conjugating by lattice negation gives the rainbow configuration permutation `ProbabilityTheory.rainbowPermWord` and the inversion identity `(rainbowPermWord w).symm (-x) = -(rainbowPermWord w.reverse x)`.

**Main declarations**

- `ProbabilityTheory.bondSwap`, `ProbabilityTheory.bondSwap_bondSwap`, `ProbabilityTheory.bijective_bondSwap`, `ProbabilityTheory.comp_bondSwap`, `ProbabilityTheory.bondSwap_comm_of_abs_sub_ge_two`.
- `ProbabilityTheory.heckeDescStep`, `ProbabilityTheory.heckeAscStep`, `ProbabilityTheory.heckeWordDesc`, `ProbabilityTheory.heckeWordAsc`.
- `ProbabilityTheory.heckeDescStep_idem`, `ProbabilityTheory.heckeAscStep_idem`, `ProbabilityTheory.heckeDescStep_comm_of_abs_sub_ge_two`, `ProbabilityTheory.bijective_heckeWordDesc`, `ProbabilityTheory.range_heckeWordDesc`, `ProbabilityTheory.comp_heckeWordDesc_of_strictAnti`, `ProbabilityTheory.comp_heckeWordDesc_of_strictMono`, `ProbabilityTheory.neg_heckeWordDesc`, `ProbabilityTheory.heckeWordDesc_map_add_apply`.
- `ProbabilityTheory.heckeWordDesc_eq_on_Iic`, `ProbabilityTheory.heckeWordDesc_eq_on_Ioi`, `ProbabilityTheory.heckeWordDesc_eq_on_Ioc`, `ProbabilityTheory.heckeWordDesc_filter_Ioo_of_mem_Ioc`, `ProbabilityTheory.heckeWordAsc_eq_on_Ioc`, `ProbabilityTheory.heckeWordAsc_filter_Ioo_of_mem_Ioc`.
- `ProbabilityTheory.heckePermRight`, `ProbabilityTheory.heckePermWord`, `ProbabilityTheory.coe_heckePermWord`, `ProbabilityTheory.heckePermWord_inv`, `ProbabilityTheory.rainbowConfig`, `ProbabilityTheory.rainbowPermWord`, `ProbabilityTheory.coe_rainbowPermWord`, `ProbabilityTheory.rainbowPermWord_symm_neg`.
- `ProbabilityTheory.heckePermWord_pair_noncomm`, `ProbabilityTheory.heckeWordDesc_silent_interval_example`.

**Literature-linked results**

- *theorem, exact match* — Disjoint bond commutation, idempotence of zero-Hecke sorting steps, and involutivity of adjacent swaps. (3 declarations; Amir, Angel & Valkó 2011)

**Sources**: [Ferrari & Martin 2007](https://doi.org/10.1214/009117906000000944), *Stationary distributions of multi-type totally asymmetric exclusion processes*; [Amir, Angel & Valkó 2011](https://doi.org/10.1214/10-aop561), *The TASEP speed process*; [Liggett 1999](https://doi.org/10.1007/978-3-662-03990-8), *Stochastic Interacting Systems: Contact, Voter and Exclusion Processes*


### Interchange Process, Permutation Laplacians, and Variational Spectral Gaps

`PaperLib.Probability.InteractingParticleSystem.InterchangeProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/InterchangeProcess.lean) · 154 public theorems · 27 definitions · 1,379 lines

Flags: 1 formalization caveat

Unitary permutation representations, symmetrized permutation Laplacians, uniform-reversible Markov generators, variational spectral gaps, pair-rate random walk and interchange generators, and simple-graph Laplacian bridges on finite vertex sets.

**Main declarations**

- `constOne`, `setIndicatorEuclidean`, `realToComplexEuclidean`, `permVertexRep`, `permLeftRegRep`, `permEvalLift`, `spectrum_sum_permVertexRep_subset`.
- `permVertexLap`, `permLeftRegLap`, `permWeightedVertexLap`, `permWeightedLeftRegLap`, `IsMarkovGenerator`, `IsReversibleMarkovGenerator`.
- `markovSpectralGap`, `abs_markovSpectralGap_sub_le`, `exists_unit_eigenvector_markovSpectralGap`, `markovSpectralGap_eq_sInf_real`, `markovSpectralGap_permWeightedLeftRegLap_le`.
- `sym2Swap`, `sym2DiffNormSq`, `rwGenerator`, `ipGenerator`, `rwSpectralGap`, `ipSpectralGap`, `transpositionRate`, `reducedPairRate`, `permWeightedVertexLap_eq_rwGenerator_reducedPairRate`, `ipSpectralGap_le_rwSpectralGap`, `continuous_rwSpectralGap`.
- `SimpleGraph.edgeRate`, `SimpleGraph.rwGenerator`, `SimpleGraph.ipGenerator`, `SimpleGraph.rwSpectralGap`, `SimpleGraph.ipSpectralGap`, `SimpleGraph.re_inner_neg_rwGenerator_eq_sum_sym2`, `SimpleGraph.re_inner_neg_rwGenerator_real_eq_lapMatrix`, `SimpleGraph.rwSpectralGap_eq_algebraicConnectivity`, `SimpleGraph.rwSpectralGap_pos_iff_connected`.

**Literature-linked results**

- *theorem, exact match* — Intertwining of vertex and regular representations, Lipschitz continuity of variational spectral gaps, and spectral-gap minimizer attainment. (3 declarations; Caputo, Liggett & Richthammer 2010)

**Sources**: [Caputo, Liggett & Richthammer 2010](https://doi.org/10.1090/s0894-0347-10-00659-4), *Proof of Aldous' spectral gap conjecture*; [Diaconis & Shahshahani 1981](https://doi.org/10.1007/bf00535487), *Generating a random permutation with random transpositions*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*


### Finite-State Markov Jump Generators, Semigroups, Uniformization, and $L^2(\mu)$ Adjoint Duality

`PaperLib.Probability.InteractingParticleSystem.JumpGenerator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/JumpGenerator.lean) · 142 public theorems · 11 definitions · 1,112 lines

Flags: 1 formalization caveat

Continuous-time Markov jump operators on finite state spaces with and without detailed balance: off-diagonal nonnegativity `ProbabilityTheory.HasNonnegOffDiag`, discrete jump generators `ProbabilityTheory.jumpGenerator`, bounded operators `ProbabilityTheory.jumpGeneratorCLM`, conservative rate matrices `ProbabilityTheory.jumpRateMatrix`, exponential semigroups `ProbabilityTheory.jumpSemigroup`, Poisson uniformization (`ProbabilityTheory.unifClockRate`, `ProbabilityTheory.unifStepCLM`), jump-invariant measures `ProbabilityTheory.IsJumpInvariant`, $L^2(\mu)$-adjoint and symmetrized rates (`ProbabilityTheory.adjointJumpRate`, `ProbabilityTheory.symmJumpRate`), and $\mu$-reversibility `ProbabilityTheory.IsJumpReversible`.

**Main declarations**

- `ProbabilityTheory.HasNonnegOffDiag`, `ProbabilityTheory.jumpGenerator`, `ProbabilityTheory.jumpGeneratorCLM`, `ProbabilityTheory.jumpRateMatrix`.
- `ProbabilityTheory.jumpSemigroup`, `ProbabilityTheory.unifClockRate`, `ProbabilityTheory.unifStepCLM`, `ProbabilityTheory.hasSum_jumpSemigroup_unif`.
- `ProbabilityTheory.IsJumpInvariant`, `ProbabilityTheory.adjointJumpRate`, `ProbabilityTheory.symmJumpRate`, `ProbabilityTheory.integral_mul_jumpSemigroup_eq_adjoint`.
- `ProbabilityTheory.IsJumpReversible`, `ProbabilityTheory.IsJumpReversible.isJumpInvariant`, `ProbabilityTheory.IsJumpReversible.integral_mul_jumpGenerator_comm`, `ProbabilityTheory.IsJumpReversible.integral_mul_jumpSemigroup_comm`, `ProbabilityTheory.IsJumpReversible.measureReal_mul_jumpSemigroup_symmJumpRate`.

**Literature-linked results**

- *theorem, exact match* — Generator vanishing on constant observables and linearity over finite state spaces. (2 declarations; Norris 1997; Ethier & Kurtz 1986)

**Sources**: [Norris 1997](https://doi.org/10.1017/cbo9780511810633), *Markov Chains*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*


### Discrete Divergence Flows on Integer Lattices: Box Kernels and Dyadic Construction

`PaperLib.Probability.InteractingParticleSystem.LatticeFlow.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/LatticeFlow/Basic.lean) · 67 public theorems · 11 definitions · 816 lines

Flags: 1 formalization caveat

Constructive realization under standard Lean axioms of the coordinatewise tensor-product dyadic discrete divergence flow `Ψ_ℓ` (`latticeFlow`) on `ℤ^d` (`Fin d → ℤ`) connecting the Dirac mass `δ₀` to the uniform box kernel `p_ℓ` (`boxUniform`), together with the self-convolved box kernel `q_ℓ = p_ℓ * p_ℓ` (`boxUniformConv`), the Jara–Menezes dimension-dependent `L²` flow gauge `g_d(ℓ)` (`jaraMenezesGauge`), exact divergence identities, compact support inside nonnegative lattice boxes, and dyadic-shell pointwise decay bounds.

**Main declarations**

- In `namespace ProbabilityTheory`:
- **Lattice geometry and box kernels**: `latticeBasis`, `latticeBlock`, `boxUniform`, `boxUniformConv`, `jaraMenezesGauge`, `flowDiv`, with cardinality, translation inclusion `image_add_latticeBlock_subset`, support, nonnegativity, mass-one, and pointwise upper-bound lemmas.
- **Coordinatewise dyadic tensor-product flow**: `boxUniform1D`, `flow1D`, `flow1D_closed_form`, `boxStepFlowDir`, `boxStepFlow`, and `latticeFlow` (`Ψ_ℓ`), satisfying antisymmetry, forward-bond nonnegativity, exact divergence `flowDiv (latticeFlow d ℓ) x = (if x = 0 then 1 else 0) - boxUniform d ℓ x`, support inside `latticeBlock d ℓ`, and dyadic-shell pointwise decay `latticeFlow_le_shell_sum` / `latticeFlow_le_full_sum`.

**Literature-linked results**

- *theorem, exact match* — Unit probability normalization of box and convolved-box kernels and constant unit gauge in dimension three and higher. (3 declarations; Kipnis & Landim 1999)

**Sources**: [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Kipnis & Varadhan 1986](https://doi.org/10.1007/bf01210789), *Central limit theorem for additive functionals of reversible Markov processes and applications to simple exclusions*; [Gonçalves & Jara 2013](https://doi.org/10.1007/s00205-013-0693-x), *Nonlinear Fluctuations of Weakly Asymmetric Interacting Particle Systems*


### Discrete Divergence Flows on Integer Lattices: `L¹`/`L²` Energy Bounds and Smoothed Flows

`PaperLib.Probability.InteractingParticleSystem.LatticeFlow.Energy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/LatticeFlow/Energy.lean) · 23 public theorems · 2 definitions · 859 lines

Sharp dimension-dependent `L¹` and `L²` energy bounds for the Jara–Menezes dyadic discrete divergence flow `Ψ_ℓ` (`latticeFlow`) on `ℤ^d` (`Fin d → ℤ`, `[NeZero d]`), together with the convolved flow `Ψ_ℓ * p_ℓ` (`convolvedLatticeFlow`), the full smoothed flow `Φ_ℓ = Ψ_ℓ + Ψ_ℓ * p_ℓ` (`smoothedLatticeFlow`) connecting `δ₀` to the self-convolved box kernel `q_ℓ = p_ℓ * p_ℓ` (`boxUniformConv`), local finite-set `L¹` bounds, global `L¹` conservation and `L²` Cauchy–Schwarz contraction, and explicit non-vacuity witnesses in dimensions `d = 1, 2, 3`.

**Main declarations**

- In `namespace ProbabilityTheory`:
- **Dyadic flow `L¹` and `L²` bounds**: `sum_boxStepFlow_le`, `exists_latticeFlow_l1_bound` (`≤ C_d * ℓ`), and `exists_latticeFlow_l2_bound` (`≤ C_d * jaraMenezesGauge d ℓ`).
- **Convolved and smoothed flows**: `convolvedLatticeFlow` (`Ψ_ℓ * p_ℓ`) and `smoothedLatticeFlow` (`Φ_ℓ = Ψ_ℓ + Ψ_ℓ * p_ℓ`), satisfying antisymmetry, forward-bond nonnegativity, exact divergence connecting `δ₀` to `boxUniformConv d ℓ`, support inside `latticeBlock d (2 * ℓ - 1)`, local box `L¹` bound `sum_abs_convolvedLatticeFlow_le`, exact `L¹` conservation `sum_abs_convolvedLatticeFlow_eq`, `L²` contraction `sum_sq_convolvedLatticeFlow_le`, global `L¹` bounds `≤ C * ℓ`, and global `L²` bounds `≤ C * jaraMenezesGauge d ℓ`.
- **Non-vacuity witnesses**: `latticeFlow_witness_dim1`, `latticeFlow_witness_dim2`, and `latticeFlow_witness_dim3` in dimensions `d = 1, 2, 3`.

**Literature-linked results**

- *theorem, exact match* — Quantitative L1 and dimension-dependent Jara-Menezes L2 energy bounds for raw and smoothed discrete divergence flows. (4 declarations; Jara & Menezes 2018; Kipnis & Landim 1999)

**Sources**: [Jara & Menezes 2018](https://doi.org/10.48550/arxiv.1810.09526), *Non-equilibrium Fluctuations of Interacting Particle Systems*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Gonçalves & Jara 2013](https://doi.org/10.1007/s00205-013-0693-x), *Nonlinear Fluctuations of Weakly Asymmetric Interacting Particle Systems*


### Interacting Particle Systems on Networks: Generator, Semigroup, and NIMFA Well-Posedness

`PaperLib.Probability.InteractingParticleSystem.NetworkMeanField.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/NetworkMeanField/Basic.lean) · 44 public theorems · 13 definitions · 1,128 lines

This module establishes the finite-state, finite-network interacting particle system (IPS) framework on an arbitrary finite node set `V` and finite local state space `S` driven by:

- single-site spontaneous transition rates `qSelf : S → S → ℝ` (off-diagonal nonnegative), and
- pairwise neighbor-mediated transition rates `qPair : S → S → S → ℝ` (where `qPair s₁ s₂ s₃` is the rate at which a neighbor in state `s₁` induces a node in state `s₂` to jump to `s₃`) modulated by a nonnegative interaction weight matrix `B : Matrix V V ℝ`.

**Main declarations**

- **Diagonal conventions and single-node transition rate operators**:
- `ProbabilityTheory.diagZeroSelfRate`, `ProbabilityTheory.diagZeroPairRate`: off-diagonal rate tables normalized so that `s₂ = s₃` gives `-∑ s' ≠ s₂, ...`, yielding zero row sums.
- `ProbabilityTheory.networkNodeRate`: effective transition matrix at node `i` given ambient configuration `ξ : V → S`, and proof that it is a `Matrix.IsMarkovGenerator`.
- **Global network CTMC generator, exponential semigroup, and observable expectations**:
- `ProbabilityTheory.networkGenerator`, `ProbabilityTheory.isMarkovGenerator_networkGenerator`: the Markov generator on `(V → S)` induced by `(B, qSelf, qPair)`.
- `ProbabilityTheory.networkCTMCLaw`: time-`t` distribution `ν₀ ᵥ* NormedSpace.exp (t • Q)` of a continuous-time Markov chain started from initial distribution `ν₀` (`IsProbDist ν₀`), satisfying `IsProbDist (networkCTMCLaw B qSelf qPair ν₀ t)` for `t ≥ 0`.
- `ProbabilityTheory.siteStateIndicator`, `ProbabilityTheory.marginalExpectation`, `ProbabilityTheory.pairExpectation`: coordinate indicators and exact first/second-moment expectations under `networkCTMCLaw`.
- `ProbabilityTheory.hasDerivAt_marginalExpectation`: exact **non-closed forward Kolmogorov ODE** for single-site marginal probabilities involving pairwise joint expectations.
- **N-Intertwined Mean-Field Approximation (NIMFA) ODE well-posedness and invariants**:
- `ProbabilityTheory.nimfaField`: nonlinear vector field on `(V × S) → ℝ` (and its `EuclideanSpace ℝ (V × S)` lift `ProbabilityTheory.nimfaVecField`).
- `ProbabilityTheory.nimfaField_sum_coord`, `ProbabilityTheory.nimfaField_inward`: mass conservation (`∑ s, F (i, s) = 0`) and boundary inward-pointing nonnegativity on `[0, 1]`.
- `ProbabilityTheory.lipschitzOnWith_nimfaVecField`: explicit Lipschitz bound on `[0, 1]^{V × S}`.
- `ProbabilityTheory.existsUnique_nimfaSol_on_Icc`: global existence, uniqueness, and simplex invariance (`z i s t ∈ [0, 1]`, `∑ s, z i s t = 1`) for the NIMFA ODE system on any compact interval `[0, T]` (`0 ≤ T`) started from valid marginal distributions.
- **Non-vacuity and sharpness witnesses**:
- Explicit 2-node SI infection dynamics (`qPair true false true = 1`, `B = flip`) with nonzero generator, non-trivial NIMFA evolution, and negative witness showing that negative interaction rates fail `Matrix.IsMarkovGenerator`.

**Literature-linked results**

- *theorem, exact match* — Markov generator properties and probability preservation for weighted network interacting particle systems. (3 declarations; Van Mieghem 2011; Liggett 1985)

**Sources**: [Van Mieghem 2011](https://doi.org/10.1007/s00607-011-0155-y), *The N-intertwined SIS epidemic network model*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*


### Product Initial Conditions, Block Variance, and NIMFA Accuracy Bounds for Network IPS

`PaperLib.Probability.InteractingParticleSystem.NetworkMeanField.Bounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/NetworkMeanField/Bounds.lean) · 17 public theorems · 4 definitions · 1,144 lines

This module extends `PaperLib.Probability.InteractingParticleSystem.NetworkMeanField.Covariance` with unconditional quantitative concentration and mean-field approximation theorems for finite-state continuous-time interacting particle systems on weighted networks `(V, B, qSelf, qPair)`:

1. **Product initial distributions and bilinear product covariance inequality**: `ProbabilityTheory.productInitDist` defines independent initial node states with single-site marginals `p₀ : V → S → ℝ`, together with distribution, initial marginal, and initial pair-correlation lemmas, and `ProbabilityTheory.abs_cov_productInitDist_le` proves by induction over coordinates that `|Cov_{ν₀}(F, G)| ≤ ∑ i : V, cF i * cG i` for observables with single-site oscillation bounds `cF` and `cG`.
2. **Time-`t` semigroup covariance and `O(1 / |I|)` block-average variance bound**: combining `abs_cov_productInitDist_le` with Dobrushin influence propagation and Carré du Champ covariance evolution yields `ProbabilityTheory.abs_cov_networkCTMCLaw_productInitDist_le` and the unconditional block variance bound `ProbabilityTheory.networkCTMCLaw_block_var_le` with explicit prefactor `ProbabilityTheory.networkCovConst`.
3. **Unconditional `O(bMax)` single-site NIMFA accuracy and `L²` bias–variance bound**: comparing the exact non-closed forward Kolmogorov ODE against `nimfaField` in the `L^∞` sup norm on `(V × S) → ℝ` via `ODE.norm_sol_sub_le_of_perturbed` yields `ProbabilityTheory.abs_marginalExpectation_sub_nimfa_le` with explicit prefactor `ProbabilityTheory.networkNimfaConst`, and orthogonal bias–variance decomposition yields `ProbabilityTheory.networkCTMCLaw_block_mean_sq_sub_nimfa_le`.
4. **Non-vacuity and sharpness witnesses**: explicit two-node product-distribution witness and zero-rate deterministic boundary witness where variance vanishes identically.

**Main declarations**

- `ProbabilityTheory.productInitDist`, `ProbabilityTheory.isProbDist_productInitDist`, `ProbabilityTheory.marginalExpectation_productInitDist_zero`, `ProbabilityTheory.pairExpectation_productInitDist_zero`: product initial distribution and exact initial moments.
- `ProbabilityTheory.abs_cov_productInitDist_le`: bilinear product-measure covariance bound.
- `ProbabilityTheory.networkCovConst`, `ProbabilityTheory.abs_cov_networkCTMCLaw_productInitDist_le`, `ProbabilityTheory.networkCTMCLaw_block_var_le`: quantitative time-`t` covariance and block variance bounds.
- `ProbabilityTheory.nimfaSupLipConst`, `ProbabilityTheory.networkNimfaConst`, `ProbabilityTheory.abs_marginalExpectation_sub_nimfa_le`, `ProbabilityTheory.networkCTMCLaw_block_mean_sq_sub_nimfa_le`: single-site NIMFA accuracy and orthogonal block `L²` bias–variance decomposition.
- `ProbabilityTheory.isProbDist_productInitDist_finTwo_witness`, `ProbabilityTheory.networkCTMCLaw_zero_rates_variance_zero`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Product covariance inequality, time-evolved block-average variance decay, and quantitative NIMFA marginal error bound. (4 declarations; Van Mieghem 2011; Dobrushin 1970)

**Sources**: [Van Mieghem 2011](https://doi.org/10.1007/s00607-011-0155-y), *The N-intertwined SIS epidemic network model*; [Dobrushin 1970](https://doi.org/10.1137/1115049), *Prescribing a System of Random Variables by Conditional Distributions*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*


### Dobrushin Influence Propagation and Semigroup Covariance Bounds for Network IPS

`PaperLib.Probability.InteractingParticleSystem.NetworkMeanField.Covariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/NetworkMeanField/Covariance.lean) · 8 public theorems · 3 definitions · 1,087 lines

This module establishes quantitative propagation-of-influence and covariance evolution estimates for finite-state continuous-time interacting particle systems on weighted networks `(V, B, qSelf, qPair)`:

1. **Dobrushin basic-coupling influence bound** (`ProbabilityTheory.abs_exp_networkGenerator_mulVec_sub_le`, `ProbabilityTheory.abs_exp_networkGenerator_mulVec_update_sub_le`): via a conservative basic-coupling jump generator on `(V → S) × (V → S)` and Poisson uniformization, if an observable `f : (V → S) → ℝ` has single-coordinate Lipschitz weights `v₀ : V → ℝ`, then at any time `t ≥ 0` the semigroup action `NormedSpace.exp (t • networkGenerator B qSelf qPair) *ᵥ f` has single-coordinate Lipschitz weights bounded by `v₀ ᵥ* NormedSpace.exp (t • (((Fintype.card S : ℝ) * qMax) • B))`.
2. **Carré du Champ semigroup covariance evolution bound** (`ProbabilityTheory.abs_cov_networkCTMCLaw_sub_init_le`): differentiating `r ↦ ν_{t - r}((P_r f)(P_r g))` along `r ∈ [0, t]` expresses the change in covariance between time `0` and time `t` through single-site jump differences of `P_r f` and `P_r g`, yielding an explicit bilinear bound proportional to `gMax * ∑ i, vF i`.
3. **Non-vacuity and sharpness witnesses** (`ProbabilityTheory.exp_networkGenerator_zero_interaction_update_witness`, `ProbabilityTheory.cov_networkCTMCLaw_dirac_zero_rates_eq_zero`): decoupled zero-interaction locality witness and zero-rate covariance vanishing witness.

**Main declarations**

- `ProbabilityTheory.weightedHammingDist`, `ProbabilityTheory.weightedHammingDist_def`, `ProbabilityTheory.weightedHammingDist_apply`: weighted Hamming pseudometric on `V → S`.
- `ProbabilityTheory.abs_exp_networkGenerator_mulVec_sub_le`, `ProbabilityTheory.abs_exp_networkGenerator_mulVec_update_sub_le`: Dobrushin matrix-exponential propagation of coordinate influences for `networkGenerator`.
- `ProbabilityTheory.abs_cov_networkCTMCLaw_sub_init_le`: Carré du Champ covariance evolution bound between initial and time-`t` laws under `networkCTMCLaw`.
- `ProbabilityTheory.exp_networkGenerator_zero_interaction_update_witness`, `ProbabilityTheory.cov_networkCTMCLaw_dirac_zero_rates_eq_zero`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Semigroup coordinate-oscillation Dobrushin comparison bound and carré du champ covariance evolution inequality. (3 declarations; Dobrushin 1970; Liggett 1985)

**Sources**: [Dobrushin 1970](https://doi.org/10.1137/1115049), *Prescribing a System of Random Variables by Conditional Distributions*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Van Mieghem 2011](https://doi.org/10.1007/s00607-011-0155-y), *The N-intertwined SIS epidemic network model*


### Caputo–Liggett–Richthammer Octopus Inequality and Aldous's Spectral-Gap Conjecture

`PaperLib.Probability.InteractingParticleSystem.OctopusInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/OctopusInequality.lean) · 15 public theorems · 6 definitions · 1,481 lines

Proof of the Caputo–Liggett–Richthammer (2010) octopus inequality for arbitrary orthogonal and unitary permutation representations via an inductive sum-of-squares decomposition, the resulting complete resolution of Aldous's spectral-gap conjecture $\gamma^{\mathrm{IP}}(q) = \gamma^{\mathrm{RW}}(q)$ for all nonnegative symmetric pair rates and all finite simple graphs, and the representation-level spectral-gap lower bound.

**Main declarations**

- `ProbabilityTheory.octopusInequality_fin`, `ProbabilityTheory.octopusInequality_fin_div`, `ProbabilityTheory.octopusInequality_sym2`, `ProbabilityTheory.octopusInequality_sum_erase`, `ProbabilityTheory.octopusInequality_complex`, `ProbabilityTheory.octopusInequality_fin_three_eq_witness`.
- `ProbabilityTheory.kronReduceRate`, `ProbabilityTheory.rwSpectralGap_le_kronReduceRate`, `ProbabilityTheory.satisfiesAldousCondition_of_nonneg`, `ProbabilityTheory.ipSpectralGap_eq_rwSpectralGap`, `ProbabilityTheory.rwSpectralGap_mul_norm_sq_le_sum_sym2_rep`, `SimpleGraph.isAldousGraph_all`, `SimpleGraph.ipSpectralGap_eq_rwSpectralGap`.

**Literature-linked results**

- *theorem, exact match* — Caputo-Liggett-Richthammer octopus inequality and full proof that interchange and random-walk spectral gaps coincide for all nonnegative pair rates and finite simple graphs. (6 declarations; Caputo, Liggett & Richthammer 2010)

**Sources**: [Caputo, Liggett & Richthammer 2010](https://doi.org/10.1090/s0894-0347-10-00659-4), *Proof of Aldous' spectral gap conjecture*; [Handjani & Jungreis 1996](https://doi.org/10.1007/bf02214260), *Rate of convergence for shuffling cards by transpositions*; [Levin, Peres & Wilmer 2008](https://doi.org/10.1090/mbk/058), *Markov Chains and Mixing Times*


### $\mathfrak{su}(1,1)$ Symmetry and Gamma / Negative-Binomial Duality

`PaperLib.Probability.InteractingParticleSystem.SU11Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/SU11Symmetry.lean) · 116 public theorems · 37 definitions · 1,420 lines

Reusable $\mathfrak{su}(1,1)$ Lie-algebra symmetry and polynomial duality framework parametrized by a general real shape parameter $\alpha > 0$: Gamma and negative-binomial duality polynomials, exact moments and continuum limits; discrete left and continuous right $\mathfrak{su}(1,1)$ representations with commutators, $r$-fold raising iterates, and intertwining; two-site coproduct operators and subalgebra `discreteSU11CoprodSubalgebra`; $L^2(\mathrm{NegBin}(\alpha, 1-\theta))$ adjoint duality; cheap diagonal self-duality, finite exponential raising, and shell-conservation transfer.

**Main declarations**

- `gammaDualityPoly`, `gammaDualityPoly₂`, `integral_gammaDualityPoly_gammaMeasure`, `negBinDualityPoly`, `negBinDualityPoly₂`, `integral_negBinDualityPoly_negativeBinomialMeasure`, `tendsto_negBinDualityPoly_floor_div_pow`, `tendsto_negBinDualityPoly₂_floor_div_pow`.
- `discreteSU11Raise`, `discreteSU11Lower`, `discreteSU11Diag`, `discreteSU11RaiseLM`, `discreteSU11LowerLM`, `discreteSU11DiagLM`, `discreteSU11Raise_iterate`, `contSU11Raise`, `contSU11Lower`, `contSU11Diag`, `discreteSU11CoprodRaise`, `discreteSU11CoprodLower`, `discreteSU11CoprodDiag`, `discreteSU11CoprodRaiseLM`, `discreteSU11CoprodLowerLM`, `discreteSU11CoprodDiagLM`, `discreteSU11CoprodSubalgebra`, `commute_of_mem_discreteSU11CoprodSubalgebra`, `contSU11CoprodRaise`, `contSU11CoprodLower`, `contSU11CoprodDiag`.
- `tsum_mul_discreteSU11Raise_negativeBinomialWeightReal`, `tsum_mul_discreteSU11CoprodRaise_prod_negativeBinomialWeightReal`, `cheapNegBinDuality`, `cheapNegBinDuality₂`, `sum_discreteSU11CoprodRaise_iterate_cheapNegBinDuality₂`, `selfDual_negBinDualityPoly₂_of_commute_coprodRaise`, `commute_discreteSU11CoprodSubalgebra_of_selfAdjoint_negBin`, `selfDual_negBinDualityPoly₂_of_selfAdjoint_negBin`.

**Literature-linked results**

- *theorem, exact match* — Exact polynomial duality moments under Gamma and negative-binomial laws and continuum scaling limits. (3 declarations; Giardinà, Kurchan, Redig & Vafayi 2009; Giardinà, Redig & Vafayi 2010)

**Sources**: [Giardinà, Kurchan, Redig & Vafayi 2009](https://doi.org/10.1007/s10955-009-9716-2), *Duality and Hidden Symmetries in Interacting Particle Systems*; [Giardinà, Redig & Vafayi 2010](https://doi.org/10.1007/s10955-010-0055-0), *Correlation Inequalities for Interacting Particle Systems with Duality*; [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*


### Exclusion Spin Configurations, Spatial Translations, Cylinder Support, and Bond-Swap Operators

`PaperLib.Probability.InteractingParticleSystem.SpinConfiguration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/SpinConfiguration.lean) · 131 public theorems · 12 definitions · 954 lines

This module develops the measure-theoretic and algebraic foundations of Boolean spin configuration spaces `Λ → Bool` over arbitrary site types `Λ` and additive groups `G` for interacting particle systems:

1. **Spin valuations and occupation/vacancy indicators**: `ProbabilityTheory.spinVal`, `ProbabilityTheory.occInd`, and `ProbabilityTheory.vacInd` on `Bool`, together with their involution under negation, square and absolute-value identities, affine spin-indicator dictionary `(1 ± spinVal b) / 2`, orthogonal partition of unity, and antisymmetric and off-diagonal two-site product identities.
2. **Spatial translations on additive groups**: `ProbabilityTheory.shiftConfig` and the measurable automorphism `ProbabilityTheory.shiftConfigEquiv` on `G → Bool`, group action laws, commutation with `ProbabilityTheory.flipConfig`, and invariance of `ProbabilityTheory.bernoulliHomMeasure`.
3. **Finite-block projections, zero-padded extensions, block patching, and cylinder support**: `ProbabilityTheory.restrictBlock`, `ProbabilityTheory.extendBlockConfig`, `ProbabilityTheory.patchBlockConfig`, and `ProbabilityTheory.HasCylinderSupport`, together with product patching invariance of `ProbabilityTheory.bernoulliHomMeasure`, factorization through `Finset.restrict`, measurability with respect to `MeasureTheory.cylinderEvents`, uniform boundedness and finite-measure integrability, algebraic closure, translation equivariance, and nontrivial positive and negative witnesses.
4. **Coordinate swaps and symmetric bond-swap difference operators**: `ProbabilityTheory.swapCoord`, `ProbabilityTheory.swapCoordEquiv`, and `ProbabilityTheory.bondSwapDiff`, together with involution and commutation identities, invariance of `ProbabilityTheory.bernoulliHomMeasure`, linearity, swap antisymmetry, intertwining with `Finset.restrict` and `ProbabilityTheory.shiftConfig`, and nontrivial vanishing and non-vanishing witnesses.

**Main declarations**

- `ProbabilityTheory.spinVal`, `ProbabilityTheory.occInd`, `ProbabilityTheory.vacInd`: real spin valuation in `{-1, 1}` and occupation/vacancy indicators in `{0, 1}`.
- `ProbabilityTheory.shiftConfig`, `ProbabilityTheory.shiftConfigEquiv`, `ProbabilityTheory.measurePreserving_shiftConfig_bernoulliHomMeasure`: spatial translation action on `G → Bool` and invariance of homogeneous Bernoulli product measures.
- `ProbabilityTheory.restrictBlock`, `ProbabilityTheory.extendBlockConfig`, `ProbabilityTheory.patchBlockConfig`, `ProbabilityTheory.measurePreserving_patchBlockConfig_bernoulliHomMeasure`: finite-block projection, zero-padded extension, and block coordinate patching.
- `ProbabilityTheory.HasCylinderSupport`, `ProbabilityTheory.hasCylinderSupport_iff_exists_comp_restrict`, `ProbabilityTheory.HasCylinderSupport.measurable_cylinderEvents`, `ProbabilityTheory.HasCylinderSupport.exists_abs_le`: finite-block cylinder support predicate, restriction factorization equivalence, cylinder-event measurability, and uniform boundedness.
- `ProbabilityTheory.swapCoord`, `ProbabilityTheory.swapCoordEquiv`, `ProbabilityTheory.measurePreserving_swapCoord_bernoulliHomMeasure`, `ProbabilityTheory.bondSwapDiff`: coordinate transposition on `Λ → Bool`, measure preservation, and symmetric bond-swap difference operator.

**Literature-linked results**

- *theorem, exact match* — Affine dictionary between spin valuations and occupation/vacancy indicators. (2 declarations; Liggett 1985)

**Sources**: [Liggett 1985](https://doi.org/10.1007/978-1-4613-8542-4), *Interacting Particle Systems*; [Liggett 1999](https://doi.org/10.1007/978-3-662-03990-8), *Stochastic Interacting Systems: Contact, Voter and Exclusion Processes*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*


### Finite-State Jump-Process Law Evolution, General Adjoint, and Yau's Relative Entropy Inequality

`PaperLib.Probability.InteractingParticleSystem.YauEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/YauEntropy.lean) · 64 public theorems · 5 definitions · 1,032 lines

Flags: 1 formalization caveat

Finite-state continuous-time Markov jump-process relative entropy calculus underlying Yau's relative entropy method:

1. Time-evolved density `ProbabilityTheory.jumpLawDensity` and law `ProbabilityTheory.jumpLaw`, mass conservation, expectation duality, and the exact Kolmogorov forward ODE.
2. Positive-rate reachability `ProbabilityTheory.IsJumpReachable`, uniformization-based strict positivity for $t > 0$, and closed-interval continuity of relative entropy $t \mapsto D_{\mathrm{KL}}(\mu_t \| \nu_t)$.
3. General non-invariant $L^2(\nu)$-adjoint `ProbabilityTheory.jumpAdjointOp` with exact duality $\int f (L_q g)\,\mathrm{d}\nu = \int (L_\nu^* f) g\,\mathrm{d}\nu$ and zero mean under $\nu$.
4. Yau's relative entropy derivative identity, carré du champ dissipation upper bound, stationary-reference monotonicity, linear-drift Grönwall integration, and two-state `Bool` flip-chain witnesses.

**Main declarations**

- `ProbabilityTheory.jumpLawDensity`, `ProbabilityTheory.jumpLaw`, `ProbabilityTheory.jumpLaw_zero`, `ProbabilityTheory.isProbabilityMeasure_jumpLaw`, `ProbabilityTheory.integral_jumpLaw_eq_integral_jumpSemigroup`, `ProbabilityTheory.hasDerivAt_jumpLawDensity`.
- `ProbabilityTheory.IsJumpReachable`, `ProbabilityTheory.jumpSemigroup_indicator_pos_of_isJumpReachable`, `ProbabilityTheory.jumpLawDensity_pos_of_exists_reachable`, `ProbabilityTheory.jumpLawDensity_pos_of_reachable`, `ProbabilityTheory.continuousOn_toReal_klDiv_jumpLaw`.
- `ProbabilityTheory.jumpAdjointOp`, `ProbabilityTheory.integral_mul_jumpGenerator_eq_integral_jumpAdjointOp_mul`, `ProbabilityTheory.integral_jumpAdjointOp_const_one_eq_zero`.
- `ProbabilityTheory.mul_log_div_le_sub_sq_sqrt`, `ProbabilityTheory.mul_jumpGenerator_log_le`, `ProbabilityTheory.yau_entropy_production_le`, `ProbabilityTheory.hasDerivAt_toReal_klDiv_jumpLaw`, `ProbabilityTheory.hasDerivAt_toReal_klDiv_jumpLaw_le`, `ProbabilityTheory.deriv_toReal_klDiv_jumpLaw_le`, `ProbabilityTheory.toReal_klDiv_jumpLaw_le_of_yau_gronwall`, `ProbabilityTheory.toReal_klDiv_jumpLaw_le_of_yau_bound`.
- `ProbabilityTheory.boolFlipRate`, `ProbabilityTheory.exists_jumpAdjointOp_const_one_ne_zero_bool`, `ProbabilityTheory.yau_entropy_boolFlipRate_witness`.

**Literature-linked results**

- *theorem, exact match* — Yau relative entropy production inequality, stationary entropy decay, and Yau-Grönwall exponential KL-divergence upper bound. (5 declarations; Yau 1991; Kipnis & Landim 1999; Guo, Papanicolaou & Varadhan 1988)

**Sources**: [Yau 1991](https://doi.org/10.1007/bf00400379), *Relative entropy and hydrodynamics of Ginzburg-Landau models*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Guo, Papanicolaou & Varadhan 1988](https://doi.org/10.1007/bf01218476), *Nonlinear diffusion limit for a system with nearest neighbor interactions*


### Zero-Range Process Partition Function, Mean Density, and Inverse Fugacity

`PaperLib.Probability.InteractingParticleSystem.ZeroRangeEquilibrium` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ZeroRangeEquilibrium.lean) · 65 public theorems · 8 definitions · 876 lines

Flags: 1 formalization caveat

This module develops the single-site grand-canonical equilibrium functions for the zero-range process on $\mathbb{Z}^d$ with a site jump-rate function $\lambda : \mathbb{N} \to \mathbb{R}$, proved under standard Lean axioms:

1. Sublinear Lipschitz growth (`JumpRateSublinear`) and uniform spectral-gap drift (`JumpRateSpectralGap`, implying $\lambda(k) \to \infty$).
2. The factorial rate $\lambda(k)! = \prod_{l=1}^k \lambda(l)$, the partition function $Z(\varphi) = \sum_{k=0}^\infty \varphi^k / \lambda(k)!$, its summability with arbitrary polynomial weights, and termwise differentiation.
3. The mean density $R(\varphi) = \varphi Z'(\varphi) / Z(\varphi)$, the density variance $\mathrm{Var}_\varphi(K) = \varphi R'(\varphi)$, strict monotonicity, surjectivity onto $[0, \infty)$, continuity, and the unique inverse fugacity $\varphi(\rho)$.

**Public declarations** (extracted from source; the module docstring lists none)

`JumpRateSublinear`, `jumpRateSublinear_def`, `jumpRateSublinear_iff`, `JumpRateSublinear.zero`, `JumpRateSublinear.pos`, `JumpRateSublinear.exists_lipschitz`, `JumpRateSublinear.nonneg`, `JumpRateSublinear.le_mul`, `JumpRateSpectralGap`, `jumpRateSpectralGap_def`, `jumpRateSpectralGap_iff`, `JumpRateSpectralGap.monotone`, `JumpRateSpectralGap.exists_step_gap`, `JumpRateSpectralGap.exists_pos_step_gap`, `JumpRateSpectralGap.tendsto_atTop`, `factorialRate`, `factorialRate_def`, `factorialRate_apply`, `factorialRate_zero`, `factorialRate_one`, `factorialRate_succ`, `factorialRate_pos`, `partitionTerm`, `partitionTerm_def`, `partitionTerm_apply`, `partitionTerm_zero`, `partitionTerm_succ`, `partitionTerm_zero_of_pos`, `partitionTerm_nonneg`, `partitionTerm_pos`, `mul_lam_partitionTerm_succ`, `partitionFunction`, `partitionFunction_def`, `partitionFunction_apply`, `summable_pow_mul_abs_partitionTerm`, `summable_partitionTerm`, `summable_pow_mul_partitionTerm`, `summable_mul_partitionTerm`, `summable_sq_mul_partitionTerm`, `partitionFunction_zero` …

**Literature-linked results**

- *theorem, exact match* — Divergence of jump rates under spectral-gap drift and everywhere summability of the grand-canonical partition series. (2 declarations; Andjel 1982; Kipnis & Landim 1999)

**Sources**: [Spitzer 1970](https://doi.org/10.1016/0001-8708(70)90034-4), *Interaction of Markov processes*; [Andjel 1982](https://doi.org/10.1214/aop/1176993765), *Invariant Measures for the Zero Range Process*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Evans & Hanney 2005](https://doi.org/10.1088/0305-4470/38/19/r01), *Nonequilibrium statistical mechanics of the zero-range process and related models*


### Regularity and Uniform Ellipticity of Zero-Range Inverse Fugacity

`PaperLib.Probability.InteractingParticleSystem.ZeroRangeFugacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ZeroRangeFugacity.lean) · 4 public theorems · 0 definitions · 817 lines

This module establishes the covariance identity, differentiability, right-derivative at zero, and uniform ellipticity of the inverse fugacity $\varphi(\rho)$ for a zero-range process on $\mathbb{Z}^d$, proved under standard Lean axioms:

1. Covariance identity $\mathbb{E}_\varphi[(K - R(\varphi))(\lambda(K) - \varphi)] = \varphi$.
2. Exact derivative $\varphi'(\rho) = \varphi(\rho) / \mathrm{Var}_{\varphi(\rho)}(K)$ for all $\rho > 0$ and right-derivative $\varphi'_+(0) = \lambda(1)$.
3. Uniform ellipticity of $\varphi$ under `JumpRateSublinear` and `JumpRateSpectralGap`: there exist $0 < a \le A$ such that $a \le \varphi'(\xi) \le A$ for all $\xi > 0$ and $a \xi \le \varphi(\xi) \le A \xi$ for all $\xi \ge 0$.

**Public declarations** (extracted from source; the module docstring lists none)

`covariance_jumpRate_eq`, `hasDerivAt_fugacity`, `hasDerivWithinAt_fugacity_zero`, `exists_uniformElliptic_fugacity`

**Literature-linked results**

- *theorem, exact match* — Grand-canonical covariance identity, exact derivative of inverse fugacity via occupancy variance, and uniform ellipticity bounds. (4 declarations; Kipnis & Landim 1999; Andjel 1982)

**Sources**: [Andjel 1982](https://doi.org/10.1214/aop/1176993765), *Invariant Measures for the Zero Range Process*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Evans & Hanney 2005](https://doi.org/10.1088/0305-4470/38/19/r01), *Nonequilibrium statistical mechanics of the zero-range process and related models*


### Zero-Range Product Equilibrium Measures, Change of Variables, and Witnesses

`PaperLib.Probability.InteractingParticleSystem.ZeroRangeMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ZeroRangeMeasure.lean) · 24 public theorems · 4 definitions · 794 lines

This module constructs the single-site and infinite-product invariant measures of the zero-range process on $\mathbb{Z}^d$ and establishes their moment, change-of-variables, and exponential integrability properties under standard Lean axioms:

1. Single-site and infinite-product invariant measures $\bar{\nu}_\rho$ and $\nu_\rho$ on $(\mathrm{Fin}\, d \to \mathbb{Z}) \to \mathbb{N}$, their single-site marginals, mean density, mean jump rate, and the single-site change-of-variables identity (both Lebesgue and Bochner).
2. Existence of a superlinear convex function $w : \mathbb{R} \to \mathbb{R}$ with exponentially integrable $w(\eta(0))$ under every $\nu_\rho$ ($\rho \ge 0$).
3. Positive and negative witnesses for the jump-rate hypotheses (independent random walks $\lambda(k) = k$ and the bounded indicator rate $\lambda(k) = \mathbf{1}_{k > 0}$).

**Public declarations** (extracted from source; the module docstring lists none)

`singleSiteMass`, `singleSiteMass_def`, `singleSiteMass_apply`, `tsum_singleSiteMass`, `singleSiteEquilibrium`, `singleSiteEquilibrium_def`, `singleSiteEquilibrium_singleton`, `isProbabilityMeasure_singleSiteEquilibrium`, `lintegral_singleSiteEquilibrium`, `integral_singleSiteEquilibrium`, `productEquilibrium`, `productEquilibrium_def`, `isProbabilityMeasure_productEquilibrium`, `productEquilibrium_eval_eq`, `integral_eval_productEquilibrium`, `integral_jumpRate_productEquilibrium`, `lintegral_changeOfVariables_productEquilibrium`, `integral_changeOfVariables_productEquilibrium`, `exists_convex_superlinear_expIntegrable`, `jumpRateSublinear_natCast`, `jumpRateSpectralGap_natCast`, `factorialRate_natCast`, `partitionFunction_natCast`, `meanDensity_natCast`, `fugacity_natCast`, `jumpRateSublinear_indicator`, `not_jumpRateSpectralGap_indicator`

**Literature-linked results**

- *theorem, exact match* — Product invariant probability measure, mean jump-rate identity equal to fugacity, change-of-variables formula, and superlinear convex exponential integrability. (4 declarations; Andjel 1982; Kipnis & Landim 1999)

**Sources**: [Spitzer 1970](https://doi.org/10.1016/0001-8708(70)90034-4), *Interaction of Markov processes*; [Andjel 1982](https://doi.org/10.1214/aop/1176993765), *Invariant Measures for the Zero Range Process*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Evans & Hanney 2005](https://doi.org/10.1088/0305-4470/38/19/r01), *Nonequilibrium statistical mechanics of the zero-range process and related models*


### Zero-Range Process Dynamics, Cylinder Functions, Dirichlet Form, and Empirical Measure

`PaperLib.Probability.InteractingParticleSystem.ZeroRangeProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/InteractingParticleSystem/ZeroRangeProcess.lean) · 51 public theorems · 17 definitions · 699 lines

This module develops the canonical interacting-particle-system infrastructure for the symmetric nearest-neighbor zero-range process on $\mathbb{Z}^d$, under standard Lean axioms:

1. Configuration space $X = (\mathrm{Fin}\, d \to \mathbb{Z}) \to \mathbb{N}$, particle addition $\eta + 1_x$, and nearest-neighbor particle jump $\eta + 1_y - 1_x$.
2. Cylinder observables, linear-growth cylinder observables, equilibrium averages $\widetilde{\Psi}(\rho) = \mathbb{E}_{\nu_\rho}[\Psi]$, spatial translations $\tau_x \eta$, and macroscopic box averages $\bar{\eta}^{N\varepsilon}(x)$.
3. The Markov generator $L F(\eta)$ on cylinder functions (with finite-sum reduction), the bond and total Dirichlet forms $\mathfrak{d}_{x,y}(f)$ and $\mathfrak{d}(f)$, the locally finite empirical measure $\pi^N = N^{-d} \sum_x \eta(x) \delta_{x/N}$, and the martingale-problem characterization of the zero-range process.

**Public declarations** (extracted from source; the module docstring lists none)

`ZrpConfig`, `addParticle`, `addParticle_def`, `addParticle_apply`, `addParticle_apply_self`, `addParticle_apply_ne`, `jumpParticle`, `jumpParticle_def`, `jumpParticle_self`, `jumpParticle_of_zero`, `jumpParticle_apply_ne`, `jumpParticle_apply_src`, `jumpParticle_apply_dst`, `IsCylinderFunction`, `isCylinderFunction_def`, `isCylinderFunction_iff`, `isCylinderFunction_const`, `isCylinderFunction_eval`, `isCylinderFunction_mono`, `IsLinearGrowthCylinder`, `isLinearGrowthCylinder_def`, `isLinearGrowthCylinder_iff`, `isLinearGrowthCylinder_const`, `isLinearGrowthCylinder_eval`, `cylinderEquilibriumAvg`, `cylinderEquilibriumAvg_def`, `cylinderEquilibriumAvg_apply`, `cylinderEquilibriumAvg_const`, `shiftConfig`, `shiftConfig_def`, `shiftConfig_apply`, `shiftConfig_zero`, `shiftObservable`, `shiftObservable_def`, `shiftObservable_apply`, `blockAverage`, `blockAverage_def`, `blockAverage_nonneg`, `zrpGenerator`, `zrpGenerator_def` …

**Literature-linked results**

- *theorem, exact match* — Finite-sum generator evaluation on local cylinder observables and local finiteness of the macroscopic empirical measure. (2 declarations; Kipnis & Landim 1999)

**Sources**: [Spitzer 1970](https://doi.org/10.1016/0001-8708(70)90034-4), *Interaction of Markov processes*; [Andjel 1982](https://doi.org/10.1214/aop/1176993765), *Invariant Measures for the Zero Range Process*; [Kipnis & Landim 1999](https://doi.org/10.1007/978-3-662-03752-2), *Scaling Limits of Interacting Particle Systems*; [Evans & Hanney 2005](https://doi.org/10.1088/0305-4470/38/19/r01), *Nonequilibrium statistical mechanics of the zero-range process and related models*


