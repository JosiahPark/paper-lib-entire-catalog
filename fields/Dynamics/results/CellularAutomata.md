# Cellular Automata

Area `PaperLib.Dynamics.CellularAutomata` of DeepMind's PaperLib: 14 modules, 689 public theorems, 191 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BihamMiddletonLevine/Basic` | 86 | Biham–Middleton–Levine Traffic Cellular Automaton Foundations |
| `BihamMiddletonLevine/CongruenceObstruction` | 8 | Congruence Obstruction to Free Movement in the BML Model |
| `BihamMiddletonLevine/PhaseChain` | 93 | Alternating Two-Phase Biham–Middleton–Levine Chain |
| `BihamMiddletonLevine/Stochastic` | 26 | Relational and Stochastic-Direction-Choice Biham–Middleton–Levine Dynamics |
| `CurtisHedlundLyndon/MooreMyhillGarden` | 15 | Reversibility, Garden-of-Eden Patterns, and the Moore–Myhill Theorem |
| `Cyclic` | 16 | Spatially Periodic One-Dimensional Cellular Automata |
| `DiscreteLaplacian/Basic` | 49 | Discrete Mask Laplacians and Finite Propagation on Lattices |
| `DiscreteLaplacian/Frobenius` | 12 | Prime-Power Frobenius Replication for Discrete Mask Laplacians |
| `DiscreteLaplacian/MixedModuli` | 17 | Mixed-Modulus Discrete Laplacian Dynamics and Modular Projections |
| `GardenOfEdenMooreMyhillZd/AmenableCellularAutomata` | 69 | Amenable Moore–Myhill, Richardson Reversibility, and Linear Cellular Automata |
| `ModularLaplacian/Basic` | 74 | Discrete Graph Laplacians and Modular Laplacian Dynamical Systems |
| `ModularLaplacian/PlanarStencils` | 70 | Planar Square-Lattice Stencils, Binomial Iterates, and Dyadic Spread-of-Seeds |
| `MooreSymmetry` | 40 | Two-Dimensional Moore Cellular Automata, Lattice Equivariance, and Burnside Rule Enumeration |
| `NonUniformCellularAutomaton/Basic` | 114 | Non-Uniform Cellular Automata on `ℤ^d` |

### Biham–Middleton–Levine Traffic Cellular Automaton Foundations

`PaperLib.Dynamics.CellularAutomata.BihamMiddletonLevine.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/BihamMiddletonLevine/Basic.lean) · 86 public theorems · 21 definitions · 979 lines

This module develops the foundational definitions, involution bijections, particle conservation laws, and free-flow propagation lemmas for the deterministic two-dimensional Biham–Middleton–Levine (BML) traffic cellular automaton on the discrete torus $(\mathbb{Z}/N_1\mathbb{Z}) \times (\mathbb{Z}/N_2\mathbb{Z})$:

1. **Cell states and lattice configurations**: `PaperLib.Dynamics.BMLCell` (`empty`, `east`, `south`) with numerical encoding `BMLCell.toNat`, equivalence `BMLCell.equivFinThree : BMLCell ≃ Fin 3`, particle indicator `BMLCell.isParticle`, cardinality `PaperLib.Dynamics.card_bmlCell`, and configuration space `PaperLib.Dynamics.BMLConfig N₁ N₂ := Matrix (ZMod N₁) (ZMod N₂) BMLCell`, where row index `i : ZMod N₁` increases southward and column index `j : ZMod N₂` increases eastward.
2. **Particle counts and configuration sectors**: `PaperLib.Dynamics.eastCount`, `PaperLib.Dynamics.southCount`, `PaperLib.Dynamics.totalCount`, and `PaperLib.Dynamics.configSet N₁ N₂ m₁ m₂`, together with lattice capacity bounds (`totalCount_le`, `eastCount_add_southCount_le`), particle existence lemmas (`exists_east_of_one_le_eastCount`, `exists_south_of_one_le_southCount`), and empty-sector characterizations.
3. **Deterministic update maps**: synchronous horizontal half-step `PaperLib.Dynamics.horizStep`, synchronous vertical half-step `PaperLib.Dynamics.vertStep`, and full deterministic step `PaperLib.Dynamics.detStep X := vertStep (horizStep X)`, with pointwise evaluation and state characterization lemmas.
4. **Involution bijections and conservation laws**: explicit lattice involutions `PaperLib.Dynamics.horizMoveEquiv` and `PaperLib.Dynamics.vertMoveEquiv` and their composite bijection `PaperLib.Dynamics.detMoveEquiv`, proving exact cell-value transport (`horizStep_horizMoveEquiv`, `vertStep_vertMoveEquiv`, `detStep_detMoveEquiv`) and conservation of `eastCount`, `southCount`, `totalCount`, and `configSet` membership across single steps and arbitrary iterates `detStep^[t]`.
5. **Free-step and free-movement dynamics**: `PaperLib.Dynamics.IsFreeHorizStep`, `PaperLib.Dynamics.IsFreeVertStep`, `PaperLib.Dynamics.IsFreeStep`, and `PaperLib.Dynamics.IsFreeMovement`, proving rigid single-step and multi-step ballistic propagation of eastbound and southbound particles (`detStep_iterate_east_of_free`, `detStep_iterate_south_of_free`, `detStep_iterate_east_of_isFreeMovement`, `detStep_iterate_south_of_isFreeMovement`), together with periodic free-flow and jammed fixed-point witnesses on small tori.

**Main declarations**

- `PaperLib.Dynamics.BMLCell`, `PaperLib.Dynamics.BMLCell.toNat`, `PaperLib.Dynamics.BMLCell.equivFinThree`, `PaperLib.Dynamics.BMLCell.isParticle`, `PaperLib.Dynamics.card_bmlCell`, `PaperLib.Dynamics.BMLConfig`
- `PaperLib.Dynamics.eastCount`, `PaperLib.Dynamics.southCount`, `PaperLib.Dynamics.totalCount`, `PaperLib.Dynamics.configSet`, `PaperLib.Dynamics.mem_configSet_iff`, `PaperLib.Dynamics.totalCount_eq_card_filter`, `PaperLib.Dynamics.eastCount_add_southCount_le`, `PaperLib.Dynamics.exists_east_of_one_le_eastCount`, `PaperLib.Dynamics.exists_south_of_one_le_southCount`
- `PaperLib.Dynamics.horizStep`, `PaperLib.Dynamics.vertStep`, `PaperLib.Dynamics.detStep`, `PaperLib.Dynamics.horizStep_apply`, `PaperLib.Dynamics.vertStep_apply`, `PaperLib.Dynamics.detStep_def`, `PaperLib.Dynamics.horizStep_eq_south_iff`, `PaperLib.Dynamics.vertStep_eq_east_iff`
- `PaperLib.Dynamics.horizMoveEquiv`, `PaperLib.Dynamics.vertMoveEquiv`, `PaperLib.Dynamics.detMoveEquiv`, `PaperLib.Dynamics.horizStep_horizMoveEquiv`, `PaperLib.Dynamics.vertStep_vertMoveEquiv`, `PaperLib.Dynamics.detStep_detMoveEquiv`
- `PaperLib.Dynamics.eastCount_horizStep`, `PaperLib.Dynamics.southCount_horizStep`, `PaperLib.Dynamics.eastCount_vertStep`, `PaperLib.Dynamics.southCount_vertStep`, `PaperLib.Dynamics.eastCount_detStep`, `PaperLib.Dynamics.southCount_detStep`, `PaperLib.Dynamics.totalCount_detStep`, `PaperLib.Dynamics.eastCount_detStep_iterate`, `PaperLib.Dynamics.southCount_detStep_iterate`, `PaperLib.Dynamics.detStep_mem_configSet`
- `PaperLib.Dynamics.IsFreeHorizStep`, `PaperLib.Dynamics.IsFreeVertStep`, `PaperLib.Dynamics.IsFreeStep`, `PaperLib.Dynamics.IsFreeMovement`, `PaperLib.Dynamics.horizStep_east_of_isFreeHorizStep`, `PaperLib.Dynamics.vertStep_south_of_isFreeVertStep`, `PaperLib.Dynamics.detStep_east_of_isFreeStep`, `PaperLib.Dynamics.detStep_south_of_isFreeStep`, `PaperLib.Dynamics.detStep_iterate_east_of_free`, `PaperLib.Dynamics.detStep_iterate_south_of_free`
- `PaperLib.Dynamics.exists_freeMovement_in_configSet`, `PaperLib.Dynamics.exists_jammed_fixedPt_in_configSet`

**Literature-linked results**

- *theorem, close match* — Proves particle conservation laws, symmetry involutions, and free-flow propagation lemmas for the deterministic BML model. (86 declarations; Biham, Middleton & Levine 1992; Angel, Holroyd & Martin 2005)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Robert 1986](https://doi.org/10.1007/978-3-642-61607-5), *Discrete Iterations*; [Biham, Middleton & Levine 1992](https://doi.org/10.1103/physreva.46.r6124), *Self-organization and a dynamical transition in traffic-flow models*; [Angel, Holroyd & Martin 2005](https://doi.org/10.1214/ecp.v10-1148), *The Jammed Phase of the Biham-Middleton-Levine Traffic Model*


### Congruence Obstruction to Free Movement in the BML Model

`PaperLib.Dynamics.CellularAutomata.BihamMiddletonLevine.CongruenceObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/BihamMiddletonLevine/CongruenceObstruction.lean) · 8 public theorems · 2 definitions · 287 lines

This module establishes the arithmetic congruence obstruction to asymptotic free movement in the deterministic two-dimensional Biham–Middleton–Levine (BML) traffic cellular automaton on $(\mathbb{Z}/N_1\mathbb{Z}) \times (\mathbb{Z}/N_2\mathbb{Z})$:

1. **Nonnegative Chinese Remainder Theorem**: `PaperLib.Dynamics.exists_nat_modEq_and_modEq_of_gcd_dvd` and `PaperLib.Dynamics.exists_int_ge_modEq_and_modEq_of_gcd_dvd` show that whenever $\gcd(N_1, N_2) \mid a - b$ on positive torus dimensions $N_1, N_2 > 0$, simultaneous congruences $s \equiv a \pmod{N_1}$ and $s \equiv b \pmod{N_2}$ admit nonnegative solutions $s \in \mathbb{N}$ (and solutions above any integer threshold), together with the modular translation identity `PaperLib.Dynamics.zmod_add_natCast_eq_of_modEq`.
2. **Congruence obstruction theorem**: `PaperLib.Dynamics.not_isFreeMovement_of_gcd_lt_three` (and its explicit obstruction-time form `PaperLib.Dynamics.exists_not_isFreeStep_of_gcd_lt_three`) proves that whenever $\gcd(N_1, N_2) < 3$ and a configuration $X$ contains at least one eastbound particle and at least one southbound particle, $X$ cannot enter permanent free movement. Under ballistic propagation from any putative free-movement onset time, the two residue congruences governing horizontal-phase and vertical-phase two-particle collisions differ by $1$, so at least one is divisible by $\gcd(N_1, N_2) \in \{1, 2\}$ and is realized at a finite future step.
3. **Sharpness witnesses**: `PaperLib.Dynamics.exists_isFreeMovement_of_gcd_eq_three` exhibits a free-moving configuration with both particle types on the $3 \times 3$ torus ($\gcd(3, 3) = 3$), while `PaperLib.Dynamics.exists_isFreeMovement_single_type_of_gcd_lt_three` and `PaperLib.Dynamics.exists_isFreeMovement_south_only_of_gcd_lt_three` exhibit periodic free-moving single-species configurations on the $2 \times 2$ torus ($\gcd(2, 2) = 2 < 3$).

**Main declarations**

- `PaperLib.Dynamics.exists_nat_modEq_and_modEq_of_gcd_dvd`
- `PaperLib.Dynamics.exists_int_ge_modEq_and_modEq_of_gcd_dvd`
- `PaperLib.Dynamics.zmod_add_natCast_eq_of_modEq`
- `PaperLib.Dynamics.not_isFreeMovement_of_gcd_lt_three`
- `PaperLib.Dynamics.exists_not_isFreeStep_of_gcd_lt_three`
- `PaperLib.Dynamics.exists_isFreeMovement_of_gcd_eq_three`
- `PaperLib.Dynamics.exists_isFreeMovement_single_type_of_gcd_lt_three`
- `PaperLib.Dynamics.exists_isFreeMovement_south_only_of_gcd_lt_three`

**Literature-linked results**

- *theorem, close match* — Proves nonnegative CRT collision lemmas and the arithmetic congruence obstruction to asymptotic free movement in the BML traffic model. (8 declarations; Biham, Middleton & Levine 1992; Angel, Holroyd & Martin 2005; Austin & Benjamini 2006)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Robert 1986](https://doi.org/10.1007/978-3-642-61607-5), *Discrete Iterations*; [Biham, Middleton & Levine 1992](https://doi.org/10.1103/physreva.46.r6124), *Self-organization and a dynamical transition in traffic-flow models*; [Angel, Holroyd & Martin 2005](https://doi.org/10.1214/ecp.v10-1148), *The Jammed Phase of the Biham-Middleton-Levine Traffic Model*; [Austin & Benjamini 2006](https://doi.org/10.48550/arxiv.math/0607759), *For what number of cars must self organization occur in the Biham-Middleton-Levine traffic model from any possible starting configuration?*


### Alternating Two-Phase Biham–Middleton–Levine Chain

`PaperLib.Dynamics.CellularAutomata.BihamMiddletonLevine.PhaseChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/BihamMiddletonLevine/PhaseChain.lean) · 93 public theorems · 46 definitions · 1,237 lines

Flags: 2 formalization caveats

This module develops the half-step alternating two-phase Biham–Middleton–Levine (BML) deterministic Markov chain on $(\mathbb{Z}/N_1\mathbb{Z}) \times (\mathbb{Z}/N_2\mathbb{Z})$, cell-level particle transport and transition counting along half-step trajectories, the involution and permutation structure on the $2 \times 2$ torus, torus translation and transpose-color symmetries, cycle periods and velocities, and computable `Fin 162` bridges:

1. **Active particle phase and alternating two-phase chain**: `PaperLib.Dynamics.ParticleType` (`type1`, `type2`), `ParticleType.flip`, `ParticleType.toNat`, `ParticleType.equivFinTwo`, `PaperLib.Dynamics.card_particleType`, `PaperLib.Dynamics.BMLPhaseState`, `PaperLib.Dynamics.phaseStep`, `PaperLib.Dynamics.phaseUpdateMap`, `PaperLib.Dynamics.phaseFlipMap`, and `PaperLib.Dynamics.IsRecurrentPhaseState` (`even_of_phaseStep_iterate_eq_self`).
2. **Cell-level transport and transition counting**: `PaperLib.Dynamics.phaseCellMap`, `PaperLib.Dynamics.phaseCellMoved`, `PaperLib.Dynamics.phaseParticlePos`, `PaperLib.Dynamics.phaseParticleMoves`, `PaperLib.Dynamics.phaseMoveEquiv`, `PaperLib.Dynamics.phaseMoveCount`, `PaperLib.Dynamics.trajectoryMoveCount`, `PaperLib.Dynamics.phaseStep_phaseCellMap`, `PaperLib.Dynamics.phaseStep_iterate_phaseParticlePos`, and `PaperLib.Dynamics.sum_phaseParticleMoves_eq_trajectoryMoveCount`.
3. **2 × 2 involution structure, recurrence, and `Fin 162` encoding**: `PaperLib.Dynamics.horizStep_involutive_two`, `PaperLib.Dynamics.vertStep_involutive_two`, `PaperLib.Dynamics.phasePermTwoByTwo`, `PaperLib.Dynamics.isRecurrentPhaseState_twoByTwo`, `PaperLib.Dynamics.bmlPhaseTwoByTwoEquiv : BMLPhaseState 2 2 ≃ Fin 162`, `PaperLib.Dynamics.card_bmlPhaseState_twoByTwo`, `PaperLib.Dynamics.exists_not_injective_horizStep_three`, and `PaperLib.Dynamics.exists_not_injective_vertStep_three`.
4. **Translation equivariance and transpose-color duality**: `PaperLib.Dynamics.shiftHoriz`, `PaperLib.Dynamics.shiftVert`, `PaperLib.Dynamics.BMLCell.dual`, `PaperLib.Dynamics.transposeDual`, and `PaperLib.Dynamics.detStep_transposeDual_detStep_twoByTwo`.
5. **Cycle periods, velocities, and computable `Nat` code bridges**: `PaperLib.Dynamics.cyclePeriod`, `PaperLib.Dynamics.cycleMoveCount`, `PaperLib.Dynamics.cycleVelocity`, `PaperLib.Dynamics.sectorEnsembleVelocity`, `PaperLib.Dynamics.phaseStepCode`, `PaperLib.Dynamics.totalCountCode`, `PaperLib.Dynamics.moveCountCode`, and `PaperLib.Dynamics.phasePermTwoByTwo_pow_24`.

**Public declarations** (extracted from source; the module docstring lists none)

`ParticleType`, `flip`, `flip_type1`, `flip_type2`, `flip_flip`, `flip_ne_self`, `toNat`, `toNat_type1`, `toNat_type2`, `toNat_lt`, `toNat_injective`, `toNat_inj`, `equivFinTwo`, `equivFinTwo_apply`, `equivFinTwo_symm_zero`, `equivFinTwo_symm_one`, `card_particleType`, `BMLPhaseState`, `phaseStep`, `phaseStep_def`, `phaseStep_type1`, `phaseStep_type2`, `phaseStep_snd`, `phaseStep_two_type1`, `phaseStep_two_type2`, `phaseStep_two_mul_type1`, `phaseUpdateMap`, `phaseUpdateMap_def`, `phaseUpdateMap_type1`, `phaseUpdateMap_type2`, `phaseFlipMap`, `phaseFlipMap_def`, `phaseFlipMap_apply`, `phaseFlipMap_involutive`, `phaseStep_eq_phaseFlipMap_comp_phaseUpdateMap`, `IsRecurrentPhaseState`, `isRecurrentPhaseState_def`, `even_of_phaseStep_iterate_eq_self`, `phaseCellMap`, `phaseCellMap_def` …

**Literature-linked results**

- *theorem, close match* — Proves permutation structure on the 2 × 2 torus, torus symmetries, and exact cycle-period and ensemble-velocity characterizations. (93 declarations; Biham, Middleton & Levine 1992; Angel, Holroyd & Martin 2005; Ding, Jiang, Huang & Wang 2011)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Robert 1986](https://doi.org/10.1007/978-3-642-61607-5), *Discrete Iterations*; [Biham, Middleton & Levine 1992](https://doi.org/10.1103/physreva.46.r6124), *Self-organization and a dynamical transition in traffic-flow models*; [Angel, Holroyd & Martin 2005](https://doi.org/10.1214/ecp.v10-1148), *The Jammed Phase of the Biham-Middleton-Levine Traffic Model*; [Ding, Jiang, Huang & Wang 2011](https://doi.org/10.1088/1742-5468/2011/06/p06017), *Effect of randomization in the Biham-Middleton-Levine traffic flow model*


### Relational and Stochastic-Direction-Choice Biham–Middleton–Levine Dynamics

`PaperLib.Dynamics.CellularAutomata.BihamMiddletonLevine.Stochastic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/BihamMiddletonLevine/Stochastic.lean) · 26 public theorems · 7 definitions · 453 lines

This module develops the occupancy-projection relational dynamics for the Biham–Middleton–Levine (BML) traffic cellular automaton with stochastic direction choice on the discrete torus $(\mathbb{Z}/N_1\mathbb{Z}) \times (\mathbb{Z}/N_2\mathbb{Z})$:

1. **Occupancy matrices and particle-count sectors**: `PaperLib.Dynamics.occupancyOf`, `PaperLib.Dynamics.occupancyCount`, and `PaperLib.Dynamics.occupancySet N₁ N₂ m`, together with the lift existence theorem `PaperLib.Dynamics.exists_config_occupancyOf_eq` showing that every occupancy matrix `D` with `occupancyCount D = m₁ + m₂` lifts to a configuration in `configSet N₁ N₂ m₁ m₂`.
2. **Single-step and multi-step relational dynamics**: `PaperLib.Dynamics.stochasticStepRel` and `PaperLib.Dynamics.stochasticStepRelPow`, modeling arbitrary admissible particle-type assignments at each discrete step followed by synchronous BML movement, together with particle-count invariance and deterministic trajectory projection (`stochasticStepRelPow_of_detStep_iterate`).
3. **Free-movement obstruction and sharpness**: `PaperLib.Dynamics.IsStochasticFreeStep`, `PaperLib.Dynamics.IsStochasticFreeMovement`, and the obstruction theorem `PaperLib.Dynamics.not_isStochasticFreeMovement_of_gcd_lt_three` proving that no occupancy matrix with `2 ≤ occupancyCount D` enters stochastic free movement when `Nat.gcd N₁ N₂ < 3`, along with sharpness witnesses for `occupancyCount D ≤ 1` on `2 × 2` and `occupancyCount D = 2` on `3 × 3`.

**Main declarations**

- `PaperLib.Dynamics.occupancyOf`, `PaperLib.Dynamics.occupancyOf_def`, `PaperLib.Dynamics.occupancyOf_apply`
- `PaperLib.Dynamics.occupancyCount`, `PaperLib.Dynamics.occupancyCount_def`, `PaperLib.Dynamics.occupancyCount_occupancyOf`, `PaperLib.Dynamics.occupancyCount_le`
- `PaperLib.Dynamics.occupancySet`, `PaperLib.Dynamics.occupancySet_def`, `PaperLib.Dynamics.mem_occupancySet_iff`, `PaperLib.Dynamics.occupancyOf_mem_occupancySet_iff`, `PaperLib.Dynamics.exists_config_occupancyOf_eq`
- `PaperLib.Dynamics.stochasticStepRel`, `PaperLib.Dynamics.stochasticStepRel_def`, `PaperLib.Dynamics.stochasticStepRel_occupancyOf`, `PaperLib.Dynamics.occupancyCount_eq_of_stochasticStepRel`, `PaperLib.Dynamics.mem_occupancySet_of_stochasticStepRel`
- `PaperLib.Dynamics.stochasticStepRelPow`, `PaperLib.Dynamics.stochasticStepRelPow_zero`, `PaperLib.Dynamics.stochasticStepRelPow_succ`, `PaperLib.Dynamics.stochasticStepRelPow_one`, `PaperLib.Dynamics.stochasticStepRelPow_trans`, `PaperLib.Dynamics.stochasticStepRelPow_of_detStep_iterate`, `PaperLib.Dynamics.occupancyCount_eq_of_stochasticStepRelPow`, `PaperLib.Dynamics.mem_occupancySet_of_stochasticStepRelPow`
- `PaperLib.Dynamics.IsStochasticFreeStep`, `PaperLib.Dynamics.isStochasticFreeStep_def`, `PaperLib.Dynamics.IsStochasticFreeMovement`, `PaperLib.Dynamics.isStochasticFreeMovement_def`
- `PaperLib.Dynamics.not_isStochasticFreeMovement_of_gcd_lt_three`, `PaperLib.Dynamics.exists_isStochasticFreeMovement_of_occupancyCount_le_one`, `PaperLib.Dynamics.exists_isStochasticFreeMovement_of_occupancyCount_eq_one`, `PaperLib.Dynamics.exists_free_stochastic_trajectory_of_gcd_eq_three`

**Literature-linked results**

- *theorem, close match* — Proves occupancy-projection lift existence, sector invariance, and reachability properties of stochastic-direction-choice BML transitions. (26 declarations; Biham, Middleton & Levine 1992; Ding, Jiang, Huang & Wang 2011; Angel, Holroyd & Martin 2005)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Robert 1986](https://doi.org/10.1007/978-3-642-61607-5), *Discrete Iterations*; [Biham, Middleton & Levine 1992](https://doi.org/10.1103/physreva.46.r6124), *Self-organization and a dynamical transition in traffic-flow models*; [Ding, Jiang, Huang & Wang 2011](https://doi.org/10.1088/1742-5468/2011/06/p06017), *Effect of randomization in the Biham-Middleton-Levine traffic flow model*; [Angel, Holroyd & Martin 2005](https://doi.org/10.1214/ecp.v10-1148), *The Jammed Phase of the Biham-Middleton-Levine Traffic Model*


### Reversibility, Garden-of-Eden Patterns, and the Moore–Myhill Theorem

`PaperLib.Dynamics.CellularAutomata.CurtisHedlundLyndon.MooreMyhillGarden` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/CurtisHedlundLyndon/MooreMyhillGarden.lean) · 15 public theorems · 11 definitions · 970 lines

This module builds on the canonical shift action and sliding-block codes in `PaperLib.Dynamics.SymbolicDynamics.SlidingBlock` (`SymbolicDynamics.FullShift.shift`, `SymbolicDynamics.FullShift.slidingBlockCode`, and the Curtis–Hedlund–Lyndon characterization `SymbolicDynamics.FullShift.continuous_and_shift_comm_iff_exists_slidingBlockCode`) together with the lattice geometry and asymptotic/pre-injectivity API in `PaperLib.Dynamics.CellularAutomata.NonUniformCellularAutomaton.Basic` (`PaperLib.Dynamics.AreAsymptotic`, `PaperLib.Dynamics.IsPreInjective`, `PaperLib.Dynamics.hypercube`, `PaperLib.Dynamics.hypercubeSubcube`, `PaperLib.Dynamics.innerHypercube`, `PaperLib.Dynamics.radiusBall`). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.HasGardenOfEden`: a map `(G → A) → (G → A)` is not surjective.
- `PaperLib.Dynamics.HasGardenOfEdenPattern`: existence of a finite pattern `p : U → A` that never occurs in `F x` for any configuration `x : G → A`.

**Main results**

- `PaperLib.SymbolicDynamics.FullShift.shift_neg_cancel`, `PaperLib.SymbolicDynamics.FullShift.bijective_shift`, `PaperLib.SymbolicDynamics.FullShift.shift_comm_symm_of_bijective`: shift inversion and shift equivariance of inverses of bijective shift-commuting maps.
- `PaperLib.SymbolicDynamics.FullShift.isClosed_range_of_slidingBlockCode`, `PaperLib.SymbolicDynamics.FullShift.reversible_slidingBlockCode_inv`, `PaperLib.SymbolicDynamics.FullShift.exists_inv_slidingBlockCode_of_bijective`, `PaperLib.SymbolicDynamics.FullShift.shift_slidingBlockCode_bijective`: closedness of sliding-block ranges, reversibility of bijective sliding-block codes over finite discrete alphabets, and lattice shift automorphisms.
- `PaperLib.Dynamics.hasGardenOfEden_iff`, `PaperLib.Dynamics.hasGardenOfEdenPattern_iff`, `PaperLib.Dynamics.hasGardenOfEden_iff_hasGardenOfEdenPattern`: topological equivalence between non-surjectivity and existence of a finite Garden-of-Eden pattern.
- `PaperLib.Dynamics.exists_folner_counting_lt`: elementary Følner counting inequality for cube tilings.
- `PaperLib.Dynamics.moore_surjective_imp_preInjective`, `PaperLib.Dynamics.myhill_preInjective_imp_surjective`, `PaperLib.Dynamics.mooreMyhill_surjective_iff_preInjective`, `PaperLib.Dynamics.injective_imp_bijective_and_reversible`: Moore's theorem, Myhill's theorem, their Garden-of-Eden equivalence, and surjunctivity with reversibility on `(Fin d → ℤ) → A`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for Garden-of-Eden patterns, pre-injectivity, reversibility, and the Moore–Myhill theorem for sliding-block cellular automata. (7 declarations; Myhill 1963)
- *theorem, close match* — Dynamical theorems and characterizations for Garden-of-Eden patterns, pre-injectivity, reversibility, and the Moore–Myhill theorem for sliding-block cellular automata. (8 declarations; Ceccherini-Silberstein, Machi & Scarabotti 1999)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*; [Myhill 1963](https://doi.org/10.1090/s0002-9939-1963-0155764-9), *The converse of Moore’s Garden-of-Eden theorem*; [Ceccherini-Silberstein, Machi & Scarabotti 1999](https://doi.org/10.5802/aif.1686), *Amenable groups and cellular automata*


### Spatially Periodic One-Dimensional Cellular Automata

`PaperLib.Dynamics.CellularAutomata.Cyclic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/Cyclic.lean) · 16 public theorems · 3 definitions · 291 lines

Flags: 3 formalization caveats

This module defines finite-ring cyclic one-dimensional cellular automata `cyclicCA` on `ZMod N → A`, the periodic extension map `periodicExtend : (ZMod N → A) → (ℤ → A)`, and their dynamical semiconjugacy with `Dynamics.twoSidedCA`.

**Main definitions**

- `PaperLib.Dynamics.CellularAutomata.periodicExtend`: periodic extension of a configuration `c : ZMod N → A` to `ℤ → A` (with evaluation lemma `periodicExtend_apply`).
- `PaperLib.Dynamics.CellularAutomata.cyclicWindow`: centered radius-`m` cyclic window on `ZMod N → A` (with evaluation lemma `cyclicWindow_apply`).
- `PaperLib.Dynamics.CellularAutomata.cyclicCA`: cyclic radius-`m` cellular automaton on `ZMod N → A` (with evaluation lemma `cyclicCA_apply`).

**Main results**

- **Periodic extension and continuity**: `periodicExtend_injective`, `periodicExtend_eq_iff`, `periodicExtend_add_period`, `periodicExtend_const`, `continuous_periodicExtend`, `continuous_cyclicWindow`, and `continuous_cyclicCA_of_continuous`.
- **Semiconjugacy, return times, and recurrence**: `semiconj_periodicExtend_cyclicCA`, `twoSidedCA_iterate_periodicExtend`, `returnTimes_twoSidedCA_periodicExtend`, `twoSidedCA_periodicExtend_returnTimes_mem_syndetic`, `periodicExtend_mem_periodicPts_iff`, and `isTopologicallyRecurrent_cyclicCA_iff`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.Dynamics.CellularAutomata.Cyclic`: Periodic extensions of finite cyclic configurations into bi-infinite shift spaces, finite-torus cellular automata, semiconjugacy with two-sided cellular automata, and recurrence characterizations via bijectivity. (16 declarations; Ceccherini-Silberstein & Coornaert 2010; Hedlund 1969; Kůrka 1997)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*; [Kůrka 1997](https://doi.org/10.1017/s014338579706985x), *Languages, equicontinuity and attractors in cellular automata*


### Discrete Mask Laplacians and Finite Propagation on Lattices

`PaperLib.Dynamics.CellularAutomata.DiscreteLaplacian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/DiscreteLaplacian/Basic.lean) · 49 public theorems · 10 definitions · 537 lines

This module develops lattice translation operators `PaperLib.Dynamics.shiftMap` on `G → R` and `PaperLib.Dynamics.shiftOp` on finitely supported configurations `G →₀ R`, discrete mask Laplacians `PaperLib.Dynamics.laplacianMap` and `PaperLib.Dynamics.laplacianOp`, their identification with global sliding-block codes (`SymbolicDynamics.FullShift.slidingBlockCode`), standard two-dimensional neighborhood masks on `ℤ × ℤ` (`PaperLib.Dynamics.mooreMask`, `PaperLib.Dynamics.vonNeumannMask`, `PaperLib.Dynamics.diagonalMask`), and the finite-propagation (discrete light-cone) support bounds.

**Main definitions**

- `PaperLib.Dynamics.shiftMap`, `PaperLib.Dynamics.shiftOp`: lattice translation operators `(S_a u)(x) = u(x - a)` on `G → R` and `G →₀ R`.
- `PaperLib.Dynamics.laplacianMap`, `PaperLib.Dynamics.laplacianOp`: discrete mask Laplacians `L_M = ∑ a ∈ M, S_a - |M| • I` on `G → R` and `G →₀ R`.
- `PaperLib.Dynamics.laplacianWindow`, `PaperLib.Dynamics.laplacianLocalRule`: finite neighborhood window and local sliding-block rule on `G → R`.
- `PaperLib.Dynamics.mooreMask`, `PaperLib.Dynamics.vonNeumannMask`, `PaperLib.Dynamics.diagonalMask`: the eight-neighbor Moore mask, four-neighbor axial von Neumann mask, and four-neighbor diagonal mask on `ℤ × ℤ`.
- `PaperLib.Dynamics.minkowskiPow`: `n`-fold Minkowski mask sum on `G`.

**Main results**

- `PaperLib.Dynamics.shiftMap_comp`, `PaperLib.Dynamics.shiftOp_comp`, `PaperLib.Dynamics.commute_shiftMap`, `PaperLib.Dynamics.commute_shiftOp`, `PaperLib.Dynamics.support_shiftOp`, `PaperLib.Dynamics.commute_laplacianMap_shiftMap`, `PaperLib.Dynamics.commute_laplacianOp_shiftOp`: algebraic translation and commutation APIs.
- `PaperLib.Dynamics.laplacianMap_eq_slidingBlockCode`, `PaperLib.Dynamics.continuous_laplacianMap`, `PaperLib.Dynamics.continuous_laplacianMap_of_discrete`, `PaperLib.Dynamics.laplacianMap_shift`: sliding-block realization, prodiscrete continuity, and shift equivariance.
- `PaperLib.Dynamics.support_laplacianOp_subset`, `PaperLib.Dynamics.support_laplacianOp_pow_subset`, `PaperLib.Dynamics.support_perturbation_sub_subset`, `PaperLib.Dynamics.support_laplacianOp_pow_rect_subset`: finite propagation speed (discrete light cone) and rectangular support growth bounds.

**Literature-linked results**

- *theorem, close match* — Translation equivariance, Curtis–Hedlund–Lyndon sliding-block continuity in prodiscrete topology, and finite light-cone support propagation in Minkowski mask sums. (37 declarations; Hedlund 1969)
- *theorem, close match* — Cardinalities, origin exclusion, and inclusions among von Neumann, diagonal, and Moore 2D lattice Laplacian masks. (12 declarations; Chung 1996)

**Sources**: [Chung 1996](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*


### Prime-Power Frobenius Replication for Discrete Mask Laplacians

`PaperLib.Dynamics.CellularAutomata.DiscreteLaplacian.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/DiscreteLaplacian/Frobenius.lean) · 12 public theorems · 2 definitions · 473 lines

This module establishes the Frobenius replication identity for discrete mask Laplacians over prime finite fields `ZMod p` (`[Fact p.Prime]`), together with disjoint support decompositions, exact tile extraction and coefficient normalization, existence of separated Frobenius scales on torsion-free abelian groups, and the explicit rectangular threshold on `ℤ × ℤ`.

**Main definitions**

- `PaperLib.Dynamics.activeShifts`, `PaperLib.Dynamics.replicaCoeff`: the active shift vectors (`M` if `p ∣ M.card`, `insert 0 M` otherwise) and their nonzero coefficients in `ZMod p`.

**Main results**

- `PaperLib.Dynamics.replicaCoeff_ne_zero`: nonvanishing of replica coefficients on `activeShifts`.
- `PaperLib.Dynamics.laplacianOp_pow_prime_pow`, `PaperLib.Dynamics.laplacianMap_pow_prime_pow`: the Frobenius identity `L_M ^ (p ^ m) = ∑ a ∈ M, S_{p ^ m • a} - (M.card : ZMod p) • I`.
- `PaperLib.Dynamics.laplacianOp_pow_prime_pow_eq_sum_activeShifts`, `PaperLib.Dynamics.laplacianOp_add_prime_pow`: replica expansion over `activeShifts p M` and shifted Frobenius replication at `t₀ + p ^ m`.
- `PaperLib.Dynamics.support_laplacianOp_pow_prime_pow_of_pairwiseDisjoint`, `PaperLib.Dynamics.laplacianOp_pow_prime_pow_apply_add`, `PaperLib.Dynamics.inv_mul_laplacianOp_pow_prime_pow_apply_add`: disjoint support decomposition and exact seed recovery by coefficient inverse scaling on separated tiles.
- `PaperLib.Dynamics.exists_pairwiseDisjoint_translates`, `PaperLib.Dynamics.pairwiseDisjoint_translates_rect`: existence of separated Frobenius scales on any torsion-free abelian group and the explicit `max w h ≤ p ^ m` bound on `ℤ × ℤ`.

**Literature-linked results**

- *theorem, close match* — Prime-power Frobenius self-replication identity L_M^(p^m) = ∑ S_{p^m a} - |M| I over ZMod p, disjoint support decomposition on torsion-free abelian groups, and exact seed tile recovery. (12 declarations; Martin, Odlyzko & Wolfram 1984)

**Sources**: [Martin, Odlyzko & Wolfram 1984](https://doi.org/10.1007/bf01223745), *Algebraic properties of cellular automata*; [Lidl & Niederreiter 1996](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*


### Mixed-Modulus Discrete Laplacian Dynamics and Modular Projections

`PaperLib.Dynamics.CellularAutomata.DiscreteLaplacian.MixedModuli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/DiscreteLaplacian/MixedModuli.lean) · 17 public theorems · 3 definitions · 341 lines

This module formalizes mixed-modulus integer discrete Laplacian evolutions `F_{M, k}(u)(x) = (L_M u)(x) mod k` on finitely supported configurations `G →₀ ℤ`, trajectories along arbitrary modulus schedules `ks : List ℤ`, discrete light-cone support propagation bounds, the prime-modulus homomorphism bridge `PaperLib.Dynamics.toZModConfig` relating constant-modulus integer trajectories to `ZMod p`-linear `PaperLib.Dynamics.laplacianOp` trajectories, and explicit witnesses of order dependence `F_{M, 2} ∘ F_{M, 3} ≠ F_{M, 3} ∘ F_{M, 2}` on `ℤ × ℤ` for both `PaperLib.Dynamics.mooreMask` and `PaperLib.Dynamics.diagonalMask`.

**Main definitions**

- `PaperLib.Dynamics.modStep`, `PaperLib.Dynamics.modTrajectory`: one-step modular reduction `u ↦ (L_M u) mod k` and multi-step trajectory along a schedule `ks : List ℤ`.
- `PaperLib.Dynamics.toZModConfig`: coefficientwise projection from `G →₀ ℤ` to `G →₀ ZMod p`.

**Main results**

- `PaperLib.Dynamics.support_modStep_subset`, `PaperLib.Dynamics.support_modTrajectory_subset`, `PaperLib.Dynamics.support_modTrajectory_rect_subset`: finite propagation bounds along arbitrary schedules.
- `PaperLib.Dynamics.toZModConfig_modStep`, `PaperLib.Dynamics.toZModConfig_modTrajectory_replicate`, `PaperLib.Dynamics.modTrajectory_replicate_apply_eq_val`: prime-modulus homomorphism bridge to `ZMod p` linear dynamics.
- `PaperLib.Dynamics.modStep_two_three_ne_three_two_moore`, `PaperLib.Dynamics.modStep_two_three_ne_three_two_diagonal`: order-dependence witnesses for `mooreMask` and `diagonalMask`.

**Literature-linked results**

- *theorem, close match* — Homomorphism bridge from constant-prime integer modular trajectories to linear ZMod p Laplacian evolutions, and explicit non-commutativity witnesses F_{M,2} ∘ F_{M,3} ≠ F_{M,3} ∘ F_{M,2} on ℤ². (8 declarations; Martin, Odlyzko & Wolfram 1984)
- *theorem, close match* — Trajectory fold identities and Minkowski/rectangular discrete light-cone support bounds along arbitrary modulus schedules. (9 declarations; Hedlund 1969)

**Sources**: [Martin, Odlyzko & Wolfram 1984](https://doi.org/10.1007/bf01223745), *Algebraic properties of cellular automata*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*


### Amenable Moore–Myhill, Richardson Reversibility, and Linear Cellular Automata

`PaperLib.Dynamics.CellularAutomata.GardenOfEdenMooreMyhillZd.AmenableCellularAutomata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/GardenOfEdenMooreMyhillZd/AmenableCellularAutomata.lean) · 69 public theorems · 12 definitions · 1,394 lines

Develops cellular automata over monoids, amenable groups, and `ℤ^d`, together with group-ring linear cellular automata and Ito–Osato–Nasu surjectivity characterizations. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.MooreMyhillFatouBowen.AreAsymptoticOn`: asymptotic equivalence of configurations `x, y : G → A` differing at finitely many coordinates.
- `PaperLib.Dynamics.MooreMyhillFatouBowen.IsGroupPreInjective`: pre-injectivity on asymptotic pairs over `G`.
- `PaperLib.Dynamics.MooreMyhillFatouBowen.IsGroupCA`, `PaperLib.Dynamics.MooreMyhillFatouBowen.IsZdCA`: cellular automata over monoids and `ℤ^d`.
- `PaperLib.Dynamics.MooreMyhillFatouBowen.evalGroupRingCA`, `PaperLib.Dynamics.MooreMyhillFatouBowen.evalZdPolyCA`: linear cellular automata induced by elements of `MonoidAlgebra R G` and `AddMonoidAlgebra R (Fin d → ℤ)`.

**Main results**

- `PaperLib.Dynamics.MooreMyhillFatouBowen.isGroupCA_iff_continuous_and_mulShift_comm`, `PaperLib.Dynamics.MooreMyhillFatouBowen.isZdCA_iff_continuous_and_shift_comm`: Curtis–Hedlund–Lyndon characterizations over monoids and `ℤ^d`.
- `PaperLib.Dynamics.MooreMyhillFatouBowen.reversibleCA_bijective_inverseIsCellularAut`, `PaperLib.Dynamics.MooreMyhillFatouBowen.reversibleCA_bijective_twoSidedInverse`, `PaperLib.Dynamics.MooreMyhillFatouBowen.reversibleCA_zd_bijective_inverseIsCellularAut`, `PaperLib.Dynamics.MooreMyhillFatouBowen.reversibleCA_zd_bijective_twoSidedInverse`: Richardson's reversibility theorem over monoids and `ℤ^d`.
- `PaperLib.Dynamics.MooreMyhillFatouBowen.mooreMyhill_amenable_surjective_iff_preInjective`, `PaperLib.Dynamics.MooreMyhillFatouBowen.injective_amenableCA_imp_bijective_and_reversible`: Ceccherini-Silberstein–Coornaert Moore–Myhill theorem (with Følner-sequence and Følner-set versions) and surjunctivity on amenable groups.
- `PaperLib.Dynamics.MooreMyhillFatouBowen.existsUnique_monoidAlgebra_of_linear_isGroupCA`, `PaperLib.Dynamics.MooreMyhillFatouBowen.injective_evalGroupRingCA_iff_isUnit`, `PaperLib.Dynamics.MooreMyhillFatouBowen.linearCA_overFinField_surjectiveNilpotent_dich`, `PaperLib.Dynamics.MooreMyhillFatouBowen.surjective_evalZdPolyCA_zmod_primePow_iff`, `PaperLib.Dynamics.MooreMyhillFatouBowen.surjective_evalZdPolyCA_zmod_iff`: group-ring representation, unit-injectivity equivalence, finite-field surjectivity/nilpotency dichotomy, and the Ito–Osato–Nasu characterization over `ZMod m`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for Amenable Moore–Myhill Garden-of-Eden characterizations, reversibility, and group-ring linear cellular automata over amenable groups. (9 declarations; Ceccherini-Silberstein, Machi & Scarabotti 1999)
- *theorem, close match* — Dynamical theorems and characterizations for Amenable Moore–Myhill Garden-of-Eden characterizations, reversibility, and group-ring linear cellular automata over amenable groups. (9 declarations; Myhill 1963)
- *theorem, close match* — Dynamical theorems and characterizations for Amenable Moore–Myhill Garden-of-Eden characterizations, reversibility, and group-ring linear cellular automata over amenable groups. (9 declarations; Sutner 1989)
- *theorem, close match* — Dynamical theorems and characterizations for Amenable Moore–Myhill Garden-of-Eden characterizations, reversibility, and group-ring linear cellular automata over amenable groups. (9 declarations; Manzini & Margara 1999)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*; [Ceccherini-Silberstein, Machi & Scarabotti 1999](https://doi.org/10.5802/aif.1686), *Amenable groups and cellular automata*; [Myhill 1963](https://doi.org/10.1090/s0002-9939-1963-0155764-9), *The converse of Moore’s Garden-of-Eden theorem*; [Sutner 1989](https://doi.org/10.1007/bf03023823), *Linear cellular automata and the garden-of-eden*; [Manzini & Margara 1999](https://doi.org/10.1016/s0304-3975(99)00031-6), *A complete and efficiently computable topological classification of D-dimensional linear cellular automata over Zm*


### Discrete Graph Laplacians and Modular Laplacian Dynamical Systems

`PaperLib.Dynamics.CellularAutomata.ModularLaplacian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/ModularLaplacian/Basic.lean) · 74 public theorems · 10 definitions · 815 lines

Flags: 1 formalization caveat

This module develops discrete graph Laplacian operators on locally finite simple graphs, translation-invariant finite-stencil Laplacian operators on additive commutative groups, and non-autonomous modular Laplacian dynamical systems.

**Main declarations**

- `PaperLib.Dynamics.graphLaplacian`: discrete graph Laplacian on locally finite simple graphs, bridged to `SimpleGraph.lapMatrix` via `PaperLib.Dynamics.graphLaplacian_eq_neg_lapMatrix_mulVec`.
- `PaperLib.Dynamics.stencilLaplacian`, `PaperLib.Dynamics.stencilGraph`, `PaperLib.Dynamics.translateCfg`: translation-invariant offset-stencil Laplacian on additive commutative groups, the associated symmetric stencil graph, translation equivariance, and support propagation.
- `PaperLib.Dynamics.modReduce`, `PaperLib.Dynamics.modLaplacianStep`, `PaperLib.Dynamics.modLaplacianEvol`: nonnegative modular reduction, single-step modular Laplacian operators, and non-autonomous modular Laplacian evolution for arbitrary modulus sequences `mods : ℕ → ℕ`.
- `PaperLib.Dynamics.intCast_modLaplacianEvol_const`, `PaperLib.Dynamics.modLaplacianEvol_const_eq_zmod_val_of_pos`, `PaperLib.Dynamics.modLaplacianEvol_const_eq_zmod_val`: constant-modulus quotient projection to `ZMod m`.
- `PaperLib.Dynamics.modLaplacianStep_eq_zero_iff_of_card_lt`, `PaperLib.Dynamics.intCast_zmod2_modLaplacianStep_eq_of_odd_of_card_lt`, `PaperLib.Dynamics.modLaplacianStep_two_modLaplacianStep_eq_of_odd_of_card_lt`: large-modulus support invariance and odd-modulus `mod 2` rigidity on binary configurations.
- `PaperLib.Dynamics.stencilLaplacian_pow_two_iterate_zmod2`, `PaperLib.Dynamics.stencilLaplacian_pow_two_iterate_zmod2_of_even`: characteristic-`2` Frobenius power-of-`2` scale duplication over `ZMod 2`.
- Non-vacuity and sharpness witnesses on `ℤ` with stencil `{-1, 1}`.

**Sources**: Munkres 2000, *Topology*; [Wolfram 1984](https://doi.org/10.1016/0167-2789(84)90245-8), *Universality and complexity in cellular automata*; [Packard & Wolfram 1985](https://doi.org/10.1007/bf01010423), *Two-dimensional cellular automata*; [Willson 1984](https://doi.org/10.1016/0167-2789(84)90250-1), *Growth rates and fractional dimensions in cellular automata*


### Planar Square-Lattice Stencils, Binomial Iterates, and Dyadic Spread-of-Seeds

`PaperLib.Dynamics.CellularAutomata.ModularLaplacian.PlanarStencils` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/ModularLaplacian/PlanarStencils.lean) · 70 public theorems · 10 definitions · 1,281 lines

Specializes `PaperLib.Dynamics.CellularAutomata.ModularLaplacian.Basic` to $\mathbb{Z}^2$ (`Fin 2 → ℤ`), develops a general $d$-dimensional box occupancy density on closed $\ell_\infty$ balls, and connects constant-modulus-$2$ planar stencil evolutions with `PaperLib.Data.Nat.ChooseParity` and `PaperLib.Combinatorics.Grid.ComponentGap`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.vonNeumannStencil`, `PaperLib.Dynamics.diagNeumannStencil`: four-point symmetric von Neumann and diagonal-Neumann stencils on $\mathbb{Z}^2$.
- `PaperLib.Dynamics.pointSeed`, `PaperLib.Dynamics.boxSeed`: canonical single-point and $\ell_\infty$-box binary seeds on $\mathbb{Z}^2$.
- `PaperLib.Dynamics.boxOccupancyDensity`: occupancy density of a configuration on any closed $\ell_\infty$ ball `intLInfBall c r` in $\mathbb{Z}^d$.
- `PaperLib.Dynamics.diagSierpinskiGrid`: the $2^{k+1} \times 2^{k+1}$ odd-coordinate Sierpiński grid inside `intLInfBall 0 (2 ^ (k + 1) - 1)`.
- `PaperLib.Dynamics.shear45`: the $45^\circ$ lattice shear $(x, y) \mapsto (x + y, x - y)$.
- `PaperLib.Dynamics.dyadicSpreadCenter`, `PaperLib.Dynamics.dyadicSpreadCenters`: dyadic spread-of-seeds translation centers at times $t = 2^r k$.

**Main results**

- `PaperLib.Dynamics.stencilGraph_vonNeumannStencil_eq_intLatticeGraph`, `PaperLib.Dynamics.stencilGraph_diagNeumannStencil_le_intStarGraph`, `PaperLib.Dynamics.support_modLaplacianEvol_subset_intLInfBall`: stencil graph identifications and box-support propagation.
- `PaperLib.Dynamics.boxOccupancyDensity_le_one`, `PaperLib.Dynamics.boxOccupancyDensity_zero`, `PaperLib.Dynamics.boxOccupancyDensity_const_of_ne_zero`, `PaperLib.Dynamics.boxOccupancyDensity_eq_ncard_div_of_support_subset`, `PaperLib.Dynamics.boxOccupancyDensity_translateCfg`: unconditional bounds, evaluation, and translation invariance of `boxOccupancyDensity`.
- `PaperLib.Dynamics.stencilLaplacian_diagNeumann_iterate_of_two_torsion`, `PaperLib.Dynamics.support_modLaplacianEvol_diagNeumann_two_pointSeed`, `PaperLib.Dynamics.support_modLaplacianEvol_diagNeumann_two_pow_sub_one`, `PaperLib.Dynamics.one_fourth_lt_boxOccupancyDensity_diagNeumann_two_pow_sub_one`, `PaperLib.Dynamics.tendsto_boxOccupancyDensity_diagNeumann_two_pow_sub_one`, `PaperLib.Dynamics.boxOccupancyDensity_diagNeumann_lt_two_pow_sub_one`: tensor-product binomial expansion, Sierpiński odd-grid fill, asymptotic $1/4$ box occupancy density, and strict local maximization on $[2^k, 2^{k+1}]$.
- `PaperLib.Dynamics.stencilLaplacian_vonNeumann_comp_shear45`, `PaperLib.Dynamics.stencilLaplacian_vonNeumann_iterate_of_two_torsion`, `PaperLib.Dynamics.ncard_support_modLaplacianEvol_vonNeumann_two_pointSeed`: $45^\circ$-shear intertwining and von Neumann binomial iterates.
- `PaperLib.Dynamics.modLaplacianEvol_diagNeumann_two_pow`, `PaperLib.Dynamics.le_intLInfDist_dyadicSpreadCenters`, `PaperLib.Dynamics.support_modLaplacianEvol_diagNeumann_two_pow_mul_eq_translatedClusters`, `PaperLib.Dynamics.le_bridgingGap_intStarGraph_diagNeumann_two_pow_mul`, `PaperLib.Dynamics.le_bridgingGap_intLatticeGraph_diagNeumann_two_pow_mul`, `PaperLib.Dynamics.boxOccupancyDensity_diagNeumann_two_pow_le`, `PaperLib.Dynamics.boxOccupancyDensity_diagNeumann_boxSeed_two_pow`: $2^r$-step scale duplication, general $t = 2^r k$ spread-of-seeds dissociation, bridging-gap lower bounds, and general $(R, r)$ box occupancy density bounds.

**Sources**: Falconer 2014, *Fractal Geometry: Mathematical Foundations and Applications*; [Packard & Wolfram 1985](https://doi.org/10.1007/bf01010423), *Two-dimensional cellular automata*; [Willson 1984](https://doi.org/10.1016/0167-2789(84)90250-1), *Growth rates and fractional dimensions in cellular automata*; [Wolfram 1984](https://doi.org/10.1016/0167-2789(84)90245-8), *Universality and complexity in cellular automata*


### Two-Dimensional Moore Cellular Automata, Lattice Equivariance, and Burnside Rule Enumeration

`PaperLib.Dynamics.CellularAutomata.MooreSymmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/MooreSymmetry.lean) · 40 public theorems · 28 definitions · 832 lines

Develops the general theory of two-dimensional cellular automata on `ℤ × ℤ` with `3 × 3` Moore neighborhoods over an arbitrary state alphabet `α`, proved unconditionally under standard Lean axioms:

1. **Lattice isometries and Moore windows**: translations `translate2D`, counter-clockwise quarter-turn lattice rotation `rot90CCW : (x, y) ↦ (-y, x)` of order `4`, horizontal reflection `reflectX : (x, y) ↦ (-x, y)`, and `3 × 3` neighborhood extraction `mooreWindow` indexed by `Fin 3 × Fin 3` via centered offsets `{-1, 0, 1}`.
2. **Shift, rotation, and reflection equivariance**: every local rule `f : MooreWindow α → α` induces a shift-equivariant global transition operator `globalStep f : (ℤ × ℤ → α) → (ℤ × ℤ → α)` satisfying finite speed-of-light (`ℓ_∞` radius `t` after `t` steps). Moreover, `globalStep f` commutes with `rotConfigCCW` (and its iterates commute with all translations and `90°` rotations) if and only if `f` is rotationally symmetric (`∀ w, f (rotWindowCCW w) = f w`), and similarly for mirror reflection.
3. **Burnside enumeration of `C₄`-symmetric Moore rules**: under the `Multiplicative (ZMod 4)` quarter-turn rotation action on `MooreWindow α`, the fixed-window sets have cardinalities `|α|^9`, `|α|^3`, `|α|^5`, and `|α|^3`, yielding `(|α|^9 + |α|^5 + 2 * |α|^3) / 4` rotation orbits and `|α| ^ ((|α|^9 + |α|^5 + 2 * |α|^3) / 4)` rotationally symmetric local rules (`140` orbits and `2 ^ 140` rules for binary state alphabet `Bool`).
4. **Moore adjacency graph and clusters**: defines the King's graph `mooreAdjGraph` on `ℤ × ℤ` (`ℓ_∞` distance `1`) and characterizes isolated active-cell clusters relative to a quiescent state `q₀ : α`.

**Main definitions**

- `PaperLib.CellularAutomaton.MooreWindow`, `PaperLib.CellularAutomaton.LocalRule2D`: `3 × 3` Moore neighborhood windows and local transition rules over `α`.
- `PaperLib.CellularAutomaton.rot90CCW`, `PaperLib.CellularAutomaton.reflectX`, `PaperLib.CellularAutomaton.translateConfig2D`, `PaperLib.CellularAutomaton.rotConfigCCW`, `PaperLib.CellularAutomaton.reflectConfigX`: lattice isometries and induced configuration maps.
- `PaperLib.CellularAutomaton.rotWindowCCW`, `PaperLib.CellularAutomaton.reflectWindowX`, `PaperLib.CellularAutomaton.instMulActionRotC4`: `90°` rotation, reflection, and `C₄` group action on `MooreWindow α`.
- `PaperLib.CellularAutomaton.mooreWindow`, `PaperLib.CellularAutomaton.globalStep`: neighborhood extraction and global cellular automaton evolution on `ℤ × ℤ → α`.
- `PaperLib.CellularAutomaton.IsRotationallySymmetric`, `PaperLib.CellularAutomaton.IsMirrorSymmetric`, `PaperLib.CellularAutomaton.IsQuiescentAt`: rotational symmetry, mirror symmetry, and quiescence predicates for local rules.
- `PaperLib.CellularAutomaton.mooreAdjGraph`, `PaperLib.CellularAutomaton.activeCells`, `PaperLib.CellularAutomaton.IsIsolatedMooreCluster`: Moore adjacency graph on `ℤ × ℤ` and isolated connected clusters of active cells.

**Main results**

- `PaperLib.CellularAutomaton.globalStep_translateConfig2D`, `PaperLib.CellularAutomaton.iterate_globalStep_translateConfig2D`: translation equivariance of `globalStep f` and `(globalStep f)^[t]`.
- `PaperLib.CellularAutomaton.isRotationallySymmetric_iff_globalStep_rotConfigCCW`, `PaperLib.CellularAutomaton.IsRotationallySymmetric.iterate_globalStep_rotConfigCCW`: exact characterization of global `90°` rotation equivariance by local rotational symmetry.
- `PaperLib.CellularAutomaton.isMirrorSymmetric_iff_globalStep_reflectConfigX`: exact characterization of global reflection equivariance by local mirror symmetry.
- `PaperLib.CellularAutomaton.iterate_globalStep_eq_of_eq_on_box`: causal `ℓ_∞`-cone locality for `t`-step cellular automaton evolution.
- `PaperLib.CellularAutomaton.card_mooreRotOrbits`, `PaperLib.CellularAutomaton.rotationallySymmetricRuleEquiv`, `PaperLib.CellularAutomaton.card_rotationallySymmetricRules`, `PaperLib.CellularAutomaton.card_mooreRotOrbits_bool`, `PaperLib.CellularAutomaton.card_rotationallySymmetricRules_bool`: Burnside orbit-counting formula for `C₄`-symmetric `3 × 3` Moore rules over any finite alphabet and specialization to `140` orbits and `2 ^ 140` binary rules.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Kari 2005](https://doi.org/10.1016/j.tcs.2004.11.021), *Theory of cellular automata: A survey*


### Non-Uniform Cellular Automata on `ℤ^d`

`PaperLib.Dynamics.CellularAutomata.NonUniformCellularAutomaton.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomata/NonUniformCellularAutomaton/Basic.lean) · 114 public theorems · 26 definitions · 1,265 lines

This module develops the foundational combinatorial and topological theory of $d$-dimensional non-uniform cellular automata (NUCA) on integer lattices $\mathbb{Z}^d = \mathrm{Fin}\, d \to \mathbb{Z}$ over a state alphabet $S$.

**Main declarations**

- **Patterns, domain translations, and lattice shifts**: `PaperLib.Dynamics.restrictPattern`, `PaperLib.Dynamics.translateDomain`, `PaperLib.Dynamics.IsTranslatedCopy`, `PaperLib.Dynamics.latticeShift`, and `PaperLib.Dynamics.latticeShiftHomeomorph`, together with `_def`, `_apply`, `_iff`, cardinality, nonemptiness, translation-invariance (`PaperLib.Dynamics.translateDomain_eq_self_iff`), and continuity APIs.
- **Hypercubes and radius balls in $\mathbb{Z}^d$**: `PaperLib.Dynamics.hypercube`, `PaperLib.Dynamics.hypercubeSubcube`, `PaperLib.Dynamics.innerHypercube`, and `PaperLib.Dynamics.radiusBall`, together with exact cardinality (`PaperLib.Dynamics.card_hypercube`, `PaperLib.Dynamics.card_innerHypercube`), tiling (`PaperLib.Dynamics.hypercube_mul_eq_biUnion_subcube`, `PaperLib.Dynamics.pairwiseDisjoint_hypercubeSubcube`), and interior-neighborhood containment (`PaperLib.Dynamics.add_mem_hypercube_of_mem_innerHypercube`).
- **Recurrence and uniform recurrence**: `PaperLib.Dynamics.IsRecurrentConf` and `PaperLib.Dynamics.IsUniformlyRecurrentConf`, including `PaperLib.Dynamics.isRecurrentConf_iff`, `PaperLib.Dynamics.IsRecurrentConf.infinite_occurrences`, `PaperLib.Dynamics.IsRecurrentConf.exists_pairwiseDisjoint_copies`, `PaperLib.Dynamics.IsUniformlyRecurrentConf.isRecurrentConf`, and functoriality under symbol maps.
- **Asymptotic configurations, pre-injectivity, and surjunctivity**: `PaperLib.Dynamics.diffSet`, `PaperLib.Dynamics.AreAsymptotic`, `PaperLib.Dynamics.stateSupport`, `PaperLib.Dynamics.IsPreInjective`, and `PaperLib.Dynamics.IsSurjunctiveMap`.
- **Non-uniform cellular automata**: `PaperLib.Dynamics.NonUniformCA`, `PaperLib.Dynamics.nbhdCell`, `PaperLib.Dynamics.nbhdDomain`, `PaperLib.Dynamics.NonUniformCA.ofTemplate`, `PaperLib.Dynamics.NonUniformCA.globalRule`, `PaperLib.Dynamics.NonUniformCA.partialRule`, and `PaperLib.Dynamics.NonUniformCA.HasRadius`, together with translation covariance (`PaperLib.Dynamics.NonUniformCA.globalRule_latticeShift_apply`, `PaperLib.Dynamics.NonUniformCA.surjective_partialRule_translateDomain_iff`), continuity (`PaperLib.Dynamics.NonUniformCA.continuous_globalRule_of_continuous`, `PaperLib.Dynamics.NonUniformCA.continuous_globalRule`), and the local-to-global surjectivity characterizations `PaperLib.Dynamics.NonUniformCA.surjective_globalRule_iff_forall_surjective_partialRule` and `PaperLib.Dynamics.NonUniformCA.surjective_globalRule_iff_forall_hypercube_surjective_partialRule` (over arbitrary finite domains and positive-width hypercubes).
- **Concrete non-vacuity and separation witnesses on `Bool`**: an alternating periodic uniformly recurrent $1$-dimensional NUCA (`PaperLib.Dynamics.alternatingFlipNUCA`) that is both surjective and pre-injective, and two non-recurrent $1$-dimensional NUCAs (`PaperLib.Dynamics.splitOutwardNUCA` and `PaperLib.Dynamics.splitInwardNUCA`) separating surjectivity from pre-injectivity in both directions.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; Engelking 1989, *General Topology*; [Dennunzio, Formenti & Provillard 2009](https://doi.org/10.1007/978-3-642-00982-2_26), *Non-uniform Cellular Automata*


