# Linear Order

Area `PaperLib.Order.LinearOrder` of DeepMind's PaperLib: 17 modules, 1,111 public theorems, 236 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BakerGame/Game` | 25 | The Baker--Cantor Game on Ordered Sets |
| `BakerGame/Partition` | 19 | Partition-Calculus and Ordered-Block Theorems for the Baker Game |
| `BakerGame/SigmaWellOrdered` | 43 | $\Gamma$-Free, $\sigma$-Well-Ordered, and $\sigma$-Scattered Linear Orders |
| `CantorIsomorphism` | 59 | Cantor's Isomorphism Theorems, Dedekind Completeness of `ℝ`, and Hausdorff Condensation |
| `Condensation/Basic` | 116 | Condensations of Linear Orders, Cofinal Sequences, and Tails and Heads |
| `Condensation/OrderType` | 88 | Order Types of Linear Orders and Their Arithmetic |
| `Condensation/Product` | 14 | Countable Condensation and Condensed Product on Linear Order Types |
| `HausdorffDenseShuffle` | 64 | Hausdorff $\eta_\alpha$-Sets, Colored Dense Shuffles, and Cantor--Suslin Characterizations |
| `HausdorffRank` | 102 | Generalized Lexicographic Sums, Hausdorff's Rank Hierarchy, and Scattered Linear Orders |
| `HausdorffScatteredHierarchy` | 89 | Hausdorff's Transfinite Hierarchy `VD_α`, Scattered Linear Orders, and Condensation |
| `LocallyFiniteBlock/Basic` | 51 | Locally Finite Blocks in Linear Orders |
| `LocallyFiniteBlock/Classification` | 31 | Order-Isomorphism Classification of Locally Finite Blocks |
| `Scattered/Basic` | 93 | Scattered Linear Orders, Order-Type Operations, and Hausdorff's Dense-Sum Representation |
| `Scattered/Hausdorff` | 70 | Hausdorff's Classification of Countable Scattered Linear Orders |
| `Scattered/NormalForm` | 41 | Infinite Normal-Form Decomposition of Very Discrete Order Types |
| `Scattered/VeryDiscrete` | 130 | The Very Discrete Hierarchy, Hausdorff Rank, and Powers of ω |
| `ScatteredCondensationTower` | 76 | Scattered Linear Orders and the Finite-Interval Hausdorff Condensation Tower |

### The Baker--Cantor Game on Ordered Sets

`PaperLib.Order.LinearOrder.BakerGame.Game` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/BakerGame/Game.lean) · 25 public theorems · 15 definitions · 1,285 lines

Formalization of the infinite two-player interval-nesting game $BG(X, S)$ (Baker's game / Cantor's game) on ordered sets, winning strategies for Players I and II, incompatibility of simultaneous winning strategies, order-isomorphism invariance, and foundational sufficient criteria for Player II to win:

1. Game strategies (`PaperLib.Order.BakerPlayerOneStrategy`, `PaperLib.Order.BakerPlayerTwoStrategy`), legal plays, winning conditions, mutual exclusion (`PaperLib.Order.not_hasWinningBakerStrategyI_and_two`), and transfer along order isomorphisms (`PaperLib.Order.OrderIso.hasWinningBakerStrategyII_iff`).
2. Countable unions of well-ordered subsets (`PaperLib.Order.hasWinningBakerStrategyII_of_iUnion_wellFoundedLT`) and countable subsets (`PaperLib.Order.hasWinningBakerStrategyII_of_countable`).
3. Well-ordered setwise-decreasing unions (`PaperLib.Order.hasWinningBakerStrategyII_iUnion_of_ltSet`) and conversely well-ordered subsets (`PaperLib.Order.hasWinningBakerStrategyII_of_wellFoundedGT`).

**Main declarations**

- `PaperLib.Order.BakerPlayerOneStrategy`, `PaperLib.Order.BakerPlayerOneStrategy.IsLegalPlay`, `PaperLib.Order.BakerPlayerOneStrategy.IsWinningFor`, `PaperLib.Order.HasWinningBakerStrategyI`
- `PaperLib.Order.BakerPlayerTwoStrategy`, `PaperLib.Order.BakerPlayerTwoStrategy.IsLegalPlay`, `PaperLib.Order.BakerPlayerTwoStrategy.IsWinningFor`, `PaperLib.Order.HasWinningBakerStrategyII`
- `PaperLib.Order.not_hasWinningBakerStrategyI_and_two`, `PaperLib.Order.OrderIso.hasWinningBakerStrategyII_iff`
- `PaperLib.Order.hasWinningBakerStrategyII_of_iUnion_wellFoundedLT`, `PaperLib.Order.hasWinningBakerStrategyII_of_countable`, `PaperLib.Order.hasWinningBakerStrategyII_iUnion_of_ltSet`, `PaperLib.Order.hasWinningBakerStrategyII_of_wellFoundedGT`

**Literature-linked results**

- *theorem, close match* — Mutual exclusion of winning strategies for Players I and II, Player II winning strategies on countable unions of well-ordered sets (in particular countable sets), and decreasing-block transfer. (6 declarations; Baker 2007)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baker 2007](https://doi.org/10.1080/0025570x.2007.11953513), *Uncountable Sets and an Infinite Real Number Game*


### Partition-Calculus and Ordered-Block Theorems for the Baker Game

`PaperLib.Order.LinearOrder.BakerGame.Partition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/BakerGame/Partition.lean) · 19 public theorems · 14 definitions · 1,335 lines

This module bridges $\sigma$-well-ordered chains (`PaperLib.Order.LinearOrder.BakerGame.SigmaWellOrdered`) and the Baker--Cantor game $BG(X, S)$ (`PaperLib.Order.LinearOrder.BakerGame.Game`), establishing:

1. **Countable unions and interval clamping**: closure of `PaperLib.Order.HasWinningBakerStrategyII` under empty sets, countable unions (`PaperLib.Order.hasWinningBakerStrategyII_iUnion_nat`), binary unions (`PaperLib.Order.HasWinningBakerStrategyII.union`), and upper-bounded intersections (`PaperLib.Order.HasWinningBakerStrategyII.inter_Iio`).
2. **$\sigma$-well-ordered chains**: Player II has a winning strategy on every $\sigma$-well-ordered subset (`PaperLib.Order.hasWinningBakerStrategyII_of_isSigmaWellOrderedSet`) and on the ambient space whenever $X$ is $\sigma$-well-ordered (`PaperLib.Order.hasWinningBakerStrategyII_of_isSigmaWellOrdered`).
3. **Ordered-block transfer theorems**: if $S = \bigcup_{i \in \iota} S_i$ is decomposed into order-separated blocks ($S_i <_s S_j$ for $i < j$) on each of which Player II wins, and $\iota$ is either well-ordered (`PaperLib.Order.hasWinningBakerStrategyII_iUnion_of_ltSet_wellFoundedLT`) or converse well-ordered (`PaperLib.Order.hasWinningBakerStrategyII_iUnion_of_ltSet_wellFoundedGT`), then Player II has a winning strategy on $S$ (along with the dual decreasing-block version `PaperLib.Order.hasWinningBakerStrategyII_iUnion_of_gtSet_wellFoundedGT`).
4. **Converse $\sigma$-well-ordered and $\sigma$-scattered $\omega_1$-free chains**: via Todorčević's theorem and order duality, Player II wins on any subset whose dual is $\sigma$-well-ordered (`PaperLib.Order.hasWinningBakerStrategyII_of_isSigmaWellOrderedSet_dual`), and in particular on any $\sigma$-scattered, $\omega_1$-free subset (`PaperLib.Order.hasWinningBakerStrategyII_of_isSigmaScatteredSet_of_omega1Free`).
5. **Lexicographic products $\kappa \cdot L$ and cardinality constructions**: Player II wins on every subset of $\kappa \timesₗ L$ when $\kappa$ is well-ordered and Player II wins on every subset of $L$ (`PaperLib.Order.hasWinningBakerStrategyII_lex_prod`, `PaperLib.Order.hasWinningBakerStrategyII_lex_prod_rat`), yielding densely ordered linear orders without endpoints of every infinite cardinality $\kappa$ on which Player II wins on every subset (`PaperLib.Order.exists_denselyOrdered_card_eq_forall_hasWinningBakerStrategyII`), together with concrete witnesses (`PaperLib.Order.hasWinningBakerStrategyII_rat_real`, `PaperLib.Order.hasWinningBakerStrategyII_omega1Dual_lex_rat`, `PaperLib.Order.isEmpty_bakerPlayerTwoStrategy_unitInterval`).

**Main declarations**

- `PaperLib.Order.hasWinningBakerStrategyII_empty`, `PaperLib.Order.hasWinningBakerStrategyII_iUnion_nat`, `PaperLib.Order.HasWinningBakerStrategyII.iUnion_nat`, `PaperLib.Order.HasWinningBakerStrategyII.union`, `PaperLib.Order.HasWinningBakerStrategyII.inter_Iio`
- `PaperLib.Order.hasWinningBakerStrategyII_of_isSigmaWellOrderedSet`, `PaperLib.Order.hasWinningBakerStrategyII_of_isSigmaWellOrdered`
- `PaperLib.Order.hasWinningBakerStrategyII_iUnion_of_ltSet_wellFoundedLT`, `PaperLib.Order.hasWinningBakerStrategyII_iUnion_of_ltSet_wellFoundedGT`, `PaperLib.Order.hasWinningBakerStrategyII_iUnion_of_gtSet_wellFoundedGT`
- `PaperLib.Order.hasWinningBakerStrategyII_of_isSigmaWellOrderedSet_dual`, `PaperLib.Order.hasWinningBakerStrategyII_of_isSigmaScatteredSet_of_omega1Free`, `PaperLib.Order.hasWinningBakerStrategyII_of_isSigmaScatteredSet_of_ambient_omega1Free`
- `PaperLib.Order.hasWinningBakerStrategyII_lex_prod`, `PaperLib.Order.hasWinningBakerStrategyII_lex_prod_rat`, `PaperLib.Order.exists_denselyOrdered_card_eq_forall_hasWinningBakerStrategyII`
- `PaperLib.Order.hasWinningBakerStrategyII_rat_real`, `PaperLib.Order.hasWinningBakerStrategyII_omega1Dual_lex_rat`, `PaperLib.Order.isEmpty_bakerPlayerTwoStrategy_unitInterval`

**Literature-linked results**

- *theorem, close match* — Countable-union closure of Player II winning targets in Baker's game, winning strategies on σ-well-ordered and dual σ-well-ordered sets (including ℚ ⊆ ℝ), and nonexistence of legal Player II strategies on [0, 1] ⊆ ℝ. (6 declarations; Baker 2007)
- *theorem, close match* — Player II winning strategies on ω₁-free σ-scattered linear orders (via dual Todorčević characterization) and lexicographic products such as ω₁ᵒᵈ ×ₗ ℚ, giving uncountable dense chains where Player II wins on every subset. (6 declarations; Todorcevic 1985; Baker 2007)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baker 2007](https://doi.org/10.1080/0025570x.2007.11953513), *Uncountable Sets and an Infinite Real Number Game*; [Todorcevic 1985](https://doi.org/10.1007/bf02392535), *Partition relations for partially ordered sets*


### $\Gamma$-Free, $\sigma$-Well-Ordered, and $\sigma$-Scattered Linear Orders

`PaperLib.Order.LinearOrder.BakerGame.SigmaWellOrdered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/BakerGame/SigmaWellOrdered.lean) · 43 public theorems · 7 definitions · 846 lines

This module develops $\Gamma$-freeness (`PaperLib.Order.IsOrderTypeFree`), $\sigma$-well-ordered linear orders (`PaperLib.Order.IsSigmaWellOrdered`, `PaperLib.Order.IsSigmaWellOrderedSet`), $\sigma$-scattered linear orders (`PaperLib.Order.IsSigmaScattered`, `PaperLib.Order.IsSigmaScatteredSet`), and **Todorčević's 1985 Characterization Theorem** ($X \not\rightarrow (\omega^*)_\omega^1$ iff $X$ is $\sigma$-scattered and $\omega_1^{\mathrm{op}}$-free):

1. **$\Gamma$-freeness (`PaperLib.Order.IsOrderTypeFree`)**: absence of an order embedding `Γ ↪o X`, with unfolding API, pullback along order embeddings, invariance under order isomorphisms, and order duality.
2. **$\sigma$-well-ordered and $\sigma$-scattered linear orders**: countable unions of well-ordered or scattered subsets, with ambient union characterizations, hereditary monotonicity, finite and countable union closure, well-order and countability sufficiency, order-isomorphism invariance, and inclusion of $\sigma$-well-ordered chains in $\sigma$-scattered chains.
3. **Todorčević's 1985 Characterization Theorem**:
- Forward direction: every $\sigma$-well-ordered chain is $\sigma$-scattered and admits no order embedding of $\omega_1^{\mathrm{op}}$.
- Backward direction: for a scattered, $\omega_1^{\mathrm{op}}$-free linear order `Y`, the condensation `c.r x y ↔ IsSigmaWellOrderedSet (Set.uIcc x y)` has $\sigma$-well-ordered upper and lower class rays (using Hausdorff cofinal and coinitial sequences), forcing its quotient `c.Quotient` to be densely ordered and hence a subsingleton.
- Consequences: universe-polymorphic characterization `PaperLib.Order.isSigmaWellOrdered_iff_isSigmaScattered_and_omega1DualFree_univ` and the countable / $\sigma$-well-ordered / $\sigma$-scattered `List.TFAE` equivalence `PaperLib.Order.countable_tfae_of_omega1Free_omega1DualFree` for $\omega_1$-free and $\omega_1^{\mathrm{op}}$-free linear orders.
4. **Concrete witnesses**: positive witnesses on `ℕ`, `ℕᵒᵈ`, `ℚ`, and `ω₁`, and negative witnesses on `ℝ` and `ω₁ᵒᵈ`.

**Main declarations**

- `PaperLib.Order.IsOrderTypeFree`, `PaperLib.Order.isOrderTypeFree_def`, `PaperLib.Order.isOrderTypeFree_iff`, `PaperLib.Order.IsOrderTypeFree.of_orderEmbedding`, `PaperLib.Order.OrderIso.isOrderTypeFree_iff`, `PaperLib.Order.OrderIso.isOrderTypeFree_left_iff`, `PaperLib.Order.isOrderTypeFree_orderDual_iff`, `PaperLib.Order.isOrderTypeFree_orderDual_right_iff`
- `PaperLib.Order.IsSigmaWellOrdered`, `PaperLib.Order.isSigmaWellOrdered_def`, `PaperLib.Order.isSigmaWellOrdered_iff`, `PaperLib.Order.IsSigmaWellOrderedSet`, `PaperLib.Order.isSigmaWellOrderedSet_def`, `PaperLib.Order.isSigmaWellOrderedSet_iff`
- `PaperLib.Order.IsSigmaScattered`, `PaperLib.Order.isSigmaScattered_def`, `PaperLib.Order.isSigmaScattered_iff`, `PaperLib.Order.IsSigmaScatteredSet`, `PaperLib.Order.isSigmaScatteredSet_def`, `PaperLib.Order.isSigmaScatteredSet_iff`
- `PaperLib.Order.IsSigmaWellOrdered.of_orderEmbedding`, `PaperLib.Order.IsSigmaWellOrderedSet.mono`, `PaperLib.Order.IsSigmaWellOrderedSet.union`, `PaperLib.Order.IsSigmaWellOrderedSet.iUnion_nat`, `PaperLib.Order.IsSigmaWellOrdered.of_wellFoundedLT`, `PaperLib.Order.IsSigmaWellOrdered.of_countable`, `PaperLib.Order.IsSigmaWellOrderedSet.of_countable`, `PaperLib.Order.OrderIso.isSigmaWellOrdered_iff`
- `PaperLib.Order.IsSigmaScattered.of_orderEmbedding`, `PaperLib.Order.IsSigmaScatteredSet.mono`, `PaperLib.Order.IsSigmaScatteredSet.union`, `PaperLib.Order.IsSigmaScatteredSet.iUnion_nat`, `PaperLib.Order.IsSigmaScattered.of_isScattered`, `PaperLib.Order.IsSigmaScattered.of_isSigmaWellOrdered`, `PaperLib.Order.OrderIso.isSigmaScattered_iff`
- `PaperLib.Order.IsSigmaWellOrdered.isSigmaScattered`, `PaperLib.Order.IsSigmaWellOrdered.isOrderTypeFree_omega1Dual`, `PaperLib.Order.isSigmaWellOrdered_of_isScattered_of_omega1DualFree`, `PaperLib.Order.isSigmaWellOrdered_iff_isSigmaScattered_and_omega1DualFree`, `PaperLib.Order.isSigmaWellOrdered_iff_isSigmaScattered_and_omega1DualFree_univ`, `PaperLib.Order.countable_tfae_of_omega1Free_omega1DualFree`
- `PaperLib.Order.isSigmaWellOrdered_nat`, `PaperLib.Order.isSigmaWellOrdered_natDual`, `PaperLib.Order.isSigmaWellOrdered_rat`, `PaperLib.Order.not_isSigmaWellOrdered_real`, `PaperLib.Order.isSigmaWellOrdered_omega1`, `PaperLib.Order.not_isSigmaWellOrdered_omega1Dual`

**Literature-linked results**

- *theorem, exact match* — Todorčević's characterization that a linear order is σ-well-ordered if and only if it is σ-scattered and omits the reversed first uncountable ordinal ω₁ᵒᵈ. (9 declarations; Todorcevic 1985)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Todorcevic 1985](https://doi.org/10.1007/bf02392535), *Partition relations for partially ordered sets*


### Cantor's Isomorphism Theorems, Dedekind Completeness of `ℝ`, and Hausdorff Condensation

`PaperLib.Order.LinearOrder.CantorIsomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/CantorIsomorphism.lean) · 59 public theorems · 10 definitions · 937 lines

This module develops classical structure theory for countable, Dedekind-complete, and scattered linear orders under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Order.LinearOrder.CantorIsomorphism.IsScatteredLinearOrder`: predicate characterizing scattered linear orders as those admitting no order embedding from `ℚ`.
- `PaperLib.Order.LinearOrder.CantorIsomorphism.scatteredIntervalSetoid`: Hausdorff's scattered-interval equivalence relation on a linear order.
- `PaperLib.Order.LinearOrder.CantorIsomorphism.hausdorffCondensationLexSumIso`: canonical order isomorphism between a linear order and the lexicographic sum of its scattered condensation fibers over `PaperLib.Order.ScatteredCondensation α`.

**Main results**

- **Cantor's Back-and-Forth Isomorphism Theorems**: `PaperLib.Order.LinearOrder.CantorIsomorphism.cantor_countableDenseNoEndpoints_orderIso` and `PaperLib.Order.LinearOrder.CantorIsomorphism.cantor_countableDense_fourWayClassification` classify nontrivial countable densely ordered linear orders across the four endpoint configurations (`ℚ`, `WithBot ℚ`, `WithTop ℚ`, and `WithBot (WithTop ℚ) ≃o {q : ℚ // 0 ≤ q ∧ q ≤ 1}`), together with pairwise non-isomorphism and nontriviality sharpness.
- **Universality of `ℚ`**: `PaperLib.Order.LinearOrder.CantorIsomorphism.countableLinearOrder_embeds_rat` embeds every countable linear order into `ℚ` (and into `WithBot ℚ`, `WithTop ℚ`, and `{q : ℚ // 0 < q ∧ q < 1}`).
- **Dedekind Completeness Characterization of `ℝ`**: `PaperLib.Order.LinearOrder.CantorIsomorphism.uniqueOrderIsoOfDenseOrderIso`, `PaperLib.Order.LinearOrder.CantorIsomorphism.orderIso_real_eq_of_eqOn_dense`, and `dedekindComplete_separable_denseNoEndpoints_orderIso_real` (in `PaperLib.Order.LinearOrder.CantorIsomorphism`).
- **Scattered Linear Orders and Hausdorff Condensation**: closure under suborders, order duals, finite orders, well-orders, converse well-orders, and generalized lexicographic sums (`PaperLib.Order.LinearOrder.CantorIsomorphism.scattered_closed_under_lexSum`), together with density and subsingleton/nontriviality criteria for `PaperLib.Order.ScatteredCondensation α`.

**Literature-linked results**

- *theorem, exact match* — Cantor's back-and-forth classification of countable dense linear orders (four endpoint types), universality of ℚ for countable linear orders, and order-characterization of ℝ. (6 declarations; Cantor 1895; Rosenstein 1982)
- *theorem, exact match* — Scattered linear orders and Hausdorff's maximal scattered-interval condensation decomposition. (3 declarations; Hausdorff 1908; Rosenstein 1982)
- *theorem, exact match* — Hausdorff's condensation theorem: every linear order is a dense lexicographic sum of nonempty scattered fibers, collapsing to a subsingleton iff it is scattered. (5 declarations; Hausdorff 1908; Rosenstein 1982)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Fraïssé 1986](https://openalex.org/W1561798411), *Theory of Relations*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Cantor 1895](https://doi.org/10.1007/bf02124929), *Beiträge zur Begründung der transfiniten Mengenlehre*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*


### Condensations of Linear Orders, Cofinal Sequences, and Tails and Heads

`PaperLib.Order.LinearOrder.Condensation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/Condensation/Basic.lean) · 116 public theorems · 31 definitions · 1,452 lines

This module develops general condensations of linear orders, cardinal-bounded and countable condensations, Hausdorff's well-ordered cofinal and coinitial sequence theorem, and binary lexicographic sum characterizations of tails and heads:

1. **General condensations and quotient chains (`PaperLib.Order.IsCondensation`, `PaperLib.Order.Condensation`)**: equivalence relations with order-convex classes (`Set.OrdConnected`), uniform strict separation across distinct classes, induced quotient `LinearOrder` on `c.Quotient`, monotone projection `c.quotientOrderHom`, universal descent `c.quotientOrderIsoOfSurjective`, lexicographic fiber decomposition `c.fiberSigmaOrderIso`, representative section embedding `c.outEmbedding`, well-order inheritance, order duality (`c.dual`, `c.dualQuotientOrderIso`), and collapse criteria (`Subsingleton`, `≃o PUnit`).
2. **Cardinal-bounded and countable condensations (`PaperLib.Order.cardCondensation`, `PaperLib.Order.CountableIntervalRel`, `PaperLib.Order.countableCondensation`, `PaperLib.Order.CountableCondensation`)**: `κ`-bounded interval condensations for `ℵ₀ ≤ κ` (with sharpness at `κ = 2` on `Fin 3`), the countable condensation, isomorphism congruence `PaperLib.OrderIso.countableCondensationCongr`, embedding functoriality `PaperLib.OrderEmbedding.countableCondensationMap`, convex-suborder exactness `PaperLib.Order.ordConnectedCountableCondensationEmb`, order duality `PaperLib.Order.countableCondensationDualOrderIso`, collapse on countable chains, and separation on `ℝ` (`CountableCondensation ℝ ≃o ℝ`).
3. **Hausdorff cofinal/coinitial sequences and tails/heads (`PaperLib.Order.exists_strictMono_isCofinal_range`, `PaperLib.Order.ord_cof_le_of_isCofinal_range`, `PaperLib.Order.IsTail`, `PaperLib.Order.IsHead`)**: realization and ordinal minimality of `(Order.cof L).ord` and `(Order.cof Lᵒᵈ).ord`, plus anchored and isomorphism-type binary lexicographic sum characterizations of tails and heads (with sharpness on `2ℤ ⊆ ℤ`).

**Main definitions**

- `PaperLib.Order.IsCondensation`, `PaperLib.Order.Condensation`, `PaperLib.Order.Condensation.classOf`, `PaperLib.Order.Condensation.Quotient`, `PaperLib.Order.Condensation.mk`, `PaperLib.Order.Condensation.instLinearOrderQuotient`
- `PaperLib.Order.Condensation.quotientOrderHom`, `PaperLib.Order.Condensation.fiberOrderIsoClassOf`, `PaperLib.Order.Condensation.fiberSigmaOrderIso`, `PaperLib.Order.Condensation.quotientOrderIsoOfSurjective`, `PaperLib.Order.Condensation.sectionOrderEmbedding`, `PaperLib.Order.Condensation.outEmbedding`, `PaperLib.Order.Condensation.dual`, `PaperLib.Order.Condensation.dualQuotientOrderIso`
- `PaperLib.Order.cardCondensation`, `PaperLib.Order.CountableIntervalRel`, `PaperLib.Order.countableCondensation`, `PaperLib.Order.CountableCondensation`, `PaperLib.Order.countableCondensationMk`, `PaperLib.Order.countableCondensationOutEmbedding`
- `PaperLib.OrderIso.countableCondensationCongr`, `PaperLib.OrderEmbedding.countableCondensationMapOfSection`, `PaperLib.OrderEmbedding.countableCondensationMap`, `PaperLib.Order.ordConnectedCountableCondensationEmb`, `PaperLib.Order.countableCondensationDualOrderIso`, `PaperLib.Order.countableCondensationRealOrderIso`, `PaperLib.Order.instNontrivialCountableCondensationReal`
- `PaperLib.Order.IsTail`, `PaperLib.Order.IsHead`, `PaperLib.IsUpperSet.complSumLexOrderIso`, `PaperLib.IsLowerSet.sumLexComplOrderIso`

**Main results**

- `PaperLib.Order.Condensation.partialOrder_quotient_unique`, `PaperLib.Order.Condensation.linearOrder_quotient_unique`
- `PaperLib.Order.exists_strictMono_isCofinal_range`, `PaperLib.Order.ord_cof_le_of_isCofinal_range`, `PaperLib.Order.exists_strictAnti_isCoinitial_range`, `PaperLib.Order.ord_cof_dual_le_of_isCoinitial_range`
- `PaperLib.Order.isTail_iff_exists_sumLex`, `PaperLib.Order.isHead_iff_exists_sumLex`, `PaperLib.Order.exists_isTail_orderIso_iff_exists_sumLex`, `PaperLib.Order.exists_isHead_orderIso_iff_exists_sumLex`, `PaperLib.Order.exists_set_int_sumLex_not_isTail_not_isHead`

**Literature-linked results**

- *theorem, exact match* — Defines condensations (convex equivalence relations) and quotient chains of linear orders, cardinal-bounded and countable condensations, and tail/head lexicographic sum decompositions. (13 declarations; Rosenstein 1982; Harzheim 2005; Hausdorff 1908)
- *theorem, exact match* — Proves uniqueness and well-order inheritance of condensation quotients, transitivity and non-degeneracy on R of the countable condensation, Hausdorff's well-ordered cofinal and coinitial sequence theorem, and lexicographic-sum characterizations of tails and heads. (10 declarations; Rosenstein 1982; Harzheim 2005; Hausdorff 1908; Sierpiński 1958)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*; Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Order Types of Linear Orders and Their Arithmetic

`PaperLib.Order.LinearOrder.Condensation.OrderType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/Condensation/OrderType.lean) · 88 public theorems · 18 definitions · 1,054 lines

This module constructs `PaperLib.Order.LinearOrderType.{u}`, the quotient of bundled linear orders in `Type u` modulo order isomorphism `Nonempty (α ≃o β)`, and develops its representative carrier, lexicographic sum and product arithmetic, order-reversal involution, cardinality, universe lifts, canonical embedding of `Ordinal`, order-embeddability preorder, `OrderIso`-invariant descent and lift combinators, and sharpness counterexamples:

1. **Quotient construction and representative carrier** (`PaperLib.Order.LinearOrderType`, `PaperLib.Order.LinearOrderType.mk`, `PaperLib.Order.LinearOrderType.mk_eq`, `PaperLib.OrderIso.linearOrderType_mk_eq`, `PaperLib.Order.LinearOrderType.ind`, `PaperLib.Order.LinearOrderType.ind₂`, `PaperLib.Order.LinearOrderType.ind₃`, `PaperLib.Order.LinearOrderType.ToType`, `PaperLib.Order.LinearOrderType.instLinearOrderToType`, `PaperLib.Order.LinearOrderType.mk_toType`, `PaperLib.Order.LinearOrderType.toTypeOrderIso`): isomorphism classes of chains in `Type u` with a representative chain `σ.ToType : Type u` satisfying `mk σ.ToType = σ`.
2. **Lexicographic sum and product algebra** (`PaperLib.Order.LinearOrderType.instZero`, `PaperLib.Order.LinearOrderType.instOne`, `PaperLib.Order.LinearOrderType.instAdd`, `PaperLib.Order.LinearOrderType.instAddMonoid`, `PaperLib.Order.LinearOrderType.instMul`, `PaperLib.Order.LinearOrderType.instMonoid`, `PaperLib.Order.LinearOrderType.instMulZeroClass`, `PaperLib.Order.LinearOrderType.add_mul`): `AddMonoid` structure from `α ⊕ₗ β`, `Monoid` and `MulZeroClass` structures from `α ×ₗ β` (replacing each point of `α` by a copy of `β`), and right distributivity `(σ₁ + σ₂) * τ = σ₁ * τ + σ₂ * τ`.
3. **Order reversal, cardinality, universe lift, and ordinals** (`PaperLib.Order.LinearOrderType.dual`, `PaperLib.Order.LinearOrderType.card`, `PaperLib.Order.LinearOrderType.lift`, `PaperLib.Ordinal.toLinearOrderType`, `PaperLib.Ordinal.toLinearOrderType_add`, `PaperLib.Ordinal.toLinearOrderType_mul`): order-dual involution `mk α ↦ mk αᵒᵈ` (antidistributive over `+` and multiplicative over `*`), underlying cardinal `mk α ↦ #α`, universe lift via `ULift`, and the injective map `Ordinal.{u} ↪ PaperLib.Order.LinearOrderType.{u}` sending well-order types to their linear order types (additive and anti-multiplicative).
4. **Embeddability preorder and congruent descent/lift combinators** (`PaperLib.Order.LinearOrderType.instPreorder`, `PaperLib.Order.LinearOrderType.mk_le_mk_iff`, `PaperLib.Order.LinearOrderType.add_le_add`, `PaperLib.Order.LinearOrderType.mul_le_mul`, `PaperLib.Order.LinearOrderType.desc`, `PaperLib.Order.LinearOrderType.map`, `PaperLib.Order.LinearOrderType.map₂`): preorder `σ ≤ τ ↔ Nonempty (σ.ToType ↪o τ.ToType)`, monotonicity of `+`, `*`, and `card`, and unique `OrderIso`-invariant descent/unary/binary lift combinators.
5. **Non-commutativity, non-left-distributivity, and non-antisymmetry witnesses** (`PaperLib.Order.LinearOrderType.one_add_mk_nat`, `PaperLib.Order.LinearOrderType.mk_nat_add_one_ne_mk_nat`, `PaperLib.Order.LinearOrderType.mk_nat_add_one_ne_one_add_mk_nat`, `PaperLib.Order.LinearOrderType.mk_nat_mul_one_add_one_ne`, `PaperLib.Order.LinearOrderType.mk_rat_le_and_ge_and_ne`): concrete witnesses showing `1 + ω = ω ≠ ω + 1`, `ω * (1 + 1) ≠ ω * 1 + ω * 1`, and mutual embeddability without isomorphism between `ℚ` and `ℚ ⊕ₗ PUnit`.

**Main declarations**

- `PaperLib.Order.LinearOrderType`, `PaperLib.Order.LinearOrderType.mk`, `PaperLib.Order.LinearOrderType.mk_eq`, `PaperLib.OrderIso.linearOrderType_mk_eq`
- `PaperLib.Order.LinearOrderType.ind`, `PaperLib.Order.LinearOrderType.ind₂`, `PaperLib.Order.LinearOrderType.ind₃`, `PaperLib.Order.LinearOrderType.ext_fun`, `PaperLib.Order.LinearOrderType.ext_fun₂`
- `PaperLib.Order.LinearOrderType.ToType`, `PaperLib.Order.LinearOrderType.instLinearOrderToType`, `PaperLib.Order.LinearOrderType.mk_toType`, `PaperLib.Order.LinearOrderType.toTypeOrderIso`
- `PaperLib.Order.LinearOrderType.instZero`, `PaperLib.Order.LinearOrderType.instOne`, `PaperLib.Order.LinearOrderType.instAdd`, `PaperLib.Order.LinearOrderType.instAddMonoid`, `PaperLib.Order.LinearOrderType.instMul`, `PaperLib.Order.LinearOrderType.instMonoid`, `PaperLib.Order.LinearOrderType.instMulZeroClass`, `PaperLib.Order.LinearOrderType.add_mul`
- `PaperLib.Order.LinearOrderType.dual`, `PaperLib.Order.LinearOrderType.card`, `PaperLib.Order.LinearOrderType.lift`, `PaperLib.Ordinal.toLinearOrderType`, `PaperLib.Ordinal.toLinearOrderType_add`, `PaperLib.Ordinal.toLinearOrderType_mul`
- `PaperLib.Order.LinearOrderType.instPreorder`, `PaperLib.Order.LinearOrderType.mk_le_mk_iff`, `PaperLib.Order.LinearOrderType.add_le_add`, `PaperLib.Order.LinearOrderType.mul_le_mul`
- `PaperLib.Order.LinearOrderType.desc`, `PaperLib.Order.LinearOrderType.eq_desc_iff`, `PaperLib.Order.LinearOrderType.map`, `PaperLib.Order.LinearOrderType.eq_map_iff`, `PaperLib.Order.LinearOrderType.map₂`, `PaperLib.Order.LinearOrderType.eq_map₂_iff`
- `PaperLib.Order.LinearOrderType.one_add_mk_nat`, `PaperLib.Order.LinearOrderType.mk_nat_add_one_ne_mk_nat`, `PaperLib.Order.LinearOrderType.mk_nat_add_one_ne_one_add_mk_nat`, `PaperLib.Order.LinearOrderType.mk_nat_mul_one_add_one_ne`, `PaperLib.Order.LinearOrderType.mk_rat_le_and_ge_and_ne`

**Literature-linked results**

- *theorem, exact match* — Defines the quotient LinearOrderType of linear orders modulo order isomorphism, its representative carrier ToType, lexicographic sum and product monoids, reversal involution, cardinality, universe lifts, ordinal embedding, and order-embeddability preorder. (13 declarations; Rosenstein 1982; Sierpiński 1958; Harzheim 2005)
- *theorem, exact match* — Proves right distributivity (alpha + beta) * gamma = alpha * gamma + beta * gamma, reversal anti-additivity, injective arithmetic embedding of ordinals, failure of left distributivity and additive commutativity on omega, and failure of embeddability antisymmetry on Q vs Q + 1. (12 declarations; Rosenstein 1982; Sierpiński 1958; Harzheim 2005)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*; Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Countable Condensation and Condensed Product on Linear Order Types

`PaperLib.Order.LinearOrder.Condensation.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/Condensation/Product.lean) · 14 public theorems · 2 definitions · 152 lines

This module lifts the countable condensation `L ↦ PaperLib.Order.CountableCondensation L` and the lexicographic product modulo the countable condensation `(M, L) ↦ (M ×ₗ L) / ∼_ω` to `PaperLib.Order.LinearOrderType.{u}` via `PaperLib.Order.LinearOrderType.map`, establishing evaluation formulas on representatives, behavior on `0` and `1`, monotonicity under order embeddability `≤`, and non-degeneracy on nonzero factors.

**Main declarations**

- `PaperLib.Order.LinearOrderType.countableCondensation`, `PaperLib.Order.LinearOrderType.countableCondensation_def`, `PaperLib.Order.LinearOrderType.countableCondensation_mk`, `PaperLib.Order.LinearOrderType.countableCondensation_eq_mk_toType`, `PaperLib.Order.LinearOrderType.countableCondensation_zero`, `PaperLib.Order.LinearOrderType.countableCondensation_one`, `PaperLib.Order.LinearOrderType.countableCondensation_mono`
- `PaperLib.Order.LinearOrderType.ccMul`, `PaperLib.Order.LinearOrderType.ccMul_def`, `PaperLib.Order.LinearOrderType.ccMul_mk`, `PaperLib.Order.LinearOrderType.ccMul_eq_mk_toType`, `PaperLib.Order.LinearOrderType.zero_ccMul`, `PaperLib.Order.LinearOrderType.ccMul_zero`, `PaperLib.Order.LinearOrderType.one_ccMul`, `PaperLib.Order.LinearOrderType.ccMul_mono`, `PaperLib.Order.LinearOrderType.ccMul_ne_zero`

**Literature-linked results**

- *theorem, close match* — Defines the countable condensation operator and condensed lexicographic product on PaperLib.Order.LinearOrderType. (2 declarations; Rosenstein 1982; Laver 1971)
- *theorem, close match* — Proves zero/one identities, monotonicity under order embeddability, and non-degeneracy on nonzero factors for countable condensation and condensed product of linear order types. (8 declarations; Rosenstein 1982; Laver 1971)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Laver 1971](https://doi.org/10.2307/1970754), *On Fraisse's Order Type Conjecture*; [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*


### Hausdorff $\eta_\alpha$-Sets, Colored Dense Shuffles, and Cantor--Suslin Characterizations

`PaperLib.Order.LinearOrder.HausdorffDenseShuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/HausdorffDenseShuffle.lean) · 64 public theorems · 12 definitions · 1,415 lines

Flags: 1 formalization caveat

This module develops classical and set-theoretic structure theorems for dense linear orders, saturated universal homogeneous chains, colored dense shuffles, and linearly ordered topological spaces (LOTS) under standard Lean axioms:

1. **Hausdorff $\eta_\alpha$-sets** (`IsHausdorffEtaAlphaSet`): definition, unfolding APIs, order-isomorphism and order-dual invariance, $\aleph_\alpha \le \#L$, and the $\eta_0$ characterization as nonempty dense linear orders without endpoints.
2. **Back-and-forth universality, uniqueness, and $\aleph_\alpha$-homogeneity**: `etaAlpha_embed_of_card_le`, `etaAlpha_partialIso_extend`, `etaAlpha_unique_universalHomogeneous`, and the $\eta_0$-specialization to $\mathbb{Q}$.
3. **Hausdorff's binary sequence space** (`HausdorffBinarySeq`): lexicographically ordered $\{0, 1\}^{\omega_\alpha}$-sequences with a last $1$, proving `IsHausdorffEtaAlphaSet` for regular $\aleph_\alpha$, the cardinal upper bound, and $\mathrm{HausdorffBinarySeq}\ 0 \simeq_o \mathbb{Q}$.
4. **Colored dense linear orders and Skolem--Cantor dense shuffles**: `IsColorDense`, the $2$-adic coloring `ratDenseColoring` of $\mathbb{Q}$, color-preserving uniqueness (`denseShuffle_coloredLinearOrder_cantor`), and shuffle invariance (`denseShuffle_sigmaLex_iso`).
5. **Cantor's characterization of $(\mathbb{R}, <)$**: `cantor_real_characterization`, `cantor_real_characterization_of_separableSpace`, and `cantor_real_characterization_of_isLinearContinuum`.
6. **Order-theoretic characterizations of real-embeddable LOTS and Suslin lines**: `suslinProperty_separable_countableJumps_iff_realEmbed`, `suslinProperty_separable_iff_realEmbed`, `separableSpace_iff_realEmbed_of_denselyOrdered`, `isSuslinLine_iff_isEmpty_realEmbed`, and sharpness witnesses on $\mathbb{R} \times_{\mathrm{lex}} \mathrm{Fin}\ 2$ and $\mathbb{R}$.

**Main definitions**

- `PaperLib.Order.LinearOrder.HausdorffDenseShuffle.IsHausdorffEtaAlphaSet`: Hausdorff $\eta_\alpha$-sets.
- `PaperLib.Order.LinearOrder.HausdorffDenseShuffle.HausdorffBinarySeq`: lexicographically ordered binary sequences $\omega_\alpha \to \mathrm{Fin}\ 2$ with a greatest coordinate equal to $1$.
- `PaperLib.Order.LinearOrder.HausdorffDenseShuffle.IsColorDense`, `twoAdicVal`, `ratDenseColoring`: color-dense linear orders and the $2$-adic coloring of $\mathbb{Q}$.

**Main results**

- `etaAlpha_embed_of_card_le`, `etaAlpha_partialIso_extend`, `etaAlpha_unique_iso`, `etaAlpha_homogeneous`, `etaAlpha_unique_universalHomogeneous`: universality, uniqueness, and $\aleph_\alpha$-homogeneity of $\eta_\alpha$-sets of cardinality $\aleph_\alpha$.
- `isHausdorffEtaAlphaSet_hausdorffBinarySeq`, `card_hausdorffBinarySeq_le`, `card_hausdorffBinarySeq_eq_aleph`, `nonempty_hausdorffBinarySeq_zero_orderIso_rat`: existence and cardinality bounds via `HausdorffBinarySeq`.
- `isColorDense_ratDenseColoring`, `denseShuffle_coloredLinearOrder_cantor`, `denseShuffle_sigmaLex_iso`: Skolem--Cantor uniqueness and shuffle invariance of countable colored dense linear orders.
- `cantor_real_characterization`, `cantor_real_characterization_of_separableSpace`, `cantor_real_characterization_of_isLinearContinuum`: Cantor's characterization of $(\mathbb{R}, <)$.
- `suslinProperty_separable_countableJumps_iff_realEmbed`, `suslinProperty_separable_iff_realEmbed`, `separableSpace_iff_realEmbed_of_denselyOrdered`, `isSuslinLine_iff_isEmpty_realEmbed`: characterizations of real-embeddable LOTS and Suslin lines.

**Literature-linked results**

- *theorem, exact match* — Hausdorff η_α-sets, Hausdorff's truncated binary sequence space {0, 1}^{ω_α}, color-dense linear orders, and auxiliary 2-adic valuation for rational dense colorings. (4 declarations; Hausdorff 1908; Rosenstein 1982)
- *theorem, exact match* — Universality, uniqueness, and ℵ_α-homogeneity of η_α-sets of size ℵ_α, and Hausdorff's explicit binary-sequence construction. (6 declarations; Hausdorff 1908; Rosenstein 1982)
- *theorem, exact match* — Uniqueness of countable colored dense shuffles and Cantor's order-topological characterization of ℝ. (4 declarations; Cantor 1895; Rosenstein 1982)
- *theorem, exact match* — Embeddability into ℝ for separable linear orders with countably many jumps and characterization of Suslin lines via non-embeddability into ℝ. (4 declarations; Souslin 1920; Rosenstein 1982; Jech 2003)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Fraïssé 1986](https://openalex.org/W1561798411), *Theory of Relations*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*; [Cantor 1895](https://doi.org/10.1007/bf02124929), *Beiträge zur Begründung der transfiniten Mengenlehre*; [Souslin 1920](https://doi.org/10.4064/fm-1-1-223-224), *Problèmes*


### Generalized Lexicographic Sums, Hausdorff's Rank Hierarchy, and Scattered Linear Orders

`PaperLib.Order.LinearOrder.HausdorffRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/HausdorffRank.lean) · 102 public theorems · 25 definitions · 1,354 lines

This module develops generalized lexicographic sums and products, Hausdorff's transfinite rank hierarchy and inductive class of Hausdorff linear orders, transfinite Hausdorff condensations, and **Hausdorff's Structure Theorem for arbitrary (possibly uncountable) scattered linear orders**.

**Main declarations**

- `PaperLib.Order.LinearOrder.HausdorffRank.linearOrderGeneralizedSum`, `prodLexAssoc`, `sumLexProdLexRightDistrib`, `linearOrderGeneralizedSumProdLexRightDistrib`, `not_nonempty_orderIso_nat_mul_two_add`.
- `PaperLib.Order.LinearOrder.HausdorffRank.IsFinPiecewiseWellOrdered`, `PaperLib.Order.LinearOrder.HausdorffRank.IsHausdorffRankAt`, `PaperLib.Order.LinearOrder.HausdorffRank.IsHausdorffOrderType`, `PaperLib.Order.LinearOrder.HausdorffRank.IsHausdorffLinearOrder`.
- `PaperLib.Order.LinearOrder.HausdorffRank.HausdorffIntervalRel`, `PaperLib.Order.LinearOrder.HausdorffRank.hausdorffCondensation`, `PaperLib.Order.LinearOrder.HausdorffRank.HausdorffCondensation`.
- `PaperLib.Order.LinearOrder.HausdorffRank.scattered_closedUnder_scatteredLexSum`, `PaperLib.Order.LinearOrder.HausdorffRank.hausdorff_scatteredHierarchy_exhausts`, `PaperLib.Order.LinearOrder.HausdorffRank.hausdorffRank_scattered_iff`.

**Literature-linked results**

- *theorem, exact match* — Generalized lexicographic sums, Hausdorff's ordinal-indexed rank hierarchy of linear order types, and transfinite Hausdorff condensations. (6 declarations; Hausdorff 1908; Rosenstein 1982)
- *theorem, exact match* — Hausdorff's structure theorem: a linear order (of arbitrary cardinality) is scattered iff it belongs to Hausdorff's transfinite hierarchy generated from 0 and 1 by well-ordered and reverse-well-ordered sums. (8 declarations; Hausdorff 1908; Rosenstein 1982)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Fraïssé 1986](https://openalex.org/W1561798411), *Theory of Relations*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*


### Hausdorff's Transfinite Hierarchy `VD_α`, Scattered Linear Orders, and Condensation

`PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/HausdorffScatteredHierarchy.lean) · 89 public theorems · 16 definitions · 1,416 lines

Flags: 1 formalization caveat

This module formalizes Hausdorff's transfinite hierarchy `VD_α` of linear order types indexed by all ordinals, proves Hausdorff's structural characterization equating scattered linear orders with the hierarchy `VD`, and establishes the Bonnet–Pouzet finite-sum closure and Szpilrajn well-founded linear extension theorems under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy.HausdorffVDAt`, `PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy.HausdorffVD`, `PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy.IsHausdorffVDAt`, `PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy.IsHausdorffVD`, `PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy.hausdorffRank`: Hausdorff's ordinal-indexed transfinite hierarchy `VD_α`, linear-order lift, and rank.
- `PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy.vdCondensation`: Hausdorff's condensation quotient `L / ~_VD`.

**Main results**

- All results below live in `PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy`:
- `PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy.isScatteredLinearOrder_iff_notEmbedsRat`, `PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy.isScattered_iff_isEmpty_ratEmbedding`, `isScattered_iff_not_denseNontrivial_suborder`: characterizations of `PaperLib.Order.IsScattered`.
- `PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy.isVeryDiscrete_implies_isHausdorffVD`, `omega1_isHausdorffVD_and_not_isVeryDiscrete`: inclusion of countable very discrete orders in `VD` and separation on `ω₁`.
- `PaperLib.Order.LinearOrder.HausdorffScatteredHierarchy.hausdorffTheorem_scatteredEq_vdHierarchy`: Hausdorff's structure theorem `PaperLib.Order.IsScattered L ↔ IsHausdorffVD L`.
- `bonnetPouzet_scatteredClosure_lexSumFinite`, `szpilrajn_wellFounded_scatteredLinearExtension`: Bonnet–Pouzet finite lexicographic sum closure and Szpilrajn well-founded scattered linear extension.

**Literature-linked results**

- *theorem, exact match* — Hausdorff's hierarchy VD_α, the cumulative class VD, Hausdorff rank, and the VD-condensation. (6 declarations; Hausdorff 1908; Rosenstein 1982)
- *theorem, exact match* — Hausdorff's theorem equating scattered linear orders with the transfinite hierarchy VD, and duality invariance of Hausdorff rank. (5 declarations; Hausdorff 1908; Rosenstein 1982)
- *theorem, exact match* — Closure of scattered linear orders under finite lexicographic sums and finite unions (Bonnet–Pouzet). (2 declarations; Bonnet & Pouzet 1982; Rosenstein 1982)
- *theorem, close match* — Every well-founded partial order extends to a well-ordered (hence scattered) linear order. (2 declarations; Szpilrajn 1930; Bonnet & Pouzet 1982; Rosenstein 1982)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Fraïssé 1986](https://openalex.org/W1561798411), *Theory of Relations*; [Bonnet & Pouzet 1982](https://doi.org/10.1007/978-94-009-7798-3_4), *Linear Extensions of Ordered Sets*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*; [Szpilrajn 1930](https://doi.org/10.4064/fm-16-1-386-389), *Sur l'extension de l'ordre partiel*


### Locally Finite Blocks in Linear Orders

`PaperLib.Order.LinearOrder.LocallyFiniteBlock.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/LocallyFiniteBlock/Basic.lean) · 51 public theorems · 4 definitions · 674 lines

Given a subset `D` of a linear order `α`, two points `a, b : α` satisfy the finite-interval relation `PaperLib.Order.FiniteIntervalRel D a b` when `Set.uIcc a b ∩ D` is finite. This relation defines an equivalence relation `PaperLib.Order.finiteIntervalSetoid D` on `↥D`, partitioning `D` into convex locally finite equivalence classes called `D`-blocks (`PaperLib.Order.dBlockOf`, `PaperLib.Order.IsDBlock`).

**Main declarations**

- `PaperLib.Order.FiniteIntervalRel`, `PaperLib.Order.finiteIntervalRel_def`, `PaperLib.Order.finiteIntervalRel_iff`, `PaperLib.Order.finiteIntervalRel_iff_Icc`, `PaperLib.Order.finiteIntervalRel_iff_Ioo`, `PaperLib.Order.finiteIntervalRel_refl`, `PaperLib.Order.finiteIntervalRel_symm`, `PaperLib.Order.finiteIntervalRel_comm`, `PaperLib.Order.finiteIntervalRel_trans`, `PaperLib.Order.finiteIntervalRel_mono`, `PaperLib.Order.finiteIntervalRel_of_finite`: finite-interval relation and equivalence properties.
- `PaperLib.Order.finiteIntervalSetoid`, `PaperLib.Order.finiteIntervalSetoid_def`, `PaperLib.Order.finiteIntervalSetoid_iff`: setoid on `↥D` induced by `PaperLib.Order.FiniteIntervalRel`.
- `PaperLib.Order.dBlockOf`, `PaperLib.Order.dBlockOf_def`, `PaperLib.Order.mem_dBlockOf_iff`, `PaperLib.Order.dBlockOf_subset`, `PaperLib.Order.mem_dBlockOf_self`, `PaperLib.Order.dBlockOf_eq_of_mem`, `PaperLib.Order.dBlockOf_eq_or_disjoint`: equivalence classes of `PaperLib.Order.FiniteIntervalRel` in `D`.
- `PaperLib.Order.IsDBlock`, `PaperLib.Order.isDBlock_def`, `PaperLib.Order.isDBlock_dBlockOf`, `PaperLib.Order.IsDBlock.nonempty`, `PaperLib.Order.not_isDBlock_empty`, `PaperLib.Order.IsDBlock.subset`, `PaperLib.Order.IsDBlock.eq_dBlockOf`, `PaperLib.Order.IsDBlock.finiteIntervalRel`, `PaperLib.Order.IsDBlock.eq_or_disjoint`, `PaperLib.Order.IsDBlock.ordConnected_rel`, `PaperLib.Order.IsDBlock.lt_or_gt_of_ne`: `D`-block predicate, relative convexity, and strict linear separation of distinct blocks.
- `PaperLib.Order.infinite_Ioo_inter_of_not_finiteIntervalRel`, `PaperLib.Order.infinite_Ioo_inter_sdiff_of_not_finiteIntervalRel`, `PaperLib.Order.exists_mem_sdiff_between_of_not_finiteIntervalRel`, `PaperLib.Order.IsDBlock.infinite_Ioo_inter_sdiff_of_ne`, `PaperLib.Order.IsDBlock.exists_mem_sdiff_between_of_ne`: infinite separation between non-equivalent elements and distinct `D`-blocks avoiding any finite set.
- `PaperLib.Order.IsDBlock.finite_Icc_inter`, `PaperLib.Order.IsDBlock.finite_Ioo_inter`, `PaperLib.Order.IsDBlock.finite_Icc_inter_self`, `PaperLib.Order.IsDBlock.exists_succ_in_sdiff`, `PaperLib.Order.IsDBlock.exists_succ`, `PaperLib.Order.IsDBlock.exists_pred_in_sdiff`, `PaperLib.Order.IsDBlock.exists_pred`: interval finiteness and immediate successors/predecessors.
- `PaperLib.Order.IsDBlock.exists_isLeast_sdiff_iff`, `PaperLib.Order.IsDBlock.exists_isGreatest_sdiff_iff`: persistence of extrema of an infinite `D`-block under finite deletions.
- `PaperLib.Order.finiteIntervalRel_map_iff`, `PaperLib.Order.isDBlock_image_iff`, `PaperLib.Order.IsDBlock.image_orderIso`, `PaperLib.Order.finiteIntervalRel_orderIso_iff`, `PaperLib.Order.isDBlock_orderIso_image_iff`: order-isomorphism invariance of `PaperLib.Order.FiniteIntervalRel` and `PaperLib.Order.IsDBlock`.
- `PaperLib.Order.exists_isDBlock_finite`, `PaperLib.Order.exists_isDBlock_infinite`, `PaperLib.Order.exists_not_isDBlock`, `PaperLib.Order.exists_not_finiteIntervalRel`: non-vacuity and non-tautology witnesses on `ℤ` and `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Hausdorff's finite-interval equivalence relation and its convex locally finite equivalence classes (D-blocks / finite-condensation blocks). (4 declarations; Hausdorff 1908; Fraïssé 1986)
- *theorem, exact match* — Partition of D into convex D-blocks separated by infinitely many points, with immediate successors/predecessors and persistence of endpoints under finite deletions. (8 declarations; Hausdorff 1908; Fraïssé 1986)

**Sources**: [Fraïssé 1986](https://openalex.org/W1561798411), *Theory of Relations*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*


### Order-Isomorphism Classification of Locally Finite Blocks

`PaperLib.Order.LinearOrder.LocallyFiniteBlock.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/LocallyFiniteBlock/Classification.lean) · 31 public theorems · 5 definitions · 464 lines

Every `D`-block `B` in a linear order `α` (`PaperLib.Order.IsDBlock D B`) carries a locally finite order structure (`PaperLib.Order.IsDBlock.locallyFiniteOrder`). Applying Mathlib's classification of linear locally finite orders (`Mathlib.Order.SuccPred.LinearLocallyFinite`) yields an exact 4-way classification of `D`-blocks according to whether `B` has a least or greatest element:

- finite (equivalently, order-isomorphic to `Fin d` and `Set.Icc (1 : ℤ) (d : ℤ)` for `d = B.ncard`),
- order-isomorphic to `ℕ` and `Set.Ici (1 : ℤ)` (least element, no greatest element),
- order-isomorphic to `ℕᵒᵈ` and `Set.Iic (-1 : ℤ)` (greatest element, no least element),
- order-isomorphic to `ℤ` and `(Set.univ : Set ℤ)` (neither least nor greatest element).

**Main declarations**

- `PaperLib.Order.orderIsoNatIciOne`, `PaperLib.Order.orderIsoNatDualIicNegOne`, `PaperLib.Order.orderIsoFinIccOne`, `PaperLib.Order.orderIsoIntUniv`: canonical order isomorphisms between `ℕ`, `ℕᵒᵈ`, `Fin d`, `ℤ` and standard subsets of `ℤ`, with `@[simp, grind =]` evaluation APIs.
- `PaperLib.Order.IsDBlock.locallyFiniteOrder`: locally finite order structure on `↥B` for a `D`-block `B`.
- `PaperLib.Order.nonempty_orderIso_fin_of_finite`, `PaperLib.Order.nonempty_orderIso_fin_ncard_of_finite`, `PaperLib.Order.nonempty_orderIso_Icc_one_of_finite`, `PaperLib.Order.nonempty_orderIso_Icc_one_ncard_of_finite`: order-isomorphism classification of finite subsets of a linear order.
- `PaperLib.Order.IsDBlock.finite_of_isLeast_isGreatest`, `PaperLib.Order.IsDBlock.finite_iff_exists_isLeast_and_isGreatest`, `PaperLib.Order.IsDBlock.orderIso_nat_of_isLeast_not_isGreatest`, `PaperLib.Order.IsDBlock.orderIso_iciOne_of_isLeast_not_isGreatest`, `PaperLib.Order.IsDBlock.nonempty_orderIso_iciOne_iff`, `PaperLib.Order.IsDBlock.orderIso_natDual_of_not_isLeast_isGreatest`, `PaperLib.Order.IsDBlock.orderIso_iicNegOne_of_not_isLeast_isGreatest`, `PaperLib.Order.IsDBlock.nonempty_orderIso_iicNegOne_iff`, `PaperLib.Order.IsDBlock.orderIso_int_of_not_isLeast_not_isGreatest`, `PaperLib.Order.IsDBlock.orderIso_intUniv_of_not_isLeast_not_isGreatest`, `PaperLib.Order.IsDBlock.nonempty_orderIso_int_iff`, `PaperLib.Order.IsDBlock.nonempty_orderIso_intUniv_iff`, `PaperLib.Order.IsDBlock.classification`, `PaperLib.Order.IsDBlock.classification_int`: 4-way classification of `D`-blocks and exact extremum characterizations.
- `PaperLib.Order.isDBlock_self_of_int`, `PaperLib.Order.infinite_int_subset_orderIso_trichotomy`, `PaperLib.Order.infinite_int_subset_orderIso_intUniv_iff`, `PaperLib.Order.infinite_int_subset_orderIso_iciOne_iff`, `PaperLib.Order.infinite_int_subset_orderIso_iicNegOne_iff`: block property for nonempty `D ⊆ ℤ` and trichotomy for infinite subsets of `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Every nonempty locally finite linear order (in particular every D-block) is order-isomorphic to a finite chain Fin d, ω, ω*, or ζ; every infinite subset of ℤ is order-isomorphic to ω, ω*, or ζ. (7 declarations; Hausdorff 1908; Fraïssé 1986; Davey & Priestley 2002)

**Sources**: [Fraïssé 1986](https://openalex.org/W1561798411), *Theory of Relations*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; Enderton 1977, *Elements of Set Theory*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*


### Scattered Linear Orders, Order-Type Operations, and Hausdorff's Dense-Sum Representation

`PaperLib.Order.LinearOrder.Scattered.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/Scattered/Basic.lean) · 93 public theorems · 17 definitions · 1,097 lines

A linear order `α` is *scattered* (`PaperLib.Order.IsScattered α`) if there exists no order embedding `ℚ ↪o α` (equivalently, no subset `s : Set α` is order-isomorphic to `ℚ`). This module develops the foundational theory of scattered linear orders, order-type duality and indexed lexicographic sums on `OrderType`, Cantor's order-type characterization of `η = OrderType.type ℚ` (exposing `PaperLib.OrderType.eta_def` and `PaperLib.OrderType.theta_def` via `import all Mathlib.Order.Types.Arithmetic`), and Hausdorff's dense-sum condensation theorem.

**Main definitions**

- `PaperLib.Order.IsScattered`: scattered linear orders admitting no order embedding `ℚ ↪o α`.
- `PaperLib.Order.ScatteredIntervalRel`, `PaperLib.Order.scatteredCondensationSetoid`, `PaperLib.Order.ScatteredCondensation`, `PaperLib.Order.ScatteredCondensation.Fiber`, `PaperLib.Order.hausdorffDenseSumIso`: Hausdorff's scattered-interval condensation quotient and the explicit order isomorphism `L ≃o Σₗ c : ScatteredCondensation L, c.Fiber`.
- `PaperLib.OrderType.dual`, `PaperLib.OrderType.omegaStar`, `PaperLib.OrderType.zeta`, `PaperLib.OrderType.sum`, `PaperLib.OrderType.IsScattered`: order-type reversal involution, `ω*`, `ζ = ω* + ω`, indexed lexicographic sums, and scattered order types.

**Main results**

- `PaperLib.Order.isScattered_def`, `PaperLib.Order.isScattered_iff`, `PaperLib.Order.isScattered_iff_forall_set_isEmpty_orderIso`, `PaperLib.Order.isScattered_iff_forall_nontrivial_not_denselyOrdered`, `PaperLib.Order.isScattered_tfae`: equivalence of the rational-embedding, rational-suborder, and no-nontrivial-dense-suborder characterizations.
- `PaperLib.Order.IsScattered.of_orderEmbedding`, `PaperLib.Order.OrderIso.isScattered_iff`, `PaperLib.Order.instIsScatteredOrderDual`, `PaperLib.Order.instIsScatteredSubtype`, `PaperLib.Order.IsScattered.subset`, `PaperLib.Order.instIsScatteredOfWellFoundedLT`, `PaperLib.Order.instIsScatteredOfWellFoundedGT`, `PaperLib.Order.instIsScatteredOfFinite`, `PaperLib.Order.instIsScatteredSigmaLex`, `PaperLib.Order.instIsScatteredSumLex`, `PaperLib.Order.isScattered_union`, `PaperLib.Order.instIsScatteredUnion`: closure properties of scatteredness.
- `PaperLib.Order.instIsScatteredNat`, `PaperLib.Order.instIsScatteredNatDual`, `PaperLib.Order.instIsScatteredInt`, `PaperLib.Order.not_isScattered_rat`, `PaperLib.Order.not_isScattered_real`: scattered and non-scattered witnesses.
- `PaperLib.OrderType.eta_def`, `PaperLib.OrderType.theta_def`, `PaperLib.OrderType.type_int`, `PaperLib.OrderType.isScattered_iff_not_eta_le`, `PaperLib.OrderType.type_eq_lift_eta_iff`, `PaperLib.OrderType.exists_denselyOrdered_sum_isScattered`: definitional bridges for `η` and `θ`, `type ℤ = ζ`, Cantor's characterization of `lift.{u} η`, and the `OrderType` dense-sum theorem.

**Literature-linked results**

- *theorem, exact match* — Scattered linear orders, Hausdorff's finite-interval condensation quotient, and countable linear order types. (7 declarations; Hausdorff 1908; Cantor 1895)
- *theorem, exact match* — Cantor's order-type characterization of Q (η) and Hausdorff's dense-sum condensation representation of linear orders. (7 declarations; Cantor 1895; Hausdorff 1908; Rosenstein 1982)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)60589-9), *Chapter 4 Condensing Linear Orderings*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*; [Cantor 1895](https://doi.org/10.1007/bf02124929), *Beiträge zur Begründung der transfiniten Mengenlehre*


### Hausdorff's Classification of Countable Scattered Linear Orders

`PaperLib.Order.LinearOrder.Scattered.Hausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/Scattered/Hausdorff.lean) · 70 public theorems · 15 definitions · 1,199 lines

This module proves **Hausdorff's Classification Theorem for Countable Scattered Linear Orders** (Rosenstein, Theorem 5.24): for a linear order `L : Type u` with order type `o = OrderType.type L`, the following three conditions are equivalent:

1. `L` is countable and scattered (`Countable L ∧ PaperLib.Order.IsScattered L`, or `o.card ≤ Cardinal.aleph0 ∧ PaperLib.OrderType.IsScattered o`).
2. `L` is very discrete (`PaperLib.Order.IsVeryDiscrete L`, i.e., `PaperLib.OrderType.IsVeryDiscrete o`: `o ∈ VD_α` for some countable ordinal `α < ω₁`).
3. `o` belongs to Hausdorff's constructive closure class `𝓒` (`PaperLib.OrderType.IsHausdorffConstructible`, `PaperLib.Order.IsHausdorffConstructible`), inductively generated from `1` under indexed lexicographic sums over finite chains `Fin k` (`k : ℕ`), `ℕ` (`ω`), and `ℕᵒᵈ` (`ω*`).

**Main definitions**

- `PaperLib.OrderType.IsHausdorffConstructible`, `PaperLib.Order.IsHausdorffConstructible`: Hausdorff's constructive closure class `𝓒` on `OrderType` and linear orders.
- `PaperLib.Order.VeryDiscreteIntervalRel`, `PaperLib.Order.veryDiscreteCondensationSetoid`, `PaperLib.Order.VeryDiscreteCondensation`, `PaperLib.Order.VeryDiscreteCondensation.Fiber`, `PaperLib.Order.VeryDiscreteCondensation.repOrderEmbedding`: Hausdorff's very-discrete-interval condensation quotient, fibers, and representative embedding.

**Main results**

- `PaperLib.OrderType.IsHausdorffConstructible.minimal`, `PaperLib.OrderType.IsHausdorffConstructible.{add,sum_of_finite,sum_nat,sum_nat_dual,sum_int, dual}`, `PaperLib.OrderType.isHausdorffConstructible_lift`, `PaperLib.OrderType.isHausdorffConstructible_iff_isVeryDiscrete`, `PaperLib.Order.isHausdorffConstructible_iff_isVeryDiscrete`: closure API and equivalence of Hausdorff constructibility with the very discrete hierarchy.
- `PaperLib.Order.isVeryDiscrete_of_forall_veryDiscreteIntervalRel`, `PaperLib.Order.instDenselyOrderedVeryDiscreteCondensation`, `PaperLib.Order.instIsScatteredVeryDiscreteCondensation`, `PaperLib.Order.instSubsingletonVeryDiscreteCondensation`: exhaustion of countable classes, density of the condensation quotient, and scattered collapse.
- `PaperLib.Order.isVeryDiscrete_iff_countable_and_isScattered`, `PaperLib.Order.isHausdorffConstructible_iff_countable_and_isScattered`, `PaperLib.Order.countable_scattered_tfae`, `PaperLib.OrderType.isVeryDiscrete_iff_card_le_aleph0_and_isScattered`, `PaperLib.OrderType.isHausdorffConstructible_iff_card_le_aleph0_and_isScattered`, `PaperLib.OrderType.countable_scattered_tfae`, `PaperLib.OrderType.card_eq_aleph0_and_isScattered_iff_isVeryDiscrete`: Hausdorff's classification theorems for linear orders and order types.
- `PaperLib.Order.instIsHausdorffConstructibleInt`, `PaperLib.Order.not_isHausdorffConstructible_{rat,real}`, `PaperLib.Order.isScattered_and_not_isVeryDiscrete_omega1`, `PaperLib.Order.isScattered_and_not_isHausdorffConstructible_omega1`: positive, negative, and uncountable sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Hausdorff's constructive closure class C of order types and very-discrete condensation equivalence relation. (4 declarations; Hausdorff 1908; Rosenstein 1982)
- *theorem, exact match* — Hausdorff's Classification Theorem for Countable Scattered Linear Orders and the uncountable counterexample ω₁. (7 declarations; Hausdorff 1908; Rosenstein 1982)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)60590-5), *Chapter 5 Hausdorff's Theorem*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*


### Infinite Normal-Form Decomposition of Very Discrete Order Types

`PaperLib.Order.LinearOrder.Scattered.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/Scattered/NormalForm.lean) · 41 public theorems · 11 definitions · 1,271 lines

Every countably infinite very discrete order type `ξ ∈ VD_α` at hierarchy stage `α ≥ 2` admits a spacer-core decomposition: either `ξ` is already one of the three infinite basic index chains `ω`, `ω*`, or `ζ`, or `ξ` decomposes over a nonempty basic index chain `ι` (canonically `Fin (m + 1)`, `ℕ`, `ℕᵒᵈ`, or `ℤ`) as `ξ = ∑_{i ∈ ι} (h i + core i + k i)` with finite spacers `h i, k i : ℕ` and countably infinite strictly lower-stage cores `core i ∈ ⋃_{β < α} VD_β` (`PaperLib.OrderType.IsInfiniteCoreBelow α (core i)`). Conversely, every nonempty basic-indexed spacer sum of lower-stage infinite cores defines a countably infinite member of `VD_α`. We also formalize the sharpness witnesses at stages `α = 1` (no infinite cores exist below `1`) and `α = 2` (`vdRank (ω* + ζ + ω) = 2`).

**Main definitions**

- `PaperLib.OrderType.IsInfiniteCoreBelow`: countably infinite order types appearing at strictly lower stages `β < α` of Hausdorff's very discrete hierarchy, together with `PaperLib.OrderType.isInfiniteCoreBelow_def` and `PaperLib.OrderType.isInfiniteCoreBelow_iff`.

**Main results**

- `PaperLib.OrderType.sum_comp_orderIso`, `PaperLib.OrderType.sum_sumLex`, `PaperLib.OrderType.sum_sigmaLex`, `PaperLib.OrderType.sum_fin_succ`, `PaperLib.OrderType.sum_fin_three`, `PaperLib.OrderType.sum_subtype_ne_zero`: structural reindexing, binary-split, associativity, `Fin`-step, three-term, and nonzero-support laws for `PaperLib.OrderType.sum`.
- `PaperLib.OrderType.sum_fin_natCast`, `PaperLib.OrderType.sum_nat_pos_natCast`, `PaperLib.OrderType.sum_nat_dual_pos_natCast`, `PaperLib.OrderType.sum_int_pos_natCast`: evaluation of finite and positive-finite sums over `Fin k`, `ℕ`, `ℕᵒᵈ`, and `ℤ`.
- `PaperLib.OrderType.eq_natCast_or_card_eq_aleph0_of_card_le_aleph0`, `PaperLib.OrderType.eq_basic_of_card_eq_aleph0_of_isVeryDiscreteAt_one`, `PaperLib.OrderType.IsVeryDiscreteAt.isVeryDiscrete`: countable cardinality dichotomies and stabilization of `VD_α` inside `VD`.
- `PaperLib.OrderType.IsVeryDiscreteAt.eq_basic_or_exists_spacer_sum`, `PaperLib.OrderType.IsVeryDiscreteAt.eq_basic_or_four_way_spacer_sum`, `PaperLib.OrderType.isVeryDiscreteAt_and_card_eq_aleph0_spacer_sum`, `PaperLib.OrderType.isVeryDiscreteAt_and_card_eq_aleph0_iff_spacer_sum`: general basic-index, canonical four-way (`Fin (m + 1)`, `ℕ`, `ℕᵒᵈ`, `ℤ`), converse, and biconditional infinite normal-form decompositions at stages `α ≥ 2`.
- `PaperLib.OrderType.not_isInfiniteCoreBelow_one`, `PaperLib.OrderType.isVeryDiscreteAt_two_omegaStar_add_zeta_add_omega0`, `PaperLib.OrderType.vdRank_omegaStar_add_zeta_add_omega0`, `PaperLib.OrderType.omegaStar_add_zeta_add_omega0_eq_sum_int`: stage-`1` and stage-`2` sharpness witnesses.

**Literature-linked results**

- *theorem, narrower than source* — Auxiliary predicate for countably infinite order types appearing at strictly lower Hausdorff rank α. (1 declaration; Rosenstein 1982)
- *theorem, close match* — Infinite normal-form spacer-core decomposition at successor and limit stages of Hausdorff's very discrete hierarchy VD_α. (4 declarations; Rosenstein 1982; Hausdorff 1908)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)60590-5), *Chapter 5 Hausdorff's Theorem*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*


### The Very Discrete Hierarchy, Hausdorff Rank, and Powers of ω

`PaperLib.Order.LinearOrder.Scattered.VeryDiscrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/Scattered/VeryDiscrete.lean) · 130 public theorems · 16 definitions · 1,492 lines

Flags: 2 formalization caveats

Formalizes Hausdorff's very discrete hierarchy `VD_α`, Hausdorff rank `vdRank`, closure properties, exact ranks of `0, 1, k ≥ 2, ω, ω*, ζ`, and finite powers `ω^n` (`PaperLib.OrderType.omegaPow`).

**Main definitions**

- `PaperLib.OrderType.IsBasicIndex`, `PaperLib.OrderType.IsVeryDiscreteAt`, `PaperLib.OrderType.IsVeryDiscrete`, `PaperLib.OrderType.vdRank`, `PaperLib.OrderType.omegaPow`: basic index chains (`k : ℕ`, `ω`, `ω*`, `ζ`), hierarchy stages `VD_α`, `VD`, rank, and `ω^n`.
- `PaperLib.Order.IsVeryDiscreteAt`, `PaperLib.Order.IsVeryDiscrete`, `PaperLib.Order.vdRank`: linear-order counterparts via `OrderType.type`.

**Main results**

- `PaperLib.OrderType.IsBasicIndex.{of_le,subtype,finite_Icc}`, `not_isBasicIndex_eta`, `not_isBasicIndex_omega0_add_omega0`, `natCast_add_omega0`, `omegaStar_add_natCast`: basic-index closure and arithmetic.
- `PaperLib.OrderType.isVeryDiscreteAt_{zero,pos,one}_iff`, `IsVeryDiscreteAt.{mono,of_le,dual}`, `IsVeryDiscrete.sum`, `vdRank_lt_omega1`, `vdRank_eq_iff_of_isVeryDiscrete`: hierarchy closure.
- `PaperLib.OrderType.vdRank_{zero,one,natCast,omega0,omegaStar,zeta,omegaPow}`, `omegaPow_eq_pow`, `omegaPow_le_add_iff`, `not_isVeryDiscreteAt_omegaPow_sub_one`: exact ranks and `ω^n`.
- `PaperLib.Order.OrderIso.{isVeryDiscreteAt_iff,isVeryDiscrete_iff,vdRank_eq}`, `PaperLib.Order.IsVeryDiscrete.{of_orderEmbedding,countable,isScattered}`, `PaperLib.Order.not_isVeryDiscrete_{rat,real,omega1}`: linear-order invariance and witnesses.

**Literature-linked results**

- *theorem, exact match* — Basic index chains, transfinite hierarchy VD_α, Hausdorff rank, and finite ordinal powers ω^n. (8 declarations; Hausdorff 1908; Rosenstein 1982)
- *theorem, exact match* — Strict ω₁ bound on Hausdorff rank, scatteredness of VD, exact Hausdorff rank vdRank(ω^n) = n, and refutation on ω₁. (7 declarations; Hausdorff 1908; Rosenstein 1982)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)60590-5), *Chapter 5 Hausdorff's Theorem*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Scattered Linear Orders and the Finite-Interval Hausdorff Condensation Tower

`PaperLib.Order.LinearOrder.ScatteredCondensationTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/LinearOrder/ScatteredCondensationTower.lean) · 76 public theorems · 18 definitions · 1,400 lines

This module formalizes Rosenstein's theory of scattered linear orders (`IsScatteredLinearOrder`), the finite-interval condensation operator (`condenseStep`), and the transfinite Hausdorff condensation tower (`hausdorffTowerCondensation`) culminating in Hausdorff's characterization of scattered linear orders via quotient collapse and dense-quotient Cantor embeddings.

**Main declarations**

- **`IsScatteredLinearOrder` and Rosenstein closure theorems**:
- `PaperLib.Order.LinearOrder.ScatteredCondensationTower.IsScatteredLinearOrder` (`IsEmpty (ℚ ↪o L)`), with `isScatteredLinearOrder_def`, `isScatteredLinearOrder_iff`, `isScatteredLinearOrder_iff_orderIsScattered`, `isScatteredLinearOrder_iff_forall_nontrivial_not_denselyOrdered`, and `isScatteredLinearOrder_tfae`.
- Closure under order embeddings, subtypes, order isomorphisms, order duals, well-founded `<` and `>` orders, finite orders, lexicographic sums (`Σₗ`), binary lexicographic sums (`⊕ₗ`), lexicographic products (`×ₗ`), and binary unions (`s ∪ t`).
- **Finite-interval condensation `~_F` and the condensation step operator**:
- `PaperLib.Order.LinearOrder.ScatteredCondensationTower.FiniteIntervalRel`, `PaperLib.Order.LinearOrder.ScatteredCondensationTower.finiteBlockCondensation`, `PaperLib.Order.LinearOrder.ScatteredCondensationTower.FiniteBlockQuotient`, `PaperLib.Order.LinearOrder.ScatteredCondensationTower.eqCondensation`, and `PaperLib.Order.LinearOrder.ScatteredCondensationTower.condenseStep`.
- Fixed-point criterion `condenseStep_eq_self_iff_denselyOrdered` characterizing `condenseStep c = c ↔ DenselyOrdered c.Quotient`.
- **Transfinite Hausdorff condensation tower and Hausdorff's Theorem**:
- `PaperLib.Order.LinearOrder.ScatteredCondensationTower.hausdorffTowerCondensation` via `Ordinal.limitRecOn`, recursion laws (`_zero`, `_one`, `_succ`, `_limit`), monotonicity, interval/fiber scatteredness, stabilization (`exists_hausdorffTowerCondensation_fixedPoint`), Cantor embedding from any nontrivial fixed point (`nonempty_rat_orderEmbedding_of_fixedPoint_nontrivial`), Hausdorff condensation rank `hausdorffCondensationRank`, and the main theorem `finiteBlockCondensation_iteratedHausdorff_rank`.
- **Concrete rank computations and collapse examples**:
- `int_hausdorffCondensationRank` (`ℤ`, rank `1`),
- `intProdLexInt_hausdorffCondensationRank` (`ℤ ×ₗ ℤ`, rank `2`),
- `ratProdLexInt_hausdorffCondensationRank` (`ℚ ×ₗ ℤ`, rank `1`, non-scattered with quotient `≃o ℚ`), and
- `omega1_hausdorffTower_collapse` (uncountable well-order `(Ordinal.omega 1 : Ordinal.{0}).ToType`).
- All proofs in this module rely only on standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Finite-interval condensation c_F, iterated condensation step, transfinite Hausdorff condensation tower, and condensation rank. (6 declarations; Hausdorff 1908; Rosenstein 1982)
- *theorem, exact match* — Stabilization of the transfinite finite-interval condensation tower: a linear order is scattered iff its stabilized quotient is subsingleton (otherwise ℚ embeds into it). (8 declarations; Hausdorff 1908; Rosenstein 1982)

**Sources**: [Rosenstein 1982](https://doi.org/10.1016/s0079-8169(08)x6040-4), *Linear Orderings*; [Fraïssé 1986](https://openalex.org/W1561798411), *Theory of Relations*; [Hausdorff 1908](https://doi.org/10.1007/bf01451165), *Grundzüge einer Theorie der geordneten Mengen*


