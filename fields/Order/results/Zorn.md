# Zorn

Area `PaperLib.Order.Zorn` of DeepMind's PaperLib: 5 modules, 308 public theorems, 100 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BourbakiWittBrezisBrowder/BourbakiBrezisEkeland` | 51 | Bourbaki–Witt Fixed Points, Choice Equivalences, Brézis–Browder Ordering, and Ekeland |
| `BourbakiWittTukey/BourbakiWittEquiv` | 50 | Bourbaki–Witt, Pataraia, Hausdorff, Kuratowski, and Teichmüller–Tukey |
| `PataraiaMarkowskyBrondsted/PataraiaMarkowskyEkeland` | 83 | Teichmüller–Tukey, Constructive Pataraia, Iwamura–Markowsky, and Brøndsted–Ekeland Principles |
| `TarskiBourbakiHartogsAC/BourbakiWittZornHartogsComparabilityEquiv` | 45 | Bourbaki–Witt Towers, Hartogs's Theorem, and Choice Equivalences |
| `TeichmullerTukeyKuratowski/TeichmullerTukeyFiniteCharacterTarskiAC` | 79 | Teichmüller–Tukey Lemma, Finite Character, Kneser Chains, Hartogs Numbers, and AC Equivalences |

### Bourbaki–Witt Fixed Points, Choice Equivalences, Brézis–Browder Ordering, and Ekeland

`PaperLib.Order.Zorn.BourbakiWittBrezisBrowder.BourbakiBrezisEkeland` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Zorn/BourbakiWittBrezisBrowder/BourbakiBrezisEkeland.lean) · 51 public theorems · 6 definitions · 1,247 lines

This module develops four interconnected pillars of order-theoretic fixed-point and variational theory in a unified, universe-polymorphic setting under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Bourbaki–Witt Fixed-Point Theorem via Extremal Towers**: Using `ChainCompletePartialOrder` and the minimal admissible tower `ChainCompletePartialOrder.bot a f`, we prove zero-axiom constructive admissibility (`tower_isAdmissible`), minimality (`tower_subset_of_admissible`), splitting (`tower_splitting_of_em`), extreme-point characterization (`tower_isExtremePt_of_em`, `mem_tower_iff_isExtremePt_of_em`), chain totality (`tower_isChain_of_em`), strict well-foundedness (`tower_wellFounded_of_em`), and fixed-point theorems parameterized explicitly by propositional excluded middle `(hEM : ∀ p : Prop, p ∨ ¬ p)` with zero Lean axioms, then instantiate them classically and transfer to `Order.IsChainComplete`.
2. **Choice Equivalence Web**: Universe-polymorphic formulations of Zorn's maximal principle, Hausdorff's chain principle, the Teichmüller–Tukey finite-character principle, and Kuratowski's union principle, together with direct cyclic implications, the Bourbaki–Witt plus choice derivation `bourbakiWitt_choice_to_hausdorff`, TFAE webs, and pairwise equivalences.
3. **Brézis–Browder Countable-Selection Ordering Principle**: Explicit `Nat.rec` greedy sequence selection (`brezisBrowder_monotoneEntropy_greedySeq`), sharp chain-bounded stabilization and maximal-element theorems for monotone and antitone real-valued functionals.
4. **Ekeland's Variational Principle via the Bishop–Phelps Partial Order**: Non-orphan reducible partial order `bishopPhelpsPartialOrder`, Cauchy and limit-upper-bound theory for `≤_{BP}`-monotone sequences under completeness and lower semicontinuity, and direct derivations of the local and two-parameter Ekeland principles from Brézis–Browder (reusing `TauCeti.Topology.MetricSpace.Ekeland` for the global principle).

**Main definitions**

- `PaperLib.Order.Zorn.ZornMaximalPrinciple`: universe-polymorphic Zorn maximal principle.
- `PaperLib.Order.Zorn.HausdorffChainPrinciple`: universe-polymorphic Hausdorff chain principle.
- `PaperLib.Order.Zorn.TukeyFiniteCharacterPrinciple`: universe-polymorphic Teichmüller–Tukey finite-character principle.
- `PaperLib.Order.Zorn.KuratowskiUnionPrinciple`: universe-polymorphic Kuratowski union principle.
- `PaperLib.Order.Zorn.bishopPhelpsPartialOrder`: reducible Bishop–Phelps partial order on a metric space induced by `φ : X → ℝ` and slope `c > 0`.

**Main results**

- `PaperLib.Order.Zorn.tower_isAdmissible`, `PaperLib.Order.Zorn.tower_subset_of_admissible`, `PaperLib.Order.Zorn.tower_mem_map_of_mem`, `PaperLib.Order.Zorn.tower_splitting_of_em`, `PaperLib.Order.Zorn.tower_isExtremePt_of_em`, `PaperLib.Order.Zorn.mem_tower_iff_isExtremePt_of_em`, `PaperLib.Order.Zorn.tower_isChain_of_em`, `PaperLib.Order.Zorn.tower_wellFounded_of_em`, `PaperLib.Order.Zorn.bourbakiWitt_inflationaryChainComplete_fix_above_of_em`, `PaperLib.Order.Zorn.bourbakiWitt_inflationaryChainComplete_fix_of_em`, `PaperLib.Order.Zorn.bourbakiWitt_monotone_leastFixedPoint_of_em`: zero-axiom Bourbaki–Witt tower and fixed-point theorems parameterized by explicit excluded middle `hEM`.
- `PaperLib.Order.Zorn.tower_wellFounded`, `PaperLib.Order.Zorn.bourbakiWitt_inflationaryChainComplete_fix_above`, `PaperLib.Order.Zorn.bourbakiWitt_monotone_leastFixedPoint`, `PaperLib.Order.Zorn.bourbakiWitt_isChainComplete_fix_above`, `PaperLib.Order.Zorn.bourbakiWitt_isChainComplete_fix`, `PaperLib.Order.Zorn.bourbakiWitt_isChainComplete_monotone_leastFixedPoint`: classical and `Order.IsChainComplete` Bourbaki–Witt fixed-point theorems.
- `PaperLib.Order.Zorn.isOfFiniteCharacter_isChain`, `PaperLib.Order.Zorn.hausdorff_to_zorn`, `PaperLib.Order.Zorn.zorn_to_tukey`, `PaperLib.Order.Zorn.tukey_to_hausdorff`, `PaperLib.Order.Zorn.bourbakiWitt_choice_to_hausdorff`, `PaperLib.Order.Zorn.hausdorff_to_kuratowski`, `PaperLib.Order.Zorn.kuratowski_to_hausdorff`, `PaperLib.Order.Zorn.zorn_hausdorff_tukey_tfae`, `PaperLib.Order.Zorn.zorn_hausdorff_tukey_kuratowski_tfae`: equivalence web of choice principles.
- `PaperLib.Order.Zorn.brezisBrowder_monotoneEntropy_greedySeq`, `PaperLib.Order.Zorn.brezisBrowder_monotoneEntropy_stabilizes_sharp`, `PaperLib.Order.Zorn.brezisBrowder_monotoneEntropy_stabilizes`, `PaperLib.Order.Zorn.brezisBrowder_antitoneEntropy_stabilizes_sharp`, `PaperLib.Order.Zorn.brezisBrowder_antitoneEntropy_stabilizes`, `PaperLib.Order.Zorn.brezisBrowder_monotoneEntropy_maximalElem_sharp`, `PaperLib.Order.Zorn.brezisBrowder_monotoneEntropy_maximalElem`, `PaperLib.Order.Zorn.brezisBrowder_monotoneEntropy_maximalElem_range`, `PaperLib.Order.Zorn.brezisBrowder_antitoneEntropy_maximalElem_sharp`, `PaperLib.Order.Zorn.brezisBrowder_antitoneEntropy_maximalElem`, `PaperLib.Order.Zorn.brezisBrowder_antitoneEntropy_maximalElem_range`: Brézis–Browder stabilization and maximal-element principles.
- `PaperLib.Order.Zorn.bishopPhelpsPartialOrder_le_iff`, `PaperLib.Order.Zorn.bishopPhelpsPartialOrder_lt_iff`, `PaperLib.Order.Zorn.bishopPhelps_neg_strictMono`, `PaperLib.Order.Zorn.bishopPhelps_monotone_cauchySeq`, `PaperLib.Order.Zorn.bishopPhelps_monotone_tendsto_and_le`, `PaperLib.Order.Zorn.ekelandVariational_of_brezisBrowder_local`, `PaperLib.Order.Zorn.ekelandTwoParam_of_brezisBrowder`: Bishop–Phelps order API and local and two-parameter Ekeland variational principles derived from Brézis–Browder.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Bourbaki–Witt, Pataraia, Hausdorff, Kuratowski, and Teichmüller–Tukey

`PaperLib.Order.Zorn.BourbakiWittTukey.BourbakiWittEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Zorn/BourbakiWittTukey/BourbakiWittEquiv.lean) · 50 public theorems · 6 definitions · 991 lines

This module develops the order-theoretic fixed-point and maximality hierarchy on chain-complete and directed-complete partial orders, uniting four core themes under standard Lean axioms:

1. **Bourbaki–Witt Fixed-Point Theorem via Extremal Towers**: For any progressive self-map `f : P → P` (`∀ x, x ≤ f x`) on a `ChainCompletePartialOrder P` with basepoint `a : P`, we prove admissibility of Mathlib's minimal admissible tower `ChainCompletePartialOrder.bot a f` completely axiom-free. Parameterizing by propositional excluded middle (`hEM : ∀ p : Prop, p ∨ ¬ p`) yields zero-axiom (`[]`) proofs that `ChainCompletePartialOrder.bot a f` is a well-founded chain (`extremalTower_isChain_of_em`, `wellFounded_extremalTower_of_em`), giving the Bourbaki–Witt fixed-point theorem (`bourbakiWitt_progressive_fixedPoint_of_em`) and its monotone least-fixed-point refinement (`bourbakiWitt_monotone_leastFixedPoint_of_em`) without the Axiom of Choice (`Classical.choice`), alongside their `Classical.em`-instantiated counterparts under standard Lean axioms.
2. **Pataraia's Constructive Fixed-Point Theorem on DCPOs**: On any `[CompletePartialOrder P]`, both the common monotone inflationary fixed-point theorem (`pataraia_dcpo_common_fixedPoint`) and the least fixed-point theorem (`pataraia_dcpo_leastFixedPoint`) are proved purely intuitionistically (`[propext]` only, zero `Classical.choice` and zero `Quot.sound`), alongside their abstract directed-complete poset formulations (`pataraia_isDirectedComplete_*`, which choose suprema from existential LUB hypotheses via `Classical.choice`).
3. **Mutual Equivalence Web (Zorn, Hausdorff, Kuratowski, Teichmüller–Tukey)**: At a fixed universe `u`, we formalize `ZornPrinciple.{u}`, `HausdorffMaximalPrinciple.{u}`, `KuratowskiChainPrinciple.{u}`, and `TeichmullerTukeyPrinciple.{u}` and prove the direct cyclic implications without bypassing the antecedent, together with the derivation `bourbakiWitt_to_hausdorffMaximal` from Bourbaki–Witt plus choice, unconditional maximality theorems, and `zorn_hausdorff_kuratowski_tukey_equiv`.
4. **Non-Vacuity and Sharpness Witnesses**: Concrete witnesses on `Set ℕ` and `ℕ` exhibiting Bourbaki–Witt and Pataraia fixed points (both on `CompletePartialOrder` and via existential directed-completeness), failure of Bourbaki–Witt on non-chain-complete `ℕ`, finite character of `IsChain`, and failure of finite character for `{s : Set ℕ | s.Infinite}`.

**Public declarations** (extracted from source; the module docstring lists none)

`extremalTower_isAdmissible`, `extremalTower_subset_of_admissible`, `extremalTower_isChain_of_em`, `extremalTower_isChain`, `wellFounded_extremalTower_of_em`, `wellFounded_extremalTower`, `bourbakiWitt_progressive_fixedPoint_of_em`, `bourbakiWitt_progressive_fixedPoint`, `bourbakiWitt_progressive_fixedPoint_inhabited_of_em`, `bourbakiWitt_progressive_fixedPoint_inhabited`, `bourbakiWitt_monotone_leastFixedPoint_of_em`, `bourbakiWitt_monotone_leastFixedPoint`, `pataraiaGreatestMap`, `pataraiaGreatestMap_apply`, `le_pataraiaGreatestMap`, `le_pataraiaGreatestMap_of_progressive`, `pataraia_dcpo_common_fixedPoint`, `pataraia_dcpo_leastFixedPoint`, `pataraia_isDirectedComplete_common_fixedPoint`, `pataraia_isDirectedComplete_leastFixedPoint`, `ZornPrinciple`, `zornPrinciple_def`, `zornPrinciple_iff`, `HausdorffMaximalPrinciple`, `hausdorffMaximalPrinciple_def`, `hausdorffMaximalPrinciple_iff`, `KuratowskiChainPrinciple`, `kuratowskiChainPrinciple_def`, `kuratowskiChainPrinciple_iff`, `TeichmullerTukeyPrinciple`, `teichmullerTukeyPrinciple_def`, `teichmullerTukeyPrinciple_iff`, `isOfFiniteCharacter_isChain`, `zorn_of_hausdorffMaximal`, `hausdorffMaximal_of_kuratowski_of_em`, `hausdorffMaximal_of_kuratowski`, `hausdorffMaximal_of_tukeyTeichmuller`, `kuratowski_of_hausdorffMaximal`, `kuratowski_of_tukeyTeichmuller`, `tukeyTeichmuller_of_zorn` …

**Literature-linked results**

- *theorem, exact match* — Proves the Bourbaki–Witt fixed-point theorem for progressive maps on chain-complete partial orders via extremal well-founded towers (both choice-free under explicit excluded middle and under standard axioms), plus its monotone least-fixed-point refinement. (7 declarations; Bourbaki 1949)
- *theorem, exact match* — Proves Pataraia's constructive common fixed-point and least fixed-point theorems on DCPOs. (4 declarations; Escardó 2003)
- *theorem, exact match* — Proves the four-way equivalence of Zorn's lemma, Hausdorff's maximal principle, Kuratowski's chain principle, and the Teichmüller–Tukey lemma, together with their derivation from Bourbaki–Witt. (6 declarations; Rubin & Rubin 1985)

**Sources**: [Bourbaki 1949](https://doi.org/10.1007/bf02036949), *Sur le théorème de Zorn*; [Witt 1950](https://doi.org/10.1002/mana.3210040138), *Beweisstudien zum Satz von M. Zorn. Herrn Erhard. Schmidt zum 75. Geburtstag gewidmet*; [Escardó 2003](https://doi.org/10.1023/a:1023555514029), *Joins in the Frame of Nuclei*; [Rubin & Rubin 1985](https://doi.org/10.1016/s0049-237x(08)x7013-2), *Equivalents of the Axiom of Choice, II*


### Teichmüller–Tukey, Constructive Pataraia, Iwamura–Markowsky, and Brøndsted–Ekeland Principles

`PaperLib.Order.Zorn.PataraiaMarkowskyBrondsted.PataraiaMarkowskyEkeland` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Zorn/PataraiaMarkowskyBrondsted/PataraiaMarkowskyEkeland.lean) · 83 public theorems · 15 definitions · 1,402 lines

This module unifies four pillars of order-theoretic and variational fixed-point theory:

1. **Teichmüller–Tukey Finite-Character Maximal Principle**: API (`isOfFiniteCharacter_def`, `isOfFiniteCharacter_iff`) and closure stability for `Order.IsOfFiniteCharacter` (arbitrary intersections, finite unions, nonempty directed and chain unions, `finiteCharacterClosure`, and `isOfFiniteCharacter_iff_isFiniteCharacterClosure`), equivalences linking finite-character families to chain completeness and directed completeness of `{s : Set α // s ∈ F}` plus an explicit `CompletePartialOrder` structure when `∅ ∈ F`, `teichmullerTukey_finiteCharacter_chainComplete`, and Hausdorff's maximality principle.
2. **Choice-Free Constructive Pataraia Theorem & Iwamura–Markowsky Bridges**: On any `[CompletePartialOrder P]`, we define the explicit choice-free greatest monotone inflationary endomap `pataraiaConstructiveGreatestInflationary P` and the explicit choice-free least fixed-point operator `pataraiaConstructiveLfp : (P →o P) →o P` without `Classical.choice` or `.choose`, proving `pataraia_constructiveDCPO_monotoneFixedPoint`, Pataraia fixed-point induction, the rolling rule, and agreement with `PaperLib.Order.FixedPoint.pataraiaLfp` and `OrderHom.lfp`. We also establish `markowsky_chainComplete_iff_directedComplete`, the chain-complete fixed-point criterion above `a ≤ f a`, countable finite-directed-set exhaustion, `iwamura_directedOn_decomposition`, and `exists_chainComplete_directed_lub`.
3. **Brøndsted Order Principle, Bishop–Phelps Order, Ekeland & Caristi**: We define `bishopPhelpsRel`, `bishopPhelpsPartialOrder`, and `BishopPhelpsPoint`, prove Brøndsted's general metric-order maximal element theorem `brondsted_order_maximalElement`, deduce `ekeland_variationalPrinciple_bishopPhelpsOrder`, `caristi_fixedPoint_of_bishopPhelpsOrder`, and the two-parameter rescaled Ekeland theorem, and bridge to `LowerSemicontinuous.exists_add_mul_dist_le_and_lt_add_mul_dist`.
4. **Examples and Sharpness**: Choice-free Pataraia example on `Set ℕ`, divisibility chain example for Teichmüller–Tukey, positive Bishop–Phelps example `x ↦ x ^ 2` on `ℝ`, and counterexamples showing sharpness for `ε = 0` and incomplete `Set.Ioo (0 : ℝ) 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`isOfFiniteCharacter_def`, `isOfFiniteCharacter_iff`, `IsFiniteCharacterClosure`, `isFiniteCharacterClosure_def`, `isFiniteCharacterClosure_iff`, `isOfFiniteCharacter_subset_mem`, `isOfFiniteCharacter_empty_mem`, `isOfFiniteCharacter_directedOn_sUnion_mem`, `isOfFiniteCharacter_chain_sUnion_mem`, `isOfFiniteCharacter_iff_isFiniteCharacterClosure`, `isOfFiniteCharacter_sInter`, `isOfFiniteCharacter_iInter`, `isOfFiniteCharacter_inter`, `isOfFiniteCharacter_union`, `isOfFiniteCharacter_biUnion_finset`, `finiteCharacterClosure`, `finiteCharacterClosure_def`, `mem_finiteCharacterClosure_iff`, `subset_finiteCharacterClosure`, `isOfFiniteCharacter_finiteCharacterClosure`, `finiteCharacterClosure_subset_of_isOfFiniteCharacter`, `finiteCharacterClosure_eq_sInter`, `finiteCharacterClosure_eq_self`, `finiteCharacterClosure_idem`, `finiteCharacterClosure_mono`, `isLUB_val_eq_sUnion_of_downwardClosed`, `isDirectedComplete_subtype_of_isOfFiniteCharacter`, `isChainComplete_subtype_of_isOfFiniteCharacter`, `isOfFiniteCharacter_iff_isChainComplete_subtype`, `isOfFiniteCharacter_iff_isDirectedComplete_subtype`, `finiteCharacterCompletePartialOrder`, `finiteCharacterCompletePartialOrderOfNonempty`, `teichmullerTukey_finiteCharacter_chainComplete`, `teichmullerTukey_subtype_exists_isMax`, `isOfFiniteCharacter_isChain`, `hausdorff_maximalChain_of_finiteCharacter`, `pataraiaConstructivePrefixSet`, `pataraiaConstructivePrefixSet_def`, `mem_pataraiaConstructivePrefixSet_iff`, `pataraiaConstructiveGreatestInflationary` …

**Literature-linked results**

- *theorem, exact match* — Proves closure properties of finite-character families, equivalence with chain/directed completeness of the subtype, the Teichmüller–Tukey maximal principle, and Hausdorff's maximal chain principle. (4 declarations; Tukey 1940)
- *theorem, exact match* — Proves Pataraia's constructive monotone fixed-point theorem, fixed-point induction, and rolling rule on DCPOs. (4 declarations; Escardó 2003)
- *theorem, exact match* — Proves Iwamura's directed-set chain decomposition and Markowsky's equivalence between chain completeness and directed completeness, plus agreement of Markowsky's and Bourbaki–Witt's least fixed points. (5 declarations; Markowsky 1976)
- *theorem, exact match* — Proves Brøndsted's maximal-element principle on Bishop–Phelps partial orders (including derivation via Brézis–Browder). (2 declarations; Brøndsted 1974)
- *theorem, exact match* — Derives Ekeland's variational principle (one- and two-parameter forms) from Brøndsted's maximal-element principle on the Bishop–Phelps order. (2 declarations; Ekeland 1974)
- *theorem, exact match* — Derives Caristi's fixed-point theorem from the Bishop–Phelps partial order. (1 declaration; Caristi 1976)

**Sources**: [Escardó 2003](https://doi.org/10.1023/a:1023555514029), *Joins in the Frame of Nuclei*; [Markowsky 1976](https://doi.org/10.1007/bf02485815), *Chain-complete posets and directed sets with applications*; [Brøndsted 1974](https://doi.org/10.2140/pjm.1974.55.335), *On a lemma of Bishop and Phelps*; [Ekeland 1974](https://doi.org/10.1016/0022-247x(74)90025-0), *On the variational principle*; [Tukey 1940](https://doi.org/10.1515/9781400882199), *Convergence and Uniformity in Topology*; [Bishop & Phelps 1961](https://doi.org/10.1090/s0002-9904-1961-10514-4), *A proof that every Banach space is subreflexive*; [Caristi 1976](https://doi.org/10.1090/s0002-9947-1976-0394329-4), *Fixed Point Theorems for Mappings Satisfying Inwardness Conditions*


### Bourbaki–Witt Towers, Hartogs's Theorem, and Choice Equivalences

`PaperLib.Order.Zorn.TarskiBourbakiHartogsAC.BourbakiWittZornHartogsComparabilityEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Zorn/TarskiBourbakiHartogsAC/BourbakiWittZornHartogsComparabilityEquiv.lean) · 45 public theorems · 32 definitions · 1,279 lines

This module develops three interconnected classical foundations of order theory and set theory under standard Lean axioms, constructing choice-free inner engines wherever possible (parametrized explicitly by excluded middle `∀ p : Prop, p ∨ ¬ p` without `Classical.choice`):

1. **Bourbaki–Witt Well-Ordered Tower Theorem**: Reusing `ChainCompletePartialOrder.IsAdmissible`, `ChainCompletePartialOrder.bot`, and `ChainCompletePartialOrder.IsExtremePt` from `Mathlib.Order.BourbakiWitt`, we prove choice-free admissibility (`bot_isAdmissible`), extreme-point characterization (`mem_bot_iff_isExtremePt_of_em`), well-ordering (`bot_isWellOrder_of_em`), and fixed-point existence (`bourbakiWitt_towerFixpoint_of_em`) above `a`, as well as the least fixed-point theorem for monotone inflationary endomaps (`bourbakiWitt_leastFixedPt_of_monotone_of_em`).
2. **Hartogs's Number and Friedrich Hartogs's Theorem**: The quotient `HartogsType α` of well-ordered subsets `WellOrderSubset α` modulo order isomorphism is a well-ordered type in the same universe `u` that does not embed into `α`, yielding `hartogsOrdinal α` as the least ordinal not injecting into `α` and proving that cardinal comparability implies Zermelo's well-ordering principle and the Axiom of Choice. While Hartogs's construction is choice-free in ZF, the Lean proofs of `instIsWellOrderHartogsType` and `principalSegOfWellOrderSubset` route through `HartogsType.toOrdinal` and Mathlib's `Ordinal` API.
3. **Seven-Principle Equivalence Circle**: Exact pairwise equivalences among Zorn's principle, Hausdorff's maximal chain principle, the Teichmüller–Tukey finite-character principle, Kuratowski's well-ordered chain principle, Zermelo's well-ordering principle, the Axiom of Choice, and cardinal comparability, including Kneser's proofs from Bourbaki–Witt.

**Main definitions**

- `PaperLib.Order.Zorn.BourbakiWittHartogs.WellOrderSubset`: bundled `@[ext]` structure of a subset of `α` equipped with a strict well-order in universe `u`.
- `PaperLib.Order.Zorn.BourbakiWittHartogs.HartogsType`, `PaperLib.Order.Zorn.BourbakiWittHartogs.hartogsOrdinal`: Hartogs's equivalence-class type in universe `u` and its order type `ℵ(α) : Ordinal.{u}`.
- `PaperLib.Order.Zorn.BourbakiWittHartogs.ZornPrinciple`, `PaperLib.Order.Zorn.BourbakiWittHartogs.HausdorffMaximalPrinciple`, `PaperLib.Order.Zorn.BourbakiWittHartogs.TeichmullerTukeyPrinciple`, `PaperLib.Order.Zorn.BourbakiWittHartogs.KuratowskiWellOrderedChainPrinciple`, `PaperLib.Order.Zorn.BourbakiWittHartogs.ZermeloWellOrderingPrinciple`, `PaperLib.Order.Zorn.BourbakiWittHartogs.AxiomOfChoicePrinciple`, `PaperLib.Order.Zorn.BourbakiWittHartogs.CardinalComparabilityPrinciple`: universe-polymorphic statements of the seven classical choice-equivalent principles.

**Main results**

- `PaperLib.Order.Zorn.BourbakiWittHartogs.bot_isAdmissible`, `PaperLib.Order.Zorn.BourbakiWittHartogs.bot_isWellOrder_of_em`, `PaperLib.Order.Zorn.BourbakiWittHartogs.bourbakiWitt_towerFixpoint_of_em`, `PaperLib.Order.Zorn.BourbakiWittHartogs.bourbakiWitt_leastFixedPt_of_monotone_of_em`: choice-free Bourbaki–Witt well-ordered tower and monotone least-fixed-point theorems.
- `PaperLib.Order.Zorn.BourbakiWittHartogs.principalSegOfWellOrderSubset`, `PaperLib.Order.Zorn.BourbakiWittHartogs.ordinal_type_lt_hartogsOrdinal`, `PaperLib.Order.Zorn.BourbakiWittHartogs.not_nonempty_embedding_hartogsType`, `PaperLib.Order.Zorn.BourbakiWittHartogs.lt_hartogsOrdinal_iff_nonempty_embedding`, `PaperLib.Order.Zorn.BourbakiWittHartogs.wellOrdering_of_cardinalComparability`: Hartogs's theorem and cardinal comparability implies well-ordering.
- `PaperLib.Order.Zorn.BourbakiWittHartogs.hartogsNumber_injectsNot_comparabilityEquivAC`, `PaperLib.Order.Zorn.BourbakiWittHartogs.zornHausdorffTukeyKuratowski_circleEquivalence`: three-way Hartogs equivalence and seven-way `TFAE` equivalence circle.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Enderton 1977, *Elements of Set Theory*


### Teichmüller–Tukey Lemma, Finite Character, Kneser Chains, Hartogs Numbers, and AC Equivalences

`PaperLib.Order.Zorn.TeichmullerTukeyKuratowski.TeichmullerTukeyFiniteCharacterTarskiAC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Zorn/TeichmullerTukeyKuratowski/TeichmullerTukeyFiniteCharacterTarskiAC.lean) · 79 public theorems · 41 definitions · 1,488 lines

This module develops set families of finite character, constructive reductions between the major equivalents of the Axiom of Choice (using explicit excluded middle and zero `Classical.choice` in all relational reductions), Kneser's ordinal-free maximal chain lemma, a universe-preserving Hartogs quotient for Tarski–Hartogs cardinal comparability, and direct applications of the Teichmüller–Tukey principle to maximal antichains, Hamel bases, and ultrafilters on sets and Boolean algebras.

**Public declarations** (extracted from source; the module docstring lists none)

`LawOfExcludedMiddle`, `lawOfExcludedMiddle_def`, `IsOfFiniteCharacter`, `isOfFiniteCharacter_iff_finset`, `isOfFiniteCharacter_def`, `isOfFiniteCharacter_iff_order`, `IsOfFiniteCharacter.subset_mem`, `IsOfFiniteCharacter.empty_mem`, `IsOfFiniteCharacter.sUnion_chain_mem`, `IsOfFiniteCharacter.inter`, `IsOfFiniteCharacter.sInter`, `IsOfFiniteCharacter.iInter`, `isOfFiniteCharacter_isChain`, `isOfFiniteCharacter_isAntichain`, `isOfFiniteCharacter_linearIndepOn`, `HasFiniteInter`, `hasFiniteInter_def`, `isOfFiniteCharacter_hasFiniteInter`, `HasBooleanFiniteInter`, `hasBooleanFiniteInter_def`, `isOfFiniteCharacter_hasBooleanFiniteInter`, `isOfFiniteCharacter_chain_nat_nonempty`, `not_isOfFiniteCharacter_finite_nat`, `hasFiniteInter_principal_zero_nat`, `ChoiceGraphPrinciple`, `choiceGraphPrinciple_def`, `ChoiceFunPrinciple`, `choiceFunPrinciple_def`, `WellOrderingPrinciple`, `wellOrderingPrinciple_def`, `ZornPrinciple`, `zornPrinciple_def`, `ZornSubsetPrinciple`, `zornSubsetPrinciple_def`, `TeichmullerTukeyPrinciple`, `teichmullerTukeyPrinciple_def`, `HausdorffMaxChainPrinciple`, `hausdorffMaxChainPrinciple_def`, `KuratowskiChainUnionPrinciple`, `kuratowskiChainUnionPrinciple_def` …

**Literature-linked results**

- *theorem, exact match* — Proves Kneser's direct ordinal-free derivation of Zorn's lemma from the Axiom of Choice via Kneser chains. (2 declarations; Kneser 2011)
- *theorem, exact match* — Proves Hartogs's theorem that Hartogs α is well-ordered and does not inject into α, and derives the Tarski–Hartogs equivalence between Well-Ordering and cardinal comparability. (4 declarations; Hartogs 1915)
- *theorem, exact match* — Proves the full cycle of equivalences connecting Choice, Zorn, Hausdorff, Kuratowski, Teichmüller–Tukey, Well-Ordering, and cardinal comparability, and applies Teichmüller–Tukey to construct maximal antichains, Hamel bases, and ultrafilters. (6 declarations; Rubin & Rubin 1985)

**Sources**: [Rubin & Rubin 1985](https://doi.org/10.1016/s0049-237x(08)x7013-2), *Equivalents of the Axiom of Choice, II*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; Enderton 1977, *Elements of Set Theory*; [Tukey 1940](https://doi.org/10.1515/9781400882199), *Convergence and Uniformity in Topology*; [Zorn 1935](https://doi.org/10.1090/s0002-9904-1935-06166-x), *A remark on method in transfinite algebra*; [Kneser 2011](https://doi.org/10.1515/9783110894516.411), *Eine direkte Ableitung des Zornschen Lemmas aus dem Auswahlaxiom [56–50a]*; [Hartogs 1915](https://doi.org/10.1007/bf01458215), *Über das Problem der Wohlordnung*


