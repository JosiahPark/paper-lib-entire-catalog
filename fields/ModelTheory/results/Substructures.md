# Substructures

Area `PaperLib.ModelTheory.Substructures` of DeepMind's PaperLib: 3 modules, 93 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChangLosSuszkoPreserv/ChangLosSuszko` | 46 | Łoś–Tarski Preservation, Robinson's Test, and Chang–Łoś–Suszko Preservation |
| `TarskiVaughtChain/ChangLosSuszko` | 23 | Universal-Existential Formulas and the Chang–Łoś–Suszko Theorem |
| `TarskiVaughtChain/ElementaryChain` | 24 | Tarski–Vaught Criteria, Directed Elementary Chains, and Robinson–Tarski Amalgamation |

### Łoś–Tarski Preservation, Robinson's Test, and Chang–Łoś–Suszko Preservation

`PaperLib.ModelTheory.Substructures.ChangLosSuszkoPreserv.ChangLosSuszko` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Substructures/ChangLosSuszkoPreserv/ChangLosSuszko.lean) · 46 public theorems · 12 definitions · 1,135 lines

This module develops classical first-order preservation and model-completeness theorems inside `PaperLib.ModelTheory.Substructures` directly on canonical `Mathlib` and `PaperLib` carriers (`Embedding.IsExistentiallyClosed`, `Theory.IsModelComplete`, `BoundedFormula.IsPi`, and `Language.DirectLimit`), formalized under standard Lean axioms.

**Main definitions**

- `PaperLib.ModelTheory.Substructures.IsUniversalAxiomatizable`, `PaperLib.ModelTheory.Substructures.IsSubstructureClosedTheory`: universal axiomatizability and substructure closure for first-order theories.
- `PaperLib.ModelTheory.Substructures.HasElementarySandwich`: elementary-sandwich extension property for embeddings between nonempty models of a theory.
- `PaperLib.ModelTheory.Substructures.forallExistsConsequences`, `PaperLib.ModelTheory.Substructures.IsForallExistsAxiomatizable`, `PaperLib.ModelTheory.Substructures.IsChainUnionClosedTheory`, `PaperLib.ModelTheory.Substructures.IsSubstructureChainClosedTheory`: $\Pi_2$ (`∀∃`) consequences, `∀∃`-axiomatizability, chain-union closure, and substructure-chain closure.
- `PaperLib.ModelTheory.Substructures.intertwinedChainEquiv`: isomorphism between direct limits of two intertwined `ℕ`-chains of `L`-embeddings.

**Main results**

- `PaperLib.ModelTheory.Substructures.losTarski_substructureClosed_iff_universal`, `PaperLib.ModelTheory.Substructures.losTarski_sentence_substructureClosed_iff_universal`, `PaperLib.ModelTheory.Substructures.models_of_substructureClosed_any_universe`, `PaperLib.ModelTheory.Substructures.models_of_universalAxiomatizable_any_universe`: Łoś–Tarski substructure preservation theorem and arbitrary-universe transfer.
- `PaperLib.ModelTheory.Substructures.embedding_isExistentiallyClosed_realize_formula`, `PaperLib.ModelTheory.Substructures.embedding_isExistentiallyClosed_exists_elementarySandwich`, `PaperLib.ModelTheory.Substructures.embedding_isExistentiallyClosed_of_elementarySandwich`, `PaperLib.ModelTheory.Substructures.robinsonTest_modelCompleteness_tfae`, `PaperLib.ModelTheory.Substructures.Theory.IsModelComplete.elementarySandwich_any_universe`, `PaperLib.ModelTheory.Substructures.HasElementarySandwich.elementarySandwich_any_universe`: Robinson's five-way model-completeness test and elementary-sandwich lifting across universes.
- `PaperLib.ModelTheory.Substructures.isPi_two_exists_inf`, `PaperLib.ModelTheory.Substructures.isPi_two_exists_sup`, `PaperLib.ModelTheory.Substructures.exists_isPi_two_iff_finset`, `PaperLib.ModelTheory.Substructures.directLimit_realize_of_isPi_two`: $\Pi_2$ closure under finite Boolean combinations and upward preservation along directed colimits.
- `PaperLib.ModelTheory.Substructures.exists_model_reflecting_existential`, `PaperLib.ModelTheory.Substructures.changLosSuszko_tfae`, `PaperLib.ModelTheory.Substructures.changLosSuszko_chainUnionClosed_iff_forallExists`, `PaperLib.ModelTheory.Substructures.changLosSuszko_sentence_iff_forallExists`, `PaperLib.ModelTheory.Substructures.models_of_chainUnionClosed_any_universe`, `PaperLib.ModelTheory.Substructures.models_of_substructureChainClosed_any_universe`, `PaperLib.ModelTheory.Substructures.models_of_forallExistsAxiomatizable_any_universe`: the Chang–Łoś–Suszko chain preservation theorem for theories and sentences across arbitrary universes.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Universal-Existential Formulas and the Chang–Łoś–Suszko Theorem

`PaperLib.ModelTheory.Substructures.TarskiVaughtChain.ChangLosSuszko` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Substructures/TarskiVaughtChain/ChangLosSuszko.lean) · 23 public theorems · 10 definitions · 1,261 lines

This module develops the Chang–Łoś–Suszko characterization of inductive (`∀∃`) theories over an arbitrary single-sorted first-order language `L : FirstOrder.Language.{u, v}`, formalized under standard Lean axioms:

1. **Chang–Łoś–Suszko Theorem**: Single-sorted strictly prenex `∀∃` (`IsUniversalExistential`) formulas and inductive theories (`IsInductive`), direct-limit preservation across arbitrary universes, and the three-way Chang–Łoś–Suszko equivalence (`∀∃`-axiomatizability ↔ closure under directed colimits of embeddings ↔ closure under `ℕ`-chains of embeddings).
2. **Non-Vacuity and Sharpness Witnesses**: Strictly `∀∃` (non-universal) inductive theories and failure of `∃∀` sentences under `ℕ`-chain unions.

**Public declarations** (extracted from source; the module docstring lists none)

`IsUniversalExistential`, `IsUniversalExistential.of_isQF`, `IsUniversalExistential.of_isUniversal`, `isUniversalExistential_bot`, `isUniversalExistential_top`, `IsUniversalExistential.castLE`, `IsUniversalExistential.liftAt`, `IsUniversalExistential.exists_inf`, `IsUniversalExistential.exists_sup`, `IsUniversalExistential.realize_directLimit`, `IsInductive`, `isInductive_def`, `isInductive_iff`, `IsDirectedColimitClosed`, `isDirectedColimitClosed_def`, `isDirectedColimitClosed_iff`, `IsNatChainClosed`, `isNatChainClosed_def`, `isNatChainClosed_iff`, `IsInductive.models_directLimit`, `IsInductive.isDirectedColimitClosed`, `IsDirectedColimitClosed.isNatChainClosed`, `IsNatChainClosed.isInductive`, `changLosSuszko_universalAxiomatizable_iff`, `changLosSuszko_inductive_tfae`, `nontrivialSentence`, `exists_inductive_theory_witness`, `exists_ea_sentence_not_preserved_under_natChain`

**Literature-linked results**

- *theorem, exact match* — Definitions of universal-existential (Pi_2) bounded formulas, Pi_2-axiomatizable (inductive) theories, and model-class closure under directed colimits and omega-chains of embeddings. (4 declarations; Łoś & Suszko 1957; Chang 1959; Chang & Keisler 1966; Hodges 1993)
- *theorem, exact match* — Chang-Los-Suszko theorem: a first-order theory is equivalent to an inductive (forall-exists / Pi_2) theory iff its models are closed under directed colimits iff its models are closed under unions of countable chains. (8 declarations; Łoś & Suszko 1957; Chang 1959; Chang & Keisler 1966; Hodges 1993)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Łoś & Suszko 1957](https://doi.org/10.4064/fm-44-1-52-60), *On the extending of models (IV)*; [Chang 1959](https://doi.org/10.1090/s0002-9939-1959-0103812-3), *On Unions of Chains of Models*


### Tarski–Vaught Criteria, Directed Elementary Chains, and Robinson–Tarski Amalgamation

`PaperLib.ModelTheory.Substructures.TarskiVaughtChain.ElementaryChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Substructures/TarskiVaughtChain/ElementaryChain.lean) · 24 public theorems · 11 definitions · 751 lines

This module develops foundational results on elementary substructures, directed elementary chains, and Robinson–Tarski elementary amalgamation over an arbitrary single-sorted first-order language `L : FirstOrder.Language.{u, v}`, formalized under standard Lean axioms.

**Main definitions**

- `PaperLib.ModelTheory.Substructures.SatisfiesTarskiVaught`: the Tarski–Vaught witness condition for a substructure `S : L.Substructure M`.
- `PaperLib.ModelTheory.Substructures.tarskiVaughtSubstructure`: bundles a substructure satisfying `SatisfiesTarskiVaught` as an `L.ElementarySubstructure M`.
- `PaperLib.ModelTheory.Substructures.directedElementaryChainLift`: universal elementary colimit factorization out of `FirstOrder.Language.DirectLimit.ofElementary`.
- `PaperLib.ModelTheory.Substructures.elementarySubstructureSup`, `PaperLib.ModelTheory.Substructures.elementarySubstructureSupInclusion`: directed union (`iSup`) of a nonempty directed family of elementary substructures and its elementary stage inclusions.

**Main results**

- `PaperLib.ModelTheory.Substructures.tarskiVaught_elementarySubstructure_iff`, `PaperLib.ModelTheory.Substructures.tarskiVaught_elementarySubstructure_formula_iff`, `PaperLib.ModelTheory.Substructures.tarskiVaught_elementaryEmbedding_iff`, `PaperLib.ModelTheory.Substructures.tarskiVaught_elementaryEmbedding_formula_iff`, `PaperLib.ModelTheory.Substructures.tarskiVaught_elementaryEmbedding_exists_iff`: bounded-formula and formula forms of the Tarski–Vaught criterion for substructures and embeddings.
- `PaperLib.ModelTheory.Substructures.directedElementaryChainLift_of`, `PaperLib.ModelTheory.Substructures.directedElementaryChainLift_comp_of`, `PaperLib.ModelTheory.Substructures.directedElementaryChainLift_unique`: evaluation, commutativity, and uniqueness for `directedElementaryChainLift`.
- `PaperLib.ModelTheory.Substructures.isElementary_iSup_of_directed`, `PaperLib.ModelTheory.Substructures.le_elementarySubstructureSup`, `PaperLib.ModelTheory.Substructures.elementarySubstructureSup_le`: elementarity and lattice bounds for directed unions of elementary substructures.
- `PaperLib.ModelTheory.Substructures.elementaryAmalgamation`, `PaperLib.ModelTheory.Substructures.elementaryAmalgamation_substructure`, `PaperLib.ModelTheory.Substructures.elementaryAmalgamation_elementarySubstructures`: Robinson–Tarski elementary amalgamation in embedding, substructure, and isomorphic-substructure forms.
- `PaperLib.ModelTheory.Substructures.exists_substructure_not_elementary_of_failed_tarskiVaught`: sharpness counterexample showing a nontrivial substructure failing `SatisfiesTarskiVaught` is not elementary.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


