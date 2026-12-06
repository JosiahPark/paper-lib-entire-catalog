# Borel Equivalence

Area `PaperLib.SetTheory.BorelEquivalence` of DeepMind's PaperLib: 5 modules, 155 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BorelReducibilityBridge` | 52 | Setoid and Subset Borel Reducibility Bridges, Smoothness Equivalences, and Completeness |
| `GlimmEffrosJump` | 41 | Silver's Dichotomy, Glimm–Effros `E₀` Generic Non-Smoothness, and the Friedman–Stanley Jump |
| `HyperfiniteBorelJump` | 10 | Countable Borel Equivalence, Feldman--Moore, Hyperfiniteness, and the Friedman--Stanley Jump |
| `HyperfiniteFeldmanMoore` | 19 | Vitali--$E_0$ Bireducibility, Borel Orbit Markers, $\mathbb{Z}$-Actions, and Feldman--Moore |
| `SmoothHyperfiniteOrbit` | 33 | Borel Reducibility Preorder, Smoothness, $E_0$, Disjoint Unions, and Feldman–Moore |

### Setoid and Subset Borel Reducibility Bridges, Smoothness Equivalences, and Completeness

`PaperLib.SetTheory.BorelEquivalence.BorelReducibilityBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BorelEquivalence/BorelReducibilityBridge.lean) · 52 public theorems · 7 definitions · 1,393 lines

This module develops a unified bridge between Borel reducibility of subsets (`Set.BorelReducible`) and Borel reducibility of equivalence relations (`Setoid.BorelReducible`) under standard Lean axioms:

1. **Indicator setoids and subset-to-setoid reductions**: for any `A : Set X`, `indicatorSetoid A` partitions `X` into `A` and `Aᶜ`, characterizing Borelness (`(indicatorSetoid A).IsBorel ↔ MeasurableSet A`), smoothness (`(indicatorSetoid A).IsSmooth ↔ MeasurableSet A`), and subset Borel reducibility up to complementation (`Set.BorelReducible B A ∨ Set.BorelReducible B Aᶜ ↔ (indicatorSetoid B).BorelReducible (indicatorSetoid A)`) as well as basepoint-anchored unary setoid reductions (`setBorelReducible_iff_unarySetoidReducible`).
2. **Preorder, bireducibility equivalence, quotient cardinality, and normal forms**: explicit `Preorder` and `Equivalence` structures and bundled laws for both `Set.BorelReducible` and `Setoid.BorelReducible`, quotient cardinality monotonicity and invariance, and countable quotient normal forms `⊥ : Setoid (Fin n)` and `⊥ : Setoid ℕ`.
3. **Downward closure and smoothness characterizations**: unifying `Setoid.IsSmooth` with Borel selectors (`isSmooth_of_borelSelector`), Borel transversals (`isSmooth_iff_borelTransversal_of_countableBorel`), closed equivalence graphs (`isSmooth_of_isClosedGraph`), countable quotients (`isSmooth_of_countableQuotient`), and downward closure of `IsBorel`, `IsSmooth`, `IsHyperfiniteBorel`, and `IsCountableBorel` under injective and countable-to-one Borel reductions (`borelReducible_isCountableBorel`).
4. **Eventual equality $E_0$, Baire category, product measure, and shift-tail equivalence**: Baire-category generic ergodicity (`eventualEquality_notSmooth_baireCategory`), a direct measure-theoretic proof of non-smoothness via product probability measures `Measure.infinitePi` (`eventualEquality_notSmooth_productMeasure`), bireducibility of `Descriptive.cantorShiftTailSetoid` and `Descriptive.cardEventualEqSetoid` with `TauCeti.eZero`, and strict reducibility chains (`Setoid.BorelStrictlyReducible`).
5. **Analytic hardness and ill-founded tree completeness**: unifying `Descriptive.IsAnalyticHard`, `Set.BorelReducible`, `Descriptive.Tree.illFoundedSet ℕ`, `Descriptive.illFoundedTreeSet`, `Descriptive.IsSigma11Complete`, non-smoothness of `indicatorSetoid A` for analytic-hard `A`, and concrete positive and negative witnesses.

**Main declarations**

- `PaperLib.SetTheory.BorelEquivalence.indicatorSetoid`, `PaperLib.SetTheory.BorelEquivalence.isBorel_indicatorSetoid_iff`, `PaperLib.SetTheory.BorelEquivalence.isSmooth_indicatorSetoid_iff`, `PaperLib.SetTheory.BorelEquivalence.setBorelReducible_or_compl_iff_indicatorSetoid`, `PaperLib.SetTheory.BorelEquivalence.setBorelReducible_iff_unarySetoidReducible`.
- `PaperLib.SetTheory.BorelEquivalence.setBorelReduciblePreorder`, `PaperLib.SetTheory.BorelEquivalence.setBorelBireducibleEquivalence`, `PaperLib.SetTheory.BorelEquivalence.setoidBorelReduciblePreorder`, `PaperLib.SetTheory.BorelEquivalence.setoidBorelBireducibleEquivalence`, `PaperLib.SetTheory.BorelEquivalence.borelReducible_preorder_bireducibleEquiv`.
- `PaperLib.SetTheory.BorelEquivalence.isSmooth_of_borelSelector`, `PaperLib.SetTheory.BorelEquivalence.isSmooth_iff_borelTransversal_of_countableBorel`, `PaperLib.SetTheory.BorelEquivalence.isSmooth_of_isClosedGraph`, `PaperLib.SetTheory.BorelEquivalence.borelReducible_isCountableBorel`.
- `PaperLib.SetTheory.BorelEquivalence.eventualEquality_notSmooth_baireCategory`, `PaperLib.SetTheory.BorelEquivalence.eventualEquality_notSmooth_productMeasure`, `PaperLib.SetTheory.BorelEquivalence.cantorShiftTail_bireducible_eZero`.
- `PaperLib.SetTheory.BorelEquivalence.isAnalyticHard_of_borelReducible`, `PaperLib.SetTheory.BorelEquivalence.isAnalyticHard_not_borel`, `PaperLib.SetTheory.BorelEquivalence.setBorelReducible_illFoundedNat_of_analytic`, `PaperLib.SetTheory.BorelEquivalence.isSigma11Complete_iff_analyticComplete_illFoundedNat`.

**Literature-linked results**

- *theorem, exact match* — Indicator setoids embedding Borel reducibility of subsets into Borel reducibility of equivalence relations, and Borel-reducibility preorders. (3 declarations; Kechris 1995; Kanovei 2008)
- *theorem, exact match* — Measure-theoretic and Baire-category proofs that E_0 is non-smooth, Borel complexity hierarchy, and Sigma^1_1-completeness of ill-founded relations on N. (8 declarations; Harrington, Kechris & Louveau 1990; Kechris 1995; Kanovei 2008)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Kanovei 2008](https://doi.org/10.1090/ulect/044), *Borel Equivalence Relations*; [Harrington, Kechris & Louveau 1990](https://doi.org/10.1090/s0894-0347-1990-1057041-5), *A Glimm-Effros dichotomy for Borel equivalence relations*


### Silver's Dichotomy, Glimm–Effros `E₀` Generic Non-Smoothness, and the Friedman–Stanley Jump

`PaperLib.SetTheory.BorelEquivalence.GlimmEffrosJump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BorelEquivalence/GlimmEffrosJump.lean) · 41 public theorems · 14 definitions · 1,374 lines

This module develops (under standard Lean axioms) core descriptive set theory results on Borel equivalence relations, reusing `Setoid.BorelStrictlyReducible` (`<_B`) from `PaperLib.SetTheory.Descriptive.BorelHomomorphism`.

**Main definitions**

- `PaperLib.SetTheory.BorelEquivalence.HasBorelTransversal`: existence of a measurable set meeting every equivalence class in a unique point.
- `PaperLib.SetTheory.BorelEquivalence.HasBorelSelector`: existence of a measurable class-invariant selector choosing a canonical representative in each equivalence class.
- `PaperLib.SetTheory.BorelEquivalence.HasBaireTransversal`: existence of a Baire-measurable transversal on a topological space.
- `PaperLib.SetTheory.BorelEquivalence.borelJump`: the Friedman–Stanley Borel jump `E⁺` on `ℕ → X`, equating sequences with the same set of represented `E`-classes.

**Main results**

- `PaperLib.SetTheory.BorelEquivalence.countableBorelEquiv_smoothIffBorelSelector`: a countable Borel equivalence relation on a standard Borel space is smooth iff it has a Borel transversal iff it has a Borel selector.
- `PaperLib.SetTheory.BorelEquivalence.silver_dichotomy_smooth_or_cantor`: Silver's dichotomy for Borel equivalence relations on standard Borel spaces.
- `PaperLib.SetTheory.BorelEquivalence.not_hasBaireTransversal_eZero`: `TauCeti.eZero` admits no Baire-measurable transversal.
- `PaperLib.SetTheory.BorelEquivalence.harringtonKechrisLouveau_e0Generic_nonSmooth`: the bundled Harrington–Kechris–Louveau Glimm–Effros dichotomy and `E₀` generic non-smoothness.
- `PaperLib.SetTheory.BorelEquivalence.glimmEffros_continuousGroupAction_denseOrbit` and `PaperLib.SetTheory.BorelEquivalence.glimmEffros_continuousGroupAction_nonLocallyClosedOrbit`: non-smoothness and `E₀`-embeddability for continuous countable group actions with a dense or non-locally-closed orbit.
- `PaperLib.SetTheory.BorelEquivalence.not_borelReducible_borelJump_bot_of_isCountableBorel`: `(⊥ : Setoid (ℕ → Bool))⁺` does not Borel-reduce to any countable Borel equivalence relation.
- `PaperLib.SetTheory.BorelEquivalence.friedmanStanley_borelJump_strictIncrease` and `PaperLib.SetTheory.BorelEquivalence.friedmanStanley_borelJump_strictIncrease_of_isSmooth`: strict Borel reducibility increase `E <_B E⁺` for countable Borel and smooth equivalence relations with at least two classes, yielding `⊥_{2^ℕ} <_B E₀ <_B (⊥_{2^ℕ})⁺`.

**Literature-linked results**

- *theorem, exact match* — Borel/Baire transversals and selectors, and the Friedman-Stanley jump operator E^+. (4 declarations; Kanovei 2008; Kechris 1995)
- *theorem, exact match* — Silver's dichotomy for coanalytic/Borel equivalence relations: either countably many classes or uncountably many perfectly inseparable classes. (2 declarations; Silver 1980; Kanovei 2008)
- *theorem, exact match* — Harrington-Kechris-Louveau E_0 dichotomy and Polish group action Glimm-Effros non-smoothness theorems. (6 declarations; Harrington, Kechris & Louveau 1990; Kanovei 2008)
- *theorem, exact match* — Friedman-Stanley jump theorem: E &lt;_B E^+ strictly increases Borel complexity above E_0 and all countable Borel equivalence relations. (6 declarations; Friedman & Stanley 1989; Kanovei 2008)

**Sources**: [Kanovei 2008](https://doi.org/10.1090/ulect/044), *Borel Equivalence Relations*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Silver 1980](https://doi.org/10.1016/0003-4843(80)90002-9), *Counting the number of equivalence classes of Borel and coanalytic equivalence relations*; [Harrington, Kechris & Louveau 1990](https://doi.org/10.1090/s0894-0347-1990-1057041-5), *A Glimm-Effros dichotomy for Borel equivalence relations*; [Friedman & Stanley 1989](https://openalex.org/W6989637035), *A Borel Reducibility Theory for Classes of Countable Structures*


### Countable Borel Equivalence, Feldman--Moore, Hyperfiniteness, and the Friedman--Stanley Jump

`PaperLib.SetTheory.BorelEquivalence.HyperfiniteBorelJump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BorelEquivalence/HyperfiniteBorelJump.lean) · 10 public theorems · 5 definitions · 1,362 lines

This module establishes foundational results in invariant descriptive set theory on standard Borel spaces under standard Lean axioms, building on `borelJump`, `intOrbitSetoid`, `TauCeti.eZero`, `TauCeti.vitaliRel`, `Descriptive.cantorShiftTailSetoid`, `Descriptive.eZeroNat`, and the Feldman--Moore and $\zeta$-order infrastructure.

**Main definitions**

- None; this module builds directly on the Friedman--Stanley Borel jump `borelJump` (from `PaperLib.SetTheory.BorelEquivalence.GlimmEffrosJump`) and the $\mathbb{Z}$-orbit equivalence relation `intOrbitSetoid` (from `PaperLib.SetTheory.BorelEquivalence.HyperfiniteFeldmanMoore`).

**Main results**

- `eZeroNat_borelReducible_borelJump_eZero`: Borel reduction `Descriptive.eZeroNat ≤_B borelJump TauCeti.eZero` ($E_0^{\mathbb{N}} \le_B E_0^+$).
- `isCountableBorel_of_borel_group_action`: every orbit equivalence relation of a countable group acting by Borel permutations on a standard Borel space is countable Borel.
- `feldmanMoore_countableBorelEquiv_groupOrbit`: five-way `List.TFAE` Feldman--Moore characterization of countable Borel equivalence relations via Borel involutions, Borel and continuous `FreeGroup ℕ` actions, and countable subgroups of `X ≃ᵐ X`.
- `isHyperfiniteBorel_iff_exists_intOrbitSetoid`, `exists_intOrbitSetoid_iff_isCountableBorel_and_borelReducible_eZero`, `isHyperfiniteBorel_iff_isCountableBorel_and_borelReducible_eZero`, and `isHyperfinite_zAction_unionFinite_equiv`: Dougherty--Jackson--Kechris / Weiss equivalence between hyperfinite Borel equivalence relations, Borel $\mathbb{Z}$-actions, and countable Borel relations reducible to `TauCeti.eZero`.
- `isBorel_borelJump_eZero`, `not_isHyperfiniteBorel_borelJump_eZero`, and `borelJump_strictlyAbove_hyperfinite`: `borelJump TauCeti.eZero` is Borel, not hyperfinite Borel, and strictly above every hyperfinite Borel equivalence relation under `<_B`.

**Literature-linked results**

- *theorem, exact match* — Feldman-Moore countable group action representation and DJK theorem characterizing hyperfinite Borel equivalence relations via Z-orbits and E &lt;=_B E_0. (4 declarations; Feldman & Moore 1977; Dougherty, Jackson & Kechris 1994; Kanovei 2008)
- *theorem, exact match* — Non-hyperfiniteness of E_0^+ and strict separation of the Friedman-Stanley jump strictly above all hyperfinite Borel equivalence relations. (3 declarations; Friedman & Stanley 1989; Dougherty, Jackson & Kechris 1994; Kechris & Louveau 1997; Kanovei 2008)

**Sources**: [Kanovei 2008](https://doi.org/10.1090/ulect/044), *Borel Equivalence Relations*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Feldman & Moore 1977](https://doi.org/10.1090/s0002-9947-1977-0578656-4), *Ergodic Equivalence Relations, Cohomology, and Von Neumann Algebras. I*; [Dougherty, Jackson & Kechris 1994](https://doi.org/10.1090/s0002-9947-1994-1149121-0), *The Structure of Hyperfinite Borel Equivalence Relations*; [Friedman & Stanley 1989](https://openalex.org/W6989637035), *A Borel Reducibility Theory for Classes of Countable Structures*; [Kechris & Louveau 1997](https://doi.org/10.1090/s0894-0347-97-00221-x), *The classification of hypersmooth Borel equivalence relations*


### Vitali--$E_0$ Bireducibility, Borel Orbit Markers, $\mathbb{Z}$-Actions, and Feldman--Moore

`PaperLib.SetTheory.BorelEquivalence.HyperfiniteFeldmanMoore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BorelEquivalence/HyperfiniteFeldmanMoore.lean) · 19 public theorems · 12 definitions · 1,172 lines

This module develops foundational results on countable and hyperfinite Borel equivalence relations on standard Borel spaces under standard Lean axioms, building directly on canonical `TauCeti.eZero`, `TauCeti.vitaliRel`, `Setoid.IsCountableBorel`, and `Setoid.IsHyperfiniteBorel`.

**Main definitions**

- `PaperLib.SetTheory.BorelEquivalence.intOrbitSetoid`: the orbit equivalence relation induced by a Borel automorphism `T : X ≃ᵐ X`.
- `PaperLib.SetTheory.BorelEquivalence.IsBorelOrbitMarker`: Borel $d$-separated and $d$-syndetic orbit markers for a Borel automorphism `T : X ≃ᵐ X`.
- `PaperLib.SetTheory.BorelEquivalence.intShift`: the unit shift `z ↦ z + 1` as a Borel automorphism of `ℤ`.

**Main results**

- `PaperLib.SetTheory.BorelEquivalence.isCountableBorel_vitaliRel`: `TauCeti.vitaliRel` is a countable Borel equivalence relation on `ℝ`.
- `PaperLib.SetTheory.BorelEquivalence.eZero_borelReducible_vitaliRel`, `PaperLib.SetTheory.BorelEquivalence.vitaliRel_borelReducible_eZero`, `PaperLib.SetTheory.BorelEquivalence.eZero_borelBireducible_vitaliRel`, and `PaperLib.SetTheory.BorelEquivalence.isHyperfiniteBorel_vitaliRel`: explicit factorial-series and Cantor factorial-radix reductions establishing `TauCeti.eZero.BorelBireducible TauCeti.vitaliRel` and hyperfiniteness of `TauCeti.vitaliRel`.
- `PaperLib.SetTheory.BorelEquivalence.exists_isBorelOrbitMarker_of_aperiodic`: existence of $d$-separated, $d$-syndetic Borel markers for every aperiodic Borel automorphism on a standard Borel space (Weiss--Dougherty--Jackson--Kechris marker theorem).
- `PaperLib.SetTheory.BorelEquivalence.isHyperfiniteBorel_intOrbitSetoid`, `PaperLib.SetTheory.BorelEquivalence.isHyperfiniteBorel_mulAction_orbitRel_int`, and `PaperLib.SetTheory.BorelEquivalence.isHyperfiniteBorel_addAction_orbitRel_int`: hyperfiniteness of the orbit equivalence relation of every Borel automorphism and every Borel $\mathbb{Z}$-action on a standard Borel space.
- `PaperLib.SetTheory.BorelEquivalence.exists_countable_subgroup_involution_orbit`: Feldman--Moore representation of every countable Borel equivalence relation on a standard Borel space as the orbit equivalence relation of a countable subgroup of `X ≃ᵐ X` generated by Borel involutions.

**Literature-linked results**

- *theorem, exact match* — Borel Z-orbit equivalence relation and Borel orbit marker sets. (2 declarations; Dougherty, Jackson & Kechris 1994; Kanovei 2008)
- *theorem, exact match* — Borel bireducibility between E_0 and Vitali equivalence, Borel orbit marker theorem for aperiodic Z-automorphisms, and hyperfiniteness of Borel Z-actions. (6 declarations; Dougherty, Jackson & Kechris 1994; Jackson, Kechris & Louveau 2002; Kanovei 2008)
- *theorem, exact match* — Feldman-Moore theorem: every countable Borel equivalence relation on a standard Borel space is the orbit equivalence relation of a Borel countable-group action. (1 declaration; Feldman & Moore 1977; Kanovei 2008)

**Sources**: [Kanovei 2008](https://doi.org/10.1090/ulect/044), *Borel Equivalence Relations*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Dougherty, Jackson & Kechris 1994](https://doi.org/10.1090/s0002-9947-1994-1149121-0), *The Structure of Hyperfinite Borel Equivalence Relations*; [Jackson, Kechris & Louveau 2002](https://doi.org/10.1142/s0219061302000138), *COUNTABLE BOREL EQUIVALENCE RELATIONS*; [Feldman & Moore 1977](https://doi.org/10.1090/s0002-9947-1977-0578656-4), *Ergodic Equivalence Relations, Cohomology, and Von Neumann Algebras. I*


### Borel Reducibility Preorder, Smoothness, $E_0$, Disjoint Unions, and Feldman–Moore

`PaperLib.SetTheory.BorelEquivalence.SmoothHyperfiniteOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/BorelEquivalence/SmoothHyperfiniteOrbit.lean) · 33 public theorems · 2 definitions · 727 lines

This module complements `TauCeti.SetTheory.Descriptive` and `PaperLib.SetTheory.Descriptive` under standard Lean axioms:

1. **Borel reducibility preorder and smoothness characterizations**: strict order relation `setoidBorelReduciblePreorder_lt` for the canonical preorder `setoidBorelReduciblePreorder` on `Setoid X`, same-universe quotient equicardinality (`borelBireducible_mk_quotient_eq`), invariance of smoothness under bireducibility (`isSmooth_iff_of_borelBireducible`), reducibility to equality on `ℝ` (`isSmooth_iff_borelReducible_bot_real`), and the Polish Borel smoothness unification summary (`isSmooth_unification_summary`).
2. **Eventual equality `E₀`, explicit closed finite stages, and generic ergodicity**: coordinate-tail characterization `eZero_iff_exists`, explicit finite Borel exhaustion stages `eZeroStage` with closed graphs, coin-flip Baire zero–one law `eZero_baireZeroOne_of_invariant`, and generic ergodicity for Borel maps into countably separated spaces (`eZero_genericErgodicity_map_countablySeparated`, `eZero_genericErgodicity_baireCategory`).
3. **Hyperfinite Borel closure under sigma types and binary sums**: `isHyperfiniteBorel_bot`, `isHyperfiniteBorel_iff_exists_increasing_finiteBorel`, `eZero_hyperfinite_nonSmooth`, `isHyperfiniteBorel_iff_of_borelBireducible`, disjoint-union equivalence relations `sigmaEquiv` and `RelationAlgebra.sumSetoid`, and Borel, countable-Borel, and hyperfinite Borel closure (`isBorel_sigmaEquiv`, `isCountableBorel_sigmaEquiv`, `isHyperfiniteBorel_sigma`, `isBorel_sumSetoid`, `isCountableBorel_sumSetoid`, `isHyperfiniteBorel_sumSetoid`).
4. **Feldman–Moore and Polish realization summary**: `feldmanMoore_countableBorel_groupOrbit`, combining involution-generated countable subgroups of `X ≃ᵐ X`, Borel `FreeGroup ℕ` permutation actions, and compatible Polish topologies making the action continuous.

**Main definitions**

- `PaperLib.SetTheory.BorelEquivalence.eZeroStage`: `n`-th finite stage of `TauCeti.eZero` given by coordinate agreement for `k ≥ n`.
- `PaperLib.SetTheory.BorelEquivalence.sigmaEquiv`: disjoint-union equivalence relation on `Σ i : ι, X' i`.

**Main results**

- `PaperLib.SetTheory.BorelEquivalence.setoidBorelReduciblePreorder_lt`, `PaperLib.SetTheory.BorelEquivalence.borelBireducible_mk_quotient_eq`, `PaperLib.SetTheory.BorelEquivalence.isSmooth_iff_of_borelBireducible`, `PaperLib.SetTheory.BorelEquivalence.isSmooth_iff_borelReducible_bot_real`, `PaperLib.SetTheory.BorelEquivalence.isSmooth_unification_summary`: Borel reducibility and smoothness API.
- `PaperLib.SetTheory.BorelEquivalence.hasFiniteBorelExhaustion_eZero`, `PaperLib.SetTheory.BorelEquivalence.eZero_baireZeroOne_of_invariant`, `PaperLib.SetTheory.BorelEquivalence.eZero_genericErgodicity_map_countablySeparated`, `PaperLib.SetTheory.BorelEquivalence.eZero_genericErgodicity_baireCategory`, `PaperLib.SetTheory.BorelEquivalence.eZero_hyperfinite_nonSmooth`: exhaustion, generic ergodicity, and non-smoothness of `TauCeti.eZero`.
- `PaperLib.SetTheory.BorelEquivalence.isBorel_sigmaEquiv`, `PaperLib.SetTheory.BorelEquivalence.isCountableBorel_sigmaEquiv`, `PaperLib.SetTheory.BorelEquivalence.isHyperfiniteBorel_sigma`, `PaperLib.SetTheory.BorelEquivalence.isBorel_sumSetoid`, `PaperLib.SetTheory.BorelEquivalence.isCountableBorel_sumSetoid`, `PaperLib.SetTheory.BorelEquivalence.isHyperfiniteBorel_sumSetoid`: Borel, countable-Borel, and hyperfinite closure under countable sigma disjoint unions and binary sums.
- `PaperLib.SetTheory.BorelEquivalence.feldmanMoore_countableBorel_groupOrbit`: combined Feldman–Moore involution-subgroup, `FreeGroup ℕ`, and Polish continuous realization.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


