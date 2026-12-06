# Finite Model Theory

Area `PaperLib.ModelTheory.FiniteModelTheory` of DeepMind's PaperLib: 41 modules, 2,179 public theorems, 789 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianColors` | 28 | Structures and Graphs with Abelian Colors |
| `ConjunctiveQuery` | 39 | Conjunctive Queries, Unions of Conjunctive Queries, and Homomorphism Semantics |
| `CyclicCFI` | 49 | Cyclic Prime-Power CFI Structures with Abelian Colors |
| `CyclicCFIGame` | 4 | Rank-Logic Indistinguishability of Cyclic Prime-Power CFI Structures |
| `ExistentialRules` | 107 | Existential Rules, Triggers, and the Skolem Chase |
| `FiniteVariable/ExtensionAxiom` | 11 | Graph Extension Axioms, $(k+1)$-Pebble Equivalence, and Cardinality Sharpness |
| `FiniteVariable/Infinitary` | 130 | Infinitary Finite-Variable Logic ($L_{\infty\omega}^k$) and Partial Evaluation |
| `FiniteVariable/PebbleGame` | 29 | Finite-Variable Pebble Games ($k$-Pebble Back-and-Forth Systems) |
| `FiniteVariable/Syntax` | 122 | Finite-Variable First-Order Syntax ($FO^k$) and Equivalence |
| `Gaifman` | 43 | Gaifman Graphs, Metric Balls, and Geodesic Neighborhood Substructures |
| `GaifmanLocality/NormalForm` | 24 | Gaifman's Locality Theorem (Syntactic Normal Form) |
| `GaifmanLocality/Relativization` | 25 | Syntactic Gaifman Distance Formulas and Ball Relativization |
| `GaifmanLocality/SemanticLocality` | 6 | Semantic Gaifman Locality and Separation Witnesses |
| `GaifmanLocality/SeparatedSplit` | 11 | Separated Substructures and Syntactic Disjoint-Union Splitting |
| `GraphDatabase` | 84 | Edge-Labelled Graph Databases, Two-Way Expansions, and Path Reachability |
| `HighGirthStructure` | 16 | Incidence Cycles and High-Girth Relational Structures (Sparse Incomparability) |
| `ModelExistence/FragmentSubstructure` | 123 | Fragment-Elementary Substructures, Witness Hulls, One-Sided Preservation, and Direct Limits |
| `ModelExistence/MorleyElementarity` | 33 | First-Order Elementary Embeddings of Morley Expansions, Atomic Reduction, and Non-Isolation |
| `NestedRelation/DeltaZero` | 156 | Delta-Zero Formulas over Nested Relations |
| `NestedRelation/ExtDeltaZero` | 46 | Extended Delta-Zero Formulas over Nested Relations |
| `NestedRelation/NRC` | 105 | Nested Relational Calculus (NRC) |
| `NestedRelation/Types` | 98 | Nested Relational Types, Standard Instances, General Models, and Mostowski Collapse |
| `OrderedEncoding` | 6 | Canonical Ordered-Structure Encoding of Two-Sorted Finite Structures |
| `PosetStructure` | 70 | Poset-Valued Relational Structures, Morphisms, and Cores |
| `PrimitivePositive` | 47 | Primitive-Positive Definability and Computable Gadget Contraction |
| `QueryRedundancy` | 45 | Query Connectivity, Directed Acyclicity, Cores, Maximal Expansions, and Finite Redundancy |
| `QueryRefinement` | 91 | C2RPQ Variable Restriction, Equality Collapse, Atom Refinement, and Symmetrization |
| `RankLogicGame` | 11 | Invertible-Map Game Invariant for Uniform Rank Logic (`FP + rk`) |
| `RegularPathQuery` | 114 | Conjunctive Two-Way Regular Path Queries, Homomorphisms, Expansions, and Semantic Width |
| `RegularPathQuery/Examples` | 1 | Concrete Conjunctive Regular Path Query Examples |
| `RelationalStructure` | 41 | First-Order Language Embedding and Relativized Model Theory for Relational Instances |
| `RelationalStructure/Basic` | 98 | Relational Structures: Homomorphic Equivalence, Cores, Trees, and Duality Pairs |
| `RelationalStructure/IncidenceTree` | 48 | Incidence Trees: Short Cycles, Edge-Deletion Splitting, and Tree Gluing |
| `RelationalStructure/PultrTemplate` | 58 | Pultr Templates, Left/Central Pultr Functors, and Thin Adjunctions |
| `RelationalStructure/SparseIncomp` | 12 | Sparse Incomparability and the Nešetřil–Tardif Finite Duality Converse |
| `TaggedTreeDecomp` | 48 | Tagged Tree Decompositions, Minimal Tag Subtrees, and Induced Paths for C2RPQs |
| `TreeChainAlgebra` | 36 | Ternary-Tree Chain Algebra for Cyclic Prime-Power CFI Structures |
| `TwoSortedDefinable` | 33 | Relation-Variable Substitution, Uniform Definability, Queries, and Canonization |
| `TwoSortedIFP` | 55 | Two-Sorted Inflationary Fixed-Point Logic with Group-Order and Rank Operators |
| `UniversalModel` | 71 | Width Measures, Instance Tree Decompositions, Friendly Measures, and Universal Models |
| `UniversalModelTransfer` | 5 | Universe Transfer and Isomorphism Invariance for Universal Models |

### Structures and Graphs with Abelian Colors

`PaperLib.ModelTheory.FiniteModelTheory.AbelianColors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/AbelianColors.lean) · 28 public theorems · 22 definitions · 787 lines

This module formalizes finite relational structures and graphs equipped with **Abelian colors** (Pakusa 2015, Lichter 2023, Dahan 2025): a total preorder `⪯` partitioning the domain into color classes `A_0, …, A_{m-1}` together with a relation `Φ` explicitly enumerating an abelian, transitive permutation group `Γ_i ≤ Sym(A_i)` on each color class.

**Main definitions**

- `PaperLib.FiniteModelTheory.AbelianColorRel`, `PaperLib.FiniteModelTheory.abelianColoredSig`: signature extension adjoining the total preorder `⪯` and the group-enumeration relation `Φ`.
- `PaperLib.FiniteModelTheory.graphSig`, `PaperLib.FiniteModelTheory.abelianColoredGraphSig`: binary graph signature and its abelian-colored extension.
- `PaperLib.FiniteModelTheory.HasAbelianColors`: the abelian coloring axiom bundle on a two-sorted structure.
- `PaperLib.FiniteModelTheory.colorClass`, `PaperLib.FiniteModelTheory.HasAbelianColors.colorGroup`, `PaperLib.FiniteModelTheory.HasAbelianColors.localMap`: color classes, abelian color groups `Γ_i`, and local canonical orderings `map^i_a`.
- `PaperLib.FiniteModelTheory.relEncoding`, `PaperLib.FiniteModelTheory.LabelingCoset`: relative encodings `R^σ` of relations and labeling cosets `σ Λ`.

**Main results**

- `PaperLib.FiniteModelTheory.regular_of_commGroup_faithful_transitive`: every faithful transitive action of an abelian group is regular (`g • x = x ↔ g = 1`), yielding a bijection `G ≃ X` (`PaperLib.FiniteModelTheory.orbitEquivOfCommGroup`).
- `PaperLib.FiniteModelTheory.HasAbelianColors.localMap_comp_colorGroup`: precomposing `localMap a` by `γ ∈ Γ_i` yields `localMap (γ⁻¹ a)`.
- `PaperLib.FiniteModelTheory.HasAbelianColors.localMap_canonizes_phi`: `localMap a` and `localMap b` induce the same conjugation action on `Γ_i`.
- `PaperLib.FiniteModelTheory.labelingCoset_inter`: any nonempty intersection of two labeling cosets `σ Λ` and `τ Λ'` equals `ρ (Λ ⊓ Λ')` for any `ρ ∈ σ Λ ∩ τ Λ'`.

**Sources**: [Dahan 2025](https://doi.org/10.1109/lics65433.2025.00025), *Group Order Logic*; [Wang, Lin, Fan & Liu 2023](https://doi.org/10.1145/3572916), *Semi-supervised Learning for Mars Imagery Classification and Segmentation*


### Conjunctive Queries, Unions of Conjunctive Queries, and Homomorphism Semantics

`PaperLib.ModelTheory.FiniteModelTheory.ConjunctiveQuery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/ConjunctiveQuery.lean) · 39 public theorems · 17 definitions · 795 lines

This module formalizes conjunctive queries (`RelModelTheory.CQ`), Boolean conjunctive queries (`RelModelTheory.BCQ`), unions of conjunctive queries (`RelModelTheory.UCQ`), and Boolean unions of conjunctive queries (`RelModelTheory.UBCQ`) over arbitrary relational signatures and constants. It establishes homomorphism preservation of query satisfaction (`CQ.Satisfies.map_hom`, `UCQ.Satisfies.map_hom`), constructs the canonical instance of a conjunctive query including all variables in its domain (`CQ.toCanonicalInstance`), proves the unconditional homomorphism theorem for Boolean conjunctive queries (`BCQ.satisfies_iff_nonempty_hom`), translates queries into relativized first-order formulas and sentences (`CQ.toFormula`, `BCQ.toSentence`, `UCQ.toFormula`, `UBCQ.toSentence`), and verifies semantic equivalence (`BCQ.modelsSentence_iff_satisfies`, `UBCQ.modelsSentence_iff_satisfies`).

**Main declarations**

- `RelModelTheory.CQ`, `RelModelTheory.BCQ`, `RelModelTheory.UCQ`, `RelModelTheory.UBCQ`, `RelModelTheory.CQ.HasNonemptyAtoms`.
- `RelModelTheory.CQ.termEval`, `RelModelTheory.CQ.Satisfies`, `RelModelTheory.UCQ.Satisfies`, `RelModelTheory.CQ.Satisfies.map_hom`, `RelModelTheory.UCQ.Satisfies.map_hom`.
- `RelModelTheory.CQ.toCanonicalInstance`, `RelModelTheory.CQ.toCanonicalInstance_eq_ofFacts`, `RelModelTheory.BCQ.hom_of_satisfies`, `RelModelTheory.BCQ.satisfies_of_hom`, `RelModelTheory.BCQ.satisfies_iff_nonempty_hom`.
- `RelModelTheory.CQ.toFormula`, `RelModelTheory.BCQ.toSentence`, `RelModelTheory.UCQ.toFormula`, `RelModelTheory.UBCQ.toSentence`, `RelModelTheory.CQ.modelsFormula_toFormula_iff`, `RelModelTheory.BCQ.modelsSentence_iff_satisfies`, `RelModelTheory.UCQ.modelsFormula_toFormula_iff`, `RelModelTheory.UBCQ.modelsSentence_iff_satisfies`.
- Witnesses: `RelModelTheory.chainEdgeBCQ`, `RelModelTheory.chainInstance_satisfies_chainEdgeBCQ`, `RelModelTheory.chainLoopBCQ`, `RelModelTheory.chainInstance_not_satisfies_chainLoopBCQ`.

**Literature-linked results**

- *theorem, exact match* — Homomorphism preservation of conjunctive queries and unions thereof, the canonical-instance homomorphism theorem for Boolean conjunctive queries, and semantic equivalence with relativized first-order logic. (8 declarations; Abiteboul, Hull & Vianu 1995; Libkin 2004; Atserias, Dawar & Kolaitis 2006)

**Sources**: Abiteboul, Hull & Vianu 1995, *Foundations of Databases*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Atserias, Dawar & Kolaitis 2006](https://doi.org/10.1145/1131342.1131344), *On preservation under homomorphisms and unions of conjunctive queries*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*


### Cyclic Prime-Power CFI Structures with Abelian Colors

`PaperLib.ModelTheory.FiniteModelTheory.CyclicCFI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/CyclicCFI.lean) · 49 public theorems · 27 definitions · 1,378 lines

This module constructs the cyclic `ZMod (2 ^ i)` Cai–Fürer–Immerman (CFI) structures over complete graphs `K_m` equipped with abelian colors, proves that they satisfy `HasAbelianColors`, and proves that structures with distinct total twist `∑ v, f v` are non-isomorphic.

**Main definitions**

- `PaperLib.FiniteModelTheory.cfiSig`: purely relational signature with a binary incidence relation and a unary vertex-gadget predicate.
- `PaperLib.FiniteModelTheory.VertGadget`, `PaperLib.FiniteModelTheory.VertGroup`, `PaperLib.FiniteModelTheory.CFIElem`: vertex gadgets, vertex translation groups, and full domain of cyclic `ZMod q` CFI structures.
- `PaperLib.FiniteModelTheory.cfiStruct`, `PaperLib.FiniteModelTheory.cfiFinStruct`: two-sorted abelian-colored CFI structures over `K_m` with twist function `f : Fin m → ZMod (2 ^ i)`.
- `PaperLib.FiniteModelTheory.twistAt`: single-vertex half-period twist `2 ^ (i - 1) · 1_{u₀}`.

**Main results**

- `PaperLib.FiniteModelTheory.cfiStruct_hasAbelianColors`: every `cfiStruct m i f` (`m ≥ 2`) satisfies `HasAbelianColors`.
- `PaperLib.FiniteModelTheory.cfiStruct_not_iso`: if `m ≥ 2`, `i ≥ 1`, and `∑ v, f v ≠ ∑ v, g v`, then `cfiStruct m i f` and `cfiStruct m i g` are not isomorphic.
- `PaperLib.FiniteModelTheory.sum_twistAt_ne_zero`: `∑ v, twistAt i u₀ v ≠ 0` for `i ≥ 1`.

**Sources**: [Wang, Lin, Fan & Liu 2023](https://doi.org/10.1145/3572916), *Semi-supervised Learning for Mars Imagery Classification and Segmentation*; [Cai, Fürer & Immerman 1992](https://doi.org/10.1007/bf01305232), *An optimal lower bound on the number of variables for graph identification*


### Rank-Logic Indistinguishability of Cyclic Prime-Power CFI Structures

`PaperLib.ModelTheory.FiniteModelTheory.CyclicCFIGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/CyclicCFIGame.lean) · 4 public theorems · 5 definitions · 1,172 lines

This module constructs an explicit algebraic back-and-forth invariant (`cfiRankGameInvariant`) between the untwisted and singly twisted cyclic `ZMod (2 ^ i)` CFI structures from `PaperLib.ModelTheory.FiniteModelTheory.CyclicCFI`, using the `3`-ary tree group-algebra operators from `PaperLib.ModelTheory.FiniteModelTheory.TreeChainAlgebra`. As a consequence, no fixed uniform rank-logic (`FP + rk`) sentence can distinguish these non-isomorphic abelian-colored structures.

**Main definitions**

- `PaperLib.FiniteModelTheory.chainAlgMat`: matrix representation of an element of `(ZMod p)[Chain m q]` acting on ambient `r`-tuples.
- `PaperLib.FiniteModelTheory.cfiRankGameInvariant`: explicit `RankGameInvariant` of pebble bound `K` between `cfiStruct m i 0` and `cfiStruct m i (twistAt i 0)` for `i = 2 * K + 1` and `m = 2 * K + treeSize (2 * K) + 4`.

**Main results**

- `PaperLib.FiniteModelTheory.chainAlgMat_one`, `PaperLib.FiniteModelTheory.chainAlgMat_mul`: `chainAlgMat` is a unital multiplicative representation of the `1`-chain group algebra.
- `PaperLib.FiniteModelTheory.cfiRankGameInvariant_rel_nil`: the empty tuple pair belongs to `cfiRankGameInvariant K`.
- `PaperLib.FiniteModelTheory.cfiFinStruct_fpRk_equiv`: every `FP + rk` sentence `φ` agrees on `cfiFinStruct m i 0` and `cfiFinStruct m i (twistAt i 0)` for `K = φ.elemVarDepth`.

**Sources**: [Wang, Lin, Fan & Liu 2023](https://doi.org/10.1145/3572916), *Semi-supervised Learning for Mars Imagery Classification and Segmentation*


### Existential Rules, Triggers, and the Skolem Chase

`PaperLib.ModelTheory.FiniteModelTheory.ExistentialRules` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/ExistentialRules.lean) · 107 public theorems · 41 definitions · 1,476 lines

Formalizes existential rules (`RelModelTheory.ExistentialRule`), finite rulesets (`RelModelTheory.Ruleset`), knowledge bases (`RelModelTheory.KnowledgeBase`), triggers and first-order rule semantics (`RelModelTheory.Trigger`, `RelModelTheory.ExistentialRule.ModelsRule`), Skolem nulls and trigger application (`RelModelTheory.SkolemNull`, `RelModelTheory.Trigger.apply`), the breadth-first Skolem chase with universality and countability (`RelModelTheory.chaseStep`, `RelModelTheory.chaseIter`, `RelModelTheory.skolemChase`, `RelModelTheory.skolemChaseKB`, `RelModelTheory.skolemChaseKB_isUniversalModel`), finite-$w$ and finite-expansion rulesets (`RelModelTheory.IsFiniteWSet`, `RelModelTheory.IsFES`, `RelModelTheory.Ruleset.IsDatalog.isFES`), and concrete non-vacuity witnesses over `chainSig` and `singletonDatabase`.

**Main declarations**

- `RelModelTheory.ExistentialRule`, `RelModelTheory.ExistentialRule.IsDatalog`, `RelModelTheory.ExistentialRule.IsSingleHeaded`, `RelModelTheory.ExistentialRule.IsFrontierOne`, `RelModelTheory.Trigger`, `RelModelTheory.Trigger.IsApplicable`, `RelModelTheory.Trigger.mapHom`.
- `RelModelTheory.ExistentialRule.exsK`, `RelModelTheory.ExistentialRule.atomFormula`, `RelModelTheory.ExistentialRule.toSentence`, `RelModelTheory.ExistentialRule.ModelsRule`, `RelModelTheory.ExistentialRule.modelsRule_iff`, `RelModelTheory.ExistentialRule.IsDatalog.modelsRule_iff`, `RelModelTheory.Ruleset`, `RelModelTheory.Ruleset.Models`, `RelModelTheory.KnowledgeBase`, `RelModelTheory.KnowledgeBase.Models`.
- `RelModelTheory.SkolemNull`, `RelModelTheory.SkolemNull.depth`, `RelModelTheory.SkolemNull.termDepth`, `RelModelTheory.SkolemNull.liftTerm`, `RelModelTheory.SkolemNull.liftInstance`, `RelModelTheory.SkolemNull.liftInstanceIso`, `RelModelTheory.SkolemNull.instCountableSkolemNull`, `RelModelTheory.Trigger.skolemMap`, `RelModelTheory.Trigger.headFacts`, `RelModelTheory.Trigger.apply`, `RelModelTheory.Trigger.apply_frontier_idem`.
- `RelModelTheory.chaseStep`, `RelModelTheory.chaseIter`, `RelModelTheory.skolemChase`, `RelModelTheory.skolemChaseKB`, `RelModelTheory.skolemChase_models_rules`, `RelModelTheory.skolemChase_models_kb`, `RelModelTheory.skolemChase_universal`, `RelModelTheory.skolemChaseKB_universal`, `RelModelTheory.skolemChase_isCountable`, `RelModelTheory.skolemChaseKB_isCountable`, `PaperLib.RelModelTheory.RelInstance.IsUniversalModel`, `RelModelTheory.skolemChaseKB_isUniversalModel`, `RelModelTheory.IsFiniteWSet`, `RelModelTheory.IsFES`, `RelModelTheory.Ruleset.IsDatalog.isFES`.
- Witnesses: `RelModelTheory.chainSerialRule`, `RelModelTheory.chainSerialRuleset`, `RelModelTheory.chainSerialTrigger₀`, `RelModelTheory.chainSerial_isApplicable_singletonDatabase`, `RelModelTheory.chainChaseElem`, `RelModelTheory.skolemChaseKB_chainSerial_models_kb`, `RelModelTheory.skolemChaseKB_chainSerial_isCountable`, `RelModelTheory.skolemChaseKB_chainSerial_not_isFinite`, `RelModelTheory.chainSerialRuleset_not_isFES`.

**Literature-linked results**

- *theorem, exact match* — Soundness, countability, and universality of the Skolem chase for existential-rule knowledge bases, and membership of Datalog rulesets in finite-expansion sets. (6 declarations; Fagin, Kolaitis, Miller & Popa 2005; Baget, Leclère, Mugnier & Salvat 2011; Calì, Gottlob & Kifer 2013)

**Sources**: [Baget, Leclère, Mugnier & Salvat 2011](https://doi.org/10.1016/j.artint.2011.03.002), *On rules with existential variables: walking the decidability line*; [Calì, Gottlob & Kifer 2013](https://doi.org/10.1613/jair.3873), *Taming the Infinite Chase: Query Answering under Expressive Relational Constraints*; [Fagin, Kolaitis, Miller & Popa 2005](https://doi.org/10.1016/j.tcs.2004.10.033), *Data exchange: semantics and query answering*; Abiteboul, Hull & Vianu 1995, *Foundations of Databases*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*


### Graph Extension Axioms, $(k+1)$-Pebble Equivalence, and Cardinality Sharpness

`PaperLib.ModelTheory.FiniteModelTheory.FiniteVariable.ExtensionAxiom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/FiniteVariable/ExtensionAxiom.lean) · 11 public theorems · 7 definitions · 834 lines

This module formalizes the $k$-extension axiom `PaperLib.SimpleGraph.extensionAxiomSentence k` in `FO^{k+1}(Language.graph)` and its first-order sentence translation `PaperLib.SimpleGraph.extensionAxiom k`, proves its semantic characterizations via injective `Fin k ↪ V` tuples and `k`-element vertex subsets (and via `≤ k`-element subsets whenever `(k : ENat) ≤ ENat.card V`), proves that any two graphs of cardinality at least `k` satisfying `extensionAxiom k` are `(k + 1)`-pebble equivalent (`PaperLib.SimpleGraph.pebbleEquiv_of_extensionAxiom`) and hence `FO^{k+1}`- and `L_{∞ω}^{k+1}`-equivalent, gives a non-vacuous finite-cycle witness pair (`C₅` vs `C₆` at `k = 1`), and proves sharpness of the cardinality hypothesis via `⊥` vs `⊤` on `Fin 2` at `k = 3`.

**Main declarations**

- `PaperLib.SimpleGraph.extensionAxiomSentence`, `PaperLib.SimpleGraph.extensionAxiom`: the `(k + 1)`-variable $k$-extension sentence and its `Language.graph.Sentence` translation.
- `PaperLib.SimpleGraph.realize_extensionAxiom_iff`, `PaperLib.SimpleGraph.realize_extensionAxiom_iff_finset`, `PaperLib.SimpleGraph.realize_extensionAxiom_iff_finset_le`: embedding and finite-subset characterizations of `extensionAxiom k`.
- `PaperLib.SimpleGraph.pebbleEquiv_of_extensionAxiom`, `PaperLib.SimpleGraph.finVarEquiv_of_extensionAxiom`, `PaperLib.SimpleGraph.not_finVarDistinguishable_of_extensionAxiom`, `PaperLib.SimpleGraph.finVarInfEquiv_of_extensionAxiom`: `(k + 1)`-pebble, `FO^{k+1}`, and `L_{∞ω}^{k+1}` equivalence from `extensionAxiom k` under `k ≤ ENat.card V₁` and `k ≤ ENat.card V₂`.
- `PaperLib.SimpleGraph.exists_extensionAxiom_pebbleEquiv_fin_five_fin_six`, `PaperLib.SimpleGraph.exists_extensionAxiom_distinguishable_of_card_lt`: non-vacuity (`C₅` vs `C₆` at `k = 1`) and cardinality sharpness (`⊥` vs `⊤` on `Fin 2` at `k = 3`).

**Literature-linked results**

- *theorem, close match* — Proves that any two graphs of cardinality at least k satisfying the k-extension axiom are (k + 1)-pebble equivalent, and hence L_{∞ω}^{k+1}- and FO^{k+1}-equivalent. (4 declarations; Kolaitis & Vardi 1992)
- *theorem, close match* — Establishes the injective-tuple and finite-subset semantic characterizations of the graph k-extension axiom, together with concrete finite-cycle and cardinality-sharpness witnesses. (5 declarations; Ebbinghaus & Flum 1995)

**Sources**: [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Fagin 1976](https://doi.org/10.1017/s0022481200051756), *Probabilities on finite models*; [Kolaitis & Vardi 1992](https://doi.org/10.1016/0890-5401(92)90021-7), *Infinitary logics and 0–1 laws*


### Infinitary Finite-Variable Logic ($L_{\infty\omega}^k$) and Partial Evaluation

`PaperLib.ModelTheory.FiniteModelTheory.FiniteVariable.Infinitary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/FiniteVariable/Infinitary.lean) · 130 public theorems · 25 definitions · 1,338 lines

This module defines infinitary finite-variable formulas (`FinVarInfFormula`) and sentences (`FinVarInfSentence`) of `L_{∞ω}^k`, their free-variable supports, Tarskian realization, slot weakening `castLE`, embedding from `FO^k`, standard translation into `TauCeti`'s `L.SentenceInf ι`, partial evaluation `RealizeAt` under `Fin k → Option M` (needed for pebble back-and-forth games on arbitrary including empty structures), isomorphism invariance, and `FinVarInfEquiv`.

**Main declarations**

- `PaperLib.FirstOrder.Language.FinVarInfFormula`, `PaperLib.FirstOrder.Language.FinVarInfFormula.freeVarSet`, `PaperLib.FirstOrder.Language.FinVarInfFormula.Realize`, `PaperLib.FirstOrder.Language.FinVarInfFormula.castLE`, `PaperLib.FirstOrder.Language.FinVarInfFormula.ofFinVarFormula`: syntax, free-variable support, realization, weakening, and finitary embedding for `L_{∞ω}^k`.
- `PaperLib.FirstOrder.Language.Term.evalOption`, `PaperLib.FirstOrder.Language.FinVarInfFormula.RealizeAt`: partial term and formula evaluation under partial pebble assignments `Fin k → Option M`.
- `PaperLib.FirstOrder.Language.FinVarInfSentence`, `PaperLib.FirstOrder.Language.FinVarInfSentence.toSentenceInf`, `PaperLib.FirstOrder.Language.FinVarInfSentence.Realize`, `PaperLib.FirstOrder.Language.FinVarInfSentence.realize_iff_formula`, `PaperLib.FirstOrder.Language.FinVarInfSentence.realize_iff_realizeAt_none`, `PaperLib.FirstOrder.Language.FinVarInfSentence.ofFinVarSentence`: infinitary `k`-variable sentences, standard translation, satisfaction on arbitrary carriers, and embedding from `FinVarSentence`.
- `PaperLib.FirstOrder.Language.FinVarInfEquiv`, `PaperLib.FirstOrder.Language.Equiv.finVarInfEquiv`: `L_{∞ω}^k`-equivalence across universes and carriers.

**Literature-linked results**

- *theorem, close match* — Establishes valuation locality, monotonicity under slot weakening castLE, fidelity of embedding FO^k into L_{∞ω}^k, and equivalence of sentence satisfaction with empty-board partial evaluation. (7 declarations; Otto 1997)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Otto 1997](https://doi.org/10.1007/978-3-662-21676-7), *Bounded Variable Logics and Counting*; [Grohe 1998](https://doi.org/10.2307/420954), *Finite Variable Logics in Descriptive Complexity Theory*; [Kolaitis & Vardi 1992](https://doi.org/10.1016/0890-5401(92)90021-7), *Infinitary logics and 0–1 laws*; [Barwise 1977](https://doi.org/10.2307/2272133), *On Moschovakis closure ordinals*


### Finite-Variable Pebble Games ($k$-Pebble Back-and-Forth Systems)

`PaperLib.ModelTheory.FiniteModelTheory.FiniteVariable.PebbleGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/FiniteVariable/PebbleGame.lean) · 29 public theorems · 4 definitions · 721 lines

This module formalizes $k$-pebble back-and-forth equivalence (`PebbleEquiv`) over arbitrary relational first-order signatures and arbitrary (including empty) structures across independent universes. Partial pebble configurations `Fin k → Option M` and `Fin k → Option N` are compared for partial atomic-type agreement (`SamePebbleAtomicType`, including $0$-ary relation symbols at the empty board), closed under single-pebble moves (`IsPebbleBFSystem`), and proved sound for both finitary $FO^k$ equivalence (`PebbleEquiv.finVarEquiv`) and infinitary $L_{\infty\omega}^k$ equivalence (`PebbleEquiv.finVarInfEquiv`). Concrete `Fin 2` vs `Fin 3` complete-graph witnesses demonstrate `PebbleEquiv Language.graph 2` together with `FinVarDistinguishable Language.graph 3` and `¬ PebbleEquiv Language.graph 3`.

**Main declarations**

- `PaperLib.FirstOrder.Language.SamePebbleAtomicType`: partial atomic-type agreement of `Fin k → Option M` and `Fin k → Option N` (matching defined slots, equalities, and relations of all arities), with reflexivity, symmetry, and transitivity.
- `PaperLib.FirstOrder.Language.IsPebbleBFSystem`, `PaperLib.FirstOrder.Language.PebbleEquiv`: $k$-pebble back-and-forth systems and equivalence with `PebbleEquiv.refl`, `PebbleEquiv.symm`, `PebbleEquiv.trans`, `PebbleEquiv.mono`, and `PaperLib.FirstOrder.Language.Equiv.pebbleEquiv`.
- `PaperLib.FirstOrder.Language.IsPebbleBFSystem.realizeAt_iff`, `PaperLib.FirstOrder.Language.PebbleEquiv.finVarInfEquiv`, `PaperLib.FirstOrder.Language.PebbleEquiv.finVarEquiv`: soundness of the $k$-pebble game for $L_{\infty\omega}^k$ and $FO^k$ across arbitrary (including empty) structures.
- `PaperLib.FirstOrder.Language.pebbleEquiv_two_top_fin_two_fin_three`, `PaperLib.FirstOrder.Language.finVarDistinguishable_three_top_fin_two_fin_three`, `PaperLib.FirstOrder.Language.not_pebbleEquiv_three_top_fin_two_fin_three`, `PaperLib.FirstOrder.Language.exists_pebbleEquiv_separation_fin_two_fin_three`: nontrivial `Fin 2` / `Fin 3` complete-graph separation witnesses at `k = 2` vs `k = 3`.

**Literature-linked results**

- *theorem, close match* — Proves the soundness invariant of k-pebble back-and-forth systems for partial L_{∞ω}^k evaluation and deduces L_{∞ω}^k-equivalence from k-pebble equivalence. (2 declarations; Barwise 1977)
- *theorem, close match* — Proves soundness of the k-pebble game for finitary FO^k-equivalence and exhibits the K_2 vs K_3 separation between 2-pebble equivalence and 3-variable distinguishability. (5 declarations; Immerman & Kozen 1989)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Barwise 1977](https://doi.org/10.2307/2272133), *On Moschovakis closure ordinals*; [Immerman & Kozen 1989](https://doi.org/10.1016/0890-5401(89)90055-2), *Definability with bounded number of bound variables*


### Finite-Variable First-Order Syntax ($FO^k$) and Equivalence

`PaperLib.ModelTheory.FiniteModelTheory.FiniteVariable.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/FiniteVariable/Syntax.lean) · 122 public theorems · 22 definitions · 1,176 lines

This module defines finite-variable finitary first-order formulas (`FO^k`) with fixed variable slots `Fin k`, their free-variable supports, Tarskian realization, slot-weakening `castLE`, standard translations into Mathlib's `L.Formula (Fin k)` and `L.Sentence` (valid on all structures including empty carriers), isomorphism invariance, `FO^k`-equivalence and distinguishability, and nontrivial `Fin 2` separation witnesses over `Language.graph`.

**Main declarations**

- `PaperLib.FirstOrder.Language.FinVarFormula`, `PaperLib.FirstOrder.Language.FinVarFormula.freeVars`, `PaperLib.FirstOrder.Language.FinVarFormula.Realize`, `PaperLib.FirstOrder.Language.FinVarFormula.castLE`, `PaperLib.FirstOrder.Language.FinVarFormula.toFormula`: syntax, free-variable support, semantics, weakening, and standard formula translation for `FO^k`.
- `PaperLib.FirstOrder.Language.FinVarSentence`, `PaperLib.FirstOrder.Language.FinVarSentence.toSentence`, `PaperLib.FirstOrder.Language.FinVarSentence.Realize`, `PaperLib.FirstOrder.Language.FinVarSentence.realize_iff_formula`, `PaperLib.FirstOrder.Language.FinVarSentence.castLE`: finite-variable sentences, sentence translation, satisfaction on arbitrary carriers, and weakening.
- `PaperLib.FirstOrder.Language.FinVarEquiv`, `PaperLib.FirstOrder.Language.FinVarDistinguishable`, `PaperLib.FirstOrder.Language.not_finVarDistinguishable_iff_finVarEquiv`, `PaperLib.FirstOrder.Language.Equiv.finVarEquiv`: `FO^k`-equivalence and distinguishability.
- `PaperLib.FirstOrder.Language.finVarEquiv_one_bot_top_fin_two`, `PaperLib.FirstOrder.Language.finVarDistinguishable_two_bot_top_fin_two`, `PaperLib.FirstOrder.Language.exists_finVarDistinguishable_separation_fin_two`: nontrivial `Fin 2` witnesses separating `FinVarDistinguishable` and `¬ FinVarDistinguishable`.

**Literature-linked results**

- *theorem, close match* — Proves valuation locality, semantic fidelity of translating FO^k into standard first-order logic, monotonicity across variable budgets, isomorphism invariance, and a 1-vs-2-variable graph separation. (6 declarations; Libkin 2004)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Otto 1997](https://doi.org/10.1007/978-3-662-21676-7), *Bounded Variable Logics and Counting*; [Hodkinson 1993](https://openalex.org/W97833618), *Finite variable logics.*; [Immerman & Kozen 1989](https://doi.org/10.1016/0890-5401(89)90055-2), *Definability with bounded number of bound variables*


### Gaifman Graphs, Metric Balls, and Geodesic Neighborhood Substructures

`PaperLib.ModelTheory.FiniteModelTheory.Gaifman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/Gaifman.lean) · 43 public theorems · 10 definitions · 793 lines

This module develops the foundational theory of Gaifman graphs (primal graphs), Gaifman metric balls, tuple neighborhoods, and induced Gaifman ball substructures for arbitrary first-order structures, together with geodesic distance preservation inside neighborhoods and canonical nested ball isomorphisms.

**Main declarations**

- `PaperLib.FirstOrder.Language.gaifmanGraph`, `PaperLib.FirstOrder.Language.gaifmanGraph_def`, `PaperLib.FirstOrder.Language.gaifmanGraph_adj`, `PaperLib.FirstOrder.Language.gaifmanGraph_eq_bot_of_isEmpty_relations`, `PaperLib.FirstOrder.Language.gaifmanGraph_empty`, `PaperLib.FirstOrder.Language.gaifmanGraph_le_of_relMap_imp`, `PaperLib.FirstOrder.Language.EmbeddingClass.gaifmanGraphHom`, `PaperLib.FirstOrder.Language.EmbeddingClass.gaifmanGraphHom_apply`, `PaperLib.FirstOrder.Language.EmbeddingClass.edist_gaifmanGraph_le`, `PaperLib.FirstOrder.Language.Equiv.gaifmanGraphIso`, `PaperLib.FirstOrder.Language.Equiv.gaifmanGraphIso_apply`, `PaperLib.FirstOrder.Language.Equiv.gaifmanGraphIso_symm_apply`, `PaperLib.FirstOrder.Language.Equiv.edist_gaifmanGraph_eq`, `PaperLib.FirstOrder.Language.gaifmanGraph_graph_eq`: the Gaifman graph of a first-order structure, functoriality along injective homomorphisms and isomorphisms, and coincidence with the ambient graph for `FirstOrder.Language.graph`.
- `PaperLib.FirstOrder.Language.inducedSubstructure`, `PaperLib.FirstOrder.Language.inducedSubstructure_def`, `PaperLib.FirstOrder.Language.mem_inducedSubstructure`, `PaperLib.FirstOrder.Language.coe_inducedSubstructure`, `PaperLib.FirstOrder.Language.inducedSubstructure_univ`, `PaperLib.FirstOrder.Language.inducedSubstructure_mono`, `PaperLib.FirstOrder.Language.edist_le_edist_inducedSubstructure`: induced substructures on arbitrary subsets in relational languages and monotonicity of Gaifman extended distance under substructure inclusion.
- `PaperLib.FirstOrder.Language.gaifmanBall`, `PaperLib.FirstOrder.Language.gaifmanBall_def`, `PaperLib.FirstOrder.Language.mem_gaifmanBall_iff`, `PaperLib.FirstOrder.Language.self_mem_gaifmanBall`, `PaperLib.FirstOrder.Language.gaifmanBall_zero`, `PaperLib.FirstOrder.Language.gaifmanBall_mono`, `PaperLib.FirstOrder.Language.gaifmanTupleBall`, `PaperLib.FirstOrder.Language.gaifmanTupleBall_def`, `PaperLib.FirstOrder.Language.mem_gaifmanTupleBall_iff`, `PaperLib.FirstOrder.Language.gaifmanBall_subset_gaifmanTupleBall`, `PaperLib.FirstOrder.Language.apply_mem_gaifmanTupleBall`, `PaperLib.FirstOrder.Language.gaifmanTupleBall_zero`, `PaperLib.FirstOrder.Language.gaifmanTupleBall_zero_arity`, `PaperLib.FirstOrder.Language.gaifmanTupleBall_mono`, `PaperLib.FirstOrder.Language.gaifmanBallSubstructure`, `PaperLib.FirstOrder.Language.gaifmanBallSubstructure_def`, `PaperLib.FirstOrder.Language.mem_gaifmanBallSubstructure_iff`, `PaperLib.FirstOrder.Language.coe_gaifmanBallSubstructure`, `PaperLib.FirstOrder.Language.coe_gaifmanBallSubstructure_zero`, `PaperLib.FirstOrder.Language.gaifmanBallSubstructure_mono`, `PaperLib.FirstOrder.Language.apply_mem_gaifmanBallSubstructure`: closed Gaifman balls around points and tuples and their induced substructures.
- `PaperLib.FirstOrder.Language.edist_gaifmanBallSubstructure_eq`, `PaperLib.FirstOrder.Language.edist_gaifmanBallSubstructure_center_eq`, `PaperLib.FirstOrder.Language.edist_gaifmanBallSubstructure_single_center_eq`, `PaperLib.FirstOrder.Language.gaifmanBallSubstructureNestedIso`, `PaperLib.FirstOrder.Language.gaifmanBallSubstructureNestedIso_apply`, `PaperLib.FirstOrder.Language.gaifmanBallSubstructureNestedIso_symm_apply`, `PaperLib.FirstOrder.Language.Equiv.gaifmanBallSubstructureIso`, `PaperLib.FirstOrder.Language.Equiv.gaifmanBallSubstructureIso_apply`, `PaperLib.FirstOrder.Language.Equiv.gaifmanBallSubstructureIso_symm_apply`: geodesic distance preservation within Gaifman ball substructures, nested ball isomorphism for `m ≤ R`, and isomorphism equivariance.
- `PaperLib.FirstOrder.Language.exists_edist_gaifmanBallSubstructure_strict_gt`: concrete sharpness witness on `Fin 4`.

**Literature-linked results**

- *theorem, close match* — Proves functoriality of Gaifman graphs and metric distances under embeddings and isomorphisms, geodesic distance preservation inside Gaifman ball substructures, and nested ball isomorphism transfer. (7 declarations; Gaifman 1982)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Gaifman 1982](https://doi.org/10.1016/s0049-237x(08)71879-2), *On Local and Non-Local Properties*


### Gaifman's Locality Theorem (Syntactic Normal Form)

`PaperLib.ModelTheory.FiniteModelTheory.GaifmanLocality.NormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/GaifmanLocality/NormalForm.lean) · 24 public theorems · 36 definitions · 1,491 lines

This module proves Gaifman's locality theorem over any finite relational signature `L` (with no function symbols), presented by a finite enumeration `rels : List (Σ n, L.Relations n)`:

1. `elimExistsLocal` (`realize_elimExistsLocal_iff`, `isBoolComb_elimExistsLocal`): computable elimination of an existential quantifier in front of an `r`-local formula into a Boolean combination of `r`-local formulas, `(7r + 3)`-local formulas, and basic local sentences of radius `2r + 1` and threshold `1 ≤ q ≤ k + 1`.
2. `gaifmanNormalForm` (`realize_gaifmanNormalForm_iff`, `isBoolComb_gaifmanNormalForm`): computable reduction of every `k`-variable formula `φ` of quantifier rank at most `ν` to a logically equivalent Boolean combination of `r`-local formulas around `Fin k` and basic local sentences with explicit bounds `r ≤ gaifmanRadius ν = (7^ν - 1)/2 ≤ 7^ν` and `1 ≤ q ≤ k + ν`.
3. `gaifmanSentenceNormalForm` (`realize_gaifmanSentenceNormalForm_iff`, `isBoolComb_gaifmanSentenceNormalForm`): computable sentence normal form when `L` has no `0`-ary relation symbols, reducing `φ : L.Sentence` to a Boolean combination of basic local sentences with `r ≤ gaifmanRadius ν` and `1 ≤ q ≤ ν`.

**Main declarations**

- `PaperLib.FirstOrder.Language.IsBoolComb`: closure of a class of formulas under `⊥`, `⟹`, and derived Boolean connectives.
- `PaperLib.FirstOrder.Language.IsGaifmanAtom`: bounded-radius and bounded-threshold Gaifman normal form atoms.
- `PaperLib.FirstOrder.Language.gaifmanRadius`: explicit Gaifman locality radius `(7^ν - 1) / 2`.
- `PaperLib.FirstOrder.Language.elimExistsLocal`, `PaperLib.FirstOrder.Language.realize_elimExistsLocal_iff`, `PaperLib.FirstOrder.Language.isBoolComb_elimExistsLocal`.
- `PaperLib.FirstOrder.Language.gaifmanNormalForm`, `PaperLib.FirstOrder.Language.realize_gaifmanNormalForm_iff`, `PaperLib.FirstOrder.Language.isBoolComb_gaifmanNormalForm`, `PaperLib.FirstOrder.Language.isBoolComb_gaifmanNormalForm_pow`.
- `PaperLib.FirstOrder.Language.evalEmpty`, `PaperLib.FirstOrder.Language.realize_evalEmpty`, `PaperLib.FirstOrder.Language.IsBasicLocalSentenceAtom`, `PaperLib.FirstOrder.Language.gaifmanSentenceNormalForm`, `PaperLib.FirstOrder.Language.realize_gaifmanSentenceNormalForm_iff`, `PaperLib.FirstOrder.Language.isBoolComb_gaifmanSentenceNormalForm`, `PaperLib.FirstOrder.Language.isBoolComb_gaifmanSentenceNormalForm_pow`.

**Literature-linked results**

- *theorem, close match* — Proves Gaifman's locality theorem in computable syntactic normal form with explicit radius and threshold bounds, together with sentence normal form without 0-ary relations. (9 declarations; Gaifman 1982)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Gaifman 1982](https://doi.org/10.1016/s0049-237x(08)71879-2), *On Local and Non-Local Properties*


### Syntactic Gaifman Distance Formulas and Ball Relativization

`PaperLib.ModelTheory.FiniteModelTheory.GaifmanLocality.Relativization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/GaifmanLocality/Relativization.lean) · 25 public theorems · 11 definitions · 617 lines

This module develops computable first-order syntactic formulas for Gaifman adjacency, bounded Gaifman graph distance, and tuple-neighborhood membership over any finite relational signature presented by an enumeration `rels : List (Σ n, L.Relations n)`, together with quantifier relativization to closed Gaifman balls (`ballRelativize`), local formulas (`IsLocalFormula`), and basic local sentences (`basicLocalSentence`, `IsBasicLocalSentence`).

**Main declarations**

- `PaperLib.FirstOrder.Language.BoundedFormula.instPair`, `PaperLib.FirstOrder.Language.BoundedFormula.instSingle`: capture-free instantiation of 1-variable and 2-variable `L`-formulas at arbitrary free or bound variable slots.
- `PaperLib.FirstOrder.Language.gaifmanAdjFormula`, `PaperLib.FirstOrder.Language.gaifmanDistFormula`, `PaperLib.FirstOrder.Language.gaifmanTupleDistFormulaAt`, `PaperLib.FirstOrder.Language.gaifmanTupleDistFormula`: computable syntactic formulas for Gaifman adjacency, bounded distance `edist u v ≤ r`, and tuple-neighborhood membership `w ∈ B_r(x)`, with semantic correctness theorems `realize_gaifmanAdjFormula`, `realize_gaifmanDistFormula`, `realize_gaifmanTupleDistFormulaAt`, and `realize_gaifmanTupleDistFormula`.
- `PaperLib.FirstOrder.Language.ballRelativize`, `PaperLib.FirstOrder.Language.IsLocalFormula`, `PaperLib.FirstOrder.Language.basicLocalSentence`, `PaperLib.FirstOrder.Language.IsBasicLocalSentence`: ball relativization, local formulas, and basic local sentences.
- `PaperLib.FirstOrder.Language.realize_ballRelativize_iff`, `PaperLib.FirstOrder.Language.realize_ballRelativize_formula_iff`, `PaperLib.FirstOrder.Language.realize_ballRelativize_ballRelativize_iff`, `PaperLib.FirstOrder.Language.realize_ballRelativize_gaifmanBallSubstructure_iff`: semantic characterization via `gaifmanBallSubstructure`, commutation with Boolean connectives, nested ball relativization for `r₁ ≤ r₂`, and ball relativization inside larger neighborhoods.

**Literature-linked results**

- *theorem, close match* — Proves semantic correctness of syntactic distance formulas, ball relativization characterization on induced Gaifman ball substructures, and nested ball relativization identities. (7 declarations; Gaifman 1982)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Gaifman 1982](https://doi.org/10.1016/s0049-237x(08)71879-2), *On Local and Non-Local Properties*


### Semantic Gaifman Locality and Separation Witnesses

`PaperLib.ModelTheory.FiniteModelTheory.GaifmanLocality.SemanticLocality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/GaifmanLocality/SemanticLocality.lean) · 6 public theorems · 8 definitions · 363 lines

This module proves the in-structure semantic locality corollary of Gaifman's locality theorem together with concrete non-vacuity and separation witnesses showing that basic local sentences are essential in Gaifman normal form:

1. `realize_eq_of_gaifmanBallSubstructure_equiv`: if `φ` is an `L`-formula of quantifier rank at most `ν` over a finite relational language `L`, `r := gaifmanRadius ν = (7^ν - 1)/2`, and two `k`-tuples `a, b : Fin k → M` admit an `L`-isomorphism between their `r`-neighborhood substructures `gaifmanBallSubstructure L M a r ≃[L] gaifmanBallSubstructure L M b r` sending `a i ↦ b i`, then `Formula.Realize φ a ↔ Formula.Realize φ b`.
2. `not_exists_localBoolComb_equiv_unaryWitnessFormula`: over a single unary predicate signature `unaryLanguage`, `∃ y, P y` witnesses non-vacuity of Gaifman normal form on a `2`-element structure (`unaryWitness_true_on_structOne`) and separates it from every Boolean combination of `r`-local formulas around `x₀` alone (`unaryStructOne_iff_unaryStructTwo_local`).

**Main declarations**

- `PaperLib.FirstOrder.Language.realize_eq_of_gaifmanBallSubstructure_equiv`.
- `PaperLib.FirstOrder.Language.UnarySymbol`, `PaperLib.FirstOrder.Language.unaryLanguage`, `PaperLib.FirstOrder.Language.unaryRels`, `PaperLib.FirstOrder.Language.unaryWitnessFormula`, `PaperLib.FirstOrder.Language.unaryStructOne`, `PaperLib.FirstOrder.Language.unaryStructTwo`, `PaperLib.FirstOrder.Language.unaryWitness_true_on_structOne`, `PaperLib.FirstOrder.Language.unaryStructOne_iff_unaryStructTwo_local`, `PaperLib.FirstOrder.Language.not_exists_localBoolComb_equiv_unaryWitnessFormula`.

**Literature-linked results**

- *theorem, close match* — Proves in-structure neighborhood locality and necessity of basic local sentences in Gaifman normal form. (4 declarations; Gaifman 1982)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Gaifman 1982](https://doi.org/10.1016/s0049-237x(08)71879-2), *On Local and Non-Local Properties*


### Separated Substructures and Syntactic Disjoint-Union Splitting

`PaperLib.ModelTheory.FiniteModelTheory.GaifmanLocality.SeparatedSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/GaifmanLocality/SeparatedSplit.lean) · 11 public theorems · 17 definitions · 907 lines

This module formalizes separated pairs of subsets in a relational first-order structure (`SeparatedSubsets`), proves separation of far Gaifman neighborhoods (`separatedSubsets_gaifmanTupleBall_gaifmanBall`), constructs the computable Feferman–Vaught-style syntactic splitting `splitSep` over separated induced substructures together with its semantic correctness theorem `realize_splitSep_iff`, and derives far-ball local formula decomposition `farDecomp` (`realize_farDecomp_iff`).

**Main declarations**

- `PaperLib.FirstOrder.Language.SeparatedSubsets`: separation of two subsets `A, B ⊆ M` (disjoint carriers and no `L`-relation tuple of arity `≥ 1` meeting both `A` and `B`).
- `PaperLib.FirstOrder.Language.separatedSubsets_gaifmanTupleBall_gaifmanBall`, `PaperLib.FirstOrder.Language.gaifmanTupleBall_union_gaifmanBall_eq`: separation of `B_r(ā)` and `B_r(b)` whenever `edist (a i) b > 2r + 1` for all `i`, and union identity `B_r(ā) ∪ B_r(b) = B_r(ā, b)`.
- `PaperLib.FirstOrder.Language.BoundedFormula.ofFormula`, `PaperLib.FirstOrder.Language.BoundedFormula.toFormula`: round-trip conversions between `L.Formula (Fin k)` and `L.BoundedFormula Empty k`.
- `PaperLib.FirstOrder.Language.orPairs`, `PaperLib.FirstOrder.Language.andPairs`, `PaperLib.FirstOrder.Language.negPairs`, `PaperLib.FirstOrder.Language.subMasksLeft`, `PaperLib.FirstOrder.Language.forallLeft`, `PaperLib.FirstOrder.Language.subMasksRight`, `PaperLib.FirstOrder.Language.forallRight`, `PaperLib.FirstOrder.Language.splitSep`: computable syntactic splitting over separated induced substructures and its correctness theorem `realize_splitSep_iff`.
- `PaperLib.FirstOrder.Language.farDecomp`, `PaperLib.FirstOrder.Language.realize_farDecomp_iff`: computable far-ball local formula decomposition around `(ā, b)`.

**Literature-linked results**

- *theorem, close match* — Proves separation of far Gaifman neighborhoods and semantic correctness of syntactic splitting over separated substructures and far-ball local decomposition. (4 declarations; Gaifman 1982)

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Gaifman 1982](https://doi.org/10.1016/s0049-237x(08)71879-2), *On Local and Non-Local Properties*


### Edge-Labelled Graph Databases, Two-Way Expansions, and Path Reachability

`PaperLib.ModelTheory.FiniteModelTheory.GraphDatabase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/GraphDatabase.lean) · 84 public theorems · 22 definitions · 1,054 lines

This module develops foundational structures and theorems for edge-labelled directed graph databases over an arbitrary vertex universe `V : Type u` and label alphabet `A : Type v`:

1. **Graph databases (`GraphDatabase`)**: edge-labelled directed graphs `G` with typed adjacency `G.adj x a y : Prop`, per-label binary relation `G.AdjRel a`, and underlying irreflexive undirected adjacency `G.UndirectedAdj`.
2. **Two-way expansion (`GraphDatabase.twoWay`)**: symmetric expansion over `TwoWayLetter A` orienting forward letters `fwd a` along `G.adj x a y` and backward letters `bwd a` along `G.adj y a x`, together with double-expansion transport along `TwoWayLetter.flip`.
3. **Labelled paths (`GraphDatabase.PathWord`) and regular path queries (`GraphDatabase.PathInLang`)**: inductive word-labelled walks, concatenation splitting, two-way word reversal (`pathWord_twoWay_invWord_iff`), one-way path restriction (`pathWord_twoWay_map_fwd_iff`), language reachability `G.PathInLang L x y`, monotonicity, concatenation, and two-way language inversion (`pathInLang_twoWay_inv_iff`).
4. **Homomorphisms (`GraphDatabase.Hom`)**: structure-preserving vertex maps functorial with respect to `twoWay`, `PathWord`, and `PathInLang`, alongside strong-onto homomorphisms (`Hom.IsStrongOnto`) lifting paths back along surjective vertex maps.
5. **Disjoint unions (`GraphDatabase.sum`, `GraphDatabase.sigma`) and induced subdatabases (`GraphDatabase.induce`)**: binary and indexed disjoint sums with component isolation and path lifting in both `sum`/`sigma` and their two-way expansions, induced subdatabases, canonical empty/singleton databases, and explicit reachability/non-reachability witnesses.

**Main declarations**

- `ModelTheory.GraphDatabase`, `ModelTheory.GraphDatabase.AdjRel`, `ModelTheory.GraphDatabase.UndirectedAdj`: edge-labelled directed graph databases and associated adjacency relations.
- `ModelTheory.GraphDatabase.twoWay`, `ModelTheory.GraphDatabase.twoWay_adj_fwd`, `ModelTheory.GraphDatabase.twoWay_adj_bwd`, `ModelTheory.GraphDatabase.twoWay_twoWay_adj`: two-way expansion over `TwoWayLetter A`.
- `ModelTheory.GraphDatabase.PathWord`, `ModelTheory.GraphDatabase.pathWord_nil_iff`, `ModelTheory.GraphDatabase.pathWord_singleton_iff`, `ModelTheory.GraphDatabase.pathWord_append_iff`, `ModelTheory.GraphDatabase.pathWord_twoWay_invWord_iff`, `ModelTheory.GraphDatabase.pathWord_twoWay_map_fwd_iff`: labelled walk algebra and two-way reversal/one-way restriction.
- `ModelTheory.GraphDatabase.PathInLang`, `ModelTheory.GraphDatabase.pathInLang_iff`, `ModelTheory.GraphDatabase.PathInLang.mono`, `ModelTheory.GraphDatabase.PathInLang.trans_mul`, `ModelTheory.GraphDatabase.pathInLang_twoWay_inv_iff`, `ModelTheory.GraphDatabase.pathInLang_twoWay_of_isOneWay`: language-constrained path queries.
- `ModelTheory.GraphDatabase.Hom`, `ModelTheory.GraphDatabase.Hom.twoWay`, `ModelTheory.GraphDatabase.Hom.map_pathWord`, `ModelTheory.GraphDatabase.Hom.map_pathInLang`, `ModelTheory.GraphDatabase.Hom.IsStrongOnto`, `ModelTheory.GraphDatabase.Hom.IsStrongOnto.lift_pathInLang`: graph database homomorphisms and path lifting.
- `ModelTheory.GraphDatabase.sum`, `ModelTheory.GraphDatabase.sigma`, `ModelTheory.GraphDatabase.pathWord_sum_inl_iff`, `ModelTheory.GraphDatabase.pathWord_sum_twoWay_inl_iff`, `ModelTheory.GraphDatabase.pathWord_sigma_iff`, `ModelTheory.GraphDatabase.pathWord_sigma_twoWay_iff`, `ModelTheory.GraphDatabase.pathInLang_sum_twoWay_inl_iff`, `ModelTheory.GraphDatabase.pathInLang_sigma_twoWay_iff`, `ModelTheory.GraphDatabase.induce`: disjoint unions, component isolation, and induced subdatabases.
- `ModelTheory.GraphDatabase.emptyDB`, `ModelTheory.GraphDatabase.singletonDB`, `ModelTheory.GraphDatabase.WitnessLabel`, `ModelTheory.GraphDatabase.academicWitnessDB`, `ModelTheory.GraphDatabase.academicWitness_path`, `ModelTheory.GraphDatabase.sum_inl_inr_not_pathInLang`: canonical constructors and concrete reachability witnesses.

**Literature-linked results**

- *theorem, close match* — Concatenation splitting, two-way word/language inversion, one-way restriction, forward preservation under homomorphisms, and path lifting along strong-onto homomorphisms. (7 declarations; Mendelzon & Wood 1995; Calvanese, De Giacomo, Lenzerini & Vardi 2002; Barceló, Romero & Vardi 2016)

**Sources**: [Mendelzon & Wood 1995](https://doi.org/10.1137/s009753979122370x), *Finding regular simple paths in graph databases*; [Calvanese, De Giacomo, Lenzerini & Vardi 2002](https://doi.org/10.1006/jcss.2001.1805), *Rewriting of regular expressions and regular path queries*; [Barceló, Romero & Vardi 2016](https://doi.org/10.1137/15m1034714), *Semantic acyclicity on graph databases*; Abiteboul, Hull & Vianu 1995, *Foundations of Databases*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Incidence Cycles and High-Girth Relational Structures (Sparse Incomparability)

`PaperLib.ModelTheory.FiniteModelTheory.HighGirthStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/HighGirthStructure.lean) · 16 public theorems · 16 definitions · 1,485 lines

This module defines incidence cycles (Berge cycles in the bipartite vertex-tuple incidence multigraph, including length-`1` self-loops arising from repeated coordinates in a single active tuple) and girth for Boolean relational structures, and proves the Feder--Vardi / Nešetřil--Rödl sparse incomparability theorem under standard Lean axioms: for every finite signature `σ`, all finite Boolean `σ`-structures `G` and `H` with `G ↛ H`, and every `l : ℕ`, there exists a finite Boolean `σ`-structure `G'` admitting a homomorphism `G' → G`, admitting no homomorphism `G' → H`, and containing no incidence cycle of length strictly less than `l`. As an immediate corollary, if `G` is a finite core containing an incidence cycle and `G ↛ H`, there exists `G'` strictly below `G` in the homomorphism preorder (`G' → G` and `G ↛ G'`) with `G' ↛ H`.

**Main definitions**

- `PaperLib.RelStruct.Hyperedge`: tagged active tuples `⟨r, t⟩` of a Boolean relational structure with `G.interp r t = true`.
- `PaperLib.RelStruct.HasIncidenceCycle`: existence of an incidence (Berge) cycle of length `m ≥ 1` in a Boolean relational structure.
- `PaperLib.RelStruct.HasCycle`: existence of an incidence cycle of some length `m ≥ 1`.
- `PaperLib.RelStruct.HasGirthAtLeast`: absence of all incidence cycles of length strictly less than `l`.

**Main results**

- `PaperLib.RelStruct.hasIncidenceCycle_one_iff`: a length-`1` incidence cycle is equivalently an active tuple with a repeated coordinate (`¬ Function.Injective t`).
- `PaperLib.RelStruct.hasIncidenceCycle_iff_of_two_le`: for `m ≥ 2`, an incidence cycle of length `m` is equivalently `m` distinct vertices `x₀, ..., x_{m-1}` and `m` distinct active tuples `e₀, ..., e_{m-1}` with `x_j, x_{(j+1) mod m} ∈ Set.range e_j` for all `j`.
- `PaperLib.RelStruct.HasIncidenceCycle.of_injective_hom`: injective homomorphisms preserve incidence cycles of every length.
- `PaperLib.FinRelStruct.exists_highGirth_hom_and_not_hom`: sparse incomparability lemma for finite Boolean relational structures (via the probabilistic method with deletion on random `N`-lifts).
- `PaperLib.FinRelStruct.exists_highGirth_hom_iff`: for any finite Boolean `σ`-structures `G, H` and `l : ℕ`, there exists `G'` of girth at least `l` with `G' → G` and `(G' → H ↔ G → H)`.
- `PaperLib.FinRelStruct.exists_strict_hom_below_of_isCore_of_hasCycle`: a finite Boolean core with an incidence cycle and `G ↛ H` admits `G'` with `G' → G`, `G ↛ G'`, and `G' ↛ H`.

**Sources**: [Feder & Vardi 1998](https://doi.org/10.1137/s0097539794266766), *The Computational Structure of Monotone Monadic SNP and Constraint Satisfaction: A Study through Datalog and Group Theory*; [Nešetřil & Rödl 1989](https://doi.org/10.1016/0095-8956(89)90039-7), *Chromatically optimal rigid graphs*; Hell & Nešetřil 2004, *Graphs and Homomorphisms*


### Fragment-Elementary Substructures, Witness Hulls, One-Sided Preservation, and Direct Limits

`PaperLib.ModelTheory.FiniteModelTheory.ModelExistence.FragmentSubstructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/ModelExistence/FragmentSubstructure.lean) · 123 public theorems · 15 definitions · 1,086 lines

Let `A` be a fragment of `L_{ω₁ω}` and `M` an `L`-structure. This module develops bundled `A`-elementary substructures of `M` (`FirstOrder.Language.Fragment.ElementarySubstructure`), bundled `A`-elementary witness hulls (`FirstOrder.Language.Fragment.elementaryHull`), one-sided preservation and `NegationClosed` equivalences with sharp `[Nontrivial]` counterexamples on `Fin 2` over `Language.empty`, and fragment types and partial-type omission in direct limits of `A`-elementary embeddings (`FirstOrder.Language.DirectLimit.fragmentType_of`, `FirstOrder.Language.DirectLimit.omitsType_iff`, `FirstOrder.Language.DirectLimit.omitsType_of_cofinal`, `FirstOrder.Language.DirectLimit.omitsType_iff_cofinal`).

**Main declarations**

- `FirstOrder.Language.Fragment.ElementarySubstructure`, `ElementarySubstructure.inclusion`, `ElementarySubstructure.restrict`, `ElementarySubstructure.directedSup`, `ElementarySubstructure.chainSup`, `ElementarySubstructure.equivFirstOrder`, `ElementarySubstructure.toElementarySubstructure`, `ElementarySubstructure.toElementaryEmbedding`.
- `FirstOrder.Language.Fragment.elementaryHull`, `Fragment.lift_mk_elementaryHull_le`, `Fragment.lift_mk_elementaryHull_le_max`, `Fragment.instCountableElementaryHull`, `Fragment.FormationClosed.lift_mk_elementaryHull_le_max`.
- `FirstOrder.Language.aElementary_iff_forall_realize_imp`, `FirstOrder.Language.aElementary_iff_forall_fragmentType_subset`, `FirstOrder.Language.Fragment.NegationClosed.fragmentType_subset_iff`, `FirstOrder.Language.Fragment.NegationClosed.aElementary_iff_forall_realize_comp_imp`, `FirstOrder.Language.Fragment.NegationClosed.aElementary_iff_forall_fragmentType_comp_subset`, `FirstOrder.Language.Fragment.NegationClosed.aElementary_tfae`, `FirstOrder.Language.Fragment.emptySingletonZeroSubstructure`, `FirstOrder.Language.Fragment.allEqualFragment`, `FirstOrder.Language.Fragment.notAllEqualFragment`.
- `FirstOrder.Language.DirectLimit.exists_tuple_of`, `DirectLimit.fragmentType_of`, `FirstOrder.Language.DirectLimit.omitsType_iff`, `DirectLimit.omitsType_of_cofinal`, `FirstOrder.Language.DirectLimit.omitsType_iff_cofinal`.

**Literature-linked results**

- *theorem, exact match* — Two-out-of-three and directed-union laws for fragment-elementary substructures, downward Löwenheim–Skolem hull cardinality bounds, negation-closed one-sided preservation equivalences, and type omission in direct limits. (8 declarations; Keisler 1971; Barwise 1975; Hodges 1993)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Barwise 1975](https://doi.org/10.1007/978-3-662-11035-5), *Admissible Sets and Structures*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### First-Order Elementary Embeddings of Morley Expansions, Atomic Reduction, and Non-Isolation

`PaperLib.ModelTheory.FiniteModelTheory.ModelExistence.MorleyElementarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/ModelExistence/MorleyElementarity.lean) · 33 public theorems · 3 definitions · 774 lines

This module establishes the correspondence between fragment-elementary embeddings in $L_{\omega_1\omega}$ and finitary first-order elementary embeddings between canonical Morley expansions, the atomic reduction of full-fragment formulas over `⊤ : Fragment L`, and the non-isolation of Morley obstruction types over complete canonical theories:

- **Rigidity and `A`-elementary restriction**: Every quantifier-free `(morleyize L A)`-embedding between `morleyExpansion A N` and `morleyExpansion A M` restricts along `lhomMorleyize A` to an `A`-elementary `L`-embedding (`PaperLib.FirstOrder.Language.aElementary_embeddingReduct_of_morleyEmbedding`). More strongly, any `(morleyize L A)`-structure `S` on `N` admitting a finitary `ElementaryEmbedding` into `morleyExpansion A M` coincides literally with the canonical expansion of its `L`-reduct and restricts to an `A`-elementary `L`-embedding (`PaperLib.FirstOrder.Language.eq_morleyExpansion_reduct_of_elementaryEmbedding`, `PaperLib.FirstOrder.Language.aElementary_embeddingReduct_of_elementaryEmbedding`, `PaperLib.FirstOrder.Language.aElementary_reduct_of_elementarySubstructure`).
- **Formation-closed converse and full-fragment atomic reduction**: When `A.FormationClosed` holds, every finitary bounded `(morleyize L A)`-formula translates to an equivalent formula inside `A`, lifting any `A`-elementary `L`-embedding `f : N ↪[L] M` to a unique finitary `ElementaryEmbedding` between `morleyExpansion A N` and `morleyExpansion A M` (`Fragment.FormationClosed.morleyElementaryEmbedding`, `Fragment.FormationClosed.aElementary_iff_exists_morleyElementaryEmbedding` inside `PaperLib.FirstOrder.Language`). At `⊤ : Fragment L`, every infinitary formula `χ : (morleyize L ⊤).BoundedFormulaω Empty n` (and every finitary formula) reduces in `morleyExpansion ⊤ M` to a single Morley atom (`PaperLib.FirstOrder.Language.realize_morleyRel_unMorleyize_top`, `PaperLib.FirstOrder.Language.realize_morleyAtom_unMorleyize_top`), specializing the elementary embedding characterization to `⊤` (`PaperLib.FirstOrder.Language.aElementary_top_iff_exists_morleyElementaryEmbedding`).
- **Non-isolation over complete canonical theories**: For any nonempty `M`, no obstruction type in `morleyTypes A` is isolated over the complete first-order theory of `morleyExpansion A M` (`PaperLib.FirstOrder.Language.not_exists_isolates_morleyTypes_completeTheory`), yielding countable `A`-equivalent models in any universe via `Theory.exists_countable_model_omitting` (`PaperLib.FirstOrder.Language.exists_countable_model_completeTheory_morleyExpansion_omitting`, `PaperLib.FirstOrder.Language.exists_countable_aEquivalent_model`).

**Main definitions**

- Inside `PaperLib.FirstOrder.Language`:
- `Fragment.FormationClosed.morleyElementaryEmbedding`: canonical finitary `ElementaryEmbedding` lift of an `A`-elementary `L`-embedding over a formation-closed fragment `A`.
- `AElementary.morleyElementaryEmbedding`: specialization of the canonical elementary lift to `⊤ : Fragment L`.

**Main results**

- Inside `PaperLib.FirstOrder.Language`:
- `aElementary_embeddingReduct_of_morleyEmbedding`, `eq_morleyExpansion_reduct_of_elementaryEmbedding`, `aElementary_embeddingReduct_of_elementaryEmbedding`, `aElementary_reduct_of_elementarySubstructure`: rigidity of canonical Morley expansions and `A`-elementarity of reducts under finitary elementary embeddings and substructures.
- `Fragment.FormationClosed.aElementary_iff_exists_morleyElementaryEmbedding`, `Fragment.FormationClosed.existsUnique_morleyElementaryEmbedding`: characterization and uniqueness of finitary elementary lifts over formation-closed fragments.
- `realize_morleyRel_unMorleyize_top`, `realize_morleyAtom_unMorleyize_top`, `aElementary_top_iff_exists_morleyElementaryEmbedding`, `existsUnique_morleyElementaryEmbedding_of_aElementary_top`: full-fragment atomic reduction and characterization of `L_{ω₁ω}`-elementary embeddings.
- `not_exists_isolates_morleyTypes_completeTheory`, `exists_countable_model_completeTheory_morleyExpansion_omitting`, `exists_countable_aEquivalent_model`: non-isolation of Morley obstruction types over complete canonical theories and existence of countable `A`-equivalent models in arbitrary universes.

**Sources**: Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Delta-Zero Formulas over Nested Relations

`PaperLib.ModelTheory.FiniteModelTheory.NestedRelation.DeltaZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/NestedRelation/DeltaZero.lean) · 156 public theorems · 40 definitions · 1,400 lines

This module defines typed terms and `Δ₀` formulas over nested relational types using intrinsically typed de Bruijn bound variables (`FirstOrder.MSLanguage.BVar`) and an arbitrary typed free-variable family `α : NRType → Type v`. It provides capture-free substitution, De Morgan negation, extensionality macros (`≡_T`, `∈̃_T`, `⊆_T`), subtype-occurrence bounded quantifiers (`∀ x ∈_p t`, `∃ x ∈_p t`), Tarski semantics over general nested relational structures and standard nested relations, the Mostowski collapse invariance theorem for `Δ₀` formulas, the equivalence between general-model entailment and nested-relation entailment for `Δ₀` formulas, and a non-extensional counterexample separating primitive membership from membership up to equivalence.

**Main definitions**

- `PaperLib.NestedRelation.NRTerm`, `PaperLib.NestedRelation.NRTermIn`: typed terms built from variables, unit, pairing, and projections, with size, tuple-term predicate, variable renaming, capture-free substitution, free-variable sets, evaluation, and collapse commutation.
- `PaperLib.NestedRelation.Delta0BoundedFormula`, `PaperLib.NestedRelation.Delta0Formula`: `Δ₀` formulas built from Ur-element equalities/inequalities, Boolean connectives, and bounded quantifiers, with `IsAtomic`, `IsExistentialLeading`, De Morgan `neg`, `substTerm`, `substFree`, `substVar`, `open0`, extensionality macros (`equivExt`, `memExt`, `subsetExt`), subtype-occurrence quantifiers (`allOcc`, `exOcc`), and Tarski semantics `Realize`.

**Main results**

- `PaperLib.NestedRelation.Delta0BoundedFormula.realize_collapse_iff`, `PaperLib.NestedRelation.Delta0Formula.entails_iff_entailsStandard`: invariance of `Δ₀` truth under the typed Mostowski collapse and equivalence of general-structure entailment with standard nested-relation entailment.
- `PaperLib.NestedRelation.Delta0BoundedFormula.realize_equivExt_iff_collapse_eq`, `PaperLib.NestedRelation.Delta0BoundedFormula.exists_countermodel_memExt_not_shared_mem`: characterization of `≡_T` via collapse equality and separation of `∈̃` from primitive `∈` on general structures.

**Sources**: [Buneman, Naqvi, Tannen & Wong 1995](https://doi.org/10.1016/0304-3975(95)00024-q), *Principles of programming with complex objects and collection types*; [Wong 1996](https://doi.org/10.1006/jcss.1996.0037), *Normal Forms and Conservative Extension Properties for Query Languages over Collection Types*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Extended Delta-Zero Formulas over Nested Relations

`PaperLib.ModelTheory.FiniteModelTheory.NestedRelation.ExtDeltaZero` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/NestedRelation/ExtDeltaZero.lean) · 46 public theorems · 9 definitions · 412 lines

This module defines extended `Δ₀` formulas over nested relational types, augmenting plain `Δ₀` formulas with equality, inequality, membership, and non-membership atomic formulas at every nested relational type `T`. It provides syntactic size, De Morgan negation, the embedding from `Delta0BoundedFormula`, Tarski semantics over general and standard nested relational structures, and general-structure versus standard-structure entailment.

**Main definitions**

- `PaperLib.NestedRelation.ExtDelta0BoundedFormula`, `PaperLib.NestedRelation.ExtDelta0Formula`: inductive syntax of extended `Δ₀` formulas with typed equality/inequality (`=_T`, `≠_T`) and primitive membership (`∈_T`, `∉_T`) atoms at arbitrary nested relational types `T`.
- `PaperLib.NestedRelation.ExtDelta0BoundedFormula.size`, `PaperLib.NestedRelation.ExtDelta0BoundedFormula.neg`, `PaperLib.NestedRelation.ExtDelta0BoundedFormula.ofDelta0`, `PaperLib.NestedRelation.ExtDelta0BoundedFormula.Realize`: syntactic size, De Morgan negation, embedding of plain `Δ₀` formulas, and Tarski satisfaction.
- `PaperLib.NestedRelation.ExtDelta0Formula.Realize`, `PaperLib.NestedRelation.ExtDelta0Formula.Entails`, `PaperLib.NestedRelation.ExtDelta0Formula.EntailsStandard`: closed-binder semantics and entailment.

**Main results**

- `PaperLib.NestedRelation.ExtDelta0BoundedFormula.size_pos`: syntactic size is always positive.
- `PaperLib.NestedRelation.ExtDelta0BoundedFormula.realize_neg`: De Morgan negation corresponds to classical negation under Tarski satisfaction.
- `PaperLib.NestedRelation.ExtDelta0BoundedFormula.realize_ofDelta0_iff`: the embedding `ofDelta0` preserves and reflects Tarski satisfaction.

**Sources**: [Buneman, Naqvi, Tannen & Wong 1995](https://doi.org/10.1016/0304-3975(95)00024-q), *Principles of programming with complex objects and collection types*; [Wong 1996](https://doi.org/10.1006/jcss.1996.0037), *Normal Forms and Conservative Extension Properties for Query Languages over Collection Types*


### Nested Relational Calculus (NRC)

`PaperLib.ModelTheory.FiniteModelTheory.NestedRelation.NRC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/NestedRelation/NRC.lean) · 105 public theorems · 21 definitions · 916 lines

This module defines the well-typed syntax and standard set-theoretic semantics of the Nested Relational Calculus (`NRC`), including the singleton-extraction operator `get_T`, fragment predicates for `get`-free and `ur`-only `get` expressions, capture-free variable renaming and substitution, and standard derived macros (Booleans, conditionals, set intersection, `Δ₀`-comprehension/filtering, definability of general `get_T` from `get_ur`, and Boolean-valued equality and membership queries).

**Main definitions**

- `PaperLib.NestedRelation.NRCBoundedExpr`, `PaperLib.NestedRelation.NRCExpr`: inductive syntax of well-typed `NRC` expressions with free variables `α : NRType → Type v` and bound de Bruijn context `Γ : List NRType`, covering variables, `unit`, pairing, projections, singletons, singleton extraction `get_T`, dependent big union `⋃ {E | x ∈ E'}`, empty set, binary union, and set difference.
- `PaperLib.NestedRelation.NRCBoundedExpr.IsGetFree`, `PaperLib.NestedRelation.NRCBoundedExpr.IsUrGetOnly`: syntactic fragments restricting occurrences of `get_T`.
- `PaperLib.NestedRelation.NRCBoundedExpr.eval`, `PaperLib.NestedRelation.NRCExpr.eval`: standard evaluation over `NRVal U` parameterized by a default Ur-element `d : U`.
- `PaperLib.NestedRelation.NRCBoundedExpr.boolTrue`, `PaperLib.NestedRelation.NRCBoundedExpr.boolFalse`, `PaperLib.NestedRelation.NRCBoundedExpr.boolNot`, `PaperLib.NestedRelation.NRCBoundedExpr.condSet`, `PaperLib.NestedRelation.NRCBoundedExpr.cond`, `PaperLib.NestedRelation.NRCBoundedExpr.inter`, `PaperLib.NestedRelation.NRCBoundedExpr.filter`, `PaperLib.NestedRelation.NRCBoundedExpr.getFromUrGet`, `PaperLib.NestedRelation.NRCBoundedExpr.eqExpr`, `PaperLib.NestedRelation.NRCBoundedExpr.memExpr`: standard derived macros.

**Main results**

- `PaperLib.NestedRelation.NRCBoundedExpr.eval_filter`: evaluation correctness of `NRC` filtering.
- `PaperLib.NestedRelation.NRCBoundedExpr.isUrGetOnly_getFromUrGet` and `PaperLib.NestedRelation.NRCBoundedExpr.eval_getFromUrGet_singleton`: definability of general `get_T` from `get_ur`.
- `PaperLib.NestedRelation.NRCBoundedExpr.eval_eqExpr` and `PaperLib.NestedRelation.NRCBoundedExpr.eval_memExpr`: correctness of Boolean equality and membership queries.

**Sources**: [Buneman, Naqvi, Tannen & Wong 1995](https://doi.org/10.1016/0304-3975(95)00024-q), *Principles of programming with complex objects and collection types*; [Wong 1996](https://doi.org/10.1006/jcss.1996.0037), *Normal Forms and Conservative Extension Properties for Query Languages over Collection Types*


### Nested Relational Types, Standard Instances, General Models, and Mostowski Collapse

`PaperLib.ModelTheory.FiniteModelTheory.NestedRelation.Types` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/NestedRelation/Types.lean) · 98 public theorems · 27 definitions · 836 lines

Flags: 2 formalization caveats

This module develops the type system for nested relations built from an unspecified sort of Ur-elements and a unit type via binary products and powersets, together with subtype relations, typed subtype occurrence paths, standard (possibly infinite) nested relational values, general (possibly non-extensional) models obeying the pairing and projection axioms, and the typed Mostowski collapse into standard nested relations.

**Main definitions**

- `PaperLib.NestedRelation.NRType`: inductive grammar of nested relational types (`ur`, `unit`, `prod`, `set`), Boolean abbreviation `NRType.bool`, size, depth, monadic types `NRType.monadic`, and subtype relation `NRType.IsSubtype` with finite subtype set `NRType.subtypes`.
- `PaperLib.NestedRelation.SubtypeOcc`: intrinsically typed paths in `{1, 2, m}^*` addressing subtype occurrences within a nested relational type, with composition and `snocMem`.
- `PaperLib.NestedRelation.NRVal`: universe-polymorphic standard interpretation of nested relational types over a type `U` of Ur-elements, including Boolean values (`boolTrue`, `boolFalse`, `boolOfProp`), default inhabitants `defaultVal`, and singleton extraction `singletonGet`.
- `PaperLib.NestedRelation.NRStructure`, `PaperLib.NestedRelation.NRStructure.IsExtensional`, `PaperLib.NestedRelation.NRStructure.instNRVal`, `PaperLib.NestedRelation.NRStructure.collapse`: multi-sorted structures for nested relational signatures, extensionality, canonical standard structures on `NRVal U`, and the typed Mostowski collapse.
- `PaperLib.NestedRelation.StdVar`, `PaperLib.NestedRelation.NRSchema`: countable typed variable family and nested relational schemas.

**Main results**

- `PaperLib.NestedRelation.NRStructure.isExtensional_standard`: standard nested relational structures are extensional.
- `PaperLib.NestedRelation.NRStructure.collapse_injective_of_isExtensional` and `PaperLib.NestedRelation.NRStructure.mem_iff_collapse_mem_of_isExtensional`: injectivity and membership reflection of the typed Mostowski collapse on extensional structures.

**Sources**: [Buneman, Naqvi, Tannen & Wong 1995](https://doi.org/10.1016/0304-3975(95)00024-q), *Principles of programming with complex objects and collection types*; [Wong 1996](https://doi.org/10.1006/jcss.1996.0037), *Normal Forms and Conservative Extension Properties for Query Languages over Collection Types*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Canonical Ordered-Structure Encoding of Two-Sorted Finite Structures

`PaperLib.ModelTheory.FiniteModelTheory.OrderedEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/OrderedEncoding.lean) · 6 public theorems · 3 definitions · 165 lines

This module defines the canonical embedding of finite two-sorted relational structures into `Cslib.Logic.FO.Ordered.Structure`, enabling direct interaction between two-sorted finite model theory (`PaperLib.FiniteModelTheory`) and descriptive complexity over ordered structures (`Cslib.Logic.FO.Ordered` and `Cslib.Complexity.P`).

**Main definitions**

- `PaperLib.FiniteModelTheory.typedFOLang`: flattens a `TypedSignature` into a relational `FirstOrder.Language` where each symbol `r` of arity `(e, k)` has total arity `e + k`.
- `PaperLib.FiniteModelTheory.finStructureToOrdered`: embeds any `FinStructure sig n` (`n ≥ 1`) into a canonically ordered `typedFOLang sig`-structure on `Fin (n + 1)`.
- `PaperLib.FiniteModelTheory.Query.toOrderedQuery`: maps a two-sorted `Query sig` to its corresponding ordered query in `Cslib.Logic.FO.Ordered.Query (typedFOLang sig)`.

**Main results**

- `PaperLib.FiniteModelTheory.nonempty_vocabulary_typedFOLang`: every `TypedSignature` admits a finite `Cslib.Logic.Vocabulary` for `typedFOLang sig`.
- `PaperLib.FiniteModelTheory.finStructureToOrdered_injective`: `finStructureToOrdered` is injective on `FinStructure sig n` for every `n ≥ 1`.
- `PaperLib.FiniteModelTheory.emptyQuery_definable`: the empty query is definable in every logic extension.

**Sources**: [Grohe 2017](https://doi.org/10.1017/9781139028868), *Descriptive Complexity, Canonisation, and Definable Graph Structure Theory*


### Poset-Valued Relational Structures, Morphisms, and Cores

`PaperLib.ModelTheory.FiniteModelTheory.PosetStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/PosetStructure.lean) · 70 public theorems · 46 definitions · 875 lines

This module develops the general theory of relational structures whose relations take values in an arbitrary partially ordered set `P`, specializing at `P = Bool` to classical relational structures and at discrete partial orders to full-homomorphism structures, together with their homomorphisms, induced substructure embeddings, isomorphisms, homomorphic equivalence, finite signatures and digraph correspondence, and the existence and uniqueness up to isomorphism of cores of finite structures under standard Lean axioms.

**Main definitions**

- `PaperLib.RelStruct`: a `P`-valued relational structure of signature `ar : ι → ℕ` on domain `V`.
- `PaperLib.RelStruct.Hom`, `PaperLib.RelStruct.Embed`, `PaperLib.RelStruct.Iso`, `PaperLib.RelStruct.HomEquiv`: order-preserving homomorphisms, induced embeddings, isomorphisms, and homomorphic equivalence.
- `PaperLib.RelStruct.induce`, `PaperLib.RelStruct.deleteVertex`, `PaperLib.RelStruct.mapVal`, `PaperLib.RelStruct.mapSig`: induced substructures, single-vertex deletion, poset transport, and signature reindexing.
- `PaperLib.FinSignature`, `PaperLib.FinRelStruct`: finite signatures and finite structures on `Fin numVerts`, with `FinRelStruct.ofDigraph` and `FinRelStruct.toDigraph`.
- `PaperLib.RelStruct.IsCore`: core structures (every endomorphism is bijective).

**Main results**

- `PaperLib.RelStruct.Hom.toEmbedOfRetract`: a homomorphism admitting a retraction is an induced substructure embedding.
- `PaperLib.RelStruct.hom_mapVal_iff`: order embeddings `P ↪o P'` preserve and reflect homomorphism existence.
- `PaperLib.RelStruct.Hom.toIsoOfBijective`: on a finite vertex domain, every bijective endomorphism is an automorphism.
- `PaperLib.RelStruct.exists_core_induce`, `PaperLib.RelStruct.IsCore.iso_of_homEquiv`, `PaperLib.FinRelStruct.exists_core`: every finite poset-valued relational structure admits an induced core substructure unique up to isomorphism within its homomorphic equivalence class.
- `PaperLib.RelStruct.isCore_mapVal_iff`: order embeddings preserve and reflect coreness.

**Sources**: [Feder & Vardi 1998](https://doi.org/10.1137/s0097539794266766), *The Computational Structure of Monotone Monadic SNP and Constraint Satisfaction: A Study through Datalog and Group Theory*; Hell & Nešetřil 2004, *Graphs and Homomorphisms*


### Primitive-Positive Definability and Computable Gadget Contraction

`PaperLib.ModelTheory.FiniteModelTheory.PrimitivePositive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/PrimitivePositive.lean) · 47 public theorems · 25 definitions · 953 lines

This module develops primitive-positive (`pp`) formulas over finite relational signatures, tuple satisfaction, preservation under relational homomorphisms, primitive-positive definability `PaperLib.RelStruct.PPDefines`, deterministic connected-component minimum representatives `PaperLib.compRep` on `Fin N`, and the deterministic gadget-contraction reduction `PaperLib.ppContract` establishing `Nonempty (B'.struct.Hom A') ↔ Nonempty ((ppContract F B').struct.Hom A)`.

**Main definitions**

- `PaperLib.PPAtom`, `PaperLib.PPFormula`, `PaperLib.PPFormula.Eval`: atomic relational formulas, existential-conjunctive formulas with explicit variable equalities, and satisfaction in Boolean structures.
- `PaperLib.RelStruct.PPDefines`, `PaperLib.PPFamily`, `PaperLib.IsPPDefinition`: primitive-positive definability and explicit defining formula families.
- `PaperLib.compMinStep`, `PaperLib.compRep`, `PaperLib.compRoots`, `PaperLib.compToNew`, `PaperLib.compFromNew`: bounded-relaxation connected-component quotient on `Fin N`.
- `PaperLib.allTuples`, `PaperLib.activeGadgets`, `PaperLib.ppContract`: deterministic gadget contraction of finite Boolean relational structures.

**Main results**

- `PaperLib.PPFormula.Eval.map_hom`: primitive-positive formulas are preserved by homomorphisms.
- `PaperLib.compRep_eq_iff_eqvGen`: `N`-step label minimization computes exact equivalence-closure connected components on `Fin N`.
- `PaperLib.ppContract_hom_iff`, `PaperLib.ppContract_hom_iff_of_numVerts_eq`: whenever `F` pp-defines `A'` from `A`, `B'` maps homomorphically to `A'` if and only if `ppContract F B'` maps homomorphically to `A`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.ModelTheory.FiniteModelTheory.PrimitivePositive`: Equivalence between constant-free relational instances and domain-closed first-order structures, functorial homomorphism transport, compilation of conjunctive queries and UCQs into primitive-positive and positive existential formulas, and active-domain invariance under existential range restriction. (80 declarations; Chandra & Merlin 1977; Ebbinghaus & Flum 1995; Libkin 2004; Atserias, Dawar & Kolaitis 2006)

**Sources**: [Chandra & Merlin 1977](https://doi.org/10.1145/800105.803397), *Optimal implementation of conjunctive queries in relational data bases*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/978-3-662-03182-7), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Atserias, Dawar & Kolaitis 2006](https://doi.org/10.1145/1131342.1131344), *On preservation under homomorphisms and unions of conjunctive queries*; [Bodirsky, Chen & Pinsker 2010](https://doi.org/10.2178/jsl/1286198146), *The reducts of equality up to primitive positive interdefinability*


### Query Connectivity, Directed Acyclicity, Cores, Maximal Expansions, and Finite Redundancy

`PaperLib.ModelTheory.FiniteModelTheory.QueryRedundancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/QueryRedundancy.lean) · 45 public theorems · 15 definitions · 851 lines

This module develops structural and semantic redundancy notions for conjunctive two-way regular path queries (`C2RPQ`) and finite unions (`UC2RPQ`) over edge-labelled graph databases, all proved under standard Lean axioms:

1. **Connectivity (`IsPreconnected`, `IsConnected`)**: underlying simple-graph connectivity and nonempty variable support.
2. **Syntactic directed acyclicity and epsilon-freeness (`DirectedAdj`, `IsDirectedAcyclic`, `IsEpsilonFree`)**: syntactic source-to-target atom orientation, monotonicity under subqueries, and strict-order certificates.
3. **Query cores (`IsCore`)**: bijectivity and atom surjectivity of endomorphisms.
4. **Maximal expansions and finite redundancy (`IsMaximalExpansion`, `C2RPQ.IsFinitelyRedundant`, `UC2RPQ.IsFinitelyRedundant`)**: maximal lifted self-expansions over `Var ⊕ ℕ` and finite redundancy characterizations of conjunctive queries and finite unions thereof.
5. **Counterexample queries (`nonCoreTwoBranchQuery`, `selfLoopPlusQuery`)**: non-core tree queries, cyclic connected cores (`triangleQuery`), and non-finitely-redundant cyclic cores lacking maximal expansions.

**Main definitions**

- `PaperLib.ModelTheory.C2RPQ.IsPreconnected`, `PaperLib.ModelTheory.C2RPQ.IsConnected`: connectivity of the underlying simple graph of a `C2RPQ`.
- `PaperLib.ModelTheory.C2RPQ.DirectedAdj`, `PaperLib.ModelTheory.C2RPQ.IsDirectedAcyclic`, `PaperLib.ModelTheory.C2RPQ.IsEpsilonFree`: syntactic directed atom adjacency, directed acyclicity, and epsilon-freeness.
- `PaperLib.ModelTheory.C2RPQ.IsCore`: endomorphism-injective query cores.
- `PaperLib.ModelTheory.C2RPQ.IsMaximalExpansion`: maximal lifted expansions over `Var ⊕ ℕ` under containment.
- `PaperLib.ModelTheory.C2RPQ.IsFinitelyRedundant`, `PaperLib.ModelTheory.UC2RPQ.IsFinitelyRedundant`: finite redundancy for `C2RPQ` and `UC2RPQ`.
- `PaperLib.ModelTheory.C2RPQ.nonCoreTwoBranchQuery`, `PaperLib.ModelTheory.C2RPQ.selfLoopPlusQuery`: concrete counterexample queries.

**Main results**

- `PaperLib.ModelTheory.C2RPQ.isConnected_iff_isPreconnected_and_nonempty`: characterization of connected queries by preconnectivity and nonempty variable support.
- `PaperLib.ModelTheory.C2RPQ.IsDirectedAcyclic.of_isSubquery`, `PaperLib.ModelTheory.C2RPQ.IsDirectedAcyclic.of_strictOrder`, `PaperLib.ModelTheory.C2RPQ.IsEpsilonFree.of_isSubquery`, `PaperLib.ModelTheory.C2RPQ.IsConjunctiveQuery.isEpsilonFree`: subquery monotonicity, strict-order criterion for directed acyclicity, and epsilon-freeness results.
- `PaperLib.ModelTheory.C2RPQ.isCore_iff_bijOn`, `PaperLib.ModelTheory.C2RPQ.isCore_iff_surjOn`, `PaperLib.ModelTheory.C2RPQ.IsCore.atom_surjective`: finite-core characterizations.
- `PaperLib.ModelTheory.C2RPQ.IsConjunctiveQuery.isMaximalExpansion_self`, `PaperLib.ModelTheory.C2RPQ.IsConjunctiveQuery.isFinitelyRedundant`, `PaperLib.ModelTheory.UC2RPQ.isFinitelyRedundant_iff_forall_mem`: maximal expansions and finite redundancy of conjunctive queries and finite unions.
- `PaperLib.ModelTheory.C2RPQ.triangleQuery_isConnected`, `PaperLib.ModelTheory.C2RPQ.triangleQuery_isCore`, `PaperLib.ModelTheory.C2RPQ.triangleQuery_not_isDirectedAcyclic`, `PaperLib.ModelTheory.C2RPQ.nonCoreTwoBranchQuery_not_isCore`, `PaperLib.ModelTheory.C2RPQ.selfLoopPlusQuery_not_isFinitelyRedundant`, `PaperLib.ModelTheory.C2RPQ.selfLoopPlusQuery_no_maximalExpansion`: separation results.

**Literature-linked results**

- *theorem, close match* — Endomorphism bijectivity/surjectivity characterizations of finite query cores, semantic equivalence of containing expansions over maximal expansions, finite redundancy of conjunctive queries and finite unions, and cyclic regular-path counterexamples. (9 declarations; Hell & Nešetřil 1992; Barceló, Romero & Vardi 2016; Barceló, Figueira & Romero 2019)

**Sources**: [Hell & Nešetřil 1992](https://doi.org/10.1016/0012-365x(92)90282-k), *The core of a graph*; [Barceló, Romero & Vardi 2016](https://doi.org/10.1137/15m1034714), *Semantic acyclicity on graph databases*; [Barceló, Figueira & Romero 2019](https://doi.org/10.4230/lipics.icalp.2019.104), *Boundedness of Conjunctive Regular Path Queries*; Abiteboul, Hull & Vianu 1995, *Foundations of Databases*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### C2RPQ Variable Restriction, Equality Collapse, Atom Refinement, and Symmetrization

`PaperLib.ModelTheory.FiniteModelTheory.QueryRefinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/QueryRefinement.lean) · 91 public theorems · 26 definitions · 1,493 lines

This module develops atom refinement chains, variable restriction, equality collapse, effective query refinements, and query-class closure predicates for conjunctive two-way regular path queries (`C2RPQ`, `EffectiveC2RPQ`) over `ModelTheory.GraphDatabase`:

1. **Atom chains and condensations on `FinNFA (TwoWayLetter A)` (`PaperLib.FinNFA.AtomStep`, `PaperLib.FinNFA.AtomChain`)**: inductive chains of length at least `1` stepping through point-to-point sublanguages `M.sublanguage q q'` or singleton forward/backward letters, together with soundness into `G.twoWay.PathInLang (M.sublanguage q₀ qₙ)` (`PaperLib.FinNFA.AtomChain.pathWord`) and contiguous subchain condensation (`PaperLib.FinNFA.AtomChain.condense`, `PaperLib.FinNFA.AtomChain.condense_contained`).
2. **Strong-onto homomorphisms on variables (`C2RPQ.Hom.IsStrongOntoVars`) and variable restriction (`C2RPQ.restrictVars`, `C2RPQ.Hom.restrictVars`)**: surjectivity onto `γ₂.vars` and `γ₂.atoms`, equivalence with `IsStrongOnto` on `restrictVars`, semantic equivalence (`restrictVars_semEquiv`), and exact preservation of syntactic treewidth and pathwidth (`restrictVars_hasTreewidthLe_iff`, `restrictVars_hasPathwidthLe_iff`).
3. **Equality-atom queries and collapse (`PaperLib.ModelTheory.EqC2RPQ`)**: queries augmented with variable equality pairs `eqAtoms`, generated equivalence relation `EqC2RPQ.Rel` via `Relation.EqvGen`, quotient collapse `EqC2RPQ.collapse : C2RPQ (Quot γ.Rel) A n`, and exact satisfaction equivalence (`EqC2RPQ.collapse_satisfies_iff`).
4. **Effective query refinements (`EffectiveC2RPQ.IsAtomRefinementLe`, `EffectiveC2RPQ.IsRefinementLe`, `EffectiveC2RPQ.IsRefinement`)**: bounded and unbounded refinements obtained by replacing atoms of an `EffectiveC2RPQ` with equality atoms or `PaperLib.FinNFA.AtomChain`s (with fresh, pairwise distinct intermediate variables in `Sum.inr`) and collapsing equalities, containment soundness (`EffectiveC2RPQ.IsRefinement.contained`), and embedding of every `C2RPQ.IsExpansion` as a refinement (`EffectiveC2RPQ.isExpansion_isRefinement`).
5. **Two-way symmetrization (`C2RPQ.symmetrize`), collapsed expansions (`C2RPQ.IsCollapsedExpansion`), and query-class closure predicates (`C2RPQ.IsClosedUnderExpansions`, `C2RPQ.IsClosedUnderCollapsedExpansions`, `C2RPQ.IsClosedUnderSubqueries`, `C2RPQ.IsClosedUnderSymmetrize`)**: semantic and width preservation under symmetrization, containment and conjunctive/one-way preservation for collapsed expansions, and concrete positive and negative witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`AtomStep`, `atomStep_def`, `atomStep_iff`, `AtomStep.sublanguage`, `AtomStep.fwd`, `AtomStep.bwd`, `AtomStep.le_sublanguage`, `AtomChain`, `AtomChain.one_le_length`, `AtomChain.append`, `AtomChain.mapVars`, `AtomChain.pathWord`, `AtomChain.condense`, `AtomChain.condense_full`, `AtomChain.condense_contained`, `IsStrongOntoVars`, `isStrongOntoVars_def`, `isStrongOntoVars_iff`, `IsStrongOnto.isStrongOntoVars`, `IsStrongOntoVars.contained`, `restrictVars`, `restrictVars_def`, `restrictVars_outVars`, `restrictVars_atoms`, `mem_restrictVars_atoms_iff`, `restrictVars_vars`, `restrictVars_mapVars_val`, `restrictVars_satisfies_iff`, `restrictVars_semEquiv`, `restrictVars_hasTreewidthLe_iff`, `restrictVars_hasPathwidthLe_iff`, `Hom.restrictVars`, `Hom.restrictVars_coe`, `Hom.restrictVars_def`, `Hom.restrictVars_apply`, `Hom.isStrongOntoVars_iff_restrictVars`, `EqC2RPQ`, `Rel`, `rel_def`, `rel_refl` …

**Literature-linked results**

- *theorem, close match* — Subchain condensation soundness, variable-restriction and symmetrization width invariance, equality-collapse satisfaction equivalence, and containment of query refinements and collapsed expansions. (11 declarations; Barceló, Romero & Vardi 2016; Calvanese, De Giacomo, Lenzerini & Vardi 2002)

**Sources**: [Barceló, Romero & Vardi 2016](https://doi.org/10.1137/15m1034714), *Semantic acyclicity on graph databases*; [Calvanese, De Giacomo, Lenzerini & Vardi 2002](https://doi.org/10.1006/jcss.2001.1805), *Rewriting of regular expressions and regular path queries*; Abiteboul, Hull & Vianu 1995, *Foundations of Databases*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Invertible-Map Game Invariant for Uniform Rank Logic (`FP + rk`)

`PaperLib.ModelTheory.FiniteModelTheory.RankLogicGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/RankLogicGame.lean) · 11 public theorems · 4 definitions · 831 lines

This module formalizes an algebraic back-and-forth invariant (`RankGameInvariant`) capturing indistinguishability in two-sorted inflationary fixed-point logic with the uniform matrix rank operator (`FP + rk`), following Dawar–Holm (2017) and Lichter (2023).

**Main definitions**

- `PaperLib.FiniteModelTheory.Formula.elemVarDepth`: syntactic bound on the element-variable depth of an `FP + rk` formula.
- `PaperLib.FiniteModelTheory.RankGameInvariant`: algebraic back-and-forth invariant combining partial isomorphisms, bijective pebble extensions, and prime-uniform invertible linear maps.
- `PaperLib.FiniteModelTheory.RankGameInvariant.RelEnvCompat`: compatibility of second-order relation valuations with a `RankGameInvariant`.

**Main results**

- `PaperLib.FiniteModelTheory.RankGameInvariant.realize_iff`: every `FP + rk` formula whose free element variables and element-variable depth fit within `K` has identical truth values on `RankGameInvariant`-related tuples.
- `PaperLib.FiniteModelTheory.RankGameInvariant.realize_iff_sentence`: sentence specialization showing `S₁ ⊨ φ ↔ S₂ ⊨ φ` for every `FP + rk` sentence `φ` with `φ.elemVarDepth ≤ K`.

**Sources**: [Wang, Lin, Fan & Liu 2023](https://doi.org/10.1145/3572916), *Semi-supervised Learning for Mars Imagery Classification and Segmentation*


### Conjunctive Two-Way Regular Path Queries, Homomorphisms, Expansions, and Semantic Width

`PaperLib.ModelTheory.FiniteModelTheory.RegularPathQuery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/RegularPathQuery.lean) · 114 public theorems · 61 definitions · 1,214 lines

This module formalizes conjunctive two-way regular path queries (`C2RPQ`), finite and infinitary unions (`UC2RPQ`, `InfUC2RPQ`), effective finite-automaton-backed representations (`EffectiveC2RPQ`, `EffectiveUC2RPQ`), query homomorphisms, subqueries, word expansions, and syntactic and semantic treewidth and pathwidth over `ModelTheory.GraphDatabase`:

1. **Syntax, variables, fragments, and semantics (`PaperLib.ModelTheory.C2RPQ`)**: `n`-ary queries over a variable universe `Var : Type u` and label alphabet `A : Type v`, finite variable support `C2RPQ.vars`, fragments (`IsOneWay`, `IsConjunctiveQuery`, `IsOneWayCQ`, `AllAtomsIn`), valuation semantics `C2RPQ.Satisfies`, evaluation `C2RPQ.eval`, heterogeneous containment `C2RPQ.Contained`, and semantic equivalence `C2RPQ.SemEquiv`.
2. **Underlying multigraph and syntactic width (`C2RPQ.toMultigraph`)**: edge-indexed multigraph over the finite subtype `{x : Var // x ∈ γ.vars}`, treewidth `C2RPQ.HasTreewidthLe` and `C2RPQ.treewidth`, pathwidth `C2RPQ.HasPathwidthLe` and `C2RPQ.pathwidth`, pathwidth-to-treewidth domination, and isomorphism invariance under injective variable renamings.
3. **Homomorphisms, subqueries, and expansions (`C2RPQ.Hom`, `C2RPQ.IsSubquery`, `C2RPQ.IsExpansion`)**: query homomorphisms and strong-onto homomorphisms, containment reversal (`C2RPQ.HomTo.contained`), subquery containment (`C2RPQ.IsSubquery.contained`), and singleton two-way atom path expansions (`C2RPQ.WordChain`, `C2RPQ.IsExpansion`, `C2RPQ.expansions`) with expansion soundness.
4. **Finite and infinitary unions and semantic width (`UC2RPQ`, `InfUC2RPQ`)**: finite disjunctions `UC2RPQ` and arbitrary set disjunctions `InfUC2RPQ`, semantic treewidth `UC2RPQ.HasSemanticTreewidthLe` and `UC2RPQ.HasOneWaySemanticTreewidthLe`, and semantic pathwidth `UC2RPQ.HasSemanticPathwidthLe` and `UC2RPQ.HasOneWaySemanticPathwidthLe` over `Var ⊕ ℕ`.
5. **Effective NFA-backed queries (`EffectiveC2RPQ`, `EffectiveUC2RPQ`)**: queries whose regular path constraints are represented concretely by `FinNFA (TwoWayLetter A)`, with semantic denotation `toC2RPQ` / `toUC2RPQ`, description size measures, and one-way preservation.

**Main declarations**

- `PaperLib.ModelTheory.C2RPQ`, `PaperLib.ModelTheory.C2RPQ.numAtoms`, `PaperLib.ModelTheory.C2RPQ.vars`, `PaperLib.ModelTheory.C2RPQ.IsOneWay`, `PaperLib.ModelTheory.C2RPQ.IsConjunctiveQuery`, `PaperLib.ModelTheory.C2RPQ.IsOneWayCQ`, `PaperLib.ModelTheory.C2RPQ.AllAtomsIn`, `PaperLib.ModelTheory.C2RPQ.Satisfies`, `PaperLib.ModelTheory.C2RPQ.eval`, `PaperLib.ModelTheory.C2RPQ.Contained`, `PaperLib.ModelTheory.C2RPQ.SemEquiv`: core C2RPQ syntax, fragments, and semantics.
- `PaperLib.ModelTheory.C2RPQ.toMultigraph`, `PaperLib.ModelTheory.C2RPQ.HasTreewidthLe`, `PaperLib.ModelTheory.C2RPQ.treewidth`, `PaperLib.ModelTheory.C2RPQ.HasPathwidthLe`, `PaperLib.ModelTheory.C2RPQ.pathwidth`, `PaperLib.ModelTheory.C2RPQ.HasPathwidthLe.hasTreewidthLe`: underlying multigraph and syntactic width.
- `PaperLib.ModelTheory.C2RPQ.Hom`, `PaperLib.ModelTheory.C2RPQ.Hom.IsStrongOnto`, `PaperLib.ModelTheory.C2RPQ.HomTo`, `PaperLib.ModelTheory.C2RPQ.SurjTo`, `PaperLib.ModelTheory.C2RPQ.HomTo.contained`, `PaperLib.ModelTheory.C2RPQ.IsSubquery`, `PaperLib.ModelTheory.C2RPQ.IsSubquery.contained`, `PaperLib.ModelTheory.C2RPQ.WordChain`, `PaperLib.ModelTheory.C2RPQ.IsExpansion`, `PaperLib.ModelTheory.C2RPQ.expansions`, `PaperLib.ModelTheory.C2RPQ.IsExpansion.satisfies`: homomorphisms, subqueries, and expansions.
- `PaperLib.ModelTheory.UC2RPQ`, `PaperLib.ModelTheory.UC2RPQ.Contained`, `PaperLib.ModelTheory.UC2RPQ.SemEquiv`, `PaperLib.ModelTheory.UC2RPQ.HasSemanticTreewidthLe`, `PaperLib.ModelTheory.UC2RPQ.HasOneWaySemanticTreewidthLe`, `PaperLib.ModelTheory.UC2RPQ.HasSemanticPathwidthLe`, `PaperLib.ModelTheory.UC2RPQ.HasOneWaySemanticPathwidthLe`, `PaperLib.ModelTheory.InfUC2RPQ`: unions, infinitary unions, and semantic width classes.
- `PaperLib.ModelTheory.EffectiveC2RPQ`, `PaperLib.ModelTheory.EffectiveUC2RPQ`: finite-NFA-backed effective queries.

**Literature-linked results**

- *theorem, close match* — Containment reversal under query homomorphisms, equivalence of C2RPQs with infinitary unions of word expansions, domination of treewidth by pathwidth, and semantic width monotonicity. (7 declarations; Calvanese, De Giacomo, Lenzerini & Vardi 2002; Barceló, Romero & Vardi 2016; Grohe 2007)

**Sources**: [Calvanese, De Giacomo, Lenzerini & Vardi 2002](https://doi.org/10.1006/jcss.2001.1805), *Rewriting of regular expressions and regular path queries*; [Barceló, Romero & Vardi 2016](https://doi.org/10.1137/15m1034714), *Semantic acyclicity on graph databases*; [Mendelzon & Wood 1995](https://doi.org/10.1137/s009753979122370x), *Finding regular simple paths in graph databases*; [Robertson & Seymour 1986](https://doi.org/10.1016/0196-6774(86)90023-4), *Graph minors. II. Algorithmic aspects of tree-width*; [Grohe 2007](https://doi.org/10.1145/1206035.1206036), *The complexity of homomorphism and constraint satisfaction problems seen from the other side*; Abiteboul, Hull & Vianu 1995, *Foundations of Databases*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Concrete Conjunctive Regular Path Query Examples

`PaperLib.ModelTheory.FiniteModelTheory.RegularPathQuery.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/RegularPathQuery/Examples.lean) · 1 public theorems · 3 definitions · 198 lines

This module provides concrete examples of conjunctive two-way regular path queries (`C2RPQ`) illustrating bounded-width satisfaction on a finite graph database and exact syntactic treewidth separation via the directed triangle query, formalized under standard Lean axioms.

**Main definitions**

- `PaperLib.ModelTheory.C2RPQ.coauthorChainQuery`: binary one-way conjunctive chain query `q(x₀, x₂) ← adv(x₀, x₁) ∧ coauth(x₁, x₂)` over `Fin 3` and `GraphDatabase.WitnessLabel`.
- `PaperLib.ModelTheory.C2RPQ.triangleQuery`: ternary triangle query `q(x₀, x₁, x₂) ← x₀ → x₁ → x₂ → x₀` over `Fin 3` and `Unit`.

**Main results**

- `PaperLib.ModelTheory.C2RPQ.triangleQuery_not_hasTreewidthLe_one`: `triangleQuery` has syntactic treewidth `2`, fails both `HasTreewidthLe 1` and `HasPathwidthLe 1`, and is unsatisfiable at `id` on `GraphDatabase.emptyDB (Fin 3) Unit`.

**Literature-linked results**

- *theorem, close match* — Exact treewidth 2 of the ternary triangle query, failure of syntactic treewidth and pathwidth at most 1, and unsatisfiability on the empty database. (1 declaration; Barceló, Romero & Vardi 2016; Robertson & Seymour 1986)

**Sources**: [Calvanese, De Giacomo, Lenzerini & Vardi 2002](https://doi.org/10.1006/jcss.2001.1805), *Rewriting of regular expressions and regular path queries*; [Barceló, Romero & Vardi 2016](https://doi.org/10.1137/15m1034714), *Semantic acyclicity on graph databases*; [Robertson & Seymour 1986](https://doi.org/10.1016/0196-6774(86)90023-4), *Graph minors. II. Algorithmic aspects of tree-width*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### First-Order Language Embedding and Relativized Model Theory for Relational Instances

`PaperLib.ModelTheory.FiniteModelTheory.RelationalStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/RelationalStructure.lean) · 41 public theorems · 18 definitions · 734 lines

This module bridges `PaperLib.RelModelTheory.RelSignature` and `PaperLib.RelModelTheory.RelInstance` into Mathlib's `FirstOrder.Language` framework under standard Lean axioms. It defines the relational language `relLanguage sig` equipped with the built-in unary domain predicate `RelSym.top`, its constant expansion `relLanguageWithConst`, quantifier relativization `BoundedFormula.relativizeUnary` and `BoundedFormula.relativizeTop`, the unique-name carrier `RelInstance.Carrier` with canonical structure `instStructureCarrier`, isomorphism invariance of sentence satisfaction `Iso.modelsSentence_iff`, and non-vacuity witnesses over the infinite successor chain `chainInstance`.

**Main definitions**

- `PaperLib.RelLanguage.RelSym`, `PaperLib.RelLanguage.relLanguage`, `PaperLib.RelLanguage.relLanguageWithConst`, `PaperLib.RelLanguage.relLanguageWithConst.topRel`: relational first-order language and distinguished domain predicate `⊤`.
- `PaperLib.RelLanguage.BoundedFormula.relativizeUnary`, `PaperLib.RelLanguage.Sentence.relativizeUnary`, `PaperLib.RelLanguage.BoundedFormula.relativizeTop`, `PaperLib.RelLanguage.Sentence.relativizeTop`: quantifier relativization to a unary domain predicate.
- `PaperLib.RelModelTheory.RelInstance.Carrier`, `PaperLib.RelModelTheory.RelInstance.ofTerm`, `PaperLib.RelModelTheory.RelInstance.Carrier.MemDomain`, `PaperLib.RelModelTheory.RelInstance.instStructureCarrier`, `PaperLib.RelModelTheory.RelInstance.topEquivDomain`, `PaperLib.RelModelTheory.RelInstance.ModelsFormula`, `PaperLib.RelModelTheory.RelInstance.ModelsSentence`, `PaperLib.RelModelTheory.RelInstance.ModelsTheory`: unique-name carrier, structure, and relativized satisfaction semantics.
- Witnesses: `PaperLib.RelModelTheory.chainSerialSentence`, `PaperLib.RelModelTheory.chainLoopSentence`.

**Main results**

- `PaperLib.RelLanguage.BoundedFormula.realize_relativizeUnary_ex`: existential realization characterization under unary relativization.
- `PaperLib.RelModelTheory.RelInstance.Iso.toLanguageEquiv`, `PaperLib.RelModelTheory.RelInstance.Iso.modelsSentence_iff`, `PaperLib.RelModelTheory.RelInstance.Isomorphic.modelsSentence_iff`: lifting instance isomorphisms to first-order language equivalences and isomorphism invariance of relativized sentence satisfaction.
- `PaperLib.RelModelTheory.chainInstance_models_serial`, `PaperLib.RelModelTheory.chainInstance_not_models_loop`: non-vacuity separation witnesses on `chainInstance`.

**Literature-linked results**

- *theorem, close match* — Relativized existential realization, lift of relational instance isomorphisms to first-order language equivalences, and isomorphism invariance of relativized sentence satisfaction. (5 declarations; Abiteboul, Hull & Vianu 1995; Libkin 2004; Hodges 1993)

**Sources**: Abiteboul, Hull & Vianu 1995, *Foundations of Databases*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Relational Structures: Homomorphic Equivalence, Cores, Trees, and Duality Pairs

`PaperLib.ModelTheory.FiniteModelTheory.RelationalStructure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/RelationalStructure/Basic.lean) · 98 public theorems · 13 definitions · 1,297 lines

This module develops foundational combinatorics and model-theoretic primitives for first-order relational structures over arbitrary languages `L : FirstOrder.Language.{u, v}`:

1. **Homomorphism preorder and homomorphic equivalence**: `NonemptyHom L A B` (`Nonempty (A →[L] B)`) and `HomEquiv L A B` (`NonemptyHom L A B ∧ NonemptyHom L B A`), together with preorder and equivalence laws, universal characterizations (`A` and `B` admit homomorphisms from/to the same structures across universes), and congruence along `A ≃[L] B`.
2. **Cores and endomorphisms**: `IsCore L A` (`∀ S : L.Substructure A, HomEquiv L A S → S = ⊤`), characterization via surjectivity of all self-homomorphisms (`isCore_iff_forall_hom_self_surjective`), the finite-core automorphism theorem `IsCore.equiv_of_hom_self` / `IsCore.equivOfHomSelf` via periodic iteration `f^[m] = id`, isomorphism invariance `Equiv.isCore_iff`, and uniqueness of homomorphically equivalent finite cores up to isomorphism (`HomEquiv.nonempty_equiv_of_isCore`).
3. **Incidence multigraphs and tree structures**: `incidenceGraph L A` as a bipartite multigraph on `A ⊕ Σ (n : ℕ) (R : L.Relations n), { x : Fin n → A // RelMap R x }` with one edge per coordinate occurrence `(t, i)` (retaining repeated-coordinate edge multiplicities), bipartiteness `incidenceGraph_isBipartite`, isomorphism transport `Equiv.incidenceGraphIso`, and `IsTreeStructure L A` (`Nonempty A ∧ (incidenceGraph L A).IsTree`), together with tuple-injectivity (`IsTreeStructure.injective_of_relMap`) and failure for nonempty symmetric graphs.
4. **Small tree structures and duality pairs**: `vertexOne L` (one-vertex edgeless structure `V₁`) and `singletonRel S` (single-tuple structure `S₁` on `Fin k`), both proved to be cores and (for `k ≥ 1`) tree structures, together with `IsDualityPair L T D`, `IsDual L D T`, congruence under `HomEquiv`, strict separation witnesses, and the `(singletonRel adj, vertexOne graph)` duality pair.

**Main declarations**

- `PaperLib.FirstOrder.Language.NonemptyHom`, `PaperLib.FirstOrder.Language.HomEquiv`: homomorphism preorder and homomorphic equivalence of `L`-structures across arbitrary carrier universes.
- `PaperLib.FirstOrder.Language.Hom.iterate`: iterated self-homomorphism on `A →[L] A`.
- `PaperLib.FirstOrder.Language.IsCore`, `PaperLib.FirstOrder.Language.IsCore.equivOfHomSelf`, `PaperLib.FirstOrder.Language.IsCore.equiv_of_hom_self`, `PaperLib.FirstOrder.Language.HomEquiv.nonempty_equiv_of_isCore`, `PaperLib.FirstOrder.Language.exists_isCore_substructure_of_finite`: cores, finite-core endomorphisms as automorphisms, uniqueness of finite cores up to isomorphism, and core retracts of finite structures.
- `PaperLib.FirstOrder.Language.incidenceGraph`, `PaperLib.FirstOrder.Language.incidenceGraph_isBipartite`, `PaperLib.FirstOrder.Language.Equiv.incidenceGraphIso`, `PaperLib.FirstOrder.Language.IsTreeStructure`, `PaperLib.FirstOrder.Language.IsTreeStructure.injective_of_relMap`, `PaperLib.FirstOrder.Language.not_isTreeStructure_graph_of_symm`: incidence multigraphs and tree structures.
- `PaperLib.FirstOrder.Language.vertexOne`, `PaperLib.FirstOrder.Language.singletonRel`, `PaperLib.FirstOrder.Language.isTreeStructure_vertexOne`, `PaperLib.FirstOrder.Language.isTreeStructure_singletonRel`: one-vertex and single-relation structures.
- `PaperLib.FirstOrder.Language.IsDualityPair`, `PaperLib.FirstOrder.Language.IsDual`, `PaperLib.FirstOrder.Language.isDualityPair_singletonRel_vertexOne`: duality pairs, duals, and witnesses.

**Literature-linked results**

- *theorem, close match* — Universal characterization of homomorphic equivalence by matching incoming or outgoing homomorphisms. (2 declarations; Hell & Nešetřil 2004; Nešetřil & Tardif 2000)
- *theorem, exact match* — Fundamental finite-core theorems: endomorphisms of a finite core are automorphisms, every finite structure retracts onto a core substructure, and homomorphically equivalent finite cores are isomorphic. (7 declarations; Hell & Nešetřil 1992; Nešetřil & Tardif 2000)
- *theorem, close match* — Bipartiteness of the incidence multigraph, absence of nullary tuples and repeated coordinates in tree structures, and tree status of vertexOne and positive-arity singletonRel. (7 declarations; Nešetřil & Tardif 2000; Hell, Nešetřil & Zhu 1996)
- *theorem, close match* — Equivalence A → D ↔ T ↛ A for duality pairs, invariance under homomorphic equivalence, and the canonical edge/vertex duality pair (singletonRel adj, vertexOne graph). (3 declarations; Nešetřil & Tardif 2000; Foniok, Nešetřil & Tardif 2008)

**Sources**: [Nešetřil & Tardif 2000](https://doi.org/10.1006/jctb.2000.1970), *Duality Theorems for Finite Structures (Characterising Gaps and Good Characterisations)*; [Hell & Nešetřil 1992](https://doi.org/10.1016/0012-365x(92)90282-k), *The core of a graph*; [Hell & Nešetřil 2004](https://doi.org/10.1093/acprof:oso/9780198528173.003.0003), *The Partial Order of Graphs and Homomorphisms*; [Hell, Nešetřil & Zhu 1996](https://doi.org/10.1090/s0002-9947-96-01537-1), *Duality and Polynomial Testing of Tree Homomorphisms*; [Foniok, Nešetřil & Tardif 2008](https://doi.org/10.1016/j.ejc.2007.11.017), *Generalised dualities and maximal finite antichains in the homomorphism order of relational structures*


### Incidence Trees: Short Cycles, Edge-Deletion Splitting, and Tree Gluing

`PaperLib.ModelTheory.FiniteModelTheory.RelationalStructure.IncidenceTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/RelationalStructure/IncidenceTree.lean) · 48 public theorems · 25 definitions · 1,442 lines

Flags: 2 formalization caveats

This module develops short-cycle exclusion (incidence girth), unique trails and edge-deletion branch decomposition of tree structures, disjoint-union edge gluing of trees, and positive and negative witnesses over arbitrary first-order languages `L : FirstOrder.Language.{u, v}`:

1. **Short cycles and incidence girth (`HasNoShortCycles`)**: `HasNoShortCycles L A g` states that every cycle in `incidenceGraph L A` has length strictly greater than `2 * g`. We prove monotonicity, tuple injectivity for `1 ≤ g`, isomorphism invariance, characterization of `IsTreeStructure` via connectedness and `∀ g, HasNoShortCycles L A g`, evenness of closed walks, and the alternating-chain bridge equivalence for `1 ≤ g`.
2. **Unique trails and edge-deletion splitting**: unique trails/paths in `incidenceGraph L T` and edge-deletion branch substructures `branchSubstructure L T R hx i` around a true tuple `R x`, proving disjointness, covering (`iSup = ⊤`), tree permanence, localization of other true tuples, and strict edge-count descent (`Nat.card`) for `2 ≤ k`.
3. **Disjoint-union tree gluing (`edgeGlue`)**: `edgeGlueStructure` / `edgeGlue` joining trees `A i` along a new `k`-ary tuple `(r 0, ..., r (k - 1))` in `R`, inclusions, universal homomorphisms, unary isomorphism when `R ![r 0]` already holds, and preservation of `IsTreeStructure`.
4. **Positive and negative witnesses**: explicit `(2 * n)`-cycles in `directedCycle n` (`2 ≤ n`), acyclicity and `IsTreeStructure` for `directedPath n`, strict splitting of `directedPath 2`, and both unary subcases of `edgeGlue`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasNoShortCycles`, `hasNoShortCycles_def`, `hasNoShortCycles_iff`, `hasNoShortCycles_zero`, `HasNoShortCycles.anti`, `exists_isCycle_length_two_of_not_injective`, `HasNoShortCycles.injective_of_relMap`, `Equiv.hasNoShortCycles_iff`, `IsTreeStructure.hasNoShortCycles`, `isTreeStructure_iff_connected_and_forall_hasNoShortCycles`, `incidenceGraph_walk_even_of_closed`, `exists_isCycle_of_alternatingChain`, `hasNoShortCycles_of_alternatingChain`, `hasNoShortCycles_iff_of_one_le`, `IsTreeStructure.existsUnique_isTrail`, `IsTreeStructure.existsUnique_isPath`, `branchSubstructure`, `branchSubstructure_def`, `mem_branchSubstructure_iff`, `mem_branchSubstructure_self`, `branchSubstructure_pairwise_disjoint`, `existsUnique_mem_branchSubstructure`, `iSup_branchSubstructure_eq_top`, `branchSubstructure_relMap_ne`, `branchSubstructure_eq_top_of_arity_one`, `isTreeStructure_branchSubstructure`, `ncard_edges_branchSubstructure_le`, `ncard_edges_branchSubstructure_lt`, `edgeGlueStructure`, `edgeGlue`, `coe_edgeGlue`, `edgeGlueStructure_def`, `edgeGlue_relMap_iff`, `edgeGlue_relMap_glue`, `edgeGlue_relMap_of_component`, `edgeGlue.inlHom`, `edgeGlue.inlHom_apply`, `edgeGlue.liftHom`, `edgeGlue.liftHom_apply`, `edgeGlue.equivOfOne` …

**Literature-linked results**

- *theorem, close match* — Tuple injectivity for g ≥ 1, characterization of incidence trees via connectedness and arbitrary girth, bipartite walk-length parity, and equivalence between HasNoShortCycles and absence of short alternating vertex-tuple chains (Berge cycles). (7 declarations; Nešetřil & Tardif 2000; Nešetřil & Rödl 1979)
- *theorem, close match* — Unique trails/paths in incidence trees and inductive decomposition of a relational tree around a tuple into pairwise disjoint smaller tree branches. (7 declarations; Nešetřil & Tardif 2000; Nešetřil & Tardif 2005)
- *theorem, close match* — Unary edge-gluing isomorphism when R(r₀) already holds, and preservation of IsTreeStructure under positive-arity edge gluing. (2 declarations; Nešetřil & Tardif 2000; Nešetřil & Tardif 2005)
- *theorem, narrower than source* — Explicit 2n-cycle in I(C_n) for n ≥ 2 and incidence-tree / arbitrary-girth verification for directed paths P_n. (5 declarations; Nešetřil & Tardif 2000)

**Sources**: [Nešetřil & Tardif 2000](https://doi.org/10.1006/jctb.2000.1970), *Duality Theorems for Finite Structures (Characterising Gaps and Good Characterisations)*; [Nešetřil & Tardif 2005](https://doi.org/10.1137/s0895480104445630), *Short Answers to Exponentially Long Questions: Extremal Aspects of Homomorphism Duality*; [Hell, Nešetřil & Zhu 1996](https://doi.org/10.1090/s0002-9947-96-01537-1), *Duality and Polynomial Testing of Tree Homomorphisms*; [Nešetřil & Rödl 1979](https://doi.org/10.1016/0095-8956(79)90084-4), *A short proof of the existence of highly chromatic hypergraphs without short cycles*


### Pultr Templates, Left/Central Pultr Functors, and Thin Adjunctions

`PaperLib.ModelTheory.FiniteModelTheory.RelationalStructure.PultrTemplate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/RelationalStructure/PultrTemplate.lean) · 58 public theorems · 26 definitions · 1,224 lines

This module develops Pultr's functorial construction of left/central adjoint pairs between categories of relational structures (Pultr 1970) over arbitrary relational signatures `σ : Language.{u₁, v₁}` and `τ : Language.{u₂, v₂}`:

1. **Pultr templates**: `PultrTemplate σ τ`, bundling a vertex `σ`-structure `P.vertex`, edge `σ`-structures `P.edge R` for each `R : τ.Relations k`, and connecting `σ`-homomorphisms `P.conn R : Fin k → (P.vertex →[σ] P.edge R)`, together with `PultrTemplate.IsFinite`.
2. **Left Pultr functor**: `LeftPultr P A` as the quotient of vertex copies `A × P.vertex` and edge-instance copies `Σ k R, { x : Fin k → A // RelMap R x } × P.edge R` identifying `P.conn R i p` in the `(R, x)`-copy of `P.edge R` with `p` in the `(x i)`-copy of `P.vertex`, equipped with `instStructureLeftPultr`, canonical homomorphisms `vertexHom`/`edgeHom`, the universal property `LeftPultr.liftHom` and `LeftPultr.hom_ext`, functoriality `LeftPultr.map`, and finiteness `instFiniteLeftPultr` and `finite_edges_leftPultr`.
3. **Central Pultr functor**: `CentralPultr P B` with carrier `P.vertex →[σ] B`, relation interpretation `RelMap R f ↔ ∃ g, ∀ i, g.comp (P.conn R i) = (f i).toHom`, functoriality `CentralPultr.map`, and finiteness `instFiniteCentralPultr`.
4. **Thin adjunctions and the Pultr adjunction**: `IsThinAdjoint`, universe lowering `IsThinAdjoint.down`, uniqueness of thin adjoints up to homomorphic equivalence `IsThinAdjoint.homEquiv_right`, composition `IsThinAdjoint.comp`, and the explicit natural surjection `LeftPultr.homToCentral` witnessing `LeftPultr P ⊣ CentralPultr P`.
5. **Small-structure evaluations and template composition**: isomorphisms `LeftPultr P (vertexOne τ) ≃[σ] P.vertex` and `LeftPultr P (singletonRel S) ≃[σ] P.edge S`, template composition `PultrTemplate.comp P₁ P₂`, and homomorphic equivalences `homEquiv_leftPultr_comp` and `homEquiv_centralPultr_comp`.
6. **Non-vacuity witness**: the directed arc-graph template `arcGraphTemplate`, verifying that `CentralPultr arcGraphTemplate G` encodes edges of `G` as vertices and consecutive edge pairs `((u, v), (v, w))` as directed edges.

**Main declarations**

- `PaperLib.FirstOrder.Language.PultrTemplate`, `PaperLib.FirstOrder.Language.PultrTemplate.IsFinite`: Pultr templates and template finiteness.
- `PaperLib.FirstOrder.Language.LeftPultr`, `PaperLib.FirstOrder.Language.LeftPultr.vertexHom`, `PaperLib.FirstOrder.Language.LeftPultr.edgeHom`, `PaperLib.FirstOrder.Language.LeftPultr.liftHom`, `PaperLib.FirstOrder.Language.LeftPultr.map`: left Pultr functor, universal property, and finiteness.
- `PaperLib.FirstOrder.Language.CentralPultr`, `PaperLib.FirstOrder.Language.CentralPultr.map`: central Pultr functor and finiteness.
- `PaperLib.FirstOrder.Language.IsThinAdjoint`, `PaperLib.FirstOrder.Language.LeftPultr.homToCentral`, `PaperLib.FirstOrder.Language.isThinAdjoint_leftPultr_centralPultr`: thin adjunctions and the Pultr adjunction.
- `PaperLib.FirstOrder.Language.leftPultrVertexOneEquiv`, `PaperLib.FirstOrder.Language.leftPultrSingletonRelEquiv`, `PaperLib.FirstOrder.Language.PultrTemplate.comp`, `PaperLib.FirstOrder.Language.homEquiv_leftPultr_comp`, `PaperLib.FirstOrder.Language.homEquiv_centralPultr_comp`: small evaluations and template composition.
- `PaperLib.FirstOrder.Language.arcGraphTemplate`, `PaperLib.FirstOrder.Language.centralPultrArcGraphEquiv`, `PaperLib.FirstOrder.Language.centralPultr_arcGraph_relMap_iff`: directed arc-graph witness.

**Literature-linked results**

- *theorem, close match* — Uniqueness in the universal property, functoriality, and finiteness preservation for the left Pultr functor Λ_P. (5 declarations; Pultr 1970; Foniok & Tardif 2009)
- *theorem, close match* — Relation characterization, functoriality, and finiteness preservation for the central Pultr functor Γ_P. (4 declarations; Pultr 1970; Foniok & Tardif 2009)
- *theorem, exact match* — Uniqueness up to homomorphic equivalence and composition of thin adjoints, and Pultr's adjunction theorem Λ_P ⊣ Γ_P via natural surjectivity of homToCentral. (7 declarations; Pultr 1970; Foniok & Tardif 2009)
- *theorem, close match* — Recovery of vertex and edge templates via Λ_P(V₁) ≅ P.vertex and Λ_P(S₁) ≅ P.edge S, and compatibility of Λ and Γ with template composition up to homomorphic equivalence. (4 declarations; Pultr 1970; Foniok & Tardif 2009)
- *theorem, narrower than source* — Verification that CentralPultr arcGraphTemplate yields the directed arc graph (edges as vertices, consecutive pairs as arcs). (5 declarations; Pultr 1970; Foniok & Tardif 2009)

**Sources**: [Pultr 1970](https://doi.org/10.1007/bfb0060441), *The right adjoints into the categories of relational systems*; [Foniok & Tardif 2009](https://doi.org/10.46298/dmtcs.458), *Adjoint functors and tree duality*; [Nešetřil & Tardif 2000](https://doi.org/10.1006/jctb.2000.1970), *Duality Theorems for Finite Structures (Characterising Gaps and Good Characterisations)*


### Sparse Incomparability and the Nešetřil–Tardif Finite Duality Converse

`PaperLib.ModelTheory.FiniteModelTheory.RelationalStructure.SparseIncomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/RelationalStructure/SparseIncomp.lean) · 12 public theorems · 13 definitions · 1,439 lines

This module establishes the quantitative sparse lift (Erdős–Hajnal–Rödl–Nešetřil probabilistic hypergraph lift), the sparse incomparability lemma for finite non-tree cores, and the converse direction of the Nešetřil–Tardif homomorphism duality theorem over arbitrary purely relational first-order languages `L : FirstOrder.Language.{u, v}` without nullary relation symbols:

1. **True-tuple carriers and cycle reflection along injective homomorphisms**: `TrueRelTuple L A` abbreviates the sigma type of true relation tuples of `A`. We show that `Finite (TrueRelTuple L A)` passes to every substructure (`Substructure.finite_relTuple`) and that any `L`-homomorphism `f : A →[L] B` with injective underlying map reflects incidence girth (`Hom.hasNoShortCycles_of_injective`, `Substructure.hasNoShortCycles`).
2. **Quantitative sparse lift (`exists_hom_hasNoShortCycles_and_not_nonemptyHom`)**: given finite relational structures `C` and `D` with `¬ NonemptyHom L C D` and any target girth `g : ℕ`, we construct a finite `L`-structure `G` (via product-Bernoulli alteration of uniform hypergraphs free of short Berge cycles and proper colorings, combined with minimal non-backtracking bipartite loop reduction) satisfying `NonemptyHom L G C`, `HasNoShortCycles L G g`, and `¬ NonemptyHom L G D`.
3. **Sparse incomparability (`sparse_incomparability`)**: when `C` is in addition a finite core that is not a tree structure, `G` also satisfies `¬ NonemptyHom L C G` (both when the incidence multigraph of `C` contains a cycle and when it is a disconnected forest).
4. **Nešetřil–Tardif finite duality converse (`exists_homEquiv_isTreeStructure_of_finite_dual`)**: if `(X, Y)` is a finite homomorphism duality pair with `¬ NonemptyHom L X Y`, then `X` is homomorphically equivalent to a finite tree structure `T` (and `IsTreeStructure L X` holds directly whenever `IsCore L X`).
5. **Non-vacuity and sharpness witnesses**: every positive-length directed cycle `directedCycle n` is a finite core (`isCore_directedCycle`), `sparse_incomparability` produces a finite digraph of girth `> 4` strictly between `C_3` and `E_1`, and oriented `K_{2, 2}` witnesses a non-tree left-hand member of a strict duality pair whose core retract is a tree structure.

**Main declarations**

- `PaperLib.FirstOrder.Language.TrueRelTuple`, `PaperLib.FirstOrder.Language.Substructure.finite_relTuple`: sigma type of true relation tuples and finiteness inheritance for substructures.
- `PaperLib.FirstOrder.Language.Hom.hasNoShortCycles_of_injective`, `PaperLib.FirstOrder.Language.Substructure.hasNoShortCycles`: reflection of `HasNoShortCycles` along injective homomorphisms and substructures.
- `PaperLib.FirstOrder.Language.exists_hom_hasNoShortCycles_and_not_nonemptyHom`: quantitative high-girth homomorphism lift avoiding `D`.
- `PaperLib.FirstOrder.Language.sparse_incomparability`: sparse incomparability lemma for finite non-tree cores.
- `PaperLib.FirstOrder.Language.exists_homEquiv_isTreeStructure_of_finite_dual`, `PaperLib.FirstOrder.Language.exists_homEquiv_isTreeStructure_of_isDualityPair`, `PaperLib.FirstOrder.Language.isTreeStructure_of_isCore_of_finite_dual`, `PaperLib.FirstOrder.Language.isTreeStructure_of_isCore_of_isDualityPair`: Nešetřil–Tardif finite duality converse for finite duality pairs and general duality pairs.
- `PaperLib.FirstOrder.Language.isCore_directedCycle`, `PaperLib.FirstOrder.Language.exists_sparse_incomparable_between_directedCycle_and_edge`, `PaperLib.FirstOrder.Language.exists_not_isTreeStructure_with_isDualityPair_and_tree_homEquiv`: non-vacuity and sharpness witnesses in `FirstOrder.Language.graph`.

**Literature-linked results**

- *theorem, close match* — Inheritance of true-tuple finiteness by substructures and reflection of incidence girth along injective homomorphisms. (3 declarations; Nešetřil & Tardif 2000)
- *theorem, close match* — Quantitative high-girth probabilistic sparse lift: for finite relational C, D (without nullary relations) with C ↛ D and any girth bound g, there exists finite G with G → C, girth(I(G)) > 2g, and G ↛ D. (1 declaration; Nešetřil & Rödl 1989; Nešetřil & Zhu 2003; Nešetřil & Rödl 1979; Erdős & Hajnal 1966)
- *theorem, exact match* — Sparse Incomparability Lemma: for a finite non-tree core C and finite D with C ↛ D and any girth bound g, there exists finite G of incidence girth > 2g with G → C, G ↛ D, and C ↛ G. (1 declaration; Nešetřil & Rödl 1989; Nešetřil & Zhu 2003; Nešetřil & Tardif 2000)
- *theorem, exact match* — Converse of the Nešetřil-Tardif finite homomorphism duality theorem: every finite relational structure admitting a finite dual (without nullary relations) is homomorphically equivalent to a finite incidence tree (and is itself a tree when a core). (4 declarations; Nešetřil & Tardif 2000; Foniok, Nešetřil & Tardif 2008)
- *theorem, narrower than source* — Directed-graph witnesses: positive directed cycles are finite cores, sparse incomparable lift of girth > 4 strictly between C₃ and a single directed edge, and non-tree left dual retracting onto a tree. (3 declarations; Nešetřil & Tardif 2000; Nešetřil & Rödl 1989)

**Sources**: [Nešetřil & Tardif 2000](https://doi.org/10.1006/jctb.2000.1970), *Duality Theorems for Finite Structures (Characterising Gaps and Good Characterisations)*; [Nešetřil & Rödl 1989](https://doi.org/10.1016/0095-8956(89)90039-7), *Chromatically optimal rigid graphs*; [Nešetřil & Rödl 1979](https://doi.org/10.1016/0095-8956(79)90084-4), *A short proof of the existence of highly chromatic hypergraphs without short cycles*; [Erdős & Hajnal 1966](https://doi.org/10.1007/bf02020444), *On chromatic number of graphs and set-systems*; [Nešetřil & Zhu 2003](https://doi.org/10.1016/j.jctb.2003.06.001), *On sparse graphs with given colorings and homomorphisms*; [Erdös 1959](https://doi.org/10.4153/cjm-1959-003-9), *Graph Theory and Probability*; [Foniok, Nešetřil & Tardif 2008](https://doi.org/10.1016/j.ejc.2007.11.017), *Generalised dualities and maximal finite antichains in the homomorphism order of relational structures*


### Tagged Tree Decompositions, Minimal Tag Subtrees, and Induced Paths for C2RPQs

`PaperLib.ModelTheory.FiniteModelTheory.TaggedTreeDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/TaggedTreeDecomp.lean) · 48 public theorems · 14 definitions · 1,060 lines

This module develops tagged tree and path decompositions (`PaperLib.ModelTheory.C2RPQ.TaggedTreeDecomposition`, `PaperLib.ModelTheory.C2RPQ.IsFineTaggedTreeDecomposition`, `PaperLib.ModelTheory.C2RPQ.TaggedPathDecomposition`), minimal tag-spanned subtrees (`PaperLib.ModelTheory.C2RPQ.tagSubtree`), and induced bag-variable paths (`PaperLib.ModelTheory.C2RPQ.AtomWalk`, `PaperLib.ModelTheory.C2RPQ.InducedPath`) for conjunctive two-way regular path queries (`C2RPQ`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.ModelTheory.C2RPQ.Hom.mapVar`: restriction of a query homomorphism `f : γ₁.Hom γ₂` to the variable support subtypes `{x : Var₁ // x ∈ γ₁.vars} → {y : Var₂ // y ∈ γ₂.vars}`.
- `PaperLib.ModelTheory.C2RPQ.TaggedTreeDecomposition`: tree decomposition `(T, bag)` of `α.toMultigraph` together with an atom-tagging map `tag : Fin ρ.atoms.length → I` placing both `f`-mapped endpoints of each atom `e` of `ρ` inside `bag (tag e)`.
- `PaperLib.ModelTheory.C2RPQ.tagSubtree`: minimal path-closed subset of `I` spanning `Set.range tag` via unique geodesic paths in a tree `T`.
- `PaperLib.ModelTheory.C2RPQ.IsFineTaggedTreeDecomposition`: tagged tree decomposition whose underlying simple-graph decomposition `(T, bag, r)` is fine.
- `PaperLib.ModelTheory.C2RPQ.TaggedPathDecomposition`: width-`≤ k` path decomposition of `γ.toMultigraph` together with an atom-tagging map assigning each atom of `γ` to a bag covering its endpoints.
- `PaperLib.ModelTheory.C2RPQ.AtomWalk`, `PaperLib.ModelTheory.C2RPQ.InducedPath`, `PaperLib.ModelTheory.C2RPQ.InducedPath.link`, `PaperLib.ModelTheory.C2RPQ.InducedPath.ofAtomWalk`: undirected atom walks in `ρ` and induced `(bag, variable)` walks in a tagged tree decomposition.
- `PaperLib.ModelTheory.C2RPQ.InducedPath.Leaves`, `PaperLib.ModelTheory.C2RPQ.InducedPath.IsAcyclic`: bag-exit predicate and acyclicity condition (no shared bag at index distance `≥ 2`).

**Main results**

- `PaperLib.ModelTheory.C2RPQ.Hom.mem_vars`: query homomorphisms preserve variable occurrence.
- `PaperLib.ModelTheory.C2RPQ.TaggedTreeDecomposition.mapVar_mem_bag_of_isLink`, `PaperLib.ModelTheory.C2RPQ.TaggedTreeDecomposition.exists_of_isTreeDecomposition`, `PaperLib.ModelTheory.C2RPQ.TaggedTreeDecomposition.comap_treeIso`: link-endpoint membership, existence of atom taggings on any tree decomposition, and reindexing along tree isomorphisms.
- `PaperLib.ModelTheory.C2RPQ.tag_mem_tagSubtree`, `PaperLib.ModelTheory.C2RPQ.range_subset_tagSubtree`, `PaperLib.ModelTheory.C2RPQ.preconnected_induce_tagSubtree`, `PaperLib.ModelTheory.C2RPQ.isTree_induce_tagSubtree`, `PaperLib.ModelTheory.C2RPQ.tagSubtree_subset_of_preconnected`: connectivity, treehood (`0 < m`), and minimality of `tagSubtree`.
- `PaperLib.ModelTheory.C2RPQ.TaggedTreeDecomposition.restrict_to_tagImage`, `PaperLib.ModelTheory.C2RPQ.TaggedTreeDecomposition.restrict_to_tagImage_widthLe`, `PaperLib.ModelTheory.C2RPQ.TaggedTreeDecomposition.restrict_to_tagImage_of_atomSurjective`: restriction of a tagged tree decomposition to the tag-spanned subtree, width preservation, and automatic covering for atom-surjective homomorphisms without isolated output variables.
- `PaperLib.ModelTheory.C2RPQ.IsFineTaggedTreeDecomposition.exists_of_hasTreewidthLe`, `PaperLib.ModelTheory.C2RPQ.TaggedPathDecomposition.mono`, `PaperLib.ModelTheory.C2RPQ.TaggedPathDecomposition.toTaggedTreeDecomposition`, `PaperLib.ModelTheory.C2RPQ.TaggedPathDecomposition.exists_of_hasPathwidthLe`: existence of width-bounded fine tagged tree decompositions and tagged path decompositions.
- `PaperLib.ModelTheory.C2RPQ.InducedPath.ofAtomWalk_nil_pairs`, `PaperLib.ModelTheory.C2RPQ.InducedPath.ofAtomWalk_cons_pairs`, `PaperLib.ModelTheory.C2RPQ.InducedPath.ofAtomWalk_head`, `PaperLib.ModelTheory.C2RPQ.InducedPath.leaves_step_adj`, `PaperLib.ModelTheory.C2RPQ.InducedPath.ofAtomWalk_single_isAcyclic`, `PaperLib.ModelTheory.C2RPQ.InducedPath.IsAcyclic.unique_leaves`: structural properties of induced paths and uniqueness of the exit variable from each bag along an acyclic induced path.
- `PaperLib.ModelTheory.C2RPQ.coauthorChainQuery_taggedPathDecomposition`, `PaperLib.ModelTheory.C2RPQ.coauthorChainQuery_isFineTaggedTreeDecomposition`: concrete decompositions on `coauthorChainQuery`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Ternary-Tree Chain Algebra for Cyclic Prime-Power CFI Structures

`PaperLib.ModelTheory.FiniteModelTheory.TreeChainAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/TreeChainAlgebra.lean) · 36 public theorems · 13 definitions · 1,342 lines

This module constructs invertible group-algebra elements in `AddMonoidAlgebra (ZMod p) (Chain m q)` (where `q = 2 ^ i` and `Chain m q` is the group of oriented `1`-chains on the complete graph `K_m` with coefficients in `ZMod q`) supported on an embedded complete `3`-ary tree of height `h`.

**Main definitions**

- `PaperLib.FiniteModelTheory.EdgeIdx`, `PaperLib.FiniteModelTheory.Chain`: oriented edges of `K_m` and `1`-chains with coefficients in `ZMod q`.
- `PaperLib.FiniteModelTheory.directedEdgeChain`, `PaperLib.FiniteModelTheory.boundary`, `PaperLib.FiniteModelTheory.projChain`: elementary edge chains, boundary map, and projection onto edges touching a vertex subset.
- `PaperLib.FiniteModelTheory.EmbeddedTree`: complete rooted `3`-ary tree of height `h` embedded in `Fin m`.
- `PaperLib.FiniteModelTheory.chainAug`: augmentation homomorphism `R[Chain m q] →+* R`.
- `PaperLib.FiniteModelTheory.treeAlphaTwo`, `PaperLib.FiniteModelTheory.treeAlphaOdd`: recursive invertible group-algebra elements over `ZMod 2` and `ZMod p` (`p` odd prime).

**Main results**

- `PaperLib.FiniteModelTheory.sum_boundary`: the sum of `boundary c v` over all vertices is `0`.
- `PaperLib.FiniteModelTheory.exists_embeddedTree`: any vertex subset of size `≥ 3 ^ (h + 1)` containing `u₀` admits a vertex-disjoint `EmbeddedTree m h` rooted at `u₀`.
- `PaperLib.FiniteModelTheory.treeAlphaTwo_pow_eq_one`, `PaperLib.FiniteModelTheory.treeAlphaOdd_sq_eq_one`: explicit invertibility of `treeAlphaTwo` and `treeAlphaOdd`.
- `PaperLib.FiniteModelTheory.treeAlphaTwo_clean`, `PaperLib.FiniteModelTheory.treeAlphaOdd_clean`: for every `U` with `(U ∩ T.verts).card ≤ h`, every chain in the support of the `U`-projection satisfies the exact root-twist boundary condition on `U ∩ T.verts`.
- `PaperLib.FiniteModelTheory.exists_chain_extension`: every locally valid `1`-chain on `U` vanishing on `P` extends to a global `1`-chain moving the twist `2 ^ (i - 1)` to an untouched vertex outside `P ∪ U`.

**Sources**: [Wang, Lin, Fan & Liu 2023](https://doi.org/10.1145/3572916), *Semi-supervised Learning for Mars Imagery Classification and Segmentation*


### Relation-Variable Substitution, Uniform Definability, Queries, and Canonization

`PaperLib.ModelTheory.FiniteModelTheory.TwoSortedDefinable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/TwoSortedDefinable.lean) · 33 public theorems · 17 definitions · 729 lines

This module builds on `PaperLib.ModelTheory.FiniteModelTheory.TwoSortedIFP` to provide:

- Capture-avoiding relation-variable substitution (`Formula.substRelAt`, `Formula.substRel`, and `Formula.realize_substRel`).
- The compositional uniform `Definable` combinator API for synthesizing `FPC`, `FP + rk`, and `FP + ord` formulas.
- Concrete finite structures (`FinStructure`), isomorphism-invariant Boolean queries (`Query`), logic expressive-power relations (`LogicExt.DefinableQuery`, `LogicExt.Le`, `LogicExt.Lt`), and definable canonization (`LogicExt.Canonizes`).

**Main definitions**

- `PaperLib.FiniteModelTheory.Formula.substRel`: capture-avoiding substitution for the head relation variable in a two-sorted IFP formula.
- `PaperLib.FiniteModelTheory.Definable`: uniform definability predicate over structure families.
- `PaperLib.FiniteModelTheory.FinStructure`, `PaperLib.FiniteModelTheory.Query`: finite structures on `Fin n` and isomorphism-invariant Boolean queries.
- `PaperLib.FiniteModelTheory.LogicExt.DefinableQuery`, `LogicExt.Le`, `LogicExt.Lt`, `LogicExt.Canonizes`: query definability, expressive power comparison, and canonization.

**Main results**

- `PaperLib.FiniteModelTheory.Formula.realize_substRel`: soundness of head relation-variable substitution.
- `PaperLib.FiniteModelTheory.LogicExt.fpc_le`: `FPC` embeds into every extension `ext`.

**Sources**: [Otto 1997](https://doi.org/10.1007/978-3-662-21676-7), *Bounded Variable Logics and Counting*


### Two-Sorted Inflationary Fixed-Point Logic with Group-Order and Rank Operators

`PaperLib.ModelTheory.FiniteModelTheory.TwoSortedIFP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/TwoSortedIFP.lean) · 55 public theorems · 41 definitions · 1,363 lines

This module develops the two-sorted finite model theory framework for fixed-point logic with counting (`FPC`) and its algebraic extensions by the uniform matrix rank operator (`FP + rk`) and the permutation group-order operator (`FP + ord`).

**Main definitions**

- `PaperLib.FiniteModelTheory.TypedSignature`: finite typed relational signature.
- `PaperLib.FiniteModelTheory.TwoSortedStructure`: finite structure with numerical sort `A^≤`.
- `PaperLib.FiniteModelTheory.TwoSortedIso`: isomorphism fixing the numerical sort.
- `PaperLib.FiniteModelTheory.radixVal`, `PaperLib.FiniteModelTheory.radixEquiv`: base-`(|A|+1)` bijective positional encoding of numerical tuples.
- `PaperLib.FiniteModelTheory.permGraph`, `PaperLib.FiniteModelTheory.definedGroup`: graphs of permutations and groups generated by definable permutation families.
- `PaperLib.FiniteModelTheory.DefinesMatrix`, `PaperLib.FiniteModelTheory.matrixRankMod`: relations defining integer matrices and their rank over `ZMod p`.
- `PaperLib.FiniteModelTheory.LogicExt`, `PaperLib.FiniteModelTheory.Formula`, `PaperLib.FiniteModelTheory.Formula.Realize`: syntax and semantics of `FPC`, `FP + rk`, and `FP + ord`.

**Main results**

- `PaperLib.FiniteModelTheory.card_subgroup_perm_tuple_lt_two_pow`: bit-length bound showing every bit of `|G|` for `G ≤ Sym(A^e × (A^≤)^n)` is addressed by `2 * (e + n)` numerical coordinates.
- `PaperLib.FiniteModelTheory.ifpStep_stabilizes`: inflationary fixed points stabilize by the cardinality of the underlying finite type.
- `PaperLib.FiniteModelTheory.Formula.realize_relabel`, `PaperLib.FiniteModelTheory.Formula.realize_iso`: capture-avoiding variable relabeling and isomorphism invariance.

**Sources**: [Dahan 2025](https://doi.org/10.1109/lics65433.2025.00025), *Group Order Logic*; [Grohe 2017](https://doi.org/10.1017/9781139028868), *Descriptive Complexity, Canonisation, and Definable Graph Structure Theory*


### Width Measures, Instance Tree Decompositions, Friendly Measures, and Universal Models

`PaperLib.ModelTheory.FiniteModelTheory.UniversalModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/UniversalModel.lean) · 71 public theorems · 21 definitions · 1,423 lines

Flags: 1 formalization caveat

This module develops width measures on relational instances (`RelModelTheory.WidthMeasure`), generalization orderings (`RelModelTheory.WidthMeasure.Generalizes`), finite-domain expansion width (`RelModelTheory.expansionWidth`), instance tree decompositions and treewidth via Gaifman graphs (`RelModelTheory.InstanceTreeDecomp`, `PaperLib.RelModelTheory.RelInstance.treewidth`, `PaperLib.RelModelTheory.RelInstance.gaifmanGraph`), logic-generic bounded-width decidability predicates (`RelModelTheory.HasFiniteWidthModelProperty`, `RelModelTheory.WidthMeasure.IsFriendly`, `RelModelTheory.IsEffectivelyExpressibleIn`, `RelModelTheory.IsWidthControllable`), and universal and finitely universal model sets (`RelModelTheory.IsHomClosed`, `RelModelTheory.IsUniversalModelSet`, `RelModelTheory.IsFinitelyUniversalModelSet`).

**Main declarations**

- `RelModelTheory.WidthMeasure`, `RelModelTheory.WidthMeasure.Generalizes`, `RelModelTheory.WidthMeasure.Generalizes.refl`, `RelModelTheory.WidthMeasure.Generalizes.trans`, `RelModelTheory.WidthMeasure.Generalizes.isFiniteWidth`.
- `RelModelTheory.expansionWidth`, `RelModelTheory.expansionWidth_lt_top_iff`, `RelModelTheory.expansionWidth_chainInstance`, `RelModelTheory.expansionWidth_singletonDatabase`.
- `PaperLib.RelModelTheory.RelInstance.gaifmanGraph`, `RelModelTheory.InstanceTreeDecomp`, `RelModelTheory.InstanceTreeDecomp.width`, `PaperLib.RelModelTheory.RelInstance.treewidth`, `RelModelTheory.InstanceTreeDecomp.isTreeDecomposition_gaifmanGraph`, `RelModelTheory.InstanceTreeDecomp.ofGaifmanTreeDecomposition`, `RelModelTheory.chainInstance_treewidth_le_one`, `RelModelTheory.chainInstance_treewidth_eq_one`, `PaperLib.RelModelTheory.RelInstance.treewidth_lt_top_of_finite`, `RelModelTheory.treewidth_generalizes_expansionWidth`, `RelModelTheory.not_expansionWidth_generalizes_treewidth`.
- `PaperLib.RelModelTheory.RelInstance.IsCountable.exists_iso_nat`, `RelModelTheory.HasFiniteWidthModelProperty`, `RelModelTheory.WidthMeasure.IsFriendly`, `RelModelTheory.WidthMeasure.IsFriendly.rePred_satisfiable_finite_width`, `RelModelTheory.IsEffectivelyExpressibleIn`, `RelModelTheory.IsWidthControllable`, `RelModelTheory.IsWidthControllable.mono`, `RelModelTheory.IsEffectivelyExpressibleIn.isFriendly_transfer`.
- `RelModelTheory.IsHomClosed`, `RelModelTheory.IsUniversalModelSet`, `RelModelTheory.IsFinitelyUniversalModelSet`, `RelModelTheory.IsUniversalModel`, `RelModelTheory.IsFinitelyUniversalModel`, `RelModelTheory.IsUniversalModelSet.isFinitelyUniversalModelSet`, `RelModelTheory.IsWidthControllable.of_universalModelSet`.

**Literature-linked results**

- *theorem, close match* — Correspondence between instance tree decompositions and Gaifman-graph tree decompositions, strict generalization of expansion width by treewidth, c.e. bounded-width satisfiability, and query entailment over universal model sets. (8 declarations; Robertson & Seymour 1986; Courcelle 1990; Baget, Leclère, Mugnier & Salvat 2011; Fagin, Kolaitis, Miller & Popa 2005)

**Sources**: [Robertson & Seymour 1986](https://doi.org/10.1016/0196-6774(86)90023-4), *Graph minors. II. Algorithmic aspects of tree-width*; [Baget, Leclère, Mugnier & Salvat 2011](https://doi.org/10.1016/j.artint.2011.03.002), *On rules with existential variables: walking the decidability line*; [Fagin, Kolaitis, Miller & Popa 2005](https://doi.org/10.1016/j.tcs.2004.10.033), *Data exchange: semantics and query answering*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Courcelle 1990](https://doi.org/10.1016/0890-5401(90)90043-h), *The monadic second-order logic of graphs. I: Recognizable sets of finite graphs*; Abiteboul, Hull & Vianu 1995, *Foundations of Databases*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Universe Transfer and Isomorphism Invariance for Universal Models

`PaperLib.ModelTheory.FiniteModelTheory.UniversalModelTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteModelTheory/UniversalModelTransfer.lean) · 5 public theorems · 0 definitions · 225 lines

This module proves cross-universe isomorphism invariance of knowledge base satisfaction and model universality (`PaperLib.RelModelTheory.RelInstance.Iso.modelsKB_iff`, `PaperLib.RelModelTheory.RelInstance.Iso.isUniversalModel_iff`), embeds every countable relational instance over an arbitrary null universe into a countable instance over `SkolemNull sig C Empty` (`PaperLib.RelModelTheory.RelInstance.IsCountable.exists_iso_skolemNull`), and provides a universe-transfer criterion for finite-$w$ ruleset membership (`RelModelTheory.IsFiniteWSet.of_iso_universal`).

**Main results**

- `PaperLib.RelModelTheory.RelInstance.Iso.modelsKB_iff`: relational instance isomorphisms across arbitrary null universes preserve and reflect knowledge base satisfaction.
- `PaperLib.RelModelTheory.RelInstance.Iso.isUniversalModel_iff`: relational instance isomorphisms across arbitrary null universes preserve and reflect universality for a knowledge base.
- `PaperLib.RelModelTheory.RelInstance.IsCountable.exists_iso_of_injective_nat`: every countable relational instance is isomorphic to a countable instance over any null type admitting an injection from `ℕ`.
- `PaperLib.RelModelTheory.RelInstance.IsCountable.exists_iso_skolemNull`: every countable relational instance over an arbitrary null type is isomorphic to a countable instance over `SkolemNull sig C Empty`.
- `RelModelTheory.IsFiniteWSet.of_iso_universal`: transfers countable universal models of finite width from an arbitrary null universe `N` to `SkolemNull sig C Empty` along any isomorphism-invariant width measure.

**Literature-linked results**

- *theorem, close match* — Cross-universe isomorphism invariance of knowledge-base satisfaction and universal models, standardization of countable instances over Skolem nulls, and transfer of finite-width universal models. (4 declarations; Fagin, Kolaitis, Miller & Popa 2005; Baget, Leclère, Mugnier & Salvat 2011; Calì, Gottlob & Kifer 2013)

**Sources**: [Fagin, Kolaitis, Miller & Popa 2005](https://doi.org/10.1016/j.tcs.2004.10.033), *Data exchange: semantics and query answering*; [Baget, Leclère, Mugnier & Salvat 2011](https://doi.org/10.1016/j.artint.2011.03.002), *On rules with existential variables: walking the decidability line*; [Calì, Gottlob & Kifer 2013](https://doi.org/10.1613/jair.3873), *Taming the Infinite Chase: Query Answering under Expressive Relational Constraints*; Abiteboul, Hull & Vianu 1995, *Foundations of Databases*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*


