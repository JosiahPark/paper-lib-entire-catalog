# Block Filter

Area `PaperLib.LinearAlgebra.BlockFilter` of DeepMind's PaperLib: 7 modules, 518 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 168 | Block Sequences, Prefixes, Spans, Tail Order, and Polish Topology |
| `Diagonalization` | 15 | Combinatorial Diagonalization for `(p^+)`-Block Filters |
| `Filter` | 132 | Block Filters, Fullness, Support Projection, and Subspace Maximality |
| `Game` | 87 | Asymptotic Games, Restricted Gowers Games, Trees, and Strategic Block Filters |
| `Oscillation` | 64 | Coordinate Oscillation and Asymptotic Pairs on Block Subspaces |
| `Rosendal` | 10 | Local Rosendal Dichotomy for `(p)`- and `(p^+)`-Block Filters |
| `Support` | 42 | Support Projection from Vector-Space Block Sequences to $\mathrm{FIN}^{[\infty]}$ |

### Block Sequences, Prefixes, Spans, Tail Order, and Polish Topology

`PaperLib.LinearAlgebra.BlockFilter.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BlockFilter/Basic.lean) · 168 public theorems · 25 definitions · 1,466 lines

This module develops the foundational linear-algebraic, order-theoretic, and descriptive set-theoretic infrastructure for block sequences over an arbitrary field `F` and an `F`-vector space `E` equipped with an `ℕ`-indexed basis `e : Module.Basis ℕ F E`:

1. **Supports (`supp`, `suppMin`, `suppMax`)**: coordinate support `supp e v` in `Finset ℕ`, nonemptiness for nonzero vectors, nonzero-scalar invariance, and guarded minimum/maximum support indices `suppMin e v hv` and `suppMax e v hv`.
2. **Infinite block sequences (`IsBlockSeq`, `BlockSeq`, `basisSeq`)**: sequences `X : ℕ → E` of nonzero vectors with strictly increasing supports (`max (supp (X n)) < min (supp (X (n + 1)))`), bundled as `@[ext] structure BlockSeq e` ($E^{[\infty]}$) with `FunLike`, pairwise disjoint supports, linear independence (`IsBlockSeq.linearIndependent`), and `basisSeq e`.
3. **Finite block prefixes (`IsBlockList`, `BlockPrefix`)**: finite lists of nonzero vectors with strictly increasing supports, bundled as `BlockPrefix e` ($E^{[<\infty]}$) with `empty`, `singleton`, `take`, prefix inclusion `IsPrefixOf`, and countability when `[Countable F]`.
4. **Spans and infinite-dimensional extraction (`BlockSeq.submodule`, `BlockSeq.span`, `Submodule.exists_blockSeq_span_subset`)**: the nonzero span `X.span = (X.submodule : Set E) \ {0}`, non-finiteness of `X.submodule`, unique nonempty linear-combination representations (`BlockSeq.mem_span_iff_existsUnique`), exact support union (`BlockSeq.supp_sum_eq_biUnion`), and extraction of a block sequence inside every non-finitely-generated submodule (`Submodule.exists_blockSeq_span_subset`).
5. **Tails and span preorders (`BlockSeq.tailAfter`, `BlockSeq.tailAfterPrefix`, `Preorder`, `BlockSeq.leStar`, `BlockPrefix.leSeq`)**: tail sub-sequences $X / n$ and $X / \vec{x}$ with `BlockSeq.mem_span_tailAfter_iff`, the span-inclusion preorder $X \le Y$, almost-inclusion $X \preceq^* Y$, and finite prefix subordination (`BlockPrefix.leSeq`).
6. **Canonical Polish topology and Borel structure**: the subspace topology on `BlockSeq e` induced by `X ↦ (fun n ↦ e.repr (X n))` into `ℕ → (ℕ →₀ F)` with the discrete topology on `ℕ →₀ F`, yielding `T2Space`, `BorelSpace`, clopen cylinders (`BlockPrefix.isClopen_cylinder`), cylinder neighborhood bases (`BlockSeq.mem_nhds_iff_cylinder`), and under `[Countable F]` countability of `E` and `BlockPrefix e`, `SecondCountableTopology`, `PolishSpace`, and `StandardBorelSpace`.
7. **Concrete witnesses**: domain-authentic positive and negative witnesses on `ℕ →₀ ℚ` and `ℕ →₀ ZMod 3` via `Finsupp.basisSingleOne`.

**Main declarations**

- `LinearAlgebra.supp`, `LinearAlgebra.suppMin`, `LinearAlgebra.suppMax`, `LinearAlgebra.supp_nonempty_iff`, `LinearAlgebra.supp_smul`
- `LinearAlgebra.IsBlockSeq`, `LinearAlgebra.IsBlockSeq.lt_of_lt`, `LinearAlgebra.IsBlockSeq.pairwise_disjoint_supp`, `LinearAlgebra.IsBlockSeq.le_min_supp`, `LinearAlgebra.IsBlockSeq.linearIndependent`
- `LinearAlgebra.BlockSeq`, `LinearAlgebra.BlockSeq.basisSeq`
- `LinearAlgebra.IsBlockList`, `LinearAlgebra.BlockPrefix`, `LinearAlgebra.BlockPrefix.empty`, `LinearAlgebra.BlockPrefix.singleton`, `LinearAlgebra.BlockPrefix.take`, `LinearAlgebra.BlockSeq.take`, `LinearAlgebra.BlockPrefix.IsPrefixOf`, `LinearAlgebra.BlockPrefix.instCountable`
- `LinearAlgebra.BlockSeq.submodule`, `LinearAlgebra.BlockSeq.span`, `LinearAlgebra.BlockSeq.not_finite_submodule`, `LinearAlgebra.BlockSeq.mem_span_iff_existsUnique`, `LinearAlgebra.BlockSeq.supp_sum_eq_biUnion`, `Submodule.exists_blockSeq_span_subset`
- `LinearAlgebra.BlockSeq.tailAfter`, `LinearAlgebra.BlockSeq.tailAfterPrefix`, `LinearAlgebra.BlockSeq.mem_span_tailAfter_iff`, `LinearAlgebra.BlockSeq.instPreorder`, `LinearAlgebra.BlockSeq.le_iff_forall_mem_span`, `LinearAlgebra.BlockSeq.leStar`, `LinearAlgebra.BlockPrefix.leSeq`
- `LinearAlgebra.BlockSeq.instTopologicalSpace`, `LinearAlgebra.BlockSeq.instT2Space`, `LinearAlgebra.BlockSeq.instMeasurableSpace`, `LinearAlgebra.BlockSeq.instBorelSpace`, `LinearAlgebra.BlockPrefix.cylinder`, `LinearAlgebra.BlockPrefix.isClopen_cylinder`, `LinearAlgebra.BlockSeq.mem_nhds_iff_cylinder`, `LinearAlgebra.countable_of_basis`, `LinearAlgebra.BlockSeq.instSecondCountableTopology`, `LinearAlgebra.BlockSeq.instPolishSpace`, `LinearAlgebra.BlockSeq.instStandardBorelSpace`, `LinearAlgebra.BlockSeq.borel_eq_generateFrom_cylinder`
- `LinearAlgebra.exists_blockSeq_rat_witness`, `LinearAlgebra.exists_blockSeq_even_submodule_rat_witness`, `LinearAlgebra.not_antisymm_le_rat_witness`, `LinearAlgebra.exists_blockSeq_zmod3_witness`, `LinearAlgebra.not_isBlockSeq_overlap_zmod3`

**Literature-linked results**

- *theorem, exact match* — Definitions of basis coordinate supports, infinite block sequences, finite block prefixes, nonzero block spans, and tail block sequences. (13 declarations; Rosendal 2010; Gowers 2002; Todorcevic 2010)
- *theorem, close match* — Support nonemptiness, scalar invariance, subadditivity, and extremal index bounds for finitely supported coordinate expansions. (6 declarations; Rosendal 2010; Gowers 2002; Todorcevic 2010)

**Sources**: [Todorcevic 2010](https://openalex.org/W568265359), *Introduction to Ramsey Spaces*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Rosendal 2010](https://doi.org/10.1007/bf03191223), *An exact Ramsey principle for block sequences*; [Gowers 2002](https://doi.org/10.2307/3597282), *An Infinite Ramsey Theorem and Some Banach-Space Dichotomies*


### Combinatorial Diagonalization for `(p^+)`-Block Filters

`PaperLib.LinearAlgebra.BlockFilter.Diagonalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BlockFilter/Diagonalization.lean) · 15 public theorems · 4 definitions · 717 lines

This module develops diagonalization consequences for `(p^+)`-block filters over an arbitrary field `F` and an `F`-vector space `E` equipped with an `ℕ`-indexed basis `e : Module.Basis ℕ F E`:

1. **Support-prefix tails (`BlockSeq.tailAfterFinPrefix`)**: the tail `X / a` obtained by skipping all entries of `X` whose support fails to lie strictly above all blocks of `a : PaperLib.Order.FinBlockPrefix`, coinciding with `BlockSeq.tailAfterPrefix X x` when `a = x.suppPrefix` and commuting with `suppSeq`.
2. **`FIN^{[<\infty]}`-indexed diagonalization (`Filter.IsPPlusBlockFilter.exists_tailAfterFinPrefix_diag`)**: diagonalization for `(p^+)`-block filters along `FIN^{[<\infty]}`, proved via Blass's local Milliken–Taylor theorem for closed sets (`PaperLib.Ultrafilter.IsStableOrderedUnion.exists_le_analytic_ramsey`) applied to the stable ordered-union ultrafilter `supp(ℱ)`.
3. **Max-support diagonalization and spreadness (`Filter.IsPPlusBlockFilter.exists_tailAfter_max_supp_diag`, `Filter.IsPPlusBlockFilter.isSpreadBlockFilter`)**: `X / max(supp(x_n)) ≤ X_{max(supp(x_n))}` diagonalizations and spreadness for `(p^+)`-block filters.
4. **Finite-field upgrade to strong `(p^+)` (`Filter.IsPPlusBlockFilter.isStrongPBlockFilter`, `Filter.IsPPlusBlockFilter.isStrongPPlusBlockFilter`)**: when `[Finite F]`, every `(p^+)`-block filter is a strong `(p^+)`-block filter.
5. **Concrete witnesses** on `ℕ →₀ ℚ` and `ℕ →₀ ZMod 3`.

**Main declarations**

- `LinearAlgebra.BlockSeq.tailAfterFinPrefix`, `LinearAlgebra.BlockSeq.tailAfterFinPrefix_empty`, `LinearAlgebra.BlockSeq.tailAfterPrefix_eq_tailAfterFinPrefix`, `LinearAlgebra.BlockSeq.mem_span_tailAfterFinPrefix_iff`, `LinearAlgebra.BlockSeq.tailAfterFinPrefix_le`, `LinearAlgebra.BlockSeq.suppSeq_tailAfterFinPrefix`
- `Filter.IsPPlusBlockFilter.exists_tailAfterFinPrefix_diag`
- `Filter.IsPPlusBlockFilter.exists_tailAfter_max_supp_diag`
- `Filter.IsPPlusBlockFilter.isSpreadBlockFilter`
- `Filter.IsPPlusBlockFilter.isStrongPBlockFilter`, `Filter.IsPPlusBlockFilter.isStrongPPlusBlockFilter`
- `LinearAlgebra.tailAfterFinPrefix_rat_witness`, `LinearAlgebra.not_isSpreadBlockFilter_tailBlockFilter`, `LinearAlgebra.finite_blockPrefix_fiber_zmod3_witness`

**Literature-linked results**

- *theorem, close match* — Support-prefix tail operation X / a skipping entries not lying strictly above all finite blocks of a. (1 declaration; Todorcevic 2010; Rosendal 2010)
- *theorem, close match* — Diagonalization theorems for (p^+)-block filters via Milliken-Taylor ultrafilter projection, spreadness, and finite-field upgrade to strong (p^+)-block filters. (9 declarations; Todorcevic 2010; Rosendal 2010)

**Sources**: [Todorcevic 2010](https://openalex.org/W568265359), *Introduction to Ramsey Spaces*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Rosendal 2010](https://doi.org/10.1007/bf03191223), *An exact Ramsey principle for block sequences*


### Block Filters, Fullness, Support Projection, and Subspace Maximality

`PaperLib.LinearAlgebra.BlockFilter.Filter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BlockFilter/Filter.lean) · 132 public theorems · 20 definitions · 1,427 lines

This module develops block filters, coordinate-tail block filters, subspace maximality, asymptotic sets, and the support ultrafilter projection over an arbitrary field `F` and an `F`-vector space `E` equipped with an `ℕ`-indexed basis `e : Module.Basis ℕ F E`:

1. **Asymptotic sets and pairs (`LinearAlgebra.IsAsymptotic`, `LinearAlgebra.IsAsymptoticPair`, `LinearAlgebra.IsAsymptoticBelow`)**: sets in `E \ {0}` meeting every non-finitely-generated subspace (respectively every non-finitely-generated subspace inside `X.span`), and the oscillation asymptotic pair `(evenSupportOscSet e, oddSupportOscSet e)` when `2 < Cardinal.mk F`.
2. **Subspace-generated and block filters (`Filter.IsCoordSubspaceGenerated`, `Filter.IsSubspaceGenerated`, `Filter.IsCoordBlockFilter`, `Filter.IsBlockFilter`, `Filter.IsBlockDense`)**: coordinate-tail and full finite-codimension bases, tail invariance (`tailAfter_span_mem`, `tailAfterPrefix_span_mem`), downward directedness (`exists_le_inter`), and the combinatorial hierarchy (`IsFullBlockFilter`, `IsPBlockFilter`, `IsSpreadBlockFilter`, `IsStrongPBlockFilter`, `IsPPlusBlockFilter`, `IsStrongPPlusBlockFilter`, together with coordinate-tail versions `IsFullCoordBlockFilter`, `IsPCoordBlockFilter`, `IsPPlusCoordBlockFilter`, and the automatic equivalence `isFullCoordBlockFilter_iff_isFullBlockFilter`).
3. **Support projection (`Filter.suppFilter`, `IsFullBlockFilter.exists_ultrafilter_suppFilter`, `IsPPlusBlockFilter.exists_ultrafilter_suppFilter`)**: support-projection theorem (Smythe 2018 `[MR3864398]`, Theorem 6.3) showing that every full block filter projects via `suppFinNat` to an ordered-union ultrafilter on `PaperLib.Order.FinNat`, and every `(p^+)`-block filter projects to a stable ordered-union ultrafilter.
4. **Subspace maximality, asymptotic characterization, and non-ultrafilter theorem**:
- `Filter.IsSubspaceMaximal` and the 3-way equivalence `Filter.isSubspaceMaximal_tfae`.
- `Filter.IsFullBlockFilter.isSubspaceMaximal` and `Filter.isFullBlockFilter_iff_asymptotic`.
- `Filter.IsBlockFilter.not_forall_mem_or_compl_mem`: no block filter (or coordinate-tail block filter) is an ultrafilter when `2 < Cardinal.mk F`.
5. **Explicit witness under standard Lean axioms (`Filter.tailBlockFilter`)**: the coordinate-tail filter generated by `{((BlockSeq.basisSeq e).tailAfter n).span | n : ℕ}` satisfies `IsCoordBlockFilter` and `IsPCoordBlockFilter`, fails `IsFullCoordBlockFilter`, and separates `IsCoordBlockFilter` from `IsBlockFilter` (`¬ IsBlockFilter e (tailBlockFilter e)`).

**Main declarations**

- `LinearAlgebra.IsAsymptotic`, `LinearAlgebra.IsAsymptoticPair`, `LinearAlgebra.IsAsymptoticBelow`
- `Filter.IsCoordSubspaceGenerated`, `Filter.IsSubspaceGenerated`, `Filter.IsCoordBlockFilter`, `Filter.IsBlockFilter`, `Filter.IsBlockFilter.isCoordBlockFilter`, `Filter.IsBlockFilter.isSubspaceGenerated`, `Filter.IsBlockFilter.compl_singleton_zero_mem`, `Filter.IsBlockFilter.tailAfter_span_mem`, `Filter.IsBlockFilter.tailAfterPrefix_span_mem`, `Filter.IsBlockFilter.exists_le_inter`
- `Filter.IsBlockDense`, `Filter.isBlockDense_iff_exists_blockSeq`, `Filter.IsFullCoordBlockFilter`, `Filter.IsFullBlockFilter`, `Filter.isFullCoordBlockFilter_iff_isFullBlockFilter`, `Filter.IsPCoordBlockFilter`, `Filter.IsPBlockFilter`, `Filter.IsSpreadBlockFilter`, `Filter.IsStrongPBlockFilter`, `Filter.IsPPlusCoordBlockFilter`, `Filter.IsPPlusBlockFilter`, `Filter.IsStrongPPlusBlockFilter`, `Filter.IsStrongPBlockFilter.isPBlockFilter`
- `Filter.suppFilter`, `Filter.mem_suppFilter_iff`, `Filter.IsBlockFilter.mem_suppFilter_iff`, `Filter.IsFullBlockFilter.exists_ultrafilter_suppFilter`, `Filter.IsPPlusBlockFilter.exists_ultrafilter_suppFilter`
- `Filter.IsSubspaceMaximal`, `Filter.isSubspaceMaximal_tfae`, `Filter.IsFullBlockFilter.isSubspaceMaximal`, `Filter.isFullBlockFilter_iff_asymptotic`, `Filter.IsBlockFilter.not_forall_mem_or_compl_mem`
- `Filter.tailBlockFilter`, `Filter.isCoordBlockFilter_tailBlockFilter`, `Filter.isPCoordBlockFilter_tailBlockFilter`, `Filter.not_isFullCoordBlockFilter_tailBlockFilter`, `Filter.not_isBlockFilter_tailBlockFilter`

**Literature-linked results**

- *theorem, close match* — Definitions of asymptotic subsets, subspace-generated and block filters, combinatorial Ramsey/selective block-filter classes, support filter projection, and canonical coordinate-tail filter. (17 declarations; Todorcevic 2010; Rosendal 2010; Gowers 2002)
- *theorem, close match* — Asymptotic-pair theorem for even and odd support-oscillation sets when |F| > 2 and basic filter generation properties. (6 declarations; Laflamme, Nguyen Van Thé, Pouzet & Sauer 2010; Rosendal 2010; Todorcevic 2010)

**Sources**: [Todorcevic 2010](https://openalex.org/W568265359), *Introduction to Ramsey Spaces*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Rosendal 2010](https://doi.org/10.1007/bf03191223), *An exact Ramsey principle for block sequences*; [Gowers 2002](https://doi.org/10.2307/3597282), *An Infinite Ramsey Theorem and Some Banach-Space Dichotomies*; [Laflamme, Nguyen Van Thé, Pouzet & Sauer 2010](https://doi.org/10.1016/j.jcta.2009.10.007), *Partitions and indivisibility properties of countable dimensional vector spaces*


### Asymptotic Games, Restricted Gowers Games, Trees, and Strategic Block Filters

`PaperLib.LinearAlgebra.BlockFilter.Game` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BlockFilter/Game.lean) · 87 public theorems · 29 definitions · 1,424 lines

This module formalizes the infinite block-sequence games (`F[X]`, `G[X]`, and `G_ℱ[X]`), prefix-closed trees and closed branch sets, strategic and `+`-strategic block filters, and game characterizations of strong `(p)`-filters over an arbitrary field `F` and an `F`-vector space `E` equipped with an `ℕ`-indexed basis `e : Module.Basis ℕ F E`:

1. **Prefix extensions and trees (`BlockPrefix.ltVec`, `BlockPrefix.snoc`, `BlockPrefix.dropLast`, `IsPrefixTree`, `treeBranches`)**: one-step extensions `BlockPrefix.snoc`, prefix-closed trees `IsPrefixTree T`, and closed (Borel measurable, and under `[Countable F]` analytic) branch sets `treeBranches T`.
2. **Asymptotic game `F[X]`**: Player I strategies (`AsympOutcomeI`, `AsympIPlaysOutOf`, `HasAsympStratOutOf`), Player II strategies (`IsAsympStratII`, `asympOutcomeII`, `IsAsympOutcomeII`, `HasAsympStratIntoII`), and mutual exclusivity (`not_hasAsympStratIntoII_of_hasAsympStratOutOf`).
3. **Gowers game `G[X]` and restricted Gowers game `G_ℱ[X]`**: unified over an allowed move predicate `P : BlockSeq e → Prop` (`IsLegalGowersPlayI`, `IsGowersStratIOn`, `IsGowersStratI`, `IsGowersOutcomeI`, `IsGowersStratII`, `IsGowersOutcomeII`, `gowersOutcomeII`), reduction from `F[X]` (`asympToGowersStrat`), joint play (`exists_isGowersOutcomeI_and_isGowersOutcomeII`), and mutual exclusivity with `HasAsympStratOutOf`.
4. **Strategic filters and restricted-game characterizations**: `Filter.IsStrategicBlockFilter`, `Filter.IsPlusStrategicBlockFilter`, `Filter.IsPlusStrategicBlockFilter.isStrategicBlockFilter`, `Filter.isStrongPBlockFilter_iff_restrGowersStratI`, `Filter.IsStrongPBlockFilter.exists_asympOutcomeI_mem`, `LinearAlgebra.exists_dense_tree_subset_restrGowersOutcomesII`, and `LinearAlgebra.hasAsympStratIntoII_treeBranches_of_dense`.
5. **Concrete witnesses on `ℕ →₀ ℚ`**.

**Main declarations**

- `LinearAlgebra.BlockPrefix.ltVec`, `LinearAlgebra.BlockPrefix.snoc`, `LinearAlgebra.BlockPrefix.dropLast`, `LinearAlgebra.IsPrefixTree`, `LinearAlgebra.treeBranches`, `LinearAlgebra.isClosed_treeBranches`, `LinearAlgebra.analyticSet_treeBranches`
- `LinearAlgebra.AsympOutcomeI`, `LinearAlgebra.AsympIPlaysOutOf`, `LinearAlgebra.HasAsympStratOutOf`, `LinearAlgebra.IsAsympStratII`, `LinearAlgebra.asympOutcomeII`, `LinearAlgebra.IsAsympOutcomeII`, `LinearAlgebra.HasAsympStratIntoII`, `LinearAlgebra.not_hasAsympStratIntoII_of_hasAsympStratOutOf`
- `LinearAlgebra.IsLegalGowersPlayI`, `LinearAlgebra.IsGowersStratIOn`, `LinearAlgebra.IsGowersStratI`, `LinearAlgebra.IsGowersOutcomeI`, `LinearAlgebra.IsGowersStratII`, `LinearAlgebra.IsGowersOutcomeII`, `LinearAlgebra.asympToGowersStrat`, `LinearAlgebra.exists_isGowersOutcomeI_and_isGowersOutcomeII`, `LinearAlgebra.not_gowersStratII_into_of_hasAsympStratOutOf`
- `Filter.IsStrategicBlockFilter`, `Filter.IsPlusStrategicBlockFilter`, `Filter.IsPlusStrategicBlockFilter.isStrategicBlockFilter`, `Filter.isStrongPBlockFilter_iff_restrGowersStratI`, `Filter.IsStrongPBlockFilter.exists_asympOutcomeI_mem`
- `LinearAlgebra.exists_dense_tree_subset_restrGowersOutcomesII`, `LinearAlgebra.hasAsympStratIntoII_treeBranches_of_dense`
- `LinearAlgebra.treeBranches_even_rat_witness`, `LinearAlgebra.asympGame_rat_witness`, `LinearAlgebra.gowersStratII_rat_witness`

**Literature-linked results**

- *theorem, exact match* — Definitions of block-prefix trees and branch sets, Player I/II strategies and outcomes in the asymptotic game F[X] and (restricted) Gowers games G[X], and strategy reduction from F[X] to G[X]. (15 declarations; Gowers 2002; Rosendal 2009; Rosendal 2010)
- *theorem, exact match* — Prefix-tree manipulation identities and closedness and Borel measurability of infinite branch sets in BlockSeq e. (5 declarations; Gowers 2002; Rosendal 2009)

**Sources**: [Todorcevic 2010](https://openalex.org/W568265359), *Introduction to Ramsey Spaces*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Gowers 2002](https://doi.org/10.2307/3597282), *An Infinite Ramsey Theorem and Some Banach-Space Dichotomies*; [Rosendal 2009](https://doi.org/10.5802/aif.2467), *Infinite asymptotic games*; [Rosendal 2010](https://doi.org/10.1007/bf03191223), *An exact Ramsey principle for block sequences*


### Coordinate Oscillation and Asymptotic Pairs on Block Subspaces

`PaperLib.LinearAlgebra.BlockFilter.Oscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BlockFilter/Oscillation.lean) · 64 public theorems · 9 definitions · 994 lines

This module develops coordinate oscillation invariants with respect to an `ℕ`-indexed basis `e : Module.Basis ℕ F E` over a field `F`, proves the oscillation thickness theorem of Laflamme--Nguyen Van Thé--Pouzet--Sauer [MR2737185] on `supportOsc` and existence of nonzero-scalar-invariant asymptotic pairs when `2 < Cardinal.mk F`, and contrasts this with index-adjacent oscillation `literalOsc` and field-size sharpness over `ZMod 2`:

1. **Thick sets of natural numbers (`Set.IsThickNat`) and field-size characterization**: `Set.IsThickNat S` (`∀ n, ∃ a, Set.Ico a (a + n) ⊆ S`), `Set.exists_even_odd_of_isThickNat`, and the equivalence `two_lt_cardinal_iff_exists_ne_zero_ne_one` (`(2 : Cardinal) < #F ↔ ∃ c : F, c ≠ 0 ∧ c ≠ 1`).
2. **Literal vs support oscillation (`literalOsc`, `supportOsc`, `firstCoeff`, `lastCoeff`)**:
- `literalOsc e v`: index-adjacent count `|{i ∈ supp e v | e.repr v i ≠ e.repr v (i + 1)}|`.
- `supportOsc e v`: the support-adjacent count of coefficient changes along the strictly increasing enumeration `(supp e v).sort (· ≤ ·)`.
- Zero evaluation (`literalOsc_zero`, `supportOsc_zero`), nonzero-scalar invariance (`literalOsc_smul`, `supportOsc_smul`), and block-concatenation additivity (`supportOsc_add_of_supp_lt`, `supportOsc_sum_range`).
3. **Oscillation thickness (`supportOsc_thick_on_infinite_submodule`)**: whenever `2 < Cardinal.mk F` (equivalently `∃ c : F, c ≠ 0 ∧ c ≠ 1`) and `V : Submodule F E` satisfies `¬ Module.Finite F V`, the image `supportOsc e '' ((V : Set E) \ {0})` contains arbitrarily long contiguous intervals (`supportOsc_thick_on_infinite_submodule`, `isThickNat_image_supportOsc`).
4. **Asymptotic pair (`evenSupportOscSet`, `oddSupportOscSet`)**: disjointness, nonzero-scalar invariance, and nontrivial intersection with `(V : Set E) \ {0}` for every non-finitely-generated submodule `V`.
5. **Separation and sharpness witnesses**:
- `not_even_odd_asymptotic_literalOsc`: on `V = span {e (4 * n) + e (4 * n + 2)}` in `ℕ →₀ F`, `¬ Module.Finite F V` while `literalOsc` is everywhere even on `V \ {0}` and fails thickness.
- `supportOsc_eq_zero_of_card_two` and `oddSupportOscSet_eq_empty_of_card_two`: when `Cardinal.mk F ≤ 2` (in particular over `ZMod 2`), `supportOsc e v = 0` for all `v` and `oddSupportOscSet e = ∅`.
- `exists_supportOsc_zmod3_witness`: positive witness over `ZMod 3`.

**Main declarations**

- `Set.IsThickNat`, `Set.isThickNat_def`, `Set.isThickNat_iff`, `Set.exists_even_odd_of_isThickNat`
- `LinearAlgebra.two_lt_cardinal_iff_exists_ne_zero_ne_one`
- `LinearAlgebra.literalOsc`, `LinearAlgebra.literalOsc_def`, `LinearAlgebra.literalOsc_zero`, `LinearAlgebra.literalOsc_smul`
- `LinearAlgebra.firstCoeff`, `LinearAlgebra.lastCoeff`, `LinearAlgebra.supportOsc`, `LinearAlgebra.supportOsc_def`, `LinearAlgebra.supportOsc_zero`, `LinearAlgebra.supportOsc_smul`, `LinearAlgebra.supportOsc_add_of_supp_lt`, `LinearAlgebra.supportOsc_sum_range`
- `LinearAlgebra.supportOsc_thick_on_infinite_submodule`, `LinearAlgebra.isThickNat_image_supportOsc`
- `LinearAlgebra.evenSupportOscSet`, `LinearAlgebra.oddSupportOscSet`, `LinearAlgebra.disjoint_evenSupportOscSet_oddSupportOscSet`, `LinearAlgebra.smul_mem_evenSupportOscSet_iff`, `LinearAlgebra.smul_mem_oddSupportOscSet_iff`, `LinearAlgebra.exists_mem_evenSupportOscSet_of_not_finite`, `LinearAlgebra.exists_mem_oddSupportOscSet_of_not_finite`
- `LinearAlgebra.not_even_odd_asymptotic_literalOsc`, `LinearAlgebra.supportOsc_eq_zero_of_card_two`, `LinearAlgebra.oddSupportOscSet_eq_empty_of_card_two`, `LinearAlgebra.exists_supportOsc_zmod3_witness`

**Literature-linked results**

- *theorem, exact match* — Definitions of thick subsets of ℕ, index-adjacent literal oscillation, support-ordered coefficient oscillation, and even/odd support-oscillation sets. (7 declarations; Laflamme, Nguyen Van Thé, Pouzet & Sauer 2010; Gowers 2002)
- *theorem, exact match* — Parity richness of thick sets, cardinal characterization #F > 2, and nonzero-scalar invariance of coordinate oscillation invariants. (8 declarations; Laflamme, Nguyen Van Thé, Pouzet & Sauer 2010)

**Sources**: [Todorcevic 2010](https://openalex.org/W568265359), *Introduction to Ramsey Spaces*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Laflamme, Nguyen Van Thé, Pouzet & Sauer 2010](https://doi.org/10.1016/j.jcta.2009.10.007), *Partitions and indivisibility properties of countable dimensional vector spaces*; [Gowers 2002](https://doi.org/10.2307/3597282), *An Infinite Ramsey Theorem and Some Banach-Space Dichotomies*


### Local Rosendal Dichotomy for `(p)`- and `(p^+)`-Block Filters

`PaperLib.LinearAlgebra.BlockFilter.Rosendal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BlockFilter/Rosendal.lean) · 10 public theorems · 17 definitions · 1,259 lines

This module proves Rosendal's local dichotomy for analytic subsets of `BlockSeq e` over any countable field `F` and `F`-vector space `E` equipped with an `ℕ`-indexed basis `e : Module.Basis ℕ F E`, using only the standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Closedness and analyticity of subordinate downsets (`LinearAlgebra.isClosed_le_blockSeq`, `LinearAlgebra.measurableSet_le_blockSeq`, `LinearAlgebra.analyticSet_le_blockSeq`)**: for every `X₀ : BlockSeq e`, the downset `{Y : BlockSeq e | Y ≤ X₀}` is closed, Borel measurable, and under `[Countable F]` analytic in `BlockSeq e`.
2. **Local Rosendal dichotomy for `(p^+)`-block filters (`Filter.IsPPlusBlockFilter.local_rosendal_below`, `Filter.IsPPlusBlockFilter.local_rosendal`)**: for any `(p^+)`-block filter `ℱ`, any `X₀ : BlockSeq e` with `X₀.span ∈ ℱ`, and any analytic set `𝔸 : Set (BlockSeq e)`, there exists `X ≤ X₀` with `X.span ∈ ℱ` such that either Player I has a strategy in `F[X]` to play out of `𝔸` or Player II has a strategy in `G[X]` to play into `𝔸`.
3. **Restricted local Rosendal dichotomy for `(p)`-block filters (`Filter.IsPBlockFilter.restr_local_rosendal_below`, `Filter.IsPBlockFilter.restr_local_rosendal`)**: for any `(p)`-block filter `ℱ`, any `X₀ : BlockSeq e` with `X₀.span ∈ ℱ`, and any analytic set `𝔸 : Set (BlockSeq e)`, there exists `X ≤ X₀` with `X.span ∈ ℱ` such that either Player I has a strategy in `F[X]` to play out of `𝔸` or Player II has a strategy in `G_ℱ[X]` to play into `𝔸`.
4. **Base-case and concrete witnesses on `ℕ →₀ ℚ`** (`Filter.local_rosendal_empty_witness`, `LinearAlgebra.rosendal_even_tree_rat_witness`, `Filter.not_isPBlockFilter_tailBlockFilter`).

**Main declarations**

- `LinearAlgebra.isClosed_le_blockSeq`, `LinearAlgebra.measurableSet_le_blockSeq`, `LinearAlgebra.analyticSet_le_blockSeq`
- `Filter.IsPPlusBlockFilter.local_rosendal_below`, `Filter.IsPPlusBlockFilter.local_rosendal`
- `Filter.IsPBlockFilter.restr_local_rosendal_below`, `Filter.IsPBlockFilter.restr_local_rosendal`
- `Filter.local_rosendal_empty_witness`, `LinearAlgebra.rosendal_even_tree_rat_witness`, `Filter.not_isPBlockFilter_tailBlockFilter`

**Literature-linked results**

- *theorem, exact match* — Closedness/analyticity of block-sequence downsets and local and restricted local Rosendal determinacy dichotomies for analytic subsets of BlockSeq e. (8 declarations; Rosendal 2009; Rosendal 2010; Gowers 2002)

**Sources**: [Todorcevic 2010](https://openalex.org/W568265359), *Introduction to Ramsey Spaces*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Rosendal 2009](https://doi.org/10.5802/aif.2467), *Infinite asymptotic games*; [Rosendal 2010](https://doi.org/10.1007/bf03191223), *An exact Ramsey principle for block sequences*; [Gowers 2002](https://doi.org/10.2307/3597282), *An Infinite Ramsey Theorem and Some Banach-Space Dichotomies*


### Support Projection from Vector-Space Block Sequences to $\mathrm{FIN}^{[\infty]}$

`PaperLib.LinearAlgebra.BlockFilter.Support` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/BlockFilter/Support.lean) · 42 public theorems · 5 definitions · 698 lines

This module formalizes the coordinate-support projection from vector-space block sequences (`LinearAlgebra.BlockSeq e`) and prefixes (`LinearAlgebra.BlockPrefix e`) over an arbitrary field `F` and `F`-vector space `E` with an `ℕ`-indexed basis `e : Module.Basis ℕ F E` to finite-subset block sequences (`PaperLib.Order.FinBlockSeq`) and prefixes (`PaperLib.Order.FinBlockPrefix`):

1. **Support elements (`suppFinNat`, `suppFinNatOfNeZero`)**: maps a nonzero vector `v : {w : E // w ≠ 0}` to `⟨supp e v.1, ...⟩ : PaperLib.Order.FinNat`, preserving nonzero scalar multiplication and negation.
2. **Support maps (`BlockPrefix.suppPrefix`, `BlockSeq.suppSeq`)**: entrywise coordinate-support maps `x ↦ x.toList.map (supp e)` and `X ↦ (n ↦ supp e (X n))`, commuting with `basisSeq`, `take`, `tailAfter`, and `tailAfterPrefix`.
3. **Span, order, continuity, and measurability**: exact span image characterization `BlockSeq.suppSeq_span_eq`, monotonicity under `≤` (`BlockSeq.le_imp_suppSeq_le`) and `leStar` (`BlockSeq.leStar_imp_suppSeq_leStar`), continuity (`BlockSeq.continuous_suppSeq`), and Borel measurability (`BlockSeq.measurable_suppSeq`) for arbitrary fields `F`.
4. **Support projection lifting (`BlockSeq.exists_le_and_suppSeq_eq`, `BlockSeq.exists_leStar_and_suppSeq_eq`)**: forcing-projection lifting lemma showing that both `≤`-subordinate and `leStar`-subordinate sequences in `PaperLib.Order.FinBlockSeq` lift to `BlockSeq e`.
5. **Concrete witnesses on `ℕ →₀ ℚ`**: positive lifting witnesses for `PaperLib.Order.FinBlockSeq.evens` and `PaperLib.Order.FinBlockSeq.pairSum`, a positive `leStar` lifting witness along shrinking tails, and a negative non-lifting witness when `¬ (A ≤ X.suppSeq)`.

**Main declarations**

- `LinearAlgebra.suppFinNat`, `LinearAlgebra.suppFinNatOfNeZero`, `LinearAlgebra.suppFinNat_smul`, `LinearAlgebra.suppFinNat_basis`
- `LinearAlgebra.BlockPrefix.suppPrefix`, `LinearAlgebra.BlockPrefix.suppPrefix_empty`, `LinearAlgebra.BlockPrefix.suppPrefix_singleton`, `LinearAlgebra.BlockPrefix.suppPrefix_length`, `LinearAlgebra.BlockPrefix.IsPrefixOf.suppPrefix`
- `LinearAlgebra.BlockSeq.suppSeq`, `LinearAlgebra.BlockSeq.suppSeq_apply`, `LinearAlgebra.BlockSeq.suppSeq_blockFinNat`, `LinearAlgebra.BlockSeq.suppSeq_basisSeq`, `LinearAlgebra.BlockSeq.suppSeq_take`, `LinearAlgebra.BlockSeq.suppSeq_tailAfter`, `LinearAlgebra.BlockSeq.suppSeq_tailAfterPrefix`
- `LinearAlgebra.BlockSeq.suppSeq_span_eq`, `LinearAlgebra.BlockSeq.suppSeq_span_eq_image`, `LinearAlgebra.BlockSeq.le_imp_suppSeq_le`, `LinearAlgebra.BlockSeq.leStar_imp_suppSeq_leStar`, `LinearAlgebra.BlockSeq.leStar_iff_eventually_mem_span`
- `LinearAlgebra.BlockSeq.continuous_suppSeq`, `LinearAlgebra.BlockSeq.measurable_suppSeq`
- `LinearAlgebra.BlockSeq.exists_le_and_suppSeq_eq`, `LinearAlgebra.BlockSeq.exists_leStar_and_suppSeq_eq`
- `LinearAlgebra.exists_lift_evens_and_pairSum_rat_witness`, `LinearAlgebra.exists_lift_leStar_evens_tailAfter_rat_witness`, `LinearAlgebra.not_exists_le_and_suppSeq_eq_rat_witness`

**Literature-linked results**

- *theorem, close match* — Coordinate-support maps from nonzero vectors, block prefixes, and infinite block sequences into FIN, FIN^[&lt;∞], and FIN^[∞]. (4 declarations; Todorcevic 2010; Rosendal 2010)
- *theorem, close match* — Scalar invariance and block-order preservation of the coordinate-support projection onto FIN^[∞]. (7 declarations; Todorcevic 2010; Rosendal 2010)

**Sources**: [Todorcevic 2010](https://openalex.org/W568265359), *Introduction to Ramsey Spaces*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Rosendal 2010](https://doi.org/10.1007/bf03191223), *An exact Ramsey principle for block sequences*


