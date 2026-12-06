# Extension

Area `PaperLib.Order.Extension` of DeepMind's PaperLib: 23 modules, 1,066 public theorems, 193 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveUtility` | 20 | Additive State-Dependent Utility Representations under Finite Cancellation |
| `Balancing/Basic` | 107 | Linear-Extension Balancing, Average Heights, Incomparability Degrees, and Ideal Cuts |
| `Balancing/BoundedWidth` | 12 | The $1/3$–$2/3$ Conjecture and Bounded-Width Asymptotic $1/2$-Balancing |
| `Balancing/IdealHeight` | 11 | Kahn's Order-Ideal Average-Height Conjecture and Dual Cut Corollaries |
| `ExactSelectionBounds` | 9 | Exact Selection Comparison Lower Bounds of Dörrer et al. (SEA 2025) |
| `ForestPoset` | 67 | Forest Posets, Dual Forest Posets, and Rooted-Tree Decompositions |
| `HookLength` | 52 | Rooted-Tree Recurrences, Knuth–Björner–Wachs Hook-Length Formula, and Star-Forest Hook Sums |
| `LexicographicRefinement` | 54 | Lexicographic Refinement of Binary Relations |
| `LinearExtension` | 53 | Linear Extensions of Finite Posets and Extremal Decompositions |
| `LinearExtensionShuffle` | 47 | Ordinal Sums, Unique-Extremum Removal, and Multinomial Shuffle Formulas for Linear Extensions |
| `LinearExtensionTransitivity` | 19 | Adjacent-Swap Transitivity of Linear Extensions and Finite-Poset Extrema |
| `OrderIntersection` | 30 | Szpilrajn's Separation and Order-Intersection Principle |
| `PosetHook` | 50 | Upper and Lower Poset Hook Sizes |
| `PreferenceContinuity` | 54 | Topological and Sequential Continuity, Convexity, and Quasiconcavity of Preferences |
| `PreferenceContour` | 126 | Preference Relations, Contour Sets, and Ordinal Utility Representations |
| `Promotion/Basic` | 100 | Linear Extensions, Bender–Knuth Involutions, Promotion, and Evacuation |
| `Promotion/Cactus` | 62 | Ordinal-Sum Splitting, Disjoint-Union Equivariance, and LE-Cactus Posets |
| `RankInterval` | 51 | Rank Intervals of Finite Posets and Interval-Order Representations |
| `RichterPeleg` | 36 | Multi-Utility Representations, Bijective Richter--Peleg Extensions, and Preorder Width |
| `SchmeidlerCompleteness` | 8 | Schmeidler's Completeness Theorem and the Lexicographic Continuity/Richter–Peleg Obstruction |
| `SelectionComplexity` | 60 | Comparison Trees and Selection Complexity on Finite Posets |
| `TopK` | 4 | Deterministic Top-k Selection, Polyhedral Cone Convexity, and Perturbation Stability |
| `TreeBetweennessConjecture` | 34 | Monadic Second-Order Logic and Induced Betweenness in Order-Theoretic Trees |

### Additive State-Dependent Utility Representations under Finite Cancellation

`PaperLib.Order.Extension.AdditiveUtility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/AdditiveUtility.lean) · 20 public theorems · 3 definitions · 653 lines

This module develops the finite Scott–Kraft / Blume–Easley–Halpern additive state-dependent utility representation theorem from the finite cancellation axiom, together with finite total-preorder well-order extension lemmas with optional pinned minimum and product fiberwise tie-breaking:

1. **Cancellation along a state-outcome map**: `Order.SatisfiesCancellationAlong` and its specialization `Order.SatisfiesCancellation` on acts `S → O`, together with finiteness-free consequences (extensional indifference, reflexivity, transitivity, preference-relation structure, state-wise independence, and necessity under an additive real-valued utility).
2. **Scott–Kraft / BEH representation theorem**: rational and real-valued additive state-dependent utility representations (`Order.exists_rat_additiveUtility_along`, `Order.exists_additiveUtility_along_iff`, `Order.exists_additiveUtility_iff_total_and_cancellation`) for finite state and outcome spaces, proved via Fourier–Motzkin duality (`Matrix.exists_mulVec_le_iff_not_exists_dual`) over `ℚ`.
3. **Finite total-preorder well-order extensions and fiberwise pinning**: linear order refinements of finite preference relations with or without a pinned least element, well-orderedness and unique least elements of nonempty subsets, fiberwise-pinned product linear orders, and nontrivial separation witnesses on `Fin 2 → Fin 2`.

**Main declarations**

- `Order.SatisfiesCancellationAlong`, `Order.SatisfiesCancellation`
- `Order.SatisfiesCancellationAlong.antisymmRel_of_eq`, `Order.SatisfiesCancellationAlong.refl`, `Order.SatisfiesCancellationAlong.trans`, `Order.SatisfiesCancellationAlong.isPreferenceRel`, `Order.SatisfiesCancellationAlong.independence`, `Order.SatisfiesCancellationAlong.of_additiveUtility`
- `Order.exists_rat_additiveUtility_along`, `Order.exists_additiveUtility_along_iff`, `Order.exists_additiveUtility_iff_total_and_cancellation`
- `Order.exists_isLinearOrder_refining`, `Order.exists_isLinearOrder_refining_with_least`, `Order.isWellOrder_of_isLinearOrder_finite`, `Order.existsUnique_least_of_isLinearOrder_finite`, `Order.exists_isLinearOrder_prod_fst_with_fiber_least`
- `Order.exists_total_satisfiesCancellation_and_additiveUtility`, `Order.exists_preferenceRel_not_satisfiesCancellation_and_no_additiveUtility`

**Literature-linked results**

- *theorem, close match* — Rational-valued additive state-dependent utility representation on finite state and outcome spaces under totality and finite cancellation via Fourier–Motzkin duality. (1 declaration; Scott 1964; Blume, Easley & Halpern 2021)
- *theorem, close match* — Necessary and sufficient characterization of additive real-valued utility representations along a state-outcome map via totality and finite cancellation. (1 declaration; Scott 1964; Kraft, Pratt & Seidenberg 1959; Blume, Easley & Halpern 2021)
- *theorem, exact match* — Finite Scott–Kraft / Blume–Easley–Halpern additive state-dependent utility representation theorem: a preference relation on acts S → O admits an additive utility iff it is total and satisfies finite cancellation. (1 declaration; Scott 1964; Kraft, Pratt & Seidenberg 1959; Blume, Easley & Halpern 2021)

**Sources**: [Scott 1964](https://doi.org/10.1016/0022-2496(64)90002-1), *Measurement structures and linear inequalities*; [Kraft, Pratt & Seidenberg 1959](https://doi.org/10.1214/aoms/1177706260), *Intuitive Probability on Finite Sets*; [Blume, Easley & Halpern 2021](https://doi.org/10.1016/j.jet.2021.105306), *Constructive decision theory*


### Linear-Extension Balancing, Average Heights, Incomparability Degrees, and Ideal Cuts

`PaperLib.Order.Extension.Balancing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/Balancing/Basic.lean) · 107 public theorems · 19 definitions · 1,486 lines

Flags: 4 formalization caveats

This module develops the foundational calculus of linear-extension precedence probabilities, pairwise and global balancing coefficients, average linear-extension heights, incomparability degrees, ordinal-sum decompositions, order-ideal height bounds, and bounded-width balancing constructions:

1. `PaperLib.Order.FinLinearExtension P` and 1-indexed rank `PaperLib.Order.FinLinearExtension.rank`.
2. `PaperLib.Order.precProb`, `PaperLib.Order.pairBalance`, and `PaperLib.Order.posetBalance` with complementarity, comparability boundary values, bounds in $[0, 1]$ and $[0, 1 / 2]$, chain/subsingleton vanishing, order-isomorphism invariance, and order-dual symmetry.
3. `PaperLib.Order.avgExtHeight`, bounds $1 \le h_P(x) \le |P|$, monotonicity, strict gap, precedence-sum representation, Gauss sum $\sum_{x \in P} h_P(x) = |P|(|P| + 1) / 2$, extremal pinning, order isomorphism invariance, and order-dual reflection $h_{P^{\mathrm{op}}}(x) = |P| + 1 - h_P(x)$.
4. `PaperLib.Order.incompDeg` and `PaperLib.Order.maxIncompDeg`, width-$1$ vanishing, and ordinal-sum formulas on $P \oplus_{\mathrm{lex}} Q$ for `precProb`, `posetBalance`, `posetWidth`, and `maxIncompDeg`.
5. `PaperLib.Order.complDualLowerSet`, average-height lower bounds on finite lower sets ($|\max(I)| = 1$ and $|I| \le |\max(I)| + 1$), sharpness examples on $\mathrm{Fin}\, 2$ and $\mathrm{Fin}\, 3 \oplus \mathrm{Unit}$, chain-plus-singleton formulas on $\mathrm{Fin}\, L \oplus \mathrm{Unit}$, and `PaperLib.Order.SigmaLexStack`.

**Main declarations**

- `PaperLib.Order.FinLinearExtension`, `PaperLib.Order.finLinearExtensionEquivSubtype`, `PaperLib.Order.FinLinearExtension.rank`
- `PaperLib.Order.precProb`, `PaperLib.Order.pairBalance`, `PaperLib.Order.posetBalance`
- `PaperLib.Order.avgExtHeight`, `PaperLib.Order.sum_avgExtHeight`, `PaperLib.Order.avgExtHeight_orderDual`
- `PaperLib.Order.incompDeg`, `PaperLib.Order.maxIncompDeg`, `PaperLib.Order.maxIncompDeg_eq_zero_of_posetWidth_le_one`
- `PaperLib.Order.posetBalance_lexSum`, `PaperLib.Order.posetWidth_lexSum`, `PaperLib.Order.maxIncompDeg_lexSum`
- `PaperLib.Order.complDualLowerSet`, `PaperLib.Order.exists_mem_ncard_le_avgExtHeight_of_ncard_maximal_eq_one`, `PaperLib.Order.exists_mem_sub_ncard_maximal_add_one_le_avgExtHeight_of_ncard_le`, `PaperLib.Order.not_exists_mem_Iic_fin_two_add_pos_le_avgExtHeight`, `PaperLib.Order.not_forall_maximal_le_avgExtHeight_fin_three_sum_unit`
- `PaperLib.Order.posetWidth_fin_sum_unit`, `PaperLib.Order.maxIncompDeg_fin_sum_unit`, `PaperLib.Order.posetBalance_fin_sum_unit_ge`, `PaperLib.Order.SigmaLexStack`, `PaperLib.Order.posetBalance_sigmaLexStack`

**Literature-linked results**

- *theorem, close match* — Fundamental identities for linear-extension precedence probabilities, average heights, ordinal-sum invariance of δ(P), and exact balancing formulas on C_m ⊕ 1 and stacked width-2 posets. (12 declarations; Kahn & Saks 1984; Brightwell 1999; Aires & Kahn 2025)
- *theorem, close match* — Unconditional principal-ideal and small-ideal base cases of the order-ideal average-height bound together with an explicit witness showing not every maximal element of an ideal need satisfy h_P(x) ≥ |I| - |max(I)| + 1. (4 declarations; Haqi 2026; Brightwell & Trotter 2002)

**Sources**: [Trotter 2001](https://doi.org/10.56021/9780801844256), *Combinatorics and Partially Ordered Sets*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Kislitsyn 1968](https://doi.org/10.1007/bf01111312), *A finite partially ordered set and its corresponding set of permutations*; [Fredman 1976](https://doi.org/10.1016/0304-3975(76)90078-5), *How good is the information theory bound in sorting?*; [Kahn & Saks 1984](https://doi.org/10.1007/bf00565647), *Balancing poset extensions*; [Aires & Kahn 2025](https://doi.org/10.48550/arxiv.2510.26134), *Variance vs. range for linear extensions, and balancing extensions in posets of bounded width*; [Brightwell 1999](https://doi.org/10.1016/s0012-365x(98)00311-2), *Balanced pairs in partial orders*; [Haqi 2026](https://doi.org/10.48550/arxiv.2608.12678), *On the Gap of Finite Posets*; [Brightwell & Trotter 2002](https://doi.org/10.1016/s0012-365x(02)00432-6), *A combinatorial approach to correlation inequalities*


### The $1/3$–$2/3$ Conjecture and Bounded-Width Asymptotic $1/2$-Balancing

`PaperLib.Order.Extension.Balancing.BoundedWidth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/Balancing/BoundedWidth.lean) · 12 public theorems · 2 definitions · 309 lines

Flags: states conjecture(s)

This module formalizes the conjecture and bounded-width asymptotic balancing theory of linear extensions of finite partially ordered sets under standard Lean axioms:

1. **The $1/3$–$2/3$ Conjecture** (`PaperLib.Order.OneThirdTwoThirdsConjecture`): defined once as a canonical `Prop` predicate asserting $\delta(P) \ge 1 / 3$ whenever `2 ≤ posetWidth P`, with definitional and equivalence lemmas (`PaperLib.Order.oneThirdTwoThirdsConjecture_def`, `PaperLib.Order.oneThirdTwoThirdsConjecture_iff`) and universe-polymorphic consequences proved under standard Lean axioms (`PaperLib.Order.posetBalance_ge_one_third_of_oneThirdTwoThirdsConjecture`, `PaperLib.Order.exists_pair_one_third_le_precProb_le_two_thirds_of_oneThirdTwoThirdsConjecture`).
2. **Bounded-width incomparability $1/2$-balancing conjecture** (`PaperLib.Order.BoundedWidthBalancingConjecture`): defined as a canonical `Prop` conjecture (addressed in the unrefereed preprint of M. Aires and J. Kahn (2025)) with `PaperLib.Order.boundedWidthBalancingConjecture_def` and `PaperLib.Order.boundedWidthBalancingConjecture_iff`, together with its conditional universe-polymorphic, pairwise $(1/2 - \varepsilon, 1/2 + \varepsilon)$, sequential `Filter.Tendsto`, and eventual $1/3$-threshold consequences proved under standard Lean axioms.
3. **Unconditional asymptotic base and hypothesis-sharpness theorems**: asymptotic $1/2$-balancing on $\mathrm{Fin}(L + 1) \oplus \mathrm{Unit}$ (`PaperLib.Order.tendsto_posetBalance_fin_sum_unit_half`) and explicit refutation of the cardinality-threshold variant at width $2$ via `PaperLib.Order.SigmaLexStack` (`PaperLib.Order.not_exists_card_threshold_posetBalance_gt_width_two`).

**Main declarations**

- `PaperLib.Order.OneThirdTwoThirdsConjecture`, `PaperLib.Order.oneThirdTwoThirdsConjecture_def`, `PaperLib.Order.oneThirdTwoThirdsConjecture_iff`, `PaperLib.Order.posetBalance_ge_one_third_of_oneThirdTwoThirdsConjecture`, `PaperLib.Order.exists_pair_one_third_le_precProb_le_two_thirds_of_oneThirdTwoThirdsConjecture`
- `PaperLib.Order.BoundedWidthBalancingConjecture`, `PaperLib.Order.boundedWidthBalancingConjecture_def`, `PaperLib.Order.boundedWidthBalancingConjecture_iff`, `PaperLib.Order.exists_maxIncompDeg_threshold_posetBalance_gt`, `PaperLib.Order.exists_maxIncompDeg_threshold_exists_pair_abs_precProb_sub_half_lt`, `PaperLib.Order.tendsto_posetBalance_half_of_posetWidth_le`, `PaperLib.Order.exists_maxIncompDeg_threshold_one_third_le_posetBalance`
- `PaperLib.Order.tendsto_posetBalance_fin_sum_unit_half`, `PaperLib.Order.not_exists_card_threshold_posetBalance_gt_width_two`

**Literature-linked results**

- *conjecture, exact match* — The 1/3–2/3 Conjecture of Kislitsyn (1968), Fredman (1976), and Linial (1984): every finite non-chain poset (width ≥ 2) satisfies δ(P) ≥ 1/3. (1 declaration; Kislitsyn 1968; Fredman 1976; Linial 1984)
- *theorem, close match* — Index-set reduction of the 1/3–2/3 Conjecture and existence of incomparable x, y with 1/3 ≤ P_P(x ≺ y) ≤ 2/3. (4 declarations; Kahn & Saks 1984; Linial 1984)
- *conjecture, exact match* — Statement of the bounded-width incomparability 1/2-balancing conjecture (addressed in the unrefereed preprint of Aires and Kahn (2025)): for fixed width bound w, δ(P) → 1/2 as maximum incomparability degree π(P) → ∞. (1 declaration; Aires & Kahn 2025)
- *theorem, exact match* — Bounded-width sequential and 1/3-threshold consequences of the bounded-width incomparability 1/2-balancing conjecture, unconditional 1/2-balancing limit on C_m ⊕ 1, and counterexample showing |P| cannot replace π(P) even at width 2. (8 declarations; Aires & Kahn 2025)

**Sources**: [Trotter 2001](https://doi.org/10.56021/9780801844256), *Combinatorics and Partially Ordered Sets*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Kislitsyn 1968](https://doi.org/10.1007/bf01111312), *A finite partially ordered set and its corresponding set of permutations*; [Fredman 1976](https://doi.org/10.1016/0304-3975(76)90078-5), *How good is the information theory bound in sorting?*; [Linial 1984](https://doi.org/10.1137/0213049), *The Information-Theoretic Bound is Good for Merging*; [Kahn & Saks 1984](https://doi.org/10.1007/bf00565647), *Balancing poset extensions*; [Aires & Kahn 2025](https://doi.org/10.48550/arxiv.2510.26134), *Variance vs. range for linear extensions, and balancing extensions in posets of bounded width*


### Kahn's Order-Ideal Average-Height Conjecture and Dual Cut Corollaries

`PaperLib.Order.Extension.Balancing.IdealHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/Balancing/IdealHeight.lean) · 11 public theorems · 1 definitions · 280 lines

Flags: states conjecture(s)

This module defines Kahn's order-ideal average-height conjecture on finite partially ordered sets (`PaperLib.Order.KahnIdealHeightConjecture`, recorded in Brightwell and Trotter (2002) and addressed in the unrefereed preprint of Haqi (2026)) and derives its universe-polymorphic, maximal-element, global-extremal, dual exterior-cut, and two-sided cut-boundary consequences under standard Lean axioms, together with unconditional base and hypothesis-sharpness witnesses.

**Main declarations**

- `PaperLib.Order.KahnIdealHeightConjecture`, `PaperLib.Order.kahnIdealHeightConjecture_def`, `PaperLib.Order.kahnIdealHeightConjecture_iff`: canonical `Prop` statement of Kahn's conjecture asserting that every nonempty lower set $I$ of a finite poset $P$ contains an element $x \in I$ with $|I| - |\max(I)| + 1 \le h_P(x)$.
- `PaperLib.Order.exists_mem_sub_ncard_maximal_add_one_le_avgExtHeight`: universe-polymorphic ideal-height bound derived from `PaperLib.Order.KahnIdealHeightConjecture`.
- `PaperLib.Order.exists_maximal_sub_ncard_maximal_add_one_le_avgExtHeight`: strengthening the witness $x$ to a maximal element of $I$.
- `PaperLib.Order.exists_isMax_card_sub_ncard_isMax_add_one_le_avgExtHeight`: specializing $I = \top$ on a nonempty finite poset $P$ to obtain $x \in \max(P)$ with $|P| - |\max(P)| + 1 \le h_P(x)$.
- `PaperLib.Order.exists_minimal_compl_avgExtHeight_le_add_ncard_minimal_compl` and `PaperLib.Order.exists_notMem_avgExtHeight_le_add_ncard_minimal_compl`: dual exterior-cut bounds producing $y \in \min(P \setminus I)$ with $h_P(y) \le |I| + |\min(P \setminus I)|$.
- `PaperLib.Order.exists_isMin_avgExtHeight_le_ncard_isMin`: minimal-element bound $h_P(y) \le |\min(P)|$ on any nonempty finite poset $P$.
- `PaperLib.Order.exists_maximal_minimal_compl_gap_le_boundary`: two-sided cut-boundary height comparison across any nontrivial cut $(I, P \setminus I)$.
- `PaperLib.Order.exists_isMin_avgExtHeight_le_ncard_isMin_of_ncard_eq_one` and `PaperLib.Order.not_exists_mem_bot_sub_ncard_maximal_add_one_le_avgExtHeight`: unconditional theorems proved under standard Lean axioms (unique-minimum base case and nonemptiness sharpness).

**Literature-linked results**

- *conjecture, exact match* — Kahn's order-ideal average-height conjecture (recorded in Brightwell–Trotter (2002) and addressed in the unrefereed preprint of Haqi (2026)): every nonempty lower set I ⊆ P contains x ∈ I with h_P(x) ≥ |I| - |max(I)| + 1. (1 declaration; Haqi 2026; Brightwell & Trotter 2002)
- *theorem, exact match* — Maximal-element, global-extremal, order-dual exterior-cut, and two-sided cut-boundary corollaries of Kahn's order-ideal average-height conjecture, plus unique-minimum base case and nonemptiness sharpness. (11 declarations; Haqi 2026)

**Sources**: [Trotter 2001](https://doi.org/10.56021/9780801844256), *Combinatorics and Partially Ordered Sets*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Haqi 2026](https://doi.org/10.48550/arxiv.2608.12678), *On the Gap of Finite Posets*; [Brightwell & Trotter 2002](https://doi.org/10.1016/s0012-365x(02)00432-6), *A combinatorial approach to correlation inequalities*


### Exact Selection Comparison Lower Bounds of Dörrer et al. (SEA 2025)

`PaperLib.Order.Extension.ExactSelectionBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/ExactSelectionBounds.lean) · 9 public theorems · 0 definitions · 147 lines

Flags: **3 megatheorems** (stated, not proved) · 5 results depend on megatheorems

This pillar module declares the three atomic peer-reviewed published lower-bound megatheorems on worst-case selection complexity $V_i(P)$ established by J. Dörrer, K. Gendle, J. Betz, J. von Smercek, A. Steding, and F. Stober (*23rd International Symposium on Experimental Algorithms (SEA 2025)*, LIPIcs vol. 338, pp. 16:1--16:15, 2025, DOI `10.4230/LIPIcs.SEA.2025.16`, Table 3), together with their `@[megatheorem_corollary]` consequences for $V_i(n)$ and unmarked base-case and hypothesis-sharpness theorems proved under standard Lean axioms:

1. **Canonical `megatheorem` lower bounds on 15- and 16-element antichain posets**:
- `PaperLib.Order.doerrer_et_al_posetSelectionComplexity_sixteen_seven`: $28 \le V_7(P)$ for $|P| = 16$.
- `PaperLib.Order.doerrer_et_al_posetSelectionComplexity_fifteen_eight`: $27 \le V_8(P)$ for $|P| = 15$.
- `PaperLib.Order.doerrer_et_al_posetSelectionComplexity_sixteen_five`: $26 \le V_5(P)$ for $|P| = 16$.
2. **`@[megatheorem_corollary]` unstructured selection bounds and dual ranks**:
- `PaperLib.Order.selectionComplexity_sixteen_seven_ge` ($28 \le V_7(16)$) and `PaperLib.Order.selectionComplexity_sixteen_ten_ge` ($28 \le V_{10}(16)$).
- `PaperLib.Order.selectionComplexity_fifteen_eight_ge` ($27 \le V_8(15)$).
- `PaperLib.Order.selectionComplexity_sixteen_five_ge` ($26 \le V_5(16)$) and `PaperLib.Order.selectionComplexity_sixteen_twelve_ge` ($26 \le V_{12}(16)$).
3. **Unmarked base cases and hypothesis-sharpness counterexamples under standard Lean axioms**:
- `PaperLib.Order.selectionComplexity_sixteen_one` ($V_1(16) = 15$) and `PaperLib.Order.selectionComplexity_fifteen_one` ($V_1(15) = 14$).
- `PaperLib.Order.posetSelectionComplexity_fin_sixteen_seven`: dropping `IsAntichain` on the 16-element chain `Fin 16` collapses $V_7(\mathrm{Fin}\,16) = 0 < 28$.
- `PaperLib.Order.selectionComplexity_seven_seven`: dropping `Fintype.card α = 16` to $n = 7$ on an antichain yields $V_7(7) = 6 < 28$.

**Megatheorems (literature results taken as axioms)**

- `doerrer_et_al_posetSelectionComplexity_sixteen_seven` — Dörrer et al. (SEA 2025) lower bound for $V_7(16)$ [Dörrer, Gendle, Betz et al. 2025; Knuth 1998; Fussenegger & Gabow 1976]
- `doerrer_et_al_posetSelectionComplexity_fifteen_eight` — Dörrer et al. (SEA 2025) lower bound for $V_8(15)$ [Dörrer, Gendle, Betz et al. 2025; Knuth 1998; Dor, Håstad, Ulfberg & Zwick 2001; Fussenegger & Gabow 1976]
- `doerrer_et_al_posetSelectionComplexity_sixteen_five` — Dörrer et al. (SEA 2025) lower bound for $V_5(16)$ [Dörrer, Gendle, Betz et al. 2025; Knuth 1998; Fussenegger & Gabow 1976]

**Main declarations**

- `PaperLib.Order.doerrer_et_al_posetSelectionComplexity_sixteen_seven` (`megatheorem`)
- `PaperLib.Order.doerrer_et_al_posetSelectionComplexity_fifteen_eight` (`megatheorem`)
- `PaperLib.Order.doerrer_et_al_posetSelectionComplexity_sixteen_five` (`megatheorem`)
- `PaperLib.Order.selectionComplexity_sixteen_seven_ge`, `PaperLib.Order.selectionComplexity_sixteen_ten_ge`, `PaperLib.Order.selectionComplexity_fifteen_eight_ge`, `PaperLib.Order.selectionComplexity_sixteen_five_ge`, `PaperLib.Order.selectionComplexity_sixteen_twelve_ge` (`@[megatheorem_corollary]`)
- `PaperLib.Order.selectionComplexity_sixteen_one`, `PaperLib.Order.selectionComplexity_fifteen_one`, `PaperLib.Order.posetSelectionComplexity_fin_sixteen_seven`, `PaperLib.Order.selectionComplexity_seven_seven` (proved under standard Lean axioms)

**Literature-linked results**

- *theorem, narrower than source* — Exact lower bound 28 ≤ V_7(P) for selecting the 7th smallest element of a 16-element antichain poset, in Knuth's minimum-comparison selection complexity framework; proved by Dörrer et al. (SEA 2025, LIPIcs vol. 338, DOI 10.4230/LIPIcs.SEA.2025.16, Table 3). (1 declaration; Dörrer, Gendle, Betz et al. 2025; Knuth 1998; Fussenegger & Gabow 1976)
- *theorem, narrower than source* — Exact lower bound 27 ≤ V_8(P) for selecting the median (8th smallest element) of a 15-element antichain poset, specializing the median-selection lower-bound problem; proved by Dörrer et al. (SEA 2025, LIPIcs vol. 338, DOI 10.4230/LIPIcs.SEA.2025.16, Table 3). (1 declaration; Dörrer, Gendle, Betz et al. 2025; Knuth 1998; Dor, Håstad, Ulfberg & Zwick 2001; Fussenegger & Gabow 1976)
- *theorem, narrower than source* — Exact lower bound 26 ≤ V_5(P) for selecting the 5th smallest element of a 16-element antichain poset, in Knuth's minimum-comparison selection complexity framework; proved by Dörrer et al. (SEA 2025, LIPIcs vol. 338, DOI 10.4230/LIPIcs.SEA.2025.16, Table 3). (1 declaration; Dörrer, Gendle, Betz et al. 2025; Knuth 1998; Fussenegger & Gabow 1976)
- *theorem, narrower than source* — Unstructured selection lower bound 28 ≤ V_7(16), corollary of the Dörrer et al. (SEA 2025, Table 3) antichain lower bound. (1 declaration; Dörrer, Gendle, Betz et al. 2025; Knuth 1998; Fussenegger & Gabow 1976)
- *theorem, narrower than source* — Unstructured median-selection lower bound 27 ≤ V_8(15), corollary of the Dörrer et al. (SEA 2025, Table 3) antichain lower bound. (1 declaration; Dörrer, Gendle, Betz et al. 2025; Knuth 1998; Dor, Håstad, Ulfberg & Zwick 2001)
- *theorem, narrower than source* — Unstructured selection lower bound 26 ≤ V_5(16), corollary of the Dörrer et al. (SEA 2025, Table 3) antichain lower bound. (1 declaration; Dörrer, Gendle, Betz et al. 2025; Knuth 1998; Fussenegger & Gabow 1976)
- *theorem, narrower than source* — Exact minimum-selection complexity V_1(16) = 15 (instance of V_1(n) = n - 1). (1 declaration; Knuth 1998; Hadian & Sobel 1970)

**Sources**: [Dörrer, Gendle, Betz et al. 2025](https://doi.org/10.4230/lipics.sea.2025.16), *Exact Lower Bounds for the Number of Comparisons in Selection*; Knuth 1998, *The Art of Computer Programming, Volume 3: Sorting and Searching*; [Fussenegger & Gabow 1976](https://doi.org/10.1109/sfcs.1976.34), *Using computer trees to derive lower bounds for selection problems*; [Dor, Håstad, Ulfberg & Zwick 2001](https://doi.org/10.1137/s0895480196309481), *On Lower Bounds for Selecting the Median*; [Hadian & Sobel 1970](https://zbmath.org/0216.01502), *Selecting the t-th largest using binary errorless comparisons*


### Forest Posets, Dual Forest Posets, and Rooted-Tree Decompositions

`PaperLib.Order.Extension.ForestPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/ForestPoset.lean) · 67 public theorems · 6 definitions · 697 lines

This module develops the order-theoretic structure, closure properties, and canonical rooted-cone decompositions of forest posets and dual forest posets:

1. **Forest posets and dual forest posets**: `Order.IsForestPoset` (any two elements below a common element are comparable) and `Order.IsDualForestPoset` (any two elements above a common element are comparable), opposite-order duality (`Order.isForestPoset_orderDual_iff`, `Order.isDualForestPoset_orderDual_iff`), principal-chain characterizations on preorders (`Order.isForestPoset_iff_forall_isChain_Iic`, `Order.isDualForestPoset_iff_forall_isChain_Ici`), and finite unique-cover characterizations (`Order.isForestPoset_iff_covBy_unique`, `Order.isDualForestPoset_iff_covBy_unique`).
2. **Invariance and closure properties**: triviality on `Subsingleton` (`Order.IsForestPoset.of_subsingleton`, `Order.IsDualForestPoset.of_subsingleton`) and `LinearOrder` (`Order.IsForestPoset.of_linearOrder`, `Order.IsDualForestPoset.of_linearOrder`), pullback along order embeddings and invariance under order isomorphisms (`OrderEmbedding.isForestPoset`, `OrderEmbedding.isDualForestPoset`, `OrderIso.isForestPoset_iff`, `OrderIso.isDualForestPoset_iff`), inheritance by subtypes (`Order.IsForestPoset.subtype`, `Order.IsDualForestPoset.subtype`), equivalences for binary and indexed disjoint unions (`Order.isForestPoset_sum_iff`, `Order.isDualForestPoset_sum_iff`, `Order.isForestPoset_sigma_iff`, `Order.isDualForestPoset_sigma_iff`), and closure under ordinal sums with linear orders (`Order.IsForestPoset.lexSum_of_linearOrder`, `Order.IsDualForestPoset.lexSum_of_linearOrder`).
3. **Canonical rooted-tree component decompositions**: on finite partial orders, unique minimal and maximal roots (`Order.IsForestPoset.existsUnique_isMin_le`, `Order.IsForestPoset.minRoot`, `Order.IsDualForestPoset.existsUnique_isMax_ge`, `Order.IsDualForestPoset.maxRoot`) and canonical order isomorphisms decomposing a finite forest poset into the principal upper cones of its minimal elements (`Order.IsForestPoset.orderIsoSigmaIsMin`) and a finite dual forest poset into the principal lower cones of its maximal elements (`Order.IsDualForestPoset.orderIsoSigmaIsMax`), together with explicit `[Nontrivial]` separation witnesses.

**Main declarations**

- `Order.IsForestPoset`, `Order.IsDualForestPoset`: downward-branching and upward-branching comparability predicates on a type equipped with `≤`.
- `Order.isForestPoset_iff_forall_isChain_Iic`, `Order.isDualForestPoset_iff_forall_isChain_Ici`: equivalences on preorders with every principal lower (resp. upper) interval being a chain.
- `Order.isForestPoset_iff_covBy_unique`, `Order.isDualForestPoset_iff_covBy_unique`: equivalences on finite partial orders with every element covering (resp. being covered by) at most one element.
- `Order.IsForestPoset.minRoot`, `Order.IsForestPoset.orderIsoSigmaIsMin`: minimal-root map and canonical rooted-cone decomposition $P \simeq_o \bigsqcup_{r \in \min(P)} P_{\ge r}$.
- `Order.IsDualForestPoset.maxRoot`, `Order.IsDualForestPoset.orderIsoSigmaIsMax`: maximal-root map and canonical rooted-cone decomposition $P \simeq_o \bigsqcup_{u \in \max(P)} P_{\le u}$.

**Literature-linked results**

- *theorem, exact match* — Characterization of forest posets as preorders in which every principal order ideal Set.Iic x is a chain. (1 declaration; Stanley 2012; Björner & Wachs 1989)
- *theorem, close match* — Canonical decomposition of a finite forest poset as the disjoint union (sigma type) of rooted trees indexed by its minimal elements. (1 declaration; Stanley 2012; Björner & Wachs 1989)
- *theorem, close match* — Canonical decomposition of a finite dual forest poset as the disjoint union of co-rooted trees indexed by its maximal elements. (1 declaration; Stanley 2012; Björner & Wachs 1989)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Björner & Wachs 1989](https://doi.org/10.1016/0097-3165(89)90028-9), *q-Hook length formulas for forests*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Rooted-Tree Recurrences, Knuth–Björner–Wachs Hook-Length Formula, and Star-Forest Hook Sums

`PaperLib.Order.Extension.HookLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/HookLength.lean) · 52 public theorems · 7 definitions · 1,244 lines

This module builds on linear extensions, shuffle formulas, forest posets, and poset hook sizes to establish the Knuth–Björner–Wachs hook-length formula and the inverse tail-leaf product sum on disjoint $k$-star forest posets:

1. **Rooted-tree multinomial recurrences**: deleting a least or greatest element $r$ (resp. $t$) whose complement decomposes as an indexed disjoint union $\Sigma_{i : \iota} S_i$ expresses $e(T)$ via multinomial, factorial-cleared, exact $\mathbb{N}$-division, and $\mathbb{Q}$-division formulas (`Order.linearExtensionCount_eq_multinomial_of_forall_le`, `Order.prod_factorial_mul_linearExtensionCount_of_forall_le`, `Order.linearExtensionCount_eq_factorial_div_of_forall_le`, `Order.cast_linearExtensionCount_of_forall_le`, and duals `_of_forall_ge`).
2. **Knuth–Björner–Wachs hook-length formula**: on any finite forest poset $P$, $(\prod_{u \in P} h^+_P(u)) \cdot e(P) = |P|!$ (`Order.IsForestPoset.prod_posetHookLength_mul_linearExtensionCount`), with divisibility and exact $\mathbb{N}$- and $\mathbb{Q}$-quotient forms, together with the dual formula on finite dual forest posets using lower hook sizes (`Order.IsDualForestPoset.prod_posetLowerHookLength_mul_linearExtensionCount`).
3. **First-element fiber bijection**: restricting a linear extension starting at a minimal element $r$ to indices $1, \dots, |P| - 1$ (`Order.linearExtensionFirstFiberEquiv`) together with coordinate simplification lemmas.
4. **Disjoint $k$-star forest posets and inverse tail-leaf hook sums**: the inductive $k$-star forest poset (`Order.StarForestPoset`), its partial order, cardinality, forest property, minimal-element classification, free-leaf and root deletion order isomorphisms (`Order.starForestPosetSubtypeNeFreeLeafOrderIso`, `Order.starForestPosetSubtypeNeRootOrderIso`), tail-leaf hook count (`Order.starForestPosetLeafTailCount`), and the identity $\sum_{\tau} \prod_p c_\tau(p)^{-1} = k^{-|R|}$ (`Order.sum_inv_starForestPosetLeafTailCount`), accompanied by nontrivial witnesses.

**Main declarations**

- `Order.linearExtensionCount_eq_multinomial_of_forall_le`, `Order.prod_factorial_mul_linearExtensionCount_of_forall_le`, `Order.linearExtensionCount_eq_factorial_div_of_forall_le`, `Order.cast_linearExtensionCount_of_forall_le`: minimum-rooted tree recurrences (plus `_of_forall_ge` duals).
- `Order.IsForestPoset.prod_posetHookLength_mul_linearExtensionCount`, `Order.IsForestPoset.prod_posetHookLength_dvd_factorial`, `Order.IsForestPoset.linearExtensionCount_eq_div`, `Order.IsForestPoset.cast_linearExtensionCount_eq`: Knuth–Björner–Wachs hook-length formula on finite forest posets.
- `Order.IsDualForestPoset.prod_posetLowerHookLength_mul_linearExtensionCount`, `Order.IsDualForestPoset.prod_posetLowerHookLength_dvd_factorial`, `Order.IsDualForestPoset.linearExtensionCount_eq_div`, `Order.IsDualForestPoset.cast_linearExtensionCount_eq`: dual hook-length formula on finite dual forest posets.
- `Order.linearExtensionFirstFiberEquiv`: bijection on linear extensions starting at a fixed minimal element.
- `Order.StarForestPoset`, `Order.StarForestPoset.isRoot`, `Order.starForestPosetSubtypeNeFreeLeafOrderIso`, `Order.starForestPosetSubtypeNeRootOrderIso`, `Order.starForestPosetLeafTailCount`, `Order.sum_inv_starForestPosetLeafTailCount`: $k$-star forest poset and inverse tail-leaf product sum identity.

**Literature-linked results**

- *theorem, close match* — Multinomial recurrence expressing e(T) for a finite rooted tree poset T with least element r whose complement decomposes into disjoint subtrees. (1 declaration; Knuth 1998; Stanley 2012)
- *theorem, exact match* — Knuth–Björner–Wachs hook-length formula for finite forest posets: (∏_{u ∈ P} h⁺_P(u)) · e(P) = |P|!. (1 declaration; Knuth 1998; Björner & Wachs 1989; Stanley 2012)
- *theorem, exact match* — Rational form of the Knuth–Björner–Wachs hook-length formula e(P) = |P|! / ∏_{u ∈ P} h⁺_P(u) for finite forest posets. (1 declaration; Knuth 1998; Björner & Wachs 1989; Stanley 2012)
- *theorem, exact match* — Dual Knuth–Björner–Wachs hook-length formula for finite dual forest posets using lower hook lengths: (∏_{u ∈ P} h⁻_P(u)) · e(P) = |P|!. (1 declaration; Knuth 1998; Björner & Wachs 1989; Stanley 2012)
- *theorem, related* — Inverse tail-leaf product sum identity over linear extensions of a disjoint k-star forest poset. (1 declaration; Björner & Wachs 1989; Stanley 2012)

**Sources**: [Björner & Wachs 1989](https://doi.org/10.1016/0097-3165(89)90028-9), *q-Hook length formulas for forests*; Knuth 1998, *The Art of Computer Programming, Volume 3: Sorting and Searching*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Lexicographic Refinement of Binary Relations

`PaperLib.Order.Extension.LexicographicRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/LexicographicRefinement.lean) · 54 public theorems · 5 definitions · 571 lines

This module develops strict parts of binary relations and binary or list-iterated lexicographic relation refinements built over Mathlib's symmetric equivalence part `AntisymmRel`, proving that refinement forms an idempotent monoid on binary relations and preserves reflexivity, transitivity, totality, and joint antisymmetry, together with unbundled order-class instances and separation witnesses on `ℕ × ℕ`.

**Main declarations**

- `Order.StrictPart`: the asymmetric strict part $r(x, y) \wedge \neg r(y, x)$ of a binary relation $r$, equipped with `Std.Irrefl`, `Std.Asymm`, `IsTrans`, `IsStrictOrder`, and `IsStrictWeakOrder` instances.
- `Order.RefinedRel`: binary lexicographic refinement of a relation $r_1$ by a secondary relation $r_2$, forming an idempotent monoid on binary relations with identity `fun _ _ ↦ True`.
- `Order.RefinedRelList`: iterated lexicographic refinement of a finite list of binary relations, compatible with list concatenation and preserving reflexivity, transitivity, totality, and joint antisymmetry.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Bridges & Mehta 1995, *Representations of Preference Orderings*


### Linear Extensions of Finite Posets and Extremal Decompositions

`PaperLib.Order.Extension.LinearExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/LinearExtension.lean) · 53 public theorems · 6 definitions · 777 lines

This module develops the order-theoretic and enumerative foundations of linear extensions of finite preorders and partially ordered sets:

1. Unbundled linear extensions (`Equiv.IsLinearExtension`), characterizations via monotone and strictly monotone inverse bijections (`Equiv.isLinearExtension_iff_monotone_symm`, `Equiv.isLinearExtension_iff_lt`, `Equiv.isLinearExtension_iff_strictMono_symm`), decidability (`Equiv.instDecidableIsLinearExtension`), and nontrivial positive and negative witnesses (`Equiv.isLinearExtension_refl_fin_two`, `Equiv.not_isLinearExtension_swap_fin_two`, `Equiv.exists_not_isLinearExtension_of_nontrivial`).
2. The linear extension count $e(P)$ (`Order.linearExtensionCount`), trivial and chain cases (`Order.linearExtensionCount_of_subsingleton`, `Order.linearExtensionCount_of_isEmpty`, `Equiv.isLinearExtension_iff_eq_orderIsoFinOfCardEq`, `Order.linearExtensionCount_of_linearOrder`), functorial invariance under order isomorphisms (`OrderIso.linearExtensionEquiv`, `OrderIso.linearExtensionCount_eq`), order-dual symmetry (`Order.linearExtensionOrderDualEquiv`, `Order.linearExtensionCount_orderDual`), the factorial upper bound (`Order.linearExtensionCount_le_factorial`), and the discrete-order characterization of equality (`Order.linearExtensionCount_eq_factorial_iff`).
3. Boundary evaluations at $0$ and $n - 1$ (`Equiv.IsLinearExtension.isMin_apply_zero`, `Equiv.IsLinearExtension.isMax_apply_last`, `Equiv.IsLinearExtension.apply_zero_eq_of_forall_le`, `Equiv.IsLinearExtension.apply_last_eq_of_forall_ge`), the last-step fiber bijection (`Order.linearExtensionLastFiberEquiv`), recursive decompositions over maximal and minimal elements (`Order.linearExtensionCount_eq_sum_isMax`, `Order.linearExtensionCount_eq_sum_maximal`, `Order.linearExtensionCount_eq_sum_isMin`, `Order.linearExtensionCount_eq_sum_minimal`), and positivity / finite Szpilrajn existence (`Order.linearExtensionCount_pos`, `Equiv.exists_isLinearExtension`, `Equiv.exists_isLinearExtension_natCard`).

**Main declarations**

- `Equiv.IsLinearExtension`, `Order.linearExtensionCount`: linear extension predicate for bijections $e : \alpha \simeq P$ and linear extension count $e(P)$ of a finite preorder $P$.
- `OrderIso.linearExtensionEquiv`, `OrderIso.linearExtensionCount_eq`, `Order.linearExtensionOrderDualEquiv`, `Order.linearExtensionCount_orderDual`: functorial order-isomorphism transport and order-dual symmetry.
- `Order.linearExtensionCount_le_factorial`, `Order.linearExtensionCount_eq_factorial_iff`: factorial upper bound $e(P) \le |P|!$ and discrete-order characterization of equality.
- `Order.linearExtensionLastFiberEquiv`, `Order.linearExtensionCount_eq_sum_isMax`, `Order.linearExtensionCount_eq_sum_maximal`, `Order.linearExtensionCount_eq_sum_isMin`, `Order.linearExtensionCount_eq_sum_minimal`: fiber bijection and recursive decompositions over maximal and minimal elements.
- `Order.linearExtensionCount_pos`, `Equiv.exists_isLinearExtension`, `Equiv.exists_isLinearExtension_natCard`: positivity $e(P) \ge 1$ and existence of linear extensions for finite posets.

**Literature-linked results**

- *theorem, exact match* — Minimal-element recurrence e(P) = ∑_{x minimal in P} e(P \ {x}) for finite posets. (1 declaration; Stanley 2012; Brightwell & Winkler 1991)
- *theorem, narrower than source* — Existence of a linear extension (topological sort) for every finite partial order (finite case of Szpilrajn's extension theorem). (1 declaration; Szpilrajn 1930; Stanley 2012; Davey & Priestley 2002)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Trotter 2001](https://doi.org/10.56021/9780801844256), *Combinatorics and Partially Ordered Sets*; [Brightwell & Winkler 1991](https://doi.org/10.1007/bf00383444), *Counting linear extensions*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Szpilrajn 1930](https://doi.org/10.4064/fm-16-1-386-389), *Sur l'extension de l'ordre partiel*


### Ordinal Sums, Unique-Extremum Removal, and Multinomial Shuffle Formulas for Linear Extensions

`PaperLib.Order.Extension.LinearExtensionShuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/LinearExtensionShuffle.lean) · 47 public theorems · 9 definitions · 681 lines

This module develops the enumerative behavior of `Order.linearExtensionCount` under ordinal (lexicographic) sums, removal of least or greatest elements, and binary or indexed disjoint unions of finite posets:

1. **Ordinal sums and unique-extremum removal**: subtype order isomorphism for punctured lexicographic sums (`OrderIso.lexSumSubtypeNeInrOrderIso`), multiplicativity of linear extension counts under ordinal sums (`Order.linearExtensionCount_lexSum`), canonical lexicographic-sum decompositions at a minimum or maximum element (`OrderIso.orderIsoUnitLexSumSubtypeNe`, `OrderIso.orderIsoLexSumUnitSubtypeNe`), and invariance of $e(P)$ under deleting a least or greatest element (`Order.linearExtensionCount_subtype_ne_of_forall_le`, `Order.linearExtensionCount_subtype_ne_bot`, `Order.linearExtensionCount_subtype_ne_of_forall_ge`, `Order.linearExtensionCount_subtype_ne_top`).
2. **Binary and multinomial shuffle formulas for disjoint unions**: subtype and empty-summand order isomorphisms on `P₁ ⊕ P₂` (`OrderIso.sumEmptyLeftOrderIso`, `OrderIso.sumEmptyRightOrderIso`, `OrderIso.sumSubtypeNeInlOrderIso`, `OrderIso.sumSubtypeNeInrOrderIso`), the binomial shuffle formula (`Order.linearExtensionCount_sum`), `Finset`-indexed sigma-poset decomposition (`OrderIso.sigmaConsOrderIso`), and the multinomial shuffle formula across `Finset`-indexed (`Order.linearExtensionCount_sigma_finset`) and `Fintype`-indexed families in multinomial, factorial-cleared, divisibility, exact `ℕ`-division, and `ℚ`-division forms (`Order.linearExtensionCount_sigma_eq_multinomial_mul_prod`, `Order.prod_factorial_mul_linearExtensionCount_sigma`, `Order.prod_factorial_dvd_factorial_sum_mul_prod`, `Order.linearExtensionCount_sigma_eq_factorial_div_mul_prod`, `Order.cast_linearExtensionCount_sigma`).

**Main declarations**

- `Order.linearExtensionCount_lexSum`: product formula $e(P \oplus_{\mathrm{lex}} Q) = e(P) \cdot e(Q)$ for finite posets.
- `Order.linearExtensionCount_subtype_ne_of_forall_le`, `Order.linearExtensionCount_subtype_ne_bot`, `Order.linearExtensionCount_subtype_ne_of_forall_ge`, `Order.linearExtensionCount_subtype_ne_top`: invariance of $e(P)$ upon removing a least or greatest element.
- `Order.linearExtensionCount_sum`: binary disjoint-union shuffle formula $e(P_1 \oplus P_2) = \binom{|P_1| + |P_2|}{|P_1|} e(P_1) e(P_2)$.
- `Order.linearExtensionCount_sigma_finset`, `Order.linearExtensionCount_sigma_eq_multinomial_mul_prod`, `Order.prod_factorial_mul_linearExtensionCount_sigma`, `Order.prod_factorial_dvd_factorial_sum_mul_prod`, `Order.linearExtensionCount_sigma_eq_factorial_div_mul_prod`, `Order.cast_linearExtensionCount_sigma`: indexed disjoint-union multinomial shuffle formulas.

**Literature-linked results**

- *theorem, exact match* — Multiplicativity of the linear extension count under ordinal (lexicographic) sums: e(P₁ ⊕_lex P₂) = e(P₁) · e(P₂). (1 declaration; Stanley 2012; Trotter 2001)
- *theorem, exact match* — Binary disjoint-union shuffle formula: e(P₁ + P₂) = C(|P₁| + |P₂|, |P₁|) · e(P₁) · e(P₂). (1 declaration; Stanley 2012; Brightwell & Winkler 1991)
- *theorem, exact match* — Indexed disjoint-union multinomial shuffle formula for e(∑_i P_i). (1 declaration; Stanley 2012; Brightwell & Winkler 1991)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Brightwell & Winkler 1991](https://doi.org/10.1007/bf00383444), *Counting linear extensions*; [Trotter 2001](https://doi.org/10.56021/9780801844256), *Combinatorics and Partially Ordered Sets*


### Adjacent-Swap Transitivity of Linear Extensions and Finite-Poset Extrema

`PaperLib.Order.Extension.LinearExtensionTransitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/LinearExtensionTransitivity.lean) · 19 public theorems · 3 definitions · 376 lines

This module develops adjacent-transposition connectivity on the space of linear extensions of a finite poset and minimal/maximal element existence for nonempty finite preorders:

1. **Adjacent incomparable swaps** (`Equiv.IsLinearExtension.swap_adjacent`, `Equiv.IsLinearExtension.swap_adjacent_iff`): transposing two adjacent entries `i` and `i + 1` of a linear extension `e : Fin n ≃ P` yields a linear extension if and only if `e i` and `e ⟨i.1 + 1, hi⟩` are incomparable in `P`.
2. **Connectivity of linear extensions** (`Order.LinExtAdjacentStep`, `Order.LinExtTransEquiv`, `Order.linExtAdjacent_reflTransGen`, `Order.linExtAdjacent_transitive`): any two linear extensions of a finite poset `P` are connected by finitely many adjacent incomparable swaps, proved by decreasing the inversion count between the two linear extensions.
3. **Minimal and maximal elements of nonempty finite preorders** (`Order.exists_isMin_of_finite`, `Order.exists_isMax_of_finite`, `Order.exists_isMin_and_isMax`, `Order.exists_isMin_le_and_le_isMax`), together with diamond-poset connectivity and linear-order sharpness results.

**Main definitions**

- `Order.LinExtAdjacentStep`: single adjacent incomparable-swap step between linear extensions on `Fin n ≃ P`.
- `Order.LinExtTransEquiv`: equivalence relation generated by `Order.LinExtAdjacentStep`.

**Main results**

- `Equiv.IsLinearExtension.swap_adjacent`, `Equiv.IsLinearExtension.swap_adjacent_iff`: adjacent incomparable swap preserves linear extensions and characterizes valid adjacent swaps.
- `Order.linExtAdjacentStep_symm`, `Order.LinExtAdjacentStep.ne`, `Order.linExtTransEquiv_equivalence`, `Order.linExtTransEquiv_iff_reflTransGen`: symmetry, irreflexivity, and equivalence/reflexive-transitive closure properties of adjacent swaps.
- `Order.linExtAdjacent_reflTransGen`, `Order.linExtAdjacent_transitive`: any two linear extensions of a finite poset are connected by finitely many adjacent incomparable swaps.
- `Order.exists_isMin_le_and_le_isMax`, `Order.exists_isMin_of_finite`, `Order.exists_isMax_of_finite`, `Order.exists_isMin_and_isMax`: existence of minimal and maximal elements in nonempty finite preorders.
- `Order.exists_linExtAdjacentStep_ne_fin_two_prod`, `Order.not_isLinearExtension_swap_adjacent_of_le`, `Order.not_linExtAdjacentStep_of_linearOrder`, `Order.linExtTransEquiv_iff_eq_of_linearOrder`, `Order.not_isLinearExtension_swap_zero_fin_two_prod`: diamond-poset connectivity and sharpness results.

**Literature-linked results**

- *theorem, exact match* — Transposing two adjacent incomparable elements in a linear extension of a finite poset yields another linear extension. (1 declaration; Karzanov & Khachiyan 1991; Stanley 2012)
- *theorem, exact match* — Connectivity of the linear-extension adjacent-transposition graph: any two linear extensions of a finite poset are connected by a finite sequence of adjacent incomparable swaps. (1 declaration; Karzanov & Khachiyan 1991; Stanley 2012)

**Sources**: [Karzanov & Khachiyan 1991](https://doi.org/10.1007/bf00385809), *On the conductance of order Markov chains*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Brightwell & Winkler 1991](https://doi.org/10.1007/bf00383444), *Counting linear extensions*


### Szpilrajn's Separation and Order-Intersection Principle

`PaperLib.Order.Extension.OrderIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/OrderIntersection.lean) · 30 public theorems · 5 definitions · 410 lines

This module develops Szpilrajn's one-step extension lemma, separation theorem, and order-intersection theorem for partially ordered sets:

1. **One-step partial order extension**: given a partial order $r$ on $\alpha$ and elements $x, y \in \alpha$ with $\neg r(x, y)$, the relation `fun a b ↦ r a b ∨ (r a y ∧ r x b)` satisfies `IsPartialOrder α`, extends $r$, and relates $y$ to $x$.
2. **Unbundled and `LinearOrder` separation & intersection**: using `extend_partialOrder`, we prove that every non-related pair $x \not\le y$ is reversed in some linear extension (`Order.exists_isLinearOrder_extension_and_not_le`, `Order.exists_linearOrder_extension_and_not_le`), and that any partial order is the intersection of all its linear extensions (`Order.le_iff_forall_isLinearOrder_extension`, `Order.sInf_isLinearOrder_extension_eq`, `Order.le_iff_forall_linearOrder_extension`).
3. **Bundled `PartOrd` / `LinOrd` separation and order reflection**: categorical formulations via bijective morphisms into `PartOrd.of L` for `L : LinOrd.{u}` (`PartOrd.exists_linOrd_hom_bijective_and_not_le`, `PartOrd.le_iff_forall_linOrd_hom_bijective`, `PartOrd.le_iff_forall_linOrd_hom`), order reflection from factorization through linear extensions (`PartOrd.reflects_le_of_forall_factor`, `OrderHom.reflects_le_of_forall_factor`), and linearity from a single order-reflecting map into a linear order (`Order.isTotal_of_reflectsLe`, `Order.linearOrderOfReflectsLe`, `PartOrd.linearOrderOfReflectsLe`).
4. **Explicit examples and counterexample**: lexicographic `LinearOrder (Bool × Bool)` extensions ordering `(true, false)` and `(false, true)` oppositely whose intersection recovers the product partial order and leaves `(true, false)` and `(false, true)` incomparable, together with a counterexample on `Bool` showing that omitting `¬ r x y` breaks antisymmetry when adding `true ≤ false`.

**Main definitions**

- `Order.linearOrderOfReflectsLe`, `PartOrd.linearOrderOfReflectsLe`: linear orders induced by an order-reflecting monotone map into a linear order.
- `Order.boolProdLexFst`, `Order.boolProdLexSnd`: lexicographic linear orders on `Bool × Bool` prioritizing the first and second coordinate, respectively.

**Main results**

- `Order.isPartialOrder_or_and_of_not_rel`, `Order.le_or_and`, `Order.or_and_self`: one-step partial order extension adjoining $y \le x$ when $\neg r(x, y)$.
- `Order.exists_isLinearOrder_extension_and_not_le`, `Order.le_iff_forall_isLinearOrder_extension`, `Order.sInf_isLinearOrder_extension_eq`: unbundled Szpilrajn separation and order-intersection theorem.
- `Order.exists_linearOrder_extension_and_not_le`, `Order.le_iff_forall_linearOrder_extension`: bundled `LinearOrder α` separation and order-intersection theorem.
- `PartOrd.exists_linOrd_hom_bijective_and_not_le`, `PartOrd.le_iff_forall_linOrd_hom_bijective`, `PartOrd.le_iff_forall_linOrd_hom`, `PartOrd.reflects_le_of_forall_factor`, `OrderHom.reflects_le_of_forall_factor`: categorical `PartOrd`/`LinOrd` intersection and factorization order-reflection theorems.
- `Order.isTotal_of_reflectsLe`, `PartOrd.isTotal_of_reflectsLe`: totality from an order-reflecting monotone map into a linear order.
- `Order.boolProd_incomparable`, `Order.sInf_boolProdLex_eq`, `Order.not_sInf_boolProdLex_rel`, `Order.not_antisymm_bool_add_true_le_false`, `Order.not_isPartialOrder_bool_add_true_le_false`: explicit examples on `Bool × Bool` and a counterexample on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Szpilrajn's one-step partial-order extension lemma: adjoining y ≤ x when ¬(x ≤ y) and taking transitive closure preserves partial-order axioms. (1 declaration; Szpilrajn 1930; Davey & Priestley 2002)
- *theorem, exact match* — Szpilrajn separation theorem: if ¬(x ≤ y) in a partial order, there exists a linear extension in which x ≰ y (equivalently y &lt; x). (1 declaration; Szpilrajn 1930; Dushnik & Miller 1941; Trotter 2001)
- *theorem, exact match* — Order-intersection theorem (Szpilrajn 1930; Dushnik–Miller 1941): a pair satisfies x ≤ y in a partial order iff it does so in every linear extension. (1 declaration; Szpilrajn 1930; Dushnik & Miller 1941; Trotter 2001)
- *theorem, exact match* — Every partial order equals the meet (intersection) of the family of all its linear extensions. (1 declaration; Dushnik & Miller 1941; Trotter 2001)

**Sources**: [Szpilrajn 1930](https://doi.org/10.4064/fm-16-1-386-389), *Sur l'extension de l'ordre partiel*; [Dushnik & Miller 1941](https://doi.org/10.2307/2371374), *Partially ordered sets*; [Trotter 2001](https://doi.org/10.56021/9780801844256), *Combinatorics and Partially Ordered Sets*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Upper and Lower Poset Hook Sizes

`PaperLib.Order.Extension.PosetHook` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/PosetHook.lean) · 50 public theorems · 2 definitions · 551 lines

This module develops upper and lower poset hook sizes (principal filter and principal ideal cardinalities / subtree sizes) on types equipped with `≤`, preorders, and partial orders under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), formalized in 1-to-1 correspondence:

1. **Upper and lower hook sizes**: `Order.posetHookLength` ($h^+_P(u) = |\{v \in P \mid u \le v\}|$) and `Order.posetLowerHookLength` ($h^-_P(u) = |\{v \in P \mid v \le u\}|$), with bridges to `Fintype.card`, `Finset.filter`, `Set.Ici` / `Set.Iic`, `Finset.Ici` / `Finset.Iic`, and principal `UpperSet.Ici` / `LowerSet.Iic`.
2. **Duality, bounds, extremal elements, and double counting**: `OrderDual` symmetry (`Order.posetHookLength_orderDual`, `Order.posetLowerHookLength_orderDual`), positivity and cardinality bounds (`1 ≤ posetHookLength u ≤ Nat.card P`) on finite preorders, unit hook-size characterizations of maximal and minimal elements (`Order.posetHookLength_eq_one_iff_isMax`, `Order.posetLowerHookLength_eq_one_iff_isMin`), global extremum values (`⊥`, `⊤`), and the double-counting sum identity `Order.sum_posetLowerHookLength_eq_sum_posetHookLength`.
3. **Invariance, structural decompositions, and concrete witnesses**: invariance under `OrderIso`, binary and indexed disjoint unions (`⊕`, `Σ`), principal cones, and unique-extremum removal (`Order.posetHookLength_subtype_ne_of_forall_le`, `Order.prod_posetHookLength_eq_natCard_mul_prod_subtype_ne`, and duals), together with concrete `[Nontrivial]` evaluations.

**Main definitions**

- `Order.posetHookLength`, `Order.posetLowerHookLength`: upper hook size `Nat.card {v : P // u ≤ v}` and lower hook size `Nat.card {v : P // v ≤ u}`.

**Main results**

- `Order.posetHookLength_eq_natCard_upperSet_Ici`, `Order.posetLowerHookLength_eq_natCard_lowerSet_Iic`, `Order.posetHookLength_eq_card_Ici`, `Order.posetLowerHookLength_eq_card_Iic`: bridges to principal `UpperSet.Ici`, `LowerSet.Iic`, and locally finite `Finset.Ici` / `Finset.Iic`.
- `Order.posetHookLength_orderDual`, `Order.posetLowerHookLength_orderDual`, `Order.posetHookLength_pos`, `Order.posetLowerHookLength_pos`: order-duality and finite-preorder positivity bounds.
- `Order.posetHookLength_eq_one_iff_isMax`, `Order.posetLowerHookLength_eq_one_iff_isMin`: unit hook-size characterizations of maximal and minimal elements in partial orders.
- `Order.sum_posetLowerHookLength_eq_sum_posetHookLength`: double-counting identity equating total lower and upper hook sums on a finite carrier.
- `OrderIso.posetHookLength_apply`, `Order.posetHookLength_sum_inl`, `Order.posetHookLength_sigma`, `Order.posetHookLength_subtype_ge`, `Order.prod_posetHookLength_eq_natCard_mul_prod_subtype_ne`, `Order.prod_posetLowerHookLength_eq_natCard_mul_prod_subtype_ne`: invariance and product factorizations upon deleting a least or greatest element.
- `Order.posetHookLength_bool_prod_false_true`, `Order.exists_one_lt_posetHookLength_lt_natCard_nontrivial`, `Order.exists_one_lt_posetLowerHookLength_lt_natCard_nontrivial`: concrete `[Nontrivial]` interior-bound separation witnesses on `Bool × Bool`.

**Literature-linked results**

- *theorem, close match* — Double-counting identity ∑_{u ∈ P} h⁻_P(u) = ∑_{u ∈ P} h⁺_P(u) equal to the number of comparable pairs in a finite poset. (1 declaration; Stanley 2012; Björner & Wachs 1989)

**Sources**: [Björner & Wachs 1989](https://doi.org/10.1016/0097-3165(89)90028-9), *q-Hook length formulas for forests*; Knuth 1998, *The Art of Computer Programming, Volume 3: Sorting and Searching*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Topological and Sequential Continuity, Convexity, and Quasiconcavity of Preferences

`PaperLib.Order.Extension.PreferenceContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/PreferenceContinuity.lean) · 54 public theorems · 7 definitions · 598 lines

This module develops topological and sequential continuity of binary preference relations on topological spaces and subspaces, closed-graph and open-strict-contour `List.TFAE` characterizations, convex preference relations and additive monotonicity on real modules and additive monoids, equivalence of preference convexity with `QuasiconcaveOn` utility representations, and concrete separation witnesses on `ℝ` and `Set.Ici (0 : ℝ)`.

**Main declarations**

- `Order.IsContinuousPreferenceRel`, `Order.IsContinuousPreferenceRelOn`: topological continuity of preference relations via closed upper and lower contour sets, with `List.TFAE` equivalence to open strict contour sets, closedness of the weak preference graph, and openness of the strict preference graph (`Order.IsPreferenceRel.tfae_isContinuousPreferenceRel`).
- `Order.IsSeqContinuousPreferenceRel`, `Order.IsSeqContinuousPreferenceRelOn`: sequential continuity of preference relations and equivalence with topological continuity on sequential spaces and subspaces of first-countable spaces.
- `Order.IsConvexPreferenceRel`, `Order.IsConvexPreferenceRelOn`, `Order.IsAddMonotonePreferenceRelOn`: convexity of upper contour sets, strict additive monotonicity, and characterization via `QuasiconcaveOn` (`Order.RepresentsPreferenceOn.isConvexPreferenceRelOn_iff_quasiconcaveOn`).

**Literature-linked results**

- *theorem, exact match* — Equivalence for complete transitive preference relations between closed weak contour sets, open strict contour sets, closed weak preference graph, and open strict preference graph. (1 declaration; Bridges & Mehta 1995; Debreu 1954)
- *theorem, exact match* — Equivalence between convexity of a preference relation on a convex set and quasiconcavity of any utility function representing it. (1 declaration; Bridges & Mehta 1995; Boyd & Vandenberghe 2004)

**Sources**: Bridges & Mehta 1995, *Representations of Preference Orderings*; [Debreu 1954](https://zbmath.org/0058.13803), *Representation of a preference ordering by a numerical function*; [Schmeidler 1971](https://doi.org/10.2307/1913353), *A Condition for the Completeness of Partial Preference Relations*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Preference Relations, Contour Sets, and Ordinal Utility Representations

`PaperLib.Order.Extension.PreferenceContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/PreferenceContour.lean) · 126 public theorems · 11 definitions · 785 lines

This module develops complete and transitive binary preference relations on types and subsets, their weak and strict upper and lower contour sets, preference-lower sets, and real-valued utility representations together with invariance under strictly increasing transformations and ordinal uniqueness on the utility range, built on Mathlib's `AntisymmRel`, `InvImage`, and `Order.StrictPart`.

**Main declarations**

- `Order.IsPreferenceRel`, `Order.IsPreferenceRelOn`: complete and transitive preference relations on a type or subset, bridged to `Std.Total`, `IsTrans`, `Std.Refl`, `IsPreorder`, `IsEquiv`, and `IsStrictWeakOrder`.
- `Order.upperContourSet`, `Order.lowerContourSet`, `Order.strictUpperContourSet`, `Order.strictLowerContourSet`, `Order.upperContourSetOn`, `Order.lowerContourSetOn`, `Order.IsPrefLowerSet`: weak, strict, and subset-restricted contour sets and preference-lower sets with converse duality, complement identities under totality, and relation/basepoint monotonicity.
- `Order.RepresentsPreference`, `Order.RepresentsPreferenceOn`: real-valued utility representations on a type or subset, with `StrictMonoOn` invariance, constant-shift invariance, and ordinal comparison and uniqueness theorems.

**Literature-linked results**

- *theorem, exact match* — Ordinal uniqueness of utility representations: any two real-valued utility functions representing the same preference relation are related by a strictly increasing transformation on the utility range. (1 declaration; Bridges & Mehta 1995; Debreu 1954)

**Sources**: Bridges & Mehta 1995, *Representations of Preference Orderings*; [Debreu 1954](https://zbmath.org/0058.13803), *Representation of a preference ordering by a numerical function*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Linear Extensions, Bender–Knuth Involutions, Promotion, and Evacuation

`PaperLib.Order.Extension.Promotion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/Promotion/Basic.lean) · 100 public theorems · 17 definitions · 1,359 lines

Flags: 4 formalization caveats

This module develops bundled linear extensions of finite partially ordered sets, Stanley's Bender–Knuth involutions, jeu-de-taquin (sliding-chain) and algebraic promotion, and prefix and interval evacuation:

1. **Bundled linear extensions (`PaperLib.Order.LinearExtension`)**: order-reflecting enumerations `Fin (Nat.card P) ≃ P`, $0$-indexed ranks (`PaperLib.Order.LinearExtension.rank`), $1$-indexed bijective labelings (`PaperLib.Order.LinearExtension.label`), equivalence with strictly order-preserving bijections onto `{1, ..., Nat.card P}` (`PaperLib.Order.LinearExtension.labelingEquiv`), cardinality bridge to `Order.linearExtensionCount`, and functorial transport (`PaperLib.Order.OrderIso.linearExtensionCongr`).
2. **Bender–Knuth involutions (`PaperLib.Order.LinearExtension.benderKnuth`)**: adjacent-rank swaps at incomparable pairs in `Equiv.Perm (LinearExtension P)`, involutive laws (`PaperLib.Order.LinearExtension.benderKnuth_mul_self`), distant commutation (`PaperLib.Order.LinearExtension.benderKnuth_comm_of_lt`, `PaperLib.Order.LinearExtension.benderKnuth_comm_of_dist`), and `OrderIso` equivariance.
3. **Algebraic and sliding-chain promotion (`PaperLib.Order.LinearExtension.promotion`, `PaperLib.Order.LinearExtension.promotionChain`, `PaperLib.Order.LinearExtension.jdtPromotion`)**: greedy saturated minimum-label promotion chains, sliding-chain labelings, and Stanley's Promotion Theorem (`PaperLib.Order.LinearExtension.jdtPromotion_eq_promotion`).
4. **Prefix and interval evacuation (`PaperLib.Order.LinearExtension.evacuation`, `PaperLib.Order.LinearExtension.intervalEvacuation`)**: dual sweep factorization (`PaperLib.Order.LinearExtension.evacuation_succ_eq_inv_promotion_mul`), Stanley's involution theorem (`PaperLib.Order.LinearExtension.evacuation_mul_self`), and interval evacuation involutions (`PaperLib.Order.LinearExtension.intervalEvacuation_mul_self`).

**Main definitions**

- `PaperLib.Order.LinearExtension`, `PaperLib.Order.LinearExtension.rank`, `PaperLib.Order.LinearExtension.label`, `PaperLib.Order.LinearExtension.ofLabeling`, `PaperLib.Order.LinearExtension.labelingEquiv`, `PaperLib.Order.OrderIso.linearExtensionCongr`
- `PaperLib.Order.LinearExtension.benderKnuth`: Stanley's Bender–Knuth involutions.
- `PaperLib.Order.LinearExtension.promotion`, `PaperLib.Order.LinearExtension.nextPromotionElem`, `PaperLib.Order.LinearExtension.promotionChain`, `PaperLib.Order.LinearExtension.jdtLabel`, `PaperLib.Order.LinearExtension.jdtPromotion`: algebraic and sliding-chain promotion.
- `PaperLib.Order.LinearExtension.evacuation`, `PaperLib.Order.LinearExtension.intervalEvacuation`: prefix and interval evacuation operators.

**Main results**

- `PaperLib.Order.LinearExtension.benderKnuth_mul_self`, `PaperLib.Order.LinearExtension.benderKnuth_comm_of_lt`, `PaperLib.Order.LinearExtension.benderKnuth_comm_of_dist`: involution and distant commutation relations.
- `PaperLib.Order.LinearExtension.jdtPromotion_eq_promotion`: Stanley's Promotion Theorem.
- `PaperLib.Order.LinearExtension.evacuation_succ_eq_inv_promotion_mul`, `PaperLib.Order.LinearExtension.evacuation_mul_self`, `PaperLib.Order.LinearExtension.intervalEvacuation_mul_self`: dual factorization and evacuation involution theorems.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Stanley 2009](https://doi.org/10.37236/75), *Promotion and Evacuation*; [Bender & Knuth 1972](https://doi.org/10.1016/0097-3165(72)90007-6), *Enumeration of plane partitions*; [Schützenberger 1972](https://doi.org/10.1016/0012-365x(72)90062-3), *Promotion des morphismes d'ensembles ordonnes*; [Haiman 1992](https://doi.org/10.1016/0012-365x(92)90368-p), *Dual equivalence with applications, including a conjecture of Proctor*


### Ordinal-Sum Splitting, Disjoint-Union Equivariance, and LE-Cactus Posets

`PaperLib.Order.Extension.Promotion.Cactus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/Promotion/Cactus.lean) · 62 public theorems · 13 definitions · 1,499 lines

This module develops bundled linear extensions, Bender–Knuth involutions, promotion, and prefix and interval evacuation under ordinal sums and disjoint unions, culminating in LE-cactus posets and Chiang–Hoang–Kendall–Lynch–Nguyen–Przybocki–Xia's disjoint-union closure theorem:

1. **Ordinal-sum linear extension splitting (`P ⊕ₗ Q`)**: exact label separation at `Nat.card P`, `PaperLib.Order.LinearExtension.lexSumEquiv` (`lexSumFst`, `lexSumSnd`), decoupling of `benderKnuth` across `Nat.card P`, and exact `promotion` and `evacuation` formulas on both summands.
2. **Disjoint-union component words and fiber projections (`Σ a, D a` and `P ⊕ Q`)**: component words (`PaperLib.Order.LinearExtension.compWord`), adjacent-transposition equivariance under `benderKnuth`, injectivity of `compWord` on disjoint unions of chains, left-summand label sets (`PaperLib.Order.LinearExtension.inlLabelSet`) and fiber projections (`sumFst`, `sumSnd`), joint determination of `LinearExtension (P ⊕ Q)`, and exact action formulas for `benderKnuth`, `promotion`, `evacuation`, and `intervalEvacuation` on `sumFst`.
3. **LE-cactus posets (`PaperLib.Order.IsLECactus`)**: cactus commutation characterization, order-isomorphism invariance, validity for `Nat.card P ≤ 3`, chains, and discrete antichains (`PaperLib.Order.AntichainPoset`), explicit refutation on the four-element fence `PaperLib.Order.NPoset` (`PaperLib.Order.not_isLECactus_nPoset`), and closure under binary and finite indexed disjoint unions (`PaperLib.Order.IsLECactus.sum`, `PaperLib.Order.IsLECactus.sigma`).

**Main definitions**

- `PaperLib.Order.LinearExtension.lexSumFst`, `PaperLib.Order.LinearExtension.lexSumSnd`, `PaperLib.Order.LinearExtension.lexSumEquiv`: ordinal-sum splitting of linear extensions of `P ⊕ₗ Q`.
- `PaperLib.Order.LinearExtension.compWord`: component word of a linear extension of `Σ a, D a`.
- `PaperLib.Order.LinearExtension.inlLabelSet`, `PaperLib.Order.LinearExtension.sumFst`, `PaperLib.Order.LinearExtension.sumSnd`: left-summand label set and fiber restrictions on `P ⊕ Q`.
- `PaperLib.Order.IsLECactus`: finite posets satisfying the cactus relation `(t_i q_{j,k}) ^ 2 = 1`.

**Main results**

- `PaperLib.Order.LinearExtension.benderKnuth_card_eq_self`, `PaperLib.Order.LinearExtension.lexSumFst_benderKnuth_of_lt`, `PaperLib.Order.LinearExtension.lexSumSnd_benderKnuth_of_gt`, `PaperLib.Order.LinearExtension.lexSumFst_promotion_of_le`, `PaperLib.Order.LinearExtension.lexSumFst_promotion_of_gt`, `PaperLib.Order.LinearExtension.lexSumFst_evacuation_of_lt`, `PaperLib.Order.LinearExtension.lexSumFst_evacuation_of_ge`, `PaperLib.Order.LinearExtension.lexSumSnd_promotion_of_le`, `PaperLib.Order.LinearExtension.lexSumSnd_promotion_of_gt`, `PaperLib.Order.LinearExtension.lexSumSnd_evacuation_of_le`, `PaperLib.Order.LinearExtension.lexSumSnd_evacuation_of_gt`
- `PaperLib.Order.LinearExtension.compWord_benderKnuth`, `PaperLib.Order.LinearExtension.compWord_injective`, `PaperLib.Order.LinearExtension.eq_of_inlLabelSet_eq_of_sumFst_eq_of_sumSnd_eq`, `PaperLib.Order.LinearExtension.sumFst_benderKnuth`, `PaperLib.Order.LinearExtension.sumFst_promotion`, `PaperLib.Order.LinearExtension.sumFst_evacuation`, `PaperLib.Order.LinearExtension.sumFst_intervalEvacuation`
- `PaperLib.Order.isLECactus_iff_commute`, `PaperLib.Order.OrderIso.isLECactus_iff`, `PaperLib.Order.isLECactus_of_card_le_three`, `PaperLib.Order.isLECactus_of_linearOrder`, `PaperLib.Order.isLECactus_antichainPoset`, `PaperLib.Order.not_isLECactus_nPoset`, `PaperLib.Order.IsLECactus.sum`, `PaperLib.Order.IsLECactus.sigma`

**Sources**: [Stanley 2009](https://doi.org/10.37236/75), *Promotion and Evacuation*; [Henriques & Kamnitzer 2006](https://doi.org/10.1215/s0012-7094-06-13221-0), *Crystals and coboundary categories*; [Chiang, Hoang, Kendall et al. 2024](https://doi.org/10.1016/j.disc.2024.114068), *Bender-Knuth involutions on linear extensions of posets*


### Rank Intervals of Finite Posets and Interval-Order Representations

`PaperLib.Order.Extension.RankInterval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/RankInterval.lean) · 51 public theorems · 17 definitions · 971 lines

This module develops rank intervals of finite partially ordered sets and selector representations for finite interval orders under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), formalized in 1-to-1 correspondence:

1. **Minimum and maximum positions and ranks**: zero-based position bounds `Order.minPos` and `Order.maxPos` and one-based rank bounds `Order.minRank` and `Order.maxRank` for elements of a finite poset, their exact offset identities (`Order.minRank_eq_minPos_add_one`, `Order.maxRank_eq_maxPos_add_one`), and necessity of the interval bounds for every linear extension (`Order.minPos_le_symm_of_isLinearExtension`, `Order.symm_le_maxPos_of_isLinearExtension`).
2. **Patil–Taillie intermediate rank attainment**: every integer position $k \in [\mathrm{minPos}(x), \mathrm{maxPos}(x)]$ (and every integer rank $r \in [\mathrm{minRank}(x), \mathrm{maxRank}(x)]$) is realized by a linear extension of $P$ (`Order.exists_isLinearExtension_symm_eq`, `Order.exists_isLinearExtension_rank_eq`), proved by partitioning $P \setminus \{x\}$ into strict predecessors, incomparable elements, and strict successors and splicing a linear extension of the incomparable part around $x$.
3. **Interval orders and prefix-minimum selectors**: decreasing-value strict and weak interval relations (`Order.intervalLT`, `Order.intervalLE`), the induced partial order on `Order.IntervalOrdered`, interval linear extensions (`Order.IsIntervalLinearExt`) and their equivalence with poset linear extensions (`Order.isIntervalLinearExt_iff_isLinearExtension`), the cumulative prefix-minimum selector (`Order.prefixMin`, `Order.intervalSelector`) with its iterative recurrence (`Order.prefixMin_zero`, `Order.prefixMin_succ`), the characterization of interval linear extensions via antitone interval selectors (`Order.isIntervalLinearExt_iff_exists_antitone_selector`), and concrete witnesses on `Fin 3` and `Fin 4`.

**Main definitions**

- `Order.minPos`, `Order.maxPos`, `Order.minRank`, `Order.maxRank`: minimum and maximum zero-based positions and one-based ranks of an element in a finite poset.
- `Order.intervalLT`, `Order.intervalLE`, `Order.IntervalOrdered`, `Order.intervalOrderedEquiv`, `Order.instPartialOrderIntervalOrdered`: decreasing-value interval order on real intervals.
- `Order.IsIntervalLinearExt`: interval linear extension predicate for bijections `Fin (Fintype.card ι) ≃ ι`.
- `Order.prefixMin`, `Order.intervalSelector`: cumulative prefix-minimum sequence and canonical antitone interval selector.
- `Order.fin3Lo`, `Order.fin3Hi`, `Order.fin4Lo`, `Order.fin4Hi`: endpoint families for concrete `Fin 3` and `Fin 4` interval-order witnesses.

**Main results**

- `Order.minRank_eq_minPos_add_one`, `Order.maxRank_eq_maxPos_add_one`: offset relations between one-based ranks and zero-based positions.
- `Order.minPos_le_symm_of_isLinearExtension`, `Order.symm_le_maxPos_of_isLinearExtension`, `Order.minRank_le_rank_of_isLinearExtension`, `Order.rank_le_maxRank_of_isLinearExtension`, `Order.minPos_le_maxPos`, `Order.minRank_le_maxRank`: validity, nonemptiness, and cardinality bounds for poset rank intervals.
- `Order.exists_isLinearExtension_symm_eq`, `Order.exists_isLinearExtension_rank_eq`: Patil–Taillie intermediate rank attainment theorems for finite posets.
- `Order.isIntervalLinearExt_iff_isLinearExtension`, `Order.rank_mem_interval_of_isIntervalLinearExt`: equivalence between interval linear extensions and linear extensions of `Order.IntervalOrdered`, yielding poset rank-interval containment.
- `Order.prefixMin_antitone`, `Order.prefixMin_le_hi`, `Order.le_prefixMin_of_isIntervalLinearExt`, `Order.prefixMin_zero`, `Order.prefixMin_succ`: monotonicity, endpoint bounds, and iterative recurrence for `Order.prefixMin`.
- `Order.isIntervalLinearExt_iff_exists_antitone_selector`: characterization of interval linear extensions via antitone real selectors.
- `Order.fin3_swap01_isIntervalLinearExt`, `Order.fin3_not_isIntervalLinearExt_swap02`, `Order.fin4_refl_isIntervalLinearExt`, `Order.fin4_box_rank_not_isIntervalLinearExt`: positive and negative witnesses separating interval linear extensions from box rank bounds.

**Literature-linked results**

- *theorem, exact match* — Patil–Taillie intermediate rank attainment: every integer rank r in [minRank(x), maxRank(x)] is realized by some linear extension of a finite poset. (1 declaration; Patil & Taillie 2004)
- *theorem, close match* — Characterization of linear extensions of a finite interval order via existence of an antitone selector lying inside the defining intervals. (1 declaration; Fishburn 1985; Trotter 2001)

**Sources**: [Patil & Taillie 2004](https://doi.org/10.1023/b:eest.0000027209.93218.d9), *Multiple indicators, partially ordered sets, and linear extensions: Multi-criterion ranking and prioritization*; Fishburn 1985, *Interval Orders and Interval Graphs: A Study of Partially Ordered Sets*; [Trotter 2001](https://doi.org/10.56021/9780801844256), *Combinatorics and Partially Ordered Sets*


### Multi-Utility Representations, Bijective Richter--Peleg Extensions, and Preorder Width

`PaperLib.Order.Extension.RichterPeleg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/RichterPeleg.lean) · 36 public theorems · 7 definitions · 545 lines

This module develops isotonic multi-utility representations of preorders (Evren--Ok), Richter--Peleg multi-utility representations, finite bijective $\{1, \dots, |X|\}$-valued Richter--Peleg multi-utilities on partially ordered sets via Szpilrajn linear extensions, preorder antichain width and near-completeness on canonical `IsAntichain` subsets, finite chain-cover width bounds, and concrete separation witnesses on finite posets. All results are proved under standard Lean axioms.

**Main declarations**

- `Order.IsMultiUtility`, `Order.exists_nonempty_isMultiUtility`, `Order.exists_isMultiUtility`: isotonic multi-utility representations and universal $\{0, 1\}$-valued existence on preorders.
- `Order.IsRichterPelegMultiUtility`, `Order.IsRichterPelegMultiUtility.strict_iff_forall_lt`: Richter--Peleg multi-utilities and strict preference characterization.
- `Order.IsBijectiveRichterPelegMultiUtility`, `Order.IsBijectiveRichterPelegMultiUtility.injective`, `Order.IsBijectiveRichterPelegMultiUtility.add_one_le_of_lt`, `Order.exists_finite_bijectiveRichterPelegMultiUtility_card_le`, `Order.exists_finite_bijectiveRichterPelegMultiUtility`: bijective $\{1, \dots, \mathrm{Nat.card}\,X\}$-valued Richter--Peleg multi-utilities on posets and existence on finite posets with family size at most $1 + |X|(|X| - 1)$.
- `Order.HasPreorderWidth`, `Order.HasPreorderWidth.eq_of_hasPreorderWidth`, `Order.HasPreorderWidth.one_le`, `Order.IsNearCompletePreorder`, `Order.isNearCompletePreorder_iff_exists_bound`, `Order.antichain_finite_and_ncard_le_of_chain_cover`, `Order.isNearCompletePreorder_of_chain_cover`, `Order.exists_hasPreorderWidth_of_chain_cover`, `Order.hasPreorderWidth_one_of_stdTotal`: preorder width and near-completeness over `IsAntichain` and finite chain-cover bounds.
- `Order.isBijectiveRichterPelegMultiUtility_sum_unit`, `Order.not_exists_singleton_isMultiUtility_sum_unit`, `Order.hasPreorderWidth_two_sum_unit`, `Order.exists_isMultiUtility_not_isRichterPelegMultiUtility_fin_two`: concrete multi-utility and width separation witnesses on $\mathrm{Unit} \oplus \mathrm{Unit}$ and $\mathrm{Fin}\,2$.

**Literature-linked results**

- *theorem, exact match* — Universal existence of a multi-utility representation for every preorder (Evren–Ok 2011). (1 declaration; Evren & Ok 2011)
- *theorem, close match* — Existence of a finite family of bijective {1, ..., |X|}-valued Richter–Peleg utility functions representing any finite partial order via its linear extensions. (1 declaration; Evren & Ok 2011; Szpilrajn 1930)
- *theorem, narrower than source* — Easy direction of Dilworth's theorem: every antichain in a preorder covered by k chains is finite of cardinality at most k. (1 declaration; Dilworth 1950; Trotter 2001)

**Sources**: [Evren & Ok 2011](https://doi.org/10.1016/j.jmateco.2011.07.003), *On the multi-utility representation of preference relations*; [Richter 1966](https://doi.org/10.2307/1909773), *Revealed Preference Theory*; [Peleg 1970](https://doi.org/10.2307/1909243), *Utility Functions for Partially Ordered Topological Spaces*; [Dilworth 1950](https://doi.org/10.2307/1969503), *A Decomposition Theorem for Partially Ordered Sets*; [Szpilrajn 1930](https://doi.org/10.4064/fm-16-1-386-389), *Sur l'extension de l'ordre partiel*; [Trotter 2001](https://doi.org/10.56021/9780801844256), *Combinatorics and Partially Ordered Sets*


### Schmeidler's Completeness Theorem and the Lexicographic Continuity/Richter–Peleg Obstruction

`PaperLib.Order.Extension.SchmeidlerCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/SchmeidlerCompleteness.lean) · 8 public theorems · 0 definitions · 280 lines

This module establishes two classical results in order representation theory on canonical `Mathlib` and `PaperLib` carriers under standard Lean axioms:

1. **Schmeidler's Completeness Theorem (1971)**: on any preconnected (in particular, connected) topological space $X$, every preorder $R$ admitting at least one strict comparison `Order.StrictPart R a b` whose weak upper and lower contour sets are closed and whose strict upper and lower contour sets are open is complete (`∀ x y, R x y ∨ R y x`). Sharpness counterexamples show that neither nontriviality (`Order.StrictPart R` nonempty) nor connectedness can be omitted.
2. **Debreu–Bridges–Mehta Lexicographic Obstruction**: the lexicographic linear order on $\mathbb{R} \times_{\mathrm{lex}} \mathrm{Bool}$ admits a total multi-utility representation (`Order.IsMultiUtility`), yet admits neither a single Richter–Peleg utility (`Order.IsRichterPelegUtility`) nor a Richter–Peleg multi-utility representation (`Order.IsRichterPelegMultiUtility`).

**Main results**

- `PaperLib.Order.schmeidler_total_of_preconnected`, `PaperLib.Order.schmeidler_stdTotal_of_connected`, `PaperLib.Order.schmeidler_isPreferenceRel_of_connected`: Schmeidler's completeness theorem for preorders with closed weak contours, open strict contours, and nonempty `Order.StrictPart`.
- `PaperLib.Order.exists_connected_empty_strictPart_not_total_real`, `PaperLib.Order.exists_disconnected_nontrivial_not_total_fin3`: sharpness counterexamples on `ℝ` and `Fin 3`.
- `PaperLib.Order.not_exists_isRichterPelegUtility_lex_real_bool`, `PaperLib.Order.not_exists_isRichterPelegMultiUtility_lex_real_bool`, `PaperLib.Order.exists_isMultiUtility_not_exists_isRichterPelegUtility_lex_real_bool`: the lexicographic obstruction on $\mathbb{R} \times_{\mathrm{lex}} \mathrm{Bool}$.

**Literature-linked results**

- *theorem, exact match* — Schmeidler's completeness theorem (1971) on preconnected topological spaces: a preorder with nonempty strict part, closed weak contours, and open strict contours is total. (1 declaration; Schmeidler 1971; Bridges & Mehta 1995)
- *theorem, exact match* — Schmeidler's completeness theorem (1971) on connected topological spaces: a nontrivial continuous preorder is a complete preference relation. (1 declaration; Schmeidler 1971; Bridges & Mehta 1995)
- *theorem, narrower than source* — Debreu–Bridges–Mehta lexicographic obstruction: the lexicographic linear order on ℝ ×_lex Bool admits no real-valued Richter–Peleg utility representation. (1 declaration; Debreu 1954; Bridges & Mehta 1995)
- *theorem, exact match* — Strengthened lexicographic obstruction: ℝ ×_lex Bool admits no Richter–Peleg multi-utility representation, separating Evren–Ok multi-utilities from Richter–Peleg multi-utilities. (1 declaration; Evren & Ok 2011; Bridges & Mehta 1995)

**Sources**: [Schmeidler 1971](https://doi.org/10.2307/1913353), *A Condition for the Completeness of Partial Preference Relations*; Bridges & Mehta 1995, *Representations of Preference Orderings*; [Evren & Ok 2011](https://doi.org/10.1016/j.jmateco.2011.07.003), *On the multi-utility representation of preference relations*; [Debreu 1954](https://zbmath.org/0058.13803), *Representation of a preference ordering by a numerical function*


### Comparison Trees and Selection Complexity on Finite Posets

`PaperLib.Order.Extension.SelectionComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/SelectionComplexity.lean) · 60 public theorems · 27 definitions · 874 lines

Decision-tree theory of order-statistic selection on finite posets: `Order.discretePartialOrder`, `Order.ComparisonTree`, `Order.ComparisonTree.SelectsRank`, unreachable-branch pruning, `Order.posetSelectionComplexity`, `Order.selectionComplexity`, order-dual symmetry, $V_1(n) = V_n(n) = n - 1$, and the Hadian--Sobel bound (`Order.selectionComplexity_le_hadianSobel`).

**Public declarations** (extracted from source; the module docstring lists none)

`discretePartialOrder`, `isAntichain_univ_discretePartialOrder`, `eq_discretePartialOrder_iff_isAntichain`, `ComparisonTree`, `eval`, `pathCost`, `depth`, `numLeaves`, `map`, `flip`, `numLeaves_pos`, `pathCost_le_depth`, `numLeaves_le_two_pow_depth`, `SelectsRank`, `HasWorstCostLe`, `selectsRank_iff_forall_linearOrder`, `exists_depth_le_of_hasWorstCostLe`, `exists_comparisonTree_selectsRank`, `posetSelectionComplexity`, `selectionComplexity`, `posetSelectionComplexity_congr`, `exists_selectsRank_depth_eq_posetSelectionComplexity`, `posetSelectionComplexity_le_iff`, `posetSelectionComplexity_le_iff_hasWorstCostLe`, `le_posetSelectionComplexity_iff`, `posetSelectionComplexity_anti`, `posetSelectionComplexity_eq_selectionComplexity`, `posetSelectionComplexity_eq_selectionComplexity_of_card_eq`, `posetSelectionComplexity_le_selectionComplexity`, `posetSelectionComplexity_orderDual`, `posetSelectionComplexity_of_linearOrder`, `selectionComplexity_symm`, `posetSelectionComplexity_one_le`, `selectionComplexity_one`, `selectionComplexity_self`, `selectionComplexity_le_hadianSobel`

**Literature-linked results**

- *theorem, exact match* — Exact minimum-selection complexity V_1(n) = n - 1 for n ≥ 1. (1 declaration; Knuth 1998; Hadian & Sobel 1970)
- *theorem, exact match* — Exact maximum-selection complexity V_n(n) = n - 1 for n ≥ 1. (1 declaration; Knuth 1998; Hadian & Sobel 1970)
- *theorem, exact match* — Hadian–Sobel upper bound on minimum-comparison selection complexity V_i(n) ≤ n - i + (i - 1) ⌈log₂(n - i + 2)⌉. (1 declaration; Hadian & Sobel 1970; Knuth 1998)

**Sources**: Knuth 1998, *The Art of Computer Programming, Volume 3: Sorting and Searching*; [Hadian & Sobel 1970](https://zbmath.org/0216.01502), *Selecting the t-th largest using binary errorless comparisons*; [Blum, Floyd, Pratt et al. 1973](https://doi.org/10.1016/s0022-0000(73)80033-9), *Time bounds for selection*


### Deterministic Top-k Selection, Polyhedral Cone Convexity, and Perturbation Stability

`PaperLib.Order.Extension.TopK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/TopK.lean) · 4 public theorems · 3 definitions · 495 lines

This module develops canonical deterministic Top-`k` selection on real vectors `x : Fin n → ℝ` for `k : ℕ`:

- `Order.topKRel`: the tie-broken descending comparison relation on `Fin n` (`x j < x i`, or `x j = x i` and `i ≤ j`), together with its decidable linear order instances.
- `Order.topKFinset` and `Order.topKIndicator`: the selected index finset obtained by sorting `Finset.univ` under `Order.topKRel x` and taking the first `k` indices, together with its `{0, 1}`-valued indicator vector.
- Complete structural API: cardinality (`Order.card_topKFinset`), indicator bounds and unit-sum conservation (`Order.topKIndicator_mem_zero_one`, `Order.sum_topKIndicator`), boundary cases `k = 0` and `k = n` (`Order.topKFinset_zero`, `Order.topKFinset_self`), optimality across the selection cut (`Order.topKRel_of_mem_of_notMem`, `Order.le_of_mem_topKFinset_of_notMem`), exact cut characterization (`Order.topKFinset_eq_iff`), and strict-margin sufficiency (`Order.topKFinset_eq_of_strict_margin`, `Order.topKIndicator_eq_of_strict_margin`).
- Polyhedral geometry, stability, and equivariance: unconditional convexity of every Top-`k` selection fiber `Order.convex_setOf_topKFinset_eq` (including tie boundaries), convexity of strict-margin cones (`Order.convex_setOf_strict_topK`), `ℓ¹`-pair and `ℓ∞`-margin perturbation stability (`Order.topKFinset_eq_of_abs_sub_lt`, `Order.topKFinset_eq_of_margin_of_abs_sub_lt`), and permutation equivariance (`Order.topKFinset_perm`).

**Main declarations**

- `Order.topKRel`, `Order.topKRel_def`, `Order.topKRel_iff`
- `Order.topKFinset`, `Order.topKIndicator`, `Order.topKIndicator_def`, `Order.topKIndicator_apply`
- `Order.card_topKFinset`, `Order.topKIndicator_mem_zero_one`, `Order.topKIndicator_nonneg`, `Order.topKIndicator_le_one`, `Order.topKIndicator_eq_one_iff`, `Order.topKIndicator_eq_zero_iff`, `Order.sum_topKIndicator`
- `Order.topKFinset_zero`, `Order.topKFinset_self`
- `Order.topKRel_of_mem_of_notMem`, `Order.le_of_mem_topKFinset_of_notMem`
- `Order.topKFinset_eq_iff`, `Order.topKFinset_eq_of_strict_margin`, `Order.topKIndicator_eq_of_strict_margin`
- `Order.convex_setOf_topKFinset_eq`, `Order.convex_setOf_strict_topK`, `Order.setOf_strict_topK_subset_setOf_topKFinset_eq`
- `Order.topKFinset_eq_of_abs_sub_lt`, `Order.topKFinset_eq_of_margin_of_abs_sub_lt`, `Order.topKFinset_perm`, `Order.topKIndicator_perm`

**Literature-linked results**

- *theorem, related* — Convexity of the polyhedral cone of vectors x ∈ ℝ^n sharing a prescribed deterministic Top-k selection set S. (1 declaration; Rockafellar 1970; Boyd & Vandenberghe 2004)
- *theorem, related* — Exact optimality / strict-margin characterization showing that S = topKFinset x k whenever every coordinate in S strictly exceeds every coordinate outside S. (1 declaration; Boyd & Vandenberghe 2004; Marshall, Olkin & Arnold 2010)

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; Knuth 1998, *The Art of Computer Programming, Volume 3: Sorting and Searching*


### Monadic Second-Order Logic and Induced Betweenness in Order-Theoretic Trees

`PaperLib.Order.Extension.TreeBetweennessConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Extension/TreeBetweennessConjecture.lean) · 34 public theorems · 23 definitions · 978 lines

This module develops the canonical two-sorted monadic second-order expansion of an arbitrary first-order language, the ternary relational signature of betweenness structures, order-theoretic tree betweenness on join-complete dual forest posets, and Courcelle's open conjecture on the monadic second-order axiomatizability of induced betweenness in order-theoretic trees. All theorems in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), while Courcelle's conjecture is stated as an explicit `Prop` predicate:

1. **Monadic second-order syntax and semantics (`PaperLib.FirstOrder.Language`)**: Every single-sorted first-order language `L : Language.{u, v}` expands to a two-sorted language `PaperLib.FirstOrder.Language.toMSOMSLanguage L : MSLanguage.{u, v, 0} Bool` over `Bool` (`false` for individuals, `true` for monadic subsets), interpreting `L`-symbols on `M` and the binary membership relation `∈` on `M × Set M` via `PaperLib.FirstOrder.Language.msoMSStructure`. First-order isomorphisms lift to multi-sorted MSO isomorphisms (`PaperLib.FirstOrder.Language.Equiv.toMSOEquiv`), yielding isomorphism invariance of `PaperLib.FirstOrder.Language.MSOSentence.Realize`, and first-order sentences embed truth-preservingly via `PaperLib.FirstOrder.Language.Sentence.toMSOSentence`.
2. **Ternary betweenness structures and dual-forest betweenness (`PaperLib.Order`)**: On any partial order `P`, `PaperLib.Order.dualForestBetweenness P x y z` holds when `x, y, z` are pairwise distinct, `{x, z}` admits a least upper bound `m`, and `x < y ≤ m` or `z < y ≤ m`. A ternary relation `B` on `N` satisfies `PaperLib.Order.IsInducedDualForestTreeBetweenness B` when `(N, B)` embeds as an induced ternary substructure into `(P, PaperLib.Order.dualForestBetweenness P)` for some order-theoretic tree (join-complete dual forest poset) `P`, i.e. `_root_.Order.IsDualForestPoset P` and every pair `{x, z}` in `P` admits a least upper bound.
3. **Invariance, four-point axiom, unconditional classes, sharpness, and Courcelle's conjecture**: Proves isomorphism invariance, endpoint symmetry, middle-right asymmetry (`PaperLib.Order.dualForestBetweenness.not_swap_right`), the upper-bound characterization, the $4$-point tree-betweenness axiom (`PaperLib.Order.dualForestBetweenness.four_point`, `PaperLib.Order.IsInducedDualForestTreeBetweenness.four_point`), membership of all strict linear betweenness relations, all join-semilattice dual forest posets, and all finite upward-directed dual forest posets, nontrivial 3-element and 4-element separation counterexamples, and formulates `PaperLib.Order.InducedOTreeBetweennessMSOConjecture` and its countable restriction.

**Main definitions**

- `PaperLib.FirstOrder.Language.MSOFunctions`, `PaperLib.FirstOrder.Language.MSORelations`, `PaperLib.FirstOrder.Language.toMSOMSLanguage`, `PaperLib.FirstOrder.Language.msoMSStructure`: two-sorted MSO signature and canonical `(M, Set M)` structure expansion.
- `PaperLib.FirstOrder.Language.MSOFormula`, `PaperLib.FirstOrder.Language.MSOSentence`, `PaperLib.FirstOrder.Language.MSOFormula.Realize`, `PaperLib.FirstOrder.Language.MSOSentence.Realize`, `PaperLib.FirstOrder.Language.Equiv.toMSOEquiv`, `PaperLib.FirstOrder.Language.finToMSOBVar`, `PaperLib.FirstOrder.Language.Term.toMSOTerm`, `PaperLib.FirstOrder.Language.BoundedFormula.toMSOBoundedFormula`, `PaperLib.FirstOrder.Language.Sentence.toMSOSentence`: MSO formulas, satisfaction, isomorphism lift, and syntactic embedding of first-order sentences.
- `PaperLib.FirstOrder.Language.ternaryRelLanguage`, `PaperLib.FirstOrder.Language.ternaryRelSymb`, `PaperLib.FirstOrder.Language.ternaryRelStructure`, `PaperLib.FirstOrder.Language.ternaryRelEquivOfEquiv`: signature, canonical structure, and structure isomorphism for a single ternary relation.
- `PaperLib.Order.dualForestBetweenness`, `PaperLib.Order.IsInducedDualForestTreeBetweenness`: betweenness in partial orders via binary least upper bounds and induced betweenness in join-complete dual forest posets.
- `PaperLib.Order.InducedOTreeBetweennessMSOConjectureInUniv`, `PaperLib.Order.InducedOTreeBetweennessMSOConjecture`, `PaperLib.Order.CountableInducedOTreeBetweennessMSOConjecture`: Courcelle's open conjecture on MSO definability of induced betweenness in order-theoretic trees.

**Main results**

- `PaperLib.FirstOrder.Language.Equiv.realize_msoSentence`: MSO sentence invariance under first-order isomorphisms.
- `PaperLib.FirstOrder.Language.Sentence.realize_toMSOSentence`: truth-preserving lifting of first-order sentences into MSO sentences.
- `PaperLib.Order.dualForestBetweenness_iff_forall_upperBounds`, `PaperLib.Order.dualForestBetweenness_symm`, `PaperLib.Order.dualForestBetweenness.not_swap_right`, `PaperLib.Order.dualForestBetweenness.four_point`, `PaperLib.OrderIso.dualForestBetweenness_iff`, `PaperLib.Order.dualForestBetweenness_linearOrder_iff`: upper-bound equivalence, symmetry, middle-right asymmetry, $4$-point tree-betweenness axiom, order-isomorphism invariance, and linear-order equivalence.
- `PaperLib.Order.IsInducedDualForestTreeBetweenness.symm`, `PaperLib.Order.IsInducedDualForestTreeBetweenness.not_swap_right`, `PaperLib.Order.IsInducedDualForestTreeBetweenness.four_point`, `PaperLib.Order.IsInducedDualForestTreeBetweenness.congr`, `PaperLib.Order.isInducedDualForestTreeBetweenness_iff_of_equiv`, `PaperLib.Order.isInducedDualForestTreeBetweenness_of_injective`, `PaperLib.Order.isInducedDualForestTreeBetweenness_dualForestBetweenness`, `PaperLib.Order.isInducedDualForestTreeBetweenness_of_semilatticeSup`, `PaperLib.Order.isInducedDualForestTreeBetweenness_of_finite_dualForestPoset`, `PaperLib.Order.isInducedDualForestTreeBetweenness_linearBetweenness`: inherited tree-betweenness axioms, isomorphism invariance, and unconditional families of induced dual-forest tree betweenness relations.
- `PaperLib.Order.not_isInducedDualForestTreeBetweenness_fin_three_distinct`, `PaperLib.Order.not_isInducedDualForestTreeBetweenness_fin_four_single_pair`, `PaperLib.Order.exists_nontrivial_not_isInducedDualForestTreeBetweenness`: 3-element and 4-element separation counterexamples and nontriviality witness.
- `PaperLib.Order.InducedOTreeBetweennessMSOConjecture.countable`: countable specialization of Courcelle's conjecture.

**Sources**: [Courcelle 2021](https://doi.org/10.23638/lmcs-17(1:11)2021), *Axiomatization of betweenness in order-theoretic trees*; Hodges 1997, *A Shorter Model Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


