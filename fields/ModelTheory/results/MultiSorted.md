# Multi Sorted

Area `PaperLib.ModelTheory.MultiSorted` of DeepMind's PaperLib: 43 modules, 1,586 public theorems, 597 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Amalgamation` | 1 | Multi-Sorted Elementary Chain Colimits and Back-and-Forth Amalgamation |
| `Basic` | 94 | Multi-Sorted Sublanguage Reducts, Empty-Sort Quantifiers, and Formula Fragments |
| `ChangLosSuszko` | 15 | Inductive Multi-Sorted Theories and the Chang-Łoś-Suszko Theorem |
| `Closure` | 43 | Multi-Sorted Definable and Algebraic Closure Operators |
| `Coding` | 26 | Effective Multi-Sorted First-Order Gödel Coding |
| `Compactness` | 13 | Multi-Sorted Ultraproducts, Compactness, and Constant-Variable Flatness Invariance |
| `CompleteType` | 51 | Multi-Sorted Definable Sets and Stone Spaces of Complete Types |
| `CraigInterpolation` | 3 | Indexed Multi-Sorted Craig Interpolation and Complete-Type Consistency |
| `Defs` | 81 | Multi-Sorted First-Order Languages, Structures, Morphisms, and Amalgamation |
| `Diagram` | 30 | Multi-Sorted Flat, Quantifier-Free, and Elementary Diagrams |
| `DisjointAmalgamation` | 2 | Neumann Avoidance and Multi-Sorted Disjoint Elementary Amalgamation |
| `ElementaryAmalgamation` | 20 | Multi-Sorted Downward Löwenheim-Skolem and Elementary Amalgamation |
| `ElementaryMap` | 63 | Multi-Sorted Elementary Equivalence, Elementary Embeddings, and the Tarski-Vaught Test |
| `ExistentiallyClosed` | 18 | Existentially Closed Multi-Sorted Structures and Uniqueness of Model Companions |
| `FlatFormula` | 68 | Multi-Sorted Sort-Supported (`S₀`-Flat) Terms, Formulas, and Sort Restriction |
| `FlatSeparation` | 19 | Multi-Sorted Stone-Space Compactness and Flat Separation |
| `FlatStep` | 10 | Multi-Sorted Flat Elementary Equivalence and Diagram Extension Steps |
| `FragmentBridge` | 25 | Multi-Sorted Bridges, Interpretations, Eliminations, and Arches |
| `HilbertProof` | 72 | Multi-Sorted Hilbert-Style Proof Calculus, Derived Rules, and Soundness |
| `InductiveTheory` | 43 | Multi-Sorted Directed Systems, Colimits, and Fragment Preservation |
| `LeastFixedPoint` | 82 | Multi-Sorted First-Order Logic with Least Fixed Points |
| `ModelCompanion` | 7 | Model Companions of Inductive Multi-Sorted Theories |
| `ModelCompleteness` | 39 | Multi-Sorted Model Completeness and Robinson's Test |
| `Morleyization` | 48 | Multi-Sorted Morleyization |
| `PositiveLogic/Closedness` | 44 | Positively Closed Continuations, Primitive Positive Denials, and Irreducibility |
| `PositiveLogic/HomDirectLimit` | 41 | Multi-Sorted Directed Colimits of Homomorphisms and Positive Preservation |
| `PositiveLogic/Saturation` | 21 | Multi-Sorted $\kappa$-Saturation and Saturated Elementary Extensions |
| `PositiveLogic/Syntax` | 87 | Multi-Sorted Positive Logic Syntax, Diagrams, Positive Embeddings, and Positive Closedness |
| `Prenex` | 71 | Multi-Sorted Prenex Fragments and Normal-Form Reductions |
| `PrenexCoding` | 20 | Primitive Recursive Prenex Fragments, Effective Morphisms, and Undecidability Transfer |
| `Preservation` | 24 | Generated Substructures and Preservation of Formulas along Multi-Sorted Morphisms |
| `QuantifierElimination` | 16 | Multi-Sorted Substructure Completeness and Quantifier Elimination |
| `RelationalLanguage` | 44 | Multi-Sorted Relationalized Languages and Function-Graph Structures |
| `Relationalization` | 25 | Multi-Sorted Formula and Theory Relationalization |
| `RobinsonConsistency` | 8 | Multi-Sorted Robinson Joint Consistency and Binary Craig Interpolation |
| `SandwichStep` | 14 | De Morgan Fragment Duality and Elementary Sandwich Steps |
| `SingleSortedEquiv/Basic` | 25 | Single-Sorted Equivalence: Languages, Structures, Morphisms, and Syntax |
| `SingleSortedEquiv/Substructure` | 41 | Single-Sorted Equivalence: Language Maps, Substructures, and Syntactic Fragments |
| `SingleSortedEquiv/Types` | 38 | Single-Sorted Equivalence: Constant Expansions and Stone Spaces of Complete Types |
| `StratifiedTheory` | 29 | Sequence-Stratified Multi-Sorted Theories, Turing Reductions, and Limit Arches |
| `SyntacticFragment` | 83 | Multi-Sorted Syntactic Sentence Fragments, Contexts, and Translations |
| `Syntax` | 59 | Multi-Sorted First-Order Syntax, Tarski Semantics, and Complete Theories |
| `WithConstants` | 23 | Multi-Sorted Constant Expansions and Variable-Constant Bijections |

### Multi-Sorted Elementary Chain Colimits and Back-and-Forth Amalgamation

`PaperLib.ModelTheory.MultiSorted.Amalgamation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Amalgamation.lean) · 1 public theorems · 12 definitions · 616 lines

This module constructs directed colimits of `ℕ`-chains of multi-sorted elementary embeddings (preserving full first-order satisfaction across all sorts, including empty sort carriers) and iterates the diagram-compactness step from `PaperLib.ModelTheory.MultiSorted.FlatStep` to prove the multi-sorted back-and-forth amalgamation lemma over sublanguage intersections (`Sublanguage.exists_amalgamated_extensions_on_sortSupport`).

**Main declarations**

- `FirstOrder.MSLanguage.Sublanguage.exists_amalgamated_extensions_on_sortSupport`: for models `M₁` of `L₁` and `M₂` of `L₂` that are `S₀`-flat elementarily equivalent on `L₁ ⊓ L₂`, constructs elementarily equivalent extensions `N₁` and `N₂` together with sort-wise bijections `N₁ s ≃ N₂ s` on `s ∈ S₀` preserving and reflecting all `(L₁ ⊓ L₂)`-symbols supported in `S₀`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Manzano 1996, *Extensions of first order logic*; [Feferman 1974](https://doi.org/10.1090/pspum/025/0406772), *Applications of many-sorted interpolation theorems*


### Multi-Sorted Sublanguage Reducts, Empty-Sort Quantifiers, and Formula Fragments

`PaperLib.ModelTheory.MultiSorted.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Basic.lean) · 94 public theorems · 23 definitions · 920 lines

This module develops the lattice and theory-reduct API for `FirstOrder.MSLanguage.Sublanguage`, quantifier rules over empty sort carriers, and the syntactic hierarchy of atomic, quantifier-free, existential, universal, universal-existential, positive existential, positive, and flat multi-sorted bounded formulas together with nontrivial positive and negative witnesses.

**Main declarations**

- `FirstOrder.MSLanguage.Sublanguage.toLHom`, `FirstOrder.MSLanguage.Sublanguage.topEquiv`, `FirstOrder.MSLanguage.LHom.reductTheory`, `FirstOrder.MSLanguage.Sublanguage.reductTheory`: ambient inclusions, top equivalence, and restriction of theories along language morphisms.
- `FirstOrder.MSLanguage.MSBoundedFormula.realize_all_of_isEmpty`, `FirstOrder.MSLanguage.MSBoundedFormula.not_realize_ex_of_isEmpty`, `FirstOrder.MSLanguage.MSBoundedFormula.listInf`, `FirstOrder.MSLanguage.MSBoundedFormula.listSup`: empty-sort quantifier laws and finite list conjunctions and disjunctions.
- `FirstOrder.MSLanguage.MSBoundedFormula.IsAtomic`, `FirstOrder.MSLanguage.MSBoundedFormula.IsQF`, `FirstOrder.MSLanguage.MSBoundedFormula.IsExistential`, `FirstOrder.MSLanguage.MSBoundedFormula.IsUniversal`, `FirstOrder.MSLanguage.MSBoundedFormula.IsUniversalExistential`, `FirstOrder.MSLanguage.MSBoundedFormula.IsPositiveExistential`, `FirstOrder.MSLanguage.MSBoundedFormula.IsPositive`, `FirstOrder.MSLanguage.MSBoundedFormula.IsAtomicFlat`, `FirstOrder.MSLanguage.MSBoundedFormula.IsFlatLiteral`, `FirstOrder.MSLanguage.MSBoundedFormula.IsFlat`: syntactic formula-fragment hierarchy.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; Manzano 1996, *Extensions of first order logic*


### Inductive Multi-Sorted Theories and the Chang-Łoś-Suszko Theorem

`PaperLib.ModelTheory.MultiSorted.ChangLosSuszko` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/ChangLosSuszko.lean) · 15 public theorems · 6 definitions · 471 lines

This module defines inductive ($\forall\exists$-axiomatizable) multi-sorted theories (`MSTheory.IsInductive`), chain-closed theories (`MSTheory.IsChainClosed`), and directed-colimit-closed theories (`MSTheory.IsDirectedColimitClosed`) over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally), and proves the full 3-way multi-sorted Chang-Łoś-Suszko theorem (`MSTheory.isInductive_tfae`) together with concrete separating examples.

**Main declarations**

- `FirstOrder.MSLanguage.MSTheory.IsInductive`, `FirstOrder.MSLanguage.MSTheory.IsChainClosed`, `FirstOrder.MSLanguage.MSTheory.IsDirectedColimitClosed`: inductive, chain-closed, and directed-colimit-closed multi-sorted theories.
- `FirstOrder.MSLanguage.MSTheory.IsInductive.models_msDirectLimit`, `FirstOrder.MSLanguage.MSTheory.IsInductive.isDirectedColimitClosed`, `FirstOrder.MSLanguage.MSTheory.IsDirectedColimitClosed.isChainClosed`, `FirstOrder.MSLanguage.MSTheory.IsChainClosed.isInductive`: closure and axiomatizability bridges.
- `FirstOrder.MSLanguage.MSTheory.isInductive_iff_isDirectedColimitClosed`, `FirstOrder.MSLanguage.MSTheory.isInductive_iff_isChainClosed`, `FirstOrder.MSLanguage.MSTheory.isChainClosed_iff_isDirectedColimitClosed`, `FirstOrder.MSLanguage.MSTheory.isInductive_tfae`: the multi-sorted Chang-Łoś-Suszko equivalence.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang 1959](https://doi.org/10.1090/s0002-9939-1959-0103812-3), *On Unions of Chains of Models*; [Łoś & Suszko 1955](https://zbmath.org/?q=an:0066.25504), *On the infinite sums of models*


### Multi-Sorted Definable and Algebraic Closure Operators

`PaperLib.ModelTheory.MultiSorted.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Closure.lean) · 43 public theorems · 14 definitions · 803 lines

This module constructs the model-theoretic definable closure `FirstOrder.MSLanguage.dcl` and algebraic closure `FirstOrder.MSLanguage.acl` on a multi-sorted structure `M` as `ClosureOperator (∀ s, Set (M s))` instances, together with bundled substructures, finite character, language monotonicity, and invariance along elementary embeddings and elementary substructures.

**Main declarations**

- `FirstOrder.MSLanguage.dcl`, `FirstOrder.MSLanguage.acl`: model-theoretic definable and algebraic closure operators on `∀ s, Set (M s)`.
- `FirstOrder.MSLanguage.dclSubstructure`, `FirstOrder.MSLanguage.aclSubstructure`: `dcl` and `acl` bundled as `L`-substructures of `M`.
- `FirstOrder.MSLanguage.mem_dcl_iff_exists_finite`, `FirstOrder.MSLanguage.mem_acl_iff_exists_finite`, `FirstOrder.MSLanguage.LHom.dcl_le`, `FirstOrder.MSLanguage.LHom.acl_le`, `FirstOrder.MSLanguage.ElementaryEmbedding.image_dcl`, `FirstOrder.MSLanguage.ElementaryEmbedding.image_acl`, `FirstOrder.MSLanguage.ElementarySubstructure.dcl_eq`, `FirstOrder.MSLanguage.ElementarySubstructure.acl_eq`: finite character, language monotonicity, and elementary invariance of `dcl` and `acl`.

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Effective Multi-Sorted First-Order Gödel Coding

`PaperLib.ModelTheory.MultiSorted.Coding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Coding.lean) · 26 public theorems · 11 definitions · 698 lines

Equips effective multi-sorted first-order languages (`EffectiveMSLanguage`) over a `Primcodable` sort type with canonical primitive recursive Gödel encodings (`Primcodable`) of closed (free-variable-free) multi-sorted terms, bounded formulas, and sentences (`L.MSSentence`).

**Main declarations**

- `FirstOrder.MSLanguage.primrec_of_eq_none_of_ge`: primitive recursiveness of finitely supported option-valued functions on `ℕ`.
- `FirstOrder.MSLanguage.EffectiveMSLanguage`, `EffectiveMSLanguage.ofBounded`, `instEffectiveMSLanguageEmpty`: effective multi-sorted language interface, finite-bound constructor, and instance for the empty language.
- `FirstOrder.MSLanguage.finOptionSequence`, `FirstOrder.MSLanguage.BVar.toNat`: dependent `Fin`-tuple option sequencing and de Bruijn index extraction.
- `FirstOrder.MSLanguage.MSTerm.encodeClosed`, `MSTerm.decodeClosed`, `MSTerm.decodeClosed_encodeClosed`: Gödel encoding and decoding of closed terms.
- `FirstOrder.MSLanguage.MSBoundedFormula.encodeClosed`, `MSBoundedFormula.decodeClosed`, `MSBoundedFormula.decodeClosed_encodeClosed`, `MSBoundedFormula.instPrimcodableClosed`: Gödel encoding, decoding, and `Primcodable` instance on closed bounded formulas and sentences.

**Sources**: [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Multi-Sorted Ultraproducts, Compactness, and Constant-Variable Flatness Invariance

`PaperLib.ModelTheory.MultiSorted.Compactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Compactness.lean) · 13 public theorems · 5 definitions · 593 lines

This module establishes preservation and reflection of sort support and `S₀`-flatness under constant-variable bijections `constantsToVars` / `varsToConstants`, constructs sort-wise multi-sorted ultraproducts (allowing empty sort carriers and empty structures), proves Łoś's theorem for bounded formulas and sentences, and deduces the multi-sorted compactness theorem for theory satisfiability and bounded-formula semantic consequence.

**Main declarations**

- `FirstOrder.MSLanguage.MSTerm.hasSortSupport_constantsToVars_iff`, `FirstOrder.MSLanguage.MSTerm.hasSortSupport_varsToConstants_iff`, `FirstOrder.MSLanguage.MSTerm.hasSortSupport_constantsVarsEquiv_iff`, `FirstOrder.MSLanguage.MSBoundedFormula.isFlatFormula_constantsToVars_iff`, `FirstOrder.MSLanguage.MSBoundedFormula.isFlatFormula_varsToConstants_iff`, `FirstOrder.MSLanguage.MSBoundedFormula.isFlatFormula_constantsVarsEquiv_iff`: sort-support and `S₀`-flatness invariance under constant-variable translations.
- `FirstOrder.MSLanguage.MSTheory.isSatisfiable_iff_isFinitelySatisfiable`: multi-sorted compactness theorem for theory satisfiability (allowing empty sorts and empty structures).
- `FirstOrder.MSLanguage.MSTheory.modelsBoundedFormula_iff_exists_finset`: compactness of semantic entailment `T ⊨ᵇ φ` for arbitrary multi-sorted bounded formulas.

**Sources**: [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Manzano 1996, *Extensions of first order logic*; [Wang 1952](https://doi.org/10.2307/2266241), *Logic of many-sorted theories*; [Feferman 1974](https://doi.org/10.1090/pspum/025/0406772), *Applications of many-sorted interpolation theorems*


### Multi-Sorted Definable Sets and Stone Spaces of Complete Types

`PaperLib.ModelTheory.MultiSorted.CompleteType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/CompleteType.lean) · 51 public theorems · 9 definitions · 636 lines

This module develops parameter-definable tuple sets (`MSDefinable`, `MSDefinableSet`) and single-sort definable sets (`MSDefinable₁`) with their Boolean algebra structure, automorphism invariance, and finite-support characterization, together with maximal consistent theories (`MSTheory.IsMaximal`) and the Hausdorff totally disconnected Stone space `MSTheory.CompleteType` of complete multi-sorted types.

**Main declarations**

- `FirstOrder.MSLanguage.MSDefinable`, `FirstOrder.MSLanguage.MSDefinableSet`, `FirstOrder.MSLanguage.MSDefinable₁`: parameter-definable sets, Boolean algebra structure, automorphism invariance, and finite-support characterization.
- `FirstOrder.MSLanguage.MSTheory.IsMaximal`, `FirstOrder.MSLanguage.MSTheory.CompleteType`, `FirstOrder.MSLanguage.MSTheory.typeOf`, `FirstOrder.MSLanguage.CompleteTypeOver`: maximal satisfiable theories, complete types over theories and parameter subsets, clopen formula cylinders, `T2Space`, and `TotallyDisconnectedSpace`.

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*


### Indexed Multi-Sorted Craig Interpolation and Complete-Type Consistency

`PaperLib.ModelTheory.MultiSorted.CraigInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/CraigInterpolation.lean) · 3 public theorems · 2 definitions · 661 lines

This module extends binary multi-sorted Robinson joint consistency and Craig interpolation from `PaperLib.ModelTheory.MultiSorted.RobinsonConsistency` to finite and arbitrary indexed families of sublanguages `Lᵢ : ι → L.Sublanguage` whose pairwise intersections lie in a common sublanguage `L₀` (`Lᵢ i ⊓ Lᵢ j ≤ L₀` for `i ≠ j`), handling multi-sorted empty sort carriers via function inhabitedness axioms, and deduces joint consistency for indexed families of theories agreeing on a common `L₀`-model.

**Main declarations**

- `FirstOrder.MSLanguage.Sublanguage.craig_interpolation_finset`: finite-family multi-sorted Craig interpolation over pairwise intersections `Lᵢ i ⊓ Lᵢ j ≤ L₀` with sort supports `Sᵢ`.
- `FirstOrder.MSLanguage.Sublanguage.craig_interpolation_iSup`: arbitrary indexed-family multi-sorted Craig interpolation over `⨆ i, Lᵢ i`.
- `FirstOrder.MSLanguage.Sublanguage.consistent_iUnion_completeTypes`: joint satisfiability of an indexed union of `Sᵢ i`-flat `Lᵢ i`-theories whose models are `S₀`-flat elementarily equivalent on `L₀` to a common `L₀`-structure `M₀`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; Manzano 1996, *Extensions of first order logic*; [Craig 1957](https://doi.org/10.2307/2963594), *Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory*; [Feferman 1974](https://doi.org/10.1090/pspum/025/0406772), *Applications of many-sorted interpolation theorems*; [Robinson 1956](https://doi.org/10.1016/s1385-7258(56)50008-x), *A Result on Consistency and its Application to the Theory of Definition*


### Multi-Sorted First-Order Languages, Structures, Morphisms, and Amalgamation

`PaperLib.ModelTheory.MultiSorted.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Defs.lean) · 81 public theorems · 53 definitions · 952 lines

This module develops multi-sorted first-order languages, language morphisms and equivalences, the complete Boolean algebra of sublanguages, multi-sorted structures, homomorphisms, strong embeddings, isomorphisms, substructures, language reducts, and sublanguage amalgamation over an arbitrary sort type `S : Type w`, allowing empty sort carriers throughout.

**Main declarations**

- `FirstOrder.MSLanguage`, `FirstOrder.MSLanguage.LHom`, `FirstOrder.MSLanguage.LEquiv`, `FirstOrder.MSLanguage.Sublanguage`: multi-sorted languages, morphisms, equivalences, and the complete Boolean algebra of sublanguages over `S` (together with the universe-polymorphic sort witness `FirstOrder.MSLanguage.nontrivial_ulift_nat`).
- `FirstOrder.MSLanguage.MSStructure`, `FirstOrder.MSLanguage.Hom`, `FirstOrder.MSLanguage.Embedding`, `FirstOrder.MSLanguage.Equiv`, `FirstOrder.MSLanguage.Substructure`: multi-sorted structures, morphisms, substructures, language reducts, and amalgamation on joins `⨆ i, Lᵢ`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Manzano 1996, *Extensions of first order logic*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Plotkin & Plotkin 2015](https://doi.org/10.1515/dema-2015-0042), *Multi-Sorted Logic and Logical Geometry: Some Problems*


### Multi-Sorted Flat, Quantifier-Free, and Elementary Diagrams

`PaperLib.ModelTheory.MultiSorted.Diagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Diagram.lean) · 30 public theorems · 11 definitions · 437 lines

This module defines the flat (`flatDiagram`), quantifier-free (`qfreeDiagram`), and elementary (`elementaryDiagram`) diagrams of multi-sorted first-order structures over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally), and establishes the canonical bijections between diagram models and structure embeddings or elementary embeddings.

**Main declarations**

- `FirstOrder.MSLanguage.selfExpansion`: canonical `L[[M]]`-expansion of an `L`-structure `M` naming every element of `M` by itself.
- `FirstOrder.MSLanguage.flatDiagram`, `FirstOrder.MSLanguage.qfreeDiagram`, `FirstOrder.MSLanguage.qfreeDiagram_subset_elementaryDiagram`, `FirstOrder.MSLanguage.elementaryDiagram`: flat, quantifier-free, and elementary diagrams of a multi-sorted `L`-structure in `L[[A]]`.
- `FirstOrder.MSLanguage.embeddingEquivModelsFlatDiagram`, `FirstOrder.MSLanguage.embeddingEquivModelsQfreeDiagram`, `FirstOrder.MSLanguage.elementaryEmbeddingEquivModelsElementaryDiagram`: canonical bijections between `L`-embeddings (resp. elementary embeddings) `A → N` and `L[[A]]`-expansions of `N` modeling `flatDiagram` / `qfreeDiagram` (resp. `elementaryDiagram`).

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Robinson 1956](https://doi.org/10.2307/2268483), *Note on a problem of L. Henkin*


### Neumann Avoidance and Multi-Sorted Disjoint Elementary Amalgamation

`PaperLib.ModelTheory.MultiSorted.DisjointAmalgamation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/DisjointAmalgamation.lean) · 2 public theorems · 7 definitions · 600 lines

This module proves Neumann's hitting-set finiteness lemma and non-algebraic coordinate avoidance lemma over algebraically closed parameter sets, and establishes the multi-sorted strong (disjoint) elementary amalgamation theorem over algebraically closed sort-indexed subsets and substructures (allowing empty sort carriers unconditionally). All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.FirstOrder.MSLanguage.exists_disjoint_elementary_amalgamation_of_acl_eq`: strong / disjoint elementary amalgamation over an algebraically closed sort-indexed subset `A` of `M`.
- `PaperLib.FirstOrder.MSLanguage.Substructure.exists_disjoint_elementary_amalgamation_of_acl_eq`: strong / disjoint elementary amalgamation over an algebraically closed `L`-substructure `A` of `M`.

**Sources**: [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Hodges 1997, *A Shorter Model Theory*


### Multi-Sorted Downward Löwenheim-Skolem and Elementary Amalgamation

`PaperLib.ModelTheory.MultiSorted.ElementaryAmalgamation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/ElementaryAmalgamation.lean) · 20 public theorems · 8 definitions · 856 lines

This module establishes partial elementary maps (`IsPartialElementary`), the multi-sorted Downward Löwenheim-Skolem theorem (allowing empty sort carriers unconditionally), universe-polymorphic semantic consequence for `ModelsBoundedFormula`, and the multi-sorted elementary amalgamation theorem over sort-indexed subsets and substructures.

**Main declarations**

- `FirstOrder.MSLanguage.IsPartialElementary`: partial elementary maps from a sort-indexed subset `A` of `M` into `N`, together with injectivity and nontrivial positive and negative witnesses.
- `FirstOrder.MSLanguage.exists_elementarySubstructure_le_small`, `FirstOrder.MSLanguage.exists_small_elementaryEmbedding`, `FirstOrder.MSLanguage.MSTheory.ModelsBoundedFormula.realize`, `FirstOrder.MSLanguage.MSTheory.isSatisfiable_of_models`: multi-sorted Downward Löwenheim-Skolem theorem and universe-polymorphic semantic consequence.
- `FirstOrder.MSLanguage.amalgBaseTheory`, `FirstOrder.MSLanguage.exists_amalg_step_formula`, `FirstOrder.MSLanguage.exists_elementary_amalgamation`, `FirstOrder.MSLanguage.Substructure.exists_elementary_amalgamation`: elementary amalgamation of multi-sorted structures over partial elementary maps and substructures.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tarski & Vaught 1958](https://openalex.org/W2601523163), *Arithmetical extensions of relational systems*


### Multi-Sorted Elementary Equivalence, Elementary Embeddings, and the Tarski-Vaught Test

`PaperLib.ModelTheory.MultiSorted.ElementaryMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/ElementaryMap.lean) · 63 public theorems · 23 definitions · 961 lines

This module proves finite-support bound-variable factorization for multi-sorted terms and bounded formulas without decidable equality on sorts, and develops elementary equivalence, elementary embeddings, elementary substructures, and the multi-sorted Tarski-Vaught criterion allowing empty sort carriers.

**Main declarations**

- `FirstOrder.MSLanguage.BVar.sigmaEquivFin`, `FirstOrder.MSLanguage.MSTerm.exists_bvar_relabel`, `FirstOrder.MSLanguage.MSBoundedFormula.exists_bvar_relabelFree`: finite-support factorization through `BVar Δ`.
- `FirstOrder.MSLanguage.ElementarilyEquivalent`, `FirstOrder.MSLanguage.ElementaryEmbedding`, `FirstOrder.MSLanguage.ElementarySubstructure`: elementary equivalence, bundled elementary embeddings `M ↪ₑ[L] N`, and elementary substructures (together with the universe-polymorphic carrier witness `FirstOrder.MSLanguage.nontrivial_ulift_bool`).
- `FirstOrder.MSLanguage.ElementaryEmbedding.map_boundedFormula`, `FirstOrder.MSLanguage.Embedding.toElementaryOfExists`, `FirstOrder.MSLanguage.ElementarySubstructure.ofExists`: bounded-formula preservation and the multi-sorted Tarski-Vaught test.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Tarski & Vaught 1958](https://openalex.org/W2601523163), *Arithmetical extensions of relational systems*; [Han & van Doorn 2020](https://doi.org/10.1145/3372885.3373826), *A formal proof of the independence of the continuum hypothesis*


### Existentially Closed Multi-Sorted Structures and Uniqueness of Model Companions

`PaperLib.ModelTheory.MultiSorted.ExistentiallyClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/ExistentiallyClosed.lean) · 18 public theorems · 4 definitions · 597 lines

This module formalizes existentially closed models (`MSTheory.IsExistentiallyClosed`) and model companions (`MSTheory.IsModelCompanion`) for multi-sorted first-order theories over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally), establishes the equivalence between quantifier-free tuple existential reflection and general existential formula reflection (`MSTheory.isExistentiallyClosed_iff_exists_qf`), lifts existential bounded-formula reflection to arbitrary carrier universes (`MSTheory.IsExistentiallyClosed.realize_of_isExistential`), proves that models of model-complete theories are existentially closed (`MSTheory.IsModelComplete.isExistentiallyClosed`), and proves uniqueness of the model companion up to semantic equivalence (`MSTheory.IsModelCompanion.semanticallyEquivalent`).

**Main declarations**

- `FirstOrder.MSLanguage.MSTheory.IsExistentiallyClosed`, `FirstOrder.MSLanguage.MSTheory.isExistentiallyClosed_iff_exists_qf`, `FirstOrder.MSLanguage.MSTheory.IsExistentiallyClosed.realize_of_isExistential`: existentially closed models of a multi-sorted theory, equivalence with quantifier-free tuple realization reflection, and universe-polymorphic existential bounded-formula reflection.
- `FirstOrder.MSLanguage.MSTheory.IsModelComplete.isExistentiallyClosed`, `FirstOrder.MSLanguage.MSTheory.SemanticallyEquivalent.isExistentiallyClosed_iff`, `FirstOrder.MSLanguage.Equiv.isExistentiallyClosed_iff`: existential closedness of models of model-complete theories and invariance under semantic equivalence and `L`-isomorphism.
- `FirstOrder.MSLanguage.MSTheory.IsModelCompanion`, `FirstOrder.MSLanguage.MSTheory.IsModelCompanion.isModelComplete`, `FirstOrder.MSLanguage.MSTheory.IsModelComplete.isModelCompanion_self`, `FirstOrder.MSLanguage.MSTheory.IsModelCompanion.congr`: model companions of multi-sorted theories and congruence under semantic equivalence.
- `FirstOrder.MSLanguage.models_of_mutual_embed_of_isModelComplete`, `FirstOrder.MSLanguage.MSTheory.IsModelCompanion.semanticallyEquivalent`: intertwined back-and-forth `ℕ`-chain transfer and uniqueness of the model companion up to semantic equivalence.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Eklof & Sabbagh 1971](https://doi.org/10.1016/0003-4843(71)90016-7), *Model-completions and modules*; [Barwise & Robinson 1970](https://doi.org/10.1016/0003-4843(70)90008-2), *Completing theories by forcing*; [Wheeler 1976](https://doi.org/10.1007/bf02757007), *Model-companions and definability in existentially complete structures*


### Multi-Sorted Sort-Supported (`S₀`-Flat) Terms, Formulas, and Sort Restriction

`PaperLib.ModelTheory.MultiSorted.FlatFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/FlatFormula.lean) · 68 public theorems · 6 definitions · 761 lines

This module develops sort-supported (`S₀`-flat) multi-sorted terms and bounded formulas, active sort supports of languages and sublanguages, closure under Boolean connectives and `S₀`-quantifiers, preservation and reflection along language homomorphisms and variable relabelings, and evaluation invariance under sort-wise equivalences on `S₀` and sort restriction outside `S₀`.

**Main declarations**

- `FirstOrder.MSLanguage.sortSupport`, `FirstOrder.MSLanguage.Sublanguage.sortSupport`, `FirstOrder.MSLanguage.IsSupportedOn`: active sort support of languages and sublanguages, and languages supported on `S₀ : Set S`.
- `FirstOrder.MSLanguage.MSTerm.HasSortSupport`, `FirstOrder.MSLanguage.MSBoundedFormula.IsFlatFormula`, `FirstOrder.MSLanguage.MSBoundedFormula.HasQuantifierSortsIn`: sort-supported terms, `S₀`-flat bounded formulas, and quantifier-sort support predicates.
- `FirstOrder.MSLanguage.LHom.hasSortSupport_onTerm_iff`, `FirstOrder.MSLanguage.LHom.isFlatFormula_onBoundedFormula_iff`, `FirstOrder.MSLanguage.LEquiv.isFlatFormula_onBoundedFormula_iff`: preservation and reflection of sort support and `S₀`-flatness along language morphisms and equivalences.
- `FirstOrder.MSLanguage.MSBoundedFormula.IsFlatFormula.realize_restrictSorts`, `FirstOrder.MSLanguage.MSBoundedFormula.IsFlatFormula.exists_empty_outside_realize_iff`: sort-restriction invariance of `S₀`-flat bounded formulas and sentences.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Manzano 1996, *Extensions of first order logic*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Feferman 1974](https://doi.org/10.1090/pspum/025/0406772), *Applications of many-sorted interpolation theorems*


### Multi-Sorted Stone-Space Compactness and Flat Separation

`PaperLib.ModelTheory.MultiSorted.FlatSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/FlatSeparation.lean) · 19 public theorems · 2 definitions · 639 lines

This module establishes compactness of the multi-sorted Stone space `MSTheory.CompleteType` and proves flat separation of theories and disjoint closed subsets on `MSTheory.CompleteType` via `S₀`-flat sentences along a language morphism `ϕ : L₀ →ᴸ L`.

**Main declarations**

- `FirstOrder.MSLanguage.MSTheory.CompleteType.instCompactSpace`: compactness of the Stone space `T.CompleteType α` of complete multi-sorted `α`-types.
- `FirstOrder.MSLanguage.MSTheory.SeparatedByOnCompleteTypes`, `FirstOrder.MSLanguage.MSTheory.SeparatedByFlatOnCompleteTypes`: separation of sentence sets on `T.CompleteType α` by a sentence fragment `Δ` and by `S₀`-flat `L₀[[α]]`-sentences.
- `FirstOrder.MSLanguage.MSTheory.exists_subset_models_iff_separatedByOnCompleteTypes`, `FirstOrder.MSLanguage.MSTheory.exists_flat_interpolant_iff_separatedByFlatOnCompleteTypes`, `FirstOrder.MSLanguage.MSTheory.exists_flat_interpolant_iff_forall_completeType`, `FirstOrder.MSLanguage.MSTheory.exists_clopen_flat_interpolant_of_disjoint_isClosed`: Stone-space flat separation criteria for theories and disjoint closed subsets.

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*


### Multi-Sorted Flat Elementary Equivalence and Diagram Extension Steps

`PaperLib.ModelTheory.MultiSorted.FlatStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/FlatStep.lean) · 10 public theorems · 8 definitions · 962 lines

This module defines `S₀`-flat elementary equivalence (`FlatEquivalent`) between multi-sorted structures (allowing empty sort carriers), establishes basic equivalence and monotonicity laws together with nontrivial positive and negative witnesses across independent carrier universes, and proves the diagram-compactness flat elementary extension step theorems (`exists_flat_elementary_map_into_extension` and `exists_flat_elementary_step`) over sublanguage intersections `L₁ ⊓ L₂`.

**Main declarations**

- `FirstOrder.MSLanguage.FlatEquivalent`: `S₀`-flat elementary equivalence between multi-sorted structures.
- `FirstOrder.MSLanguage.exists_flatEquivalent`, `FirstOrder.MSLanguage.exists_not_flatEquivalent`: positive and negative witnesses for `FlatEquivalent` on nontrivial carriers over a proper sort subset.
- `FirstOrder.MSLanguage.exists_flat_elementary_map_into_extension`: constructs an elementarily equivalent `L₂`-extension `M₂'` of `M₂` together with a sort-indexed map from `M₁` on `S₀` preserving all `S₀`-flat `(L₁ ⊓ L₂)`-bounded formulas.
- `FirstOrder.MSLanguage.exists_flat_elementary_step`: one-step back-and-forth diagram-compactness extension producing an `L₂`-elementary extension `M₀ ↪ₑ[L₂] M₂` and an `S₀`-flat-elementary map from `M₁` into `M₂` compatible with a prior map `e₀`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*


### Multi-Sorted Bridges, Interpretations, Eliminations, and Arches

`PaperLib.ModelTheory.MultiSorted.FragmentBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/FragmentBridge.lean) · 25 public theorems · 16 definitions · 733 lines

This module develops bridges, fragment and theory extensions, interpretations, eliminations, surjectivity, monotonicity, weak monotonicity, Prestel-Delzell separation elimination existence, and arches over multi-sorted first-order contexts (`FirstOrder.MSLanguage.MSFragTheory`).

**Main declarations**

- `FirstOrder.MSLanguage.MSBridge`, `FirstOrder.MSLanguage.MSBridge.IsInterpretation`, `FirstOrder.MSLanguage.MSBridge.IsElimination`, `FirstOrder.MSLanguage.MSBridge.Extends`, `FirstOrder.MSLanguage.MSBridge.IsFragmentExtension`, `FirstOrder.MSLanguage.MSBridge.IsTheoryExtension`: bridges, interpretations, eliminations, and fragment/theory extensions.
- `FirstOrder.MSLanguage.MSBridge.IsSurjective`, `FirstOrder.MSLanguage.MSBridge.IsMonotone`, `FirstOrder.MSLanguage.MSBridge.IsWeaklyMonotone`: surjectivity `(sur)`, monotonicity `(mon)`, and weak monotonicity `(wm)`.
- `FirstOrder.MSLanguage.MSBridge.isMonotone_of_isElimination`, `FirstOrder.MSLanguage.MSBridge.exists_isElimination_of_isMonotone`: equivalence of eliminations and monotonicity in the presence of an interpretation via Prestel-Delzell compactness separation.
- `FirstOrder.MSLanguage.MSArch`, `FirstOrder.MSLanguage.MSArch.isBitranslation_of_isSurjective`, `FirstOrder.MSLanguage.MSArch.iInter_fragmentConsequences_eq`, `FirstOrder.MSLanguage.MSBridge.IsMonotone.boolClosure`, `FirstOrder.MSLanguage.MSArch.fragmentConsequences_mono_of_isWeaklyMonotone`: arches, bitranslations over extended theories, family intersection commutation, boolean-closure monotonicity, and incomplete monotonicity under `(wm)`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Prestel & Delzell 2011](https://doi.org/10.1007/978-1-4471-2176-3), *Mathematical Logic and Model Theory: A Brief Introduction*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*


### Multi-Sorted Hilbert-Style Proof Calculus, Derived Rules, and Soundness

`PaperLib.ModelTheory.MultiSorted.HilbertProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/HilbertProof.lean) · 72 public theorems · 10 definitions · 1,032 lines

This module develops simultaneous bound-variable substitution (`substBound`), head-variable substitution (`substHead`), and finite-arity iterated implication (`impOfFin`) for multi-sorted first-order bounded formulas `L.MSBoundedFormula α Γ`, defines a Hilbert-style proof calculus (`IsMSLogicalAxiom` and `MSTheory.HilbertProves`) over arbitrary multi-sorted languages `L` on a sort type `S : Type w`, establishes derived propositional and quantifier rules, the Deduction Theorem, syntactic compactness, universal-closure equivalence (`hilbertProves_alls_iff`), and soundness (`IsMSLogicalAxiom.realize`, `MSTheory.HilbertProves.sound`, `modelsNonempty`, `IsSatisfiableNonempty.isSyntacticallyConsistent`) over nonempty-sort structures `[∀ s, Nonempty (M s)]`, together with positive and negative two-sorted witnesses and an empty-sort sharpness counterexample.

**Main declarations**

- `FirstOrder.MSLanguage.MSBoundedFormula.substBound`, `substBound_id`, `substBound_substBound`, `realize_substBound`, `weakenHead_eq_substBound`, `substHead`, `substHead_def`, `realize_substHead`, `substHead_weakenHead`, `impOfFin`, `realize_impOfFin`, `LHom.onBoundedFormula_substBound`, `LHom.onBoundedFormula_weakenHead`, `LHom.onBoundedFormula_substHead`, `LHom.onBoundedFormula_impOfFin`: substitution and iterated implication.
- `FirstOrder.MSLanguage.IsMSLogicalAxiom`, `IsMSLogicalAxiom.onLHom`, `MSTheory.HilbertProves`, `MSTheory.IsSyntacticallyConsistent`, `MSTheory.ModelsNonempty`, `MSTheory.IsSatisfiableNonempty`, `MSTheory.ModelsFormulaNonempty`: logical axioms, Hilbert provability, and nonempty-sort semantics.
- `FirstOrder.MSLanguage.MSTheory.HilbertProves.mono`, `onLHom`, `id`, `imp_trans`, `efq`, `not_not_elim`, `by_contra`, `not_not_intro`, `contrapose`, `and_intro`, `and_left`, `and_right`, `or_inl`, `or_inr`, `or_elim`, `iff_intro`, `iff_mp`, `iff_mpr`, `all_inst`, `all_self`, `ex_intro`, `ex_elim`, `mp_impOfFin`, `deduction`, `deduction_iff`, `MSTheory.hilbertProves_iff_exists_finset_subset`, `MSTheory.hilbertProves_alls_iff`: derived rules, Deduction Theorem, syntactic compactness, and universal-closure equivalence.
- `FirstOrder.MSLanguage.IsMSLogicalAxiom.realize`, `MSTheory.HilbertProves.sound`, `MSTheory.HilbertProves.modelsFormulaNonempty`, `MSTheory.HilbertProves.modelsNonempty`, `MSTheory.IsSatisfiableNonempty.isSatisfiable`, `MSTheory.IsSatisfiableNonempty.isSyntacticallyConsistent`: soundness over nonempty-sort models.
- `FirstOrder.MSLanguage.hilbertProves_empty_top_twoSorted`, `not_hilbertProves_empty_bot_twoSorted`, `exists_isSatisfiableNonempty_twoSorted`, `not_isSyntacticallyConsistent_singleton_bot_twoSorted`, `isMSLogicalAxiom_propK_bot_twoSorted`, `not_isMSLogicalAxiom_bot_twoSorted`, `exists_allNonempty_fail_of_empty_sort`: two-sorted witnesses and empty-sort sharpness counterexample.

**Sources**: [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; Manzano 1996, *Extensions of first order logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Wang 1952](https://doi.org/10.2307/2266241), *Logic of many-sorted theories*


### Multi-Sorted Directed Systems, Colimits, and Fragment Preservation

`PaperLib.ModelTheory.MultiSorted.InductiveTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/InductiveTheory.lean) · 43 public theorems · 11 definitions · 881 lines

This module constructs directed systems (`IsMSDirectedSystem`) and directed colimits (`MSDirectLimit`) of multi-sorted `L`-structures along `L`-embeddings over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally), establishes the universal property and back-and-forth `ℕ`-chain colimit isomorphism, proves the Tarski-Vaught elementary colimit theorem (`MSDirectLimit.ofElementary`), and proves existential reflection and universal-existential ($\forall\exists$) cofinal and global preservation along directed colimits.

**Main declarations**

- `FirstOrder.MSLanguage.IsMSDirectedSystem`, `FirstOrder.MSLanguage.natChainEmbedding`: directed system predicate for multi-sorted `L`-embeddings and `ℕ`-chain embeddings.
- `FirstOrder.MSLanguage.MSDirectLimit`, `FirstOrder.MSLanguage.MSDirectLimit.of`, `FirstOrder.MSLanguage.MSDirectLimit.lift`, `FirstOrder.MSLanguage.MSDirectLimit.lift_comp_of`, `FirstOrder.MSLanguage.MSDirectLimit.lift_unique`, `FirstOrder.MSLanguage.MSDirectLimit.intertwinedNatChainEquiv`: multi-sorted directed colimit structure, canonical stage embeddings, universal lift, and intertwined `ℕ`-chain isomorphism.
- `FirstOrder.MSLanguage.MSDirectLimit.ofElementary`: Tarski-Vaught elementary colimit theorem.
- `FirstOrder.MSLanguage.MSDirectLimit.realize_of_isExistential_iff`, `FirstOrder.MSLanguage.MSDirectLimit.realize_of_isUniversalExistential_of_cofinal`, `FirstOrder.MSLanguage.MSDirectLimit.realize_of_isUniversalExistential`: existential reflection and $\forall\exists$ preservation along directed colimits.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Tarski & Vaught 1958](https://openalex.org/W2601523163), *Arithmetical extensions of relational systems*


### Multi-Sorted First-Order Logic with Least Fixed Points

`PaperLib.ModelTheory.MultiSorted.LeastFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/LeastFixedPoint.lean) · 82 public theorems · 41 definitions · 1,321 lines

Develops multi-sorted first-order logic with least fixed-point operators ($\mathrm{FO}(\mathrm{LFP})$) over an arbitrary sort type `S : Type w`, allowing empty sort carriers throughout. Second-order relation variables of finite arity profile `δ : List S` are tracked in dual positive and negative contexts `(Ξpos, Ξneg)` swapped by negation, guaranteeing syntactic positivity of every `lfp` binder. Semantics combines Tarski satisfaction with Knaster--Tarski least fixed points `OrderHom.lfp`, together with variable renaming, conservative first-order embedding, language morphism and sublanguage preservation, structure isomorphism invariance, finite Kleene stage stabilization and computable Boolean model checking, and transitive closure definability under standard Lean axioms.

**Main declarations**

- `FirstOrder.MSLanguage.BVar.append`, `FirstOrder.MSLanguage.BVar.liftVarMapAppend`, `FirstOrder.MSLanguage.RelTuple`: tuple bound-variable concatenation, variable-map lifting, and sorted tuple spaces with `DecidableEq` and `Fintype` instances on finite structures.
- `FirstOrder.MSLanguage.MSLFPFormula`, `FirstOrder.MSLanguage.MSLFPBoundedFormula`, `FirstOrder.MSLanguage.MSLFPClosedFormula`, `FirstOrder.MSLanguage.MSLFPSentence`: polarity-tracked multi-sorted $\mathrm{FO}(\mathrm{LFP})$ formulas and closed-relation fragments.
- `FirstOrder.MSLanguage.MSLFPFormula.Realize`, `FirstOrder.MSLanguage.MSLFPFormula.lfpOperator`, `FirstOrder.MSLanguage.MSLFPFormula.Realize.mono_anti`, `FirstOrder.MSLanguage.MSLFPFormula.realize_lfp`, `FirstOrder.MSLanguage.MSLFPFormula.mem_lfp_lfpOperator_iff`: Tarski--Knaster--Tarski semantics, polarity monotonicity, monotone stage operators, and fixed-point unfolding.
- `FirstOrder.MSLanguage.MSLFPFormula.mapVars`, `FirstOrder.MSLanguage.MSBoundedFormula.toLFP`, `FirstOrder.MSLanguage.LHom.onLFPFormula`, `FirstOrder.MSLanguage.Sublanguage.realize_onLFPBoundedFormula`, `FirstOrder.MSLanguage.Equiv.realize_lfpBoundedFormula`: variable renaming, first-order embedding, language morphisms, sublanguage reducts, and isomorphism invariance.
- `FirstOrder.MSLanguage.lfp_eq_iterate_card`, `FirstOrder.MSLanguage.MSLFPFormula.evalBool`, `FirstOrder.MSLanguage.MSLFPFormula.evalBool_eq_true_iff`, `FirstOrder.MSLanguage.MSLFPBoundedFormula.decidableRealize`, `FirstOrder.MSLanguage.MSLFPSentence.decidableRealize`, `FirstOrder.MSLanguage.tcFormula`, `FirstOrder.MSLanguage.realize_tcFormula_iff`: finite Kleene stabilization, computable evaluation on finite structures, and transitive closure definability.

**Sources**: Immerman 1999, *Descriptive complexity*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Tarski 1955](https://doi.org/10.2140/pjm.1955.5.285), *A lattice-theoretical fixpoint theorem and its applications*; [Gurevich & Shelah 1986](https://doi.org/10.1016/0168-0072(86)90055-2), *Fixed-point extensions of first-order logic*


### Model Companions of Inductive Multi-Sorted Theories

`PaperLib.ModelTheory.MultiSorted.ModelCompanion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/ModelCompanion.lean) · 7 public theorems · 12 definitions · 981 lines

This module proves Hodges's existence and characterization theorems for existentially closed structures and model companions of inductive multi-sorted first-order theories over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally), together with positive and negative witnesses over nontrivial sort and structure carriers.

**Main declarations**

- `FirstOrder.MSLanguage.MSTheory.IsInductive.exists_embedding_isExistentiallyClosed`: every model of an inductive theory embeds into an existentially closed model.
- `FirstOrder.MSLanguage.MSTheory.IsModelCompanion.models_iff_isExistentiallyClosed`: models of a model companion of an inductive theory coincide with its existentially closed models across every carrier universe.
- `FirstOrder.MSLanguage.MSTheory.IsInductive.exists_isModelCompanion_iff`: an inductive theory has a model companion iff its existentially closed models form an elementary class.
- `FirstOrder.MSLanguage.MSTheory.exists_isExistentiallyClosed`, `FirstOrder.MSLanguage.MSTheory.exists_isModelCompanion`, `FirstOrder.MSLanguage.MSTheory.exists_models_not_isExistentiallyClosed`, `FirstOrder.MSLanguage.MSTheory.exists_not_isModelCompanion`: positive and negative witnesses.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Eklof & Sabbagh 1971](https://doi.org/10.1016/0003-4843(71)90016-7), *Model-completions and modules*; [Wheeler 1976](https://doi.org/10.1007/bf02757007), *Model-companions and definability in existentially complete structures*


### Multi-Sorted Model Completeness and Robinson's Test

`PaperLib.ModelTheory.MultiSorted.ModelCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/ModelCompleteness.lean) · 39 public theorems · 12 definitions · 901 lines

This module formalizes semantic equivalence of bounded formulas (`MSTheory.IffBoundedFormula`) and theories (`MSTheory.SemanticallyEquivalent`), multi-sorted model completeness (`MSTheory.IsModelComplete`), the Stone-space fragment equivalence criterion (`MSTheory.exists_mem_iff_separatedByOnCompleteTypes`), Robinson's 4-way test for model completeness (`MSTheory.isModelComplete_tfae`), universe-polymorphic existential and universal formula reductions (`MSTheory.IsModelComplete.exists_isExistential`, `MSTheory.IsModelComplete.exists_isUniversal`), and inductiveness of model-complete theories (`MSTheory.IsModelComplete.isInductive`) over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally).

**Main declarations**

- `FirstOrder.MSLanguage.MSTheory.IffBoundedFormula`, `FirstOrder.MSLanguage.MSTheory.SemanticallyEquivalent`: semantic equivalence of bounded formulas modulo `T` and semantic equivalence of multi-sorted theories.
- `FirstOrder.MSLanguage.MSTheory.IsModelComplete`, `FirstOrder.MSLanguage.MSTheory.IsModelComplete.toElementaryEmbedding`: model completeness and upgrading embeddings between models in arbitrary universes to elementary embeddings.
- `FirstOrder.MSLanguage.MSTheory.exists_mem_iff_separatedByOnCompleteTypes`, `FirstOrder.MSLanguage.MSTheory.CompleteType.exists_model_realize`, `FirstOrder.MSLanguage.MSBoundedFormula.shiftBoundedToFree`, `FirstOrder.MSLanguage.MSBoundedFormula.unshiftFreeToBounded`: Stone-space fragment equivalence, realization of complete types in models, and shifting bounded variables into free variables.
- `FirstOrder.MSLanguage.MSTheory.isModelComplete_tfae`, `FirstOrder.MSLanguage.MSTheory.IsModelComplete.exists_isExistential`, `FirstOrder.MSLanguage.MSTheory.IsModelComplete.exists_isUniversal`, `FirstOrder.MSLanguage.MSTheory.IsModelComplete.isInductive`: Robinson's 4-way characterization, universe-polymorphic syntactic reductions, and $\forall\exists$-axiomatizability.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Robinson 1956](https://doi.org/10.2307/2268483), *Note on a problem of L. Henkin*


### Multi-Sorted Morleyization

`PaperLib.ModelTheory.MultiSorted.Morleyization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Morleyization.lean) · 48 public theorems · 16 definitions · 759 lines

This module develops the canonical **Morleyization** (`MSLanguage.morleyize`, `MSTheory.morleyize`) of multi-sorted first-order languages and theories over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally): `L.morleyize` expands `L` by an `n`-ary relation symbol `morleyRel φ` for each formula `φ : L.MSFormula (IndexedVar σ)`. Every model of `T.morleyize` coincides literally with the canonical expansion `morleyizeStructure L M` of its `L`-reduct modeling `T`, every bounded `L.morleyize`-formula is `L.morleyDefTheory`-equivalent to an atomic `L.morleyize`-formula (`exists_isAtomic_morleyDefTheory_iff`), `T.morleyize` unconditionally enjoys `HasQuantifierElimination` and `IsModelComplete`, and elementary embeddings, definable sets, `dcl`, and `acl` are preserved and reflected.

**Main declarations**

- `FirstOrder.MSLanguage.finProfileList`, `FirstOrder.MSLanguage.finToBVarProfile`, `FirstOrder.MSLanguage.profileTupleToBVarVal`, `FirstOrder.MSLanguage.bvarValToProfileTuple`: canonical conversion between `Fin n → S` sort profiles and `BVar` bound-variable contexts.
- `FirstOrder.MSLanguage.morleyize`, `FirstOrder.MSLanguage.lhomMorleyize`, `FirstOrder.MSLanguage.isInjective_lhomMorleyize`, `FirstOrder.MSLanguage.morleyRel`, `FirstOrder.MSLanguage.morleyizeStructure`, `FirstOrder.MSLanguage.morleyDefAxiom`, `FirstOrder.MSLanguage.morleyDefTheory`, `FirstOrder.MSLanguage.MSTheory.morleyize`: Morleyized language, canonical expansion, defining biconditionals, and Morleyized theory.
- `FirstOrder.MSLanguage.morleyizeStructure_reduct_eq`, `FirstOrder.MSLanguage.models_morleyize_iff`, `FirstOrder.MSLanguage.exists_lhomMorleyize_iff`, `FirstOrder.MSLanguage.exists_isAtomic_morleyDefTheory_iff`, `FirstOrder.MSLanguage.MSTheory.hasQuantifierElimination_morleyize`, `FirstOrder.MSLanguage.MSTheory.isModelComplete_morleyize`, `FirstOrder.MSLanguage.elementaryEmbeddingEquivMorleyize`, `FirstOrder.MSLanguage.msDefinable_morleyize_iff`, `FirstOrder.MSLanguage.msDefinable₁_morleyize_iff`, `FirstOrder.MSLanguage.dcl_morleyize_eq`, `FirstOrder.MSLanguage.acl_morleyize_eq`: uniqueness of Morleyized expansions, atomic formula compression, unconditional quantifier elimination and model completeness, and invariance of elementary maps, definable sets, `dcl`, and `acl`.
- `FirstOrder.MSLanguage.exists_nontrivial_models_morleyize`, `FirstOrder.MSLanguage.exists_nontrivial_not_models_morleyDefTheory`: positive and negative witnesses on nontrivial sort and structure carriers.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Morley 1965](https://doi.org/10.1090/s0002-9947-1965-0175782-0), *Categoricity in power*


### Positively Closed Continuations, Primitive Positive Denials, and Irreducibility

`PaperLib.ModelTheory.MultiSorted.PositiveLogic.Closedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/PositiveLogic/Closedness.lean) · 44 public theorems · 22 definitions · 1,395 lines

This module formalizes: negative and universal multi-sorted theories, preservation and positive closedness under homomorphism directed colimits, existence of positively closed continuations with smallness bounds, existence of prenex primitive positive denials, and the equivalence of positive irreducibility, the joint continuation property (JCP), and minimal negative theory realization, together with nontrivial multi-sorted witnesses.

**Main declarations**

- `PaperLib.FirstOrder.MSLanguage.MSTheory.IsNegativeFragment`, `PaperLib.FirstOrder.MSLanguage.MSTheory.IsNegativeTheory`, `PaperLib.FirstOrder.MSLanguage.MSTheory.IsUniversalFragment`, `PaperLib.FirstOrder.MSLanguage.MSTheory.IsUniversalTheory`, `PaperLib.FirstOrder.MSLanguage.positiveCounterpartNeg`: negative and universal theory fragments and the negative-sentence positive counterpart `T_+`.
- `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.models_of_isUniversalFragment`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.models_of_isUniversalTheory`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.models_of_isNegativeFragment`: preservation of universal and negative theories along homomorphism directed colimits.
- `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.isPositiveEmbedding_of_forall_comp`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.isPositivelyClosedMod`, `PaperLib.FirstOrder.MSLanguage.exists_hom_isPositivelyClosedMod`, `PaperLib.FirstOrder.MSLanguage.exists_hom_isPositivelyClosedMod_small`: colimits of positively closed models and existence of positively closed continuations with smallness bounds.
- `PaperLib.FirstOrder.MSLanguage.exists_exs_isQFPrimitivePositive_denial`, `PaperLib.FirstOrder.MSLanguage.exists_isPrimitivePositive_denial`, `PaperLib.FirstOrder.MSLanguage.IsPositivelyClosedMod.not_realize_and_denial`: existence of prenex primitive positive denials in positively closed models (unconditional over empty sort carriers).
- `PaperLib.FirstOrder.MSLanguage.MSTheory.IsPositivelyIrreducible`, `PaperLib.FirstOrder.MSLanguage.MSTheory.HasJointContinuation`, `PaperLib.FirstOrder.MSLanguage.MSTheory.isPositivelyIrreducible_tfae`: equivalence of irreducibility, JCP, and `Th_-(M) = T_+` for satisfiable negative theories.

**Sources**: [Ben-Yaacov 2003](https://doi.org/10.1142/s0219061303000212), *Positive Model Theory and Compact Abstract Theories*; [Ben-Yaacov & Poizat 2007](https://doi.org/10.2178/jsl/1203350777), *Fondements de la logique positive*


### Multi-Sorted Directed Colimits of Homomorphisms and Positive Preservation

`PaperLib.ModelTheory.MultiSorted.PositiveLogic.HomDirectLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/PositiveLogic/HomDirectLimit.lean) · 41 public theorems · 9 definitions · 984 lines

This module constructs directed systems (`IsMSHomDirectedSystem`) and directed colimits (`MSHomDirectLimit`) of multi-sorted `L`-structures along arbitrary `L`-homomorphisms over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally), establishes the universal property for cocones of homomorphisms, proves smallness preservation, and proves Ben-Yaacov's formula stabilization, positive existential reflection, existential eventual-stage reflection, and universal/negative sentence preservation along homomorphism directed colimits, together with nontrivial multi-sorted witnesses (including a genuinely non-injective system).

**Main declarations**

- `PaperLib.FirstOrder.MSLanguage.IsMSHomDirectedSystem`, `PaperLib.FirstOrder.MSLanguage.natChainHom`: directed system predicate for multi-sorted `L`-homomorphisms and `ℕ`-chain homomorphisms.
- `PaperLib.FirstOrder.MSLanguage.msHomDirectLimitSetoid`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.ofStage`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.of`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.lift`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.lift_comp_of`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.lift_unique`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.nonempty_of_forall_nonempty`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.small`: homomorphism directed colimit carrier, canonical stage homomorphisms, universal cocone lift, sort nonemptiness, and smallness preservation.
- `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.realize_term_of`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.exists_stage_realize_of_isQF_iff`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.realize_of_isPositiveExistential_iff`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.realize_sentence_of_isPositiveExistential_iff`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.exists_stage_realize_of_isExistential`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.realize_of_isExistential_imp`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.realize_sentence_of_isExistential_imp`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.realize_sentence_of_isUniversal_of_cofinal`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.realize_sentence_of_isUniversal`, `PaperLib.FirstOrder.MSLanguage.MSHomDirectLimit.realize_sentence_of_not_isExistential`: Ben-Yaacov Lemma 1.14 formula stabilization, positive existential stage reflection, existential reflection, and universal/negative preservation along homomorphism directed colimits.

**Sources**: [Ben-Yaacov 2003](https://doi.org/10.1142/s0219061303000212), *Positive Model Theory and Compact Abstract Theories*; [Ben-Yaacov & Poizat 2007](https://doi.org/10.2178/jsl/1203350777), *Fondements de la logique positive*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Multi-Sorted $\kappa$-Saturation and Saturated Elementary Extensions

`PaperLib.ModelTheory.MultiSorted.PositiveLogic.Saturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/PositiveLogic/Saturation.lean) · 21 public theorems · 22 definitions · 1,425 lines

This module develops $\kappa$-saturation for multi-sorted first-order structures over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally), proves finite-tuple realization and the complete-$1$-type equivalence, constructs one-step elementary extensions realizing all finitely realized $1$-types via multi-sorted compactness, builds saturating transfinite elementary chains via Zorn's lemma and `MSDirectLimit.ofElementary`, proves the general existence theorem for $\kappa$-saturated elementary extensions, establishes the large-realization-set dichotomy for infinite definable subsets, and provides nontrivial multi-sorted positive and negative witnesses.

**Main declarations**

- `PaperLib.FirstOrder.MSLanguage.IsMSKappaSaturated`: multi-sorted $\kappa$-saturation predicate for finitely realized $1$-variable partial types over small sort-indexed parameter subsets, together with `isMSKappaSaturated_def`, `isMSKappaSaturated_iff`, monotonicity, isomorphism invariance, finite-carrier saturation, `IsMSKappaSaturated.realize_bvar`, and `isMSKappaSaturated_iff_completeTypeOver`.
- `PaperLib.FirstOrder.MSLanguage.OneStepExtension`, `PaperLib.FirstOrder.MSLanguage.oneStepEmbedding`, `PaperLib.FirstOrder.MSLanguage.exists_elementaryEmbedding_realize_all_small_types`: one-step elementary extension realizing all finitely realized $1$-types over small parameter subsets via compactness.
- `PaperLib.FirstOrder.MSLanguage.TransfiniteChain`, `PaperLib.FirstOrder.MSLanguage.TransfiniteChain.IsSaturating`, `PaperLib.FirstOrder.MSLanguage.exists_transfiniteChain`, `PaperLib.FirstOrder.MSLanguage.exists_isMSKappaSaturated_of_transfiniteChain`, `PaperLib.FirstOrder.MSLanguage.exists_elementaryEmbedding_isMSKappaSaturated`: transfinite elementary chains, colimit saturation at regular cofinality, and existence of $\kappa$-saturated elementary extensions.
- `PaperLib.FirstOrder.MSLanguage.IsMSKappaSaturated.exists_infinite_realize`: infinite definable subsets in a $\kappa$-saturated structure ($\aleph_0 \le \kappa$) have cardinality at least $\kappa$.

**Sources**: [Chang & Keisler](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Ben-Yaacov 2003](https://doi.org/10.1142/s0219061303000212), *Positive Model Theory and Compact Abstract Theories*


### Multi-Sorted Positive Logic Syntax, Diagrams, Positive Embeddings, and Positive Closedness

`PaperLib.ModelTheory.MultiSorted.PositiveLogic.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/PositiveLogic/Syntax.lean) · 87 public theorems · 21 definitions · 1,467 lines

This module establishes the syntactic and foundational semantic apparatus of multi-sorted positive model theory over an arbitrary sort type `S : Type w` (allowing empty sort carriers wherever not explicitly excluded):

1. **Syntactic fragments and normal forms**: quantifier-free primitive positive (`MSBoundedFormula.IsQFPrimitivePositive`), quantifier-free positive (`MSBoundedFormula.IsQFPositive`), primitive positive (`MSBoundedFormula.IsPrimitivePositive`), negative (`MSBoundedFormula.IsNegative`), and primitive negative (`MSBoundedFormula.IsPrimitiveNegative`) bounded formulas, extending `FirstOrder.MSLanguage.MSBoundedFormula.IsPositiveExistential` from `PaperLib.ModelTheory.MultiSorted.Basic`, together with closure under variable maps, language morphisms, constant-variable bijections, and semantic normal-form reductions.
2. **Atomic (positive) diagram**: `atomicDiagram L A` and the canonical bijection `homEquivModelsAtomicDiagram` between `L`-homomorphisms `A →[L] N` and constant expansions of `N` modeling `atomicDiagram L A`.
3. **Positive embeddings, positive substructures, negative theories, and positively closed models**: `IsPositiveEmbedding`, `IsPositiveSubstructure`, `negativeTheory`, `positiveCounterpart`, and `IsPositivelyClosedMod`, with universe-polymorphic reflection via Downward Löwenheim-Skolem and nontrivial multi-sorted witnesses.

**Main declarations**

- `PaperLib.FirstOrder.MSLanguage.MSBoundedFormula.IsQFPrimitivePositive`, `PaperLib.FirstOrder.MSLanguage.MSBoundedFormula.IsQFPositive`, `PaperLib.FirstOrder.MSLanguage.MSBoundedFormula.IsPrimitivePositive`, `PaperLib.FirstOrder.MSLanguage.MSBoundedFormula.IsNegative`, `PaperLib.FirstOrder.MSLanguage.MSBoundedFormula.IsPrimitiveNegative`: positive and negative formula fragments with functoriality and invariance APIs.
- Normal forms in `PaperLib.FirstOrder.MSLanguage.MSBoundedFormula`: `IsPrimitivePositive.exists_equiv_exs_qf`, `IsPositiveExistential.exists_equiv_listSup_isPrimitivePositive`, `IsPositiveExistential.exists_equiv_exs_isQFPositive`, and `IsNegative.exists_equiv_listInf_isPrimitiveNegative`.
- `PaperLib.FirstOrder.MSLanguage.atomicDiagram`, `PaperLib.FirstOrder.MSLanguage.Hom.models_atomicDiagram`, `PaperLib.FirstOrder.MSLanguage.homOfModelsAtomicDiagram`, `PaperLib.FirstOrder.MSLanguage.homEquivModelsAtomicDiagram`: atomic diagram and homomorphism correspondence.
- `PaperLib.FirstOrder.MSLanguage.IsPositiveEmbedding`, `PaperLib.FirstOrder.MSLanguage.IsPositiveSubstructure`, `PaperLib.FirstOrder.MSLanguage.negativeTheory`, `PaperLib.FirstOrder.MSLanguage.positiveCounterpart`, `PaperLib.FirstOrder.MSLanguage.IsPositivelyClosedMod`: positive embeddings, positive substructures, negative theories, positive counterparts, and positively closed models.

**Sources**: [Ben-Yaacov 2003](https://doi.org/10.1142/s0219061303000212), *Positive Model Theory and Compact Abstract Theories*; [Ben-Yaacov & Poizat 2007](https://doi.org/10.2178/jsl/1203350777), *Fondements de la logique positive*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Multi-Sorted Prenex Fragments and Normal-Form Reductions

`PaperLib.ModelTheory.MultiSorted.Prenex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Prenex.lean) · 71 public theorems · 19 definitions · 751 lines

Flags: 2 formalization caveats

Extends `PaperLib.ModelTheory.MultiSorted` with bound-variable context weakening and lifting (`weakenHead`, `weakenAppend`, `liftAppend`, reusing canonical `BVar.inlAppend` and `BVar.inrAppend` from `PaperLib.ModelTheory.MultiSorted.ElementaryMap`), iterated quantifier semantics (`realize_alls_iff`, `realize_exs_iff`), strict prenex fragments ($\forall^*$, $\exists^*$, $\forall\Rightarrow\forall$, $\forall^*\exists^*$, $\exists^*\forall^*$), exact prenex translations `aiaToAE`/`aiaToEA` over nonempty-sort structures, preservation along language morphisms `LHom`, a concrete `Bool`-sorted witness, and an empty-sort counterexample demonstrating sharpness of `[∀ s, Nonempty (M s)]`.

**Main declarations**

- `FirstOrder.MSLanguage.BVar.appendEnv`, `MSBoundedFormula.weakenHead`, `weakenAppend`, `liftAppend`, `realize_alls_iff`, `realize_exs_iff`.
- `FirstOrder.MSLanguage.MSBoundedFormula.IsPrenexUniversal`, `IsPrenexExistential`, `IsAIA`, `IsPrenexAE`, `IsPrenexEA`, and their `DecidablePred` instances.
- `FirstOrder.MSLanguage.MSBoundedFormula.aiaToAE`, `aiaToEA`, `isPrenexAE_aiaToAE`, `isPrenexEA_aiaToEA`, `realize_aiaToAE_iff`, `realize_aiaToEA_iff`, `MSSentence.ValidOn`, `validOn_aiaToAE_iff`, `validOn_aiaToEA_iff`.
- `FirstOrder.MSLanguage.LHom.isQF_onBoundedFormula_iff`, `onBoundedFormula_isPrenexUniversal`, `onBoundedFormula_isPrenexExistential`, `onBoundedFormula_isAIA`, `onBoundedFormula_isPrenexAE`, `onBoundedFormula_isPrenexEA`.
- `FirstOrder.MSLanguage.exists_concrete_aia_prenex_witness`, `FirstOrder.MSLanguage.exists_aiaToEA_fail_of_empty_sort`.

**Sources**: [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Manzano 1996, *Extensions of first order logic*


### Primitive Recursive Prenex Fragments, Effective Morphisms, and Undecidability Transfer

`PaperLib.ModelTheory.MultiSorted.PrenexCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/PrenexCoding.lean) · 20 public theorems · 11 definitions · 786 lines

Builds on `PaperLib.ModelTheory.MultiSorted.Coding` and `PaperLib.ModelTheory.MultiSorted.Prenex` to prove primitive recursiveness of the six syntactic fragment predicates (`IsQF`, `IsPrenexUniversal`, `IsPrenexExistential`, `IsAIA`, `IsPrenexAE`, `IsPrenexEA`), equip the `IsAIA`, `IsPrenexAE`, and `IsPrenexEA` subtypes with `Primcodable` instances, establish primitive recursiveness of `aiaToAE`, `aiaToEA`, and effective language morphisms (`LHom.IsEffective`), and prove general undecidability transfer from $\forall\Rightarrow\forall$ validity to $\forall^*\exists^*$, $\exists^*\forall^*$, and full sentence validity over any class of nonempty-sort structures.

**Main declarations**

- `FirstOrder.MSLanguage.primrecPred_isQF`, `primrecPred_isPrenexUniversal`, `primrecPred_isPrenexExistential`, `primrecPred_isAIA`, `primrecPred_isPrenexAE`, `primrecPred_isPrenexEA`.
- `FirstOrder.MSLanguage.instPrimcodableSubtypeIsAIA`, `instPrimcodableSubtypeIsPrenexAE`, `instPrimcodableSubtypeIsPrenexEA`.
- `FirstOrder.MSLanguage.primrec_aiaToAE`, `primrec_aiaToEA`, `LHom.IsEffective`, `LHom.isEffective_of_bounded`, `LHom.primrec_onBoundedFormula`, `LHom.primrec_onSentence`.
- `FirstOrder.MSLanguage.computablePred_and_iff_subtype`, `manyOneReducible_validOn_aia_to_ae`, `manyOneReducible_validOn_aia_to_ea`, `not_computablePred_validOn_isPrenexAE_subtype`, `not_computablePred_validOn_isPrenexAE_setOf`, `not_computablePred_validOn_isPrenexEA_subtype`, `not_computablePred_validOn_isPrenexEA_setOf`, `not_computablePred_validOn`, `undecidability_transfer_of_manyOneReducible`.

**Sources**: [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Generated Substructures and Preservation of Formulas along Multi-Sorted Morphisms

`PaperLib.ModelTheory.MultiSorted.Preservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Preservation.lean) · 24 public theorems · 4 definitions · 321 lines

This module develops morphism ranges, substructure preimages and Galois connections, canonical range and top substructure isomorphisms, preservation of positive existential, positive, quantifier-free, existential, and universal bounded formulas along multi-sorted homomorphisms and strong embeddings, and the term-evaluation characterization of generated substructures (allowing empty sort carriers unconditionally).

**Main declarations**

- `FirstOrder.MSLanguage.Hom.range`, `FirstOrder.MSLanguage.Embedding.equivRange`, `FirstOrder.MSLanguage.Substructure.comap`, `FirstOrder.MSLanguage.Substructure.topEquiv`, `FirstOrder.MSLanguage.Substructure.carrier_closure_eq_range_term`: homomorphism ranges, range and top substructure isomorphisms, preimage substructures, and generated substructures as ranges of term evaluation.
- `FirstOrder.MSLanguage.Hom.realize_of_isPositiveExistential`, `FirstOrder.MSLanguage.Hom.realize_of_isPositive_of_surjective`, `FirstOrder.MSLanguage.Embedding.realize_of_isQF`, `FirstOrder.MSLanguage.Embedding.realize_of_isExistential`, `FirstOrder.MSLanguage.Embedding.realize_of_isUniversal`: formula preservation and reflection theorems along multi-sorted homomorphisms and strong embeddings.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Lyndon 1959](https://doi.org/10.2140/pjm.1959.9.129), *An interpolation theorem in the predicate calculus*


### Multi-Sorted Substructure Completeness and Quantifier Elimination

`PaperLib.ModelTheory.MultiSorted.QuantifierElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/QuantifierElimination.lean) · 16 public theorems · 6 definitions · 502 lines

This module formalizes substructure completeness (`MSTheory.IsSubstructureComplete`) and quantifier elimination (`MSTheory.HasQuantifierElimination`) for multi-sorted first-order theories over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally), proves that both imply model completeness (`MSTheory.HasQuantifierElimination.isModelComplete`, `MSTheory.IsSubstructureComplete.isModelComplete`), establishes their equivalence (`MSTheory.hasQuantifierElimination_iff_isSubstructureComplete`), lifts both properties to arbitrary variable and carrier universes (`MSTheory.HasQuantifierElimination.exists_isQF`, `MSTheory.IsSubstructureComplete.isPartialElementary`), and exhibits positive and negative witnesses over nontrivial sort and structure carriers.

**Main declarations**

- `FirstOrder.MSLanguage.MSTheory.IsSubstructureComplete`, `FirstOrder.MSLanguage.MSTheory.IsSubstructureComplete.isPartialElementary`: substructure completeness and its universe-polymorphic lift to arbitrary carrier universes.
- `FirstOrder.MSLanguage.MSTheory.HasQuantifierElimination`, `FirstOrder.MSLanguage.MSTheory.HasQuantifierElimination.exists_isQF`: quantifier elimination and its universe-polymorphic lift to arbitrary variable families.
- `FirstOrder.MSLanguage.MSTheory.HasQuantifierElimination.isModelComplete`, `FirstOrder.MSLanguage.MSTheory.IsSubstructureComplete.isModelComplete`, `FirstOrder.MSLanguage.MSTheory.hasQuantifierElimination_iff_isSubstructureComplete`: the substructure-completeness criterion for multi-sorted quantifier elimination and its bridges to model completeness.
- `FirstOrder.MSLanguage.MSTheory.hasQuantifierElimination_singleton_bot`, `FirstOrder.MSLanguage.MSTheory.exists_satisfiable_hasQuantifierElimination`, `FirstOrder.MSLanguage.MSTheory.exists_satisfiable_isSubstructureComplete`, `FirstOrder.MSLanguage.MSTheory.exists_not_hasQuantifierElimination`, `FirstOrder.MSLanguage.MSTheory.exists_not_isSubstructureComplete`: positive and negative witnesses.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*


### Multi-Sorted Relationalized Languages and Function-Graph Structures

`PaperLib.ModelTheory.MultiSorted.RelationalLanguage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/RelationalLanguage.lean) · 44 public theorems · 13 definitions · 592 lines

This module constructs the canonical **relationalized language** (`MSLanguage.relationalize`) and **function-graph theory** (`MSLanguage.functionGraphTheory`) of a multi-sorted first-order language `L : MSLanguage S` over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally). Every `n`-ary function symbol `f : L.Functions n σ s` is replaced by an `(n + 1)`-ary graph relation symbol `graphRel f` on `appendOneSort σ s`, yielding a purely relational language (`isRelational_relationalize`) whose models of `L.functionGraphTheory` stand in canonical bijection (`relationalizeModelEquiv`) with `L`-structures on the same carrier family via `relationalizeStructure` and `unrelationalizeStructure`.

**Main declarations**

- `FirstOrder.MSLanguage.appendOneSort`, `FirstOrder.MSLanguage.snocDepTuple`, `FirstOrder.MSLanguage.initDepTuple`, `FirstOrder.MSLanguage.lastDepTuple`: dependent sort-profile and tuple append/projection combinators for `(n + 1)`-ary function graphs.
- `FirstOrder.MSLanguage.FunctionGraphSymbol`, `FirstOrder.MSLanguage.relationalize`, `FirstOrder.MSLanguage.isRelational_relationalize`, `FirstOrder.MSLanguage.origRel`, `FirstOrder.MSLanguage.graphRel`: relationalized multi-sorted language and relation symbol constructors.
- `FirstOrder.MSLanguage.relationalizeStructure`, `FirstOrder.MSLanguage.functionGraphAxiom`, `FirstOrder.MSLanguage.functionGraphTheory`, `FirstOrder.MSLanguage.models_functionGraphTheory_relationalizeStructure`, `FirstOrder.MSLanguage.unrelationalizeStructure`, `FirstOrder.MSLanguage.relationalizeModelEquiv`: canonical relationalized structure, function-graph totality and single-valuedness axioms, structure reconstruction, and canonical model bijection.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Multi-Sorted Formula and Theory Relationalization

`PaperLib.ModelTheory.MultiSorted.Relationalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Relationalization.lean) · 25 public theorems · 9 definitions · 653 lines

This module develops the recursive **term-graph** (`termGraphFormula`) and **formula/theory relationalization** (`toRelationalFormula`, `MSTheory.relationalize`) translations from any multi-sorted first-order language `L : MSLanguage S` into its purely relational counterpart `L.relationalize` over an arbitrary sort type `S : Type w` (allowing empty sort carriers unconditionally). Satisfaction of `toRelationalFormula φ` in `relationalizeStructure L M` coincides with satisfaction of `φ` in `M` (`realize_toRelationalFormula`), every bounded `L.relationalize`-formula is `L.functionGraphTheory`-equivalent to `toRelationalFormula φ` for some bounded `L`-formula `φ` (`exists_toRelationalFormula_iff`), theory satisfaction transfers via `models_relationalizeStructure_iff`, and elementary embeddings, parameter-definable sets, `dcl`, and `acl` coincide identically.

**Main declarations**

- `FirstOrder.MSLanguage.termGraphFormula`, `FirstOrder.MSLanguage.realize_termGraphFormula`, `FirstOrder.MSLanguage.toRelationalFormula`, `FirstOrder.MSLanguage.realize_toRelationalFormula`, `FirstOrder.MSLanguage.exists_toRelationalFormula_iff`: recursive term-graph and bounded-formula relationalization and bidirectional semantic equivalence modulo `L.functionGraphTheory`.
- `FirstOrder.MSLanguage.MSTheory.relationalize`, `FirstOrder.MSLanguage.models_relationalizeStructure_iff`, `FirstOrder.MSLanguage.elementaryEmbeddingEquivRelationalize`, `FirstOrder.MSLanguage.msDefinable_relationalize_iff`, `FirstOrder.MSLanguage.msDefinable₁_relationalize_iff`, `FirstOrder.MSLanguage.dcl_relationalize_eq`, `FirstOrder.MSLanguage.acl_relationalize_eq`: relationalized theories and invariance of elementary embeddings, definable sets, `dcl`, and `acl`.
- `FirstOrder.MSLanguage.exists_nontrivial_models_relationalize`, `FirstOrder.MSLanguage.exists_nontrivial_not_models_functionGraphTheory`: positive and negative witnesses on nontrivial sort and structure carriers.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Multi-Sorted Robinson Joint Consistency and Binary Craig Interpolation

`PaperLib.ModelTheory.MultiSorted.RobinsonConsistency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/RobinsonConsistency.lean) · 8 public theorems · 2 definitions · 579 lines

This module proves the binary multi-sorted **Robinson Joint Consistency Theorem** and the binary multi-sorted **Craig Interpolation Theorem** in both their sort-restricted (`S₁`/`S₂`/`S₁ ∩ S₂`-flat) and full all-sorts (`Set.univ`, i.e., every `L₀`-sentence) formulations, allowing empty sort carriers and empty structures, together with the symmetric inconsistent-pair interpolation form.

**Main declarations**

- `FirstOrder.MSLanguage.Sublanguage.exists_joint_expansion_flat`, `FirstOrder.MSLanguage.Sublanguage.exists_joint_expansion`: amalgamates a model `M₁` of `L₁` and a model `M₂` of `L₂` agreeing on `(S₁ ∩ S₂)`-flat (respectively all) sentences of `L₁ ⊓ L₂` into a single `(L₁ ⊔ L₂)`-structure satisfying the `S₁`-flat `L₁`-theory of `M₁` and `S₂`-flat `L₂`-theory of `M₂` (respectively full `L₁`- and `L₂`-theories).
- `FirstOrder.MSLanguage.Sublanguage.robinson_joint_consistency_flat`, `FirstOrder.MSLanguage.Sublanguage.robinson_joint_consistency`: binary multi-sorted Robinson Joint Consistency Theorem over `L₁ ⊓ L₂`.
- `FirstOrder.MSLanguage.Sublanguage.craig_interpolation_flat`, `FirstOrder.MSLanguage.Sublanguage.craig_interpolation`, `FirstOrder.MSLanguage.Sublanguage.craig_interpolation_inconsistent`: binary multi-sorted Craig Interpolation Theorem (sort-tracked `(S₁ ∩ S₂)`-flat, all-sorts, and symmetric inconsistent-pair forms).

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Manzano 1996, *Extensions of first order logic*; [Robinson 1956](https://doi.org/10.1016/s1385-7258(56)50008-x), *A Result on Consistency and its Application to the Theory of Definition*; [Craig 1957](https://doi.org/10.2307/2963594), *Three uses of the Herbrand-Gentzen theorem in relating model theory and proof theory*; [Feferman 1974](https://doi.org/10.1090/pspum/025/0406772), *Applications of many-sorted interpolation theorems*


### De Morgan Fragment Duality and Elementary Sandwich Steps

`PaperLib.ModelTheory.MultiSorted.SandwichStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/SandwichStep.lean) · 14 public theorems · 1 definitions · 774 lines

This module establishes De Morgan negation duality between universal and existential multi-sorted bounded formulas (including over empty sort carriers), closure of existential and universal fragments under variable relabelings and constant-variable bijections, existential-reflecting model extensions for models of the $\forall\exists$-consequences of a theory, and the elementary sandwich compactness step embedding `(M₂, a₂)` into an elementary extension of `(M₁, a₁)` whenever existential formulas reflect from `(M₂, a₂)` to `(M₁, a₁)`.

**Main declarations**

- `FirstOrder.MSLanguage.MSBoundedFormula.IsUniversal.exists_isExistential_not`, `FirstOrder.MSLanguage.MSBoundedFormula.IsExistential.exists_isUniversal_not`: De Morgan negation duality between universal and existential multi-sorted bounded formulas.
- `FirstOrder.MSLanguage.exists_model_reflecting_existential`: embedding any model of the $\forall\exists$-consequences of `T` into a model of `T` that reflects existential formulas.
- `FirstOrder.MSLanguage.exists_embedding_into_elementary_extension_of_existential_le`, `FirstOrder.MSLanguage.exists_elementary_sandwich_step`: existential-reflection elementary sandwich lemmas.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Single-Sorted Equivalence: Languages, Structures, Morphisms, and Syntax

`PaperLib.ModelTheory.MultiSorted.SingleSortedEquiv.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/SingleSortedEquiv/Basic.lean) · 25 public theorems · 25 definitions · 622 lines

This module establishes the canonical equivalence over the singleton sort type `Unit` between multi-sorted languages (`MSLanguage Unit`), structures (`MSStructure`), morphisms (`Hom`, `Embedding`, `Equiv`, `ElementaryEmbedding`), substructures, de Bruijn variables, terms, bounded formulas, formulas, sentences, theories, and Tarski satisfaction, and the corresponding single-sorted `FirstOrder.Language` objects.

**Main declarations**

- `FirstOrder.MSLanguage.ofSingleSorted`, `FirstOrder.MSLanguage.toSingleSorted`, `FirstOrder.MSLanguage.equivSingleSorted`, `FirstOrder.MSLanguage.lequivOfSingleSorted`: canonical equivalences between `MSLanguage Unit` and `FirstOrder.Language`.
- `FirstOrder.MSLanguage.MSStructure.ofSingleSorted`, `FirstOrder.MSLanguage.MSStructure.toSingleSorted`, `FirstOrder.MSLanguage.MSStructure.equivSingleSorted`, `FirstOrder.MSLanguage.instMSStructureOfSingleSorted`: structure correspondence over `Unit`.
- `FirstOrder.MSLanguage.Hom.equivSingleSorted`, `FirstOrder.MSLanguage.Embedding.equivSingleSorted`, `FirstOrder.MSLanguage.Equiv.equivSingleSorted`, `FirstOrder.MSLanguage.Substructure.equivSingleSorted`, `FirstOrder.MSLanguage.ElementaryEmbedding.equivSingleSorted`: morphism and substructure equivalences.
- `FirstOrder.MSLanguage.BVar.replicateEquivFin`, `FirstOrder.MSLanguage.MSTerm.equivSingleSortedVar`, `FirstOrder.MSLanguage.MSTerm.equivSingleSorted`, `FirstOrder.MSLanguage.MSTerm.realize_equivSingleSorted`, `FirstOrder.MSLanguage.MSBoundedFormula.equivSingleSorted`, `FirstOrder.MSLanguage.MSBoundedFormula.realize_equivSingleSorted`, `FirstOrder.MSLanguage.MSFormula.equivSingleSorted`, `FirstOrder.MSLanguage.MSFormula.realize_equivSingleSorted`, `FirstOrder.MSLanguage.MSSentence.equivSingleSorted`, `FirstOrder.MSLanguage.MSSentence.realize_equivSingleSorted`, `FirstOrder.MSLanguage.MSTheory.equivSingleSorted`, `FirstOrder.MSLanguage.MSTheory.models_equivSingleSorted`: syntax and Tarski satisfaction equivalences.

**Sources**: Manzano 1996, *Extensions of first order logic*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Wang 1952](https://doi.org/10.2307/2266241), *Logic of many-sorted theories*


### Single-Sorted Equivalence: Language Maps, Substructures, and Syntactic Fragments

`PaperLib.ModelTheory.MultiSorted.SingleSortedEquiv.Substructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/SingleSortedEquiv/Substructure.lean) · 41 public theorems · 4 definitions · 639 lines

This module establishes the single-sorted equivalences over `Unit` for language morphisms, language equivalences, expansion compatibility, substructure and elementary-substructure order isomorphisms, and syntactic formula fragments (atomic, quantifier-free, positive existential, positive, existential, and universal).

**Main declarations**

- `FirstOrder.MSLanguage.LHom.equivSingleSorted`, `FirstOrder.MSLanguage.LEquiv.equivSingleSorted`, `FirstOrder.MSLanguage.LHom.isExpansionOn_equivSingleSorted_iff`: equivalences on language morphisms, language equivalences, and expansion compatibility over `Unit`.
- `FirstOrder.MSLanguage.Substructure.equivSingleSortedOrderIso`, `FirstOrder.MSLanguage.Substructure.isElementary_equivSingleSorted_iff`, `FirstOrder.MSLanguage.ElementarySubstructure.equivSingleSorted`: substructure and elementary substructure order-isomorphism bridges.
- `FirstOrder.MSLanguage.MSBoundedFormula.isAtomic_equivSingleSorted_iff`, `FirstOrder.MSLanguage.MSBoundedFormula.isQF_equivSingleSorted_iff`, `FirstOrder.MSLanguage.MSBoundedFormula.isPositiveExistential_equivSingleSorted_iff`, `FirstOrder.MSLanguage.MSBoundedFormula.isPositive_equivSingleSorted_iff`, `FirstOrder.MSLanguage.MSBoundedFormula.isExistential_of_equivSingleSorted`, `FirstOrder.MSLanguage.MSBoundedFormula.isUniversal_of_equivSingleSorted`: syntactic fragment correspondence.

**Sources**: Manzano 1996, *Extensions of first order logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Single-Sorted Equivalence: Constant Expansions and Stone Spaces of Complete Types

`PaperLib.ModelTheory.MultiSorted.SingleSortedEquiv.Types` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/SingleSortedEquiv/Types.lean) · 38 public theorems · 3 definitions · 804 lines

This module establishes the canonical equivalence over `Unit` between constant expansions `(MSLanguage.ofSingleSorted L₀)[[fun _ : Unit ↦ α]]` and `MSLanguage.ofSingleSorted (L₀[[α]])`, naturality of single-sorted syntax equivalences along language homomorphisms, satisfiability transfer for nonempty parameter sets `α` (together with an empty-`α` sharpness obstruction), realized-type preservation, and the Stone-space homeomorphism between multi-sorted complete types and Mathlib's `FirstOrder.Language.Theory.CompleteType`.

**Main definitions**

- `PaperLib.FirstOrder.MSLanguage.withConstantsLEquivSingleSorted`: canonical language equivalence `(MSLanguage.ofSingleSorted L₀)[[fun _ : Unit ↦ α]] ≃ᴸ MSLanguage.ofSingleSorted (L₀[[α]])`.
- `PaperLib.FirstOrder.MSLanguage.withConstantsSentenceEquivSingleSorted`: sentence equivalence between `(MSLanguage.ofSingleSorted L₀)[[fun _ : Unit ↦ α]]` and `L₀[[α]]`.
- `PaperLib.FirstOrder.MSLanguage.MSTheory.CompleteType.homeomorphSingleSorted`: Stone-space homeomorphism `T.CompleteType (fun _ : Unit ↦ α) ≃ₜ (MSTheory.equivSingleSorted T).CompleteType α` for `[Nonempty α]`.

**Main results**

- `PaperLib.FirstOrder.MSLanguage.MSSentence.equivSingleSorted_onSentence_equivSingleSorted`: naturality of `MSSentence.equivSingleSorted` along arbitrary single-sorted language morphisms `ψ : L₀ →ᴸ L₁`.
- `PaperLib.FirstOrder.MSLanguage.withConstantsLEquivSingleSorted_comp_lhomWithConstants`, `PaperLib.FirstOrder.MSLanguage.withConstantsLEquivSingleSorted_symm_comp_lhomWithConstants`, `PaperLib.FirstOrder.MSLanguage.withConstantsSentenceEquivSingleSorted_lhomWithConstants`, `PaperLib.FirstOrder.MSLanguage.withConstantsSentenceEquivSingleSorted_symm_lhomWithConstants`: compatibility of the constant-expansion equivalences with canonical constant inclusions.
- `PaperLib.FirstOrder.MSLanguage.withConstants_isSatisfiable_iff`, `PaperLib.FirstOrder.MSLanguage.exists_isSatisfiable_not_singleSorted_of_isEmpty`: satisfiability transfer for nonempty `α` and sharpness failure when `α` is empty.
- `PaperLib.FirstOrder.MSLanguage.MSTheory.CompleteType.mem_homeomorphSingleSorted_iff`, `PaperLib.FirstOrder.MSLanguage.MSTheory.CompleteType.mem_homeomorphSingleSorted_symm_iff`, `PaperLib.FirstOrder.MSLanguage.MSTheory.CompleteType.homeomorphSingleSorted_typeOf`, `PaperLib.FirstOrder.MSLanguage.MSTheory.CompleteType.nonempty_iff_singleSorted`, `PaperLib.FirstOrder.MSLanguage.MSTheory.CompleteType.exists_nonempty_and_isEmpty_singleSorted`: membership, realized-type, and Stone-space correspondence for `homeomorphSingleSorted`, together with nonemptiness sharpness when `α` is empty.

**Sources**: Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Han & van Doorn 2020](https://doi.org/10.1145/3372885.3373826), *A formal proof of the independence of the continuum hypothesis*


### Sequence-Stratified Multi-Sorted Theories, Turing Reductions, and Limit Arches

`PaperLib.ModelTheory.MultiSorted.StratifiedTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/StratifiedTheory.lean) · 29 public theorems · 15 definitions · 999 lines

This module develops sequence-stratified theories, fragment-restricted deductive closures over stratifications, Gödel-coded Turing reducibility and equivalence on multi-sorted sentence sets and uniform index-sentence pairs, and limit-arch lifting theorems over multi-sorted contexts.

**Main declarations**

- `FirstOrder.MSLanguage.TheoryTuringReducible`, `FirstOrder.MSLanguage.TheoryTuringEquiv`, `FirstOrder.MSLanguage.godelPairSet`, `FirstOrder.MSLanguage.computablePred_godelPairSet_iff`: Turing reducibility and equivalence of multi-sorted sentence sets via Gödel code oracles, and Gödel coding of sentence-index pairs.
- `FirstOrder.MSLanguage.MSTheory.stratifiedAxiomsAt`, `FirstOrder.MSLanguage.MSTheory.stratifiedAt`, `FirstOrder.MSLanguage.MSTheory.stratifiedGt`, `FirstOrder.MSLanguage.MSTheory.stratifiedEventual`, `FirstOrder.MSLanguage.MSTheory.stratifiedUniform`, `FirstOrder.MSLanguage.MSTheory.stratifiedFragmentAt`, `FirstOrder.MSLanguage.MSTheory.stratifiedFragmentGt`, `FirstOrder.MSLanguage.MSTheory.stratifiedFragmentEventual`, `FirstOrder.MSLanguage.MSTheory.stratifiedFragmentUniform`: limit, tail-intersection, eventual, and uniform theories stratified by a sequence `ρ : ℕ → L.MSSentence`.
- `FirstOrder.MSLanguage.MSTheory.existsUnique_stratifiedAt_of_models`, `FirstOrder.MSLanguage.MSTheory.models_stratifiedEventual_iff`, `FirstOrder.MSLanguage.MSTheory.consequencesNonempty_eq_stratifiedAt_zero_inter_gt_zero`, `FirstOrder.MSLanguage.MSTheory.fragmentConsequences_union_of_equiv_neg`: unique stratification fiber of every model, characterization of models of the eventual theory, decomposition into fiber zero and positive tail, and fragment-closure commutation with adjoined axiom sets.
- `FirstOrder.MSLanguage.MSArch.liftedTheory`, `FirstOrder.MSLanguage.MSArch.stratifiedZeroBridge`, `FirstOrder.MSLanguage.MSArch.stratifiedAt_eq_liftedTheory`, `FirstOrder.MSLanguage.MSArch.stratifiedFragmentGt_eq_liftedTheory`, `FirstOrder.MSLanguage.MSArch.stratifiedFragmentEventual_eq_liftedTheory`: limit-arch lifted theories and commutation of stratification operations across arches.

**Sources**: [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*


### Multi-Sorted Syntactic Sentence Fragments, Contexts, and Translations

`PaperLib.ModelTheory.MultiSorted.SyntacticFragment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/SyntacticFragment.lean) · 83 public theorems · 35 definitions · 1,443 lines

This module develops syntactic sentence fragments, bounded-quantifier prenex hierarchies, nonempty-sort deductive closures, relative completeness, contexts, translations, bitranslations, and unconditional Gödel-coded many-one reductions over arbitrary multi-sorted first-order languages (`FirstOrder.MSLanguage`).

**Main declarations**

- `FirstOrder.MSLanguage.nonemptySortAxioms`, `FirstOrder.MSLanguage.MSTheory.isSatisfiableNonempty_iff_isFinitelySatisfiableNonempty`, `FirstOrder.MSLanguage.MSTheory.modelsNonempty_iff_exists_finset`: nonempty-sort compactness for multi-sorted theories and semantic consequence.
- `FirstOrder.MSLanguage.MSStruct`, `FirstOrder.MSLanguage.MSFragment`, `FirstOrder.MSLanguage.MSFragment.closure`, `FirstOrder.MSLanguage.MSFragment.boolClosure`, `FirstOrder.MSLanguage.MSFragment.existential`, `FirstOrder.MSLanguage.MSFragment.existentialBounded`, `FirstOrder.MSLanguage.MSFragment.universal`, `FirstOrder.MSLanguage.MSFragment.universalBounded`: bundled nonempty-sort structures, syntactic fragments, boolean closures, and existential/universal bounded-quantifier hierarchies.
- `FirstOrder.MSLanguage.MSTheory.consequencesNonempty`, `FirstOrder.MSLanguage.MSTheory.fragmentConsequences`, `FirstOrder.MSLanguage.MSTheory.exists_msStruct_fragmentTheory_eq_iff_prime`, `FirstOrder.MSLanguage.MSTheory.exists_msStruct_fragmentTheory_subset`: deductive closure on nonempty-sort models, relative completeness characterization, and fragment model-extension lemma.
- `FirstOrder.MSLanguage.MSFragTheory`, `FirstOrder.MSLanguage.MSFragTheory.IsTranslation`, `FirstOrder.MSLanguage.MSFragTheory.IsBitranslation`, `FirstOrder.MSLanguage.godelSet`, `FirstOrder.MSLanguage.TheoryManyOneReducible`, `FirstOrder.MSLanguage.TheoryManyOneEquiv`, `FirstOrder.MSLanguage.MSFragTheory.IsTranslation.theoryManyOneReducible`, `FirstOrder.MSLanguage.MSFragTheory.IsBitranslation.theoryManyOneEquiv`: contexts, translations, bitranslations, Gödel code sets, and unconditional many-one reduction transfer.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Soare 1987](https://doi.org/10.1007/978-3-662-02460-7), *Recursively enumerable sets and degrees*; [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Multi-Sorted First-Order Syntax, Tarski Semantics, and Complete Theories

`PaperLib.ModelTheory.MultiSorted.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/Syntax.lean) · 59 public theorems · 36 definitions · 744 lines

This module develops intrinsically typed de Bruijn bound variables, multi-sorted first-order terms, bounded formulas, formulas, sentences, and theories over an arbitrary sort type `S : Type w`, together with Tarski satisfaction, semantic consequence, complete theories of structures, and preservation of satisfaction under variable mappings, term substitutions, language expansions, and structure isomorphisms (allowing empty sort carriers throughout).

**Main declarations**

- `FirstOrder.MSLanguage.BVar`, `FirstOrder.MSLanguage.IndexedVar`, `FirstOrder.MSLanguage.MSTerm`, `FirstOrder.MSLanguage.MSBoundedFormula`, `FirstOrder.MSLanguage.MSFormula`, `FirstOrder.MSLanguage.MSSentence`, `FirstOrder.MSLanguage.MSTheory`: typed bound variables, indexed variable families, terms, bounded formulas, formulas, sentences, and theories.
- `FirstOrder.MSLanguage.LHom.onTerm`, `FirstOrder.MSLanguage.LHom.onBoundedFormula`, `FirstOrder.MSLanguage.LHom.onSentence`, `FirstOrder.MSLanguage.LHom.onTheory`, `FirstOrder.MSLanguage.LEquiv.onSentence`: syntactic translations along language morphisms and equivalences.
- `FirstOrder.MSLanguage.MSTerm.realize`, `FirstOrder.MSLanguage.MSBoundedFormula.Realize`, `FirstOrder.MSLanguage.MSFormula.Realize`, `FirstOrder.MSLanguage.MSSentence.Realize`, `FirstOrder.MSLanguage.MSTheory.Models`, `FirstOrder.MSLanguage.MSTheory.ModelsBoundedFormula`, `FirstOrder.MSLanguage.completeTheory`, `FirstOrder.MSLanguage.MSTheory.IsSatisfiable`, `FirstOrder.MSLanguage.MSTheory.IsFinitelySatisfiable`, `FirstOrder.MSLanguage.MSTheory.IsComplete`: term evaluation, Tarski satisfaction, semantic consequence, complete theories of structures, satisfiability, and completeness.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Manzano 1996, *Extensions of first order logic*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [Han & van Doorn 2020](https://doi.org/10.1145/3372885.3373826), *A formal proof of the independence of the continuum hypothesis*


### Multi-Sorted Constant Expansions and Variable-Constant Bijections

`PaperLib.ModelTheory.MultiSorted.WithConstants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/MultiSorted/WithConstants.lean) · 23 public theorems · 18 definitions · 514 lines

This module constructs multi-sorted constant languages `constantsOn α`, constant expansions `L[[α]]` (`withConstants`), canonical inclusion morphisms `lhomWithConstants`, and expanded structures `MSStructure.withConstants`, together with the syntactic variable-constant bijections for multi-sorted terms, bounded formulas, formulas, and sentences and their satisfaction equivalences.

**Main declarations**

- `FirstOrder.MSLanguage.constantsOn`, `FirstOrder.MSLanguage.withConstants` (`L[[α]]`), `FirstOrder.MSLanguage.lhomWithConstants`, `FirstOrder.MSLanguage.con`, `FirstOrder.MSLanguage.conTerm`, `FirstOrder.MSLanguage.MSStructure.withConstants`: expansion of a multi-sorted language by sort-indexed constants, canonical inclusion, and structure expansions.
- `FirstOrder.MSLanguage.MSTerm.constantsVarsEquiv`, `FirstOrder.MSLanguage.MSBoundedFormula.constantsVarsEquiv`, `FirstOrder.MSLanguage.MSFormula.constantsVarsEquiv`, `FirstOrder.MSLanguage.MSSentence.constantsVarsEquiv`: variable-constant bijections and satisfaction preservation (`realize_constantsVarsEquiv`).

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


