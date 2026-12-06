# Interpretation

Area `PaperLib.ModelTheory.Interpretation` of DeepMind's PaperLib: 30 modules, 1,140 public theorems, 427 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CoordinateInterpretation` | 39 | Coordinate Interpretations, Variable Relabeling, and Iterated Quantifiers |
| `DefinitionalEquivalence/Basic` | 58 | Definitional Extensions, Equivalence, and Induced Model Translations |
| `DefinitionalEquivalence/EffectiveTranslation` | 2 | Computable Translation of First-Order Sentences Along Syntactic Interpretations |
| `DefinitionalEquivalence/Equivalence` | 9 | Transitivity and Semantic Invariants of Definitional Equivalence |
| `DefinitionalEquivalence/FiniteSignature` | 20 | Definitional Equivalence Over Finite Signatures: Complexity Invariance and Witnesses |
| `DefinitionalEquivalence/SubtheoryReduction` | 9 | Finite-Signature Subtheory Reduction Under Definitional Equivalence |
| `FullMorleyization` | 38 | Full First-Order Morleyization and Exact Model Reconstruction |
| `HodgesCodingGraph` | 65 | Hodges's Structure-Coding Graph and Bipartite Parity |
| `HodgesGadgetGraph` | 30 | Hodges's Gadget Vertices and First-Order Graph Formulas |
| `HodgesGraphRecovery` | 27 | Hodges Structure-to-Graph Coding Recovery and Interpretability |
| `InterpretationBridges` | 66 | Coordinate and Syntactic Interpretation Bridges |
| `InterpretationComposition` | 53 | Composition of Interpretations, Multi-Dimensional Syntax, and Reduct Pullbacks |
| `ParameterLiftTransitivity` | 76 | Parameter Lifting, Composition, and Transitivity of Interpretations |
| `ParameterizedInterpretation` | 64 | Parameterized First-Order Interpretations and Recursive Formula Translation |
| `PiecewiseCoding` | 4 | Primitive-Recursive Translation Coding for Piecewise Interpretations |
| `PiecewiseComplexity` | 7 | Complexity of Piecewise Interpretability and Essential Undecidability |
| `PiecewiseCore` | 70 | Piecewise Multi-Dimensional Interpretations: Core Semantics and Validity |
| `PiecewiseInfimum` | 14 | Disjoint Sum with Marker Proposition and Infimum of First-Order Theories |
| `PiecewiseInterpretation` | 49 | Piecewise Multi-Dimensional Interpretations: Translation, Bridges, and Theory Interpretability |
| `PiecewiseRaw` | 43 | Raw Finitary Coding of Piecewise Interpretations |
| `PiecewiseTheory` | 6 | Composition and Transitivity for Piecewise Multi-Dimensional Interpretations |
| `PiecewiseValidityCoding` | 3 | Primitive-Recursive Compilation of Piecewise Validity Theories |
| `PrenexHierarchy` | 91 | Prenex Hierarchy, Negation Duality, and Semantic Prenex Fragments |
| `RelationalComplexity` | 35 | Relational Complexity, Relation Erasure, and Sharp Prenex Transfer |
| `Relativization` | 27 | Definable Relativization, Vaught's Omitting-Types Lifting, and Spectrum Monotonicity |
| `SyntacticComplexity` | 20 | Interpretation Complexity and Prenex Hierarchy Transfer |
| `SyntacticInterpretation` | 82 | Syntactic Interpretations, Quotient Structures, and Formula Reduction |
| `SyntaxCodeMaps` | 25 | Primitive-Recursive Syntax-Code Combinators for Piecewise Interpretations |
| `VertexCodedGraph` | 34 | Hodges's Vertex-Coded Graph and Atomic Recovery Formulas |
| `WeakMonadic` | 74 | Weak Monadic Second-Order Logic and Monoid Unit Interpretations |

### Coordinate Interpretations, Variable Relabeling, and Iterated Quantifiers

`PaperLib.ModelTheory.Interpretation.CoordinateInterpretation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/CoordinateInterpretation.lean) · 39 public theorems · 7 definitions · 414 lines

This module formalizes $d$-dimensional coordinate interpretations and $\Delta$-to-$\Delta'$ formula pullbacks (`FirstOrder.Language.CoordinateInterpretation`), variable relabeling (`FirstOrder.Language.BoundedFormula.relabelVars`), closure of positive Boolean $L$-fragments under finite list conjunctions (`FirstOrder.Language.BoundedFormula.listInf_mem_of_isFragment`), and closure of the semantic prenex fragments `FirstOrder.Language.BoundedFormula.sigmaFragment` and `FirstOrder.Language.BoundedFormula.piFragment` under Mathlib's iterated block quantifiers `FirstOrder.Language.BoundedFormula.exs` and `FirstOrder.Language.BoundedFormula.alls`.

**Main declarations**

- `FirstOrder.Language.CoordinateInterpretation`, `FirstOrder.Language.CoordinateInterpretation.IsSurjectiveOnDomain`, `FirstOrder.Language.CoordinateInterpretation.kernelSetoid`, `FirstOrder.Language.CoordinateInterpretation.quotientEquiv`, `FirstOrder.Language.CoordinateInterpretation.IsDeltaToDeltaInterpretation`, `FirstOrder.Language.CoordinateInterpretation.id`: coordinate interpretations, quotient bijections, and $\Delta$-to-$\Delta'$ formula pullbacks.
- `FirstOrder.Language.BoundedFormula.relabelVars`: variable relabeling of $0$-bound-arity bounded formulas into arbitrary bound arity.
- `FirstOrder.Language.BoundedFormula.listInf_mem_of_isFragment`, `FirstOrder.Language.BoundedFormula.exs_mem_sigmaFragment_succ`, `FirstOrder.Language.BoundedFormula.alls_mem_piFragment_succ`: closure of positive Boolean fragments under finite list conjunctions and of semantic $\Sigma_{n+1}$ and $\Pi_{n+1}$ fragments under iterated block quantifiers.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Definitional Extensions, Equivalence, and Induced Model Translations

`PaperLib.ModelTheory.Interpretation.DefinitionalEquivalence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/DefinitionalEquivalence/Basic.lean) · 58 public theorems · 14 definitions · 925 lines

This module formalizes definitional extensions (`PaperLib.FirstOrder.Language.Theory.IsDefinitionalExtension`) and definitional equivalence (`PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent`) of first-order theories across arbitrary signature universes, together with canonical symbol-graph formulas, parameter-free universal closures, existence--uniqueness sentences, proof-theoretic conservativity, induced `SyntacticInterpretation`s, formula/sentence translations, and carrier-preserving model translations with exact round-trip recovery.

**Main definitions**

- `PaperLib.FirstOrder.Language.funGraphFormula`, `PaperLib.FirstOrder.Language.relDefFormula`, `PaperLib.FirstOrder.Language.univCloseFin`, `PaperLib.FirstOrder.Language.univCloseFinAddOne`, `PaperLib.FirstOrder.Language.existsUniqueSentence`: canonical graph formulas, universal closures, and existence--uniqueness sentences.
- `PaperLib.FirstOrder.Language.Theory.IsDefinitionalExtension`, `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent`: definitional extensions and de Bouvère definitional equivalence (synonymy) via common definitional extensions.
- `PaperLib.FirstOrder.Language.Theory.mkDefinitionalInterp`, `PaperLib.FirstOrder.Language.Theory.definitionalInterp`, `PaperLib.FirstOrder.Language.Theory.translatedFormula`, `PaperLib.FirstOrder.Language.Theory.translatedSentence`, `PaperLib.FirstOrder.Language.Theory.translatedStructure`: induced syntactic interpretations, formula/sentence translations, and carrier-preserving translated structures.

**Main results**

- `PaperLib.FirstOrder.Language.Theory.IsDefinitionalExtension.refl`, `PaperLib.FirstOrder.Language.Theory.IsDefinitionalExtension.models_onSentence_iff`, `PaperLib.FirstOrder.Language.Theory.IsDefinitionalExtension.provable_onSentence_iff`: reflexivity and semantic/proof-theoretic conservativity of definitional extensions.
- `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.refl`, `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.symm`: reflexivity and symmetry of definitional equivalence.
- `PaperLib.FirstOrder.Language.Theory.models_translatedSentence_iff`, `PaperLib.FirstOrder.Language.Theory.definitionalInterp_interprets`, `PaperLib.FirstOrder.Language.Theory.realize_translatedFormula_iff`, `PaperLib.FirstOrder.Language.Theory.translatedStructure_models`, `PaperLib.FirstOrder.Language.Theory.translatedStructure_roundTrip`: entailment preservation, satisfaction preservation, model translation, and exact round-trip recovery.

**Literature-linked results**

- *theorem, exact match* — Semantic and proof-theoretic conservativity of definitional extensions, formula-satisfaction preservation, and exact round-trip recovery of translated structures under definitional equivalence. (8 declarations; de Bouvère 1965; Pinter 1978; Hodges 1993; Pynko 1999)

**Sources**: [de Bouvère 1965](https://doi.org/10.1016/s1385-7258(65)50063-9), *Logical Synonymity*; [Pinter 1978](https://doi.org/10.1002/malq.19780243102), *Properties Preserved under Definitional Equivalence and Interpretations*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Andréka, Madarász & Németi 2005](https://doi.org/10.1002/malq.200410051), *Mutual definability does not imply definitional equivalence, a simple example*; [Pynko 1999](https://doi.org/10.1016/s0168-0072(98)00058-x), *Definitional equivalence and algebraizability of generalized logical systems*; Hodges 1997, *A Shorter Model Theory*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Computable Translation of First-Order Sentences Along Syntactic Interpretations

`PaperLib.ModelTheory.Interpretation.DefinitionalEquivalence.EffectiveTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/DefinitionalEquivalence/EffectiveTranslation.lean) · 2 public theorems · 15 definitions · 1,030 lines

This module constructs primitive recursive code translations for variable relabeling (`relabelTermCode`, `relabelFormulaCode`), existential term-graph expansion (`interpTermCode`), and polarity-indexed bounded-formula translation (`interpTable`), proving:

- `PaperLib.FirstOrder.Language.SyntacticInterpretation.computable_encode_translateSentence`: for any `I : L₂.SyntacticInterpretation L₁` between computable languages whose symbol-defining formulas are given by primitive recursive lookup tables `gf, gr : ℕ → ℕ → ℕ`, the sentence pullback `σ ↦ I.translateSentence σ` is computably realizable on Gödel codes.
- `PaperLib.FirstOrder.Language.SyntacticInterpretation`: `computable_encode_translateSentence_of_finite`: whenever `L₁` has finite function and relation signatures (`[Finite (Σ n, L₁.Functions n)]` and `[Finite (Σ n, L₁.Relations n)]`), such primitive recursive lookup tables always exist via finite association lists (`assocLookup`), so every syntactic interpretation out of `L₁` induces a computable translation of Gödel sentence codes.

**Main results**

- `PaperLib.FirstOrder.Language.SyntacticInterpretation.computable_encode_translateSentence`: computable Gödel-code realization of `I.translateSentence` from primitive recursive symbol tables.
- `PaperLib.FirstOrder.Language.SyntacticInterpretation`: `computable_encode_translateSentence_of_finite`: unconditional computable Gödel-code sentence translation for finite signatures.

**Literature-linked results**

- *theorem, close match* — Computability of Gödel-coded sentence translation along syntactic interpretations with primitive-recursive symbol tables, and unconditionally over finite signatures. (2 declarations; Tarski, Mostowski & Robinson 1953; de Bouvère 1965; Hodges 1993; Enderton 2001)

**Sources**: [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [de Bouvère 1965](https://doi.org/10.1016/s1385-7258(65)50063-9), *Logical Synonymity*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*


### Transitivity and Semantic Invariants of Definitional Equivalence

`PaperLib.ModelTheory.Interpretation.DefinitionalEquivalence.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/DefinitionalEquivalence/Equivalence.lean) · 9 public theorems · 2 definitions · 619 lines

This module proves the general bitranslation sum-extension criterion (`PaperLib.FirstOrder.Language.Theory.sumExtension_of_bitranslation`), composition of full-domain syntactic interpretations (`PaperLib.FirstOrder.Language.Theory.composeDefinitionalInterp`), universe-clean transitivity of `Theory.AreDefinitionallyEquivalent` (`PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.trans`), and foundational invariants under definitional equivalence across arbitrary signature universes (`isSatisfiable_iff`, `isComplete_iff`, `exists_fun_def`, `exists_translatedStructure_and_interp`).

**Main definitions**

- `PaperLib.FirstOrder.Language.Theory.composeDefinitionalInterp`: composition of full-domain identity-equality syntactic interpretations.

**Main results**

- `PaperLib.FirstOrder.Language.Theory.sumExtension_of_bitranslation`: constructs a common definitional extension inside `L₁.sum L₂` from a compatible bitranslation pair `(I₁₂, I₂₁)`.
- `PaperLib.FirstOrder.Language.Theory.composeDefinitionalInterp_interprets`: soundness of composite interpretations along `_root_.id`.
- `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.trans`: transitivity of definitional equivalence across arbitrary signature universes.
- `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.exists_fun_def`, `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.isSatisfiable_iff`, `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.isComplete_iff`, and `AreDefinitionallyEquivalent.exists_translatedStructure_and_interp`: semantic invariance of function definability, uniform model expansion, satisfiability, and completeness.

**Literature-linked results**

- *theorem, exact match* — Disjoint-sum bitranslation characterization, transitivity of definitional equivalence, and invariance of satisfiability and completeness. (7 declarations; de Bouvère 1965; Pinter 1978; Pynko 1999; Andréka, Madarász & Németi 2005)

**Sources**: [de Bouvère 1965](https://doi.org/10.1016/s1385-7258(65)50063-9), *Logical Synonymity*; [Pinter 1978](https://doi.org/10.1002/malq.19780243102), *Properties Preserved under Definitional Equivalence and Interpretations*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Pynko 1999](https://doi.org/10.1016/s0168-0072(98)00058-x), *Definitional equivalence and algebraizability of generalized logical systems*; [Andréka, Madarász & Németi 2005](https://doi.org/10.1002/malq.200410051), *Mutual definability does not imply definitional equivalence, a simple example*; Hodges 1997, *A Shorter Model Theory*


### Definitional Equivalence Over Finite Signatures: Complexity Invariance and Witnesses

`PaperLib.ModelTheory.Interpretation.DefinitionalEquivalence.FiniteSignature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/DefinitionalEquivalence/FiniteSignature.lean) · 20 public theorems · 10 definitions · 1,189 lines

This module establishes the invariance of decidability, recursive enumerability of consequences, RE-axiomatizability, finite axiomatizability, essential undecidability, and hereditary undecidability under definitional equivalence (`PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent`) over finite signatures, together with concrete algebraic, negative-separation, and sharpness witnesses:

1. **Invariance over finite signatures (`FiniteSignatureInvariance`)**:
- `AreDefinitionallyEquivalent.isDecidable_iff` and `.isUndecidable_iff`
- `AreDefinitionallyEquivalent.rePred_consequenceCodes_iff`
- `Theory.IsREAxiomatizable`, `isREAxiomatizable_iff_rePred_consequenceCodes`, `AreDefinitionallyEquivalent.isREAxiomatizable_iff`, and `AreDefinitionallyEquivalent.isDecidable_of_isComplete_of_isREAxiomatizable`
- `Theory.IsFinitelyAxiomatizable` and `AreDefinitionallyEquivalent.isFinitelyAxiomatizable_iff` (valid in arbitrary signature universes over finite signatures)
- `AreDefinitionallyEquivalent.isEssentiallyUndecidable_iff`
- `Theory.HasFiniteEssentiallyUndecidableSubtheory`, `AreDefinitionallyEquivalent.hasFiniteEssentiallyUndecidableSubtheory_iff`, `AreDefinitionallyEquivalent.isHereditarilyUndecidable_of_finite_essentiallyUndecidable`, and `AreDefinitionallyEquivalent.isHereditarilyUndecidable_iff_of_isFinitelyAxiomatizable`
2. **Non-vacuity, separation, and sharpness witnesses (`Witnesses`)**:
- `mulOnlyLanguage`, `mulGroupTheory`, and `areDefinitionallyEquivalent_mulGroup_group`: definitional equivalence between the multiplication-only axiomatization of groups and `FirstOrder.Language.Theory.group` over `Language.group` (`{1, ⁻¹ , *}`);
- `exists_not_areDefinitionallyEquivalent`: non-equivalent theories over `Language.empty`;
- `exists_areDefinitionallyEquivalent_decidable_undecidable`: infinite-signature sharpness counterexample showing decidability is not preserved when finite-signature hypotheses are dropped.

**Main definitions**

- `PaperLib.FirstOrder.Language.Theory.IsREAxiomatizable`, `PaperLib.FirstOrder.Language.Theory.IsFinitelyAxiomatizable`, `PaperLib.FirstOrder.Language.Theory.HasFiniteEssentiallyUndecidableSubtheory`
- `PaperLib.FirstOrder.Language.Theory.mulOnlyLanguage`, `PaperLib.FirstOrder.Language.Theory.mulOnlySymbol`, `PaperLib.FirstOrder.Language.Theory.mulGroupTheory`, `PaperLib.FirstOrder.Language.Theory.infNullaryLanguage`

**Main results**

- `PaperLib.FirstOrder.Language.Theory.isREAxiomatizable_iff_rePred_consequenceCodes`
- `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.isDecidable_iff`, `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.isUndecidable_iff`, `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.rePred_consequenceCodes_iff`, `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.isREAxiomatizable_iff`, `AreDefinitionallyEquivalent.isDecidable_of_isComplete_of_isREAxiomatizable`, `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.isFinitelyAxiomatizable_iff`, `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.isEssentiallyUndecidable_iff`, `AreDefinitionallyEquivalent.hasFiniteEssentiallyUndecidableSubtheory_iff`, `AreDefinitionallyEquivalent.isHereditarilyUndecidable_of_finite_essentiallyUndecidable`, `AreDefinitionallyEquivalent.isHereditarilyUndecidable_iff_of_isFinitelyAxiomatizable`
- `PaperLib.FirstOrder.Language.Theory.areDefinitionallyEquivalent_mulGroup_group`, `PaperLib.FirstOrder.Language.Theory.exists_not_areDefinitionallyEquivalent`, `PaperLib.FirstOrder.Language.Theory.exists_areDefinitionallyEquivalent_decidable_undecidable`

**Literature-linked results**

- *theorem, exact match* — Invariance of decidability, RE-axiomatizability, finite axiomatizability, essential undecidability, and hereditary undecidability under definitional equivalence over finite signatures, together with group-axiomatization and infinite-signature sharpness witnesses. (11 declarations; Tarski, Mostowski & Robinson 1953; de Bouvère 1965; Pinter 1978; Hodges 1993)

**Sources**: [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Pinter 1978](https://doi.org/10.1002/malq.19780243102), *Properties Preserved under Definitional Equivalence and Interpretations*; [Enderton 2001](https://doi.org/10.1016/c2009-0-22107-6), *A Mathematical Introduction to Logic*; [de Bouvère 1965](https://doi.org/10.1016/s1385-7258(65)50063-9), *Logical Synonymity*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Finite-Signature Subtheory Reduction Under Definitional Equivalence

`PaperLib.ModelTheory.Interpretation.DefinitionalEquivalence.SubtheoryReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/DefinitionalEquivalence/SubtheoryReduction.lean) · 9 public theorems · 4 definitions · 905 lines

Every first-order theory `T₂ : L₂.Theory` (in an arbitrary language `L₂ : Language.{u₂, v₂}`) definitionally equivalent to a theory `T₁ : L₁.Theory` over a finite signature admits a finite computable sublanguage `L₂₀ : Language.{0, 0}` embedding injectively into `L₂` via `ι : L₂₀ →ᴸ L₂` such that the restricted semantic subtheory `T₂₀ := {σ : L₂₀.Sentence | T₂ ⊨ᵇ ι.onSentence σ}` is definitionally equivalent to `T₁` and agrees with `T₂` on all `L₂₀`-reducts of nonempty `T₂`-models.

**Main definitions**

- `PaperLib.FirstOrder.Language.finListSublang`, `PaperLib.FirstOrder.Language.finListSublangHom`: finite-signature `Language.{0, 0}` carved out by symbol lists `lF` and `lR` in an arbitrary-universe language `L`, together with the canonical inclusion homomorphism.

**Main results**

- `PaperLib.FirstOrder.Language.finListSublangHom_injective`, `PaperLib.FirstOrder.Language.mem_range_finListSublangHom_onFunction`, `PaperLib.FirstOrder.Language.mem_range_finListSublangHom_onRelation`: injectivity and range characterizations under `.Nodup`.
- `PaperLib.FirstOrder.Language.Theory.AreDefinitionallyEquivalent.exists_finite_subtheory`: finite-signature subtheory reduction theorem (`L₂₀ : Language.{0, 0}`, finite computable signature, injective `ι : L₂₀ →ᴸ L₂`, `T₂₀ : L₂₀.Theory`, `AreDefinitionallyEquivalent T₁ T₂₀`, consequence preservation, and reduct model preservation).
- `PaperLib.FirstOrder.Language.Theory.exists_not_areDefinitionallyEquivalent_finite_signature`: sharpness result showing that the empty theory over an infinite nullary signature is not definitionally equivalent to any theory over a finite signature.

**Literature-linked results**

- *theorem, close match* — Finite-signature subtheory reduction for theories definitionally equivalent to a finite-signature theory, together with sharpness witnesses over infinite nullary signatures. (3 declarations; de Bouvère 1965; Pinter 1978; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [de Bouvère 1965](https://doi.org/10.1016/s1385-7258(65)50063-9), *Logical Synonymity*; [Pinter 1978](https://doi.org/10.1002/malq.19780243102), *Properties Preserved under Definitional Equivalence and Interpretations*; Hodges 1997, *A Shorter Model Theory*


### Full First-Order Morleyization and Exact Model Reconstruction

`PaperLib.ModelTheory.Interpretation.FullMorleyization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/FullMorleyization.lean) · 38 public theorems · 14 definitions · 968 lines

This module develops the full first-order Morleyization $L^*$ (`FirstOrder.Language.fullMorleyize`) of an arbitrary first-order language $L$, the canonical $L^*$-expansion $M^*$ (`FirstOrder.Language.foMorleyStructure`) of any $L$-structure $M$, the syntactic back-translation (`FirstOrder.Language.BoundedFormula.foMorleyUnfold`) of bounded $L^*$-formulas to bounded $L$-formulas, the canonical Morleyized theory $T^*$ (`FirstOrder.Language.Theory.foMorleyTheory`), exact reconstruction of $L$-models of $T$ from nonempty $L^*$-models of $T^*$ (`FirstOrder.Language.Theory.foMorleyReconstruct`), and preservation of the cardinal isomorphism spectrum $I(T^*, \kappa) = I(T, \kappa)$ across all cardinals $\kappa$.

**Main declarations**

- `FirstOrder.Language.fullMorleyize`, `FirstOrder.Language.instIsRelationalFullMorleyize`, `FirstOrder.Language.instCountableSymbolsFullMorleyize`: the purely relational language $L^*$ with no function symbols and one $n$-ary relation symbol for every parameter-free bounded $L$-formula of arity $n$, preserving symbol countability.
- `FirstOrder.Language.foMorleyStructure`, `FirstOrder.Language.Equiv.foMorleyEquiv`, `FirstOrder.Language.Equiv.ofFoMorleyEquiv`: canonical $L^*$-expansion of any $L$-structure and mutually inverse bijections between $L$-isomorphisms and $L^*$-isomorphisms of canonical Morleyizations.
- `FirstOrder.Language.foMorleyTermVar`, `FirstOrder.Language.foMorleyTermToL`, `FirstOrder.Language.BoundedFormula.relabelEmpty`, `FirstOrder.Language.BoundedFormula.foMorleyUnfold`, `FirstOrder.Language.BoundedFormula.realize_foMorleyUnfold`, `FirstOrder.Language.Sentence.realize_foMorleyUnfold`: variable extraction on $L^*$-terms and syntactic back-translation from $L^*$ to $L$ with exact realization equivalence in $M^*$.
- `FirstOrder.Language.Theory.foMorleyTheory`, `FirstOrder.Language.Theory.existsUnique_funGraph_of_model_foMorleyTheory`, `FirstOrder.Language.Theory.foMorleyReconstruct`, `FirstOrder.Language.Theory.foMorleyStructure_foMorleyReconstruct`, `FirstOrder.Language.Theory.model_foMorleyReconstruct`: the canonical Morleyized theory $T^*$ and exact reconstruction of an $L$-model of $T$ whose canonical Morleyization equals any given nonempty model of $T^*$.
- `FirstOrder.Language.Theory.carrierModelEquivFoMorley`, `FirstOrder.Language.Theory.carrierModelClassesEquivFoMorley`, `FirstOrder.Language.Theory.isomorphismSpectrum_foMorleyTheory`: fixed-carrier model and isomorphism-class bijections between $T$ and $T^*$, and cardinal isomorphism-spectrum invariance $I(T^*, \kappa) = I(T, \kappa)$.

**Sources**: [Morley 1965](https://doi.org/10.1090/s0002-9947-1965-0175782-0), *Categoricity in power*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Hodges's Structure-Coding Graph and Bipartite Parity

`PaperLib.ModelTheory.Interpretation.HodgesCodingGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/HodgesCodingGraph.lean) · 65 public theorems · 6 definitions · 691 lines

This module constructs Hodges's degree-calibrated structure-coding simple graph `structureCodingGraph L M` on `StructureCodingVertex L M` for any `L`-structure `M` over a finite first-order language `L`, establishes injectivity of the gadget neighbor enumerations and the exact-degree realization equivalences on non-element vertices, and proves that the subgraph outside the domain triangle-helper vertices alternates Boolean parity (`vertexParity_ne_of_adj_nonElem`).

**Main declarations**

- `FirstOrder.Language.nonElemDeg`, `FirstOrder.Language.nonElemNeighbor`, `FirstOrder.Language.structureCodingGraph`: explicit finite degrees, neighbor enumerations, and Hodges's structure-coding simple graph on `StructureCodingVertex L M`.
- `FirstOrder.Language.structureCodingGraph_adj_nonElem_left`, `FirstOrder.Language.structureCodingGraph_adj_elem_left`, `FirstOrder.Language.not_structureCodingGraph_adj_elem_elem`, `FirstOrder.Language.injective_nonElemNeighbor`: adjacency characterizations and injectivity of the gadget neighbor enumerations.
- `FirstOrder.Language.realize_graphHasAtLeastNeighborsFormula_nonElem_iff`, `FirstOrder.Language.realize_graphHasExactNeighborsFormula_nonElem_iff`: first-order degree formula realizations at non-element vertices.
- `FirstOrder.Language.coreParity`, `FirstOrder.Language.vertexParity`, `FirstOrder.Language.isTriHelper`, `FirstOrder.Language.vertexParity_ne_of_adj_nonElem`: bipartite parity invariant outside the domain triangle helpers.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*


### Hodges's Gadget Vertices and First-Order Graph Formulas

`PaperLib.ModelTheory.Interpretation.HodgesGadgetGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/HodgesGadgetGraph.lean) · 30 public theorems · 18 definitions · 509 lines

This module defines the first-order formulas in the language of graphs expressing pairwise distinctness, adjacency, minimum and exact finite vertex degree, and triangle membership, together with the finite-language symbol encodings and gadget vertex hierarchy (`FunWitness`, `RelWitness`, `CoreVertex`, `NonElemVertex`, `StructureCodingVertex`) underlying Hodges's structure-coding simple graph.

**Main declarations**

- `FirstOrder.Language.pairwiseDistinctFormula`, `FirstOrder.Language.graphAdjFormula`, `FirstOrder.Language.graphAdjVar`, `FirstOrder.Language.graphHasAtLeastNeighborsFormula`, `FirstOrder.Language.graphHasExactNeighborsFormula`, `FirstOrder.Language.graphHasTriangleFormula`: first-order formulas for pairwise distinctness, adjacency, degree bounds, exact degree, and triangles in `FirstOrder.Language.graph`.
- `FirstOrder.Language.realize_pairwiseDistinctFormula_iff`, `FirstOrder.Language.realize_graphAdjFormula_iff`, `FirstOrder.Language.realize_graphHasAtLeastNeighborsFormula_iff`, `FirstOrder.Language.realize_graphHasExactNeighborsFormula_iff`, `FirstOrder.Language.realize_graphHasTriangleFormula_iff`: semantic characterizations in `SimpleGraph.structure`.
- `FirstOrder.Language.funSymCode`, `FirstOrder.Language.relSymCode`, `FirstOrder.Language.RawFunEntry`, `FirstOrder.Language.RawRelEntry`, `FirstOrder.Language.FunWitness`, `FirstOrder.Language.RelWitness`: finite-language symbol codes and atomic function-graph and relation witnesses.
- `FirstOrder.Language.CoreVertex`, `FirstOrder.Language.coreLeafCount`, `FirstOrder.Language.NonElemVertex`, `FirstOrder.Language.StructureCodingVertex`: gadget vertex hierarchy of Hodges's structure-coding graph.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*


### Hodges Structure-to-Graph Coding Recovery and Interpretability

`PaperLib.ModelTheory.Interpretation.HodgesGraphRecovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/HodgesGraphRecovery.lean) · 27 public theorems · 6 definitions · 515 lines

This module packages Hodges's vertex-coded simple graph on `ℕ` into the one-dimensional `∅`-interpretation `PaperLib.FirstOrder.Language.codedSimpleGraphInterpretation`, proving that every countable simple graph (and every first-order structure interpretable in a countable simple graph) is interpretable in a simple graph on `ℕ`. It then lifts the domain, function-graph, and relation recovery formulas of Hodges's structure-coding graph `structureCodingGraph L M` to constant-expanded formulas over `∅ : Set (StructureCodingVertex L M)`, assembles Hodges's one-dimensional `∅`-interpretation `PaperLib.FirstOrder.Language.structureCodingInterpretation`, and proves Hodges's interpretability theorems for arbitrary and countable structures over finite first-order languages.

**Main definitions**

- `PaperLib.FirstOrder.Language.codedSimpleGraphInterpretation`: one-dimensional `∅`-interpretation of a simple graph `(V, Γ)` in `(ℕ, codedSimpleGraph Γ enc)` for an injection `enc : V ↪ ℕ`.
- `PaperLib.FirstOrder.Language.structureCodingDomainFormula`, `PaperLib.FirstOrder.Language.structureCodingCoord`, `PaperLib.FirstOrder.Language.structureCodingFunFormula`, `PaperLib.FirstOrder.Language.structureCodingRelFormula`: constant-expanded domain, function-graph, and relation recovery formulas and coordinate decoding map in `structureCodingGraph L M`.
- `PaperLib.FirstOrder.Language.structureCodingInterpretation`: Hodges's one-dimensional `∅`-interpretation of `(L, M)` in `structureCodingGraph L M` for any finite language `L`.

**Main results**

- Inside `PaperLib.FirstOrder.Language`:
- `exists_simpleGraph_nat_emptyInterpretable_of_countable`, `exists_simpleGraph_nat_interpretable_of_countable`, `exists_simpleGraph_nat_emptyInterpretable_of_emptyInterpretable_graph`, `exists_simpleGraph_nat_interpretable_of_interpretable_graph`: interpretability of countable simple graphs (and structures interpretable in them) in simple graphs on `ℕ`.
- `realize_structureCodingDomainFormula_iff`, `realize_structureCodingFunFormula_iff`, `realize_structureCodingRelFormula_iff`: semantic recovery of the domain, function graphs, and relations of `(L, M)` along `structureCodingCoord`.
- `emptyInterpretable_structureCodingGraph`, `interpretable_structureCodingGraph`, `exists_simpleGraph_emptyInterpretable_of_finite_language`, `exists_simpleGraph_interpretable_of_finite_language`, `exists_simpleGraph_nat_emptyInterpretable_of_countable_structure`, `exists_simpleGraph_nat_interpretable_of_countable_structure`: Hodges's structure-to-graph interpretability theorems for finite languages and countable structures.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*


### Coordinate and Syntactic Interpretation Bridges

`PaperLib.ModelTheory.Interpretation.InterpretationBridges` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/InterpretationBridges.lean) · 66 public theorems · 10 definitions · 844 lines

Flags: 1 formalization caveat

This module connects parameterized model-theoretic interpretations (`FirstOrder.Language.Interpretation`) with coordinate interpretations (`FirstOrder.Language.CoordinateInterpretation`) and multi-dimensional and one-dimensional syntactic interpretations (`FirstOrder.Language.SyntacticInterpretationD`, `FirstOrder.Language.SyntacticInterpretation`). Every parameterized interpretation into a nonempty target structure projects to a domain-surjective coordinate interpretation with matching kernel setoid and quotient bijection. Conversely, every semantic syntactic interpretation over a constant-expanded language `L₂[[A]]` induces a parameterized interpretation via `FirstOrder.Language.Interpretation.ofAtomic`, with a canonical quotient comparison equivalence in dimension `1`. Pushing defining formulas along `FirstOrder.Language.lhomWithConstants` lifts parameter-free syntactic interpretations to `L₂[[A]]`, yielding parameter-free interpretations over `∅` and ring-quotient interpretability witnesses from `ZMod 9` onto `ZMod 3`.

**Main declarations**

- `FirstOrder.Language.Interpretation.toCoordinateInterpretation`, `FirstOrder.Language.Interpretation.isSurjectiveOnDomain_toCoordinateInterpretation`, `FirstOrder.Language.Interpretation.kernelSetoid_toCoordinateInterpretation_iff`, `FirstOrder.Language.Interpretation.quotientEquiv_toCoordinateInterpretation_mk`: projection from parameterized interpretations to coordinate interpretations.
- `FirstOrder.Language.SyntacticInterpretationD.toInterpretationEquivFormula`, `FirstOrder.Language.SyntacticInterpretationD.toInterpretationFunFormula`, `FirstOrder.Language.SyntacticInterpretationD.Interprets.toInterpretation`, `FirstOrder.Language.SyntacticInterpretation.interprets_toSyntacticInterpretationD_iff`, `FirstOrder.Language.SyntacticInterpretation.Interprets.toInterpretation`, `FirstOrder.Language.SyntacticInterpretation.Interprets.toInterpretationQuotientEquiv`: bridges from multi-dimensional and one-dimensional syntactic interpretations to parameterized interpretations and quotient equivalences.
- `FirstOrder.Language.LHom.onBoundedFormula_castLE`, `FirstOrder.Language.LHom.onBoundedFormula_relabel`, `FirstOrder.Language.LHom.onBoundedFormula_relabelVars`: compatibility of language homomorphisms with bounded-variable casting and variable relabeling on bounded formulas.
- `FirstOrder.Language.SyntacticInterpretationD.withConstants`, `FirstOrder.Language.SyntacticInterpretation.withConstants`, `FirstOrder.Language.SyntacticInterpretationD.interprets_withConstants_iff`, `FirstOrder.Language.SyntacticInterpretation.interprets_withConstants_iff`, `FirstOrder.Language.SyntacticInterpretationD.Interprets.toEmptyInterpretation`, `FirstOrder.Language.SyntacticInterpretation.Interprets.toEmptyInterpretation`: constant-expansion lifts and induced parameter-free interpretations over `∅`.
- `FirstOrder.Language.not_injective_toEmptyInterpretation_zmod_nine_three`, `FirstOrder.Language.emptyInterpretable_zmod_three_zmod_nine`, `FirstOrder.Language.isInterpretableIn_empty_zmod_three_zmod_nine`, `FirstOrder.Language.interpretable_zmod_three_zmod_nine`: non-injective ring-quotient interpretability witnesses of `ZMod 3` in `ZMod 9`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Composition of Interpretations, Multi-Dimensional Syntax, and Reduct Pullbacks

`PaperLib.ModelTheory.Interpretation.InterpretationComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/InterpretationComposition.lean) · 53 public theorems · 8 definitions · 773 lines

This module formalizes block-tuple composition of coordinate interpretations, syntactic pullback composition of one-dimensional syntactic interpretations with complete-theory and elementary equivalence transfer, multi-dimensional syntactic interpretations with canonical one-dimensional embedding, and quantifier-free reduct interpretations along language homomorphisms.

**Main declarations**

- `CoordinateInterpretation.comp`, `CoordinateInterpretation.IsSurjectiveOnDomain.comp`, `CoordinateInterpretation.IsDeltaToDeltaInterpretation.comp`: coordinate composition.
- `SyntacticInterpretation.comp`, `SyntacticInterpretation.Interprets.comp`, `SyntacticInterpretation.Interprets.completeTheory_eq_preimage`, `SyntacticInterpretation.Interprets.elementarilyEquivalent`, `SyntacticInterpretation.Interprets.elementarilyEquivalent_quotient`: syntactic composition and elementary equivalence transfer.
- `SyntacticInterpretationD`, `SyntacticInterpretationD.Interprets`, `SyntacticInterpretationD.toCoordinateInterpretation`, `SyntacticInterpretation.toSyntacticInterpretationD`: multi-dimensional syntactic interpretations.
- `SyntacticInterpretation.ofLHom`, `SyntacticInterpretation.isQF_ofLHom`, `SyntacticInterpretation.interprets_ofLHom`, `SyntacticInterpretation.isDeltaToDelta_isSigma_ofLHom`, `CoordinateInterpretation.isDeltaToDeltaInterpretation_onFormula`: language-homomorphism interpretations and $\Delta$-to-$\Delta'$ reduct pullbacks.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Parameter Lifting, Composition, and Transitivity of Interpretations

`PaperLib.ModelTheory.Interpretation.ParameterLiftTransitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/ParameterLiftTransitivity.lean) · 76 public theorems · 17 definitions · 1,002 lines

This module formalizes finite parameter extraction for formulas with constants, reflexivity, target language-homomorphism pushforward, and parameter monotonicity of first-order interpretations, parameter-free composition, parameter lifting via chosen coordinate representatives, parameterized composition, transitivity of interpretability, and finiteness preservation, together with positive and negative non-vacuity witnesses on nontrivial ring and ordered structures.

**Main declarations**

- `FirstOrder.Language.elimConstantsArity`, `FirstOrder.Language.elimConstantsParam`, `FirstOrder.Language.elimConstantsFormula`: finite parameter extraction for formulas over `L[[A]]`.
- `FirstOrder.Language.Interpretation.refl`, `FirstOrder.Language.Interpretation.id`, `FirstOrder.Language.Interpretation.mapTargetLHom`, `FirstOrder.Language.Interpretation.mono`: reflexive and identity interpretations, pushforward along an expansion language homomorphism, and parameter monotonicity.
- `FirstOrder.Language.Interpretation.compEmpty`, `FirstOrder.Language.Interpretation.toEmptyOnWithConstants`, `FirstOrder.Language.Interpretation.liftParams`, `FirstOrder.Language.Interpretation.comp`: parameter-free left composition, parameter lifting, and full parameterized composition of interpretations.
- `FirstOrder.Language.EmptyInterpretable.trans`, `FirstOrder.Language.Interpretable.trans`: transitivity of parameter-free and parameterized interpretability.
- `FirstOrder.Language.Interpretation.finite_of_finite`: finiteness preservation along first-order interpretations.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Parameterized First-Order Interpretations and Recursive Formula Translation

`PaperLib.ModelTheory.Interpretation.ParameterizedInterpretation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/ParameterizedInterpretation.lean) · 64 public theorems · 18 definitions · 967 lines

This module formalizes $d$-dimensional parameterized model-theoretic interpretations between first-order structures, unpartitioned formula and sentence translation, definable domains and quotient bijections, interpretability predicates, and recursive translation of terms and bounded formulas from atomic function-graph and relation formulas, together with atomic and graph interpretation constructors and positive and negative non-vacuity witnesses on ordered structures.

**Main declarations**

- `FirstOrder.Language.Interpretation`: a $d$-dimensional first-order interpretation of an `L₁`-structure `N` in an `L₂`-structure `M` over a parameter set `A : Set M`.
- `FirstOrder.Language.Interpretation.translateUnaryFormula`, `FirstOrder.Language.Interpretation.translateSentence`: unpartitioned formula and sentence translations along an interpretation.
- `FirstOrder.Language.Interpretation.domain`, `FirstOrder.Language.Interpretation.equivSetoid`, `FirstOrder.Language.Interpretation.quotientEquiv`: definable domain, kernel setoid, and canonical quotient bijection onto `N`.
- `FirstOrder.Language.IsInterpretableIn`, `FirstOrder.Language.EmptyInterpretable`, `FirstOrder.Language.Interpretable`: interpretability over `A`, without parameters, and with parameters.
- `FirstOrder.Language.translateTerm`, `FirstOrder.Language.translateBoundedFormula`, `FirstOrder.Language.Interpretation.ofAtomic`, `FirstOrder.Language.Interpretation.ofGraph`: recursive term and bounded-formula translation and atomic and graph constructors.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Primitive-Recursive Translation Coding for Piecewise Interpretations

`PaperLib.ModelTheory.Interpretation.PiecewiseCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/PiecewiseCoding.lean) · 4 public theorems · 15 definitions · 1,038 lines

This module defines the primitive-recursive Gödel-code compilation `translateSentenceCode` of `PiecewiseInterpretation.translateSentence` on `RawPiecewiseInterp` over finite computable target signatures, proves primitive recursiveness (`primrec₂_translateSentenceCode`), establishes exact agreement with `translateSentence` (`translateSentenceCode_toInterp`, `translateSentenceCode_toRaw`), and deduces computability of `encodeSentence ∘ I.translateSentence` `PiecewiseInterpretation` (`computable_encodeSentence_translateSentence`).

**Main declarations**

- `FirstOrder.Language.RawPiecewiseInterp.translateSentenceCode`: primitive-recursive Gödel-code compilation of `translateSentence`.
- `FirstOrder.Language.RawPiecewiseInterp.primrec₂_translateSentenceCode`: binary primitive recursiveness of `translateSentenceCode`.
- `FirstOrder.Language.RawPiecewiseInterp.translateSentenceCode_toInterp`, `FirstOrder.Language.PiecewiseInterpretation.translateSentenceCode_toRaw`: exact correctness of `translateSentenceCode` with respect to `PiecewiseInterpretation.translateSentence`.
- `FirstOrder.Language.computable_encodeSentence_translateSentence`: computability of sentence translation on Gödel codes for any fixed `PiecewiseInterpretation` over finite signatures.

**Sources**: [Visser 2017](https://doi.org/10.1017/9781316755747.019), *Categories of theories and interpretations*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Lindström 1997](https://doi.org/10.1007/978-3-662-21635-4), *Aspects of Incompleteness*


### Complexity of Piecewise Interpretability and Essential Undecidability

`PaperLib.ModelTheory.Interpretation.PiecewiseComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/PiecewiseComplexity.lean) · 7 public theorems · 7 definitions · 825 lines

This module develops the recursion-theoretic and complexity-theoretic infrastructure for piecewise multi-dimensional first-order interpretations under standard Lean axioms:

- uniform recursive enumerability of consequence codes for a uniformly RE family of theories;
- invariance, characterization, and transfer of `Theory.IsEssentiallyUndecidable` under `Theory.PiecewiseInterprets` and `theoryInf`;
- `REPred` classification of `PiecewiseInterprets` into a fixed finite theory and `Σ⁰₃` (`TauCeti.ArithmeticalHierarchy.IsSigma ∅ 3`) classification of `PiecewiseInterprets` into a fixed RE theory over computable signatures with finite target signature.

**Main results**

- `FirstOrder.Language.Theory.rePred_consequenceCodes_family`: uniform `REPred` of consequence codes for a uniform RE family of theories over a computable language.
- `FirstOrder.Language.Theory.IsEssentiallyUndecidable.undecidable_of_piecewiseInterprets`, `FirstOrder.Language.Theory.isEssentiallyUndecidable_iff_forall_piecewiseInterprets`, `FirstOrder.Language.Theory.IsEssentiallyUndecidable.of_piecewiseInterprets`, `FirstOrder.Language.Theory.IsEssentiallyUndecidable.theoryInf`: essential undecidability characterization, transfer, and closure under `theoryInf`.
- `FirstOrder.Language.Theory.rePred_piecewiseInterprets_of_finite`: `REPred` upper bound for piecewise interpretability into a fixed finite theory.
- `FirstOrder.Language.Theory.isSigma_three_piecewiseInterprets`: `Σ⁰₃` upper bound for piecewise interpretability from a uniform RE family of theories into a fixed RE theory.

**Sources**: [Tarski, Mostowski & Robinson 1953](https://openalex.org/W7025277305), *Undecidable theories*; [Putnam 1957](https://doi.org/10.2307/2964057), *Decidability and essential undecidability*; [Lindström 1997](https://doi.org/10.1007/978-3-662-21635-4), *Aspects of Incompleteness*; [Visser 2017](https://doi.org/10.1017/9781316755747.019), *Categories of theories and interpretations*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Visser 1996](https://openalex.org/W1517710889), *An Overview of Interpretability Logic*


### Piecewise Multi-Dimensional Interpretations: Core Semantics and Validity

`PaperLib.ModelTheory.Interpretation.PiecewiseCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/PiecewiseCore.lean) · 70 public theorems · 41 definitions · 1,157 lines

Flags: 1 formalization caveat

This module defines the core syntax, semantic quotients, and finite first-order validity theory for piecewise, piece-varying-dimensional, relative, non-identity-preserving syntactic interpretations with parameters (`FirstOrder.Language.PiecewiseInterpretation`).

**Main declarations**

- `FirstOrder.Language.BoundedFormula.relabelFree`, `FirstOrder.Language.BoundedFormula.existsTuple`, `FirstOrder.Language.BoundedFormula.forallTuple`, `FirstOrder.Language.BoundedFormula.existsSigma`, `FirstOrder.Language.BoundedFormula.forallSigma`: constructive tuple and dependent-block quantifier combinators.
- `FirstOrder.Language.PiecewiseInterpretation`, `FirstOrder.Language.PiecewiseInterpretation.allPieceTuples`, `FirstOrder.Language.PiecewiseInterpretation.id`, `FirstOrder.Language.PiecewiseInterpretation.PieceTuple`, `FirstOrder.Language.PiecewiseInterpretation.domSet`, `FirstOrder.Language.PiecewiseInterpretation.EquivRel`, `FirstOrder.Language.PiecewiseInterpretation.InterpretedDomain`, `FirstOrder.Language.PiecewiseInterpretation.InterpretedQuotient`, `FirstOrder.Language.PiecewiseInterpretation.ValidAt`, `FirstOrder.Language.PiecewiseInterpretation.ValidIn`, `FirstOrder.Language.PiecewiseInterpretation.InterpretsAt`: piecewise multi-dimensional interpretations with parameters, semantic quotients, and validity predicates.
- `FirstOrder.Language.PiecewiseInterpretation.ValidAt.quotientStructure`, `FirstOrder.Language.PiecewiseInterpretation.ValidAt.interpretsAt_quotient`, `FirstOrder.Language.PiecewiseInterpretation.InterpretsAt.validAt`, `FirstOrder.Language.PiecewiseInterpretation.InterpretsAt.quotientIso`: quotient structures and first-order isomorphisms.
- `FirstOrder.Language.PiecewiseInterpretation.validityTheory`, `FirstOrder.Language.PiecewiseInterpretation.models_validityTheory_iff`, `FirstOrder.Language.PiecewiseInterpretation.validityTheory_finite`: first-order validity axiomatization.

**Sources**: [Visser 2017](https://doi.org/10.1017/9781316755747.019), *Categories of theories and interpretations*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*


### Disjoint Sum with Marker Proposition and Infimum of First-Order Theories

`PaperLib.ModelTheory.Interpretation.PiecewiseInfimum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/PiecewiseInfimum.lean) · 14 public theorems · 14 definitions · 1,263 lines

This module constructs the disjoint sum language `propLang L₁ L₂` equipped with a fresh nullary marker proposition `propMarker`, defines the infimum theory `theoryInf U V` (`U ⋎ V`) axiomatized by `P → φ` for `φ ∈ U` and `¬ P → ψ` for `ψ ∈ V`, proves preservation of finite signature, computable signature, finite axiomatizability, and recursive enumerability, and establishes the infimum universal property under piecewise interpretability `Theory.PiecewiseInterprets`.

**Main declarations**

- `FirstOrder.Language.PropExtRel`, `FirstOrder.Language.propLang`, `FirstOrder.Language.propMarker`, `FirstOrder.Language.propMarker_def`, `FirstOrder.Language.propInl`, `FirstOrder.Language.propInr`, `FirstOrder.Language.propInl_injective`, `FirstOrder.Language.propInr_injective`: disjoint-sum signature with a nullary marker proposition and canonical embeddings.
- `FirstOrder.Language.instFinitePropLangFunctions`, `FirstOrder.Language.instFinitePropLangRelations`, `FirstOrder.Language.instComputableLanguagePropLang`: finiteness and computability preservation for `propLang L₁ L₂`.
- `FirstOrder.Language.theoryInf`, `FirstOrder.Language.theoryInf_def`, `FirstOrder.Language.theoryInf_finite`, `FirstOrder.Language.theoryInf_isRE`: the infimum theory `theoryInf U V` and closure under finiteness and recursive enumerability.
- `FirstOrder.Language.piecewiseInterprets_theoryInf_left`, `FirstOrder.Language.piecewiseInterprets_theoryInf_right`, `FirstOrder.Language.theoryInf_piecewiseInterprets_of_piecewiseInterprets`: binary lower-bound and universal infimum properties under `Theory.PiecewiseInterprets`.

**Sources**: [Visser 1996](https://openalex.org/W1517710889), *An Overview of Interpretability Logic*; [Visser 2017](https://doi.org/10.1017/9781316755747.019), *Categories of theories and interpretations*; [Lindström 1997](https://doi.org/10.1007/978-3-662-21635-4), *Aspects of Incompleteness*; [Putnam 1957](https://doi.org/10.2307/2964057), *Decidability and essential undecidability*


### Piecewise Multi-Dimensional Interpretations: Translation, Bridges, and Theory Interpretability

`PaperLib.ModelTheory.Interpretation.PiecewiseInterpretation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/PiecewiseInterpretation.lean) · 49 public theorems · 16 definitions · 981 lines

This module builds on `PaperLib.ModelTheory.Interpretation.PiecewiseCore` to formalize recursive term-graph and bounded-formula translation (`termFormulaEx`, `tupleFormulaEx`, `translateFormulaWith`, `translateSentence`), semantic soundness over interpreted structures and quotients, bridges from one-dimensional `SyntacticInterpretation` (`toPiecewiseInterpretation`), theory interpretability (`Theory.PiecewiseInterpretsVia`, `Theory.PiecewiseInterprets`) with satisfiability and finite-model preservation, and nontrivial two-piece varying-dimension witnesses. (Composition and transitivity of general piecewise interpretations are omitted to keep modules focused and modular.)

**Main declarations**

- `FirstOrder.Language.PiecewiseInterpretation.termFormulaEx`, `FirstOrder.Language.PiecewiseInterpretation.tupleFormulaEx`, `FirstOrder.Language.PiecewiseInterpretation.translateFormulaWith`, `FirstOrder.Language.PiecewiseInterpretation.translateSentence`, `FirstOrder.Language.PiecewiseInterpretation.realize_termFormulaEx_iff`, `FirstOrder.Language.PiecewiseInterpretation.realize_translateFormulaWith_iff`, `FirstOrder.Language.PiecewiseInterpretation.realize_translateSentence_quotient_iff`, `FirstOrder.Language.PiecewiseInterpretation.realize_translateSentence_iff`: recursive translation and semantic soundness.
- `FirstOrder.Language.SyntacticInterpretation.toPiecewiseInterpretation`, `FirstOrder.Language.toPiecewiseInterpretation_interpretsAt_iff`, `FirstOrder.Language.toPiecewiseInterpretation_validIn_iff`: equivalence with one-dimensional syntactic interpretations.
- `FirstOrder.Language.Theory.PiecewiseInterpretsVia`, `FirstOrder.Language.Theory.PiecewiseInterprets`, `FirstOrder.Language.Theory.PiecewiseInterpretsVia.models_quotient`, `FirstOrder.Language.Theory.PiecewiseInterpretsVia.id`, `FirstOrder.Language.Theory.InterpretsVia.piecewise`, `FirstOrder.Language.Theory.PiecewiseInterprets.isSatisfiable`, `FirstOrder.Language.Theory.PiecewiseInterprets.exists_finite_model`: theory interpretability and model-transfer theorems.
- `FirstOrder.Language.twoPieceArithInterp`, `FirstOrder.Language.exists_nontrivial_twoPiece_validIn`, `FirstOrder.Language.exists_nontrivial_not_validIn_piecewise`, `FirstOrder.Language.not_piecewiseInterprets_completeTheory_punit_theoryR`: positive and negative non-vacuity witnesses.

**Sources**: [Visser 2017](https://doi.org/10.1017/9781316755747.019), *Categories of theories and interpretations*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*


### Raw Finitary Coding of Piecewise Interpretations

`PaperLib.ModelTheory.Interpretation.PiecewiseRaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/PiecewiseRaw.lean) · 43 public theorems · 24 definitions · 1,335 lines

Flags: 7 formalization caveats

This module defines the finitary syntactic representation `FirstOrder.Language.RawPiecewiseInterp` of first-order piecewise interpretations over finite computable target signatures, establishes its `Primcodable` structure, computable syntactic validity `RawPiecewiseInterp.WellFormed`, round-trip bijections (`toInterp` / `toRaw`), and primitive-recursive atomic formula code relabelings.

**Main declarations**

- `FirstOrder.Language.RawPiecewiseInterp`: `Primcodable` finitary coding of a piecewise interpretation by formula codes and lookup tables.
- `FirstOrder.Language.RawPiecewiseInterp.WellFormed`, `RawPiecewiseInterp.computablePred_wellFormed`: computable syntactic validity predicate.
- `FirstOrder.Language.RawPiecewiseInterp.toInterp`, `PiecewiseInterpretation.toRaw`, `PiecewiseInterpretation.wellFormed_toRaw`, `PiecewiseInterpretation.toInterp_toRaw`: round-trip correspondence between raw codings and semantic `PiecewiseInterpretation` structures.
- `FirstOrder.Language.RawPiecewiseInterp.domAtCode`, `eqAtCode`, `funAtCode`, `relAtCode`, `forallParamCode`: primitive-recursive code combinators matching `domAt`, `eqAt`, `funAt`, `relAt`, and `forallParam`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Lindström 1997](https://doi.org/10.1007/978-3-662-21635-4), *Aspects of Incompleteness*; [Visser 2017](https://doi.org/10.1017/9781316755747.019), *Categories of theories and interpretations*


### Composition and Transitivity for Piecewise Multi-Dimensional Interpretations

`PaperLib.ModelTheory.Interpretation.PiecewiseTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/PiecewiseTheory.lean) · 6 public theorems · 26 definitions · 842 lines

This module constructs general parameterized composition `PiecewiseInterpretation.comp` of piecewise multi-dimensional first-order interpretations across arbitrary signatures, handling both one-element models (trivial parameter padding) and nontrivial models (distinct-tag encoding of piece choices and coordinate tuples), and establishes `Theory.PiecewiseInterpretsVia.comp` and transitivity `Theory.PiecewiseInterprets.trans`.

**Main declarations**

- `FirstOrder.Language.PiecewiseInterpretation.compPiecesList`, `FirstOrder.Language.PiecewiseInterpretation.compPieceAt`, `FirstOrder.Language.PiecewiseInterpretation.compDim`, `FirstOrder.Language.PiecewiseInterpretation.compParamDim`: piece enumeration and dimension data for composite piecewise interpretations.
- `FirstOrder.Language.PiecewiseInterpretation.comp`: syntactic composition of piecewise multi-dimensional interpretations with parameters.
- `FirstOrder.Language.Theory.PiecewiseInterpretsVia.comp`: semantic preservation of theory interpretation under composition.
- `FirstOrder.Language.Theory.PiecewiseInterprets.trans`: transitivity of piecewise interpretability across first-order theories.

**Sources**: [Visser 2017](https://doi.org/10.1017/9781316755747.019), *Categories of theories and interpretations*; [Visser 1996](https://openalex.org/W1517710889), *An Overview of Interpretability Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Primitive-Recursive Compilation of Piecewise Validity Theories

`PaperLib.ModelTheory.Interpretation.PiecewiseValidityCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/PiecewiseValidityCoding.lean) · 3 public theorems · 10 definitions · 1,098 lines

This module defines the primitive-recursive Gödel-code compilation `rawValidityCodes` of the semantic validity axiom set `PiecewiseInterpretation.validityTheory` for finitary piecewise interpretations `RawPiecewiseInterp`, proves primitive recursiveness (`primrec_rawValidityCodes`), and establishes exact code-set equivalence with `validityTheory` (`rawValidityCodes_toInterp`, `PiecewiseInterpretation.rawValidityCodes_toRaw`).

**Main declarations**

- `FirstOrder.Language.RawPiecewiseInterp.rawValidityCodes`: primitive-recursive enumeration of Gödel codes for all validity axioms of a raw piecewise interpretation.
- `FirstOrder.Language.RawPiecewiseInterp.primrec_rawValidityCodes`: primitive recursiveness of `rawValidityCodes L'`.
- `FirstOrder.Language.RawPiecewiseInterp.rawValidityCodes_toInterp`, `FirstOrder.Language.PiecewiseInterpretation.rawValidityCodes_toRaw`: exact membership characterization in terms of `PiecewiseInterpretation.validityTheory`.

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Lindström 1997](https://doi.org/10.1007/978-3-662-21635-4), *Aspects of Incompleteness*; [Visser 2017](https://doi.org/10.1017/9781316755747.019), *Categories of theories and interpretations*


### Prenex Hierarchy, Negation Duality, and Semantic Prenex Fragments

`PaperLib.ModelTheory.Interpretation.PrenexHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/PrenexHierarchy.lean) · 91 public theorems · 14 definitions · 808 lines

This module develops first-order literals and finite list connectives, positive Boolean formula fragments, the syntactic prenex $\Sigma_n$ and $\Pi_n$ alternation hierarchy with negation pushing, and the semantic $\Sigma_n$ and $\Pi_n$ fragments relative to an $L$-structure $M$.

**Main declarations**

- `FirstOrder.Language.BoundedFormula.IsLiteral`, `FirstOrder.Language.BoundedFormula.listInf`, `FirstOrder.Language.BoundedFormula.listSup`: first-order literals and finite list connectives.
- `FirstOrder.Language.BoundedFormula.IsFragment`: positive Boolean fragments of bounded formulas.
- `FirstOrder.Language.BoundedFormula.IsSigma`, `FirstOrder.Language.BoundedFormula.IsPi`, `FirstOrder.Language.BoundedFormula.pushNeg`: syntactic $\Sigma_n$ and $\Pi_n$ prenex hierarchy and recursive quantifier negation pushing.
- `FirstOrder.Language.BoundedFormula.EquivalentIn`, `FirstOrder.Language.BoundedFormula.sigmaFragment`, `FirstOrder.Language.BoundedFormula.piFragment`, `FirstOrder.Language.BoundedFormula.IsQF.mem_sigmaFragment`, `FirstOrder.Language.BoundedFormula.IsQF.mem_piFragment`, `FirstOrder.Language.BoundedFormula.sigmaFragment_subset_piFragment_succ`, `FirstOrder.Language.BoundedFormula.piFragment_subset_sigmaFragment_succ`, `FirstOrder.Language.BoundedFormula.ex_mem_sigmaFragment_succ`, `FirstOrder.Language.BoundedFormula.all_mem_piFragment_succ`, `FirstOrder.Language.BoundedFormula.isFragment_sigmaFragment`, `FirstOrder.Language.BoundedFormula.isFragment_piFragment`, `FirstOrder.Language.BoundedFormula.imp_mem_piFragment`, `FirstOrder.Language.BoundedFormula.imp_mem_sigmaFragment`: semantic equivalence in $M$ and closure of semantic $\Sigma_n$ and $\Pi_n$ fragments under inclusions, quantifiers, positive Boolean connectives, and implication.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*


### Relational Complexity, Relation Erasure, and Sharp Prenex Transfer

`PaperLib.ModelTheory.Interpretation.RelationalComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/RelationalComplexity.lean) · 35 public theorems · 2 definitions · 521 lines

This module formalizes relational complexity of one-dimensional syntactic interpretations (`FirstOrder.Language.SyntacticInterpretation.HasRelComplexity`), relation-erased syntactic interpretations (`FirstOrder.Language.SyntacticInterpretation.withBotRel`), $\Sigma_1$/$\Pi_1$ complexity bounds for existential and universal term-graph formulas via relation erasure, and sharp prenex $\Sigma_{n+1}$/$\Pi_{n+1}$ complexity transfer without extra quantifier-alternation loss (`FirstOrder.Language.SyntacticInterpretation.exists_isSigma_and_isPi_of_hasRelComplexity_succ`, `FirstOrder.Language.SyntacticInterpretation.Interprets.isDeltaToDelta_isSigma_of_hasRelComplexity`, `FirstOrder.Language.SyntacticInterpretation.Interprets.isDeltaToDelta_isSigma_of_isQF`).

**Main declarations**

- `FirstOrder.Language.SyntacticInterpretation.withBotRel`, `FirstOrder.Language.SyntacticInterpretation.withBotRel_termFormulaEx`, `FirstOrder.Language.SyntacticInterpretation.withBotRel_termFormulaAll`: relation-erased syntactic interpretations preserving existential and universal term-graph formulas.
- `FirstOrder.Language.SyntacticInterpretation.HasRelComplexity`, `FirstOrder.Language.SyntacticInterpretation.IsQF.hasRelComplexity`, `FirstOrder.Language.SyntacticInterpretation.HasRelComplexity.hasComplexity`, `FirstOrder.Language.SyntacticInterpretation.HasRelComplexity.mono`, `FirstOrder.Language.SyntacticInterpretation.HasRelComplexity.isQF_withBotRel`, `FirstOrder.Language.SyntacticInterpretation.HasRelComplexity.termFormulaEx_mem_sigmaFragment_one`, `FirstOrder.Language.SyntacticInterpretation.HasRelComplexity.termFormulaAll_mem_piFragment_one`: relational complexity in an $L$-structure $M$ and $\Sigma_1$/$\Pi_1$ term-graph bounds.
- `FirstOrder.Language.SyntacticInterpretation.tupleFormulaEx_mem_of_hasRelComplexity_succ`, `FirstOrder.Language.SyntacticInterpretation.tupleFormulaAll_mem_of_hasRelComplexity_succ`, `FirstOrder.Language.SyntacticInterpretation.translateFormula_mem_of_hasRelComplexity_succ`, `FirstOrder.Language.SyntacticInterpretation.exists_isSigma_and_isPi_of_hasRelComplexity_succ`, `FirstOrder.Language.SyntacticInterpretation.Interprets.isDeltaToDelta_isSigma_of_hasRelComplexity`, `FirstOrder.Language.SyntacticInterpretation.Interprets.isDeltaToDelta_isSigma_of_isQF`: sharp $\Sigma_{n+1}$/$\Pi_{n+1}$ prenex hierarchy transfer and induced $\Delta$-to-$\Delta'$ coordinate interpretations.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*


### Definable Relativization, Vaught's Omitting-Types Lifting, and Spectrum Monotonicity

`PaperLib.ModelTheory.Interpretation.Relativization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/Relativization.lean) · 27 public theorems · 14 definitions · 1,052 lines

This module develops the induced $L^*$-structure $\theta(M)^*$ (`FirstOrder.Language.relativizedStructure`) on the parameter-free definable subset $\theta(M) \subseteq M$ (`FirstOrder.Language.definableSubtype`) cut out by a unary first-order formula $\theta(x)$, syntactic relativization of $L^*$-formulas to $\theta$ (`FirstOrder.Language.BoundedFormula.foMorleyRelativize`), the relativized theory $T_\theta$ (`FirstOrder.Language.Theory.relativize`) and its completeness when $T$ is complete, Vaught's omitting-types lifting theorem showing that every countable nonempty model of $T_\theta$ is isomorphic to $\theta(M)^*$ for a countable model $M \models T$, the countable isomorphism-spectrum inequality $I(T_\theta, \aleph_0) \le I(T, \aleph_0)$ together with the general continuum upper bound $I(T, \aleph_0) \le \mathfrak{c}$, and the concrete relativization witness on $(\mathbb{Z}, \le, 0)$ cutting out $\{x \in \mathbb{Z} \mid 0 \le x\} \simeq \mathbb{N}$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `FirstOrder.Language.definableSubtype`, `FirstOrder.Language.relativizedStructure`, `FirstOrder.Language.Equiv.relativizedEquiv`: the definable subtype $\theta(M)$, its induced $L^*$-structure $\theta(M)^*$, and functoriality on first-order $L$-isomorphisms.
- `FirstOrder.Language.formulaAtLast`, `FirstOrder.Language.BoundedFormula.foMorleyRelativize`, `FirstOrder.Language.Theory.relativize`, `FirstOrder.Language.existsFormulaSentence`: syntactic relativization of bounded $L^*$-formulas to $\theta$, the relativized theory $T_\theta$, and the nonemptiness sentence $\exists x\,\theta(x)$.
- `FirstOrder.Language.intNonnegOrderFormula`, `FirstOrder.Language.intOrderZeroStructure`, `FirstOrder.Language.definableSubtypeIntNonnegOrderEquivNat`: concrete relativization setup on $(\mathbb{Z}, \le, 0)$ cutting out $\{x \in \mathbb{Z} \mid 0 \le x\} \simeq \mathbb{N}$.

**Main results**

- `FirstOrder.Language.BoundedFormula.realize_foMorleyRelativize`, `FirstOrder.Language.Sentence.realize_foMorleyRelativize`, `FirstOrder.Language.Theory.model_relativize`: exact semantic equivalence between $\theta(M)^*$ and syntactic relativization in $M$.
- `FirstOrder.Language.Theory.IsComplete.relativize_eq_completeTheory`, `FirstOrder.Language.Theory.IsComplete.isComplete_relativize`, `FirstOrder.Language.Theory.IsComplete.isComplete_relativize_of_entails`: identification of $T_\theta$ with $\mathrm{Th}_{L^*}(\theta(M)^*)$ and completeness when $T$ is complete.
- `FirstOrder.Language.Theory.IsComplete.exists_countable_model_relativized_equiv`, `FirstOrder.Language.Theory.IsComplete.isomorphismSpectrum_aleph0_relativize_le`, `FirstOrder.Language.Theory.isomorphismSpectrum_aleph0_le_continuum`, `FirstOrder.Language.Theory.IsComplete.isomorphismSpectrum_aleph0_eq_continuum_of_relativize`: Vaught's omitting-types lifting theorem for $T_\theta$, countable spectrum monotonicity $I(T_\theta, \aleph_0) \le I(T, \aleph_0)$, the general countable-spectrum upper bound $I(T, \aleph_0) \le \mathfrak{c}$, and continuum lifting.
- `FirstOrder.Language.relativizedStructure_intNonnegOrder_models`: non-vacuity witness showing that $\{x \in \mathbb{Z} \mid 0 \le x\}$ is nontrivial and models the complete relativized theory of $(\mathbb{Z}, \le, 0)$.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Interpretation Complexity and Prenex Hierarchy Transfer

`PaperLib.ModelTheory.Interpretation.SyntacticComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/SyntacticComplexity.lean) · 20 public theorems · 1 definitions · 425 lines

This module formalizes the semantic prenex complexity of one-dimensional syntactic interpretations (`FirstOrder.Language.SyntacticInterpretation.HasComplexity`), closure of semantic $\Sigma_n$ and $\Pi_n$ fragments under variable relabeling (`relabelVars_mem_sigmaFragment`, `relabelVars_mem_piFragment`), complexity bounds for recursive existential and universal term-graph, tuple, and quantifier-free formula translations (`termFormulaEx_mem_sigmaFragment`, `termFormulaAll_mem_piFragment`, `tupleFormulaEx_mem_sigmaFragment`, `tupleFormulaAll_mem_piFragment`, `translateFormula_mem_sigmaFragment_and_piFragment`), and the prenex $\Sigma_n$/$\Pi_n$ complexity transfer theorem (`exists_isSigma_and_isPi_add`, `Interprets.isDeltaToDeltaInterpretation_isSigma`).

**Main declarations**

- `FirstOrder.Language.SyntacticInterpretation.HasComplexity`, `FirstOrder.Language.SyntacticInterpretation.HasComplexity.mono`, `FirstOrder.Language.SyntacticInterpretation.IsQF.hasComplexity_zero`: semantic prenex complexity of defining formulas of a syntactic interpretation in an $L$-structure $M$.
- `FirstOrder.Language.SyntacticInterpretation.relabelVars_mem_sigmaFragment`, `FirstOrder.Language.SyntacticInterpretation.relabelVars_mem_piFragment`, `FirstOrder.Language.SyntacticInterpretation.termFormulaEx_mem_sigmaFragment`, `FirstOrder.Language.SyntacticInterpretation.termFormulaAll_mem_piFragment`, `FirstOrder.Language.SyntacticInterpretation.tupleFormulaEx_mem_sigmaFragment`, `FirstOrder.Language.SyntacticInterpretation.tupleFormulaAll_mem_piFragment`, `FirstOrder.Language.SyntacticInterpretation.translateFormula_mem_sigmaFragment_and_piFragment`: $\Sigma_{m+1}$ and $\Pi_{m+1}$ complexity bounds for recursive term, tuple, and quantifier-free formula translations.
- `FirstOrder.Language.SyntacticInterpretation.exists_isSigma_and_isPi_add`, `FirstOrder.Language.SyntacticInterpretation.exists_isSigma_add_of_isSigma`, `FirstOrder.Language.SyntacticInterpretation.exists_isPi_add_of_isPi`, `FirstOrder.Language.SyntacticInterpretation.Interprets.isDeltaToDeltaInterpretation_isSigma`: simultaneous $\Sigma_n \mapsto \Sigma_{n+m+1}$ and $\Pi_n \mapsto \Pi_{n+m+1}$ hierarchy transfer and induced $\Sigma_{n+m+1}$-to-$\Sigma_n$ coordinate interpretations.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*


### Syntactic Interpretations, Quotient Structures, and Formula Reduction

`PaperLib.ModelTheory.Interpretation.SyntacticInterpretation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/SyntacticInterpretation.lean) · 82 public theorems · 22 definitions · 1,022 lines

This module formalizes one-dimensional syntactic interpretations (`FirstOrder.Language.SyntacticInterpretation`), interpreted domains and quotients (`FirstOrder.Language.SyntacticInterpretation.InterpretedDomain`, `FirstOrder.Language.SyntacticInterpretation.InterpretedQuotient`), semantic interpretation (`FirstOrder.Language.SyntacticInterpretation.Interprets`) together with induced quotient structures and first-order isomorphisms (`FirstOrder.Language.SyntacticInterpretation.Interprets.quotientStructure`, `FirstOrder.Language.SyntacticInterpretation.Interprets.quotientIso`), quantifier-free syntactic interpretations (`FirstOrder.Language.SyntacticInterpretation.IsQF`), and recursive term-graph, tuple, formula, and sentence pullbacks (`FirstOrder.Language.SyntacticInterpretation.termFormulaEx`, `FirstOrder.Language.SyntacticInterpretation.termFormulaAll`, `FirstOrder.Language.SyntacticInterpretation.tupleFormulaEx`, `FirstOrder.Language.SyntacticInterpretation.tupleFormulaAll`, `FirstOrder.Language.SyntacticInterpretation.translateFormula`, `FirstOrder.Language.SyntacticInterpretation.translateSentence`) with semantic reduction.

**Main declarations**

- `FirstOrder.Language.SyntacticInterpretation`, `FirstOrder.Language.SyntacticInterpretation.InterpretedDomain`, `FirstOrder.Language.SyntacticInterpretation.InterpretedQuotient`, `FirstOrder.Language.SyntacticInterpretation.Interprets`, `FirstOrder.Language.SyntacticInterpretation.Interprets.quotientStructure`, `FirstOrder.Language.SyntacticInterpretation.Interprets.quotientIso`: one-dimensional syntactic interpretations, interpreted quotients, and induced first-order structures.
- `FirstOrder.Language.SyntacticInterpretation.id`, `FirstOrder.Language.SyntacticInterpretation.IsQF`, `FirstOrder.Language.SyntacticInterpretation.natCastRingTerm`, `FirstOrder.Language.SyntacticInterpretation.mulNatRingInterp`: identity and $k$-annihilator ring quotient quantifier-free syntactic interpretations.
- `FirstOrder.Language.SyntacticInterpretation.termFormulaEx`, `FirstOrder.Language.SyntacticInterpretation.termFormulaAll`, `FirstOrder.Language.SyntacticInterpretation.tupleFormulaEx`, `FirstOrder.Language.SyntacticInterpretation.tupleFormulaAll`, `FirstOrder.Language.SyntacticInterpretation.translateFormula`, `FirstOrder.Language.SyntacticInterpretation.translateSentence`, `FirstOrder.Language.SyntacticInterpretation.realize_translateFormula_iff`, `FirstOrder.Language.SyntacticInterpretation.realize_translateSentence_iff`: recursive term-graph unfolding, formula and sentence pullback, and fundamental semantic reduction.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Primitive-Recursive Syntax-Code Combinators for Piecewise Interpretations

`PaperLib.ModelTheory.Interpretation.SyntaxCodeMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/SyntaxCodeMaps.lean) · 25 public theorems · 16 definitions · 1,130 lines

This module provides reusable primitive-recursive and computable Gödel-code combinators for first-order languages over `FirstOrder.Language.ComputableLanguage` and `FirstOrder.Language.PiecewiseCore`:

- `FirstOrder.Language.LHom.primrec_encodeSentence`: primitive-recursive sentence translation along language homomorphisms;
- `FirstOrder.Language.relabelFreeCode`, `listInfCode`, `listSupCode`, `existsTupleCode`, `forallTupleCode`, `existsSigmaCode`, `forallSigmaCode`, `allTupleLists`: primitive-recursive syntax constructors matching `BoundedFormula.relabelFree`, `listInf`, `listSup`, `existsTuple`, `forallTuple`, `existsSigma`, `forallSigma`, and `allPieceTuples`;
- `FirstOrder.Language.isOpenFormulaCode`: decidable/computable predicate characterizing Gödel codes of open formulas `L.BoundedFormula β 0` with free variables accepted by a `Primrec₂` predicate `pEven a`.

**Public declarations** (extracted from source; the module docstring lists none)

`LHom.primrec_encodeSentence`, `relabelFreeCode`, `primrec₂_relabelFreeCode`, `relabelFreeCode_encode`, `listInfCode`, `listInfCode_nil`, `listInfCode_cons`, `listSupCode`, `listSupCode_nil`, `listSupCode_cons`, `primrec_listInfCode`, `primrec_listSupCode`, `listInfCode_encode`, `listSupCode_encode`, `existsTupleCode`, `forallTupleCode`, `primrec₂_existsTupleCode`, `primrec₂_forallTupleCode`, `existsTupleCode_encode`, `forallTupleCode_encode`, `existsSigmaCode`, `forallSigmaCode`, `primrec₂_existsSigmaCode`, `primrec₂_forallSigmaCode`, `existsSigmaCode_encode`, `forallSigmaCode_encode`, `allTupleLists`, `allTupleLists_zero`, `allTupleLists_succ`, `primrec₂_allTupleLists`, `allTupleLists_eq`, `isOpenFormulaCode`, `computablePred_isOpenFormulaCode`, `isOpenFormulaCode_iff`

**Sources**: [Hájek & Pudlák 1993](https://doi.org/10.1007/978-3-662-22156-3), *Metamathematics of First-Order Arithmetic*; [Lindström 1997](https://doi.org/10.1007/978-3-662-21635-4), *Aspects of Incompleteness*


### Hodges's Vertex-Coded Graph and Atomic Recovery Formulas

`PaperLib.ModelTheory.Interpretation.VertexCodedGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/VertexCodedGraph.lean) · 34 public theorems · 8 definitions · 936 lines

This module constructs Hodges's vertex-coded simple graph `codedSimpleGraph Γ enc` on `ℕ` for any simple graph `Γ` on `V` equipped with an injection `enc : V ↪ ℕ`, together with its constant-expanded domain formula `codedSimpleGraphDomainFormula`, coordinate decoding map `codedSimpleGraphCoord`, and constant-expanded adjacency formula `codedSimpleGraphAdjFormula`. It then establishes triangle localization and vertex-degree bounds in Hodges's structure-coding graph `structureCodingGraph L M`, defines the first-order domain formula `graphDomainFormula` and the existential function-graph and relation recovery formulas `graphFunFormula` and `graphRelFormula` in `FirstOrder.Language.graph`, and proves that they recover the carrier, function graphs, and relations of any structure `M` over a finite first-order language `L`.

**Main declarations**

- `FirstOrder.Language.codedSimpleGraph`, `FirstOrder.Language.codedSimpleGraphDomainFormula`, `FirstOrder.Language.codedSimpleGraphCoord`, `FirstOrder.Language.codedSimpleGraphAdjFormula`: Hodges's vertex-coded simple graph on `ℕ` and its constant-expanded domain formula, coordinate decoding map, and adjacency formula.
- `FirstOrder.Language.codedSimpleGraph_adj_iff`, `FirstOrder.Language.codedSimpleGraph_adj_three_mul_three_mul_iff`, `FirstOrder.Language.realize_codedSimpleGraphDomainFormula_iff`, `FirstOrder.Language.codedSimpleGraphCoord_three_mul`, `FirstOrder.Language.surjective_codedSimpleGraphCoord`, `FirstOrder.Language.realize_equal_iff_codedSimpleGraphCoord_eq`, `FirstOrder.Language.realize_codedSimpleGraphAdjFormula_iff`: semantic characterizations of adjacency, domain realization, and coordinate decoding in `codedSimpleGraph Γ enc`.
- `FirstOrder.Language.vertexParity_ne_of_adj`, `FirstOrder.Language.adj_of_isTriHelper`, `FirstOrder.Language.elem_hasAtLeastNeighborsFormula_three`: parity alternation outside triangle helpers, neighborhood localization around triangle helpers, and minimum degree $3$ of element vertices in `structureCodingGraph L M`.
- `FirstOrder.Language.graphDomainFormula`, `FirstOrder.Language.graphDomainVar`, `FirstOrder.Language.realize_graphDomainFormula_iff`, `FirstOrder.Language.not_realize_graphDomainFormula_iff`: first-order domain formula in `Language.graph` and its semantic characterization in `structureCodingGraph L M`.
- `FirstOrder.Language.graphFunFormula`, `FirstOrder.Language.graphRelFormula`, `FirstOrder.Language.realize_graphFunFormula_iff`, `FirstOrder.Language.realize_graphRelFormula_iff`: existential `Language.graph` formulas recovering atomic function graphs and relations in `structureCodingGraph L M`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*


### Weak Monadic Second-Order Logic and Monoid Unit Interpretations

`PaperLib.ModelTheory.Interpretation.WeakMonadic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Interpretation/WeakMonadic.lean) · 74 public theorems · 48 definitions · 1,239 lines

This module develops two complementary model-theoretic bridges used in automorphism-group interpretability:

1. **The first-order language of monoids and unit-group interpretations**: `FirstOrder.Language.monoid` (`Functions := MonoidFunc` with `MonoidFunc 0` identity and `MonoidFunc 2` multiplication, `Relations _ := Empty`), canonical monoid structures `FirstOrder.Language.MonoidTerm.structureOfMonoid` with term-realization lemmas, and parameter-free first-order interpretations `FirstOrder.Language.Interpretation.ofUnitsIso` of a group `G` in a monoid `N` from any group isomorphism `e : G ≃* Units N` (together with $\emptyset$-interpretability and interpretability transfer `EmptyInterpretable.ofUnitsIso`, `Interpretable.ofUnitsIso`, and transitivity compositions).
2. **Weak Monadic Second-Order Logic (`FirstOrder.Language.WMSO`)**: intrinsically scoped syntax `WMSO.BoundedFormula L m₁ m₂ k₁ k₂` with first-order quantification over elements and weak second-order quantification over finite subsets (`Finset M`), Boolean and quantifier combinators, extensional set equality `setEq`, Tarski semantics `BoundedFormula.Realize` and `Sentence.Realize`, and complete WMSO theories `WMSO.completeTheory`.
3. **Two-sorted and unified single-sorted reduction with interpretation transfer**: translation of `L`-WMSO into a two-sorted multi-sorted language `L.wmsoTwoSorted` over `Bool` (element sort `false` and finite-subset sort `true` with membership `memRel`) and into its single-sorted relational unification `L.wmsoUnified := L.wmsoTwoSorted.unifySorts` on `WMSO.UnifiedCarrier M`, with exact truth preservation `WMSO.Sentence.realize_toUnified_iff` and arbitrary first-order interpretation transfer `WMSO.Sentence.realize_translate_iff`, illustrated on `(ℚ, ≤)`, `(Fin 2, ≤)`, and `ℚ ≃o ℚ` inside `ℚ →o ℚ`.

**Main declarations**

- `FirstOrder.Language.MonoidFunc`, `FirstOrder.Language.monoid`, `FirstOrder.Language.monoid.one`, `FirstOrder.Language.monoid.mul`, `FirstOrder.Language.MonoidTerm.structureOfMonoid`, `FirstOrder.Language.MonoidTerm.realize_one`, `FirstOrder.Language.MonoidTerm.realize_mul`.
- `FirstOrder.Language.Interpretation.ofUnitsIso`, `FirstOrder.Language.EmptyInterpretable.ofUnitsIso`, `FirstOrder.Language.Interpretable.ofUnitsIso`, `FirstOrder.Language.EmptyInterpretable.ofUnitsIso_trans`, `FirstOrder.Language.Interpretable.ofUnitsIso_trans`, `FirstOrder.Language.IsInterpretableIn.ofUnitsIso_trans`.
- `FirstOrder.Language.WMSO.BoundedFormula`, `FirstOrder.Language.WMSO.Formula`, `FirstOrder.Language.WMSO.Sentence`, `FirstOrder.Language.WMSO.BoundedFormula.setEq`, `FirstOrder.Language.WMSO.BoundedFormula.Realize`, `FirstOrder.Language.WMSO.Formula.Realize`, `FirstOrder.Language.WMSO.Sentence.Realize`, `FirstOrder.Language.WMSO.completeTheory`.
- `FirstOrder.Language.wmsoTwoSorted`, `FirstOrder.Language.WMSO.memRel`, `FirstOrder.Language.WMSO.msStructure`, `FirstOrder.Language.wmsoUnified`, `FirstOrder.Language.WMSO.UnifiedCarrier`, `FirstOrder.Language.WMSO.BoundedFormula.toMSBoundedFormula`, `FirstOrder.Language.WMSO.Sentence.toMSSentence`, `FirstOrder.Language.WMSO.Sentence.toUnified`, `FirstOrder.Language.WMSO.Sentence.realize_toUnified_iff`, `FirstOrder.Language.WMSO.Sentence.realize_translate_iff`.
- `FirstOrder.Language.emptyInterpretable_orderIso_rat`, `FirstOrder.Language.WMSO.finiteUniverseSentence`, `FirstOrder.Language.WMSO.unboundedFinsetSentence`.

**Sources**: [Büchi 1960](https://doi.org/10.1002/malq.19600060105), *Weak Second‐Order Arithmetic and Finite Automata*; [Rabin 1969](https://doi.org/10.1090/s0002-9947-1969-0246760-1), *Decidability of second-order theories and automata on infinite trees*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Rubin 1993](https://doi.org/10.1090/conm/151), *The Reconstruction of Trees from Their Automorphism Groups*


