# Syntax

Area `PaperLib.ModelTheory.Syntax` of DeepMind's PaperLib: 9 modules, 376 public theorems, 113 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundedOperations` | 21 | Iterated Quantification, Bound Substitution, and Symbol Footprints for Bounded Formulas |
| `GuardedFragment/ChartClosure` | 37 | Guarded Subformula Closures and Boolean Chart-Pruning Operators |
| `GuardedFragment/ChartModel` | 4 | Soundness and Tree-Unravelling Completeness of Guarded Chart Pruning |
| `GuardedFragment/ModalCounter` | 26 | Binary Counter Gadgets and Polish Token Combinators in Modal Logic `K + U` |
| `GuardedFragment/ModalTranslation` | 16 | Polynomial-Time Standard Translation from Modal Logic `K + U` to `GF²` |
| `GuardedFragment/TokenScan` | 36 | Polish Token Decoding, Subtree Scanning, and Bottom-Up Free-Variable Tabulation |
| `InfinitaryFragmentInterop/InfinitaryMorleyization` | 76 | Infinitary Syntax, Fragment Subformula Closure, and Morleyization Interoperability Bridge |
| `QuantifierRankHintikka/PrenexHintikka` | 86 | Quantifier Rank, Prenex Normal Form, Alternation Hierarchy, and Finite-Relational Hintikka |
| `SyntacticCoordMorleyInterop/SyntacticMorleyBridge` | 74 | Syntactic, Coordinate Interpretation, and Full Morleyization Interoperability |

### Iterated Quantification, Bound Substitution, and Symbol Footprints for Bounded Formulas

`PaperLib.ModelTheory.Syntax.BoundedOperations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Syntax/BoundedOperations.lean) · 21 public theorems · 5 definitions · 371 lines

This module provides reusable syntactic and semantic operations on first-order bounded formulas (`FirstOrder.Language.BoundedFormula`) under standard Lean axioms: iterated existential block quantification over trailing bound variables, simultaneous substitution of terms into bound variables, and finite function/relation symbol footprints together with sublanguage preimage existence along language homomorphisms.

**Main definitions**

- `PaperLib.FirstOrder.BoundedFormula.exsK`: existentially quantifies the trailing `l` bound variables of a bounded formula in `L.BoundedFormula α (m + l)`.
- `PaperLib.FirstOrder.BoundedFormula.liftBoundSubst`, `PaperLib.FirstOrder.BoundedFormula.substBound`: simultaneous substitution of a tuple `Fin m → L.Term (α ⊕ Fin n)` into the `m` bound variables of `L.BoundedFormula α m`.
- `PaperLib.FirstOrder.BoundedFormula.functionsIn`, `PaperLib.FirstOrder.BoundedFormula.relationsIn`: sets of function and relation symbols occurring in a bounded formula.

**Main results**

- `PaperLib.FirstOrder.BoundedFormula.realize_exsK`: semantic characterization of `exsK` via `Fin.append`.
- `PaperLib.FirstOrder.BoundedFormula.realize_substBound`: semantic realization of `substBound`.
- `PaperLib.FirstOrder.BoundedFormula.functionsIn_finite`, `PaperLib.FirstOrder.BoundedFormula.relationsIn_finite`: finiteness of symbol footprints.
- `PaperLib.FirstOrder.LHom.exists_eq_onBoundedFormula_of_subset_range`, `PaperLib.FirstOrder.LHom.exists_eq_onFormula_of_subset_range`, `PaperLib.FirstOrder.LHom.exists_eq_onSentence_of_subset_range`: preimage existence along a language homomorphism covering a formula's symbol footprint.

**Sources**: [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### Guarded Subformula Closures and Boolean Chart-Pruning Operators

`PaperLib.ModelTheory.Syntax.GuardedFragment.ChartClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Syntax/GuardedFragment/ChartClosure.lean) · 37 public theorems · 16 definitions · 907 lines

Flags: 2 formalization caveats

Develops the pre-order subformula and guard closure (`subformulas`, `guardFormula`, `closureFormulas`), syntactic well-guardedness Boolean checker (`wellGuardedBool`), variable-tuple and subset enumerations (`tupleVal`, `tupleAt`, `maskSet`), and deterministic Boolean chart-pruning operators (`chartBit`, `atomEvalSig`, `localEntryOk`, `isLocalChart`, `chartAgree`, `pruneWitnessOk`, `pruneStep`, `prunedCharts`, `gfDecideSat`) for the equality-free Guarded Fragment over `GFArityLang` and `Fin k`, proving fixed-point stabilization (`pruneStep_prunedCharts`) under standard Lean axioms.

**Main declarations**

- `PaperLib.GuardedFragment.subformulas`, `PaperLib.GuardedFragment.guardFormula`, `PaperLib.GuardedFragment.closureFormulas`: pre-order subformula list and `2 * M`-element closure.
- `PaperLib.GuardedFragment.wellGuardedBool`: Boolean checker for `GFFormula.WellGuarded`.
- `PaperLib.GuardedFragment.tupleVal`, `PaperLib.GuardedFragment.tupleAt`, `PaperLib.GuardedFragment.maskSet`: enumerations of `Fin k → Fin k` and `Finset (Fin k)`.
- `PaperLib.GuardedFragment.chartBit`, `PaperLib.GuardedFragment.atomEvalSig`, `PaperLib.GuardedFragment.localEntryOk`, `PaperLib.GuardedFragment.isLocalChart`, `PaperLib.GuardedFragment.chartAgree`, `PaperLib.GuardedFragment.pruneWitnessOk`, `PaperLib.GuardedFragment.pruneStep`, `PaperLib.GuardedFragment.prunedCharts`, `PaperLib.GuardedFragment.gfDecideSat`: Boolean chart coherence, overlap agreement, fixed-point pruning, and satisfiability decision operator.
- `PaperLib.GuardedFragment.pruneStep_prunedCharts`: `prunedCharts k φ₀` is a fixed point of `pruneStep k φ₀`.

**Literature-linked results**

- *theorem, narrower than source* — Bit-encoded subformula/guard closure, k-tuple assignments, local Hintikka/type charts, chart agreement on shared variable masks, and iterated chart pruning for k-variable Guarded Fragment satisfiability. (16 declarations; Grädel 1999; Andréka, Németi & van Benthem 1998; Marx & Venema 2007)
- *theorem, narrower than source* — Closure-size bounds, hereditary well-guardedness of subformulas, surjectivity of encoded k-tuples and variable masks, and fixed-point stabilization of iterative chart pruning. (7 declarations; Grädel 1999; Marx & Venema 2007)

**Sources**: [Grädel, Kolaitis, Libkin et al. 2007](https://doi.org/10.1007/3-540-68804-8), *Finite Model Theory and Its Applications*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Grädel 1999](https://doi.org/10.2307/2586808), *On the Restraining Power of Guards*; [Andréka, Németi & van Benthem 1998](https://doi.org/10.1023/a:1004275029985), *Modal Languages and Bounded Fragments of Predicate Logic*; [Marx & Venema 2007](https://doi.org/10.1007/3-540-68804-8_7), *Local Variations on a Loose Theme: Modal Logic and Decidability*


### Soundness and Tree-Unravelling Completeness of Guarded Chart Pruning

`PaperLib.ModelTheory.Syntax.GuardedFragment.ChartModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Syntax/GuardedFragment/ChartModel.lean) · 4 public theorems · 8 definitions · 859 lines

Proves model-theoretic soundness and injective tree-unravelling completeness (`gfDecideSat_eq_true_iff`, `gfDecideFull_eq_true_iff`) for the deterministic Boolean chart-pruning decision procedure on the equality-free Guarded Fragment over `GFArityLang` and `Fin k`.

**Main declarations**

- `PaperLib.GuardedFragment.gfDecideFull`: combined Boolean decision operator checking syntactic well-guardedness (`wellGuardedBool`) and chart satisfiability (`gfDecideSat`).
- `PaperLib.GuardedFragment.gfDecideSat_eq_true_iff`: for well-guarded `φ₀`, `gfDecideSat k φ₀ = true ↔ φ₀.IsSatisfiable`.
- `PaperLib.GuardedFragment.gfDecideFull_eq_true_iff`: `gfDecideFull k φ₀ = true ↔ φ₀.WellGuarded ∧ φ₀.IsSatisfiable`.

**Literature-linked results**

- *theorem, narrower than source* — Combined syntactic well-guardedness and pruned-chart satisfiability decision procedure for Guarded Fragment formulas. (1 declaration; Grädel 1999; Marx & Venema 2007)
- *theorem, close match* — Soundness and completeness of the type-chart elimination algorithm for satisfiability of well-guarded formulas in the Guarded Fragment. (2 declarations; Grädel 1999; Andréka, Németi & van Benthem 1998; Marx & Venema 2007)

**Sources**: [Grädel, Kolaitis, Libkin et al. 2007](https://doi.org/10.1007/3-540-68804-8), *Finite Model Theory and Its Applications*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Grädel 1999](https://doi.org/10.2307/2586808), *On the Restraining Power of Guards*; [Marx & Venema 2007](https://doi.org/10.1007/3-540-68804-8_7), *Local Variations on a Loose Theme: Modal Logic and Decidability*; [Andréka, Németi & van Benthem 1998](https://doi.org/10.1023/a:1004275029985), *Modal Languages and Bounded Fragments of Predicate Logic*


### Binary Counter Gadgets and Polish Token Combinators in Modal Logic `K + U`

`PaperLib.ModelTheory.Syntax.GuardedFragment.ModalCounter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Syntax/GuardedFragment/ModalCounter.lean) · 26 public theorems · 11 definitions · 902 lines

Constructs `E`-bit LSB-first binary counter formulas over propositional variable blocks `base, ..., base + E - 1` in multimodal logic `K + U` (`MultiModal.Formula Bool ℕ`), proves their exact Kripke semantics across local `R`-transitions (`box false`), and establishes deterministic polynomial-time Polish bit-chunk compilation combinators under standard Lean axioms.

**Main definitions**

- `PaperLib.GuardedFragment.modalTokens`: canonical pre-order Polish bit-chunk list of a `MultiModal.Formula Bool ℕ` formula.
- `PaperLib.GuardedFragment.readCounterBits`, `PaperLib.GuardedFragment.readCounterVal`: the `E`-bit Boolean list and LSB-first natural number `< 2 ^ E` read from a Kripke valuation at `base`.
- `PaperLib.GuardedFragment.copyVarAcrossBox`: modal formula forcing truth-value agreement of a propositional variable across all `box false` transitions.
- `PaperLib.GuardedFragment.counterAllFalse`, `PaperLib.GuardedFragment.counterAllTrue`, `PaperLib.GuardedFragment.counterEqConst`: local `E`-bit counter boundary and constant-matching formulas.
- `PaperLib.GuardedFragment.counterCopyBox`, `PaperLib.GuardedFragment.counterZeroBox`, `PaperLib.GuardedFragment.counterStepBox`: modal `box false` propagation formulas enforcing `val' = val`, `val' = 0`, `val' = val + 1` (`flip = false`), and `val' = val - 1` (`flip = true`).

**Main results**

- `PaperLib.GuardedFragment.readCounterVal_lt_two_pow`: `readCounterVal V base E w < 2 ^ E`.
- `PaperLib.GuardedFragment.kripkeSatisfies_counterAllFalse_iff`, `PaperLib.GuardedFragment.kripkeSatisfies_counterAllTrue_iff`, `PaperLib.GuardedFragment.kripkeSatisfies_counterEqConst_iff`: exact Kripke characterizations of local counter tests.
- `PaperLib.GuardedFragment.kripkeSatisfies_counterCopyBox_iff`, `PaperLib.GuardedFragment.kripkeSatisfies_counterZeroBox_iff`, `PaperLib.GuardedFragment.kripkeSatisfies_counterStepBox_false_iff`, `PaperLib.GuardedFragment.kripkeSatisfies_counterStepBox_true_iff`: exact Kripke characterizations of `box false` counter transitions.
- `PaperLib.GuardedFragment.computableInPolyTime_conjList_range`, `PaperLib.GuardedFragment.computableInPolyTime_counterFormulas`: deterministic polynomial-time constructibility of Polish bit-chunk encodings for indexed conjunctions and all counter gadgets.

**Literature-linked results**

- *theorem, narrower than source* — Polish-token encodings of bimodal K + U formulas and E-bit binary counter preservation, initialization, and increment/decrement modal formulas. (11 declarations; Blackburn, de Rijke & Venema 2001; Hemaspaandra 1996)
- *theorem, close match* — Kripke semantic correctness and polynomial-time constructibility of binary counter gadgets modulo 2^E in modal logic with the universal modality. (7 declarations; Blackburn, de Rijke & Venema 2001; Hemaspaandra 1996)

**Sources**: [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Grädel, Kolaitis, Libkin et al. 2007](https://doi.org/10.1007/3-540-68804-8), *Finite Model Theory and Its Applications*; [Hemaspaandra 1996](https://doi.org/10.1305/ndjfl/1040046086), *The Price of Universality*


### Polynomial-Time Standard Translation from Modal Logic `K + U` to `GF²`

`PaperLib.ModelTheory.Syntax.GuardedFragment.ModalTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Syntax/GuardedFragment/ModalTranslation.lean) · 16 public theorems · 11 definitions · 982 lines

Constructs the variable-alternating two-variable guarded standard translation (`modalToGFAt`, `modalToGF`) from multimodal logic `K + U` (`MultiModal.Formula Bool ℕ`) into the two-variable equality-free Guarded Fragment `FirstOrder.Language.GFFormula GFArityLang (Fin 2)` under standard Lean axioms.

**Main definitions**

- `PaperLib.GuardedFragment.modalToGFAt`: variable-indexed (`v : Bool`) standard translation of `MultiModal.Formula Bool ℕ` into `FirstOrder.Language.GFFormula GFArityLang (Fin 2)`.
- `PaperLib.GuardedFragment.modalToGF`: rooted standard translation anchoring the initial world in the unary domain guard `R₀(x₀)`.
- `PaperLib.GuardedFragment.compileModalUTokens`: streaming pre-order Polish bit-chunk compiler from `K + U` token lists to `GF²` token lists.

**Main results**

- `PaperLib.GuardedFragment.freeVars_modalToGFAt_subset`: `modalToGFAt v φ` has free variables contained in `{if v then 1 else 0}`.
- `PaperLib.GuardedFragment.wellGuarded_modalToGFAt`, `PaperLib.GuardedFragment.wellGuarded_modalToGF`: every translated formula is syntactically well-guarded.
- `PaperLib.GuardedFragment.isSatisfiable_modalToGF_iff`: `modalToGF φ` is satisfiable over `GFArityLang` if and only if `φ` is Kripke-satisfiable in `K + U`.
- `PaperLib.GuardedFragment.encodeTokens_modalToGF_eq`: exact agreement between `GFFormula.encodeTokens (modalToGF φ)` and `compileModalUTokens`.
- `PaperLib.GuardedFragment.computableInPolyTime_compileModalUTokens`: `compileModalUTokens` is computable in deterministic polynomial time under `Computability.encodeBitChunks`.

**Literature-linked results**

- *theorem, close match* — Alternating two-variable standard translation from modal logic K + U into the two-variable Guarded Fragment and its streaming Polish-token compiler. (10 declarations; Andréka, Németi & van Benthem 1998; Grädel 1999; Blackburn, de Rijke & Venema 2001)
- *theorem, exact match* — Well-guardedness, equisatisfiability between K + U Kripke models and first-order GF^2 structures, and polynomial-time computability of the standard modal-to-guarded translation. (5 declarations; Andréka, Németi & van Benthem 1998; Grädel 1999; Blackburn, de Rijke & Venema 2001)

**Sources**: [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Grädel, Kolaitis, Libkin et al. 2007](https://doi.org/10.1007/3-540-68804-8), *Finite Model Theory and Its Applications*; [Andréka, Németi & van Benthem 1998](https://doi.org/10.1023/a:1004275029985), *Modal Languages and Bounded Fragments of Predicate Logic*; [Grädel 1999](https://doi.org/10.2307/2586808), *On the Restraining Power of Guards*


### Polish Token Decoding, Subtree Scanning, and Bottom-Up Free-Variable Tabulation

`PaperLib.ModelTheory.Syntax.GuardedFragment.TokenScan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Syntax/GuardedFragment/TokenScan.lean) · 36 public theorems · 15 definitions · 1,383 lines

Flags: 2 formalization caveats

Develops polynomial-time bit-chunk decoding (`decodeBitChunks`), capped unary exponentiation (`powCap`), bounded variable-index decoding (`decodeVarLt`), Polish constructor tag classifiers (`isRelTok`, `isNotTok`, `isAndTok`, `isExTok`), linear stack-depth subtree scanning (`leftSubtreeLen`), and bottom-up free-variable bitmask tabulation (`fvTable`) over `GFFormula.encodeTokens` under standard Lean axioms.

**Main declarations**

- `PaperLib.GuardedFragment.decodeBitChunks`: total left-inverse decoder for `encodeBitChunks`, computable in polynomial time (`computableInPolyTime_decodeBitChunks`).
- `PaperLib.GuardedFragment.powCap`, `PaperLib.GuardedFragment.decodeVarLt`: capped unary exponentiation and bounded variable-index decoding in polynomial time.
- `PaperLib.GuardedFragment.isRelTok`, `PaperLib.GuardedFragment.isNotTok`, `PaperLib.GuardedFragment.isAndTok`, `PaperLib.GuardedFragment.isExTok`: 3-bit Polish constructor tag predicates.
- `PaperLib.GuardedFragment.leftSubtreeLen`, `PaperLib.GuardedFragment.fvTable`: polynomial-time left-conjunct subtree scanner and bottom-up `M × k` free-variable bitmask table.

**Literature-linked results**

- *theorem, narrower than source* — Bit-chunk decoders, capped exponentiation, Polish token tag predicates, prefix-subtree length scanner, and bottom-up free-variable mask tables for encoded Guarded Fragment syntax. (11 declarations; Grädel 1999)
- *theorem, narrower than source* — Correctness and polynomial-time computability of Polish subtree scanning and free-variable mask computation on Guarded Fragment token streams. (10 declarations; Grädel 1999)

**Sources**: [Grädel, Kolaitis, Libkin et al. 2007](https://doi.org/10.1007/3-540-68804-8), *Finite Model Theory and Its Applications*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Grädel 1999](https://doi.org/10.2307/2586808), *On the Restraining Power of Guards*


### Infinitary Syntax, Fragment Subformula Closure, and Morleyization Interoperability Bridge

`PaperLib.ModelTheory.Syntax.InfinitaryFragmentInterop.InfinitaryMorleyization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Syntax/InfinitaryFragmentInterop/InfinitaryMorleyization.lean) · 76 public theorems · 12 definitions · 1,350 lines

This module establishes the syntactic and semantic interoperability bridge connecting finitary first-order formulas (`FirstOrder.Language.BoundedFormula`), countable and general infinitary formulas (`FirstOrder.Language.BoundedFormulaω` and `FirstOrder.Language.BoundedFormulaInf`), generated `L_{ω₁,ω}`-fragments (`FirstOrder.Language.Fragment.generated`), and first-order Morleyization (`FirstOrder.Language.morleyize`, `FirstOrder.Language.morleyExpansion`, `FirstOrder.Language.definingTheory`, `FirstOrder.Language.morleyTheory`).

**Main declarations**

- `ModelTheory.InfinitaryGaifmanInterop.toInf_injective`, `ModelTheory.InfinitaryGaifmanInterop.toOmega_injective`, `ModelTheory.InfinitaryGaifmanInterop.reindex_injective`, `ModelTheory.InfinitaryGaifmanInterop.boundedFormulaToInfEmbedding`, `ModelTheory.InfinitaryGaifmanInterop.boundedFormulaToOmegaEmbedding`, `ModelTheory.InfinitaryGaifmanInterop.boundedFormulaReindexEmbedding`, `ModelTheory.InfinitaryGaifmanInterop.boundedFormulaOmega_embed_infinitary`, `ModelTheory.InfinitaryGaifmanInterop.formulaOmega_embed_infinitary`, `ModelTheory.InfinitaryGaifmanInterop.sentenceOmega_embed_infinitary`.
- `ModelTheory.InfinitaryGaifmanInterop.IsSubformula`, `ModelTheory.InfinitaryGaifmanInterop.subformulaClosure`, `ModelTheory.InfinitaryGaifmanInterop.mem_fragmentGenerated_iff_exists_isSubformula`, `ModelTheory.InfinitaryGaifmanInterop.fragmentGenerated_closure_subformulas`.
- `ModelTheory.InfinitaryGaifmanInterop.canonicalMorleyExpansion_unique`, `ModelTheory.InfinitaryGaifmanInterop.canonicalMorleyExpansion_unique_of_fragment`, `ModelTheory.InfinitaryGaifmanInterop.canonicalMorleyExpansion_unique_firstOrder`, `ModelTheory.InfinitaryGaifmanInterop.elementaryEmbeddingToMorleyEmbedding`, `ModelTheory.InfinitaryGaifmanInterop.morleyEmbeddingToElementaryEmbedding`, `ModelTheory.InfinitaryGaifmanInterop.morleyEmbeddingEquivElementaryEmbedding`, `ModelTheory.InfinitaryGaifmanInterop.aElementary_iff_morleyEmbedding`.
- `ModelTheory.InfinitaryGaifmanInterop.morleyAtomicFormula`, `ModelTheory.InfinitaryGaifmanInterop.unMorleyizeFinitary`, `ModelTheory.InfinitaryGaifmanInterop.morleyize_quantifierFree_equiv_firstOrder`, `ModelTheory.InfinitaryGaifmanInterop.morleyize_firstOrder_quantifier_elimination`.
- `ModelTheory.InfinitaryGaifmanInterop.witness_fin2_order_morleyAtomic_and_subformula`, `ModelTheory.InfinitaryGaifmanInterop.witness_nat_ltLanguage_shift_not_morleyEmbedding`, `ModelTheory.InfinitaryGaifmanInterop.witness_fin2_morleyTheory_uniqueness_contrast`.

**Literature-linked results**

- *theorem, close match* — Syntactic embeddings of first-order logic into infinitary fragments, subformula closure, Morley atomic formulas, un-Morleyization, and equivalence between elementary embeddings and Morley expansion embeddings. (10 declarations; Keisler 1971; Hodges 1993; Marker 2002)
- *theorem, exact match* — Characterization of generated infinitary fragments via subformula closure, uniqueness of canonical Morley expansions, equivalence of fragment-elementary maps with embeddings of Morleyizations, and quantifier elimination for Morleyized theories. (9 declarations; Keisler 1971; Hodges 1993; Marker 2002)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### Quantifier Rank, Prenex Normal Form, Alternation Hierarchy, and Finite-Relational Hintikka

`PaperLib.ModelTheory.Syntax.QuantifierRankHintikka.PrenexHintikka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Syntax/QuantifierRankHintikka/PrenexHintikka.lean) · 86 public theorems · 19 definitions · 1,288 lines

Formulas

**Main definitions**

- `PaperLib.ModelTheory.HintikkaEFPreservation.quantifierCount`: total number of quantifier occurrences in a bounded formula.
- `PaperLib.ModelTheory.HintikkaEFPreservation.Quantifier`, `PaperLib.ModelTheory.HintikkaEFPreservation.Quantifier.dual`, `PaperLib.ModelTheory.HintikkaEFPreservation.applyQuant`: quantifier tag (`ex` or `all`), De Morgan duality, and single-quantifier application on bounded formulas.
- `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexSentence`: prenex `L`-formulas `Q₀ … Q_{r-1} θ` with quantifier-free matrix `θ`.
- `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.evalPrefix`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.wrapPrefix`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.toFormula`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.appendVec`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.neg`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.castPrefix`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.cons`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.tail`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.liftOne`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.prenexImp`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.ofBoundedFormula`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.padAdd`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.padTo`: semantic evaluation, syntactic elaboration, prefix manipulation, count-preserving prenexification, and dummy-quantifier padding.

**Main results**

- `PaperLib.ModelTheory.HintikkaEFPreservation.quantifierCount_eq_zero_iff_isQF`, `PaperLib.ModelTheory.HintikkaEFPreservation.quantifierRank_le_quantifierCount`, `PaperLib.ModelTheory.HintikkaEFPreservation.IsPrenex.quantifierCount_eq_quantifierRank`, `PaperLib.ModelTheory.HintikkaEFPreservation.quantifierRank_toPrenex_eq_quantifierCount`: exact quantifier-count laws and quantifier rank comparison for `BoundedFormula.toPrenex`.
- `PaperLib.ModelTheory.HintikkaEFPreservation.quantifierRank_prenexNormalForm_preserved`, `PaperLib.ModelTheory.HintikkaEFPreservation.exists_quantifierRank_lt_toPrenex`: semantic equivalence, prenex normality, rank bounds, strict rank preservation on prenex formulas, and a sharpness witness where prenexing strictly increases rank.
- `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.isPrenex_toFormula`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.quantifierCount_toFormula`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.quantifierRank_toFormula`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.realize_toFormula_iff`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.realize_ofBoundedFormula`, `PaperLib.ModelTheory.HintikkaEFPreservation.PrenexFormula.realize_padTo`, `PrenexFormula.exists_prenexSentence_of_quantifierCount_le` (in `PaperLib.ModelTheory.HintikkaEFPreservation`): exact prefix length and rank `r`, semantic evaluation via `evalPrefix`, and count-bounded prenex sentence existence across nonempty structures.
- `PaperLib.ModelTheory.HintikkaEFPreservation.isSigma_one_iff_isExistential`, `PaperLib.ModelTheory.HintikkaEFPreservation.isPi_one_iff_isUniversal`, `PaperLib.ModelTheory.HintikkaEFPreservation.isPi_two_iff_exists_isExistential_alls`, `PaperLib.ModelTheory.HintikkaEFPreservation.isSigma_or_isPi_quantifierRank_of_isPrenex`, `PaperLib.ModelTheory.HintikkaEFPreservation.isSigma_onBoundedFormula`, `PaperLib.ModelTheory.HintikkaEFPreservation.isPi_onBoundedFormula`: characterizations, functoriality, and prenex rank inclusion for `IsSigma` and `IsPi`.
- `PaperLib.ModelTheory.HintikkaEFPreservation.finiteRelational_rankBounded_finitelyManyEquiv`: finiteness of `Quotient (BoundedFormula.semanticSetoid L k m)` and uniform finite rank-`≤ k` representative sets over any finite relational signature.
- `PaperLib.ModelTheory.HintikkaEFPreservation.hintikkaFormula_isolatesRankKType_iff`, `PaperLib.ModelTheory.HintikkaEFPreservation.hintikkaFormula_mutuallyExclusive`, `PaperLib.ModelTheory.HintikkaEFPreservation.exists_finset_hintikkaDisjunction_iff`: rank-`k` type isolation, disjointness, and finite-disjunction decomposition on `L.hintikkaFormula`.

**Literature-linked results**

- *theorem, close match* — Total syntactic quantifier-occurrence count on bounded first-order formulas. (1 declaration; Ebbinghaus & Flum 1995; Hodges 1993)
- *theorem, exact match* — Comparison of quantifier rank and prenex quantifier count, Sigma_n / Pi_n prefix classification, finiteness of bounded-rank equivalence classes in finite relational languages, and normal-form decomposition of rank-k formulas as finite disjunctions of Hintikka formulas. (12 declarations; Ehrenfeucht 1961; Ebbinghaus & Flum 1995; Libkin 2004; Hodges 1993)
- *theorem, close match* — Explicit quantifier-prefix prenex formulas (PrenexFormula), exact quantifier-count-preserving conversion (ofBoundedFormula), universal quantifier padding (padTo), and quantifier-count invariance laws under relabelling and quantifier block closure. (15 declarations; Hodges 1993; Libkin 2004; Enderton 2001)

**Sources**: [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Ehrenfeucht 1961](https://doi.org/10.4064/fm-49-2-129-141), *An application of games to the completeness problem for formalized theories*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Syntactic, Coordinate Interpretation, and Full Morleyization Interoperability

`PaperLib.ModelTheory.Syntax.SyntacticCoordMorleyInterop.SyntacticMorleyBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Syntax/SyntacticCoordMorleyInterop/SyntacticMorleyBridge.lean) · 74 public theorems · 16 definitions · 1,342 lines

This module unifies syntactic interpretations (`FirstOrder.Language.SyntacticInterpretation`, `FirstOrder.Language.SyntacticInterpretationD`), parameterized and coordinate interpretations (`FirstOrder.Language.CoordinateInterpretation`, `FirstOrder.Language.SyntacticInterpretationD.toCoordinateInterpretation`), and full first-order Morleyization (`FirstOrder.Language.fullMorleyize`, `FirstOrder.Language.foMorleyStructure`, `FirstOrder.Language.Equiv.foMorleyEquiv`, `FirstOrder.Language.funGraphBoundedFormula`), together with pullback theories and deductive closure under valid interpretations.

**Main declarations**

- `ModelTheory.InterpMorleyMSInterop.toEmptyBoundFormula`, `ModelTheory.InterpMorleyMSInterop.foMorleyAtomicOfFormula`, `ModelTheory.InterpMorleyMSInterop.foMorleyAtomicAlong`, `ModelTheory.InterpMorleyMSInterop.foMorleyEquivAtom`, `ModelTheory.InterpMorleyMSInterop.foMorleyFunGraphAtom`: quantifier-free atomic definitions in `foMorleyStructure M` for arbitrary bounded formulas, equivalence kernels, and function graphs.
- `ModelTheory.InterpMorleyMSInterop.fullMorleyForwardInterp`, `ModelTheory.InterpMorleyMSInterop.fullMorleyBackwardInterp`, `ModelTheory.InterpMorleyMSInterop.IsSyntacticBiInterpretation`, `ModelTheory.InterpMorleyMSInterop.fullMorleyize_syntacticQF_biInterpretation`: quantifier-free syntactic bi-interpretation between any first-order structure and its full Morleyization.
- `ModelTheory.InterpMorleyMSInterop.syntacticInterpDToFullMorleyQF`, `ModelTheory.InterpMorleyMSInterop.syntacticInterpToFullMorleyQF`, `ModelTheory.InterpMorleyMSInterop.toCoordinateInterpretation_syntacticFullMorleyQF_compat`: quantifier-free lifts of syntactic interpretations commuting with `toCoordinateInterpretation`.
- `ModelTheory.InterpMorleyMSInterop.foMorleyEquiv_preserves_elemEquiv_simp`, `ModelTheory.InterpMorleyMSInterop.elementaryEmbedding_foMorleyStructure_iff`: preservation and reflection of isomorphism, elementarity, and elementary equivalence under `foMorleyEquiv`.
- `ModelTheory.InterpMorleyMSInterop.pullbackTheory`, `ModelTheory.InterpMorleyMSInterop.IsTheoryValidInterp`, `ModelTheory.InterpMorleyMSInterop.exists_quotient_interprets_of_isValidIn`, `ModelTheory.InterpMorleyMSInterop.syntacticInterp_pullbackTheory_deductiveClosed`: pullback theories and deductive closure under valid interpretations, with positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Definitions of Morley atomic formulas, forward and backward interpretations between L and its full Morleyization, syntactic bi-interpretations, quantifier-free compilation of interpretations into the Morleyization, and interpreted pullback theories. (11 declarations; Ahlbrandt & Ziegler 1986; Hodges 1993; Marker 2002; Tent & Ziegler 2012)
- *theorem, close match* — Canonical quantifier-free syntactic bi-interpretation between any structure and its full Morleyization, equivalence of arbitrary syntactic interpretations with quantifier-free interpretations into the Morleyization, preservation of elementary equivalence, and deductive closure of valid pullback theories. (10 declarations; Ahlbrandt & Ziegler 1986; Hodges 1993; Marker 2002; Tent & Ziegler 2012)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Ahlbrandt & Ziegler 1986](https://doi.org/10.1016/0168-0072(86)90037-0), *Quasi finitely axiomatizable totally categorical theories*


