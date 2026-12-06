# Determinacy

Area `PaperLib.SetTheory.Determinacy` of DeepMind's PaperLib: 9 modules, 404 public theorems, 145 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GaleStewartDiffOpenWadge/DifferenceDeterminacy` | 21 | Transfinite Hausdorff Difference Hierarchy and Open Boolean Determinacy |
| `GaleStewartDiffOpenWadge/OpenTreeRank` | 18 | Direct Gale–Stewart Open and Closed Determinacy on Pruned Trees |
| `GaleStewartDiffOpenWadge/WadgeUltrafilterGame` | 16 | Wadge Semi-Linearity, Martin–Monk Well-Foundedness, and Free Ultrafilter Block Games |
| `GaleStewartOpen/BanachMazurDeterminacy` | 29 | Banach–Mazur Game (Oxtoby's Theorem) and Non-Determined Games under Choice |
| `GaleStewartOpen/OpenClosedDeterminacy` | 80 | Gale–Stewart Open, Closed, and Finite-Horizon Determinacy on Pruned Trees |
| `SuslinADPlus` | 86 | $\kappa$-Suslin Sets, Leftmost-Branch Uniformization, $\infty$-Borel Sets, and $\mathrm{AD}^+$ |
| `WadgeCodingSuslin` | 41 | Wadge Comparison Games, Martin–Monk for `<_W`, and Moschovakis's Coding Lemma |
| `WadgeHierarchyLouveauGame/WadgeMartinUnfolding` | 33 | Wadge–Lipschitz Games, Self-Dual Clopen Partitions, and Martin Borel Unfolding |
| `WadgeLipschitzHierarchy/WadgeHierarchy` | 80 | Wadge Games, Semi-Linear Ordering, Martin–Monk Well-Foundedness, and Davis Determinacy |

### Transfinite Hausdorff Difference Hierarchy and Open Boolean Determinacy

`PaperLib.SetTheory.Determinacy.GaleStewartDiffOpenWadge.DifferenceDeterminacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Determinacy/GaleStewartDiffOpenWadge/DifferenceDeterminacy.lean) · 21 public theorems · 21 definitions · 1,210 lines

Develops under standard Lean axioms the transfinite Hausdorff difference hierarchy and its determinacy on both full sequence spaces `ℕ → A` and arbitrary pruned trees `T`:

- transfinite ordinal parity (`ordinalParity`) and transfinite Hausdorff differences (`ordHausdorffDiff`) with exact successor recurrences (`ordHausdorffDiff_add_one_eq_biUnion_sdiff`, `ordHausdorffDiff_add_one_of_subset`),
- finite equivalence between `ordHausdorffDiff` and `Descriptive.hausdorffDiff` via `chainToOrdSeq` (`ordHausdorffDiff_eq_hausdorffDiff_of_isChain`, `isOpenBooleanComb_exists_ordHausdorffDiff`),
- universe-polymorphic prefix-free strategy grafting and transfinite induction yielding determinacy of `ordHausdorffDiff α B` and `(ordHausdorffDiff α B)ᶜ` for every ordinal `α` and every discrete alphabet `A` (`isDetermined_ordHausdorffDiff_and_compl`),
- pruned-tree transfinite Hausdorff difference determinacy (`isDeterminedIn_ordHausdorffDiff_and_compl`), and
- the combined determinacy package (`galeStewart_closedOpenDiff_determined`) including a concrete non-open non-closed open-Boolean witness on Baire space `ℕ → ℕ`.

**Public declarations** (extracted from source; the module docstring lists none)

`ordinalParity`, `ordHausdorffDiff`, `ordHausdorffDiff_add_one_eq_biUnion_sdiff`, `ordHausdorffDiff_add_one_of_subset`, `chainToOrdSeq`, `ordHausdorffDiff_eq_hausdorffDiff_of_isChain`, `isOpenBooleanComb_exists_ordHausdorffDiff`, `isDetermined_ordHausdorffDiff_and_compl`, `isDeterminedIn_ordHausdorffDiff_and_compl`, `galeStewart_closedOpenDiff_determined`

**Literature-linked results**

- *theorem, close match* — Determinacy of the transfinite Hausdorff difference hierarchy and finite Boolean combinations of open sets. (3 declarations; Kechris 1995)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Gale & Stewart 1953](https://doi.org/10.1515/9781400881970-014), *13. Infinite Games with Perfect Information*; [Moschovakis 2009](https://doi.org/10.1090/surv/155), *Descriptive Set Theory*


### Direct Gale–Stewart Open and Closed Determinacy on Pruned Trees

`PaperLib.SetTheory.Determinacy.GaleStewartDiffOpenWadge.OpenTreeRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Determinacy/GaleStewartDiffOpenWadge/OpenTreeRank.lean) · 18 public theorems · 9 definitions · 582 lines

Develops under standard Lean axioms direct Gale–Stewart determinacy on arbitrary pruned trees (`Descriptive.PrunedTree`):

- subtree restriction (`subPrunedTree`),
- Moschovakis one-step and transfinite winning-position operators (`openWinStepTree`, `openWinPosTree`, `openWinPosTreeInf`),
- Hartogs stabilization at cardinality `≤ max ℵ₀ #T.Alpha` (`exists_openWinPosTree_stabilize_card`),
- entering ordinal game rank (`openWinRankTree`),
- direct open determinacy on pruned trees (`galeStewart_open_determinedIn_tree`), and
- first-move subtree decomposition (`isDeterminedIn_of_forall_firstMove_tree`) yielding direct closed determinacy on pruned trees (`galeStewart_closed_determinedIn_tree`).

**Public declarations** (extracted from source; the module docstring lists none)

`subPrunedTree`, `openWinStepTree`, `openWinPosTree`, `openWinPosTree_mono`, `openWinPosTreeInf`, `exists_openWinPosTree_stabilize_card`, `openWinStepTree_openWinPosTreeInf`, `openWinRankTree`, `galeStewart_open_determinedIn_tree`, `galeStewart_closed_determinedIn_tree`

**Literature-linked results**

- *theorem, exact match* — Direct Gale–Stewart open and closed determinacy on arbitrary pruned trees. (2 declarations; Gale & Stewart 1953)

**Sources**: [Gale & Stewart 1953](https://doi.org/10.1515/9781400881970-014), *13. Infinite Games with Perfect Information*; [Moschovakis 2009](https://doi.org/10.1090/surv/155), *Descriptive Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Wadge Semi-Linearity, Martin–Monk Well-Foundedness, and Free Ultrafilter Block Games

`PaperLib.SetTheory.Determinacy.GaleStewartDiffOpenWadge.WadgeUltrafilterGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Determinacy/GaleStewartDiffOpenWadge/WadgeUltrafilterGame.lean) · 16 public theorems · 8 definitions · 512 lines

Develops under standard Lean axioms:

- the free ultrafilter block game `ultrafilterBlockGame` on `ℕ → ℕ` with cumulative block endpoints `ultrafilterBlockBound` and Player I even-block union `ultrafilterPlayerOneSet`,
- Choice non-determinacy via parity-shifted play pairs for every free ultrafilter (`not_isDetermined_ultrafilterBlockGame`, `not_isDetermined_ultrafilterBlockGame_of_nonprincipal`, `exists_not_isDetermined_ultrafilterBlockGame`),
- bridges to `SetTheory.WadgeMeasurablePcfGen.{lipschitzGame,wadgeGame,wadgeJoin}` establishing Wadge semi-linearity (`wadgeSemiLinear_of_game_determined`, `wadgeSemiLinear_borel_baire_cantor`),
- Martin–Monk well-foundedness of `<_L` and `<_W` on Borel subsets (`martinMonk_wellFoundedOn_borel`),
- concrete self-dual and non-self-dual join witnesses (`wadgeJoin_nat_selfDual_witness`), and
- the combined principle witness (`wadgeGame_semilinearOrdering_principle_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`ultrafilterBlockBound`, `ultrafilterPlayerOneSet`, `ultrafilterBlockGame`, `not_isDetermined_ultrafilterBlockGame`, `not_isDetermined_ultrafilterBlockGame_of_nonprincipal`, `exists_not_isDetermined_ultrafilterBlockGame`, `wadgeSemiLinear_of_game_determined`, `wadgeSemiLinear_borel_baire_cantor`, `martinMonk_wellFoundedOn_borel`, `wadgeJoin_nat_selfDual_witness`, `wadgeGame_semilinearOrdering_principle_witness`

**Literature-linked results**

- *theorem, close match* — Choice non-determinacy via free ultrafilter block games on Baire space. (3 declarations; Kechris 1995)
- *theorem, exact match* — Wadge semi-linearity and Martin–Monk well-foundedness for Borel sets. (3 declarations; van Wesep 1978)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [van Wesep 1978](https://doi.org/10.1007/bfb0069298), *Wadge degrees and descriptive set theory*; [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*


### Banach–Mazur Game (Oxtoby's Theorem) and Non-Determined Games under Choice

`PaperLib.SetTheory.Determinacy.GaleStewartOpen.BanachMazurDeterminacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Determinacy/GaleStewartOpen/BanachMazurDeterminacy.lean) · 29 public theorems · 15 definitions · 975 lines

This module builds on pruned-tree Gale–Stewart games from `OpenClosedDeterminacy` to formalize under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Banach–Mazur game and Oxtoby's category characterization**: `PaperLib.SetTheory.Determinacy.BanachMazurGame` on descending sequences of nonempty open sets in any nonempty topological space, Oxtoby's theorem `banachMazur_playerTwo_wins_iff_comeager` via Zorn's lemma, the dual Player I forcing characterization `banachMazur_playerOne_forces_iff_exists_open_meager`, and corollaries for dense open and closed sets.
2. **Undetermined games under Choice and concrete examples**: `PaperLib.SetTheory.Determinacy.exists_nonDeterminedGame_underChoice` on the full binary tree, together with proper pruned subtree examples on `noConsecTrueTree`.

**Main definitions**

- `PaperLib.SetTheory.Determinacy.NonemptyOpen`: subtype of nonempty open subsets of a topological space `X`.
- `PaperLib.SetTheory.Determinacy.banachMazurTree`: descriptive tree of descending finite chains of nonempty open subsets of `X`.
- `PaperLib.SetTheory.Determinacy.BanachMazurGame`: the topological Banach–Mazur game `BM(X, S)` as a `GaleStewartGame (NonemptyOpen X)`.
- `PaperLib.SetTheory.Determinacy.fullTreeGame`: Gale–Stewart game on the full tree `⊤` over an alphabet `A`.
- `PaperLib.SetTheory.Determinacy.bodyTopHomeomorph`: canonical homeomorphism between `Descriptive.Tree.body (⊤ : Descriptive.tree A)` and `ℕ → A`.
- `PaperLib.SetTheory.Determinacy.noConsecTrueTree`: pruned proper subtree of `⊤` on `Bool` forbidding consecutive `true` entries.

**Main results**

- `PaperLib.SetTheory.Determinacy.isPruned_banachMazurTree`: `banachMazurTree X` is pruned over any nonempty topological space `X`.
- `PaperLib.SetTheory.Determinacy.banachMazur_playerTwo_wins_iff_comeager` and `PaperLib.SetTheory.Determinacy.banachMazur_playerTwo_wins_iff_mem_residual`: Oxtoby's theorem characterizing Player II winning strategies by comeagerness / membership in `residual X`.
- `PaperLib.SetTheory.Determinacy.banachMazur_playerOne_forces_iff_exists_open_meager`: dual Player I forcing characterization via locally meager nonempty open intersections.
- `PaperLib.SetTheory.Determinacy.exists_nonDeterminedGame_underChoice` and `PaperLib.SetTheory.Determinacy.exists_nonDeterminedGame_fullTree`: existence of a non-determined Gale–Stewart game on `Bool` under standard Lean axioms.
- `PaperLib.SetTheory.Determinacy.exists_properSubtree_isWinningOne_bool` and `PaperLib.SetTheory.Determinacy.exists_properSubtree_isWinningTwo_bool`: explicit winning strategy examples on `noConsecTrueTree`.

**Literature-linked results**

- *theorem, exact match* — Oxtoby's theorem characterizing Player I and Player II winning strategies in the Banach–Mazur game via meagerness and comeagerness. (4 declarations; Oxtoby 1958)
- *theorem, exact match* — Gale–Stewart construction of a non-determined infinite game under the Axiom of Choice. (2 declarations; Gale & Stewart 1953)

**Sources**: [Oxtoby 1958](https://doi.org/10.1515/9781400882151-009), *7. THE BANACH-MAZUR GAME AND BANACH CATEGORY THEOREM*; [Gale & Stewart 1953](https://doi.org/10.1515/9781400881970-014), *13. Infinite Games with Perfect Information*; [Oxtoby 1971](https://doi.org/10.1007/978-1-4615-9964-7), *Measure and Category*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Gale–Stewart Open, Closed, and Finite-Horizon Determinacy on Pruned Trees

`PaperLib.SetTheory.Determinacy.GaleStewartOpen.OpenClosedDeterminacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Determinacy/GaleStewartOpen/OpenClosedDeterminacy.lean) · 80 public theorems · 31 definitions · 1,294 lines

This module develops infinite two-player Gale–Stewart games on arbitrary pruned descriptive trees, together with Gale–Stewart open, closed, finite-horizon, and continuous-payoff determinacy:

1. **Pruned-tree Gale–Stewart games, strategies, quasistrategies, and first-move duality**: `GaleStewartGame`, legal strategies `StrategyOne` and `StrategyTwo`, unique strategic plays `playAgainst`, winning predicates `IsWinningOne`, `IsWinningTwo`, and `IsDetermined`, mutual exclusivity `not_isWinningOne_and_isWinningTwo`, payoff monotonicity/antitonicity, quasistrategies `IsQuasistrategyOne` and `IsQuasistrategyTwo` with full strategy-quasistrategy equivalences, and subgame / first-move duality (`GaleStewartGame.compl`, `GaleStewartGame.subgame`, `GaleStewartGame.firstMoveDual`).
2. **Open, closed, finite-horizon, and continuous-payoff determinacy**: `galeStewart_openPayoff_determined` on arbitrary pruned game trees over discrete alphabets, `galeStewart_closedPayoff_determined` via first-move duality, Zermelo's finite-horizon determinacy `zermelo_finiteHorizon_determined`, and clopen / continuous Boolean payoff determinacy.

**Public declarations** (extracted from source; the module docstring lists none)

`GaleStewartGame`, `GaleStewartGame.nonempty_body`, `GaleStewartGame.withPayoff`, `EvenNode`, `OddNode`, `StrategyOne`, `StrategyTwo`, `defaultStrategyOne`, `defaultStrategyTwo`, `FollowsStrategyOne`, `FollowsStrategyTwo`, `playAgainstHist`, `playAgainstSeq`, `playAgainst`, `followsStrategyOne_playAgainst`, `followsStrategyTwo_playAgainst`, `eq_playAgainst_of_followsStrategyOne_of_followsStrategyTwo`, `existsUnique_followsStrategyOne_and_followsStrategyTwo`, `exists_strategyTwo_followsStrategyTwo_of_mem_body`, `exists_strategyOne_followsStrategyOne_of_mem_body`, `IsWinningOne`, `isWinningOne_iff_forall_playAgainst`, `IsWinningTwo`, `isWinningTwo_iff_forall_playAgainst`, `IsDetermined`, `IsWinningOne.not_isWinningTwo`, `not_isWinningOne_and_isWinningTwo`, `IsWinningOne.mono`, `IsWinningTwo.anti`, `IsQuasistrategyOne`, `IsQuasistrategyOne.isPruned`, `IsQuasistrategyTwo`, `IsQuasistrategyTwo.isPruned`, `IsWinningQuasistrategyOne`, `IsWinningQuasistrategyTwo`, `quasistrategyOfStrategyOne`, `isWinningQuasistrategyOne_of_isWinningOne`, `exists_isWinningOne_of_isWinningQuasistrategyOne`, `exists_winningStrategyOne_iff_exists_winningQuasistrategyOne`, `quasistrategyOfStrategyTwo` …

**Literature-linked results**

- *theorem, exact match* — Equivalence between winning strategies and winning quasistrategies on pruned trees. (2 declarations; Kechris 1995)

**Sources**: [Gale & Stewart 1953](https://doi.org/10.1515/9781400881970-014), *13. Infinite Games with Perfect Information*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### $\kappa$-Suslin Sets, Leftmost-Branch Uniformization, $\infty$-Borel Sets, and $\mathrm{AD}^+$

`PaperLib.SetTheory.Determinacy.SuslinADPlus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Determinacy/SuslinADPlus.lean) · 86 public theorems · 27 definitions · 1,498 lines

Under standard Lean axioms, descriptive set theory and Woodin's $\mathrm{AD}^+$ foundations over Baire space $\mathbb{N}^\omega$:

1. **$\kappa$-Suslin sets and Suslin cardinals (`Descriptive`)**: `IsPrefixClosedTree`, `suslinTreeProj`, `IsKappaSuslin`, `IsSuslin`, `IsSuslinCardinal`, closure under monotonicity, intersections, and unions, Suslin's characterization of analytic sets (`isKappaSuslin_aleph0_iff_analyticSet`), and concrete Suslin cardinal witnesses `isSuslinCardinal_one` and `isSuslinCardinal_aleph0`.
2. **Leftmost-branch tree uniformization (`Descriptive`)**: `exists_leftmost_branch_of_mem_suslinTreeProj` and `suslinTree_uniformization` for trees on `ℕ × α` with well-ordered witness alphabet `α`.
3. **$\infty$-Borel sets and Lusin–Sierpiński unfolding (`Descriptive`)**: `InfinityBorelCode`, `InfinityBorelCode.eval`, `IsInfinityBorel`, `OrdInfinityBorelCode`, Borel containment (`MeasurableSet.isInfinityBorel`), and the Lusin–Sierpiński theorem that every $\kappa$-Suslin set is $\infty$-Borel (`IsKappaSuslin.isInfinityBorel`, `IsSuslin.isInfinityBorel`).
4. **Ordinal determinacy and Woodin's $\mathrm{AD}^+$ (`Descriptive`, `ZFSet`, `ZFClass`)**: `OrdinalDeterminacy`, `IsOpen.ordinalDeterminacy`, `AxiomADPlus`, `AxiomADPlus.isInfinityBorel`, `AxiomADPlus.toRealDeterminacy`, `not_axiomADPlus`, `ZFSet`-encodings of $\infty$-Borel codes and ordinal strategies, `ZFClass.SatisfiesInfinityBorel`, `ZFClass.SatisfiesOrdinalDeterminacy`, `ZFClass.SatisfiesADPlus`, `ZFClass.not_satisfiesADPlus_univ`, full model witness `ZFClass.openADPlusModel_satisfiesADPlus`, and `ZFClass.exists_satisfiesDC_realDet_not_adPlus`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsPrefixClosedTree`, `suslinTreeProj`, `IsKappaSuslin`, `IsSuslin`, `IsSuslinCardinal`, `IsClosed.isKappaSuslin_one`, `isKappaSuslin_aleph0_of_exists_isClosed_proj`, `isKappaSuslin_aleph0_iff_analyticSet`, `IsKappaSuslin.isSuslin`, `isSuslin_of_analyticSet`, `isSuslin_of_measurableSet`, `IsKappaSuslin.mono`, `IsKappaSuslin.mul_inter`, `IsKappaSuslin.inter`, `IsKappaSuslin.add_union`, `IsKappaSuslin.union`, `IsSuslin.inter`, `IsSuslin.union`, `isSuslinCardinal_one`, `isSuslinCardinal_aleph0`, `exists_leftmost_branch_of_mem_suslinTreeProj`, `suslinTree_uniformization`, `InfinityBorelCode`, `InfinityBorelCode.eval`, `IsInfinityBorel`, `MeasurableSet.isInfinityBorel`, `IsKappaSuslin.isInfinityBorel`, `IsSuslin.isInfinityBorel`, `OrdInfinityBorelCode`, `OrdInfinityBorelCode.eval`, `OrdInfinityBorelCode.IsOpenCode`, `IsOpen.exists_ordInfinityBorelCode_isOpenCode`, `OrdinalDeterminacy`, `IsOpen.ordinalDeterminacy`, `AxiomADPlus`, `AxiomADPlus.isInfinityBorel`, `AxiomADPlus.toRealDeterminacy`, `not_axiomADPlus`, `ordToIio`, `listNatToZFSet` …

**Literature-linked results**

- *theorem, exact match* — κ-Suslin sets, Suslin's characterization of analytic sets as ℵ_0-Suslin, and leftmost-branch tree uniformization. (4 declarations; Kechris 1995)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Woodin 1999](https://doi.org/10.1515/9783110804737), *The Axiom of Determinacy, Forcing Axioms, and the Nonstationary Ideal*; [Larson 2004](https://doi.org/10.1090/ulect/032), *The Stationary Tower: Notes on a Course by W. Hugh Woodin*; [Kanamori 1997](https://doi.org/10.1007/978-3-662-13167-1), *The Higher Infinite*


### Wadge Comparison Games, Martin–Monk for `<_W`, and Moschovakis's Coding Lemma

`PaperLib.SetTheory.Determinacy.WadgeCodingSuslin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Determinacy/WadgeCodingSuslin.lean) · 41 public theorems · 22 definitions · 1,259 lines

Flags: 2 formalization caveats

Under standard Lean axioms, descriptive set theory and determinacy foundations over Baire space $\mathbb{N}^\omega$:

1. **Wadge comparison game and Wadge's lemma (`Descriptive`)**: Player II's pass/output comparison game `wadgePayoff X Y`, Borel measurability of `wadgePayoff X Y` for Borel `X, Y`, continuous reduction extraction (`wadgeReducible_of_winningTwo_wadgePayoff`, `wadgeReducible_compl_of_winningOne_wadgePayoff`), and Wadge's semi-linear ordering lemma (`wadgeReducible_or_compl_of_isDetermined`), complementing Borel Wadge semi-linearity in `ProjectiveDeterminacy`.
2. **Martin–Monk well-foundedness of `<_W` and Borel Wadge rank (`Descriptive`)**: `not_exists_wadgeStrictLT_descending`, `wellFoundedOn_wadgeStrictLT`, `wellFoundedOn_wadgeStrictLT_of_determinacy`, `wellFoundedOn_wadgeStrictLT_measurableSet`, and the ordinal rank `borelWadgeRank` on Borel sets with concrete rank witnesses.
3. **Moschovakis prewellorderings, coding systems, and the Coding Lemma (`Descriptive`)**: `IsPrewellordering`, `IsUniversalFor`, `IsBoldfaceAdequate`, `IsCodingSystem`, Kleene's recursion theorem (`IsCodingSystem.exists_recursion_code`), `HasPrewellorderingBoundedness`, `hasPrewellorderingBoundedness_of_not_analyticSet`, `moschovakis_coding_lemma`, `moschovakis_coding_lemma_global`, the universal analytic coding system `isCodingSystem_analyticSet`, and the non-degenerate witness `exists_moschovakis_coding_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`wadgeNextNonzero`, `wadgeStep`, `wadgeHasInfOutputs`, `wadgeDecode`, `wadgePayoff`, `measurableSet_wadgePayoff`, `isDetermined_wadgePayoff_of_measurableSet`, `wadgeReducible_of_winningTwo_wadgePayoff`, `wadgeReducible_compl_of_winningOne_wadgePayoff`, `wadgeReducible_or_compl_of_isDetermined`, `not_exists_wadgeStrictLT_descending`, `wellFoundedOn_wadgeStrictLT`, `wellFoundedOn_wadgeStrictLT_of_determinacy`, `wellFoundedOn_wadgeStrictLT_measurableSet`, `borelWadgeRank`, `borelWadgeRank_lt_of_wadgeStrictLT`, `borelWadgeRank_empty_lt_eval_zero`, `borelWadgeRank_clopen_lt_open`, `IsPrewellordering`, `IsPrewellordering.rank`, `IsPrewellordering.rank_lt_iff`, `IsPrewellordering.rank_le_iff`, `IsUniversalFor`, `IsBoldfaceAdequate`, `IsCodingSystem`, `IsCodingSystem.exists_recursion_code`, `HasPrewellorderingBoundedness`, `hasPrewellorderingBoundedness_of_not_analyticSet`, `moschovakisGoodSection`, `moschovakisGoodCode`, `moschovakisCodingPayoff`, `moschovakis_coding_lemma`, `moschovakis_coding_lemma_global`, `isBoldfaceAdequate_analyticSet`, `analyticUnivSet`, `analyticSmn`, `isCodingSystem_analyticSet`, `exists_moschovakis_coding_witness`

**Literature-linked results**

- *theorem, exact match* — Wadge comparison games, Wadge's semi-linearity lemma, Martin–Monk well-foundedness of &lt;_W, and Borel Wadge rank. (7 declarations; van Wesep 1978)
- *theorem, exact match* — Moschovakis's Coding Lemma for prewellorderings under determinacy. (3 declarations; Moschovakis 1970)

**Sources**: [van Wesep 1978](https://doi.org/10.1007/bfb0069298), *Wadge degrees and descriptive set theory*; [Moschovakis 1970](https://doi.org/10.1016/s0049-237x(08)71930-x), *Determinacy and Prewellorderings of the Continuum*; [Moschovakis 2009](https://doi.org/10.1090/surv/155), *Descriptive Set Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Wadge–Lipschitz Games, Self-Dual Clopen Partitions, and Martin Borel Unfolding

`PaperLib.SetTheory.Determinacy.WadgeHierarchyLouveauGame.WadgeMartinUnfolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Determinacy/WadgeHierarchyLouveauGame/WadgeMartinUnfolding.lean) · 33 public theorems · 8 definitions · 1,369 lines

This module develops the structural theory of Wadge–Lipschitz games, self-dual Borel degrees via Steel–Van Wesep diagonalization, and Martin's closed/open/Borel unfolding determinacy on pruned trees, proved entirely under standard Lean axioms.

**Main declarations**

- `SetTheory.HyperfiniteWadgeLusin.selfDualPrefixTree`, `SetTheory.HyperfiniteWadgeLusin.selfDualDescriptiveTree`, `SetTheory.HyperfiniteWadgeLusin.selfDualMinimalExit`: the prefix-closed tree of words `w` such that `A ≤_W (prependWord w ⁻¹' A)` and its minimal nonempty exit-prefix antichain.
- `SetTheory.HyperfiniteWadgeLusin.wadgeLemma_determinedDiff_semiLinearOrdering`: unified semi-linear ordering and Martin–Monk well-foundedness for determined symmetric-difference Lipschitz games, Wadge games with passing, Borel sets over countable discrete alphabets, Hausdorff differences `hausdorffDiff`, and the open Boolean algebra `IsOpenBooleanComb`.
- `SetTheory.HyperfiniteWadgeLusin.wellFounded_selfDualPrefixTree_of_isWadgeSelfDual`, `SetTheory.HyperfiniteWadgeLusin.selfDualWadge_clopenPartition_lipschitzSplit`, `SetTheory.HyperfiniteWadgeLusin.selfDualWadge_cantor_wadgeJoin_split`: well-foundedness of `selfDualPrefixTree A` for Borel Wadge self-dual sets `A` (via continuous Baire-obstruction diagonalization), the induced pairwise-disjoint clopen minimal-exit partition with strict Lipschitz/Wadge drop and `≤_L Aᶜ`, existence of a maximal node splitting into strictly simpler branches, and the Cantor-space `wadgeJoin` decomposition into complementary non-self-dual Borel sets.
- `SetTheory.HyperfiniteWadgeLusin.exists_openUnraveling`, `SetTheory.HyperfiniteWadgeLusin.closedOpenUnfolding_martinStep_determinacy`, `SetTheory.HyperfiniteWadgeLusin.isDeterminedIn_continuous_preimage_borel`: Martin's closed and open unraveling determinacy on arbitrary pruned trees and determinacy of continuous Borel pullbacks on pruned-tree bodies.
- Non-vacuity and sharpness witnesses on Cantor space `ℕ → Bool` and `Descriptive.baireTree`.

**Literature-linked results**

- *theorem, close match* — Steel–Van Wesep structural analysis of self-dual Borel Wadge degrees via well-founded exit trees and clopen partitions. (2 declarations; Steel 1980)
- *theorem, close match* — Wadge–Lipschitz semi-linearity and Martin–Monk well-foundedness for determined symmetric-difference games. (2 declarations; van Wesep 1978)
- *theorem, close match* — Martin's open/closed unfolding step for Borel determinacy on pruned trees. (2 declarations; Martin 1985)

**Sources**: [Steel 1980](https://doi.org/10.4064/fm-108-2-83-88), *Analytic sets and Borel isomorphisms*; [van Wesep 1978](https://doi.org/10.1007/bfb0069298), *Wadge degrees and descriptive set theory*; [Martin 1985](https://doi.org/10.1090/pspum/042/791065), *A purely inductive proof of Borel determinacy*; [Louveau 2006](https://doi.org/10.1007/bfb0071692), *Some results in the wadge hierarchy of borel sets*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Wadge Games, Semi-Linear Ordering, Martin–Monk Well-Foundedness, and Davis Determinacy

`PaperLib.SetTheory.Determinacy.WadgeLipschitzHierarchy.WadgeHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Determinacy/WadgeLipschitzHierarchy/WadgeHierarchy.lean) · 80 public theorems · 4 definitions · 1,334 lines

This module develops the game-theoretic foundations of the Lipschitz and Wadge hierarchies on sequence spaces `ℕ → A` over discrete alphabets `A`, bridging directly to `Descriptive.lipschitzPayoff`, `Descriptive.wellFoundedOn_lipschitzStrictLT`, and `Descriptive.borel_determinacy` (all proved under standard Lean axioms).

**Main declarations**

- `SetTheory.WadgeMeasurablePcfGen.lipschitzGame`, `SetTheory.WadgeMeasurablePcfGen.lipschitzReduction_iff_playerTwoWins`, `SetTheory.WadgeMeasurablePcfGen.playerOneWins_lipschitzGame_iff`: Lipschitz comparison game and complete strategy characterizations for both players.
- `SetTheory.WadgeMeasurablePcfGen.wadgeEmitSet`, `SetTheory.WadgeMeasurablePcfGen.wadgeGame`, `SetTheory.WadgeMeasurablePcfGen.wadgeReduction_iff_playerTwoWins`, `SetTheory.WadgeMeasurablePcfGen.exists_contractive_of_playerOneWins_wadgeGame`: the Wadge game with finite passing (`Option A`), equivalence between continuous reductions and Player II winning strategies, and contractive reductions from Player I winning strategies.
- `SetTheory.WadgeMeasurablePcfGen.wadgeLemma_determined_semiLinearOrder`, `SetTheory.WadgeMeasurablePcfGen.martinMonk_wellFoundedOn_lipschitzStrictLT`, `SetTheory.WadgeMeasurablePcfGen.martinMonk_wellFoundedOn_wadgeStrictLT`: Wadge's semi-linear ordering lemma from Lipschitz or Wadge game determinacy, and Martin–Monk well-foundedness for both `<_L` and `<_W`.
- `SetTheory.WadgeMeasurablePcfGen.wadgeJoin`, `SetTheory.WadgeMeasurablePcfGen.wadgeReducible_wadgeJoin_iff`, `SetTheory.WadgeMeasurablePcfGen.isLipschitzSelfDual_wadgeJoin_self_compl`, `SetTheory.WadgeMeasurablePcfGen.wadgeStrictLT_wadgeJoin_self_compl`, `SetTheory.WadgeMeasurablePcfGen.wadgeReducible_wadgeJoin_self_compl_of_wadgeStrictLT`: self-dual vs. non-self-dual structure, universal join property, and immediate self-dual successor alternation above non-self-dual pairs.
- `SetTheory.WadgeMeasurablePcfGen.isFσ_of_isOpen_countable`, `SetTheory.WadgeMeasurablePcfGen.isGδ_of_isClosed_countable`, `SetTheory.WadgeMeasurablePcfGen.isDeltaZeroTwo_of_isOpenBooleanComb`, `SetTheory.WadgeMeasurablePcfGen.borel_determinacy_of_countable`, `SetTheory.WadgeMeasurablePcfGen.davis_sigmaZeroTwo_fsigma_determinacy`, `SetTheory.WadgeMeasurablePcfGen.davis_piZeroTwo_gdelta_determinacy`, `SetTheory.WadgeMeasurablePcfGen.davis_deltaZeroTwo_determinacy`, `SetTheory.WadgeMeasurablePcfGen.isDetermined_wadgeGame_of_borel`, `SetTheory.WadgeMeasurablePcfGen.borel_wadgeSemiLinearOrder`, `SetTheory.WadgeMeasurablePcfGen.wellFoundedOn_wadgeStrictLT_borel`: open/closed/Boolean-combination bridges to `Δ^0_2` and unconditional `Σ^0_2`, `Π^0_2`, `Δ^0_2`, and Borel determinacy, Wadge semi-linearity, and Martin–Monk well-foundedness over countable discrete alphabets (including `ℕ → ℕ` and `ℕ → Bool`).
- Concrete non-vacuity and sharpness witnesses separating `wadgeGame` from `lipschitzGame`, exhibiting clopen self-dual sets, non-self-dual open/closed sets, and non-open non-closed `F_σ`/`G_δ` determined payoffs on `ℕ → Bool` and `ℕ → ℕ`.

**Literature-linked results**

- *theorem, exact match* — Lipschitz and Wadge game equivalences, Wadge's lemma, Martin–Monk well-foundedness, and universal property of the Wadge join. (8 declarations; van Wesep 1978)
- *theorem, exact match* — Davis's determinacy theorem for Σ^0_2 (F_σ), Π^0_2 (G_δ), and Δ^0_2 games. (3 declarations; Davis 1964)
- *theorem, exact match* — Martin's Borel determinacy over countable alphabets and Cantor space. (2 declarations; Martin 1975)

**Sources**: [van Wesep 1978](https://doi.org/10.1007/bfb0069298), *Wadge degrees and descriptive set theory*; [Davis 1964](https://doi.org/10.1515/9781400882014-008), *7. Infinite Games of Perfect Information*; [Martin 1975](https://doi.org/10.2307/1971035), *Borel Determinacy*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


