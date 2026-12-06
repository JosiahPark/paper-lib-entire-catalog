# Cellular Automaton

Area `PaperLib.Dynamics.CellularAutomaton` of DeepMind's PaperLib: 8 modules, 508 public theorems, 101 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Additive` | 59 | Additive Cellular Automata over `ZMod n` |
| `Basic` | 68 | One-Dimensional Cellular Automata and Bi-Infinite Sequence Splitting |
| `Bitboard` | 52 | Bit-Packed Two-Dimensional Conway's Game of Life |
| `Equicontinuity` | 102 | Multidimensional Shift Metrics, Blocking Patterns, and Almost Equicontinuity |
| `Generalized` | 42 | Generalized $\phi$-Cellular Automata and Curtis–Hedlund Theorems |
| `Gliders` | 44 | Gliders with Reflecting Walls Cellular Automaton |
| `LeftPermutive` | 26 | Left-Permutive Radius-1 Cellular Automata and Triangular Uniqueness |
| `TwoDimensional` | 115 | Two-Dimensional Outer-Totalistic Cellular Automata and Conway's Game of Life |

### Additive Cellular Automata over `ZMod n`

`PaperLib.Dynamics.CellularAutomaton.Additive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomaton/Additive.lean) · 59 public theorems · 11 definitions · 913 lines

This module develops the one-dimensional additive cellular automata `addCA n` on `ℤ → ZMod n` and `oneSidedAddCA n` on `ℕ → ZMod n` induced by the right-neighbor sum rule `a + b` modulo `n`, including binomial iterate formulas, impulse seeds, column period multiplication in space-time diagrams, the Blanchard–Maass topological conjugacy with the one-sided full shift, and the Chinese remainder product decomposition for coprime moduli.

**Main declarations**

- `Dynamics.addLocalRule`, `Dynamics.addCA`, `Dynamics.oneSidedAddCA`: the additive local rule `(a, b) ↦ a + b` on `ZMod n` and the induced two-sided and one-sided additive cellular automata, with sliding-block bridges, continuity, shift commutation, and right-half projection identities.
- `Dynamics.addCA_iterate_apply`, `Dynamics.oneSidedAddCA_iterate_apply`: Pascal-triangle binomial formulas for iterates of `addCA n` and `oneSidedAddCA n`.
- `Dynamics.twoSidedSeed`, `Dynamics.oneSidedSeed`: impulse seed configurations `...000.1000...` and `1000...`, with right-half fixedness and positive/zero coordinate iterate identities.
- `Dynamics.addCAColumn`, `Dynamics.addCAColumnPeriodSum`, `Dynamics.spaceTimeColumn_addCA_sub_one_add`, `Dynamics.spaceTimeColumn_addCA_sub_one_add_mul_period`, `Dynamics.periodic_addCAColumn_of_periodic_sub_one`, `Dynamics.addOrderOf_addCAColumnPeriodSum_dvd`, `Dynamics.hasLeastPeriod_addCAColumn_sub_one`: space-time column sums and the exact least-period multiplication formula moving one column left.
- `Dynamics.oneSidedAddCAToShift`, `Dynamics.shiftToOneSidedAddCA`, `Dynamics.oneSidedAddCAShiftHomeomorph`, `Dynamics.isTopologicalConjugacy_oneSidedAddCAShiftHomeomorph`, `Dynamics.isTopologicallyConjugate_oneSidedAddCA_oneSidedShift`: the Blanchard–Maass topological conjugacy between `(ℕ → ZMod n, oneSidedAddCA n)` and `(ℕ → ZMod n, oneSidedShift)` for every `n : ℕ`.
- `Dynamics.addCACRTHomeomorph`, `Dynamics.isTopologicalConjugacy_addCACRTHomeomorph`, `Dynamics.isTopologicallyConjugate_addCA_mul_of_coprime`: Chinese remainder topological conjugacy between `addCA (m * n)` and `Prod.map (addCA m) (addCA n)` whenever `m.Coprime n`.
- Concrete non-vacuity and separation witnesses on `ZMod 2` and `ZMod 6`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for additive cellular automata over ZMod n, binomial iterate formulas, Pascal space-time period multiplication, and ergodicity. (12 declarations; Martin, Odlyzko & Wolfram 1984)
- *theorem, close match* — Dynamical theorems and characterizations for additive cellular automata over ZMod n, binomial iterate formulas, Pascal space-time period multiplication, and ergodicity. (12 declarations; Allouche, von Haeseler, Peitgen & Skordev 1996)
- *theorem, close match* — Dynamical theorems and characterizations for additive cellular automata over ZMod n, binomial iterate formulas, Pascal space-time period multiplication, and ergodicity. (12 declarations; Cattaneo, Formenti, Manzini & Margara 2000)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Wolfram 1984](https://doi.org/10.1016/0167-2789(84)90245-8), *Universality and complexity in cellular automata*; [Martin, Odlyzko & Wolfram 1984](https://doi.org/10.1007/bf01223745), *Algebraic properties of cellular automata*; [Allouche, von Haeseler, Peitgen & Skordev 1996](https://doi.org/10.1016/0166-218x(94)00132-w), *Linear cellular automata, finite automata and Pascal's triangle*; [Cattaneo, Formenti, Manzini & Margara 2000](https://doi.org/10.1016/s0304-3975(98)00005-x), *Ergodicity, transitivity, and regularity for linear cellular automata over Zm*


### One-Dimensional Cellular Automata and Bi-Infinite Sequence Splitting

`PaperLib.Dynamics.CellularAutomaton.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomaton/Basic.lean) · 68 public theorems · 9 definitions · 658 lines

This module develops foundational APIs for one-dimensional two-sided cellular automata on `ℤ → A`, memoryless right-neighbor cellular automata on `ℤ → A` and `ℕ → A`, and the canonical bi-infinite sequence splitting `x = x_L . x_R` identifying `ℤ → A` with `(ℕ → A) × (ℕ → A)`.

**Main declarations**

- `Dynamics.twoSidedWindow`, `Dynamics.twoSidedCA`: centered radius-`m` sliding windows `k ↦ x (i - m + k)` on `ℤ → A` and the induced two-sided cellular automata `τ (twoSidedWindow m x i)`.
- `Dynamics.twoSidedCA_eq_slidingBlockCode`: identification of `twoSidedCA m τ` with `SymbolicDynamics.FullShift.slidingBlockCode` on the symmetric integer interval `[-m, m]`.
- `Dynamics.continuous_twoSidedCA_of_continuous`, `Dynamics.continuous_twoSidedCA`: continuity of two-sided cellular automata in full topological generality and over discrete alphabets.
- `Dynamics.twoSidedCA_twoSidedShift`, `Dynamics.semiconj_twoSidedCA_twoSidedShift`, `Dynamics.twoSidedCA_twoSidedShift_symm`, `Dynamics.twoSidedCA_twoSidedShift_zpow`, `Dynamics.twoSidedCA_iterate_twoSidedShift`: commutation of `twoSidedCA` and its iterates with `Dynamics.twoSidedShift` and its integer powers.
- `Dynamics.memorylessTwoSidedCA`, `Dynamics.memorylessOneSidedCA`: right-neighbor cellular automata `i ↦ τ (x i) (x (i + 1))` on `ℤ → A` and `ℕ → A`, bridged to `twoSidedCA 1` and `SymbolicDynamics.FullShift.slidingBlockCode {0, 1}`, together with continuity and shift commutation for `Dynamics.twoSidedShift` and `Dynamics.oneSidedShift`.
- `Dynamics.rightHalf`, `Dynamics.leftHalf`, `Dynamics.joinHalves`, `Dynamics.splitHalvesEquiv`, `Dynamics.splitHalvesHomeomorph`: bi-infinite sequence splitting `x = x_L . x_R` with guarded index reconstruction, `Equiv` and `Homeomorph` packagings, and projection identities `rightHalf_twoSidedShift`, `rightHalf_memorylessTwoSidedCA`, and `rightHalf_memorylessTwoSidedCA_iterate`.
- Non-vacuity and hypothesis-separation witnesses on `Bool` and `ℝ`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for one-dimensional two-sided and one-sided cellular automata, right-neighbor rules, and bi-infinite sequence splitting. (18 declarations; Hedlund 1969)
- *theorem, close match* — Dynamical theorems and characterizations for one-dimensional two-sided and one-sided cellular automata, right-neighbor rules, and bi-infinite sequence splitting. (18 declarations; Blanchard & Maass 1997)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*; [Blanchard & Maass 1997](https://doi.org/10.1007/bf02760680), *Dynamical properties of expansive one-sided cellular automata*


### Bit-Packed Two-Dimensional Conway's Game of Life

`PaperLib.Dynamics.CellularAutomaton.Bitboard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomaton/Bitboard.lean) · 52 public theorems · 13 definitions · 937 lines

This module constructs a verified bit-packed simulator on `ℕ` for two-dimensional Conway's Game of Life (`B3/S23` on the eight-cell Moore neighborhood) inside a `W × H` window with a one-cell dead boundary guard, proves step-by-step and iterated soundness on `ℤ × ℤ → Bool`, and bridges the simulator to `Dynamics.conwayLife`, `Dynamics.IsFiniteOscillator`, and `Dynamics.IsStrictlyVolatile`.

**Main declarations**

- `Dynamics.packRows`: little-endian row packing `r₀ + s * (r₁ + ...)` with `packRows_def`, `packRows_nil`, `packRows_cons`, and `testBit_packRows`.
- `Dynamics.mkInteriorMaskGo`, `Dynamics.interiorMask`: interior bitmask for `[1, W - 2] × [1, H - 2]`, with `testBit_interiorMask` and `and_interiorMask_eq_self_iff`.
- `Dynamics.bitboardStep`, `Dynamics.safeBitboardStep`, `Dynamics.safeBitboardIter`: branchless bit-parallel `B3/S23` step and guarded `Option ℕ` iterator, with `safeBitboardIter_zero`, `safeBitboardIter_succ`, `safeBitboardIter_add`, and `safeBitboardIter_eq_some_and_mask`.
- `Dynamics.decodeBitboard`: decoding to `ℤ × ℤ → Bool`, with `decodeBitboard_apply_of_mem`, `decodeBitboard_apply_of_not_mem`, `decodeBitboard_finite`, `decodeBitboard_nonempty_of_and_eq`, and `decodeBitboard_injective_of_and_eq`.
- `Dynamics.decodeBitboard_bitboardStep`, `Dynamics.iterate_decodeBitboard_of_safeBitboardIter`, `Dynamics.conwayLife_decodeBitboard`, `Dynamics.conwayLife_iterate_of_safeBitboardIter`, `Dynamics.isFiniteOscillator_decodeBitboard_of_safeBitboardIter`: soundness against `conwayLife` and finite-oscillator transfer from guarded bitboard iteration.
- `Dynamics.bitboardOrbit`, `Dynamics.bitboardEverMask`, `Dynamics.bitboardDiffMask`, `Dynamics.isStrictlyVolatile_decodeBitboard_of_check`: bitboard orbit masks and bitmask decision criterion for `IsStrictlyVolatile conwayLife`.
- `Dynamics.blinker5x5Horiz`, `Dynamics.blinker5x5Vert`, `Dynamics.blinker5x5_witness`, `Dynamics.isFiniteOscillator_decodeBitboard_blinker5x5`, `Dynamics.safeBitboardStep_border_eq_none`: concrete period-`2` blinker and border-guard non-vacuity witnesses on a `5 × 5` bitboard.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for verified bit-packed simulation on ℕ and bounded-window soundness for two-dimensional Conway's Game of Life. (18 declarations; Bak, Chen & Creutz 1989)
- *theorem, close match* — Dynamical theorems and characterizations for verified bit-packed simulation on ℕ and bounded-window soundness for two-dimensional Conway's Game of Life. (18 declarations; Schulman & Seiden 1978)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Wolfram 1984](https://doi.org/10.1016/0167-2789(84)90245-8), *Universality and complexity in cellular automata*; [Bak, Chen & Creutz 1989](https://doi.org/10.1038/342780a0), *Self-organized criticality in the 'Game of Life'*; [Schulman & Seiden 1978](https://doi.org/10.1007/bf01011727), *Statistical mechanics of a dynamical system based on Conway's game of Life*


### Multidimensional Shift Metrics, Blocking Patterns, and Almost Equicontinuity

`PaperLib.Dynamics.CellularAutomaton.Equicontinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomaton/Equicontinuity.lean) · 102 public theorems · 27 definitions · 1,344 lines

Flags: 3 formalization caveats

This module develops discrete-time equicontinuity and almost equicontinuity on uniform and pseudometric spaces (building on `Dynamics.IsSensitiveWith` and `Dynamics.IsSensitive` from `PaperLib.Dynamics.Topological.GluingOrbit`); constructs the Chebyshev box ultrametrics on `(Fin D → ℤ) → A`, `ℤ → A`, and `(ℤ × ℤ) → A` with underlying topologies definitionally equal to the product topology; proves compactness, total disconnectedness, and perfectness of multidimensional configuration spaces; and proves Kurka's one-dimensional blocking-word classification theorem and Burkhead's multidimensional fully-blocking theorem with concrete witnesses on `Bool`.

**Main declarations**

- `Dynamics.IsEquicontinuousAt`, `Dynamics.equicontinuityPoints`, `Dynamics.IsEquicontinuousIter`, `Dynamics.IsAlmostEquicontinuous`: discrete-time equicontinuity, residual almost equicontinuity, and Baire mutual exclusion with `Dynamics.IsSensitive` (`Dynamics.IsSensitive.equicontinuityPoints_eq_empty`, `Dynamics.IsAlmostEquicontinuous.not_isSensitive`).
- `Dynamics.zdSupNorm`, `Dynamics.zdBox`, `Dynamics.zdFirstDiffRadius`, `Dynamics.zdChebyshevDist`, `Dynamics.zdShiftMetricSpace`, `Dynamics.z1FirstDiffRadius`, `Dynamics.z1ChebyshevDist`, `Dynamics.z1ShiftMetricSpace`, `Dynamics.z2FirstDiffRadius`, `Dynamics.z2ChebyshevDist`, `Dynamics.z2ShiftMetricSpace`: Chebyshev box ultrametrics with product-compatible topology and topological structure (`Dynamics.compactSpace_zdConfig`, `Dynamics.totallyDisconnectedSpace_zdConfig`, `Dynamics.perfectSpace_zdConfig`, `Dynamics.compactSpace_z2Config`, `Dynamics.totallyDisconnectedSpace_z2Config`, `Dynamics.perfectSpace_z2Config`).
- `Dynamics.z1WordCylinder`, `Dynamics.IsBlockingWord`, `Dynamics.AdmitsBlockingWord`, `Dynamics.kurka_slidingBlockCode_tfae`, `Dynamics.kurka_twoSidedCA_tfae`: 1D blocking words and Kurka's classification theorem.
- `Dynamics.zdRectCylinder`, `Dynamics.IsBlockingZdPattern`, `Dynamics.AdmitsBlockingZdPattern`, `Dynamics.IsFullyBlockingZdPattern`, `Dynamics.admitsBlockingZdPattern_of_not_isSensitive`, `Dynamics.isAlmostEquicontinuous_of_isFullyBlockingZdPattern`: multidimensional blocking patterns and Burkhead's theorem.
- `Dynamics.isSensitiveWith_half_twoSidedShift_bool`, `Dynamics.orRightCA`, `Dynamics.isAlmostEquicontinuous_orRightCA`, `Dynamics.not_isEquicontinuousAt_orRightCA_const_false`, `Dynamics.orDiagZdCA`: concrete non-vacuity and separation witnesses on `Bool`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for multidimensional Chebyshev shift metrics, blocking words, sensitivity, and Kůrka's almost-equicontinuity dichotomy for cellular automata. (12 declarations; Kůrka 1997)
- *theorem, close match* — Dynamical theorems and characterizations for multidimensional Chebyshev shift metrics, blocking words, sensitivity, and Kůrka's almost-equicontinuity dichotomy for cellular automata. (12 declarations; Blanchard & Maass 1997)
- *theorem, close match* — Dynamical theorems and characterizations for multidimensional Chebyshev shift metrics, blocking words, sensitivity, and Kůrka's almost-equicontinuity dichotomy for cellular automata. (12 declarations; Hedlund 1969)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Auslander 1988](https://doi.org/10.1016/s0304-0208(08)x7070-7), *Minimal Flows and their Extensions*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Kůrka 1997](https://doi.org/10.1017/s014338579706985x), *Languages, equicontinuity and attractors in cellular automata*; [Blanchard & Maass 1997](https://doi.org/10.1007/bf02760680), *Dynamical properties of expansive one-sided cellular automata*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*


### Generalized $\phi$-Cellular Automata and Curtis–Hedlund Theorems

`PaperLib.Dynamics.CellularAutomaton.Generalized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomaton/Generalized.lean) · 42 public theorems · 7 definitions · 663 lines

This module develops generalized $\phi$-cellular automata $\tau : A^G \to A^H$ indexed by a group homomorphism $\phi : H \to^\star G$, together with the prodiscrete shift action, cylinder neighborhoods, pullback functoriality $\phi^\star$, quotient-kernel factorization through $H / \ker(\phi)$, the Uniform Curtis–Hedlund Theorem, and the Linear Curtis–Hedlund Theorem.

**Main declarations**

- `Dynamics.shiftAction`: left shift action $(g \cdot x)(g') = x(g^{-1} g')$ of a group `G` on `G → A`, bridged to `SymbolicDynamics.FullShift.mulShift g⁻¹` and proved continuous and uniformly continuous.
- `Dynamics.cylinderNeighborhood`: cylinder neighborhood $V(x, S)$ of configurations agreeing with `x` on a finite subset `S : Finset G`.
- `Dynamics.HasPhiMemorySet`, `Dynamics.IsPhiCellularAutomaton`, `Dynamics.IsPhiEquivariant`: $\phi$-cellular automata $\tau : (G → A) → (H → A)$ with finite memory set `S : Finset G`, equivariance, continuity in the prodiscrete topology, and characterization via constancy of $x \mapsto \tau(x)(1_H)$ on cylinders.
- `Dynamics.phiPullback`: contravariant pullback $\phi^\star(x) = x \circ \phi$ with injectivity, surjectivity, faithfulness, and composition identities.
- `Dynamics.IsPhiCellularAutomaton.comp`, `Dynamics.IsPhiCellularAutomaton.exists_quotient_factorization`: composition closure and factorization of any $\phi$-cellular automaton through $H / \ker(\phi)$.
- `Dynamics.IsPhiCellularAutomaton.uniformContinuous`, `Dynamics.isPhiCellularAutomaton_iff_uniformContinuous_and_isPhiEquivariant`: the Uniform Curtis–Hedlund Theorem characterizing $\phi$-cellular automata as uniformly continuous $\phi$-equivariant maps for the prodiscrete uniform structures.
- `Dynamics.IsLinearPhiCellularAutomaton`, `Dynamics.hasPhiMemorySet_isLinearMap_iff`, `Dynamics.isLinearPhiCellularAutomaton_tfae`: linear $\phi$-cellular automata over a field $\mathbb{K}$ and the 4-way Linear Curtis–Hedlund Theorem (linear $\phi$-cellular automaton, uniformly continuous, continuous, and continuous at $0$).
- Non-vacuity and separation witnesses on `Multiplicative ℤ` and `ZMod 2`.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for generalized homomorphism-equivariant cellular automata between prodiscrete shift spaces and generalized Curtis–Hedlund theorems. (16 declarations; Hedlund 1969)
- *theorem, close match* — Dynamical theorems and characterizations for generalized homomorphism-equivariant cellular automata between prodiscrete shift spaces and generalized Curtis–Hedlund theorems. (16 declarations; Ceccherini-Silberstein, Machi & Scarabotti 1999)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; Engelking 1989, *General Topology*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*; [Ceccherini-Silberstein, Machi & Scarabotti 1999](https://doi.org/10.5802/aif.1686), *Amenable groups and cellular automata*


### Gliders with Reflecting Walls Cellular Automaton

`PaperLib.Dynamics.CellularAutomaton.Gliders` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomaton/Gliders.lean) · 44 public theorems · 7 definitions · 837 lines

This module formalizes the one-dimensional one-sided *gliders with reflecting walls* cellular automaton on $\mathbb{N} \to \{W, L, R, \varnothing\}$ together with its single-gap phase parametrization and exact least-period theorems.

**Main declarations**

- `Dynamics.GliderSymbol`: the 4-element alphabet $\{W, L, R, \varnothing\}$ with `DecidableEq`, `Repr`, `Fintype`, `TopologicalSpace` (discrete `⊥`), and `DiscreteTopology` instances.
- `Dynamics.GliderSymbol.IsParticle`: predicate characterizing particles $L$ and $R$, with `GliderSymbol.isParticle_def`, `GliderSymbol.isParticle_iff`, decidability, and positive/negative witnesses.
- `Dynamics.Gliders.HasSingleParticleGaps`: the single-particle-per-gap space condition ($x_0 = W$, infinitely many walls, and a unique particle strictly between any two consecutive walls), with `Gliders.hasSingleParticleGaps_def`, `Gliders.hasSingleParticleGaps_iff`, and positive/negative witnesses.
- `Dynamics.gliderLocalRule`: the radius-1 local rule encoding stationary walls, glider propagation into empty spaces, and wall reflections, with `gliderLocalRule_def`, `gliderLocalRule_W`, and explicit case evaluation lemmas.
- `Dynamics.gliderCA`: the one-sided cellular automaton induced by `gliderLocalRule` with a virtual left boundary wall at $-1$, together with `gliderCA_def`, `gliderCA_zero`, `gliderCA_succ`, `continuous_gliderCA`, and `gliderCA_wall`.
- `Dynamics.gapStateNat`, `Dynamics.gapState`: natural-number and cyclic `ZMod (2 * g)` phase parametrizations of the $2g$ single-particle configurations inside a gap of width $g$, with `gapStateNat_def`, `gapState_def`, `gapState_eq_gapStateNat`, `gapStateNat_ne_W`, `existsUnique_isParticle_gapState`, and `injective_gapState`.
- `Dynamics.gliderCA_gapState`, `Dynamics.gliderCA_iterate_gap`: one-step and $j$-step evolution of a single gap between stationary walls under `gliderCA`.
- `Dynamics.hasLeastPeriod_gliderCA_gap`, `Dynamics.hasLeastPeriod_gliderCA_sq_gap_of_odd`: exact least positive periods $2g$ under `gliderCA` (for $g > 0$) and $g$ under `gliderCA^[2]` (for odd $g$), together with explicit `[Nontrivial]` witnesses for $g = 1$ and $g = 3$.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for one-dimensional gliders with reflecting walls cellular automata, single-gap phase dynamics, and exact least-period formulas. (18 declarations; Kůrka 1997)
- *theorem, close match* — Dynamical theorems and characterizations for one-dimensional gliders with reflecting walls cellular automata, single-gap phase dynamics, and exact least-period formulas. (18 declarations; Blanchard & Maass 1997)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Wolfram 1984](https://doi.org/10.1016/0167-2789(84)90245-8), *Universality and complexity in cellular automata*; [Kůrka 1997](https://doi.org/10.1017/s014338579706985x), *Languages, equicontinuity and attractors in cellular automata*; [Blanchard & Maass 1997](https://doi.org/10.1007/bf02760680), *Dynamical properties of expansive one-sided cellular automata*


### Left-Permutive Radius-1 Cellular Automata and Triangular Uniqueness

`PaperLib.Dynamics.CellularAutomaton.LeftPermutive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomaton/LeftPermutive.lean) · 26 public theorems · 4 definitions · 347 lines

This module develops the general theory of left-permutive radius-`1` two-sided cellular automata on `ℤ → A`. A local rule `τ : (Fin 3 → A) → A` (equivalently, a ternary rule `A → A → A → A`) is left-permutive if fixing the center and right-neighbor coordinates yields a bijection (or in particular an injection) in the left-neighbor coordinate. Under left permutivity, any discrepancy between two configurations that agree on all nonnegative coordinates propagates strictly rightward along a space-time diagonal and reaches the central column `0` at time equal to the depth of the rightmost differing negative coordinate.

**Main declarations**

- `Dynamics.IsLeftPermutive`: predicate stating that a ternary local rule `τ : A → A → A → A` is bijective in its left argument for every choice of center and right neighbor.
- `Dynamics.radiusOneRule`: adapter turning a ternary rule `τ : A → A → A → A` into a radius-`1` window rule `(Fin (2 * 1 + 1) → A) → A`.
- `Dynamics.radiusOneCA`: the two-sided radius-`1` cellular automaton `twoSidedCA 1 (radiusOneRule τ)` with `(radiusOneCA τ x) i = τ (x (i - 1)) (x i) (x (i + 1))`.
- `Dynamics.centralTrace`: the central space-time column `t ↦ (F^[t] x) 0` (definitionally `spaceTimeColumn F x 0`).
- `Dynamics.radiusOneCA_iterate_eq_of_eq_on_Icc`: finite light-cone locality — if two configurations agree on `[i - t, i + t]`, their `t`-th iterates agree at `i`.
- `Dynamics.radiusOneCA_iterate_eq_of_eq_on_Ici`: right-half light-cone preservation — if two configurations agree on `[k, ∞)`, their `t`-th iterates agree on `[k + t, ∞)`.
- `Dynamics.radiusOneCA_iterate_ne_along_diag`: diagonal discrepancy propagation for a left-permutive radius-`1` cellular automaton — if `x` and `y` differ at `i` and agree strictly to the right of `i`, then their `t`-th iterates differ at `i + t` and agree strictly to the right of `i + t`.
- `Dynamics.eq_on_Icc_neg_of_centralTrace_eq_prefix`: finite-prefix triangular uniqueness — if `x` and `y` agree on `[0, ∞)` and their central traces agree for `0 ≤ t ≤ r`, then `x` and `y` agree at every site `i ≥ -(r : ℤ)` (in particular on `[-r, -1]`).
- `Dynamics.eq_of_eq_on_nonneg_of_centralTrace_eq`: full triangular uniqueness — if `x` and `y` agree on `[0, ∞)` and have equal central traces, then `x = y`.
- `Dynamics.isLeftPermutive_xor_or`: non-vacuity witness showing `(a, b, c) ↦ xor a (b || c)` is left-permutive on `Bool`.
- `Dynamics.not_eq_of_eq_on_nonneg_of_centralTrace_eq_const`: sharpness witness showing triangular uniqueness fails without left permutivity (constant false rule on `Bool`).

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for left-permutive radius-one cellular automata, triangular preimage uniqueness, and surjectivity on bi-infinite configurations. (9 declarations; Blanchard & Maass 1997)
- *theorem, close match* — Dynamical theorems and characterizations for left-permutive radius-one cellular automata, triangular preimage uniqueness, and surjectivity on bi-infinite configurations. (10 declarations; Kůrka 1997)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*; [Blanchard & Maass 1997](https://doi.org/10.1007/bf02760680), *Dynamical properties of expansive one-sided cellular automata*; [Kůrka 1997](https://doi.org/10.1017/s014338579706985x), *Languages, equicontinuity and attractors in cellular automata*


### Two-Dimensional Outer-Totalistic Cellular Automata and Conway's Game of Life

`PaperLib.Dynamics.CellularAutomaton.TwoDimensional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/CellularAutomaton/TwoDimensional.lean) · 115 public theorems · 23 definitions · 1,002 lines

This module develops two-dimensional outer-totalistic cellular automata on `ℤ × ℤ → Bool` (such as Conway's Game of Life `B3/S23`) as global sliding-block codes on the $3 \times 3$ Moore window, together with finite-support pattern operations, oscillators, still lifes, spaceships, strict volatility, omniperiodicity, dihedral $D_4$ symmetries, Chebyshev support separation, disjoint support decoupling, the least-common-multiple oscillator period theorem, and concrete witnesses.

**Main declarations**

- `Dynamics.mooreWindow`, `Dynamics.mooreNeighbors`, `Dynamics.mooreLiveCount`: the $3 \times 3$ Moore window (`card = 9`), punctured $8$-cell Moore neighborhood, and live neighbor counter.
- `Dynamics.outerTotalisticRule`, `Dynamics.outerTotalisticCA`: local rule and global sliding-block automaton for birth/survival sets `B, S : Finset ℕ`, with continuity and shift commutation.
- `Dynamics.configUnion`, `Dynamics.configIUnion`, `Dynamics.patternOfFinset`, `Dynamics.stepFinset`, `Dynamics.IsFinitePattern`: configuration unions and finite patterns.
- `Dynamics.IsOscillator`, `Dynamics.IsFiniteOscillator`, `Dynamics.IsStillLife`, `Dynamics.IsSpaceship`, `Dynamics.IsStrictlyVolatile`, `Dynamics.IsOmniperiodic`: canonical dynamical predicates on `ℤ × ℤ → Bool`, with `isOscillator_of_prime_dvd_ne` and `isStillLife_iff`.
- `Dynamics.rot90Config`, `Dynamics.flipXConfig`: dihedral $D_4$ $90^\circ$-rotation and horizontal reflection symmetries commuting with every `outerTotalisticCA B S` and its iterates.
- `Dynamics.IsSeparated`, `Dynamics.outerTotalisticCA_configUnion_of_isSeparated`, `Dynamics.outerTotalisticCA_iterate_configIUnion_of_isSeparated`, `Dynamics.isFiniteOscillator_configUnion_lcm`: Chebyshev support separation, decoupling at separation `3` (`0 ∉ B`), and the disjoint LCM period theorem.
- `Dynamics.conwayLife`, `Dynamics.blockConfig`, `Dynamics.blinkerConfig`, `Dynamics.gliderConfig`, `Dynamics.not_isOmniperiodic_outerTotalisticCA_empty`: Conway's Game of Life (`B3/S23`), block, blinker, glider, separation-`2` counterexample, and non-omniperiodicity of birthless rules.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for two-dimensional outer-totalistic cellular automata on ℤ × ℤ and Conway's Game of Life patterns, oscillators, and gliders. (12 declarations; Bak, Chen & Creutz 1989)
- *theorem, close match* — Dynamical theorems and characterizations for two-dimensional outer-totalistic cellular automata on ℤ × ℤ and Conway's Game of Life patterns, oscillators, and gliders. (12 declarations; Schulman & Seiden 1978)
- *theorem, close match* — Dynamical theorems and characterizations for two-dimensional outer-totalistic cellular automata on ℤ × ℤ and Conway's Game of Life patterns, oscillators, and gliders. (12 declarations; Hedlund 1969)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Wolfram 1984](https://doi.org/10.1016/0167-2789(84)90245-8), *Universality and complexity in cellular automata*; [Bak, Chen & Creutz 1989](https://doi.org/10.1038/342780a0), *Self-organized criticality in the 'Game of Life'*; [Schulman & Seiden 1978](https://doi.org/10.1007/bf01011727), *Statistical mechanics of a dynamical system based on Conway's game of Life*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*


