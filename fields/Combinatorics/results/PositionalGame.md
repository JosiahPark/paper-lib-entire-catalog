# Positional Game

Area `PaperLib.Combinatorics.PositionalGame` of DeepMind's PaperLib: 19 modules, 790 public theorems, 130 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Achievement` | 58 | Maker–Maker (Achievement) Positional Games |
| `AvoiderEnforcer` | 38 | Avoider–Enforcer and Subset Avoider–Enforcer Positional Games |
| `AvoiderEnforcerMonotonicity` | 30 | Monotonicity and Precedence Restriction for Subset Avoider–Enforcer Games |
| `BeckPegdenVijay` | 8 | The Beck–Pegden–Vijay Exponential Lower Bound for Geometric Hales–Jewett Numbers |
| `BiasedAchievement` | 80 | `(p, q)`-Biased Achievement Positional Games and Graph Achievement Numbers |
| `BiasedCriteria` | 8 | Potential and Pair-Degree Winning Criteria for Biased Maker–Breaker Games |
| `BiasedMakerBreaker` | 44 | Biased Maker–Breaker Positional Games |
| `ConstructorBlocker` | 31 | Constructor–Blocker Positional Games |
| `DiscrepancyGame` | 34 | Positional Discrepancy Games |
| `Duration` | 85 | Bounded-Round Determinacy and Game Duration for Picker–Chooser Games |
| `GeometricLine` | 65 | Geometric Lines, Halving Colorings, and Multidimensional Tic-Tac-Toe |
| `HypergraphMakerBreaker` | 45 | Maker–Breaker Positional Games on Hypergraphs |
| `MakerBreaker` | 57 | Maker–Breaker Positional Games |
| `MakerBreakerMinimax` | 26 | Recursive Minimax Objective Values for Terminal Maker–Breaker Games |
| `PassMakerBreaker` | 51 | Terminal-Evaluation and Pass-Once Maker–Breaker Positional Games |
| `PickerChooser` | 52 | Picker–Chooser (Waiter–Client) Positional Games |
| `ScoringGame` | 19 | Maker–Breaker Scoring Positional Games |
| `TurnBiasedGame` | 52 | Biased Maker–Breaker Positional Games |
| `TurnBiasedThreshold` | 7 | Breaker Threshold Biases for Turn-Parameterized Maker–Breaker Games |

### Maker–Maker (Achievement) Positional Games

`PaperLib.Combinatorics.PositionalGame.Achievement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/Achievement.lean) · 58 public theorems · 4 definitions · 981 lines

General theory of strong (Maker–Maker / achievement) positional games played on a finite board $B \subseteq X$ with winning family $\mathcal{F} \subseteq \mathcal{P}(X)$. Two players alternate claiming unclaimed elements of $B \setminus (A \cup C)$, where $A$ is the current mover's stone set and $C$ is the opponent's stone set; the first player whose stone set belongs to $\mathcal{F}$ wins immediately, and a full board with no winner is a draw.

**Main declarations**

- `Combinatorics.MoverWins`, `Combinatorics.OpponentWins`, `Combinatorics.OpponentDraws`, `Combinatorics.MoverDraws`, `Combinatorics.MoverWins.nonempty_sdiff`, `Combinatorics.OpponentWins.nonempty_sdiff`, `Combinatorics.moverWins_iff`, `Combinatorics.opponentWins_iff`, `Combinatorics.opponentDraws_iff`, `Combinatorics.moverDraws_def`, `Combinatorics.moverDraws_iff`, `Combinatorics.opponentDraws_iff_moverDraws`, `Combinatorics.OpponentDraws.of_step`, `Combinatorics.OpponentDraws.full`, `Combinatorics.MoverDraws.full`, `Combinatorics.MoverDraws.now`, `Combinatorics.MoverDraws.step`
- `Combinatorics.MoverWins.insert_left_or`, `Combinatorics.MoverWins.insert_left`, `Combinatorics.MoverWins.of_opponentWins_empty`, `Combinatorics.not_opponentWins_empty`
- `Combinatorics.MoverWins.not_opponentDraws`, `Combinatorics.MoverWins.not_opponentWins`, `Combinatorics.OpponentWins.not_moverDraws`, `Combinatorics.moverWins_or_opponentDraws`, `Combinatorics.opponentWins_or_moverDraws`, `Combinatorics.opponentDraws_iff_not_moverWins`, `Combinatorics.moverDraws_iff_not_opponentWins`, `Combinatorics.MoverWins.moverDraws`, `Combinatorics.OpponentWins.opponentDraws`, `Combinatorics.moverDraws_empty`, `Combinatorics.moverWins_or_opponentDraws_empty`
- `Combinatorics.MoverWins.map`, `Combinatorics.OpponentWins.map`, `Combinatorics.OpponentDraws.map`, `Combinatorics.MoverDraws.map`, `Combinatorics.moverWins_map_iff_of_subset`, `Combinatorics.opponentWins_map_iff_of_subset`, `Combinatorics.opponentDraws_map_iff_of_subset`, `Combinatorics.moverDraws_map_iff_of_subset`, `Combinatorics.moverWins_map_iff`, `Combinatorics.opponentWins_map_iff`, `Combinatorics.opponentDraws_map_iff`, `Combinatorics.moverDraws_map_iff`, `Combinatorics.moverWins_map_preimage_iff`, `Combinatorics.opponentWins_map_preimage_iff`, `Combinatorics.opponentDraws_map_preimage_iff`, `Combinatorics.moverDraws_map_preimage_iff`, `Combinatorics.moverWins_map_perm_iff`, `Combinatorics.opponentWins_map_perm_iff`, `Combinatorics.opponentDraws_map_perm_iff`, `Combinatorics.moverDraws_map_perm_iff`
- `Combinatorics.opponentDraws_of_pairing`, `Combinatorics.opponentDraws_empty_of_pairing`
- `Combinatorics.exists_moverWins_fin_two`, `Combinatorics.exists_not_moverWins_fin_two`, `Combinatorics.exists_opponentDraws_fin_two`, `Combinatorics.exists_not_opponentDraws_fin_two`

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*


### Avoider–Enforcer and Subset Avoider–Enforcer Positional Games

`PaperLib.Combinatorics.PositionalGame.AvoiderEnforcer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/AvoiderEnforcer.lean) · 38 public theorems · 9 definitions · 790 lines

General theory of alternating-move Avoider–Enforcer and Subset Avoider–Enforcer positional games played on a finite board $B \subseteq X$ with a losing predicate $\mathrm{Loses}$ on Avoider's stone set and a Boolean turn flag (`true` = Avoider to move, `false` = Enforcer to move). Both players alternate claiming unclaimed elements of $B \setminus (A \cup E)$ until the board is full, and Avoider wins iff Avoider's final stone set does not satisfy $\mathrm{Loses}$.

**Main declarations**

- `Combinatorics.AvoiderWinsFrom`, `Combinatorics.EnforcerWinsFrom`, `Combinatorics.AvoiderWins`, `Combinatorics.EnforcerWins`, `Combinatorics.avoiderWins_def`, `Combinatorics.enforcerWins_def`, `Combinatorics.avoiderWinsFrom_terminal_iff`, `Combinatorics.avoiderWinsFrom_true_iff`, `Combinatorics.avoiderWinsFrom_false_iff`, `Combinatorics.enforcerWinsFrom_terminal_iff`, `Combinatorics.enforcerWinsFrom_true_iff`, `Combinatorics.enforcerWinsFrom_false_iff`, `Combinatorics.AvoiderWinsFrom.nonempty_sdiff_of_true`, `Combinatorics.EnforcerWinsFrom.nonempty_sdiff_of_false`
- `Combinatorics.enforcerWinsFrom_iff_not_avoiderWinsFrom`, `Combinatorics.avoiderWinsFrom_iff_not_enforcerWinsFrom`, `Combinatorics.enforcerWins_iff_not_avoiderWins`, `Combinatorics.avoiderWins_iff_not_enforcerWins`
- `Combinatorics.AvoiderWinsFrom.anti_loses`, `Combinatorics.AvoiderWins.anti_loses`, `Combinatorics.AvoiderWinsFrom.anti_avoider_stones`, `Combinatorics.avoiderWinsFrom_map_iff`, `Combinatorics.avoiderWins_map_iff`, `Combinatorics.avoiderWinsFrom_of_sim`
- `Combinatorics.StrictAvoiderLoses`, `Combinatorics.SubsetAvoiderLoses`, `Combinatorics.strictToSubsetFamily`, `Combinatorics.subsetAvoiderLoses_strictToSubsetFamily_iff`, `Combinatorics.avoiderWinsFrom_strictToSubsetFamily_iff`, `Combinatorics.avoiderWins_strictToSubsetFamily_iff`
- `Combinatorics.avoiderWins_insert_dummy_iff`, `Combinatorics.avoiderWins_subset_insert_dummy_iff`
- `Combinatorics.inducedSubsetFamilyRaw`, `Combinatorics.inducedSubsetFamily`, `Combinatorics.subsetAvoiderLoses_inducedSubsetFamilyRaw_iff`, `Combinatorics.subsetAvoiderLoses_inducedSubsetFamily_iff`, `Combinatorics.avoiderWinsFrom_iff_inducedSubsetFamily`
- `Combinatorics.exists_avoiderWins_fin_two`, `Combinatorics.exists_not_avoiderWins_fin_two`

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Hefetz, Krivelevich & Szabó 2006](https://doi.org/10.1016/j.jcta.2006.10.001), *Avoider–Enforcer games*; [Hefetz, Krivelevich, Stojaković & Szabó 2009](https://doi.org/10.1016/j.jcta.2009.05.001), *Avoider–Enforcer: The rules of the game*; [Hefetz, Krivelevich, Stojaković & Szabó 2009](https://doi.org/10.1007/s00373-009-0870-8), *Fast Winning Strategies in Avoider-Enforcer Games*


### Monotonicity and Precedence Restriction for Subset Avoider–Enforcer Games

`PaperLib.Combinatorics.PositionalGame.AvoiderEnforcerMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/AvoiderEnforcerMonotonicity.lean) · 30 public theorems · 8 definitions · 739 lines

Hypergraph dominance monotonicity, one-step vertex dominance preferences, and strategy-restriction equivalence for precedence-restricted alternating Subset Avoider–Enforcer games on a finite board.

**Main declarations**

- `Combinatorics.SubsetGameDominates`, `Combinatorics.subsetGameDominates_def`, `Combinatorics.subsetGameDominates_iff`, `Combinatorics.subsetAvoiderLoses_of_subsetGameDominates`, `Combinatorics.avoiderWinsFrom_of_subsetGameDominates`, `Combinatorics.avoiderWins_of_subsetGameDominates`
- `Combinatorics.vertexLosingPairs`, `Combinatorics.vertexLosingPairs_def`, `Combinatorics.mem_vertexLosingPairs_iff`, `Combinatorics.SubsetVertexDominates`, `Combinatorics.subsetVertexDominates_def`, `Combinatorics.subsetVertexDominates_iff`, `Combinatorics.subsetVertexDominates_inducedSubsetFamilyRaw`, `Combinatorics.avoiderWinsFrom_of_subsetVertexDominates`, `Combinatorics.enforcerWinsFrom_of_subsetVertexDominates`
- `Combinatorics.legalMoves`, `Combinatorics.legalMoves_def`, `Combinatorics.mem_legalMoves_iff`, `Combinatorics.legalMoves_subset`, `Combinatorics.nonempty_legalMoves_of_nonempty`, `Combinatorics.RestrictedAvoiderWinsFrom`, `Combinatorics.RestrictedEnforcerWinsFrom`, `Combinatorics.RestrictedAvoiderWins`, `Combinatorics.RestrictedEnforcerWins`, `Combinatorics.restrictedAvoiderWins_def`, `Combinatorics.restrictedEnforcerWins_def`, `Combinatorics.restrictedAvoiderWinsFrom_terminal_iff`, `Combinatorics.restrictedAvoiderWinsFrom_true_iff`, `Combinatorics.restrictedAvoiderWinsFrom_false_iff`, `Combinatorics.restrictedEnforcerWinsFrom_terminal_iff`, `Combinatorics.restrictedEnforcerWinsFrom_true_iff`, `Combinatorics.restrictedEnforcerWinsFrom_false_iff`, `Combinatorics.restrictedEnforcerWinsFrom_iff_not_restrictedAvoiderWinsFrom`, `Combinatorics.restrictedAvoiderWinsFrom_iff_not_restrictedEnforcerWinsFrom`, `Combinatorics.restrictedAvoiderWinsFrom_iff_avoiderWinsFrom`, `Combinatorics.restrictedAvoiderWins_iff_avoiderWins`
- `Combinatorics.exists_not_avoiderWins_of_reversed_subsetGameDominates`, `Combinatorics.exists_not_avoiderWins_of_reversed_subsetVertexDominates`

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Hefetz, Krivelevich, Stojaković & Szabó 2009](https://doi.org/10.1016/j.jcta.2009.05.001), *Avoider–Enforcer: The rules of the game*; [Hefetz, Krivelevich & Szabó 2006](https://doi.org/10.1016/j.jcta.2006.10.001), *Avoider–Enforcer games*


### The Beck–Pegden–Vijay Exponential Lower Bound for Geometric Hales–Jewett Numbers

`PaperLib.Combinatorics.PositionalGame.BeckPegdenVijay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/BeckPegdenVijay.lean) · 8 public theorems · 20 definitions · 891 lines

Exponential lower bound on the halving and geometric Hales–Jewett numbers $\mathrm{HJ}_{1/2}(n)$ and $\mathrm{HJ}(n)$ via a random halving $2$-coloring of $[n]^d$ factored through linear and quadratic centered-coordinate sums and lexicographic central-flip orientation, analyzed via the symmetric Lovász Local Lemma: \[ \mathrm{HJ}(n) \ge \mathrm{HJ}_{1/2}(n) \ge \frac{2^{(n - 2) / 4}}{3 (n - 2)^4} \qquad (n \ge 3). \]

**Main declarations**

- `Combinatorics.beck_pegden_vijay_halvingHalesJewett`: exponential lower bound $2^{(n - 2)/4} / (3 (n - 2)^4) \le \mathrm{HJ}_{1/2}(n)$ for all $n \ge 3$.
- `Combinatorics.beck_pegden_vijay_geometricHalesJewett`: exponential lower bound $2^{(n - 2)/4} / (3 (n - 2)^4) \le \mathrm{HJ}(n)$ for all $n \ge 3$.
- `Combinatorics.beck_pegden_vijay`: combined chain $2^{(n - 2)/4} / (3 (n - 2)^4) \le \mathrm{HJ}_{1/2}(n) \le \mathrm{HJ}(n)$ for all $n \ge 3$.
- `Combinatorics.beck_pegden_vijay_of_ne_two`: extension of the lower bound on $\mathrm{HJ}_{1/2}(n)$ to all $n \ge 1$ with $n \ne 2$.
- `Combinatorics.exists_isHalvingColoring_and_isProperGeometricColoring_of_lt`: existence of a proper halving $2$-coloring of $[n]^d$ whenever $n \ge 3$ and $d < 2^{(n - 2)/4} / (3 (n - 2)^4)$.
- `Combinatorics.six_le_halvingHalesJewett_130`, `Combinatorics.six_le_geometricHalesJewett_130`, `Combinatorics.exists_isHalvingColoring_and_isProperGeometricColoring_fin_five_130`: concrete non-vacuity witnesses in the exponential regime at $n = 130$.

**Sources**: [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*; [Krivelevich & Szabó 2008](https://doi.org/10.37236/794), *Biased Positional Games and Small Hypergraphs with Large Covers*


### `(p, q)`-Biased Achievement Positional Games and Graph Achievement Numbers

`PaperLib.Combinatorics.PositionalGame.BiasedAchievement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/BiasedAchievement.lean) · 80 public theorems · 15 definitions · 1,136 lines

Flags: states conjecture(s)

General theory of `(p, q)`-biased strong (Maker–Maker) and weak (Maker–Breaker) achievement positional games on a finite board `B ⊆ X` with winning family `ℱ ⊆ 𝒫(X)`, together with their specialization to graph achievement on complete graphs `K_N`.

**Main declarations**

- **Biased games**: `Combinatorics.BiasedStrongWins`, `Combinatorics.BiasedWeakWins`, `Combinatorics.BiasedWeakWins.of_step`, `Combinatorics.biasedStrongWins_iff`, `Combinatorics.biasedWeakWins_iff`, `Combinatorics.BiasedStrongWins.to_biasedWeakWins`, `Combinatorics.BiasedWeakWins.mono_family`, `Combinatorics.BiasedStrongWins.mono_family`, `Combinatorics.biasedStrongWins_one_one_iff_moverWins`, `Combinatorics.biasedWeakWins_one_one_iff_exists_makerWins`, `Combinatorics.biasedStrongWins_map_iff`, `Combinatorics.biasedWeakWins_map_iff`, `Combinatorics.biasedStrongWins_of_invariant`, `Combinatorics.not_biasedWeakWins_of_invariant`.
- **Graph achievement**: `Combinatorics.graphAchievementFamily`, `Combinatorics.BiasedStrongGraphWins`, `Combinatorics.BiasedWeakGraphWins`, `Combinatorics.biasedAchievementNum`, `Combinatorics.biasedWeakAchievementNum`, `Combinatorics.achievementNum`, `Combinatorics.weakAchievementNum`, `Combinatorics.biasedWeakAchievementNum_le_biasedAchievementNum`, `Combinatorics.card_le_biasedWeakAchievementNum`, `Combinatorics.not_biasedWeakGraphWins_of_lt_card`.
- **Witnesses and Harary conjectures**: `Combinatorics.achievementNum_top_fin_two`, `Combinatorics.weakAchievementNum_top_fin_two`, `Combinatorics.achievementNum_pathGraph_three`, `Combinatorics.weakAchievementNum_pathGraph_three`, `Combinatorics.HararyTreeMinConjecture`, `Combinatorics.HararyTreeMaxConjecture`, `Combinatorics.HararyTreeConjecture`, `Combinatorics.IsHararyEqualAchievementGraph`.

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*; [Chvátal & Erdös 1978](https://doi.org/10.1016/s0167-5060(08)70335-2), *Biased Positional Games*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*; [Bednarska & Łuczak 2000](https://doi.org/10.1007/s004930070002), *Biased Positional Games for Which Random Strategies are Nearly Optimal*


### Potential and Pair-Degree Winning Criteria for Biased Maker–Breaker Games

`PaperLib.Combinatorics.PositionalGame.BiasedCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/BiasedCriteria.lean) · 8 public theorems · 2 definitions · 1,119 lines

Classical sufficient criteria for biased Maker–Breaker positional games played on a finite board `B ⊆ X` with winning family $\mathcal{F} \subseteq \mathcal{P}(X)$:

- **Biased Erdős–Selfridge criterion**: if $\mathcal{F}$ is contained in the upper closure of a finite family $\mathcal{G}$ satisfying $\sum_{T \in \mathcal{G}} (q + 1)^{-|T|} < (q + 1)^{-1}$, then Breaker wins the `(1, q)`-game.
- **Beck's pair-degree Maker-win criterion** (Beck 1982, Theorem 2): if a `k`-uniform family $\mathcal{G} \subseteq \mathcal{P}(B)$ (`k ≥ 2`) with maximum pair-degree at most `d₂` satisfies `|\mathcal{G}| (q + 1)^3 > d₂ |B| q^2 (q + 1)^k`, then Maker wins the `(1, q)`-game on any winning family containing the upper closure of $\mathcal{G}$.
- **KRSS pair-degree Breaker-win criterion**: if every $T \in \mathcal{G}$ satisfies `T ⊆ B` and `|T| ≥ 3`, $\mathcal{G}$ has maximum pair-degree at most `d₂`, and `d₂ * ((|B| - 1) / (q + 1)) ≤ q` (in particular whenever `d₂ * |B| < (q + 1)^2` or `d₂ * |B| ≤ q^2`), then Breaker wins the `(1, q)`-game by blocking every immediate threat on each round.

**Main declarations**

- `Combinatorics.breakerWinsBiased_of_sum_lt`
- `Combinatorics.makerWinsBiased_of_pairDegree`
- `Combinatorics.breakerWinsBiased_of_pairDegree`
- `Combinatorics.breakerWinsBiased_of_pairDegree_mul_lt_sq_succ`
- `Combinatorics.breakerWinsBiased_of_pairDegree_mul_succ`
- `Combinatorics.breakerWinsBiased_of_pairDegree_sq`
- `Combinatorics.exists_erdosSelfridge_fin_four_witness`
- `Combinatorics.exists_pairDegree_fin_three_witness`

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Chvátal & Erdös 1978](https://doi.org/10.1016/s0167-5060(08)70335-2), *Biased Positional Games*; [Bednarska & Łuczak 2000](https://doi.org/10.1007/s004930070002), *Biased Positional Games for Which Random Strategies are Nearly Optimal*; [Krivelevich & Szabó 2008](https://doi.org/10.37236/794), *Biased Positional Games and Small Hypergraphs with Large Covers*


### Biased Maker–Breaker Positional Games

`PaperLib.Combinatorics.PositionalGame.BiasedMakerBreaker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/BiasedMakerBreaker.lean) · 44 public theorems · 7 definitions · 1,193 lines

General theory of `(p, q)`-biased Maker–Breaker positional games played on a finite board `B ⊆ X` with winning family $\mathcal{F} \subseteq \mathcal{P}(X)$. On each round, Maker claims `p` unclaimed elements of `B` (or all remaining unclaimed elements if fewer than `p` remain) and wins immediately if Maker's claimed set belongs to $\mathcal{F}$; otherwise Breaker claims `q` unclaimed elements (or all remaining unclaimed elements if fewer than `q` remain). Breaker wins if the entire board is exhausted without Maker ever claiming a set in $\mathcal{F}$.

**Main declarations**

- **Biased game predicates & threshold bias**: `Combinatorics.BiasedMakerWins`, `Combinatorics.BiasedMakerWinsAfterBreaker`, `Combinatorics.MakerWinsBiased`, `Combinatorics.BreakerWinsBiased`, `Combinatorics.thresholdBias`, `Combinatorics.biasedMakerWins_zero_iff`, `Combinatorics.biasedMakerWins_succ_iff`, `Combinatorics.biasedMakerWinsAfterBreaker_iff`, `Combinatorics.biasedMakerWinsAfterBreaker_zero_iff`, `Combinatorics.BiasedMakerWins.mono_k`, `Combinatorics.BiasedMakerWinsAfterBreaker.mono_k`, `Combinatorics.BiasedMakerWins.mono_family`, `Combinatorics.BiasedMakerWinsAfterBreaker.mono_family`, `Combinatorics.BiasedMakerWins.mono_state`, `Combinatorics.BiasedMakerWinsAfterBreaker.mono_state`, `Combinatorics.BiasedMakerWinsAfterBreaker.to_biasedMakerWins`, `Combinatorics.BiasedMakerWins.anti_q`, `Combinatorics.BreakerWinsBiased.mono_q`, `Combinatorics.thresholdBias_le_iff`, `Combinatorics.lt_thresholdBias_iff`, `Combinatorics.breakerWinsBiased_of_thresholdBias_le`, `Combinatorics.thresholdBias_lt_top_of_two_le_card`.
- **Bridges to unbiased games, hypergraphs, & embeddings**: `Combinatorics.biasedMakerWins_one_one_iff_makerWins`, `Combinatorics.biasedMakerWinsAfterBreaker_one_one_iff`, `Hypergraph.makerFamily`, `Hypergraph.isUpperSet_makerFamily`, `Combinatorics.MakerWinsBiased.map`, `Combinatorics.BreakerWinsBiased.anti_map`, `Combinatorics.thresholdBias_le_of_map`.
- **Strategy invariant principles & finite witnesses**: `Combinatorics.not_biasedMakerWins_of_invariant`, `Combinatorics.biasedMakerWins_of_invariant`, `Combinatorics.thresholdBias_fin_three_witness`, `Combinatorics.exists_makerWinsBiased_fin_three_witness`.

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Chvátal & Erdös 1978](https://doi.org/10.1016/s0167-5060(08)70335-2), *Biased Positional Games*; [Bednarska & Łuczak 2000](https://doi.org/10.1007/s004930070002), *Biased Positional Games for Which Random Strategies are Nearly Optimal*; [Bednarska & Łuczak 2001](https://doi.org/10.1002/1098-2418(200103)18:2<141::aid-rsa1002>3.0.co;2-w), *Biased positional games and the phase transition*


### Constructor–Blocker Positional Games

`PaperLib.Combinatorics.PositionalGame.ConstructorBlocker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/ConstructorBlocker.lean) · 31 public theorems · 4 definitions · 755 lines

General theory of Constructor–Blocker positional games played on a finite board `B : Finset X` with a legality constraint `legal : Finset X → Prop` on Constructor's claimed set and an arbitrary terminal payoff `score : Finset X → ℕ`. Two players, Constructor and Blocker, alternate claiming elements of `B \ (C ∪ R)`: Constructor may only claim an element `e` preserving `legal (insert e C)` (`cbLegalMoves B legal C R`), whereas Blocker may claim any unclaimed element `f ∈ B \ (C ∪ R)`. Play ends as soon as `cbLegalMoves B legal C R = ∅`, at which point Constructor earns `score C`.

**Main declarations**

- `Combinatorics.IsHereditaryPred`, `Combinatorics.isHereditaryPred_def`, `Combinatorics.isHereditaryPred_iff`, `Combinatorics.IsHereditaryPred.subset`, `Combinatorics.IsHereditaryPred.and`
- `Combinatorics.cbLegalMoves`, `Combinatorics.cbLegalMoves_def`, `Combinatorics.mem_cbLegalMoves_iff`, `Combinatorics.cbLegalMoves_subset_sdiff`, `Combinatorics.cbLegalMoves_true`
- `Combinatorics.cbGameVal`, `Combinatorics.cbGameVal_def`, `Combinatorics.cbGameVal_terminal`, `Combinatorics.cbGameVal_true_step`, `Combinatorics.cbGameVal_false_step`
- `Combinatorics.le_cbGameVal_of_invariant`, `Combinatorics.cbGameVal_le_of_invariant`
- `Combinatorics.CtorForces`, `Combinatorics.ctorForces_zero_iff`, `Combinatorics.ctorForces_true_succ_iff`, `Combinatorics.ctorForces_false_iff`, `Combinatorics.CtorForces.mono_k`, `Combinatorics.CtorForces.mono_goal`, `Combinatorics.CtorForces.trans`, `Combinatorics.CtorForces.cbGameVal_ge`
- `Combinatorics.cbGameVal_mono_score`, `Combinatorics.cbGameVal_mono_legal`, `Combinatorics.cbGameVal_le_finset_sup_legal`, `Combinatorics.cbGameVal_le_sup_legal`, `Combinatorics.cbGameVal_eq_scoringGameVal`
- `Combinatorics.isHereditaryPred_fin_three_conflict`, `Combinatorics.cbGameVal_fin_three_conflict_true`, `Combinatorics.scoringGameVal_fin_three_singletons_true`, `Combinatorics.cbGameVal_fin_three_lt_scoringGameVal`, `Combinatorics.ctorForces_fin_three_conflict`

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Chvátal & Erdös 1978](https://doi.org/10.1016/s0167-5060(08)70335-2), *Biased Positional Games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*


### Positional Discrepancy Games

`PaperLib.Combinatorics.PositionalGame.DiscrepancyGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/DiscrepancyGame.lean) · 34 public theorems · 7 definitions · 788 lines

The Alon–Krivelevich–Spencer–Szabó (2005) positional discrepancy game on a finite board $B \subseteq X$ with indexed edge family $e : \iota \to \mathcal{P}(X)$ and target tolerances $b : \iota \to \mathbb{R}$. Balancer (claiming $P$) and Unbalancer (claiming $N$) alternately claim unclaimed vertices of $B \setminus (P \cup N)$, starting with Balancer. Balancer wins the two-sided game if $\lvert \lvert P \cap e_i \rvert - \lvert N \cap e_i \rvert \rvert \le b_i$ for all $i$, and wins the one-sided lower game if $\lvert N \cap e_i \rvert - \lvert P \cap e_i \rvert \le b_i$ for all $i$.

**Main declarations**

- **Game API & invariants**: `Combinatorics.discrepancy`, `Combinatorics.BalancerWinsFrom`, `Combinatorics.BalancerWins`, `Combinatorics.BalancerLowerWinsFrom`, `Combinatorics.BalancerLowerWins`, `Combinatorics.balancerWins_of_invariant`, `Combinatorics.balancerLowerWins_of_invariant` (plus `*From_of_invariant`, `discrepancy_*`).
- **Bridges**: `Combinatorics.BalancerLowerWinsFrom.exists_partition_of_makerWinsAfterBreaker`, `Combinatorics.BalancerLowerWins.not_makerWinsAfterBreaker`, `Combinatorics.BalancerLowerWinsFrom.exists_full_partition_of_strategy`.
- **AKSS05 bounds & witnesses**: `Combinatorics.balancerLowerWins_of_sum_exp_le_one`, `Combinatorics.balancerWins_of_sum_exp_le_half`, `Combinatorics.balancerWins_of_sqrt_two_mul_log_le`, `Combinatorics.balancerWins_hypergraph_of_sum_exp_le_half`, and `Fin 3`/`Fin 4` witnesses.

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Alon, Krivelevich, Spencer & Szabó 2005](https://doi.org/10.37236/1948), *Discrepancy Games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*


### Bounded-Round Determinacy and Game Duration for Picker–Chooser Games

`PaperLib.Combinatorics.PositionalGame.Duration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/Duration.lean) · 85 public theorems · 8 definitions · 1,209 lines

Flags: 2 formalization caveats

Bounded-round game trees, delay strategies, finite bounded-round determinacy, optimal round counts `pickerMinRounds` and `waiterClientMinRounds`, composable bounded-round strategy combinators (`PickerForcesWithin`), stateful delay invariant lower bounds, and exact round-count evaluations for biased Picker–Chooser (Waiter–Client) positional games.

**Main declarations**

- `Combinatorics.PickerWinsWithinFrom`, `Combinatorics.PickerWinsWithin`, `Combinatorics.pickerWinsWithin_def`, `Combinatorics.ChooserDelaysFrom`, `Combinatorics.ChooserDelaysFrom.of_forall_exists`, `Combinatorics.ChooserDelays`, `Combinatorics.chooserDelays_def`
- `Combinatorics.not_pickerWinsWithinFrom_zero_bias`, `Combinatorics.not_chooserDelaysFrom_zero_bias`, `Combinatorics.not_pickerWinsWithin_zero_bias`, `Combinatorics.not_chooserDelays_zero_bias`, `Combinatorics.pickerWinsWithinFrom_zero_iff`, `Combinatorics.chooserDelaysFrom_zero_iff`, `Combinatorics.pickerWinsWithinFrom_succ_iff`, `Combinatorics.chooserDelaysFrom_succ_iff`, `Combinatorics.PickerWinsWithinFrom.mono_rounds`, `Combinatorics.PickerWinsWithin.mono_rounds`, `Combinatorics.ChooserDelaysFrom.anti_rounds`, `Combinatorics.ChooserDelays.anti_rounds`, `Combinatorics.PickerWinsWithinFrom.mono_family`, `Combinatorics.PickerWinsWithin.mono_family`, `Combinatorics.ChooserDelaysFrom.anti_family`, `Combinatorics.ChooserDelays.anti_family`, `Combinatorics.PickerWinsWithinFrom.mono_state`, `Combinatorics.PickerWinsWithinFrom.anti_bias_state`, `Combinatorics.PickerWinsWithin.anti_bias`
- `Combinatorics.chooserDelaysFrom_iff_not_pickerWinsWithinFrom`, `Combinatorics.chooserDelays_iff_not_pickerWinsWithin`, `Combinatorics.pickerWinsWithin_iff_not_chooserDelays`, `Combinatorics.ChooserDelays.mono_bias`, `Combinatorics.PickerWinsWithinFrom.to_pickerWinsFrom`, `Combinatorics.PickerWinsWithin.to_pickerWins`, `Combinatorics.PickerWinsFrom.pickerWinsWithinFrom_div`, `Combinatorics.PickerWins.pickerWinsWithin_card_div`, `Combinatorics.exists_pickerWinsWithinFrom_iff`, `Combinatorics.exists_pickerWinsWithin_iff`, `Combinatorics.pickerWins_iff_pickerWinsWithin_card_div`
- `Combinatorics.pickerMinRoundsFrom`, `Combinatorics.pickerMinRoundsFrom_def`, `Combinatorics.pickerMinRounds`, `Combinatorics.pickerMinRounds_def`, `Combinatorics.pickerMinRounds_eq_pickerMinRoundsFrom`, `Combinatorics.waiterClientMinRounds`, `Combinatorics.waiterClientMinRounds_def`, `Combinatorics.waiterClientMinRounds_eq_pickerMinRounds`, `Combinatorics.pickerMinRounds_zero_bias`, `Combinatorics.pickerMinRoundsFrom_le_of_pickerWinsWithinFrom`, `Combinatorics.pickerMinRounds_le_of_pickerWinsWithin`, `Combinatorics.pickerWinsWithinFrom_pickerMinRoundsFrom`, `Combinatorics.PickerWinsFrom.pickerWinsWithinFrom_pickerMinRoundsFrom`, `Combinatorics.pickerWinsWithin_pickerMinRounds`, `Combinatorics.PickerWins.pickerWinsWithin_pickerMinRounds`, `Combinatorics.pickerWinsWithin_of_pickerMinRounds_le`, `Combinatorics.PickerWins.pickerWinsWithin_of_pickerMinRounds_le`, `Combinatorics.pickerMinRounds_le_div_card`, `Combinatorics.le_pickerMinRounds_of_chooserDelays`, `Combinatorics.PickerWins.le_pickerMinRounds_of_chooserDelays`, `Combinatorics.chooserDelays_of_lt_pickerMinRounds`, `Combinatorics.pickerMinRounds_mono_bias`, `Combinatorics.pickerMinRounds_anti_family`, `Combinatorics.PickerWins.pickerMinRounds_anti_family`, `Combinatorics.pickerMinRounds_mapFamily`, `Combinatorics.waiterClientMinRounds_mapFamily`
- `Combinatorics.PickerForcesWithin`, `Combinatorics.PickerForcesWithin.mono_rounds`, `Combinatorics.PickerForcesWithin.mono_post`, `Combinatorics.PickerForcesWithin.bind`, `Combinatorics.PickerForcesWithin.pair`, `Combinatorics.PickerForcesWithin.to_pickerWinsWithinFrom`, `Combinatorics.pickerMinRounds_le_of_pickerForcesWithin`, `Combinatorics.pickerForcesWithin_of_potential`, `Combinatorics.pickerWinsWithinFrom_lower_of_stateful_invariant`, `Combinatorics.pickerWinsWithin_lower_of_stateful_invariant`, `Combinatorics.le_pickerMinRounds_of_stateful_invariant`, `Combinatorics.le_pickerMinRounds_of_stateful_invariant_of_pickerWins`, `Combinatorics.le_waiterClientMinRounds_of_stateful_invariant`, `Combinatorics.le_waiterClientMinRounds_of_stateful_invariant_of_pickerWins`, `Combinatorics.le_pickerMinRounds_of_invariant`, `Combinatorics.le_pickerMinRounds_of_invariant_of_pickerWins`
- `Combinatorics.pickerMinRounds_hittingFamily`, `Combinatorics.pickerMinRounds_hittingFamily_self`, `Combinatorics.pickerMinRounds_principalUpper`, `Combinatorics.pickerMinRounds_dictator`, `Combinatorics.waiterClientMinRounds_hittingFamily`, `Combinatorics.exists_pickerWinsWithin_fin_three`, `Combinatorics.exists_chooserDelays_fin_three`, `Combinatorics.pickerMinRounds_principalUpper_fin_three`, `Combinatorics.waiterClientMinRounds_hittingFamily_fin_three`

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Csernenszky 2010](https://doi.org/10.1016/j.tcs.2010.06.028), *The Picker–Chooser diameter game*; [Hefetz, Krivelevich & Tan 2017](https://doi.org/10.1016/j.ejc.2017.02.002), *Waiter–Client and Client–Waiter Hamiltonicity games on random graphs*


### Geometric Lines, Halving Colorings, and Multidimensional Tic-Tac-Toe

`PaperLib.Combinatorics.PositionalGame.GeometricLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/GeometricLine.lean) · 65 public theorems · 9 definitions · 925 lines

Flags: 2 formalization caveats

Geometric lines in $[n]^d$, direction-word parameterizations and exact line counts, proper and halving colorings, the geometric and halving Hales–Jewett numbers $\mathrm{HJ}(n)$ and $\mathrm{HJ}_{1/2}(n)$ with thresholds and base values, and the Maker–Maker $n^d$ Tic-Tac-Toe achievement game with its soft existential first-player-win criteria.

**Main declarations**

- `Combinatorics.IsGeometricLine`, `Combinatorics.isGeometricLine_def`, `Combinatorics.isGeometricLine_iff`, `Combinatorics.IsGeometricLine.card_eq`, `Combinatorics.column_arithProg_iff_val_zero`, `Combinatorics.column_arithProg_iff_cases`, `Combinatorics.geometricLineOfWord`, `Combinatorics.revGeometricWord`, `Combinatorics.revGeometricWord_ne_self`, `Combinatorics.geometricLines`, `Combinatorics.mem_geometricLines`, `Combinatorics.isGeometricLine_iff_exists_word`, `Combinatorics.image_geometricLineOfWord_eq_iff`, `Combinatorics.two_mul_card_geometricLines_add_pow`, `Combinatorics.card_geometricLines`, `Combinatorics.card_geometricLines_one`, `Combinatorics.isGeometricLine_empty_dim_iff`, `Combinatorics.geometricLines_zero`, `Combinatorics.Line.isGeometricLine_image`, `Combinatorics.Line.image_mem_geometricLines`
- `Combinatorics.IsProperGeometricColoring`, `Combinatorics.isProperGeometricColoring_def`, `Combinatorics.isProperGeometricColoring_iff`, `Combinatorics.not_isProperGeometricColoring_iff`, `Combinatorics.isProperGeometricColoring_comp_injective_iff_of_nonempty`, `Combinatorics.isProperGeometricColoring_comp_injective_iff`, `Combinatorics.IsProperGeometricColoring.comp_injective`, `Combinatorics.isProperGeometricColoring_comp_equiv`, `Combinatorics.isProperGeometricColoring_not_comp`, `Combinatorics.IsHalvingColoring`, `Combinatorics.isHalvingColoring_def`, `Combinatorics.isHalvingColoring_iff`, `Combinatorics.isHalvingColoring_iff_card_true`, `Combinatorics.card_filter_isHalvingColoring`
- `Combinatorics.ticTacToeUpperFamily`, `Combinatorics.mem_ticTacToeUpperFamily`, `Combinatorics.isUpperSet_ticTacToeUpperFamily`, `Combinatorics.moverDraws_ticTacToe`, `Combinatorics.geometricHalesJewett`, `Combinatorics.halvingHalesJewett`, `Combinatorics.not_isProperGeometricColoring_geometricHalesJewett`, `Combinatorics.not_isProperGeometricColoring_halvingHalesJewett`, `Combinatorics.one_le_geometricHalesJewett`, `Combinatorics.one_le_halvingHalesJewett`, `Combinatorics.halvingHalesJewett_le_geometricHalesJewett`, `Combinatorics.two_le_halvingHalesJewett`, `Combinatorics.two_le_geometricHalesJewett`, `Combinatorics.geometricHalesJewett_one`, `Combinatorics.halvingHalesJewett_one`, `Combinatorics.geometricHalesJewett_two`, `Combinatorics.halvingHalesJewett_two`, `Combinatorics.not_isProperGeometricColoring_of_le`, `Combinatorics.not_isProperGeometricColoring_of_geometricHalesJewett_le`, `Combinatorics.exists_isProperGeometricColoring_of_lt_geometricHalesJewett`, `Combinatorics.exists_isProperGeometricColoring_of_lt_geometricHalesJewett_of_two_le`, `Combinatorics.exists_isHalvingColoring_and_isProper_of_lt_halvingHalesJewett`, `Combinatorics.exists_partition_of_moverDraws_of_opponentDraws`, `Combinatorics.moverWins_ticTacToe_of_forall_isHalvingColoring`, `Combinatorics.moverWins_ticTacToe_halvingHalesJewett`, `Combinatorics.moverWins_ticTacToe_of_geometricHalesJewett_le`

**Sources**: [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Hales & Jewett 1963](https://doi.org/10.1090/s0002-9947-1963-0143712-1), *Regularity and positional games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*


### Maker–Breaker Positional Games on Hypergraphs

`PaperLib.Combinatorics.PositionalGame.HypergraphMakerBreaker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/HypergraphMakerBreaker.lean) · 45 public theorems · 4 definitions · 712 lines

Unbiased Maker–Breaker positional games on set-based undirected hypergraphs (`Hypergraph V`), defined without finiteness or decidable equality on `V` in declaration signatures, under standard Lean axioms. From `(M, B)` with unclaimed board `V(H) \ (M ∪ B)`, Maker and Breaker alternately claim unclaimed vertices; Maker wins by completing some `e ∈ E(H)` (`e ⊆ M`), and Breaker wins by preventing Maker from ever completing a hyperedge.

**Main declarations**

- `Hypergraph.MakerWinsFrom`, `Hypergraph.BreakerWinsFrom`, `Hypergraph.MakerWins`, `Hypergraph.BreakerWins`, `Hypergraph.makerWinsFrom_iff`, `Hypergraph.breakerWinsFrom_iff`, `Hypergraph.breakerWinsFrom_iff_isVertexCover_of_subset_union`: strategy-tree predicates, two-ply unfoldings, full-board vertex-cover duality, edgeless cases, and singleton-loop wins.
- `Hypergraph.MakerWinsFrom.not_breakerWinsFrom`, `Hypergraph.breakerWinsFrom_iff_not_makerWinsFrom`, `Hypergraph.MakerWinsFrom.mono_state`, `Hypergraph.BreakerWinsFrom.mono_state`, `Hypergraph.MakerWins.makerWinsFrom_of_forall_exists_subset_union`, `Hypergraph.MakerWins.mono_isSubhypergraph`, `Hypergraph.BreakerWins.anti_isSubhypergraph`, `Hypergraph.BreakerWins.of_forall_exists_subset`, `Hypergraph.MakerWins.of_forall_exists_subset`, `Hypergraph.makerWins_image_iff_of_injOn`, `Hypergraph.breakerWins_image_iff_of_injOn`, `Hypergraph.makerWins_induce_sdiff_iff_of_isIsolated`, `Hypergraph.breakerWins_induce_sdiff_iff_of_isIsolated`: mutual exclusion, finite determinacy, monotonicity, preset-stone transfer, injective-image equivariance, and isolated-vertex deletion.
- `Hypergraph.BreakerWins.of_pairwiseDisjoint_family`, `Hypergraph.breakerWins_iff_forall_mem_components`, `Hypergraph.makerWins_iff_exists_mem_components`, `Hypergraph.BreakerWinsFrom.of_pairing`, `Hypergraph.BreakerWins.of_pairing`: disjoint-family decomposition, componentwise characterizations, and the Hales–Jewett / Beck pairing strategy.
- `Hypergraph.exists_isUniform_makerWins_and_breakerWins_fin_one`, `Hypergraph.exists_isConnected_isUniform_breakerWins_fin_two`, `Hypergraph.makerWins_starHypergraphFinThree`: concrete benchmarks on `Fin 1`, `Fin 2`, `Fin 3`.

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*; [Krivelevich & Szabó 2008](https://doi.org/10.37236/794), *Biased Positional Games and Small Hypergraphs with Large Covers*


### Maker–Breaker Positional Games

`PaperLib.Combinatorics.PositionalGame.MakerBreaker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/MakerBreaker.lean) · 57 public theorems · 6 definitions · 1,449 lines

General theory of unbiased Maker–Breaker positional games played on a finite board `B ⊆ X` with winning family $\mathcal{F} \subseteq \mathcal{P}(X)$. Two players (Maker and Breaker) alternate claiming single unclaimed elements of `B \ (D ∪ S)`, where `D` is Maker's claimed set and `S` is Breaker's claimed set. Maker wins in at most `k` moves as soon as `D ∈ ℱ`; otherwise Breaker wins if the board is exhausted without Maker reaching $\mathcal{F}$.

**Main declarations**

- **Game predicates & fast-winning invariants**: `Combinatorics.MakerWins`, `Combinatorics.MakerWinsAfterBreaker`, `Combinatorics.makerWins_zero_iff`, `Combinatorics.makerWins_succ_iff`, `Combinatorics.makerWins_iff`, `Combinatorics.makerWinsAfterBreaker_iff`, `Combinatorics.makerWinsAfterBreaker_zero_iff`, `Combinatorics.MakerWins.mono_k`, `Combinatorics.MakerWinsAfterBreaker.mono_k`, `Combinatorics.MakerWins.mono_family`, `Combinatorics.MakerWinsAfterBreaker.mono_family`, `Combinatorics.makerWinMoves`, `Combinatorics.makerSecondWinMoves`, `Combinatorics.makerWinMoves_le_iff`, `Combinatorics.makerSecondWinMoves_le_iff`, `Combinatorics.makerWinMoves_eq_coe_iff`, `Combinatorics.makerSecondWinMoves_eq_coe_iff`, `Combinatorics.makerWinMoves_eq_top_iff`, `Combinatorics.makerSecondWinMoves_eq_top_iff`, `Combinatorics.makerWinMoves_lt_top_iff`, `Combinatorics.makerSecondWinMoves_lt_top_iff`, `Combinatorics.coe_le_makerWinMoves_iff`, `Combinatorics.coe_le_makerSecondWinMoves_iff`, `Combinatorics.decidableMakerWins`, `Combinatorics.decidableMakerWinsAfterBreaker`.
- **Board-size upper bounds**: `Combinatorics.MakerWins.le_ceil_half_sdiff`, `Combinatorics.MakerWinsAfterBreaker.le_half_sdiff`, `Combinatorics.makerWinMoves_le_ceil_half_of_lt_top`, `Combinatorics.makerSecondWinMoves_le_half_of_lt_top`.
- **Continuation principle & No-Skip Lemma**: `Combinatorics.MakerWins.mono_state`, `Combinatorics.MakerWinsAfterBreaker.mono_state`, `Combinatorics.MakerWinsAfterBreaker.to_makerWins`, `Combinatorics.makerWinMoves_le_makerSecondWinMoves`.
- **Pairing strategies & Breaker lower-bound criteria**: `Combinatorics.makerWinsAfterBreaker_of_pairing`, `Combinatorics.makerWins_of_pairing`, `Combinatorics.makerWinsAfterBreaker_of_pairing_pairs`, `Combinatorics.makerWins_of_pairing_pairs`, `Combinatorics.MakerWins.exists_subset_sdiff`, `Combinatorics.MakerWinsAfterBreaker.exists_subset_sdiff`, `Combinatorics.not_makerWins_of_forall_card_gt`, `Combinatorics.not_makerWinsAfterBreaker_of_forall_card_gt`, `Combinatorics.not_makerWins_of_blocker_pair`, `Combinatorics.not_makerWinsAfterBreaker_of_blocker_pair`.
- **Bijection equivariance, board composition & witnesses**: `Combinatorics.makerWins_map_iff`, `Combinatorics.makerWinsAfterBreaker_map_iff`, `Combinatorics.makerWinMoves_map_eq`, `Combinatorics.makerSecondWinMoves_map_eq`, `Combinatorics.MakerWinsAfterBreaker.disjoint_union`, `Combinatorics.makerSecondWinMoves_union_le`, `Combinatorics.exists_makerWinMoves_fin_two`, `Combinatorics.exists_makerWinMoves_top_fin_two`.

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*; [Chvátal & Erdös 1978](https://doi.org/10.1016/s0167-5060(08)70335-2), *Biased Positional Games*


### Recursive Minimax Objective Values for Terminal Maker–Breaker Games

`PaperLib.Combinatorics.PositionalGame.MakerBreakerMinimax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/MakerBreakerMinimax.lean) · 26 public theorems · 4 definitions · 488 lines

Recursive integer minimax objective values for standard and pass-once terminal-evaluation Maker–Breaker positional games played on a finite board $B \subseteq X$ with an arbitrary integer terminal payoff $\mathrm{cost} \colon \mathcal{P}_{\mathrm{fin}}(X) \to \mathbb{Z}$ minimized by Maker and maximized by Breaker.

**Main declarations**

- `Combinatorics.terminalMbMinimaxVal`, `Combinatorics.terminalMbMinimaxPassFrom`, `Combinatorics.terminalMbMinimaxPassVal`: recursive integer minimax objective values for the standard and pass-once terminal Maker–Breaker games.
- `Combinatorics.terminalMbMinimaxVal_terminal`, `Combinatorics.terminalMbMinimaxVal_true_step`, `Combinatorics.terminalMbMinimaxVal_false_step`, `Combinatorics.terminalMbMinimaxPassFrom_terminal`, `Combinatorics.terminalMbMinimaxPassFrom_true_step`, `Combinatorics.terminalMbMinimaxPassFrom_false_false_step`, `Combinatorics.terminalMbMinimaxPassFrom_false_true_step`, `Combinatorics.terminalMbMinimaxPassVal_def`, `Combinatorics.terminalMbMinimaxPassVal_empty`, `Combinatorics.terminalMbMinimaxPassVal_nonempty`: `@[simp, grind =]` recursive unfolding API.
- `Combinatorics.terminalMbMinimaxVal_le_iff`, `Combinatorics.terminalMbMinimaxVal_true_empty_le_iff`, `Combinatorics.terminalMbMinimaxVal_false_empty_le_iff`, `Combinatorics.terminalMbMinimaxPassFrom_le_iff`, `Combinatorics.terminalMbMinimaxPassVal_le_iff`: exact threshold equivalences reducing minimax values to terminal Maker–Breaker winning predicates.
- `Combinatorics.terminalMbMinimaxVal_mono`, `Combinatorics.terminalMbMinimaxPassVal_mono`, `Combinatorics.terminalMbMinimaxVal_false_le_terminalMbMinimaxPassVal`, `Combinatorics.terminalMbMinimaxVal_map_of_subset`, `Combinatorics.terminalMbMinimaxPassVal_map_of_subset`, `Combinatorics.terminalMbMinimaxVal_map`, `Combinatorics.terminalMbMinimaxPassVal_map`: payoff monotonicity, pass-once monotonicity, and embedding/bijection equivariance.
- `Combinatorics.terminalMbMinimaxVal_fin3_true_empty`, `Combinatorics.terminalMbMinimaxVal_fin3_false_empty`, `Combinatorics.terminalMbMinimaxPassVal_fin3`, `Combinatorics.exists_terminalMbMinimaxVal_false_lt_pass_fin3`: exact `Fin 3` evaluations and strict separation between standard and pass-once Breaker-starts minimax values.

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*; [Chvátal & Erdös 1978](https://doi.org/10.1016/s0167-5060(08)70335-2), *Biased Positional Games*


### Terminal-Evaluation and Pass-Once Maker–Breaker Positional Games

`PaperLib.Combinatorics.PositionalGame.PassMakerBreaker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/PassMakerBreaker.lean) · 51 public theorems · 8 definitions · 1,180 lines

General theory of terminal-evaluation Maker–Breaker positional games played on a finite board $B \subseteq X$ with an arbitrary target family $\mathcal{F} \subseteq \mathcal{P}(X)$, together with the pass-once variant, finite Zermelo determinacy, equivariance, balanced terminal-size invariance, Hales–Jewett pairing, and disjoint-board decomposition theorems.

**Main declarations**

- `Combinatorics.TerminalMakerWinsFrom`, `Combinatorics.TerminalBreakerWinsFrom`, `Combinatorics.TerminalMakerWins`, `Combinatorics.TerminalBreakerWins`, `Combinatorics.SecondTerminalMakerWins`, `Combinatorics.FirstTerminalBreakerWins`, `Combinatorics.terminalMakerWins_def`, `Combinatorics.terminalBreakerWins_def`, `Combinatorics.secondTerminalMakerWins_def`, `Combinatorics.firstTerminalBreakerWins_def`, `Combinatorics.terminalMakerWinsFrom_terminal_iff`, `Combinatorics.terminalMakerWinsFrom_true_step_iff`, `Combinatorics.terminalMakerWinsFrom_false_step_iff`, `Combinatorics.terminalBreakerWinsFrom_terminal_iff`, `Combinatorics.terminalBreakerWinsFrom_true_step_iff`, `Combinatorics.terminalBreakerWinsFrom_false_step_iff`
- `Combinatorics.TerminalMakerWinsAnyPassFrom`, `Combinatorics.SecondTerminalMakerWinsPass`, `Combinatorics.secondTerminalMakerWinsPass_def`, `Combinatorics.terminalMakerWinsAnyPassFrom_terminal_iff`, `Combinatorics.terminalMakerWinsAnyPassFrom_true_step_iff`, `Combinatorics.terminalMakerWinsAnyPassFrom_false_false_step_iff`, `Combinatorics.terminalMakerWinsAnyPassFrom_false_true_step_iff`, `Combinatorics.terminalMakerWinsAnyPassFrom_canPass_false_iff`, `Combinatorics.terminalMakerWinsAnyPassFrom_false_true_empty_iff`, `Combinatorics.SecondTerminalMakerWinsPass.secondTerminalMakerWins`
- `Combinatorics.terminalBreakerWinsFrom_iff_not_makerWinsFrom`, `Combinatorics.terminalBreakerWins_iff_not_makerWins`, `Combinatorics.firstTerminalBreakerWins_iff_not_secondMakerWins`, `Combinatorics.TerminalMakerWinsFrom.mono_family`, `Combinatorics.TerminalBreakerWinsFrom.anti_family`, `Combinatorics.TerminalMakerWinsAnyPassFrom.mono_family`, `Combinatorics.SecondTerminalMakerWinsPass.mono_family`, `Combinatorics.TerminalMakerWinsFrom.of_mem`, `Combinatorics.TerminalMakerWinsFrom.mono_state`, `Combinatorics.TerminalMakerWinsFrom.insert_left`, `Combinatorics.SecondTerminalMakerWins.terminalMakerWins`
- `Combinatorics.terminalMakerWinsFrom_map_iff_of_subset`, `Combinatorics.terminalBreakerWinsFrom_map_iff_of_subset`, `Combinatorics.terminalMakerWinsAnyPassFrom_map_iff_of_subset`, `Combinatorics.secondTerminalMakerWinsPass_map_iff_of_subset`, `Combinatorics.terminalMakerWins_map_iff`, `Combinatorics.secondTerminalMakerWins_map_iff`, `Combinatorics.secondTerminalMakerWinsPass_map_iff`
- `Combinatorics.terminalMakerWins_iff_card`, `Combinatorics.secondTerminalMakerWins_iff_card`, `Combinatorics.secondTerminalMakerWinsPass_iff_card`
- `Combinatorics.terminalBreakerWinsFrom_of_pairing`, `Combinatorics.terminalBreakerWins_of_pairing`, `Combinatorics.firstTerminalBreakerWins_of_pairing`
- `Combinatorics.terminalMakerWins_union_of_even_card`, `Combinatorics.terminalBreakerWins_union_pair`

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*; [Chvátal & Erdös 1978](https://doi.org/10.1016/s0167-5060(08)70335-2), *Biased Positional Games*


### Picker–Chooser (Waiter–Client) Positional Games

`PaperLib.Combinatorics.PositionalGame.PickerChooser` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/PickerChooser.lean) · 52 public theorems · 6 definitions · 956 lines

Flags: 1 formalization caveat

Biased Picker–Chooser (also known as Waiter–Client) positional games played on a finite ground type `X` with winning family $\mathcal{F} \subseteq \mathcal{P}(X)$ and integer bias $b \ge 1$. In each round, Picker offers a subset $Q$ of $b$ unclaimed elements; Chooser claims one element $q \in Q$ and discards the remaining $b - 1$ elements $Q \setminus \{q\}$. Play terminates once fewer than $b$ unclaimed elements remain, and Picker wins if and only if Chooser's claimed set belongs to $\mathcal{F}$.

**Main declarations**

- `Combinatorics.PickerWinsFrom`, `Combinatorics.ChooserWinsFrom`, `Combinatorics.PickerWins`, `Combinatorics.ChooserWins`, `Combinatorics.pickerWins_def`, `Combinatorics.chooserWins_def`, `Combinatorics.ChooserWinsFrom.of_forall_exists`, `Combinatorics.pickerWinsFrom_terminal_iff`, `Combinatorics.pickerWinsFrom_step_iff`, `Combinatorics.chooserWinsFrom_terminal_iff`, `Combinatorics.chooserWinsFrom_step_iff`, `Combinatorics.not_pickerWinsFrom_zero`, `Combinatorics.not_chooserWinsFrom_zero`, `Combinatorics.not_pickerWins_zero`, `Combinatorics.not_chooserWins_zero`
- `Combinatorics.chooserWinsFrom_iff_not_pickerWinsFrom`, `Combinatorics.chooserWins_iff_not_pickerWins`, `Combinatorics.pickerWins_iff_not_chooserWins`
- `Combinatorics.PickerWinsFrom.of_mem`, `Combinatorics.PickerWinsFrom.mono_family`, `Combinatorics.PickerWins.mono_family`, `Combinatorics.ChooserWinsFrom.anti_family`, `Combinatorics.ChooserWins.anti_family`, `Combinatorics.PickerWinsFrom.anti_bias_state`, `Combinatorics.PickerWins.anti_bias`, `Combinatorics.ChooserWins.mono_bias`, `Combinatorics.pickerWins_one_iff`, `Combinatorics.pickerWins_one_of_isNontrivialUpperSet`, `Combinatorics.pickerWins_iff_empty_mem_of_card_lt`, `Combinatorics.not_pickerWins_of_card_lt`
- `Combinatorics.pickerBiasThreshold`, `Combinatorics.pickerBiasThreshold_def`, `Combinatorics.pickerBiasThreshold_le_card`, `Combinatorics.le_pickerBiasThreshold_of_pickerWins`, `Combinatorics.pickerWins_pickerBiasThreshold`, `Combinatorics.one_le_pickerBiasThreshold`, `Combinatorics.pickerWins_iff_le_pickerBiasThreshold`, `Combinatorics.chooserWins_iff_pickerBiasThreshold_lt`, `Combinatorics.pickerBiasThreshold_mono`, `Combinatorics.pickerWins_mapFamily_iff`, `Combinatorics.chooserWins_mapFamily_iff`, `Combinatorics.pickerBiasThreshold_mapFamily`
- `Combinatorics.pickerWinsFrom_of_invariant`, `Combinatorics.pickerWins_of_invariant`, `Combinatorics.chooserWinsFrom_of_invariant`, `Combinatorics.chooserWins_of_invariant`
- `Combinatorics.chooserWins_of_cover_sum_lt_one`, `Combinatorics.not_pickerWins_of_cover_sum_lt_one`, `Combinatorics.pickerBiasThreshold_lt_inv_expectationThreshold`
- `Combinatorics.pickerBiasThreshold_hittingFamily`, `Combinatorics.pickerBiasThreshold_hittingFamily_univ`, `Combinatorics.pickerBiasThreshold_principalUpper`, `Combinatorics.pickerBiasThreshold_dictator`, `Combinatorics.exists_pickerWins_fin_two`, `Combinatorics.exists_not_pickerWins_fin_two`, `Combinatorics.exists_chooserWins_fin_two`, `Combinatorics.exists_not_chooserWins_fin_two`

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*; [Chvátal & Erdös 1978](https://doi.org/10.1016/s0167-5060(08)70335-2), *Biased Positional Games*; [Bednarska & Łuczak 2000](https://doi.org/10.1007/s004930070002), *Biased Positional Games for Which Random Strategies are Nearly Optimal*


### Maker–Breaker Scoring Positional Games

`PaperLib.Combinatorics.PositionalGame.ScoringGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/ScoringGame.lean) · 19 public theorems · 3 definitions · 1,137 lines

Theory of combinatorial Maker–Breaker scoring positional games played on a finite board `B : Finset X` with winning-set family `𝒲 : Finset (Finset X)`. Players alternate claiming unclaimed elements of `B \ (M ∪ R)`, where `M` is Maker's claimed set and `R` is Breaker's claimed set; once the board is exhausted, Maker's payoff equals the number `(𝒲.filter (· ⊆ M)).card` of winning sets completely occupied by Maker, which Maker maximizes and Breaker minimizes.

**Main declarations**

- `Combinatorics.scoringGameVal`, `Combinatorics.scoringGameVal_def`, `Combinatorics.scoringGameVal_terminal`, `Combinatorics.scoringGameVal_true_step`, `Combinatorics.scoringGameVal_false_step`
- `Combinatorics.le_scoringGameVal_of_invariant`, `Combinatorics.scoringGameVal_le_of_invariant`
- `Combinatorics.scoringGameVal_mono_family`, `Combinatorics.scoringGameVal_le_card`, `Combinatorics.scoringGameVal_empty_family`
- `Combinatorics.scoringGameVal_false_empty_le_sum`, `Combinatorics.le_scoringGameVal_true_empty_sub`
- `Combinatorics.scoringGameVal_pos_iff_makerWins`, `Combinatorics.scoringGameVal_eq_zero_iff_breakerWins`, `Combinatorics.scoringGameVal_true_empty_eq_zero_of_sum_lt`
- `Combinatorics.scoringGameVal_fin_three_fork_true`, `Combinatorics.scoringGameVal_fin_three_fork_false`, `Combinatorics.scoringGameVal_fin_four_pairs_true`, `Combinatorics.scoringGameVal_fin_four_singletons_false`, `Combinatorics.scoringGameVal_fin_four_es_witness`

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Erdös & Selfridge 1973](https://doi.org/10.1016/0097-3165(73)90005-8), *On a combinatorial game*; [Alon, Krivelevich, Spencer & Szabó 2005](https://doi.org/10.37236/1948), *Discrepancy Games*


### Biased Maker–Breaker Positional Games

`PaperLib.Combinatorics.PositionalGame.TurnBiasedGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/TurnBiasedGame.lean) · 52 public theorems · 4 definitions · 1,332 lines

Biased `(p, q)` Maker–Breaker positional games played on a finite ground type `X` with winning family $\mathcal{F} \subseteq \mathcal{P}(X)$. At each round, if unclaimed elements remain in $U(M, B) = X \setminus (M \cup B)$, Maker claims $\min(p, |U(M, B)|)$ unclaimed elements on Maker's turn (`true`) and Breaker claims $\min(q, |U(M, B)|)$ unclaimed elements on Breaker's turn (`false`). When the board is exhausted ($U(M, B) = \emptyset$), Maker wins if and only if Maker's claimed set `M` contains some winning set $S \in \mathcal{F}$, and Breaker wins otherwise.

**Main declarations**

- `Combinatorics.TurnMakerWinsFrom`, `Combinatorics.TurnBreakerWinsFrom`, `Combinatorics.TurnMakerWins`, `Combinatorics.TurnBreakerWins`, `Combinatorics.turnMakerWins_def`, `Combinatorics.turnBreakerWins_def`, `Combinatorics.turnMakerWinsFrom_terminal_iff`, `Combinatorics.turnMakerWinsFrom_true_iff`, `Combinatorics.turnMakerWinsFrom_false_iff`, `Combinatorics.turnBreakerWinsFrom_terminal_iff`, `Combinatorics.turnBreakerWinsFrom_true_iff`, `Combinatorics.turnBreakerWinsFrom_false_iff`, `Combinatorics.not_turnMakerWinsFrom_zero_left`, `Combinatorics.not_turnMakerWinsFrom_zero_right`, `Combinatorics.not_turnBreakerWinsFrom_zero_left`, `Combinatorics.not_turnBreakerWinsFrom_zero_right`, `Combinatorics.not_turnMakerWins_zero_left`, `Combinatorics.not_turnMakerWins_zero_right`, `Combinatorics.not_turnBreakerWins_zero_left`, `Combinatorics.not_turnBreakerWins_zero_right`
- `Combinatorics.turnBreakerWinsFrom_iff_not_makerWinsFrom`, `Combinatorics.turnMakerWinsFrom_iff_not_breakerWinsFrom`, `Combinatorics.turnBreakerWins_iff_not_makerWins`, `Combinatorics.turnMakerWins_iff_not_breakerWins`
- `Combinatorics.TurnMakerWinsFrom.of_mem`, `Combinatorics.TurnBreakerWinsFrom.of_hitting`, `Combinatorics.TurnMakerWinsFrom.mono`, `Combinatorics.TurnBreakerWinsFrom.mono`, `Combinatorics.TurnMakerWinsFrom.mono_family`, `Combinatorics.TurnBreakerWinsFrom.anti_family`, `Combinatorics.TurnMakerWins.mono_family`, `Combinatorics.TurnBreakerWins.anti_family`, `Combinatorics.TurnMakerWins.mono_bias`, `Combinatorics.TurnBreakerWins.mono_bias`, `Combinatorics.TurnMakerWins.asFirst_of_asSecond`, `Combinatorics.TurnBreakerWins.asFirst_of_asSecond`, `Combinatorics.TurnMakerWinsFrom.of_embedding`, `Combinatorics.TurnMakerWins.of_embedding`, `Combinatorics.TurnBreakerWins.anti_embedding`, `Combinatorics.turnMakerWinsFrom_map_iff`, `Combinatorics.turnBreakerWinsFrom_map_iff`, `Combinatorics.turnMakerWins_mapFamily_iff`, `Combinatorics.turnBreakerWins_mapFamily_iff`, `Combinatorics.turnMakerWinsFrom_of_invariant`, `Combinatorics.turnMakerWins_of_invariant`, `Combinatorics.turnBreakerWinsFrom_of_invariant`, `Combinatorics.turnBreakerWins_of_invariant`
- `Combinatorics.turnMakerWinsFrom_transversalDual_iff`, `Combinatorics.turnMakerWins_transversalDual_iff`
- `Combinatorics.turnBreakerWinsFrom_one_of_two_le_card`, `Combinatorics.turnBreakerWins_one_of_two_le_card`, `Combinatorics.turnBreakerWinsFrom_one_one_of_card_le_two`
- `Combinatorics.exists_turnMakerWins_fin_two`, `Combinatorics.exists_not_turnMakerWins_fin_two`, `Combinatorics.exists_turnBreakerWins_fin_two`, `Combinatorics.exists_not_turnBreakerWins_fin_two`

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Chvátal & Erdös 1978](https://doi.org/10.1016/s0167-5060(08)70335-2), *Biased Positional Games*; [Bednarska & Łuczak 2000](https://doi.org/10.1007/s004930070002), *Biased Positional Games for Which Random Strategies are Nearly Optimal*; [Bednarska & Pikhurko 2004](https://doi.org/10.1016/j.ejc.2003.12.015), *Biased positional games on matroids*


### Breaker Threshold Biases for Turn-Parameterized Maker–Breaker Games

`PaperLib.Combinatorics.PositionalGame.TurnBiasedThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PositionalGame/TurnBiasedThreshold.lean) · 7 public theorems · 2 definitions · 207 lines

Flags: 1 formalization caveat

Extended (`ℕ∞`) and natural-number (`ℕ`) Breaker threshold biases for `(p, q)`-biased Maker–Breaker positional games with explicit starting-player parameter `isMakerStart : Bool`, together with first-player advantage, local-degree upper bounds, and separating examples on `Fin 3`.

**Main declarations**

- `Combinatorics.turnBreakerThresholdENat`, `Combinatorics.turnBreakerThreshold`, `Combinatorics.turnBreakerThresholdENat_def`, `Combinatorics.turnBreakerThreshold_def`, `Combinatorics.turnBreakerWins_one_card_false`, `Combinatorics.turnBreakerWins_iff_le_breakerThreshold`, `Combinatorics.turnBreakerThresholdENat_false_le_true`, `Combinatorics.turnBreakerThreshold_false_le_true`, `Combinatorics.turnBreakerThreshold_le_of_two_le_card`, `Combinatorics.turnBreakerThresholdENat_eq_natCast_of_exists`
- `Combinatorics.turnBreakerThreshold_sperner_pair_fin_three_false`, `Combinatorics.turnBreakerThreshold_sperner_pair_fin_three_true`

**Sources**: [Hefetz, Krivelevich, Stojaković & Szabó 2014](https://doi.org/10.1007/978-3-0348-0825-5), *Positional Games*; [Beck 2008](https://doi.org/10.1017/cbo9780511735202), *Combinatorial Games*; [Chvátal & Erdös 1978](https://doi.org/10.1016/s0167-5060(08)70335-2), *Biased Positional Games*; [Bednarska & Łuczak 2001](https://doi.org/10.1002/1098-2418(200103)18:2<141::aid-rsa1002>3.0.co;2-w), *Biased positional games and the phase transition*; [Bednarska & Pikhurko 2004](https://doi.org/10.1016/j.ejc.2003.12.015), *Biased positional games on matroids*


