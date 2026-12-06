# Skolem

Area `PaperLib.ModelTheory.Skolem` of DeepMind's PaperLib: 3 modules, 106 public theorems, 57 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EhrenfeuchtMostowski/IndiscernibleHull` | 32 | Order-Indiscernible Sequences and Ehrenfeucht–Mostowski Indiscernible Hulls |
| `EhrenfeuchtMostowski/SkolemExpansion` | 23 | Iterated Henkin–Skolem Functional Expansions and Skolem Hulls |
| `EhrenfeuchtMostowskiHull/SkolemEhrenfeuchtMostowski` | 51 | Canonical Iterated Skolemization, Ramsey Indiscernibles, and Ehrenfeucht–Mostowski Models |

### Order-Indiscernible Sequences and Ehrenfeucht–Mostowski Indiscernible Hulls

`PaperLib.ModelTheory.Skolem.EhrenfeuchtMostowski.IndiscernibleHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Skolem/EhrenfeuchtMostowski/IndiscernibleHull.lean) · 32 public theorems · 9 definitions · 1,344 lines

This module develops parameter-free order-indiscernible sequences `IsOrderIndiscernibleSeq`, the Ehrenfeucht–Mostowski theorem via finite hypergraph Ramsey and compactness, Ehrenfeucht– Mostowski Skolem hulls `emHull` and `emHullReduct`, faithful transport of order automorphisms `emAutOfOrderIso`, and the upper bound `≤ max L.card ℵ₀` on `1`-types realized in `EM(I)` over cuts and finite parameter subsets of `I`, all proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsOrderIndiscernibleSeq`, `isOrderIndiscernibleSeq_def`, `isOrderIndiscernibleSeq_iff`, `IsOrderIndiscernibleSeq.const`, `IsOrderIndiscernibleSeq.comp_strictMono`, `IsOrderIndiscernibleSeq.of_elementaryEmbedding`, `IsOrderIndiscernibleSeq.map_elementaryEmbedding`, `IsOrderIndiscernibleSeq.reduct`, `isOrderIndiscernibleSeq_iff_isIndiscernibleSeq`, `IsOrderIndiscernibleSeq.const_or_injective`, `ehrenfeuchtMostowski_exists_indiscernibles`, `ehrenfeuchtMostowski_exists_skolemIndiscernibles`, `emHull`, `emHull_def`, `emHull_mem_of_index`, `emHull_isElementary`, `mem_emHull_iff`, `card_emHull_le`, `emHullReduct`, `emHullReduct_def`, `emHullReduct_mem_of_index`, `emHullReduct_isElementary`, `emSkolemAutOfOrderIso`, `emSkolemAutOfOrderIso_apply_gen`, `emSkolemAutOfOrderIso_refl`, `emSkolemAutOfOrderIso_trans`, `emSkolemAutOfOrderIso_symm`, `emAutOfOrderIso`, `emAutOfOrderIso_apply_gen`, `emAutOfOrderIso_refl`, `emAutOfOrderIso_trans`, `emAutOfOrderIso_symm`, `emAutOfOrderIso_injective`, `card_realizedOneTypes_over_cut_le`, `card_realizedOneTypes_over_finset_le`, `exists_emAut_int_nontrivial_witness`, `not_isOrderIndiscernibleSeq_int_witness`

**Literature-linked results**

- *theorem, exact match* — Definitions of parameter-free order-indiscernible sequences, Ehrenfeucht-Mostowski Skolem hulls and their language reducts, and induced automorphism transport maps. (5 declarations; Ehrenfeucht & Mostowski 1956; Tent & Ziegler 2012; Marker 2002)
- *theorem, exact match* — Ehrenfeucht-Mostowski theorem producing models with injective order-indiscernible sequences indexed by arbitrary linear orders, together with elementarity and cardinality bounds of EM hulls. (7 declarations; Ehrenfeucht & Mostowski 1956; Ramsey 1930; Tent & Ziegler 2012; Hodges 1993)
- *theorem, close match* — Functorial and faithful embedding of Aut(I, &lt;) into Aut(EM(I)) and upper bounds &lt;= max(|L|, aleph_0) on complete 1-types realized in EM(I) over cuts and finite parameter subsets. (6 declarations; Ehrenfeucht & Mostowski 1956; Tent & Ziegler 2012; Marker 2002; Chang & Keisler 1966)

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Ehrenfeucht & Mostowski 1956](https://doi.org/10.4064/fm-43-1-50-68), *Models of axiomatic theories admitting automorphisms*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*


### Iterated Henkin–Skolem Functional Expansions and Skolem Hulls

`PaperLib.ModelTheory.Skolem.EhrenfeuchtMostowski.SkolemExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Skolem/EhrenfeuchtMostowski/SkolemExpansion.lean) · 23 public theorems · 13 definitions · 779 lines

This module develops the classical `ω`-stage Henkin–Skolem functional expansion `(L^Sk, T^Sk)`, conservative Skolemization, built-in Skolem functions, automatic elementarity of substructures, and Skolem hulls with cardinality bounds `≤ max (max #A L.card) ℵ₀`, under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`skolemStepLang`, `skolemStepSuccLHom`, `skolemExpansionLanguage`, `skolemBaseLHom`, `skolemStepToExpansionLHom`, `skolemBaseLHom_injective`, `skolemStepToExpansionLHom_comp_succ`, `skolemStepToExpansionLHom_injective`, `exists_stage_of_boundedFormula`, `skolemAxiom`, `skolemAxioms`, `skolemTheory`, `skolemTheory_def`, `model_skolemTheory_iff`, `realize_skolemAxiom_iff`, `exists_skolemExpansionStructure`, `skolemTheory_isSatisfiable_iff`, `skolemTheory_models_iff`, `card_skolemExpansionLanguage_le`, `HasBuiltInSkolem`, `hasBuiltInSkolem_def`, `hasBuiltInSkolem_iff`, `hasBuiltInSkolem_of_models_skolemAxioms`, `hasBuiltInSkolem_substructure_isElementary`, `isElementary_substructureReduct`, `skolemHull`, `skolemHull_def`, `mem_skolemHull_iff`, `subset_skolemHull`, `skolemHull_isElementary`, `skolemHull_reduct_isElementary`, `card_skolemHull_le`, `exists_skolemExpansion_nat_witness`

**Literature-linked results**

- *theorem, close match* — Iterated finite-stage and omega-stage Skolem language expansions, Skolem axiom theories, built-in Skolem functions, and Skolem hulls. (10 declarations; Tarski & Vaught 1958; Hodges 1993; Marker 2002; Tent & Ziegler 2012)
- *theorem, exact match* — Conservativity of iterated Skolemization, cardinality bound |L^Sk| &lt;= max(|L|, aleph_0), Tarski-Vaught elementarity of substructures under built-in Skolem functions, and Downward Lowenheim-Skolem hull bounds. (11 declarations; Tarski & Vaught 1958; Hodges 1993; Marker 2002; Chang & Keisler 1966)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Tarski & Vaught 1958](https://openalex.org/W2601523163), *Arithmetical extensions of relational systems*


### Canonical Iterated Skolemization, Ramsey Indiscernibles, and Ehrenfeucht–Mostowski Models

`PaperLib.ModelTheory.Skolem.EhrenfeuchtMostowskiHull.SkolemEhrenfeuchtMostowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Skolem/EhrenfeuchtMostowskiHull/SkolemEhrenfeuchtMostowski.lean) · 51 public theorems · 35 definitions · 1,404 lines

Flags: 1 formalization caveat

This module formalizes three foundational constructions of first-order model theory under standard Lean axioms:

1. **Canonical iterated Skolemization and Skolem hulls (Tarski–Vaught)**: We construct the canonical iterated Skolem hierarchy `skolemPrefix L k` and its direct limit `skolemLanguage L` without universe bumps, prove finite-stage pullback of every bounded formula, bound `(skolemLanguage L).card ≤ max ℵ₀ L.card`, equip any nonempty `L`-structure with a built-in Skolem expansion `skolemLanguageStructure`, and prove via the Tarski–Vaught test that every `skolemLanguage L`-substructure of a model of `skolemAxioms L` is elementary with elementary `L`-reduct and cardinality-bounded Skolem hulls.
2. **Order-indiscernible sequences via finite hypergraph Ramsey and compactness**: Using finite hypergraph Ramsey (`Finset.exists_isHypergraphRamsey`) and compactness (`Theory.isSatisfiable_iff_isFinitelySatisfiable`), we construct injective order-indiscernible sequences indexed by any linear order `(I, <)` in models of any theory with an infinite model, together with elementary-extension versions over an infinite base structure.
3. **Ehrenfeucht–Mostowski models `EM(I)`, automorphism lifting, and bounded realized types**: We define Ehrenfeucht–Mostowski hulls `ehrenfeuchtMostowskiHull`, construct `EM(I)` models, prove unique functorial lifting of order automorphisms `I ≃o I` to automorphisms of `EM(I)`, and bound realized `k`-types over `EM(B)` for finite `B` and for well-ordered `I` via Dedekind-cut profiles.

**Public declarations** (extracted from source; the module docstring lists none)

`skolemPrefix`, `skolemPrefix_zero_def`, `skolemPrefix_succ_def`, `skolemPrefix_relations`, `skolemPrefixStep`, `SkolemFunc`, `skolemLanguage`, `skolemLanguage_def`, `skolemBaseHom`, `skolemBaseHom_def`, `skolemBaseHom_injective`, `skolemPrefixHom`, `skolemPrefixHom_comp_step`, `skolemPrefixHom_injective`, `exists_skolemPrefix_pullback`, `skolemFunc`, `skolemAxiom`, `skolemAxioms`, `skolemAxioms_def`, `skolemTheory`, `skolemTheory_def`, `realize_skolemAxiom_iff`, `models_skolemAxioms_iff`, `card_skolemLanguage_le`, `skolemLanguageStructure`, `skolemBaseHom_isExpansionOn_skolemLanguageStructure`, `models_skolemAxioms_skolemLanguageStructure`, `models_skolemTheory_skolemLanguageStructure`, `skolemHull`, `skolemHull_def`, `subset_skolemHull`, `substructure_isElementary_of_models_skolemAxioms`, `substructureReduct_isElementary_of_models_skolemAxioms`, `skolemExpansion_elementaryHull_tarskiVaught`, `skolemHullElementarySubstructure`, `coe_skolemHullElementarySubstructure`, `ramseyCompactness_orderIndiscernibles_exists`, `ramseyCompactness_orderIndiscernibles_of_exists_infinite_model`, `ramseyCompactness_orderIndiscernibles_unit`, `ramseyCompactness_orderIndiscernibles_elementaryExtension` …

**Literature-linked results**

- *theorem, close match* — Canonical iterated Skolem hierarchy and choice-based Skolem expansion structure, elementary Skolem hulls, Ehrenfeucht-Mostowski hulls EM(I), automorphism lifts, and cut profiles. (16 declarations; Ehrenfeucht & Mostowski 1956; Tarski & Vaught 1958; Tent & Ziegler 2012)
- *theorem, exact match* — Finite-stage pullback in the canonical Skolem hierarchy, satisfaction of Skolem axioms, and Tarski-Vaught elementarity of Skolem hulls and their base-language reducts. (7 declarations; Tarski & Vaught 1958; Hodges 1993; Marker 2002)
- *theorem, close match* — Existence of order-indiscernible sequences via finite hypergraph Ramsey and compactness, construction of EM(I) models, unique functorial lifting of linear-order automorphisms, and stability-theoretic bounds on realized k-types over finite and well-ordered subhulls. (9 declarations; Ehrenfeucht & Mostowski 1956; Ramsey 1930; Tent & Ziegler 2012; Chang & Keisler 1966)

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Ehrenfeucht & Mostowski 1956](https://doi.org/10.4064/fm-43-1-50-68), *Models of axiomatic theories admitting automorphisms*; [Tarski & Vaught 1958](https://openalex.org/W2601523163), *Arithmetical extensions of relational systems*; [Ramsey 1930](https://doi.org/10.1112/plms/s2-30.1.264), *On a Problem of Formal Logic*


