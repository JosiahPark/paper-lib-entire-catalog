# Finite Extension

Area `PaperLib.ModelTheory.FiniteExtension` of DeepMind's PaperLib: 2 modules, 92 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 73 | Group Extensions, Free Extensions, Relational Weight, and Weak Substructures |
| `LocalLifting` | 19 | Finite Local Lifting, General Relational-Weight Bounds, and Quotient Extensions |

### Group Extensions, Free Extensions, Relational Weight, and Weak Substructures

`PaperLib.ModelTheory.FiniteExtension.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteExtension/Defs.lean) · 73 public theorems · 24 definitions · 1,449 lines

This module develops the foundational model-theoretic constructions for finite extensions of relational structures along families of partial automorphisms:

1. **Sequential composition of partial equivalences and word actions**: `FirstOrder.Language.PartialEquiv.refl`, `FirstOrder.Language.PartialEquiv.trans`, `FirstOrder.Language.partialLetter`, and `FirstOrder.Language.wordAct` sequentially compose partial `L`-equivalences along words in `List (ι × Bool)`, respecting concatenation and formal word inversion (`FreeGroup.invRev`).
2. **Group extensions, free extensions, and finite-quotient projections**: for a relational language `L`, an `L`-structure `A`, a family `P : ι → (A ≃ₚ[L] A)` of partial automorphisms, and a group homomorphism `ψ : FreeGroup ι →* G`, `groupExtensionSetoid A P ψ` generates the identifications `(x, ψ (of i) * g) ~ (P i x, g)`, defining the quotient structure `GroupExtension A P ψ` with seed homomorphism `groupExtension.seedHom`, right-translation automorphisms `groupExtension.rightMul` extending each `P i`, functorial maps `groupExtension.map`, the free extension `FreeExtension A P`, quotient extensions `QuotientExtension A P N`, and the canonical quotient homomorphism `quotientProj A P N`.
3. **Word-action characterization of the free extension (under standard Lean axioms)**: `groupExtensionSetoid_id_iff` characterizes the free-extension equivalence relation along reduced words `(g * h⁻¹).toWord` via `wordAct`, yielding copy-wise injectivity (`freeExtension_mk_inj_on_copy`), seed injectivity (`freeExtension_seedHom_injective`), copy-wise relation reflection (`relMap_freeExtension_copy_iff`), and the full induced seed embedding `freeExtension.seedEmb : A ↪[L] FreeExtension A P`.
4. **Relational weight and weak substructures**: `relWeight L U` counts isolated elements plus satisfied relation tuples of a finite relational structure `U`, with upper bound `relWeight_le_two_mul_sq_add_four` for at most two binary relations; `WeakSubstructure L B` bundles a subset equipped with a weaker `L`-structure, its canonical inclusion homomorphism `WeakSubstructure.subtypeHom`, and the full induced substructure `WeakSubstructure.ofSubset` with embedding `WeakSubstructure.ofSubsetEmbedding`.

**Main declarations**

- `FirstOrder.Language.PartialEquiv.refl`, `FirstOrder.Language.PartialEquiv.trans`
- `FirstOrder.Language.partialLetter`, `FirstOrder.Language.wordAct`
- `FirstOrder.Language.GroupExtensionStep`, `FirstOrder.Language.groupExtensionSetoid`, `FirstOrder.Language.GroupExtension`, `FirstOrder.Language.groupExtension.mk`, `FirstOrder.Language.groupExtension.seedHom`, `FirstOrder.Language.groupExtension.rightMul`, `FirstOrder.Language.rightMul_seedHom_of_mem_dom`, `FirstOrder.Language.rightMul_inv_seedHom_of_mem_cod`, `FirstOrder.Language.groupExtension.map`
- `FirstOrder.Language.FreeExtension`, `FirstOrder.Language.QuotientExtension`, `FirstOrder.Language.quotientProj`, `FirstOrder.Language.quotientSeedHom`
- `FirstOrder.Language.groupExtensionSetoid_id_iff`, `FirstOrder.Language.freeExtension_mk_inj_on_copy`, `FirstOrder.Language.freeExtension_seedHom_injective`, `FirstOrder.Language.relMap_freeExtension_copy_iff`, `FirstOrder.Language.freeExtension.seedEmb`
- `FirstOrder.Language.IsIsolated`, `FirstOrder.Language.relWeight`, `FirstOrder.Language.relWeight_def`, `FirstOrder.Language.relWeight_le_two_mul_sq`, `FirstOrder.Language.relWeight_le_two_mul_sq_add_four`
- `FirstOrder.Language.WeakSubstructure`, `FirstOrder.Language.WeakSubstructure.subtypeHom`, `FirstOrder.Language.WeakSubstructure.ofSubset`, `FirstOrder.Language.WeakSubstructure.ofSubsetEmbedding`, `FirstOrder.Language.WeakSubstructure.embeddingOfOfSubsetSection`

**Literature-linked results**

- *theorem, close match* — Extension of partial automorphisms by right group translations, reduced-word characterization of the free relational extension, injectivity and relation reflection on seed copies, and quadratic relational-weight bounds. (6 declarations; Herwig & Lascar 1999; Auinger, Bitterlich & Otto 2025; Ribes & Zalesskii 1993)

**Sources**: [Herwig & Lascar 1999](https://doi.org/10.1090/s0002-9947-99-02374-0), *Extending partial automorphisms and the profinite topology on free groups*; [Auinger, Bitterlich & Otto 2025](https://doi.org/10.48550/arxiv.2507.11685), *Finite approximation of free groups II: the Theorems of Ash, Herwig-Lascar and Ribes-Zalesskii -- revisited and strengthened*; [Herwig 1995](https://doi.org/10.1007/bf01299742), *Extending partial isomorphisms on finite structures*; [Ribes & Zalesskii 1993](https://doi.org/10.1112/blms/25.1.37), *On The Profinite Topology on a Free Group*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Finite Local Lifting, General Relational-Weight Bounds, and Quotient Extensions

`PaperLib.ModelTheory.FiniteExtension.LocalLifting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/FiniteExtension/LocalLifting.lean) · 19 public theorems · 1 definitions · 668 lines

This module develops foundational results for free and finite-quotient group extensions of relational structures along partial automorphisms (`PaperLib.ModelTheory.FiniteExtension.Defs`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Simple-graph extensions and local lifting criteria**:
- `PaperLib.ModelTheory.FiniteExtension.freeExtension_models_simpleGraph`: for any simple graph `G` on `V` and any family `P` of partial automorphisms, `FreeExtension V P` unconditionally models `Theory.simpleGraph` (is irreflexive and symmetric).
- `PaperLib.ModelTheory.FiniteExtension.quotientExtension_graph_symm`: every quotient extension `QuotientExtension V P N` of a simple graph is unconditionally symmetric.
- `PaperLib.ModelTheory.FiniteExtension.quotientExtension_models_simpleGraph_of_singleton_lift`: if every singleton subset `{x}` of `QuotientExtension V P N` lifts via a homomorphism into `FreeExtension V P`, then `QuotientExtension V P N` models `Theory.simpleGraph`.
2. **Empty-index quotient isomorphism and unconditional local lifting**:
- `PaperLib.ModelTheory.FiniteExtension.quotientProjIsEmptyEquiv`: when the generator index type `ι` is empty, `quotientProj A P ⊥` is an `L`-isomorphism `FreeExtension A P ≃[L] QuotientExtension A P ⊥`.
- `PaperLib.ModelTheory.FiniteExtension.finiteExtension_local_lifting_isEmpty_index`: for empty `ι`, `N = ⊥` embeds `A` inducedly via `quotientSeedHom A P ⊥` and lifts every weak substructure `U` of `QuotientExtension A P ⊥` to `FreeExtension A P` without weight or finiteness hypotheses.
- `PaperLib.ModelTheory.FiniteExtension.quotientExtension_models_simpleGraph_isEmpty_index`: for empty `ι`, `QuotientExtension V P ⊥` models `Theory.simpleGraph`.
3. **General relational-weight upper bounds for arbitrary finite signatures**:
- `PaperLib.ModelTheory.FiniteExtension.exists_relArity_bound`: every finite relational signature admits a uniform arity bound `d`.
- `PaperLib.ModelTheory.FiniteExtension.relWeight_le_isolated_add_sum_pow`, `PaperLib.ModelTheory.FiniteExtension.relWeight_le_card_add_sum_pow`, `PaperLib.ModelTheory.FiniteExtension.relWeight_le_card_add_card_mul_pow`: upper bounds on `relWeight L U` in terms of `Nat.card U` and the relation symbols of `L` for arbitrary finite relational signatures (and polynomial bounds `|U| + |Rel(L)| * |U|^d` when `L.Relations 0` is empty).
- `PaperLib.ModelTheory.FiniteExtension.relWeight_ofSubset_le_of_card_le`, `PaperLib.ModelTheory.FiniteExtension.relWeight_ofSubset_le_card_mul_pow_of_card_le`, `PaperLib.ModelTheory.FiniteExtension.relWeight_ofSubset_graph_le`: induced-substructure weight bounds in terms of `Nat.card S ≤ h`.
4. **Induced lifting from weak-substructure sections**:
- `PaperLib.ModelTheory.FiniteExtension.inducedEmbedding_of_weakSubstructure_lift`: any section homomorphism `WeakSubstructure.ofSubset L S →[L] FreeExtension A P` over `quotientProj A P N` upgrades to an induced `L`-embedding.
- `PaperLib.ModelTheory.FiniteExtension.inducedEmbedding_of_relWeight_lift`: if every weak substructure of `QuotientExtension A P N` of weight at most `n` lifts over `quotientProj`, then every finite subset `S` whose signature weight bound `|S| + ∑_R |S|^{ar(R)}` is at most `n` lifts to an induced `L`-embedding.
5. **Sharpness counterexamples**:
- `PaperLib.ModelTheory.FiniteExtension.not_quotientSeedHom_injective_top_finThree`: sharpness witness on `SimpleGraph.pathGraph 3` (`Fin 3`) showing `N = ⊤` can fail seed injectivity.
- `PaperLib.ModelTheory.FiniteExtension.not_embedding_of_weakSubstructure_lift`: sharpness witness on `⊤ : SimpleGraph (Fin 2)` distinguishing weak-substructure homomorphism lifting from induced `L`-embedding lifting.

**Public declarations** (extracted from source; the module docstring lists none)

`freeExtension_models_simpleGraph`, `quotientExtension_graph_symm`, `quotientExtension_models_simpleGraph_of_singleton_lift`, `quotientProjIsEmptyEquiv`, `quotientProjIsEmptyEquiv_apply`, `quotientProjIsEmptyEquiv_symm_quotientProj`, `quotientProj_quotientProjIsEmptyEquiv_symm`, `finiteExtension_local_lifting_isEmpty_index`, `quotientExtension_models_simpleGraph_isEmpty_index`, `exists_relArity_bound`, `relWeight_le_isolated_add_sum_pow`, `relWeight_le_card_add_sum_pow`, `relWeight_le_card_add_card_mul_pow`, `relWeight_ofSubset_le_of_card_le`, `relWeight_ofSubset_le_card_mul_pow_of_card_le`, `relWeight_ofSubset_graph_le`, `inducedEmbedding_of_weakSubstructure_lift`, `inducedEmbedding_of_relWeight_lift`, `not_quotientSeedHom_injective_top_finThree`, `not_embedding_of_weakSubstructure_lift`

**Literature-linked results**

- *theorem, close match* — Simple-graph free and quotient extension criteria, empty-index quotient isomorphism and local lifting, and induced-embedding upgrades from weak-substructure sections. (8 declarations; Hrushovski 1992; Herwig 1995; Herwig & Lascar 1999)
- *theorem, close match* — General arity and relational-weight upper bounds for arbitrary finite relational signatures and induced substructures. (7 declarations; Ebbinghaus & Flum 1995; Hodges 1993)
- *theorem, close match* — Sharpness counterexamples showing failure of seed injectivity on the trivial quotient and separating weak-substructure homomorphism lifting from embedding lifting. (2 declarations; Herwig & Lascar 1999)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Hrushovski 1992](https://doi.org/10.1007/bf01305233), *Extending partial isomorphisms of graphs*; [Herwig 1995](https://doi.org/10.1007/bf01299742), *Extending partial isomorphisms on finite structures*; [Herwig & Lascar 1999](https://doi.org/10.1090/s0002-9947-99-02374-0), *Extending partial automorphisms and the profinite topology on free groups*


