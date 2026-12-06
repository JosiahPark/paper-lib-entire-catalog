# Impartial Game

Area `PaperLib.Combinatorics.ImpartialGame` of DeepMind's PaperLib: 23 modules, 893 public theorems, 171 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Blocking` | 18 | Impartial Normal-Play Games with Blocking Maneuvers |
| `ChocolateBar` | 47 | Three-Dimensional Monotone-Profile Chocolate-Bar Games |
| `FailedMove` | 44 | Independent Failed-Move Impartial Games: Trajectory Measure and Markov Disintegration |
| `FailedMoveDuration` | 14 | Independent Failed-Move Impartial Games: Duration Distribution, Moments, and Parity Expectation |
| `FailedMoveValue` | 36 | Independent Failed-Move Impartial Games: Almost Sure Termination, Bellman Value, and Remoteness |
| `FraenkelNim` | 39 | Fraenkel's Generalized Two-Heap Impartial Game $\mathrm{NIM}(a, 1)$ |
| `GraphNim/Basic` | 36 | The Game of Graph Nim: Digraph Model, P/N Classification, and Subgraph Reduction |
| `GraphNim/Galaxy` | 29 | Galaxy Graphs and the Galaxy Reduction Theorem for Graph Nim |
| `GraphNim/Nim` | 38 | The Game of Nim, Nim-Sums, Balanced Configurations, and Bouton's Theorem |
| `GraphNim/Triangle` | 8 | Williams's Triangle Theorem for Graph Nim |
| `Grundy` | 49 | Minimum Excluded Value, Berge Kernels, and the Sprague–Grundy Theory of Game Digraphs |
| `HypergraphTakeAway` | 38 | Hypergraph Take-Away Impartial Combinatorial Games |
| `MaxNim` | 17 | Maximum Nim, Levine's Theorem, and Half-Pile Maximum Nim |
| `Misere` | 32 | Stopped Game Digraphs and Impartial Misère-Play Kernels |
| `MisereGrundy` | 42 | Misère Grundy Function, Conway Pairs, and Conway–Gurvich–Ho Classification |
| `MisereQuotient` | 69 | Multiset Disjunctive Sums, Plambeck–Siegel Misère Quotients, and Misère-Tame Games |
| `Remoteness` | 48 | Impartial Normal-Play Games, Height, P/N Classification, and Smith's Remoteness |
| `Subtraction` | 28 | Finite Subtraction Games, One-Time Pass Extensions, and the Reverse-Mex Property |
| `SubtractionExt` | 75 | Subtraction Games, Guy–Smith Ultimate Periodicity, and Contiguous Subtraction Quotients |
| `VectorSubtraction` | 43 | Vector Games, Two-Move Subtraction Periodicity, Dilation, and Partial-Function Nim-Periodicity |
| `Wythoff` | 44 | Wythoff's Game, Golden-Ratio Beatty Sequences, and P-Position Characterization |
| `Yamasaki` | 25 | Yamasaki's Phase Theory and Universal Admissibility for Impartial Misère Games |
| `ZeckendorfGame` | 74 | The Zeckendorf Game |

### Impartial Normal-Play Games with Blocking Maneuvers

`PaperLib.Combinatorics.ImpartialGame.Blocking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/Blocking.lean) · 18 public theorems · 4 definitions · 395 lines

This module extends the impartial normal-play game theory on `Digraph V` with `b`-blocking maneuvers (Larsson's `k`-blocking impartial games `W^k` with `b = k - 1`). Before the next player moves from position `s`, the previous player may declare a finite subset `B : Finset V` of at most `b` options as forbidden for the upcoming turn; blocking maneuvers are forgotten on subsequent turns.

**Main declarations**

- `Digraph.IsBlockingPPosition`, `Digraph.IsBlockingNPosition`, `Digraph.isBlockingPPosition_iff`, `Digraph.isBlockingNPosition_iff_not_isBlockingPPosition`, `Digraph.isBlockingPPosition_zero_iff`, `Digraph.isBlockingPPosition_iff_card_filter_le`
- `Digraph.isBlockingPPosition_iff_of_invariant`, `Digraph.isBlockingPPosition_iff_of_kernel`, `Digraph.isBlockingPPosition_one_iff_of_kernel`, `Digraph.isBlockingPPosition_two_iff_of_kernel`
- `Digraph.isBlockingPPosition_ne_of_exact_witness`, `Digraph.Iso.isBlockingPPosition_iff`

**Literature-linked results**

- *theorem, close match* — Normal-play impartial games with one-option blocking maneuvers, kernel characterizations, and sharpness counterexamples (18 declarations; Smith 1966; Sprague 1935)

**Sources**: [Smith 1966](https://doi.org/10.1016/s0021-9800(66)80005-4), *Graphs and composite games*; [Sprague 1935](https://openalex.org/W2508891437), *Über mathematische Kampfspiele*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Albert, Nowakowski & Wolfe 2007](https://doi.org/10.1201/b10691), *Lessons in Play*


### Three-Dimensional Monotone-Profile Chocolate-Bar Games

`PaperLib.Combinatorics.ImpartialGame.ChocolateBar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/ChocolateBar.lean) · 47 public theorems · 9 definitions · 814 lines

Flags: states conjecture(s)

This module develops the combinatorial game theory of three-dimensional chocolate-bar games with monotone ceiling profiles on `Digraph`, together with general P/N-position transfer on forward-closed induced subdigraphs, an explicit digraph isomorphism between the coordinate move model and the geometric cell-cutting model, the flat (`y = 0`) two-pile Nim characterization, and canonical `Prop` formulations of the open conjectures of Miyadera, Manabe, and Nakamura (2022).

**Main declarations**

- `Digraph.Induce.wellFounded_flip`, `Digraph.Induce.isPPosition_iff`, `Digraph.Induce.isNPosition_iff`
- `Digraph.IsMonotoneCeiling`, `Digraph.isMonotoneCeiling_iff_monotone_uncurry`, `Digraph.IsMonotoneCeiling.add_div`, `Digraph.IsMonotoneCeiling.const`
- `Digraph.chocolateBarCells`, `Digraph.card_filter_chocolateBarCells_column`, `Digraph.IsMonotoneCeiling.chocolateBarCells_eq_min`, `Digraph.IsMonotoneCeiling.chocolateBarCells_eq_iff`
- `Digraph.chocolateBarGeomDigraph`, `Digraph.chocolateBarGeomDigraph_wellFounded_flip`, `Digraph.chocolateBarGeomDigraph_isOutLocallyFinite`, `Digraph.chocolateBarGeomDigraph_isSink_singleton_zero`, `Digraph.chocolateBarCells_mem_of_geom_adj`
- `Digraph.chocolateBarMoveSet`, `Digraph.chocolateBarDigraph`, `Digraph.chocolateBarDigraph_wellFounded_flip`, `Digraph.chocolateBarDigraph_isOutLocallyFinite`, `Digraph.chocolateBarDigraph_isSink_iff`, `Digraph.IsMonotoneCeiling.valid_of_adj`, `Digraph.chocolateBarDigraphSwapIso`
- `Digraph.chocolateBarValidIsoGeom`, `Digraph.IsMonotoneCeiling.geom_isPPosition_iff_of_le`, `Digraph.IsMonotoneCeiling.geom_isPPosition_iff`
- `Digraph.chocolateBar_zero_height_isPPosition_iff`, `Digraph.chocolateBar_zero_height_isPPosition_iff_xor`, `Digraph.two_pow_le_two_pow_even_slope`, `Digraph.one_le_two_pow_even_slope`, `Digraph.ManabeEvenSlopeConjecture`, `Digraph.ChocolateBarModFourOneConjecture`, `Digraph.chocolateBar_slope_three_pn_witness`

**Literature-linked results**

- *conjecture, close match* — Open conjecture characterizing P-positions by vanishing Nim-sum in bounded three-dimensional chocolate-bar games with even inverse-slope ceilings (1 declaration; Gale 1974; Zeilberger 2001)
- *conjecture, close match* — Open conjecture characterizing P-positions by shifted Nim-sum in three-dimensional chocolate-bar games with inverse-slope 4m + 1 (1 declaration; Gale 1974; Zeilberger 2001)
- *theorem, close match* — Three-dimensional chocolate-bar / Chomp-type impartial games with monotone height ceilings, coordinate digraphs, and Nim-sum P-position characterizations (47 declarations; Gale 1974; Zeilberger 2001; Bouton 1901)

**Sources**: [Gale 1974](https://doi.org/10.1080/00029890.1974.11993683), *A Curious Nim-Type Game*; [Zeilberger 2001](https://doi.org/10.1006/aama.2000.0714), *Three-Rowed Chomp*; [Bouton 1901](https://doi.org/10.2307/1967631), *Nim, A Game with a Complete Mathematical Theory*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*


### Independent Failed-Move Impartial Games: Trajectory Measure and Markov Disintegration

`PaperLib.Combinatorics.ImpartialGame.FailedMove` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/FailedMove.lean) · 44 public theorems · 24 definitions · 974 lines

Flags: 3 formalization caveats

This module constructs the measure-theoretic model of impartial normal-play games with independent Bernoulli(`p`) move failures (`0 < p ≤ 1`) directly on Mathlib's canonical `Digraph V` carrier, building on `PaperLib.Combinatorics.ImpartialGame.Remoteness` and `ProbabilityTheory.Kernel.traj` (Ionescu–Tulcea theorem):

1. **Reachable state space and history-dependent randomized strategies**:
- `Digraph.ReachableFrom`, `Digraph.PlayStep`, `Digraph.PlayState`;
- `Digraph.FailedMoveStrategy` mapping any finite play history to a `PMF {t : V // G.Adj s t}` at any non-sink position `s`, together with `Digraph.FailedMoveStrategy.stationary` for deterministic stationary strategies and `Digraph.FailedMoveStrategy.prependHistory` for continuation strategies.
2. **Ionescu–Tulcea trajectory measure and game events**:
- `Digraph.failedMoveStepPMF`, `Digraph.failedMoveStepKernel`, and `Digraph.playMeasure` constructed genuinely on infinite trajectories via `ProbabilityTheory.Kernel.trajMeasure`;
- `Digraph.terminationTime`, `Digraph.terminatesEvent`, `Digraph.player1WinsEvent`, and `Digraph.player2WinsEvent`, together with measurability, disjointness, and partition lemmas.
3. **One-step Markov disintegration**:
- `Digraph.prependStep` and `Digraph.playMeasure_eq_bind_step_zero`, expressing `playMeasure` at `s₀` as the `Measure.bind` of step `0` followed by the shifted continuation `playMeasure` with swapped, history-updated strategies.

**Main declarations**

- `Digraph.ReachableFrom`, `Digraph.PlayStep`, `Digraph.PlayState`, `Digraph.initialPlayState`
- `Digraph.FailedMoveStrategy`, `Digraph.FailedMoveStrategy.stationary`, `Digraph.FailedMoveStrategy.prependHistory`
- `Digraph.failedMoveStepPMF`, `Digraph.failedMoveStepKernel`, `Digraph.playMeasure`, `Digraph.playMeasure_eval_zero_eq`
- `Digraph.terminationTime`, `Digraph.terminatesEvent`, `Digraph.player1WinsEvent`, `Digraph.player2WinsEvent`, `Digraph.disjoint_player1WinsEvent_player2WinsEvent`, `Digraph.player1WinsEvent_union_player2WinsEvent`
- `Digraph.prependStep`, `Digraph.playMeasure_eq_bind_step_zero`

**Literature-linked results**

- *theorem, close match* — Impartial games with independent Bernoulli move failures, Ionescu-Tulcea trajectory probability measures, and Markov disintegration (44 declarations; Shapley 1953; Peres, Schramm, Sheffield & Wilson 2007; Smith 1966)

**Sources**: [Shapley 1953](https://doi.org/10.1073/pnas.39.10.1953), *Stochastic Games*; [Peres, Schramm, Sheffield & Wilson 2007](https://doi.org/10.1080/00029890.2007.11920428), *Random-Turn Hex and Other Selection Games*; [Smith 1966](https://doi.org/10.1016/s0021-9800(66)80005-4), *Graphs and composite games*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*


### Independent Failed-Move Impartial Games: Duration Distribution, Moments, and Parity Expectation

`PaperLib.Combinatorics.ImpartialGame.FailedMoveDuration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/FailedMoveDuration.lean) · 14 public theorems · 0 definitions · 745 lines

This module establishes the exact negative-binomial duration distribution, expectation, variance, parity-expectation identity, and small-`p` limit for impartial normal-play games with independent Bernoulli(`p`) move failures under remoteness-optimal stationary play, building on `PaperLib.Combinatorics.ImpartialGame.FailedMoveValue`:

1. **Terminal positions (`\label{prop:duration}`)**: `Digraph.playMeasure_terminationTime_eq_nat_of_isSink`, `Digraph.integral_terminationTime_real_of_isSink`, and `Digraph.variance_terminationTime_real_of_isSink` (`T = 0` almost surely, `E[T] = 0`, `Var(T) = 0`).
2. **Negative-binomial waiting time under remoteness-optimal stationary play (`\label{prop:duration}`)**: `Digraph.playMeasure_terminationTime_eq_nat`, `Digraph.integrable_terminationTime_real`, `Digraph.memLp_two_terminationTime_real`, `Digraph.integral_terminationTime_real` (`E[T] = R(s₀) / p`), and `Digraph.variance_terminationTime_real` (`Var(T) = R(s₀) * (1 - p) / p^2`) for `0 < p < 1`.
3. **Parity-expectation identity and small-`p` limit (`\label{cor:parity_expectation}`)**: `Digraph.integral_neg_one_pow_terminationTime` (`E[(-1)^T] = (-(p / (2 - p)))^(R(s₀))`), `Digraph.playMeasure_real_player1WinsEvent_eq_sub_integral_neg_one_pow` (`P(P1 wins) = (1 - E[(-1)^T]) / 2`), and `Digraph.tendsto_failedMoveValue_nhdsWithin_zero` (`w_p(s₀) → 1 / 2` as `p ↓ 0` for non-sink `s₀`), plus a `[Nontrivial]` witness on `Fin 3`.

**Main declarations**

- `Digraph.playMeasure_terminationTime_eq_nat_of_isSink`, `Digraph.integral_terminationTime_real_of_isSink`, `Digraph.variance_terminationTime_real_of_isSink`
- `Digraph.playMeasure_terminationTime_eq_nat`, `Digraph.playMeasure_terminationTime_eq_nat_of_lt`, `Digraph.playMeasure_terminationTime_eq_nat_of_le`, `Digraph.integrable_terminationTime_real`, `Digraph.memLp_two_terminationTime_real`, `Digraph.integral_terminationTime_real`, `Digraph.variance_terminationTime_real`
- `Digraph.integral_neg_one_pow_terminationTime`, `Digraph.playMeasure_real_player1WinsEvent_eq_sub_integral_neg_one_pow`, `Digraph.tendsto_failedMoveValue_nhdsWithin_zero`

**Literature-linked results**

- *theorem, close match* — Negative-binomial duration distributions, expected play length and variance, and small-failure-rate limits in impartial games with failed moves (14 declarations; Shapley 1953; Peres, Schramm, Sheffield & Wilson 2007; Smith 1966)

**Sources**: [Shapley 1953](https://doi.org/10.1073/pnas.39.10.1953), *Stochastic Games*; [Peres, Schramm, Sheffield & Wilson 2007](https://doi.org/10.1080/00029890.2007.11920428), *Random-Turn Hex and Other Selection Games*; [Smith 1966](https://doi.org/10.1016/s0021-9800(66)80005-4), *Graphs and composite games*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*


### Independent Failed-Move Impartial Games: Almost Sure Termination, Bellman Value, and Remoteness

`PaperLib.Combinatorics.ImpartialGame.FailedMoveValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/FailedMoveValue.lean) · 36 public theorems · 5 definitions · 970 lines

Flags: 1 formalization caveat

This module establishes the game-theoretic value, minimax equilibrium, and closed-form remoteness formula for impartial normal-play games with independent Bernoulli(`p`) move failures (`0 < p ≤ 1`), building on `PaperLib.Combinatorics.ImpartialGame.FailedMove` and `PaperLib.Combinatorics.ImpartialGame.Remoteness`:

1. **One-step disintegration and almost sure termination (`\label{lem:bellman}`)**: `Digraph.playMeasure_terminatesEvent` (`P(terminates) = 1`) and `Digraph.playMeasure_real_player1WinsEvent_add_player2WinsEvent` (`P(P1 wins) + P(P2 wins) = 1`) under every history-dependent randomized strategy pair `(π₁, π₂)` for `0 < p ≤ 1`.
2. **Bellman value, stationary strategies, and minimax saddle point (`\label{lem:bellman}`)**: `Digraph.failedMoveValue`, `Digraph.optimalFailedMoveStrategy`, general stationary saddle-point inequalities `Digraph.le_playMeasure_real_player1WinsEvent_stationary`, `Digraph.playMeasure_real_player1WinsEvent_le_stationary`, and `Digraph.playMeasure_real_player1WinsEvent_stationary_eq` (with `optimal` specializations), maximin/minimax values `Digraph.sSup_sInf_playMeasure_real_player1WinsEvent` and `Digraph.sInf_sSup_playMeasure_real_player1WinsEvent`, and the one-step deviation identity `Digraph.one_step_failedMoveValue_sub` and `Digraph.one_step_failedMoveValue_eq_iff`.
3. **Closed-form value via Smith's remoteness and strategy invariance (`\label{thm:random}`, `\label{cor:invariance}`)**: `Digraph.failedMoveValue_eq_remoteness`, `Digraph.failedMoveValue_eq_half_add_remoteness`, `Digraph.isValueOptimal_iff_isRemotenessOptimal`, `Digraph.failedMoveValue_lt_half_iff_isPPosition`, `Digraph.half_lt_failedMoveValue_iff_isNPosition`, `Digraph.failedMoveValue_ne_half`, `Digraph.remoteness_eq_log_failedMoveValue`, and a `[Nontrivial]` witness on `Fin 3`.

**Main declarations**

- `Digraph.playMeasure_terminatesEvent`, `Digraph.playMeasure_real_player1WinsEvent_add_player2WinsEvent`
- `Digraph.failedMoveValue`, `Digraph.failedMoveValue_def`, `Digraph.failedMoveValue_eq_zero_of_isSink`, `Digraph.failedMoveValue_of_not_isSink`, `Digraph.failedMoveValue_mem_Icc`
- `Digraph.le_playMeasure_real_player1WinsEvent_stationary`, `Digraph.playMeasure_real_player1WinsEvent_le_stationary`, `Digraph.playMeasure_real_player1WinsEvent_stationary_eq`
- `Digraph.optimalFailedMoveChoice`, `Digraph.optimalFailedMoveStrategy`, `Digraph.le_playMeasure_real_player1WinsEvent_optimal`, `Digraph.playMeasure_real_player1WinsEvent_le_optimal`, `Digraph.playMeasure_real_player1WinsEvent_optimal_optimal`, `Digraph.sSup_sInf_playMeasure_real_player1WinsEvent`, `Digraph.sInf_sSup_playMeasure_real_player1WinsEvent`
- `Digraph.one_step_failedMoveValue_sub`, `Digraph.one_step_failedMoveValue_eq_iff`
- `Digraph.failedMoveValue_eq_remoteness`, `Digraph.failedMoveValue_eq_half_add_remoteness`, `Digraph.isValueOptimal_iff_isRemotenessOptimal`
- `Digraph.failedMoveValue_lt_half_iff_isPPosition`, `Digraph.half_lt_failedMoveValue_iff_isNPosition`, `Digraph.failedMoveValue_ne_half`, `Digraph.remoteness_eq_log_failedMoveValue`

**Literature-linked results**

- *theorem, close match* — Bellman value recursion, optimal stationary strategies, and closed-form relation between failed-move win probability and Smith's remoteness (36 declarations; Shapley 1953; Smith 1966; Peres, Schramm, Sheffield & Wilson 2007)

**Sources**: [Shapley 1953](https://doi.org/10.1073/pnas.39.10.1953), *Stochastic Games*; [Smith 1966](https://doi.org/10.1016/s0021-9800(66)80005-4), *Graphs and composite games*; [Peres, Schramm, Sheffield & Wilson 2007](https://doi.org/10.1080/00029890.2007.11920428), *Random-Turn Hex and Other Selection Games*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*


### Fraenkel's Generalized Two-Heap Impartial Game $\mathrm{NIM}(a, 1)$

`PaperLib.Combinatorics.ImpartialGame.FraenkelNim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/FraenkelNim.lean) · 39 public theorems · 8 definitions · 736 lines

This module develops the combinatorial game theory of Fraenkel's generalized two-heap impartial game $\mathrm{NIM}(a, 1)$ (A. S. Fraenkel, *Canad. Math. Bull.* **12** (1969), 501–509; *Theoret. Comput. Sci.* **199** (1998), 49–60) on `Digraph.fraenkelNim a : Digraph (ℕ × ℕ)` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Game digraph**: bounded-ratio two-heap move set `Digraph.fraenkelTwoHeapMoves`, game digraph `Digraph.fraenkelNim`, specialization to Wythoff's game at $a = 1$, transposition automorphism `Digraph.fraenkelNimSwapIso`, strictly decreasing token-sum potential, reverse well-foundedness, out-local finiteness, and unique terminal sink `(0, 0)`.
2. **Complementary partitions & Berge kernels**: `Digraph.IsFraenkelComplementary`, symmetric cold-pair set `Digraph.fraenkelPairSet`, internal stability, external domination, and characterizations of `Digraph.IsPPosition`, `Digraph.grundy = 0`, and `Digraph.toPGame ≈ 0`.
3. **Canonical mex construction**: recursive sequences `Digraph.fraenkelNimLower` and `Digraph.fraenkelNimUpper`, complementarity, specialization to `wythoffLower`/`wythoffUpper` at $a = 1$, canonical P-position theorem (`Digraph.isPPosition_fraenkelNim_iff`), and concrete positive/negative witnesses at $a = 2$.

**Public declarations** (extracted from source; the module docstring lists none)

`fraenkelTwoHeapMoves`, `mem_fraenkelTwoHeapMoves_iff`, `fraenkelTwoHeapMoves_one_eq_wythoffDiagMoves`, `fraenkelNim`, `fraenkelNim_adj_iff`, `fraenkelNim_one_eq_wythoff`, `fraenkelNimSwapIso`, `fraenkelNimSwapIso_apply`, `fraenkelNimSwapIso_symm_apply`, `add_lt_add_of_fraenkelNim_adj`, `fraenkelNim_wellFounded_flip`, `fraenkelNim_isOutLocallyFinite`, `isSink_fraenkelNim_iff`, `IsFraenkelComplementary`, `isFraenkelComplementary_iff`, `fraenkelPairSet`, `mem_fraenkelPairSet_iff`, `swap_mem_fraenkelPairSet_iff`, `fraenkelPairSet_internal_stability`, `fraenkelPairSet_external_domination`, `isPPosition_fraenkelNim_iff_of_complementary`, `grundy_fraenkelNim_eq_zero_iff_of_complementary`, `toPGame_fraenkelNim_equiv_zero_iff_of_complementary`, `fraenkelNimLower`, `fraenkelNimUpper`, `fraenkelNimLower_zero`, `fraenkelNimUpper_zero`, `fraenkelNimUpper_eq_add`, `fraenkelNimLower_succ`, `fraenkelNimLower_succ_eq_mex_range`, `isFraenkelComplementary_fraenkelNimLower_upper`, `fraenkelNimLower_one_eq_wythoffLower`, `fraenkelNimUpper_one_eq_wythoffUpper`, `fraenkelNimPairs`, `mem_fraenkelNimPairs_iff`, `fraenkelNimPairs_one_eq_wythoffPairs`, `isPPosition_fraenkelNim_iff`, `grundy_fraenkelNim_eq_zero_iff`, `toPGame_fraenkelNim_equiv_zero_iff`, `fraenkelNimLower_two_values` …

**Literature-linked results**

- *theorem, exact match* — Fraenkel's two-heap Nim/Wythoff generalization and complementary Beatty-type P-position sequences (39 declarations; Fraenkel 1982; Fraenkel & Borosh 1973; Connell 1959)

**Sources**: [Fraenkel 1982](https://doi.org/10.1080/00029890.1982.11995454), *How to Beat Your Wythoff Games' Opponent on Three Fronts*; [Fraenkel & Borosh 1973](https://doi.org/10.1016/s0097-3165(73)80005-6), *A generalization of Wythoff's game*; [Connell 1959](https://doi.org/10.4153/cmb-1959-024-3), *A Generalization of Wythoff's Game*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Conway 2000](https://doi.org/10.1201/9781439864159), *On Numbers and Games*


### The Game of Graph Nim: Digraph Model, P/N Classification, and Subgraph Reduction

`PaperLib.Combinatorics.ImpartialGame.GraphNim.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/GraphNim/Basic.lean) · 36 public theorems · 12 definitions · 625 lines

This module formalizes the impartial normal-play game of **Graph Nim** introduced by Williams directly on Mathlib's canonical simple-graph carrier `SimpleGraph V` and `Digraph` impartial-game framework:

1. **Bisimulation invariance for impartial game digraphs**: `Digraph.isPPosition_iff_of_bisimulation` and `Digraph.isNPosition_iff_of_bisimulation`, showing that any functional forward-backward move bisimulation between well-founded game digraphs preserves and reflects P-positions and N-positions even when non-injective.
2. **Graph Nim move digraph and termination**: `SimpleGraph.graphNimAdj` and `SimpleGraph.graphNimDigraph G`, whose vertices are weight assignments `w : G.edgeSet → ℕ` and whose arcs correspond to selecting a vertex `u : V` and removing non-negative integer weights summing to a positive integer from edges incident to `u`; strict total-weight decrease (`SimpleGraph.graphNimWeight_lt_of_adj`), well-foundedness of reverse play (`SimpleGraph.wellFounded_flip_graphNimDigraph`), and out-local finiteness (`SimpleGraph.isOutLocallyFinite_graphNimDigraph`) under `[Finite G.edgeSet]`.
3. **Losing/winning positions, symmetry, isolated-vertex deletion, and subgraph restriction**: `SimpleGraph.IsGraphNimLosing`, `SimpleGraph.IsGraphNimWinning`, sink and one- and two-move characterizations, graph isomorphism invariance (`SimpleGraph.Iso.isGraphNimLosing_iff`, `SimpleGraph.Iso.isGraphNimWinning_iff`), isolated-vertex deletion invariance (`SimpleGraph.isGraphNimLosing_iff_induce_nonisolated`, `SimpleGraph.isGraphNimWinning_iff_induce_nonisolated`), and `SimpleGraph.isGraphNimLosing_iff_restrict_of_eq_zero`, establishing that removing zero-weight edges yields an equivalent Graph Nim position.
4. **Concrete benchmarks**: `SimpleGraph.exists_top_fin_two_graphNim_witness` on `⊤ : SimpleGraph (Fin 2)`.

**Main declarations**

- `Digraph.isPPosition_iff_of_bisimulation`, `Digraph.isNPosition_iff_of_bisimulation`
- `SimpleGraph.graphNimAdj`, `SimpleGraph.graphNimAdj_def`, `SimpleGraph.graphNimAdj_iff`, `SimpleGraph.graphNimDigraph`, `SimpleGraph.graphNimDigraph_adj`, `SimpleGraph.graphNimAdj_of_le_of_lt`, `SimpleGraph.graphNimAdj_single_edge`
- `SimpleGraph.graphNimWeight`, `SimpleGraph.graphNimWeight_lt_of_adj`, `SimpleGraph.wellFounded_flip_graphNimDigraph`, `SimpleGraph.isOutLocallyFinite_graphNimDigraph`
- `SimpleGraph.IsGraphNimLosing`, `SimpleGraph.isGraphNimLosing_def`, `SimpleGraph.isGraphNimLosing_iff`, `SimpleGraph.IsGraphNimWinning`, `SimpleGraph.isGraphNimWinning_def`, `SimpleGraph.isGraphNimWinning_iff`, `SimpleGraph.isGraphNimWinning_iff_not_isGraphNimLosing`, `SimpleGraph.isGraphNimLosing_iff_not_isGraphNimWinning`, `SimpleGraph.isSink_graphNimDigraph_iff`, `SimpleGraph.isGraphNimLosing_of_eq_zero`, `SimpleGraph.Iso.mapWeight`, `SimpleGraph.Iso.mapWeight_apply`, `SimpleGraph.Iso.graphNimDigraphIso`, `SimpleGraph.Iso.isGraphNimLosing_iff`, `SimpleGraph.Iso.isGraphNimWinning_iff`, `SimpleGraph.restrictNonisolated`, `SimpleGraph.isGraphNimLosing_iff_induce_nonisolated`, `SimpleGraph.isGraphNimWinning_iff_induce_nonisolated`, `SimpleGraph.isGraphNimLosing_iff_restrict_of_eq_zero`, `SimpleGraph.isGraphNimWinning_iff_restrict_of_eq_zero`
- `SimpleGraph.exists_top_fin_two_graphNim_witness`

**Literature-linked results**

- *theorem, exact match* — Graph Nim on edge-weighted simple graphs, game digraph bisimulations, and non-isolated subgraph reduction (36 declarations; Fukuyama 2003; Bouton 1901; Sprague 1935)

**Sources**: [Fukuyama 2003](https://doi.org/10.1016/s0304-3975(03)00292-5), *A Nim game played on graphs*; [Bouton 1901](https://doi.org/10.2307/1967631), *Nim, A Game with a Complete Mathematical Theory*; [Sprague 1935](https://openalex.org/W2508891437), *Über mathematische Kampfspiele*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*


### Galaxy Graphs and the Galaxy Reduction Theorem for Graph Nim

`PaperLib.Combinatorics.ImpartialGame.GraphNim.Galaxy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/GraphNim/Galaxy.lean) · 29 public theorems · 3 definitions · 804 lines

This module formalizes **galaxy graphs** on Mathlib's `SimpleGraph V` and proves the **Galaxy Reduction Theorem** reducing Graph Nim on any finite galaxy graph to classical multi-pile Nim on its connected components:

1. **Galaxy graphs (`SimpleGraph.IsGalaxy`)**: A simple graph is a galaxy graph if every connected component `c : G.ConnectedComponent` induces a star graph (`∃ u : c, c.toSimpleGraph = SimpleGraph.starGraph u`). We establish the center-incidence characterization (`SimpleGraph.isGalaxy_iff_forall_center`, `SimpleGraph.isGalaxy_iff_exists_center_adj_iff`), the local degree-1-endpoint equivalence (`SimpleGraph.isGalaxy_iff_forall_adj`), isomorphism invariance (`SimpleGraph.Iso.isGalaxy_iff`), and closure under star graphs, empty graphs, and maximum-degree-1 graphs.
2. **Component weights and Galaxy Reduction (`SimpleGraph.componentWeight`)**: Grouping edges by `SimpleGraph.edgeComponent` defines the component-sum pile configuration `G.componentWeight w : G.ConnectedComponent → ℕ`. Using `Digraph.isPPosition_iff_of_bisimulation`, we prove `SimpleGraph.IsGalaxy.isGraphNimLosing_iff_nim`, its nim-sum and binary-balance equivalences, reduction to an injective family of edge-covering components, and the three-component `Fin 3` winning criterion (`SimpleGraph.IsGalaxy.isGraphNimWinning_of_three_components_sum_lt`).
3. **Concrete benchmarks**: `SimpleGraph.isGalaxy_starGraph_fin_three`, `SimpleGraph.not_isGalaxy_top_fin_three`, and Graph Nim witnesses on stars and disjoint-edge galaxies (`Fin 4`).

**Main declarations**

- `SimpleGraph.IsGalaxy`, `SimpleGraph.isGalaxy_def`, `SimpleGraph.isGalaxy_iff`, `SimpleGraph.isGalaxy_iff_forall_center`, `SimpleGraph.isGalaxy_iff_exists_center_adj_iff`, `SimpleGraph.isGalaxy_iff_forall_adj`, `SimpleGraph.Iso.isGalaxy_iff`, `SimpleGraph.isGalaxy_starGraph`, `SimpleGraph.isGalaxy_bot`, `SimpleGraph.isGalaxy_of_adj_unique`
- `SimpleGraph.not_reachable_of_closed`, `SimpleGraph.edgeComponent`, `SimpleGraph.edgeComponent_def`, `SimpleGraph.edgeComponent_mk`, `SimpleGraph.mem_edgeComponent`, `SimpleGraph.componentWeight`, `SimpleGraph.componentWeight_def`, `SimpleGraph.componentWeight_eq_sum_filter`, `SimpleGraph.componentWeight_eq_zero_of_forall_ne`, `SimpleGraph.componentWeight_eq_sum_of_mem`
- `SimpleGraph.IsGalaxy.isGraphNimLosing_iff_nim`, `SimpleGraph.IsGalaxy.isGraphNimWinning_iff_nim`, `SimpleGraph.IsGalaxy.isGraphNimLosing_iff_nimSum_eq_zero`, `SimpleGraph.IsGalaxy.isGraphNimWinning_iff_nimSum_ne_zero`, `SimpleGraph.IsGalaxy.isGraphNimLosing_iff_isBalanced`, `SimpleGraph.IsGalaxy.isGraphNimLosing_iff_nimSum_eq_zero_of_inj`, `SimpleGraph.IsGalaxy.isGraphNimWinning_iff_nimSum_ne_zero_of_inj`, `SimpleGraph.IsGalaxy.isGraphNimWinning_of_three_components_sum_lt`
- `SimpleGraph.isGalaxy_starGraph_fin_three`, `SimpleGraph.not_isGalaxy_top_fin_three`, `SimpleGraph.exists_starGraph_fin_four_graphNim_witness`, `SimpleGraph.exists_twoEdge_galaxy_fin_four_graphNim_witness`

**Literature-linked results**

- *theorem, exact match* — Galaxy graphs (disjoint unions of stars) and Nim-sum reduction of Graph Nim on galaxies (29 declarations; Fukuyama 2003; Bouton 1901)

**Sources**: [Fukuyama 2003](https://doi.org/10.1016/s0304-3975(03)00292-5), *A Nim game played on graphs*; [Bouton 1901](https://doi.org/10.2307/1967631), *Nim, A Game with a Complete Mathematical Theory*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Albert, Nowakowski & Wolfe 2007](https://doi.org/10.1201/b10691), *Lessons in Play*


### The Game of Nim, Nim-Sums, Balanced Configurations, and Bouton's Theorem

`PaperLib.Combinatorics.ImpartialGame.GraphNim.Nim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/GraphNim/Nim.lean) · 38 public theorems · 7 definitions · 544 lines

This module develops the impartial normal-play theory of classical multi-pile **Nim** inside the `Digraph` impartial-game framework (`PaperLib.Combinatorics.ImpartialGame.Remoteness`):

1. **Nim move digraph and termination**: `Nim.nimAdj`, `Nim.nimDigraph ι`, strict chip-count decrease `Nim.totalChips_lt_of_adj`, well-foundedness `Nim.wellFounded_flip_nimDigraph`, out-local finiteness `Nim.isOutLocallyFinite_nimDigraph`, `Nim.IsLosing`, `Nim.IsWinning`, and index-bijection invariance (`Nim.Equiv.isLosing_iff`, `Nim.Equiv.isWinning_iff`).
2. **Nim-sums and binary balance**: `Nim.nimSum`, `Nim.IsBalanced` (even number of `1`-bits at every binary position), finite-prefix binary characterization `Nim.isBalanced_iff_forall_le`, and the fundamental bitwise equivalence `Nim.isBalanced_iff_nimSum_eq_zero`.
3. **Bouton's theorem and arithmetic XOR bounds**: `Nim.isLosing_iff_nimSum_eq_zero`, `Nim.isLosing_iff_isBalanced`, `Nim.isWinning_iff_nimSum_ne_zero`, `Nim.xor_le_add`, prefix-shifted XOR cancellation `Nim.two_pow_mul_add_xor_eq`, and the three-pile winning criterion `Nim.isWinning_fin_three_of_sum_lt`.
4. **Concrete benchmarks**: `Nim.exists_fin_three_nim_witnesses` (`![3, 5, 6]` losing vs `![1, 2, 4]` winning).

**Main declarations**

- `Nim.nimAdj`, `Nim.nimAdj_def`, `Nim.nimAdj_iff`, `Nim.nimDigraph`, `Nim.nimDigraph_adj`, `Nim.totalChips`, `Nim.totalChips_lt_of_adj`, `Nim.wellFounded_flip_nimDigraph`, `Nim.isOutLocallyFinite_nimDigraph`
- `Nim.IsLosing`, `Nim.isLosing_def`, `Nim.isLosing_iff`, `Nim.IsWinning`, `Nim.isWinning_def`, `Nim.isWinning_iff`, `Nim.isWinning_iff_not_isLosing`, `Nim.isLosing_iff_not_isWinning`, `Nim.Equiv.isLosing_iff`, `Nim.Equiv.isWinning_iff`
- `Nim.nimSum`, `Nim.nimSum_def`, `Nim.nimSum_zero`, `Nim.nimSum_update`, `Nim.nimSum_fin_succ`, `Nim.nimSum_fin_two`, `Nim.nimSum_fin_three`, `Nim.Equiv.nimSum_eq`
- `Nim.IsBalanced`, `Nim.isBalanced_def`, `Nim.isBalanced_iff`, `Nim.isBalanced_iff_fintype`, `Nim.isBalanced_iff_forall_le`, `Nim.isBalanced_iff_nimSum_eq_zero`
- `Nim.isLosing_iff_nimSum_eq_zero`, `Nim.isWinning_iff_nimSum_ne_zero`, `Nim.isLosing_iff_isBalanced`, `Nim.isWinning_iff_not_isBalanced`, `Nim.xor_le_add`, `Nim.two_pow_mul_add_xor_eq`, `Nim.isWinning_fin_three_of_sum_lt`, `Nim.exists_fin_three_nim_witnesses`

**Literature-linked results**

- *theorem, exact match* — Classical multi-pile Nim digraphs, binary XOR Nim-sums, balanced losing configurations, and Bouton's theorem (38 declarations; Bouton 1901; Sprague 1935)

**Sources**: [Bouton 1901](https://doi.org/10.2307/1967631), *Nim, A Game with a Complete Mathematical Theory*; [Sprague 1935](https://openalex.org/W2508891437), *Über mathematische Kampfspiele*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*


### Williams's Triangle Theorem for Graph Nim

`PaperLib.Combinatorics.ImpartialGame.GraphNim.Triangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/GraphNim/Triangle.lean) · 8 public theorems · 3 definitions · 327 lines

This module formalizes Williams's complete P/N-classification for Graph Nim on a triangle $K_3$: a weight configuration on a triangle graph is losing if and only if all three edge weights are equal.

**Main declarations**

- `SimpleGraph.isGraphNimLosing_top_fin_three_iff_const`, `SimpleGraph.isGraphNimLosing_top_fin_three_iff`, `SimpleGraph.isGraphNimWinning_top_fin_three_iff`
- `SimpleGraph.isGraphNimLosing_iff_const_of_iso_top_fin_three`, `SimpleGraph.isGraphNimWinning_iff_of_iso_top_fin_three`, `SimpleGraph.isGraphNimLosing_iff_const_of_card_three`, `SimpleGraph.isGraphNimWinning_iff_of_card_three`
- `SimpleGraph.exists_top_fin_three_graphNim_witness`

**Literature-linked results**

- *theorem, close match* — Complete characterization of losing (constant-weight) and winning configurations in Graph Nim on triangle graphs K_3 (8 declarations; Fukuyama 2003; Bouton 1901)

**Sources**: [Fukuyama 2003](https://doi.org/10.1016/s0304-3975(03)00292-5), *A Nim game played on graphs*; [Bouton 1901](https://doi.org/10.2307/1967631), *Nim, A Game with a Complete Mathematical Theory*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Albert, Nowakowski & Wolfe 2007](https://doi.org/10.1201/b10691), *Lessons in Play*


### Minimum Excluded Value, Berge Kernels, and the Sprague–Grundy Theory of Game Digraphs

`PaperLib.Combinatorics.ImpartialGame.Grundy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/Grundy.lean) · 49 public theorems · 6 definitions · 645 lines

This module develops the combinatorial Sprague–Grundy theory of impartial normal-play games on directed graphs (`Digraph V`), connecting finite and set-level natural-number minimum excluded values (`Finset.mex`, `Nat.mex`), Berge's kernel characterization of P-positions, the recursive Grundy function on well-founded out-locally finite game digraphs, Conway pre-game realization (`Digraph.toPGame`), disjunctive digraph sums (`Digraph.cartSum`), and the canonical Nim-heap digraph (`Digraph.nimHeap`):

1. **Minimum excluded value on `ℕ`**:
- Computable `Finset.mex` via `Finset.min'` on `Finset.range (s.card + 1) \ s`, with `sInf` characterization `Finset.mex_def`, exclusion/minimality laws, `@[simp, grind =]` uniqueness `Finset.mex_eq_iff`, cardinality bound `Finset.mex_le_card`, and evaluations on `∅`, `{0}`, and `Finset.range n`.
- Set-level `Nat.mex` on finite sets `s : Set ℕ`, with `Nat.mex_def`, congruence, `@[simp]` characterizations, evaluation on `Set.Iio n`, and bridge `Nat.cast_mex_eq_ordinalMex` to `Ordinal.mex`.
2. **Berge kernel characterization of P-positions**:
- `Digraph.isPPosition_iff_of_invariant` and `Digraph.isPPosition_iff_of_kernel`, characterizing `Digraph.IsPPosition` on forward-invariant subsets and globally as the unique internally stable and externally dominating vertex predicate (Berge kernel) on a well-founded digraph.
3. **Grundy function on game digraphs**:
- `Digraph.grundy` on well-founded out-locally finite digraphs, with `Digraph.grundy_def`, option exclusion `Digraph.grundy_ne_of_adj`, option attainment `Digraph.exists_adj_grundy_eq`, uniqueness `Digraph.grundy_eq_iff`, P/N-position characterizations (`Digraph.grundy_eq_zero_iff_isPPosition`, `Digraph.grundy_ne_zero_iff_isNPosition`, `Digraph.grundy_pos_iff_isNPosition`), height bound `Digraph.grundy_le_height`, and isomorphism invariance `Digraph.Iso.grundy_eq`.
4. **Pre-game realization, disjunctive digraph sum, and Nim-heap digraph**:
- `Digraph.toPGame` realizing every position of a well-founded game digraph as a symmetric impartial Conway pre-game (`Digraph.instIsImpartialToPGame`, `Digraph.isShort_toPGame`), with Grundy compatibility `Digraph.grundy_toPGame` and outcome bridges `Digraph.toPGame_equiv_zero_iff_isPPosition` and `Digraph.toPGame_fuzzy_zero_iff_isNPosition`.
- Disjunctive (Cartesian) digraph sum `Digraph.cartSum` on `V × W` across independent universes, preserving reverse well-foundedness and out-local finiteness, together with the Sprague–Grundy XOR theorem `Digraph.grundy_cartSum`.
- Canonical Nim-heap digraph `Digraph.nimHeap` on `ℕ` with `Digraph.grundy_nimHeap`, plus infinite-carrier non-vacuity witnesses on `nimHeap.cartSum nimHeap`.

**Main declarations**

- `Finset.mex`, `Finset.mex_def`, `Finset.mex_eq_iff`, `Finset.mex_le_card`, `Finset.mex_range`
- `Nat.mex`, `Nat.mex_def`, `Nat.mex_eq_iff`, `Nat.mex_Iio`, `Nat.cast_mex_eq_ordinalMex`
- `Digraph.isPPosition_iff_of_invariant`, `Digraph.isPPosition_iff_of_kernel`
- `Digraph.grundy`, `Digraph.grundy_def`, `Digraph.grundy_eq_iff`, `Digraph.grundy_eq_zero_iff_isPPosition`, `Digraph.grundy_pos_iff_isNPosition`, `Digraph.grundy_le_height`, `Digraph.Iso.grundy_eq`
- `Digraph.toPGame`, `Digraph.instIsImpartialToPGame`, `Digraph.isShort_toPGame`, `Digraph.grundy_toPGame`, `Digraph.toPGame_equiv_zero_iff_isPPosition`, `Digraph.toPGame_fuzzy_zero_iff_isNPosition`
- `Digraph.cartSum`, `Digraph.cartSum_wellFounded_flip`, `Digraph.IsOutLocallyFinite.cartSum`, `Digraph.grundy_cartSum`
- `Digraph.nimHeap`, `Digraph.grundy_nimHeap`

**Literature-linked results**

- *theorem, exact match* — Minimum excluded value (mex), Sprague-Grundy values on well-founded game digraphs, Berge kernels, and disjunctive Cartesian sums (49 declarations; Sprague 1935; Smith 1966; Bouton 1901)

**Sources**: [Sprague 1935](https://openalex.org/W2508891437), *Über mathematische Kampfspiele*; [Smith 1966](https://doi.org/10.1016/s0021-9800(66)80005-4), *Graphs and composite games*; [Bouton 1901](https://doi.org/10.2307/1967631), *Nim, A Game with a Complete Mathematical Theory*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berge 1973](https://doi.org/10.1016/s0924-6509(09)x7013-3), *Graphs and Hypergraphs*


### Hypergraph Take-Away Impartial Combinatorial Games

`PaperLib.Combinatorics.ImpartialGame.HypergraphTakeAway` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/HypergraphTakeAway.lean) · 38 public theorems · 4 definitions · 1,203 lines

This module develops the combinatorial game theory of **Hypergraph Take-Away** (normal-play vertex-and-hyperedge removal) directly on Mathlib's `Hypergraph V` carrier and the `Digraph` impartial-game Sprague–Grundy framework (`PaperLib.Combinatorics.ImpartialGame.Grundy`).

**Main declarations**

- `Hypergraph.takeAwayAdj`, `Hypergraph.takeAwayAdj_def`, `Hypergraph.takeAwayAdj_iff`
- `Hypergraph.takeAwayDigraph`, `Hypergraph.takeAwayDigraph_def`, `Hypergraph.takeAwayDigraph_adj`
- `Hypergraph.takeAwayMeasure`, `Hypergraph.takeAwayMeasure_lt_of_adj`, `Hypergraph.takeAwayDigraph_wellFounded_flip`, `Hypergraph.takeAwayDigraph_isOutLocallyFinite`
- `Hypergraph.takeAwayGrundy`, `Hypergraph.takeAwayGrundy_def`, `Hypergraph.takeAwayGrundy_eq_iff`, `Hypergraph.takeAwayGrundy_ne_of_adj`, `Hypergraph.exists_adj_takeAwayGrundy_eq`
- `Hypergraph.takeAwayGrundy_image_injOn`, `Hypergraph.takeAwayGrundy_image_equiv`
- `Hypergraph.takeAwayGrundy_eq_mod_two_of_edgeSet_eq_empty`, `Hypergraph.takeAwayGrundy_even_of_edgeSet_eq_empty`, `Hypergraph.takeAwayGrundy_odd_of_edgeSet_eq_empty`
- `Hypergraph.takeAwayGrundy_of_forall_odd_ncard`, `Hypergraph.IsUniform.takeAwayGrundy_of_odd`, `Hypergraph.takeAwayGrundy_odd_even_even`, `Hypergraph.takeAwayGrundy_odd_odd_even`, `Hypergraph.takeAwayGrundy_odd_odd_odd`, `Hypergraph.takeAwayGrundy_odd_even_odd`
- `Hypergraph.takeAwayGrundy_of_edgeSet_eq_singleton`, `Hypergraph.takeAwayGrundy_singleton_even_even`, `Hypergraph.takeAwayGrundy_singleton_even_odd`
- `Hypergraph.exists_takeAway_odd_uniform_parity_witness`, `Hypergraph.exists_takeAway_singleton_even_witness`, `Hypergraph.exists_takeAway_even_edges_sharpness_witness`

**Literature-linked results**

- *theorem, close match* — Hypergraph vertex-and-edge take-away games, well-foundedness, and parity formulas for Sprague-Grundy values on uniform and singleton hypergraphs (38 declarations; Fraenkel & Scheinerman 1991; Sprague 1935)

**Sources**: [Fraenkel & Scheinerman 1991](https://doi.org/10.1016/0166-218x(91)90041-t), *A deletion game on hypergraphs*; [Sprague 1935](https://openalex.org/W2508891437), *Über mathematische Kampfspiele*; [Berge 1989](https://doi.org/10.1016/s0924-6509(08)x7007-2), *Hypergraphs - Combinatorics of Finite Sets*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*


### Maximum Nim, Levine's Theorem, and Half-Pile Maximum Nim

`PaperLib.Combinatorics.ImpartialGame.MaxNim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/MaxNim.lean) · 17 public theorems · 4 definitions · 567 lines

This module develops the combinatorial game theory of **Maximum Nim** (`Digraph.maxNim f`) on `ℕ`, parametrized by a move-bound rule function `f : ℕ → ℕ` in which a legal move from a heap of size `x` removes `u` tokens satisfying `1 ≤ u ≤ min (f x) x` (landing at `x - u`), together with **Levine's Theorem** for sublinear rule functions and the complete `2`-adic Grundy classification of **Half-Pile Maximum Nim** (`Digraph.maxNimHalf`, where `f x = x / 2`):

1. **Maximum Nim game digraph (`Digraph.maxNim`)**:
- Definition `Digraph.maxNim` on `ℕ`, unfolding `Digraph.maxNim_def`, and `@[simp, grind =]` adjacency characterization `Digraph.maxNim_adj_iff`.
- Reverse-move well-foundedness `Digraph.maxNim_wellFounded_flip` via `id` potential, and out-local finiteness `Digraph.maxNim_isOutLocallyFinite` via `Set.Iio x`.
- Interval option characterization `Digraph.maxNim_adj_iff_sub_le` and terminal-position characterization `Digraph.maxNim_isSink_iff` under `∀ x, f x ≤ x`.
2. **Levine's Theorem for sublinear rule functions**:
- Under `f 0 = 0` and `f (m - 1) ≤ f m ≤ f (m - 1) + 1` for all `m ≥ 1`:
- rule self-bound `Digraph.maxNim_rule_le_self` (`f x ≤ x`);
- base value `Digraph.grundy_maxNim_zero` (`g 0 = 0`);
- upper bound `Digraph.grundy_maxNim_le` (`g x ≤ f x`);
- plateau recurrence `Digraph.grundy_maxNim_eq_of_eq` (`g x = g (x - f x - 1)` whenever `x ≥ 1` and `f x = f (x - 1)`);
- jump evaluation `Digraph.grundy_maxNim_eq_of_lt` (`g x = f x` whenever `x ≥ 1` and `f (x - 1) < f x`).
3. **Half-Pile Maximum Nim (`Digraph.maxNimHalf`)**:
- Definition `Digraph.maxNimHalf` for `f x = x / 2`, with `Digraph.maxNimHalf_def` and `@[simp, grind =]` characterization `Digraph.maxNimHalf_adj_iff`.
- Even-heap evaluation `Digraph.grundy_maxNimHalf_two_mul`, odd-heap evaluation `Digraph.grundy_maxNimHalf_two_pow_mul_sub_one`, and complete `2`-adic equivalence `Digraph.grundy_maxNimHalf_eq_iff`.
- Concrete Grundy, disjunctive-sum P/N-position, and sublinearity-sharpness witnesses in `Digraph.maxNimHalf_witness`.

**Main declarations**

- `Digraph.maxNim`, `Digraph.maxNim_def`, `Digraph.maxNim_adj_iff`, `Digraph.maxNim_wellFounded_flip`, `Digraph.maxNim_isOutLocallyFinite`, `Digraph.maxNim_adj_iff_sub_le`, `Digraph.maxNim_isSink_iff`
- `Digraph.maxNim_rule_le_self`, `Digraph.grundy_maxNim_zero`, `Digraph.grundy_maxNim_le`, `Digraph.grundy_maxNim_eq_of_eq`, `Digraph.grundy_maxNim_eq_of_lt`
- `Digraph.maxNimHalf`, `Digraph.maxNimHalf_def`, `Digraph.maxNimHalf_adj_iff`, `Digraph.grundy_maxNimHalf_two_mul`, `Digraph.grundy_maxNimHalf_two_pow_mul_sub_one`, `Digraph.grundy_maxNimHalf_eq_iff`, `Digraph.maxNimHalf_witness`

**Literature-linked results**

- *theorem, close match* — Position-dependent bounded-removal Maximum Nim and closed-form 2-adic ruler Grundy values of Half-Pile Maximum Nim (17 declarations; Guy & Smith 1956; Golomb 1966; Sprague 1935)

**Sources**: [Guy & Smith 1956](https://doi.org/10.1017/s0305004100031509), *The G-values of various games*; [Golomb 1966](https://doi.org/10.1016/s0021-9800(66)80016-9), *A mathematical investigation of games of “take-away”*; [Sprague 1935](https://openalex.org/W2508891437), *Über mathematische Kampfspiele*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*


### Stopped Game Digraphs and Impartial Misère-Play Kernels

`PaperLib.Combinatorics.ImpartialGame.Misere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/Misere.lean) · 32 public theorems · 3 definitions · 381 lines

This module develops the combinatorial theory of stopping a game digraph at a designated terminal vertex set (`Digraph.stopAt`) and the recursive P/N-position theory of impartial misère-play games (`Digraph.IsMiserePPosition`, `Digraph.IsMisereNPosition`) on directed graphs `G : Digraph V` with well-founded reverse move relation `WellFounded (flip G.Adj)`. All results are proved under standard Lean axioms:

1. **Stopping a game digraph at a terminal set (`Digraph.stopAt`)**:
- `Digraph.stopAt G T` removes all outgoing arcs from vertices in `T`, making every `s ∈ T` a sink while preserving the out-neighborhood of every `s ∉ T`;
- subdigraph bound `Digraph.stopAt_le`, boundary evaluations `Digraph.stopAt_empty` and `Digraph.stopAt_univ`, composition law `Digraph.stopAt_stopAt`, sink characterization `Digraph.isSink_stopAt_iff`, and preservation of reverse-move well-foundedness `Digraph.stopAt_wellFounded_flip` and out-local finiteness `Digraph.IsOutLocallyFinite.stopAt`.
2. **Impartial misère-play P-positions and N-positions**:
- `Digraph.IsMiserePPosition` and `Digraph.IsMisereNPosition`, where sinks are misère N-positions (since the previous player made the last move and lost) and non-sinks satisfy the standard negation recurrence;
- dichotomy `Digraph.isMisereNPosition_iff_not_isMiserePPosition` and sink/non-sink reductions (`Digraph.not_isMiserePPosition_of_isSink`, `Digraph.isMiserePPosition_iff_of_not_isSink`, `Digraph.isMisereNPosition_of_isSink`, `Digraph.isMisereNPosition_iff_of_not_isSink`).
3. **Misère Berge kernels, sink-deletion normal-play reduction, invariance, and single-heap Nim**:
- relative and global Berge-style kernel characterizations `Digraph.isMiserePPosition_iff_of_invariant` and `Digraph.isMiserePPosition_iff_of_kernel`;
- sink-deletion reduction `Digraph.isMiserePPosition_iff_isPPosition_induce` identifying misère P-positions at non-sinks of `G` with normal-play P-positions of the induced subdigraph on `{u : V | ¬ G.IsSink u}`;
- invariance under `Digraph.Iso` (`Digraph.Iso.isMiserePPosition_iff`, `Digraph.Iso.isMisereNPosition_iff`) and forward-invariant `Digraph.induce` (`Digraph.Induce.isMiserePPosition_iff`, `Digraph.Induce.isMisereNPosition_iff`);
- single-heap misère Nim evaluation `Digraph.isMiserePPosition_nimHeap_iff` (`n = 1` is the unique misère P-position of `Digraph.nimHeap`).

**Main declarations**

- `Digraph.stopAt`, `Digraph.stopAt_adj_iff`, `Digraph.stopAt_stopAt`, `Digraph.isSink_stopAt_iff`, `Digraph.stopAt_wellFounded_flip`, `Digraph.IsOutLocallyFinite.stopAt`
- `Digraph.IsMiserePPosition`, `Digraph.isMiserePPosition_iff`, `Digraph.IsMisereNPosition`, `Digraph.isMisereNPosition_iff`, `Digraph.isMisereNPosition_iff_not_isMiserePPosition`
- `Digraph.isMiserePPosition_iff_of_invariant`, `Digraph.isMiserePPosition_iff_of_kernel`, `Digraph.isMiserePPosition_iff_isPPosition_induce`
- `Digraph.Iso.isMiserePPosition_iff`, `Digraph.Iso.isMisereNPosition_iff`, `Digraph.Induce.isMiserePPosition_iff`, `Digraph.Induce.isMisereNPosition_iff`
- `Digraph.isMiserePPosition_nimHeap_iff`

**Literature-linked results**

- *theorem, exact match* — Stopped game digraphs, impartial misere-play P- and N-positions, sink-deletion reductions, and misere Nim (32 declarations; Plambeck & Siegel 2007; Gale & Neyman 1982; Bouton 1901)

**Sources**: [Plambeck & Siegel 2007](https://doi.org/10.1016/j.jcta.2007.07.008), *Misère quotients for impartial games*; [Gale & Neyman 1982](https://doi.org/10.1007/bf01771243), *Nim-type games*; [Bouton 1901](https://doi.org/10.2307/1967631), *Nim, A Game with a Complete Mathematical Theory*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Conway 2000](https://doi.org/10.1201/9781439864159), *On Numbers and Games*


### Misère Grundy Function, Conway Pairs, and Conway–Gurvich–Ho Classification

`PaperLib.Combinatorics.ImpartialGame.MisereGrundy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/MisereGrundy.lean) · 42 public theorems · 6 definitions · 841 lines

This module develops the misère Grundy function, Conway pairs, forward-closed induced subdigraph transfer, and the Conway–Gurvich–Ho (CGH) classification of impartial game digraphs `G : Digraph V` with well-founded reverse move relation `WellFounded (flip G.Adj)` and out-local finiteness `G.IsOutLocallyFinite`, extending `PaperLib.Combinatorics.ImpartialGame.Grundy` and `PaperLib.Combinatorics.ImpartialGame.Misere` under standard Lean axioms:

1. **Misère Grundy function**:
- `Digraph.misereGrundy` defined by well-founded recursion along reverse moves (`1` at sinks, and `mex` of option values at non-sinks), with `Digraph.misereGrundy_def`, `Digraph.misereGrundy_congr`, `Digraph.misereGrundy_eq_one_of_isSink`, `Digraph.misereGrundy_eq_mex_of_not_isSink`, `Digraph.misereGrundy_ne_of_adj`, `Digraph.exists_adj_misereGrundy_eq`, `Digraph.misereGrundy_eq_iff`, outcome bridges `Digraph.misereGrundy_eq_zero_iff_isMiserePPosition`, `Digraph.misereGrundy_ne_zero_iff_isMisereNPosition`, and `Digraph.misereGrundy_pos_iff_isMisereNPosition`, plus isomorphism invariance `Digraph.Iso.misereGrundy_eq`.
2. **Conway pairs and forward-closed induced transfer**:
- `Digraph.conwayPair s := (G.grundy hwf hfin s, G.misereGrundy hwf hfin s)` with `Digraph.conwayPair_def`, `Digraph.conwayPair_congr`, sink evaluation `Digraph.conwayPair_eq_of_isSink` (`(0, 1)`), and isomorphism invariance `Digraph.Iso.conwayPair_eq`;
- forward-closed induced subdigraph transfer `Digraph.Induce.grundy_eq`, `Digraph.Induce.misereGrundy_eq`, and `Digraph.Induce.conwayPair_eq` (taking the induced reverse well-foundedness and out-local finiteness proofs as explicit hypotheses, noting `Digraph.IsOutLocallyFinite.induce` from `PaperLib.Combinatorics.Digraph.Boundary`).
3. **Conway–Gurvich–Ho (CGH) classification and canonical examples**:
- `Digraph.IsForced`, `Digraph.IsMiserable`, `Digraph.IsPet`, and `Digraph.IsTame`, with definitional/characterization APIs, isomorphism invariance (`Digraph.Iso.isForced_iff`, `Digraph.Iso.isMiserable_iff`, `Digraph.Iso.isPet_iff`, `Digraph.Iso.isTame_iff`), and the hierarchy implications `Digraph.IsPet.isMiserable`, `Digraph.IsMiserable.isTame`, and `Digraph.IsPet.isTame`;
- explicit evaluation on the canonical Nim-heap digraph `Digraph.nimHeap` (`Digraph.misereGrundy_nimHeap`, `Digraph.conwayPair_nimHeap`, `Digraph.nimHeap_isForced`, `Digraph.nimHeap_isMiserable`, `Digraph.nimHeap_isPet`, `Digraph.nimHeap_isTame`) together with separating finite digraph witnesses on `Fin 4` and `Fin 5`.

**Main declarations**

- `Digraph.misereGrundy`, `Digraph.misereGrundy_def`, `Digraph.misereGrundy_eq_one_of_isSink`, `Digraph.misereGrundy_eq_mex_of_not_isSink`, `Digraph.misereGrundy_eq_iff`, `Digraph.misereGrundy_eq_zero_iff_isMiserePPosition`, `Digraph.misereGrundy_ne_zero_iff_isMisereNPosition`, `Digraph.misereGrundy_pos_iff_isMisereNPosition`, `Digraph.Iso.misereGrundy_eq`
- `Digraph.conwayPair`, `Digraph.conwayPair_def`, `Digraph.conwayPair_eq_of_isSink`, `Digraph.Iso.conwayPair_eq`
- `Digraph.Induce.grundy_eq`, `Digraph.Induce.misereGrundy_eq`, `Digraph.Induce.conwayPair_eq`
- `Digraph.IsForced`, `Digraph.IsMiserable`, `Digraph.IsPet`, `Digraph.IsTame`, `Digraph.IsPet.isMiserable`, `Digraph.IsMiserable.isTame`, `Digraph.IsPet.isTame`, `Digraph.Iso.isForced_iff`, `Digraph.Iso.isMiserable_iff`, `Digraph.Iso.isPet_iff`, `Digraph.Iso.isTame_iff`
- `Digraph.misereGrundy_nimHeap`, `Digraph.conwayPair_nimHeap`, `Digraph.nimHeap_isForced`, `Digraph.nimHeap_isMiserable`, `Digraph.nimHeap_isPet`, `Digraph.nimHeap_isTame`, `Digraph.exists_fin_four_isPet_and_not_isForced`, `Digraph.exists_fin_five_not_isTame`

**Literature-linked results**

- *theorem, close match* — Misere Grundy values, Conway normal/misere Grundy pairs, and forced, pet, miserable, and tame impartial games (42 declarations; Plambeck & Siegel 2007; Gale & Neyman 1982)

**Sources**: [Plambeck & Siegel 2007](https://doi.org/10.1016/j.jcta.2007.07.008), *Misère quotients for impartial games*; [Gale & Neyman 1982](https://doi.org/10.1007/bf01771243), *Nim-type games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Conway 2000](https://doi.org/10.1201/9781439864159), *On Numbers and Games*


### Multiset Disjunctive Sums, Plambeck–Siegel Misère Quotients, and Misère-Tame Games

`PaperLib.Combinatorics.ImpartialGame.MisereQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/MisereQuotient.lean) · 69 public theorems · 15 definitions · 1,300 lines

This module develops the multiset disjunctive-sum, algebraic quotient, and misère-tame theory of impartial games on directed graphs (`Digraph V`) under standard Lean axioms, building on `PaperLib.Combinatorics.ImpartialGame.Misere`, `PaperLib.Combinatorics.ImpartialGame.MisereGrundy`, and `PaperLib.Combinatorics.Digraph.Grundy`:

1. **Forward-closed induced subdigraph and misère existential helpers**: `Digraph.isMiserePPosition_iff_exists_and_forall`, `Digraph.Induce.isOutLocallyFinite`, and `Digraph.Induce.isSink_iff` (building on `Digraph.Induce.grundy_eq` from `PaperLib.Combinatorics.ImpartialGame.MisereGrundy`).
2. **Multiset disjunctive sums and Plambeck–Siegel misère quotients**: `Digraph.multisetSum` on `Multiset V` without `DecidableEq V`, preservation of reverse well-foundedness and out-local finiteness, bridges to `Digraph.piCartesianSum` via `Digraph.tupleToMultiset`, the misère congruence `Digraph.misereEquiv` / `Digraph.misereAddCon`, the commutative quotient monoid `Digraph.MisereQuotient` with `Digraph.toMisereQuotient`, `Digraph.posToMisereQuotient`, `Digraph.misereLossSet`, separability `Digraph.misereQuotient_eq_iff`, and the universal reduced bipartite monoid isomorphism `Digraph.MisereQuotient.mulEquivOfReduced`.
3. **Misère-tame games, Bouton's misère theorem, and Plambeck quotient finiteness**: `Digraph.IsMisereTame`, `Digraph.nimHeap_isMisereTame`, `Digraph.Induce.isMisereTame`, `Digraph.multisetGrundyXor`, `Digraph.grundy_multisetSum`, Bouton's misère theorem on heterogeneous tame `piCartesianSum` families and `G.multisetSum`, Plambeck's bounded tame quotient finiteness and `2 ^ k + 2` cardinality bound (`Digraph.finite_misereQuotient_of_isMisereTame`, `Digraph.card_misereQuotient_le_of_isMisereTame`), and concrete `Fin 4` witnesses (`Digraph.tameZeroOneDigraph` and Conway's fickle game `Digraph.fickleZeroTwoDigraph`).

**Main declarations**

- `Digraph.isMiserePPosition_iff_exists_and_forall`, `Digraph.Induce.isOutLocallyFinite`, `Digraph.Induce.isSink_iff`
- `Digraph.multisetSum`, `Digraph.multisetSum_adj_add_iff`, `Digraph.multisetSum_wellFounded_flip`, `Digraph.IsOutLocallyFinite.multisetSum`, `Digraph.tupleToMultiset`, `Digraph.piCartesianSum_grundy_fin`, `Digraph.piCartesianSum_isPPosition_iff_multisetSum`, `Digraph.piCartesianSum_isMiserePPosition_iff_multisetSum`
- `Digraph.misereEquiv`, `Digraph.misereAddCon`, `Digraph.MisereQuotient`, `Digraph.toMisereQuotient`, `Digraph.posToMisereQuotient`, `Digraph.misereLossSet`, `Digraph.misereQuotient_eq_iff`, `Digraph.MisereQuotient.mulEquivOfReduced`
- `Digraph.IsMisereTame`, `Digraph.nimHeap_isMisereTame`, `Digraph.Induce.isMisereTame`, `Digraph.multisetGrundyXor`, `Digraph.grundy_multisetSum`, `Digraph.piCartesianSum_isMiserePPosition_iff_of_isMisereTame`, `Digraph.multisetSum_isMiserePPosition_iff_of_isMisereTame`, `Digraph.finite_misereQuotient_of_isMisereTame`, `Digraph.card_misereQuotient_le_of_isMisereTame`, `Digraph.tameZeroOneDigraph`, `Digraph.fickleZeroTwoDigraph`, `Digraph.grundy_fickleZeroTwoDigraph`, `Digraph.fickleZeroTwoDigraph_refutes_tame_bouton`

**Literature-linked results**

- *theorem, exact match* — Plambeck-Siegel misere indistinguishability congruences, commutative misere quotient monoids, loss-set bipartitions, and tame vs fickle quotients (69 declarations; Plambeck & Siegel 2007)

**Sources**: [Plambeck & Siegel 2007](https://doi.org/10.1016/j.jcta.2007.07.008), *Misère quotients for impartial games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Albert, Nowakowski & Wolfe 2007](https://doi.org/10.1201/b10691), *Lessons in Play*


### Impartial Normal-Play Games, Height, P/N Classification, and Smith's Remoteness

`PaperLib.Combinatorics.ImpartialGame.Remoteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/Remoteness.lean) · 48 public theorems · 5 definitions · 827 lines

This module develops the combinatorial theory of impartial normal-play games directly on Mathlib's canonical directed-graph carrier `Digraph V`, where vertices represent game positions, directed arcs `G.Adj s t` represent legal moves (`s → t`), and sinks (`G.IsSink s`) represent terminal positions. A game digraph is well-founded in the reverse move relation (`WellFounded (flip G.Adj)`) and out-locally finite (`G.IsOutLocallyFinite`), a condition shown equivalent to directed acyclicity together with finiteness of the reachable subgraph from every position (and automatically satisfied by every finite acyclic digraph as well as every out-locally finite digraph admitting a strictly decreasing natural-number potential).

**Main declarations**

- `Digraph.IsAcyclic.wellFounded_flip`, `Digraph.wellFounded_flip_of_measure`, `Digraph.finite_reachable_of_wellFounded_flip`, `Digraph.wellFounded_flip_of_isAcyclic_finite_reachable`, `Digraph.isOutLocallyFinite_of_finite_reachable`
- `Digraph.height`, `Digraph.height_eq_zero_iff_isSink`, `Digraph.height_lt_of_adj`, `Digraph.Iso.height_eq`
- `Digraph.IsPPosition`, `Digraph.IsNPosition`, `Digraph.isPPosition_iff`, `Digraph.isNPosition_iff`, `Digraph.isNPosition_iff_not_isPPosition`
- `Digraph.remoteness`, `Digraph.remoteness_eq_zero_iff_isSink`, `Digraph.remoteness_eq_succ_min_even`, `Digraph.remoteness_eq_succ_max_of_forall_odd`, `Digraph.isPPosition_iff_even_remoteness`, `Digraph.isNPosition_iff_odd_remoteness`, `Digraph.remoteness_le_height`, `Digraph.IsRemotenessOptimal`, `Digraph.Iso.remoteness_eq`

**Literature-linked results**

- *theorem, exact match* — Well-founded out-locally finite game digraphs, longest-path height, normal-play P/N-positions, and Smith's remoteness function (48 declarations; Smith 1966; Sprague 1935)

**Sources**: [Smith 1966](https://doi.org/10.1016/s0021-9800(66)80005-4), *Graphs and composite games*; [Sprague 1935](https://openalex.org/W2508891437), *Über mathematische Kampfspiele*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berlekamp, Conway & Guy 2004](https://doi.org/10.1201/9780429487309), *Winning Ways for Your Mathematical Plays, Volume 4*


### Finite Subtraction Games, One-Time Pass Extensions, and the Reverse-Mex Property

`PaperLib.Combinatorics.ImpartialGame.Subtraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/Subtraction.lean) · 28 public theorems · 5 definitions · 593 lines

This module develops two canonical impartial game constructions on `Digraph` together with the reverse-mex property for heap-subtraction games, building on `PaperLib.Combinatorics.ImpartialGame.Grundy`:

1. **Finite subtraction game digraphs (`Digraph.subtraction`)**:
- For any finite subtraction set `S : Finset ℕ`, `Digraph.subtraction S : Digraph ℕ` has directed arcs `x → x - s` whenever `s ∈ S`, `0 < s`, and `s ≤ x`.
- Reverse-move well-foundedness (`Digraph.subtraction_wellFounded_flip`), out-local finiteness (`Digraph.subtraction_isOutLocallyFinite`), terminal sink characterization (`Digraph.subtraction_isSink_iff`), computable `Finset.mex` recurrence (`Digraph.grundy_subtraction_eq_mex`), and base value (`Digraph.grundy_subtraction_zero`).
2. **One-time pass extension (`Digraph.withPass`)**:
- For any game digraph `G : Digraph V` and pass-eligibility predicate `canPass : V → Prop`, `Digraph.withPass G canPass : Digraph (V × Bool)` augments `G` with a one-time pass bit `b : Bool` (`true` if pass available, `false` once spent), preserving reverse well-foundedness (`Digraph.withPass_wellFounded_flip`) and out-local finiteness (`Digraph.IsOutLocallyFinite.withPass`).
- Exact agreement with `G` after passing (`Digraph.grundy_withPass_false`, `Digraph.isPPosition_withPass_false_iff`), `Finset.mex` / `Nat.mex` recurrences for `(v, true)` (`Digraph.grundy_withPass_true_eq_mex_of_canPass`, `Digraph.grundy_withPass_true_eq_mex_of_not_canPass`, and specialized subtraction versions), and concrete non-vacuity and pass-sensitivity witnesses.
3. **Reverse-mex property (`Digraph.IsReverseMexAt`, `Digraph.IsReverseMexFrom`, `Digraph.IsReverseMex`)**:
- Forward-looking minimum-excluded-value equations `f x = mex {f (x + s) | s ∈ S, 0 < s}` at a position `x`, on a tail `[x₀, ∞)`, and globally on `ℕ`.

**Main declarations**

- `Digraph.subtraction`, `Digraph.subtraction_def`, `Digraph.subtraction_adj_iff`, `Digraph.subtraction_wellFounded_flip`, `Digraph.subtraction_isOutLocallyFinite`, `Digraph.subtraction_isSink_iff`, `Digraph.grundy_subtraction_eq_mex`, `Digraph.grundy_subtraction_zero`
- `Digraph.withPass`, `Digraph.withPass_def`, `Digraph.withPass_adj_iff`, `Digraph.withPass_adj_false_iff`, `Digraph.withPass_adj_true_iff`, `Digraph.withPass_wellFounded_flip`, `Digraph.IsOutLocallyFinite.withPass`, `Digraph.withPass_isSink_iff`, `Digraph.isPPosition_withPass_false_iff`, `Digraph.grundy_withPass_false`, `Digraph.grundy_withPass_true_eq_mex_of_canPass`, `Digraph.grundy_withPass_true_eq_mex_of_not_canPass`, `Digraph.grundy_subtraction_withPass_true_eq_mex_of_canPass`, `Digraph.grundy_subtraction_withPass_true_eq_mex_of_not_canPass`
- `Digraph.IsReverseMexAt`, `Digraph.isReverseMexAt_def`, `Digraph.isReverseMexAt_iff`, `Digraph.IsReverseMexFrom`, `Digraph.isReverseMexFrom_def`, `Digraph.isReverseMexFrom_iff`, `Digraph.IsReverseMex`, `Digraph.isReverseMex_def`, `Digraph.isReverseMex_iff`
- `Digraph.subtraction_withPass_witness`

**Literature-linked results**

- *theorem, close match* — Finite subtraction games, one-time pass extensions, and reverse-mex periodicity criteria (28 declarations; Guy & Smith 1956; Golomb 1966)

**Sources**: [Guy & Smith 1956](https://doi.org/10.1017/s0305004100031509), *The G-values of various games*; [Golomb 1966](https://doi.org/10.1016/s0021-9800(66)80016-9), *A mathematical investigation of games of “take-away”*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*


### Subtraction Games, Guy–Smith Ultimate Periodicity, and Contiguous Subtraction Quotients

`PaperLib.Combinatorics.ImpartialGame.SubtractionExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/SubtractionExt.lean) · 75 public theorems · 6 definitions · 1,096 lines

This module develops the combinatorial normal-play and misère-play theory of subtraction games on directed graphs (`Digraph`) under standard Lean axioms, building on `PaperLib.Combinatorics.ImpartialGame.Misere`, `PaperLib.Combinatorics.ImpartialGame.MisereQuotient`, and `PaperLib.Combinatorics.ImpartialGame.ChocolateBar`:

1. **Subtraction, bounded subtraction, and state-dependent subtraction game digraphs**: `Digraph.subtractionGame` on `ℕ` and `Digraph.boundedSubtractionGame` on `Fin (N + 1)` for an arbitrary step set `S : Set ℕ`, together with `Digraph.stateSubtractionGame` and `Digraph.boundedStateSubtractionGame` for a state-dependent step rule `S : ℕ → Set ℕ`; reverse-move well-foundedness, out-local finiteness, sink characterizations, forward-closure of `Set.Iic N`, explicit digraph isomorphisms `Digraph.boundedSubtractionGameIsoInduce` and `Digraph.boundedStateSubtractionGameIsoInduce` onto the induced subdigraphs on `Set.Iic N`, and exact transfer of `Digraph.grundy`, `Digraph.IsPPosition`, `Digraph.IsNPosition`, `Digraph.IsMiserePPosition`, `Digraph.IsMisereNPosition`, and `Digraph.IsMisereTame`.
2. **Guy–Smith ultimate periodicity of bounded subtraction games**: cardinality and upper-bound estimates `Digraph.subtractionGame_grundy_le_ncard_inter_Icc`, `Digraph.subtractionGame_grundy_le_of_bdd`, and `Digraph.subtractionGame_grundy_le_card_erase_zero`, and Guy–Smith ultimate periodicity of both normal-play Grundy values (`Digraph.exists_grundy_periodic_subtractionGame_of_bdd`) and misère P-positions (`Digraph.exists_isMiserePPosition_periodic_subtractionGame_of_bdd`), their common period (`Digraph.exists_grundy_and_isMiserePPosition_periodic_subtractionGame_of_bdd`), and `Finset ℕ` specializations via pigeonhole arguments on sliding `M`-windows.
3. **Contiguous subtraction games $S_m = \{1, \dots, m\}$ and non-contiguous misère benchmarks**: exact Grundy formula `r % (m + 1)` (`Digraph.subtractionGame_Icc_grundy`, `Digraph.boundedSubtractionGame_Icc_grundy`), move non-preservation and lower-residue reachability, normal-play P-position periodicity `r ≡ 0 [MOD m + 1]`, misère P-position periodicity `r ≡ 1 [MOD m + 1]` for `1 ≤ m`, misère-tameness (`Digraph.subtractionGame_Icc_isMisereTame`, `Digraph.boundedSubtractionGame_Icc_isMisereTame`), finiteness of Plambeck–Siegel misère quotients (`Digraph.finite_misereQuotient_subtractionGame_Icc`, `Digraph.finite_misereQuotient_boundedSubtractionGame_Icc`), and the non-contiguous `{1, 4}` misère P-position characterization `r % 5 = 1 ∨ r % 5 = 3` witnessing two losing residue classes per period.

**Main declarations**

- `Digraph.subtractionGame`, `Digraph.boundedSubtractionGame`, `Digraph.boundedSubtractionGameIsoInduce`, `Digraph.boundedSubtractionGame_grundy_eq`, `Digraph.boundedSubtractionGame_isPPosition_iff`, `Digraph.boundedSubtractionGame_isMiserePPosition_iff`, `Digraph.boundedSubtractionGame_isMisereTame_iff`
- `Digraph.stateSubtractionGame`, `Digraph.boundedStateSubtractionGame`, `Digraph.boundedStateSubtractionGameIsoInduce`, `Digraph.boundedStateSubtractionGame_grundy_eq`, `Digraph.boundedStateSubtractionGame_isPPosition_iff`, `Digraph.boundedStateSubtractionGame_isMiserePPosition_iff`
- `Digraph.subtractionGame_grundy_le_ncard_inter_Icc`, `Digraph.subtractionGame_grundy_le_of_bdd`, `Digraph.subtractionGame_grundy_le_card_erase_zero`, `Digraph.exists_grundy_periodic_subtractionGame_of_bdd`, `Digraph.exists_isMiserePPosition_periodic_subtractionGame_of_bdd`, `Digraph.exists_grundy_and_isMiserePPosition_periodic_subtractionGame_of_bdd`, `Digraph.exists_grundy_periodic_subtractionGame_finset`, `Digraph.exists_isMiserePPosition_periodic_subtractionGame_finset`
- `Digraph.subtractionGame_Icc_grundy`, `Digraph.boundedSubtractionGame_Icc_grundy`, `Digraph.subtractionGame_Icc_isPPosition_iff`, `Digraph.subtractionGame_Icc_isSink_iff`, `Digraph.boundedSubtractionGame_Icc_isPPosition_iff`, `Digraph.subtractionGame_Icc_isMiserePPosition_iff`, `Digraph.boundedSubtractionGame_Icc_isMiserePPosition_iff`, `Digraph.subtractionGame_Icc_isMisereTame`, `Digraph.boundedSubtractionGame_Icc_isMisereTame`, `Digraph.finite_misereQuotient_subtractionGame_Icc`, `Digraph.finite_misereQuotient_boundedSubtractionGame_Icc`, `Digraph.subtractionGame_pair_one_four_isMiserePPosition_iff`

**Literature-linked results**

- *theorem, exact match* — Guy-Smith ultimate periodicity of finite subtraction games and finite misere quotients of contiguous subtraction sets (75 declarations; Guy & Smith 1956; Plambeck & Siegel 2007; Golomb 1966)

**Sources**: [Guy & Smith 1956](https://doi.org/10.1017/s0305004100031509), *The G-values of various games*; [Plambeck & Siegel 2007](https://doi.org/10.1016/j.jcta.2007.07.008), *Misère quotients for impartial games*; [Golomb 1966](https://doi.org/10.1016/s0021-9800(66)80016-9), *A mathematical investigation of games of “take-away”*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*


### Vector Games, Two-Move Subtraction Periodicity, Dilation, and Partial-Function Nim-Periodicity

`PaperLib.Combinatorics.ImpartialGame.VectorSubtraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/VectorSubtraction.lean) · 43 public theorems · 14 definitions · 1,055 lines

This module develops the general combinatorial game theory of finite-dimensional vector games, two-dimensional transfer games, block dilations, two-move vector subtraction periodicity, and generalized Nim-periodicity for impartial rulesets defined by partial functions on `Digraph`:

1. **Vector games (`Digraph.vectorGame`)**:
- `Digraph.vectorGame S` on `Fin n → ℕ` for any move set `S : Set (Fin n → ℤ)`, with out-local finiteness for finite `S` (`Digraph.vectorGame_isOutLocallyFinite`), `Digraph.IsVectorSubtractionSet`, and coordinate-sum well-foundedness (`Digraph.vectorGame_wellFounded_flip_of_subtraction`).
2. **Two-dimensional vector games and transfer games (`Digraph.vectorGame2D`)**:
- `Digraph.vectorGame2D S` on `ℕ × ℕ` for `S : Set (ℤ × ℤ)`, `Digraph.IsVectorTransferSet2D` with lexicographic well-foundedness (`Digraph.vectorGame2D_wellFounded_flip`), out-local finiteness (`Digraph.vectorGame2D_isOutLocallyFinite`), and explicit isomorphism `Digraph.vectorGame2DIso` with `Digraph.vectorGame` at dimension `2`.
3. **Dilation of two-dimensional vector games**:
- `Digraph.dilateSet2D` scaling move vectors by `(m, n)` (`0 < m`, `0 < n`), preserving well-foundedness and out-local finiteness, with the block-copy Grundy theorem `Digraph.grundy_vectorGame2D_dilate` and period-scaling corollaries for pure and eventual horizontal and vertical periods.
4. **Two-move vector subtraction periodicity**:
- `Digraph.twoMoveSubSet` for `{-u, -v}` (`u ≠ 0`, `v ≠ 0`) on `Fin n → ℕ`, proving Grundy periodicity `Digraph.grundy_vectorGame_twoMove_periodic` in direction `u + v` and P-position periodicity `Digraph.isPPosition_vectorGame_twoMove_periodic` (Larsson–Saha–Yokoo 2024).
5. **Partial-function rulesets and generalized Nim-periodicity**:
- `Digraph.ofPartialFns` on arbitrary `V : Type*`, `Digraph.IsNimPeriodicIn`, the commuting domain-equivalence criterion `Digraph.isNimPeriodicIn_of_commute`, and the sharp Grundy upper bound `Digraph.grundy_ofPartialFns_le_of_nimPeriodic`.

**Main declarations**

- `Digraph.vectorGame`, `Digraph.IsVectorSubtractionSet`, `Digraph.vectorGame_isOutLocallyFinite`, `Digraph.vectorGame_wellFounded_flip_of_subtraction`
- `Digraph.vectorGame2D`, `Digraph.IsVectorTransferSet2D`, `Digraph.vectorGame2DIso`, `Digraph.vectorGame2D_isOutLocallyFinite`, `Digraph.vectorGame2D_wellFounded_flip`
- `Digraph.dilateSet2D`, `Digraph.grundy_vectorGame2D_dilate`, `Digraph.HasHorizPeriod`, `Digraph.HasEventualHorizPeriod`
- `Digraph.twoMoveSubSet`, `Digraph.grundy_vectorGame_twoMove_periodic`, `Digraph.isPPosition_vectorGame_twoMove_periodic`
- `Digraph.ofPartialFns`, `Digraph.IsNimPeriodicIn`, `Digraph.isNimPeriodicIn_of_commute`, `Digraph.grundy_ofPartialFns_le_of_nimPeriodic`

**Literature-linked results**

- *theorem, close match* — Multidimensional vector subtraction games on N^n, horizontal/vertical Grundy periodicity, dilations, and Nim-periodic partial-function games (43 declarations; Duchêne & Rigo 2010; Golomb 1966; Guy & Smith 1956)

**Sources**: [Duchêne & Rigo 2010](https://doi.org/10.1016/j.tcs.2010.05.007), *Invariant games*; [Golomb 1966](https://doi.org/10.1016/s0021-9800(66)80016-9), *A mathematical investigation of games of “take-away”*; [Guy & Smith 1956](https://doi.org/10.1017/s0305004100031509), *The G-values of various games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*


### Wythoff's Game, Golden-Ratio Beatty Sequences, and P-Position Characterization

`PaperLib.Combinatorics.ImpartialGame.Wythoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/Wythoff.lean) · 44 public theorems · 8 definitions · 596 lines

This module develops the classical combinatorial game theory of Wythoff's game (W. A. Wythoff, *Nieuw Arch. Wiskd.* (2) 7 (1907), 199–202) on the two-heap position digraph `Digraph.wythoff : Digraph (ℕ × ℕ)` under standard Lean axioms:

1. **Queen-move sets and the Wythoff game digraph**:
- Horizontal, vertical, and equal-step diagonal move sets `Digraph.wythoffHorizMoves`, `Digraph.wythoffVertMoves`, and `Digraph.wythoffDiagMoves` on `ℕ × ℕ`, with subtraction characterization `Digraph.mem_wythoffDiagMoves_iff_sub`, boundary characterization `Digraph.wythoffDiagMoves_eq_empty_iff`, and transitivity `Digraph.wythoffDiagMoves_trans`.
- The game digraph `Digraph.wythoff`, coordinate-swap automorphism `Digraph.wythoffSwapIso`, strictly decreasing heap-sum potential `Digraph.add_lt_add_of_wythoff_adj`, reverse well-foundedness `Digraph.wythoff_wellFounded_flip`, out-local finiteness `Digraph.wythoff_isOutLocallyFinite`, and unique terminal sink `(0, 0)` (`Digraph.isSink_wythoff_iff`).
2. **Lower and upper Wythoff Beatty sequences**:
- `Digraph.wythoffLower` ($\lfloor n \varphi \rfloor_+$) and `Digraph.wythoffUpper` ($\lfloor n (\varphi + 1) \rfloor_+$), bridged to Fraenkel's $a = 1$ pair (`Digraph.wythoffLower_eq_fraenkelAlpha`, `Digraph.wythoffUpper_eq_fraenkelBeta`), shift identity `Digraph.wythoffUpper_eq_add`, difference `Digraph.wythoffUpper_sub_wythoffLower`, strict monotonicity, Rayleigh partition on `ℕ` (`Digraph.wythoffLower_pos_disjoint_wythoffUpper_pos`, `Digraph.wythoffLower_pos_union_wythoffUpper_pos`, `Digraph.range_wythoffLower_union_range_wythoffUpper`, `Digraph.range_wythoffLower_inter_range_wythoffUpper`), consecutive step differences (`{1, 2}`, `{3, 4}`, `{2, 3}`), and initial values for $n = 0, \dots, 5$.
3. **Wythoff's 1907 P-position theorem**:
- Cold-position set `Digraph.wythoffPairs`, coordinate-swap invariance `Digraph.swap_mem_wythoffPairs_iff`, internal stability `Digraph.wythoffPairs_internal_stability`, external domination `Digraph.wythoffPairs_external_domination`, and Berge-kernel characterizations of `Digraph.IsPPosition` (`Digraph.isPPosition_wythoff_iff`) and Grundy value zero (`Digraph.grundy_wythoff_eq_zero_iff`).

**Main declarations**

- `Digraph.wythoffHorizMoves`, `Digraph.wythoffVertMoves`, `Digraph.wythoffDiagMoves`
- `Digraph.wythoff`, `Digraph.wythoffSwapIso`, `Digraph.wythoff_wellFounded_flip`, `Digraph.wythoff_isOutLocallyFinite`, `Digraph.isSink_wythoff_iff`
- `Digraph.wythoffLower`, `Digraph.wythoffUpper`, `Digraph.wythoffUpper_eq_add`, `Digraph.wythoffLower_pos_disjoint_wythoffUpper_pos`, `Digraph.wythoffLower_pos_union_wythoffUpper_pos`, `Digraph.wythoffLower_succ_sub`, `Digraph.wythoffLower_add_two_sub`, `Digraph.wythoffUpper_succ_sub`
- `Digraph.wythoffPairs`, `Digraph.wythoffPairs_internal_stability`, `Digraph.wythoffPairs_external_domination`, `Digraph.isPPosition_wythoff_iff`, `Digraph.grundy_wythoff_eq_zero_iff`

**Literature-linked results**

- *theorem, exact match* — Wythoff's queen/two-heap game and golden-ratio Beatty sequence characterization of cold P-positions (44 declarations; Fraenkel 1982; Fraenkel 1984; Duchêne, Fraenkel, Nowakowski & Rigo 2009)

**Sources**: [Fraenkel 1982](https://doi.org/10.1080/00029890.1982.11995454), *How to Beat Your Wythoff Games' Opponent on Three Fronts*; [Fraenkel 1984](https://doi.org/10.1016/0304-3975(84)90012-4), *Wythoff games, continued fractions, cedar trees and Fibonacci searches*; [Duchêne, Fraenkel, Nowakowski & Rigo 2009](https://doi.org/10.1016/j.jcta.2009.07.010), *Extensions and restrictions of Wythoff's game preserving its P positions*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Berlekamp, Conway & Guy 2018](https://doi.org/10.1201/9780429487330), *Winning Ways for Your Mathematical Plays*


### Yamasaki's Phase Theory and Universal Admissibility for Impartial Misère Games

`PaperLib.Combinatorics.ImpartialGame.Yamasaki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/Yamasaki.lean) · 25 public theorems · 8 definitions · 1,087 lines

This module develops Yohei Yamasaki's theory of final and normal phases, misère admissibility, and universal misère admissibility for impartial game digraphs `G : Digraph V` with well-founded reverse move relation `WellFounded (flip G.Adj)` and out-local finiteness `G.IsOutLocallyFinite`, proved entirely under standard Lean axioms:

1. **Final and normal phases (`Digraph.IsFinalPhase`, `Digraph.IsNormalPhase`)**:
- Well-founded recursion splitting positions with Grundy value `0` or `1` into final phase (sinks, non-sink `g = 0` positions admitting a final `g = 1` option, and `g = 1` positions whose `g = 0` options are all final) versus normal phase (all remaining positions, including all `g > 1`).
2. **Misère admissibility and universal misère admissibility**:
- `Digraph.IsMisereAdmissible`: every `g > 1` position admits either a normal `g = 0` option or a final `g = 1` option.
- `Digraph.IsUniversallyMisereAdmissible`: Yamasaki's three conditions (coherence of normal `g = 1` and final `g = 0` transitions, plus matching-phase `{0, 1}` option pairs from every `g > 1` position).
- Every universally misère-admissible digraph is misère-admissible; sufficient criterion from every non-sink `g = 0` position admitting a `g = 1` option.
3. **Misère P-position characterization and disjunctive sum preservation**:
- `Digraph.isMiserePPosition_iff_of_isMisereAdmissible`: in any misère-admissible digraph, misère P-positions are exactly normal `g = 0` positions together with final `g = 1` positions.
- `Digraph.isFinalPhase_cartSum_iff` and `Digraph.IsUniversallyMisereAdmissible.cartSum`: the disjunctive sum `G.cartSum H` of universally misère-admissible digraphs is universally misère-admissible, with final phase characterized componentwise.
4. **Infinite-carrier Nim-heap instance and finite counterexamples**:
- `Digraph.isFinalPhase_nimHeap_iff`, `Digraph.isUniversallyMisereAdmissible_nimHeap`, and finite separating witnesses `Digraph.exists_fin_five_isMisereAdmissible_not_universal` and `Digraph.exists_fin_six_not_isMisereAdmissible`.

**Main declarations**

- `Digraph.IsFinalPhase`, `Digraph.IsNormalPhase`, `Digraph.grundy_le_one_of_isFinalPhase`
- `Digraph.IsMisereAdmissible`, `Digraph.IsUniversallyMisereAdmissible`
- `Digraph.IsUniversallyMisereAdmissible.isMisereAdmissible`, `Digraph.isFinalPhase_of_forall_grundy_eq_zero`, `Digraph.IsMisereAdmissible.isUniversallyMisereAdmissible_of_forall_grundy_eq_zero`
- `Digraph.isMiserePPosition_iff_of_isMisereAdmissible`
- `Digraph.isFinalPhase_cartSum_iff`, `Digraph.IsUniversallyMisereAdmissible.cartSum`
- `Digraph.isFinalPhase_nimHeap_iff`, `Digraph.isUniversallyMisereAdmissible_nimHeap`, `Digraph.isMisereAdmissible_nimHeap`
- `Digraph.exists_fin_five_isMisereAdmissible_not_universal`, `Digraph.exists_fin_six_not_isMisereAdmissible`

**Literature-linked results**

- *theorem, exact match* — Yamasaki's final/normal phase partition, misere admissibility, and closure of universally misere-admissible games under disjunctive sums (25 declarations; Gale & Neyman 1982; Plambeck & Siegel 2007)

**Sources**: [Gale & Neyman 1982](https://doi.org/10.1007/bf01771243), *Nim-type games*; [Plambeck & Siegel 2007](https://doi.org/10.1016/j.jcta.2007.07.008), *Misère quotients for impartial games*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Conway 2000](https://doi.org/10.1201/9781439864159), *On Numbers and Games*


### The Zeckendorf Game

`PaperLib.Combinatorics.ImpartialGame.ZeckendorfGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ImpartialGame/ZeckendorfGame.lean) · 74 public theorems · 12 definitions · 1,063 lines

Flags: 1 formalization caveat

This module formalizes the classical Zeckendorf Game of Baird-Smith, Epstein, Flint, and Miller (2020) as an impartial normal-play game on the directed graph `Digraph.zeckendorfDigraph` whose vertices are finitely supported board configurations `b : ℕ →₀ ℕ`, where column `i : ℕ` carries Fibonacci weight `Nat.fib (i + 2)` (`F_2 = 1`, `F_3 = 2`, `F_4 = 3`, `F_5 = 5`, ...).

**Main declarations**

- `Digraph.zeckendorfWeight`, `Digraph.zeckendorfPieces`, `Digraph.zeckendorfQuadMoment`, `Digraph.zeckendorfQuadMoment_le_sq_zeckendorfWeight`
- `Digraph.zeckendorfListToBoard`, `Digraph.zeckendorfBoard`, `Digraph.zeckendorfBoard_eq_zeckendorfListToBoard`, `Digraph.zeckendorfBoard_apply`, `Digraph.zeckendorfWeight_zeckendorfBoard`, `Digraph.zeckendorfBoard_injective`
- `Digraph.ZeckendorfMove`, `Digraph.zeckendorfMove_iff`, `Digraph.zeckendorfDigraph`
- `Digraph.zeckendorfWeight_eq_of_adj`, `Digraph.zeckendorfPieces_le_of_adj`, `Digraph.zeckendorfQuadMoment_lt_of_adj`, `Digraph.zeckendorfDigraph_wellFounded_flip`, `Digraph.zeckendorfDigraph_isOutLocallyFinite`, `Digraph.zeckendorfDigraph_height_single_zero_le`
- `Digraph.zeckendorfDigraph_isSink_iff`, `Digraph.zeckendorfDigraph_isSink_iff_eq_zeckendorfBoard`, `Digraph.zeckendorfDigraph_terminal_eq_zeckendorfBoard`, `Digraph.zeckendorfBoardEquiv`, `Digraph.sinkBoardEquivZeckendorfRep`, `Digraph.sinkBoardEquivZeckendorfRep_trans_symm`, `Digraph.zeckendorfBoard_lex_iff_lt`
- `Digraph.zeckendorfDigraph_single_zero_isPPosition_iff`, `Digraph.zeckendorfDigraph_single_zero_two_isNPosition`, `Digraph.zeckendorfDigraph_single_zero_isNPosition_iff`, `Digraph.zeckendorfDigraph_even_remoteness_single_zero_iff`
- `Digraph.zeckendorfPGame`, `Digraph.instIsImpartialZeckendorfPGame`, `Digraph.isShort_zeckendorfPGame`, `Digraph.zeckendorfPGame_equiv_zero_iff_isPPosition`, `Digraph.zeckendorfPGame_fuzzy_zero_iff_isNPosition`, `Digraph.zeckendorfPGame_single_zero_equiv_zero_iff`, `Digraph.zeckendorfPGame_single_zero_fuzzy_zero_iff`, `Digraph.zeckendorfPGame_equiv_nim_grundy`
- `Digraph.zeckendorfOutcome`, `Digraph.zeckendorfOutcome_eq_P_iff_isPPosition`, `Digraph.zeckendorfOutcome_single_zero_eq_P_iff`

**Literature-linked results**

- *theorem, close match* — Impartial Zeckendorf game on Fibonacci boards, monovariant termination at the unique Zeckendorf representation, and normal-play outcome analysis (74 declarations; Brown 1964; Fraenkel 1985; Koloğlu, Kopp, Miller & Wang 2011; Sprague 1935)

**Sources**: [Brown 1964](https://doi.org/10.1080/00150517.1964.12431482), *Zeckendorf’s Theorem and Some Applications*; [Fraenkel 1985](https://doi.org/10.1080/00029890.1985.11971550), *Systems of Numeration*; [Koloğlu, Kopp, Miller & Wang 2011](https://doi.org/10.1080/00150517.2011.12428056), *On the Number of Summands in Zeckendorf Decompositions*; [Sprague 1935](https://openalex.org/W2508891437), *Über mathematische Kampfspiele*; [Siegel 2013](https://doi.org/10.1090/gsm/146), *Combinatorial Game Theory*; [Albert, Nowakowski & Wolfe 2007](https://doi.org/10.1201/b10691), *Lessons in Play*


