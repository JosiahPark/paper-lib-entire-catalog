# Second Order

Area `PaperLib.Logic.SecondOrder` of DeepMind's PaperLib: 27 modules, 807 public theorems, 730 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlternationHierarchy` | 23 | Second-Order Alternation Hierarchy and Prenex Normal Form |
| `BuchiElgotTrakhtenbrot/FirstOrderAperiodic` | 6 | First-Order Logic on Finite Words and the Schützenberger–McNaughton–Papert Theorem |
| `BuchiElgotTrakhtenbrot/StarFreeAperiodic` | 2 | Aperiodic Syntactic Monoids and Schützenberger's Star-Free Theorem |
| `BuchiElgotTrakhtenbrot/WeakMonadicDecidability` | 22 | Weak Monadic Second-Order Logic of One Successor (WS1S) and Automata Decidability |
| `BuchiElgotTrakhtenbrot/WordMSOAutomata` | 34 | Monadic Second-Order Logic on Finite Words and the Büchi–Elgot–Trakhtenbrot Theorem |
| `FaginExistentialSOHurwicz/ExistentialSecondOrder` | 21 | Existential Second-Order Logic, Graph Definability, and Cycle Separation |
| `FaginExistentialSOHurwicz/FaginEncoding` | 24 | Binary Encoding of Finite Relational Structures and `ESO ⊆ NP` |
| `FaginExistentialSOHurwicz/FaginSoundness` | 1 | Soundness of Fagin's Existential Second-Order Computation Tableau |
| `FaginExistentialSOHurwicz/FaginSpectrumClosure` | 12 | Scholz Finite Spectra Closure |
| `FaginExistentialSOHurwicz/FaginTableau` | 38 | Fagin Computation Tableau Formulas and First-Order Order Combinators |
| `FaginExistentialSOHurwicz/FaginTheorem` | 2 | Fagin's Theorem (`ESO = NP`) |
| `FaginStockmeyer` | 8 | The Fagin–Stockmeyer Theorem |
| `FixedPoint/Semantics` | 95 | First-Order and Second-Order Logic with Simultaneous Least Fixed Points: Semantics |
| `FixedPoint/Syntax` | 145 | First-Order and Second-Order Logic with Simultaneous Least Fixed Points: Syntax |
| `FunctionalMSO` | 8 | Bottom-Up Hintikka Type Assembly for Finite Functional Digraphs |
| `GMSNP` | 4 | Disjoint Unions, Connected Normal Form, and Dichotomy Reduction for GMSNP |
| `HenkinGeneralSemantics/HenkinComprehensionCategoricity` | 28 | Second-Order Logic: Henkin Semantics, Comprehension, Categoricity, and Compactness |
| `HintikkaType` | 11 | Compositional `MSO1` Hintikka Types |
| `Krom` | 22 | Second-Order Krom Logic and Grädel's Upper Bound (`Σ¹_1-KROM ⊆ NL`) |
| `KromSimulation` | 2 | Grädel's Theorem (`Σ¹_1-KROM` Captures `NL` Without `BIT`) |
| `MSO` | 41 | First-Order and Monadic Second-Order Logic on Digraphs |
| `Monadic` | 55 | Monadic Second-Order Logic and MSO Interpretations |
| `MonadicDigraph` | 23 | Monadic Second-Order Logic (`MSO₁`) on Digraphs |
| `MonotoneSNP` | 1 | Feder–Vardi Characterization of Inverse-Homomorphism-Closed SNP |
| `QFInputCursor` | 25 | Quantifier-Free `BIT`-Free Input Cursor over `qfNumericLanguage` |
| `SNP` | 48 | Strict NP (SNP) and Its Descriptive-Complexity Fragments |
| `Syntax` | 106 | Second-Order Logic Syntax, Universal Second-Order Queries, and Monadic Disjunctive Datalog |

### Second-Order Alternation Hierarchy and Prenex Normal Form

`PaperLib.Logic.SecondOrder.AlternationHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/AlternationHierarchy.lean) · 23 public theorems · 29 definitions · 1,067 lines

This module formalizes the prenex second-order quantifier alternation hierarchy (`Σ¹_k`, `Π¹_k`) over Mathlib's `FirstOrder.Language` and `Cslib.Logic.SO` / `Cslib.Logic.ESO`, proves that every second-order sentence is equivalent to a prenex sentence (`exists_prenex_of_so`), and establishes substructure closure for prenex sentences whose first-order matrix is closed under embeddings (`PrenexSentence.realize_of_embedding_downward`).

**Main definitions**

- `PaperLib.Logic.SecondOrder.PrenexSentence`: prenex second-order sentences `PrenexSentence q k L` with `k` alternating blocks of relation quantifiers (`q = true` for `Σ¹_k`, `q = false` for `Π¹_k`).
- `PaperLib.Logic.SecondOrder.PrenexSentence.Realize`, `PaperLib.Logic.SecondOrder.PrenexSentence.neg`, `PaperLib.Logic.SecondOrder.PrenexSentence.toSO`: semantics, duality, and embedding into `SO`.
- `PaperLib.Logic.SecondOrder.PrenexSentence.swapSum`: language-homomorphism swap of the two rightmost summands of `(L₁.sum L₂).sum L₃`.
- `PaperLib.Logic.SecondOrder.Sigma1Definable`, `PaperLib.Logic.SecondOrder.Pi1Definable`: `Σ¹_k`- and `Π¹_k`-definability on finite structures.
- `PaperLib.Logic.SecondOrder.OrderedSigma1Definable`, `PaperLib.Logic.SecondOrder.OrderedPi1Definable`: ordered `Σ¹_k`- and `Π¹_k`-definability.

**Main results**

- `PaperLib.Logic.SecondOrder.exists_prenex_of_so`: every `SO.Sentence` is equivalent on all structures to a prenex second-order sentence.
- `PaperLib.Logic.SecondOrder.PrenexSentence.realize_of_embedding_downward`: every prenex second-order sentence whose first-order matrix is closed under embeddings is itself closed under embeddings (substructures).

**Sources**: [Immerman 1999](https://doi.org/10.1007/978-1-4612-0539-5), *Descriptive Complexity*; [Fagin 1974](https://openalex.org/W3127113455), *Generalized first-order spectra and polynomial-time recognizable sets*; [Stockmeyer 1976](https://doi.org/10.1016/0304-3975(76)90061-x), *The polynomial-time hierarchy*


### First-Order Logic on Finite Words and the Schützenberger–McNaughton–Papert Theorem

`PaperLib.Logic.SecondOrder.BuchiElgotTrakhtenbrot.FirstOrderAperiodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/BuchiElgotTrakhtenbrot/FirstOrderAperiodic.lean) · 6 public theorems · 9 definitions · 919 lines

This module proves that star-free languages are definable in first-order logic `FO(<, (P_a)_{a ∈ α})`, that every first-order definable language over a finite alphabet is recognized by a finite aperiodic monoid (via Ehrenfeucht–Fraïssé games), and combines these with Schützenberger's theorem to establish the full three-way Schützenberger–McNaughton–Papert equivalence and a concrete strict separation `FO < MSO`, under standard Lean axioms.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.wordFO_isDefinable_of_isStarFree`: star-free languages are first-order definable.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.aperiodicMonoidRecognizable_of_wordFO`: first-order definable languages over finite alphabets are recognized by finite aperiodic monoids.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.wordFO_isDefinable_iff_isStarFree`: McNaughton–Papert equivalence (`FO(<, (P_a)_{a ∈ α})` ↔ star-free).
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.isStarFree_iff_aperiodicMonoidRecognizable`: Schützenberger equivalence (star-free ↔ finite aperiodic monoid recognizable).
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.msoFirstOrder_aperiodic_schutzenberger`: combined three-way characterization (`FO ↔ Star-Free ∧ Aperiodic`).
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.exists_msoDefinable_not_wordFODefinable`: strict separation `FO < MSO` via even-length words over `Unit`.

**Sources**: [Schützenberger 1965](https://doi.org/10.1016/s0019-9958(65)90108-7), *On finite monoids having only trivial subgroups*; [McNaughton & Papert 1971](https://zbmath.org/?q=an:0232.94024), *Counter-Free Automata*; [Thomas 1997](https://doi.org/10.1007/978-3-642-59126-6_7), *Languages, Automata, and Logic*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*


### Aperiodic Syntactic Monoids and Schützenberger's Star-Free Theorem

`PaperLib.Logic.SecondOrder.BuchiElgotTrakhtenbrot.StarFreeAperiodic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/BuchiElgotTrakhtenbrot/StarFreeAperiodic.lean) · 2 public theorems · 4 definitions · 1,499 lines

This module proves the equivalence between recognition by a finite aperiodic monoid and finiteness plus aperiodicity of the syntactic monoid, and establishes Schützenberger's theorem (backward direction) showing that every formal language over a finite alphabet recognized by a finite aperiodic monoid is star-free, via elementary induction on semigroup and alphabet cardinality under standard Lean axioms.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.aperiodicMonoidRecognizable_iff_aperiodicSyntacticMonoid`: recognition by a finite aperiodic monoid iff the syntactic monoid is finite and aperiodic.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.isStarFree_of_aperiodicMonoidRecognizable`: Schützenberger's theorem (aperiodic recognition implies star-freeness).

**Sources**: [Schützenberger 1965](https://doi.org/10.1016/s0019-9958(65)90108-7), *On finite monoids having only trivial subgroups*; [McNaughton & Papert 1971](https://zbmath.org/?q=an:0232.94024), *Counter-Free Automata*; [Thomas 1997](https://doi.org/10.1007/978-3-642-59126-6_7), *Languages, Automata, and Logic*


### Weak Monadic Second-Order Logic of One Successor (WS1S) and Automata Decidability

`PaperLib.Logic.SecondOrder.BuchiElgotTrakhtenbrot.WeakMonadicDecidability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/BuchiElgotTrakhtenbrot/WeakMonadicDecidability.lean) · 22 public theorems · 46 definitions · 1,371 lines

This module formalizes Weak Monadic Second-Order Logic of One Successor (`WS1S`), proves automata-closure regularity of all `WS1S`-definable valuation languages via computable finite automata with Boolean operations, projection, and trailing-zero saturation, and establishes computable decidability of both `WS1S` sentences and `WordMSO` satisfiability over finite alphabets under standard Lean axioms.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.ws1sDecide`: computable decision procedure for closed `WS1S` sentences.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.wordMSOSatDecide`: computable satisfiability decision procedure for closed `WordMSO` sentences over finite alphabets.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.weakS1S_decidable_automataClosure`: combined theorem bundling `WS1S` decidability, automata-closure regularity of `WS1S` valuation languages, and computable decidability of `WordMSO` satisfiability.

**Sources**: [Büchi 1960](https://doi.org/10.1002/malq.19600060105), *Weak Second‐Order Arithmetic and Finite Automata*; [Elgot 1961](https://doi.org/10.1090/s0002-9947-1961-0139530-9), *Decision problems of finite automata design and related arithmetics*; [Thomas 1990](https://doi.org/10.1016/b978-0-444-88074-1.50009-3), *Automata on Infinite Objects*; [Thomas 1997](https://doi.org/10.1007/978-3-642-59126-6_7), *Languages, Automata, and Logic*


### Monadic Second-Order Logic on Finite Words and the Büchi–Elgot–Trakhtenbrot Theorem

`PaperLib.Logic.SecondOrder.BuchiElgotTrakhtenbrot.WordMSOAutomata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/BuchiElgotTrakhtenbrot/WordMSOAutomata.lean) · 34 public theorems · 35 definitions · 813 lines

This module establishes the Büchi–Elgot–Trakhtenbrot equivalence between monadic second-order logic `MSO(<, (P_a)_{a ∈ α})` over finite words and regular languages recognized by finite automata, proved under standard Lean axioms on canonical `Mathlib` carriers.

**Main definitions**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.WordMSO`: syntax and semantics of `MSO(<, (P_a)_{a ∈ α})` on finite words.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.WordMSO.IsDefinable` and `PaperLib.Logic.KripkeJoyalGentzenBuchi.WordFO.IsDefinable`: MSO-definability and first-order definability of formal languages.
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.AperiodicMonoidRecognizable`: recognition by a finite aperiodic monoid.

**Main results**

- `PaperLib.Logic.KripkeJoyalGentzenBuchi.buchiElgot_msoFiniteWord_iff_regular`: Büchi–Elgot–Trakhtenbrot theorem (`MSO(<, (P_a)_{a ∈ α})` definability ↔ regularity).
- `PaperLib.Logic.KripkeJoyalGentzenBuchi.buchiElgot_msoNonemptyWord_iff_regular`: nonempty-word definability characterization for languages of nonempty finite words.

**Sources**: [Büchi 1960](https://doi.org/10.1002/malq.19600060105), *Weak Second‐Order Arithmetic and Finite Automata*; [Elgot 1961](https://doi.org/10.1090/s0002-9947-1961-0139530-9), *Decision problems of finite automata design and related arithmetics*; [Schützenberger 1965](https://doi.org/10.1016/s0019-9958(65)90108-7), *On finite monoids having only trivial subgroups*; [Thomas 1997](https://doi.org/10.1007/978-3-642-59126-6_7), *Languages, Automata, and Logic*; [Courcelle & Engelfriet 2012](https://doi.org/10.1017/cbo9780511977619), *Graph Structure and Monadic Second-Order Logic*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*


### Existential Second-Order Logic, Graph Definability, and Cycle Separation

`PaperLib.Logic.SecondOrder.FaginExistentialSOHurwicz.ExistentialSecondOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/FaginExistentialSOHurwicz/ExistentialSecondOrder.lean) · 21 public theorems · 32 definitions · 1,462 lines

Develops existential second-order logic (`PaperLib.Logic.SecondOrder.ExistsSO`) over single-sorted relational signatures with constants, its faithful semantic embedding into full second-order logic and duality with universal second-order sentences (`RelModelTheory.SO.ForallSO`), positive Boolean closure and isomorphism invariance, canonical graph structures, existential second-order definability of 3-colorability, non-connectivity, finite connectivity, and Hamiltonicity, and an Ehrenfeucht–Fraïssé finite-cycle separation ruling out first-order definability of connectivity and non-connectivity.

**Main definitions**

- `PaperLib.Logic.SecondOrder.ExistsSO`: existential second-order sentence `∃ R₀ … R_{k-1}, φ` over `(sig, C)`.
- `PaperLib.Logic.SecondOrder.ExistsSO.Models`: satisfaction of an `ExistsSO` sentence on a relational instance `I`.
- `PaperLib.Logic.SecondOrder.ExistsSO.toSO`: translation into `RelModelTheory.SO.Sentence`.
- `PaperLib.Logic.SecondOrder.ExistsSO.ofSentence`, `PaperLib.Logic.SecondOrder.ExistsSO.and`, `PaperLib.Logic.SecondOrder.ExistsSO.or`: first-order embedding, conjunction, and disjunction.
- `PaperLib.Logic.SecondOrder.graphSig`, `PaperLib.Logic.SecondOrder.graphToRelInstance`, `PaperLib.Logic.SecondOrder.canonicalExtendStructure`, `PaperLib.Logic.SecondOrder.graphLangToRelLHom`: relational graph encoding and canonical structure interpreting base and existential predicates directly on `V`.
- `PaperLib.Logic.SecondOrder.esoThreeColorable`, `PaperLib.Logic.SecondOrder.esoNonConnected`, `PaperLib.Logic.SecondOrder.esoConnected`, `PaperLib.Logic.SecondOrder.esoHamiltonian`: existential second-order graph sentences.

**Main results**

- `PaperLib.Logic.SecondOrder.ExistsSO.models_toSO_iff`, `PaperLib.Logic.SecondOrder.ExistsSO.not_models_iff_forallSO`: equivalence with `SO.Sentence` semantics and duality with `SO.ForallSO`.
- `PaperLib.Logic.SecondOrder.ExistsSO.ofSentence_models_iff`, `PaperLib.Logic.SecondOrder.ExistsSO.and_models_iff`, `PaperLib.Logic.SecondOrder.ExistsSO.or_models_iff`, `PaperLib.Logic.SecondOrder.ExistsSO.Iso.models_iff`: first-order coincidence, positive Boolean closure, and isomorphism invariance.
- `PaperLib.Logic.SecondOrder.existsSO_of_rangeInr_models_iff`, `PaperLib.Logic.SecondOrder.modelsSentence_graphLangToRel_iff`: pure-null satisfaction bridge and graph-language correspondence.
- `PaperLib.Logic.SecondOrder.strictOrder_of_inj_lt`, `PaperLib.Logic.SecondOrder.strictOrder_rank_equiv`: injective-ranking strict total orders and order isomorphism to `Fin (Fintype.card V)`.
- `PaperLib.Logic.SecondOrder.esoThreeColorable_models_iff`, `PaperLib.Logic.SecondOrder.esoNonConnected_models_iff`, `PaperLib.Logic.SecondOrder.esoConnected_models_iff`, `PaperLib.Logic.SecondOrder.esoHamiltonian_models_iff`, `PaperLib.Logic.SecondOrder.existentialSO_monotoneConnectivity_definable`: graph `ESO` definability and Ehrenfeucht–Fraïssé finite-cycle separation from first-order logic.

**Sources**: Hodges 1997, *A Shorter Model Theory*


### Binary Encoding of Finite Relational Structures and `ESO ⊆ NP`

`PaperLib.Logic.SecondOrder.FaginExistentialSOHurwicz.FaginEncoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/FaginExistentialSOHurwicz/FaginEncoding.lean) · 24 public theorems · 20 definitions · 823 lines

Develops canonical finite relational structures (`PaperLib.Logic.SecondOrder.FinRelStruct`), their isomorphism closure (`PaperLib.Logic.SecondOrder.IsIsoClosed`), little-endian base-`n` tuple indexing (`PaperLib.Logic.SecondOrder.tupleIdx`, `PaperLib.Logic.SecondOrder.decodeTuple`), their deterministic binary string encoding (`PaperLib.Logic.SecondOrder.encodeFinRelStruct`), and proves the forward direction of Fagin's theorem (`PaperLib.Logic.SecondOrder.existsSO_models_inNP`): every class of finite relational structures definable by an existential second-order sentence `Ψ : ExistsSO sig Empty` lies in `Computability.InNP`.

**Main definitions**

- `PaperLib.Logic.SecondOrder.FinRelStruct`: canonical finite relational structure over a relational signature `sig` with domain `Fin size` and Boolean predicate truth tables.
- `PaperLib.Logic.SecondOrder.FinRelStruct.toRelInstance` and `PaperLib.Logic.SecondOrder.FinRelStruct.permute`: embedding into `RelInstance` and domain permutation transport.
- `PaperLib.Logic.SecondOrder.IsIsoClosed`: isomorphism closure of a class of finite relational structures.
- `PaperLib.Logic.SecondOrder.tupleIdx` and `PaperLib.Logic.SecondOrder.decodeTuple`: little-endian base-`n` indexing and inverse decoding between `Fin a → Fin n` and `{0, ..., n ^ a - 1}`.
- `PaperLib.Logic.SecondOrder.encodeRelTable`, `PaperLib.Logic.SecondOrder.encodeFinRelStruct`, `PaperLib.Logic.SecondOrder.encStructLen`, and `PaperLib.Logic.SecondOrder.predBlockOffset`: binary encoding `1^n 0 · T₀ ⋯ T_{m-1}` of finite relational structures and its predicate block offsets.

**Main results**

- `PaperLib.Logic.SecondOrder.FinRelStruct.models_existsSO_iff` and `PaperLib.Logic.SecondOrder.FinRelStruct.toRelInstance_isomorphic_permute`: direct existential second-order semantics on `Fin S.size` and isomorphism invariance under domain permutations.
- `PaperLib.Logic.SecondOrder.tupleIdx_decodeTuple`, `PaperLib.Logic.SecondOrder.decodeTuple_tupleIdx`, and `PaperLib.Logic.SecondOrder.tupleIdx_injective`: mutual-inverse bijection laws for base-`n` tuple coding.
- `PaperLib.Logic.SecondOrder.length_encodeFinRelStruct`, `PaperLib.Logic.SecondOrder.getD_encodeFinRelStruct_prefix`, and `PaperLib.Logic.SecondOrder.getD_encodeFinRelStruct_pred`: exact encoding length and bit-level lookup into the unary prefix and predicate truth-table blocks.
- `PaperLib.Logic.SecondOrder.existsSO_models_inNP`: every `ExistsSO`-definable class of finite relational structures over a finite signature lies in `Computability.InNP`.

**Sources**: Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Knuth 1997, *The art of computer programming. Vol. 1: Fundamental algorithms*


### Soundness of Fagin's Existential Second-Order Computation Tableau

`PaperLib.Logic.SecondOrder.FaginExistentialSOHurwicz.FaginSoundness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/FaginExistentialSOHurwicz/FaginSoundness.lean) · 1 public theorems · 6 definitions · 1,314 lines

Proves that any finite relational structure `S` of cardinality `≥ 2` satisfying the existential second-order computation tableau sentence `ctx.esoSentence` belongs to the NP class `K` decided by the underlying polynomial-time verifier (`FaginTableauCtx.models_imp_mem`), under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`models_imp_mem`

**Sources**: [Fagin 1974](https://openalex.org/W3127113455), *Generalized first-order spectra and polynomial-time recognizable sets*; [Immerman 1999](https://doi.org/10.1007/978-1-4612-0539-5), *Descriptive Complexity*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*


### Scholz Finite Spectra Closure

`PaperLib.Logic.SecondOrder.FaginExistentialSOHurwicz.FaginSpectrumClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/FaginExistentialSOHurwicz/FaginSpectrumClosure.lean) · 12 public theorems · 10 definitions · 768 lines

Develops Scholz's finite spectrum `PaperLib.Logic.SecondOrder.FinSpectrum` of a first-order sentence and the class of finite spectra `PaperLib.Logic.SecondOrder.IsFiniteSpectrum` over finite single-sorted signatures, and proves closure under union, intersection, Minkowski sum, product, and base-2 exponentiation (`PaperLib.Logic.SecondOrder.scholzSpectrum_closedUnder_unionInterProdExp`), together with individual closure operations (`IsFiniteSpectrum.union`, `IsFiniteSpectrum.inter`, `IsFiniteSpectrum.add`, `IsFiniteSpectrum.mul`, `IsFiniteSpectrum.two_pow`) and invariance under language equivalence.

**Main definitions**

- `PaperLib.Logic.SecondOrder.FinSpectrum`: the set of positive cardinalities of finite models of a first-order sentence `φ : L.Sentence`.
- `PaperLib.Logic.SecondOrder.IsFiniteSpectrum`: the predicate asserting that `S : Set ℕ` equals `FinSpectrum L φ` for some finite first-order language `L` and sentence `φ : L.Sentence`.

**Main results**

- `PaperLib.Logic.SecondOrder.mem_finSpectrum_of_card`: any nonempty finite `L`-model in an arbitrary universe contributes its cardinality to `FinSpectrum L φ`.
- `PaperLib.Logic.SecondOrder.finSpectrum_lequiv_onSentence`: language equivalences preserve `FinSpectrum`.
- `PaperLib.Logic.SecondOrder.isFiniteSpectrum_finSpectrum`: any finite language in arbitrary symbol universes yields an `IsFiniteSpectrum` set.
- `PaperLib.Logic.SecondOrder.IsFiniteSpectrum.union`, `PaperLib.Logic.SecondOrder.IsFiniteSpectrum.inter`, `PaperLib.Logic.SecondOrder.IsFiniteSpectrum.add`, `PaperLib.Logic.SecondOrder.IsFiniteSpectrum.mul`, `PaperLib.Logic.SecondOrder.IsFiniteSpectrum.two_pow`: individual closure laws for finite spectra.
- `PaperLib.Logic.SecondOrder.scholzSpectrum_closedUnder_unionInterProdExp`: combined Scholz finite-spectrum closure theorem.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Fagin Computation Tableau Formulas and First-Order Order Combinators

`PaperLib.Logic.SecondOrder.FaginExistentialSOHurwicz.FaginTableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/FaginExistentialSOHurwicz/FaginTableau.lean) · 38 public theorems · 53 definitions · 1,368 lines

Develops first-order vector quantifiers (`fAllVec`, `fExVec`), lexicographic order and successor formulas over `D`-tuples (`fMinVec`, `fMaxVec`, `fLtVec`, `fSuccVec`), small-domain `ESO` classification (`esoSmallClass`), micro-machine halting uniqueness (`microCompiled_halt_unique`), and the existential second-order computation tableau sentence (`FaginTableauCtx.esoSentence`) for a compiled polynomial-time verifier under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`FBF`, `fTop`, `fPred`, `fFresh`, `fEq`, `fBigAnd`, `fBigOr`, `realize_fBigAnd`, `realize_fBigOr`, `fAppend`, `fAppend_apply`, `fAppend_zero`, `snoc_fAppend`, `fAppend_castAdd`, `fAppend_natAdd`, `fAllVec`, `fExVec`, `realize_fAllVec`, `realize_fExVec`, `realize_fFresh`, `realize_fPred`, `realize_fEq`, `fAllVec0`, `fExVec0`, `realize_fAllVec0`, `realize_fExVec0`, `fStrictOrd`, `realize_fStrictOrd`, `fMin`, `fMax`, `fSucc`, `fEqVec`, `fMinVec`, `fMaxVec`, `fLtVec`, `fSuccVec`, `realize_fOrd_helpers`, `realize_fEqVec`, `realize_fVec_order`, `exists_pow_gt_poly` …

**Sources**: [Fagin 1974](https://openalex.org/W3127113455), *Generalized first-order spectra and polynomial-time recognizable sets*; [Immerman 1999](https://doi.org/10.1007/978-1-4612-0539-5), *Descriptive Complexity*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*


### Fagin's Theorem (`ESO = NP`)

`PaperLib.Logic.SecondOrder.FaginExistentialSOHurwicz.FaginTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/FaginExistentialSOHurwicz/FaginTheorem.lean) · 2 public theorems · 3 definitions · 1,166 lines

Proves completeness of Fagin's existential second-order computation tableau (`PaperLib.Logic.SecondOrder.FaginTableauCtx.mem_imp_models`) and combines it with tableau soundness (`Logic.LindstromFaginJankov.FaginTableauCtx.models_imp_mem`), small-domain classification (`Logic.LindstromFaginJankov.esoSmallClass_models_iff`), and polynomial-time verification of existential second-order sentences (`Logic.LindstromFaginJankov.existsSO_models_inNP`) to establish **Fagin's Theorem** (`PaperLib.Logic.SecondOrder.faginEncoding_ndtmAcceptingTableau_asESO`): over any finite relational signature `sig`, an isomorphism-closed class `K` of finite relational structures lies in `Computability.InNP` if and only if it is definable by an existential second-order sentence `Ψ : ExistsSO sig Empty`.

**Main results**

- `PaperLib.Logic.SecondOrder.FaginTableauCtx.mem_imp_models`: completeness of Fagin's computation tableau on finite structures of size at least `2`.
- `PaperLib.Logic.SecondOrder.faginEncoding_ndtmAcceptingTableau_asESO`: Fagin's theorem (`ESO = NP`) characterizing `Computability.InNP` on finite relational structures by `ExistsSO` definability.

**Sources**: [Fagin 1974](https://openalex.org/W3127113455), *Generalized first-order spectra and polynomial-time recognizable sets*; [Immerman 1999](https://doi.org/10.1007/978-1-4612-0539-5), *Descriptive Complexity*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*


### The Fagin–Stockmeyer Theorem

`PaperLib.Logic.SecondOrder.FaginStockmeyer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/FaginStockmeyer.lean) · 8 public theorems · 8 definitions · 1,339 lines

This module proves the Fagin–Stockmeyer characterization of the polynomial-time hierarchy by the second-order quantifier alternation hierarchy (`Σ¹_k`, `Π¹_k`):

- **Unordered finite structures**: for every finite relational vocabulary `v` and every `k ≥ 1`, an isomorphism-closed class `K` is `Σ¹_k`-definable iff `v.queryLanguage K ∈ Σ^p_k`, and `Π¹_k`-definable iff `v.queryLanguage K ∈ Π^p_k`.
- **Canonically ordered finite structures**: for every finite relational vocabulary `v` and every `k ≥ 1`, an ordered query `K` is ordered `Σ¹_k`-definable iff `K.encodedLanguage v ∈ Σ^p_k`, and ordered `Π¹_k`-definable iff `K.encodedLanguage v ∈ Π^p_k`.

**Main results**

- `PaperLib.Logic.SecondOrder.PrenexSentence.queryLanguage_mem_PH`: unordered upper bound.
- `PaperLib.Logic.SecondOrder.PrenexSentence.ordered_encodedLanguage_mem_PH`: ordered upper bound.
- `PaperLib.Logic.SecondOrder.orderedDefinable_of_mem_PH`: ordered lower bound for `k ≥ 1`.
- `PaperLib.Logic.SecondOrder.definable_of_queryLanguage_mem_PH`: unordered lower bound for `k ≥ 1`.
- `PaperLib.Logic.SecondOrder.sigma1Definable_iff_queryLanguage_mem_SigmaP`, `PaperLib.Logic.SecondOrder.pi1Definable_iff_queryLanguage_mem_PiP`: **Fagin–Stockmeyer theorem** on all finite relational structures.
- `PaperLib.Logic.SecondOrder.orderedSigma1Definable_iff_encodedLanguage_mem_SigmaP`, `PaperLib.Logic.SecondOrder.orderedPi1Definable_iff_encodedLanguage_mem_PiP`: **ordered Fagin–Stockmeyer theorem** on canonically ordered finite structures.

**Sources**: [Immerman 1999](https://doi.org/10.1007/978-1-4612-0539-5), *Descriptive Complexity*; [Fagin 1974](https://openalex.org/W3127113455), *Generalized first-order spectra and polynomial-time recognizable sets*; [Stockmeyer 1976](https://doi.org/10.1016/0304-3975(76)90061-x), *The polynomial-time hierarchy*


### First-Order and Second-Order Logic with Simultaneous Least Fixed Points: Semantics

`PaperLib.Logic.SecondOrder.FixedPoint.Semantics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/FixedPoint/Semantics.lean) · 95 public theorems · 23 definitions · 1,490 lines

Flags: 1 formalization caveat

This module defines Tarski semantics (`SOLFPFormula.Realize`), model abstractions via Galois connections into complete lattices (`ModelAbstraction`, `definableModelAbstraction`), abstract semantics (`SOLFPFormula.AbstractRealize`), substitution and dualization semantics, polarity monotonicity/antitonicity, and fixed-point operator monotonicity for $\mathrm{SO}[\mathrm{LFP}^{\mathrm{SIM}}]$.

**Main definitions**

- `PaperLib.Logic.SecondOrder.FixedPoint.PredInterp`: predicate-variable interpretations, simultaneous/single extensions, pullbacks, and pointwise negation.
- `PaperLib.Logic.SecondOrder.FixedPoint.rawLfp`, `SOLFPFormula.Realize`, `SOLFPFormula.simFixedPointOpFun`, `SOLFPFormula.closedSimFixedPointOpFun`, `SOLFPFormula.Models`, `SOLFPFormula.Valid`, `SOLFPFormula.Equiv`: Tarski semantics.
- `PaperLib.Logic.SecondOrder.FixedPoint.ModelAbstraction`, `ComplementClosed`, `definableModelAbstraction`: Galois-connection and Moore-family definable model abstractions.
- `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula.AbstractRealize`, `abstractSimFixedPointOpFun`, `AbstractModels`, `AbstractValid`, `AbstractEquiv`: abstract semantics $(\mathcal{M}, G) \models_a \varphi$.

**Main results**

- `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula.abstractRealize_standard`, `abstractRealize_iff_realize_of_isFO`: agreement of abstract and Tarski semantics on the standard abstraction and on $\mathrm{FO}$.
- `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula.abstractRealize_substBound`, `abstractRealize_substPred`, `abstractRealize_dualPred_of_isSO`: substitution and dualization.
- `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula.abstractRealize_mono_of_occursPos`, `abstractRealize_anti_of_occursNeg`, `realize_mono_of_occursPos`, `realize_anti_of_occursNeg`: polarity monotonicity and antitonicity.
- `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula.monotone_simFixedPointOpFun`, `monotone_abstractSimFixedPointOpFun`: monotonicity of simultaneous LFP operators.

**Literature-linked results**

- *theorem, close match* — Agreement of abstract and concrete semantics on FO formulas, syntactic positivity monotonicity/antitonicity, and monotonicity of simultaneous fixed-point operators. (5 declarations; Gurevich & Shelah 1986; Libkin 2004)

**Sources**: [Moschovakis 1974](https://doi.org/10.1016/s0049-237x(08)x7092-2), *Elementary Induction on Abstract Structures*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gurevich & Shelah 1986](https://doi.org/10.1016/0168-0072(86)90055-2), *Fixed-point extensions of first-order logic*


### First-Order and Second-Order Logic with Simultaneous Least Fixed Points: Syntax

`PaperLib.Logic.SecondOrder.FixedPoint.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/FixedPoint/Syntax.lean) · 145 public theorems · 53 definitions · 1,456 lines

This module defines the syntax of second-order logic with simultaneous least fixed points $\mathrm{SO}[\mathrm{LFP}^{\mathrm{SIM}}]$ (`PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula`) over an arbitrary single-sorted first-order language `L : FirstOrder.Language.{u, v}`, encompassing classical first-order logic ($\mathrm{FO}$), second-order logic ($\mathrm{SO}$), and least fixed-point logics ($\mathrm{FO}[\mathrm{LFP}]$ and $\mathrm{FO}[\mathrm{LFP}^{\mathrm{SIM}}]$) as syntactic fragments.

**Main definitions**

- `PaperLib.Logic.SecondOrder.FixedPoint.PredSig`, `PaperLib.Logic.SecondOrder.FixedPoint.EmptyPred`, `PaperLib.Logic.SecondOrder.FixedPoint.FinPred`, `PaperLib.Logic.SecondOrder.FixedPoint.SimPred`, `PaperLib.Logic.SecondOrder.FixedPoint.OptionPred`, `PaperLib.Logic.SecondOrder.FixedPoint.PredHom`: arity-indexed predicate-variable signatures, finite and simultaneous extensions, and signature morphisms.
- `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula`: inductive syntax of $\mathrm{SO}[\mathrm{LFP}^{\mathrm{SIM}}]$ formulas over `L` with free individual variables `α`, predicate variables `P : PredSig`, and `n` de Bruijn bound individual variables (`Fin n`).
- Derived connectives and quantifiers (`neg`, `top`, `and`, `or`, `iff`, `ex`, `exPred`, `conjList`, `disjList`, `alls`, `exs`, `exsPred`, `allsPred`), embeddings from and into `L.BoundedFormula` (`ofBoundedFormula`, `toBoundedFormula`), individual and predicate substitutions (`relabel`, `castLE`, `substBound`, `mapPred`, `substPredHom`, `substPred`), and syntactic dualization (`dualPred`).
- Syntactic fragment predicates (`IsQF`, `IsPrenexExistential`, `IsFO`, `IsPureFO`, `IsSO`, `IsUnaryLFP`, `IsLFP`), free-variable predicates (`Term.NoFreeVars`, `SOLFPFormula.NoFreeVars`), and polarity / well-formedness predicates (`OccursPos`, `OccursNeg`, `IsWellFormed`).

**Main results**

- `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula.occursPos_dualPred_iff`: syntactic dualization swaps positive and negative predicate-variable occurrences.
- `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula.isWellFormed_mapPred`, `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula.isWellFormed_substBound`, `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula.isWellFormed_substPred_of_isSO`: preservation of positivity well-formedness under predicate renaming, bound-variable substitution, and simultaneous predicate substitution.
- `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula.noFreeVars_substBound`, `PaperLib.Logic.SecondOrder.FixedPoint.SOLFPFormula.noFreeVars_substPred`: closure of free-variable-free formulas under individual and predicate substitutions.

**Literature-linked results**

- *theorem, close match* — Preservation of syntactic polarity and positivity well-formedness under dualization and individual/predicate substitutions. (3 declarations; Libkin 2004)

**Sources**: [Moschovakis 1974](https://doi.org/10.1016/s0049-237x(08)x7092-2), *Elementary Induction on Abstract Structures*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Grädel & Walukiewicz 2003](https://doi.org/10.1109/lics.1999.782585), *Guarded fixed point logic*; [Gurevich & Shelah 1986](https://doi.org/10.1016/0168-0072(86)90055-2), *Fixed-point extensions of first-order logic*


### Bottom-Up Hintikka Type Assembly for Finite Functional Digraphs

`PaperLib.Logic.SecondOrder.FunctionalMSO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/FunctionalMSO.lean) · 8 public theorems · 9 definitions · 1,406 lines

This module proves that the `MSO1` Hintikka type of any finite functional digraph `D_f = (Fin N, {(x, f x)})` can be computed bottom-up from its rooted trees, periodic cycles, and disjoint components via the five finite operations of `PaperLib.Logic.SecondOrder.HintikkaType`.

**Main definitions**

- `PaperLib.FunctionalMSO.isPeriodicFin`, `isOrbitMinFin`: Boolean tests for periodicity and canonical orbit representatives on `Fin N`.
- `PaperLib.FunctionalMSO.treeStep`, `orbitComponentType`, `assembleFunctionalType`: explicit finite-table bottom-up computation of the `MSO1` Hintikka type of `f : Fin N → Fin N`.

**Main results**

- `PaperLib.FunctionalMSO.isPeriodicFin_eq_true_iff`: exact characterization of `isPeriodicFin`.
- `PaperLib.FunctionalMSO.typeOf_functional_eq_assemble`: for every `f : Fin N → Fin N`, `assembleFunctionalType q N f = typeOf q 0 (fun x y ↦ f x = y) Fin.elim0`.

**Sources**: [Downey & Fellows 2013](https://doi.org/10.1007/978-1-4471-5559-1), *Fundamentals of Parameterized Complexity*; [Courcelle 1990](https://doi.org/10.1016/0890-5401(90)90043-h), *The monadic second-order logic of graphs. I: Recognizable sets of finite graphs*


### Disjoint Unions, Connected Normal Form, and Dichotomy Reduction for GMSNP

`PaperLib.Logic.SecondOrder.GMSNP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/GMSNP.lean) · 4 public theorems · 1 definitions · 1,096 lines

This module establishes the structural properties of Guarded Monotone SNP (`GMSNP`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Connected `GMSNP` sentences with positive-arity relations are closed under disjoint unions.
- Every `GMSNP` sentence with positive-arity relations decomposes into a finite disjunction of connected `GMSNP` sentences.
- Bodirsky's disjoint-union characterization: `SAT(Φ)` is closed under disjoint unions iff `Φ` is logically equivalent on finite structures to a connected `GMSNP` sentence.
- Bodirsky–Knäuer–Starke dichotomy reduction: the `P` vs `NP`-complete dichotomy holds for all `GMSNP` sentences iff it holds for all connected `GMSNP` sentences.

**Main results**

- `PaperLib.Logic.SNP.Sentence.realize_disjointUnion`: disjoint-union closure of connected `GMSNP`.
- `PaperLib.Logic.SNP.Sentence.exists_connected_disj_of_gmsnp`: connected disjunctive decomposition.
- `PaperLib.Logic.SNP.Sentence.disjointUnionClosed_iff_exists_connected`: Bodirsky's disjoint-union characterization for `GMSNP`.
- `PaperLib.Logic.SNP.Sentence.gmsnp_dichotomy_iff_connected`: the `GMSNP` `P` vs `NP`-complete dichotomy reduces to connected `GMSNP` sentences.

**Sources**: [Bodirsky, Knäuer & Starke 2020](https://doi.org/10.1007/978-3-030-51466-2_13), *ASNP: A Tame Fragment of Existential Second-Order Logic*; [Bodirsky 2012](https://doi.org/10.48550/arxiv.1201.0856), *Complexity Classification in Infinite-Domain Constraint Satisfaction*


### Second-Order Logic: Henkin Semantics, Comprehension, Categoricity, and Compactness

`PaperLib.Logic.SecondOrder.HenkinGeneralSemantics.HenkinComprehensionCategoricity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/HenkinGeneralSemantics/HenkinComprehensionCategoricity.lean) · 28 public theorems · 82 definitions · 1,403 lines

Full and Henkin semantics for second-order logic, Dedekind categoricity for `PA₂`, real continuum categoricity for `RCOF₂`, faithful multi-sorted translation with extensionality and comprehension, Henkin compactness, downward Löwenheim–Skolem, countable non-standard models, and non-compactness of full semantics. Proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`SOSort`, `SOBoundedFormula`, `SOFormula`, `SOSentence`, `SOTheory`, `FullSortCarrier`, `RealizeH`, `bvarOfFinInd`, `FullSOStructure`, `FullSOStructure.ModelsSentence`, `FullSOStructure.modelsTheory_iff`, `relSOSentenceToSO`, `HenkinSecondOrderStructure`, `HenkinSecondOrderStructure.modelsTheory_iff`, `henkin_comprehension_spec`, `HasSecondOrderChoice`, `fullSOStructure_hasSecondOrderChoice`, `peanoSOLang`, `peanoZero`, `peanoSucc`, `peanoNumeral`, `natPeanoStructure`, `pa2ZeroNotSucc`, `pa2SuccInj`, `pa2Induction`, `pa2Theory`, `modelsHenkin_pa2Theory_iff`, `modelsFull_pa2Theory_iff`, `henkin_pa2_induction`, `fullPeanoSecondOrder_unique_iso_nat`, `fullPeanoSecondOrder_categorical_iso`, `nat_fullPA2_witness`, `orderedFieldSOLang`, `ofZero`, `ofOne`, `ofAdd`, `ofMul`, `ofLe`, `orderedFieldStructureOfField`, `orderedFieldAxioms` …

**Sources**: [Henkin 1950](https://doi.org/10.2307/2266967), *Completeness in the theory of types*; [Dedekind 1888](https://doi.org/10.24355/dbbs.084-200902200100-1), *Was sind und was sollen die Zahlen?*; [Shapiro 2000](https://doi.org/10.1093/0198250290.001.0001), *Foundations without Foundationalism*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*


### Compositional `MSO1` Hintikka Types

`PaperLib.Logic.SecondOrder.HintikkaType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/HintikkaType.lean) · 11 public theorems · 11 definitions · 505 lines

This module develops finite compositional Hintikka types for pure-set `MSO1` formulas on finite colored digraphs. It defines `HintikkaType q p` together with formula evaluation (`evalMSO1`) and five compositional operations (`emptyType`, `singletonType`, `disjointUnion`, `addEdges`, `relabel`), and proves semantic soundness and exact compositionality laws for these operations.

**Main definitions**

- `PaperLib.FunctionalMSO.HintikkaType`: the finite `MSO1` Hintikka type of rank `q` and `p` colors.
- `PaperLib.FunctionalMSO.typeOf`: the `MSO1` Hintikka type of a finite colored digraph.
- `PaperLib.FunctionalMSO.emptyType`, `singletonType`, `disjointUnion`, `addEdges`, `relabel`, `evalMSO1`: compositional operations and formula evaluation on `HintikkaType`.

**Main results**

- `PaperLib.FunctionalMSO.evalMSO1_typeOf`: semantic soundness of `evalMSO1`.
- `PaperLib.FunctionalMSO.typeOf_iso`, `typeOf_empty`, `typeOf_singleton`, `typeOf_disjointUnion`, `typeOf_addEdges`, `typeOf_relabel`: exact compositionality laws.

**Sources**: [Downey & Fellows 2013](https://doi.org/10.1007/978-1-4471-5559-1), *Fundamentals of Parameterized Complexity*; [Shelah 1975](https://doi.org/10.2307/1971037), *The Monadic Theory of Order*; [Courcelle 1990](https://doi.org/10.1016/0890-5401(90)90043-h), *The monadic second-order logic of graphs. I: Recognizable sets of finite graphs*


### Second-Order Krom Logic and Grädel's Upper Bound (`Σ¹_1-KROM ⊆ NL`)

`PaperLib.Logic.SecondOrder.Krom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/Krom.lean) · 22 public theorems · 41 definitions · 1,276 lines

This module defines second-order Krom logic (`SO-KROM`) and its existential fragment (`Σ¹_1-KROM`), proves substructure closure for arbitrary `SO-KROM` sentences (`KromSentence.realize_of_embedding`), and establishes the upper-bound half of Grädel's theorem (1992): every existential second-order Krom sentence over a finite relational vocabulary expanded with `FO.Ordered.qfNumericLanguage` (`≤`, successor, `0`, `max`, without `BIT`) defines an ordered query whose encoded language lies in `NL` (`ESOKromSentence.encodedLanguage_mem_NL`).

**Main definitions**

- `PaperLib.Logic.SecondOrder.KromAtom`, `PaperLib.Logic.SecondOrder.KromLit`, `PaperLib.Logic.SecondOrder.KromClause`: second-order Krom atoms, literals, and clauses with quantifier-free first-order guards and at most two second-order literals.
- `PaperLib.Logic.SecondOrder.KromPrefix`, `PaperLib.Logic.SecondOrder.KromSentence`: general prenex second-order Krom sentences (`SO-KROM`).
- `PaperLib.Logic.SecondOrder.ESOKromSentence`: existential second-order Krom sentences (`Σ¹_1-KROM`).
- `PaperLib.Logic.SecondOrder.QFOrderedKromDefinable`: definability of ordered queries by `ESOKromSentence` over `L.sum FO.Ordered.qfNumericLanguage` (without `BIT`).

**Main results**

- `PaperLib.Logic.SecondOrder.KromSentence.realize_of_embedding`: `SO-KROM` is closed under substructures (embeddings).
- `PaperLib.Logic.SecondOrder.ESOKromSentence.tcDefinable`: every `Σ¹_1-KROM` sentence over `L.sum FO.Ordered.qfNumericLanguage` is `FO(TC)`-definable.
- `PaperLib.Logic.SecondOrder.ESOKromSentence.encodedLanguage_mem_NL`: **Grädel's upper bound** (`Σ¹_1-KROM ⊆ NL`) on canonically ordered finite structures.

**Sources**: [Grädel 1992](https://doi.org/10.1016/0304-3975(92)90149-a), *Capturing complexity classes by fragments of second-order logic*; [Aspvall, Plass & Tarjan 1979](https://doi.org/10.1016/0020-0190(79)90002-4), *A linear-time algorithm for testing the truth of certain quantified boolean formulas*


### Grädel's Theorem (`Σ¹_1-KROM` Captures `NL` Without `BIT`)

`PaperLib.Logic.SecondOrder.KromSimulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/KromSimulation.lean) · 2 public theorems · 32 definitions · 1,493 lines

This module proves the lower-bound half of Grädel's theorem (1992) and combines it with `PaperLib.Logic.SecondOrder.Krom` to obtain the complete descriptive complexity characterization: on canonically ordered finite relational structures equipped with `≤`, successor, `0`, and `max` (using `FO.Ordered.qfNumericLanguage`, with **no** `BIT` predicate), existential second-order Krom logic (`Σ¹_1-KROM`) captures nondeterministic logarithmic space (`NL`).

**Main results**

- `PaperLib.Logic.SecondOrder.ESOKromSentence.of_encodedLanguage_mem_NL`: **Grädel's lower bound** (`NL ⊆ Σ¹_1-KROM` over `L.sum FO.Ordered.qfNumericLanguage`, without `BIT`).
- `PaperLib.Logic.SecondOrder.qfOrderedKromDefinable_iff_encodedLanguage_mem_NL`: **Grädel's theorem** (`Σ¹_1-KROM` captures `NL` on canonically ordered finite structures).

**Sources**: [Grädel 1992](https://doi.org/10.1016/0304-3975(92)90149-a), *Capturing complexity classes by fragments of second-order logic*


### First-Order and Monadic Second-Order Logic on Digraphs

`PaperLib.Logic.SecondOrder.MSO` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/MSO.lean) · 41 public theorems · 32 definitions · 955 lines

This module formalizes first-order logic `FO(=, →)` with quantifier-alternation fragments `FOΣ_i` and `FOΠ_i`, monadic second-order logic `MSO2` on digraphs (quantifying over vertices, edges, vertex sets, and edge sets), and pure-set `MSO1`, together with the semantics-preserving translation from `MSO2` to `MSO1` over functional digraphs `D_f = (V, {(x, f x)})`.

**Main definitions**

- `PaperLib.FunctionalMSO.FOFormula`, `QFFOFormula`, `PrenexFO`, `InFOSigma`, `InFOPi`: first-order logic over `(=, →)` and its bounded quantifier-alternation fragments.
- `PaperLib.FunctionalMSO.MSO2Formula`, `MSO2Sentence`: monadic second-order logic on digraphs with vertex, edge, vertex-set, and edge-set quantification.
- `PaperLib.FunctionalMSO.MSO1Formula`: pure-set monadic second-order logic with subset and edge-existence atoms.
- `PaperLib.FunctionalMSO.MSO2Formula.toMSO1`, `functionalEnv`: translation of `MSO2` formulas to `MSO1` over functional digraphs.

**Main results**

- `PaperLib.FunctionalMSO.PrenexFO.eval_neg`, `eval_weaken`, `eval_conj`, `eval_disj`: closure of `FOΣ_i` and `FOΠ_i` under Boolean operations and alternation-depth weakening.
- `PaperLib.FunctionalMSO.eval_toMSO1`: every `MSO2` formula on a functional digraph is equivalent to its `MSO1` translation.

**Sources**: [Downey & Fellows 2013](https://doi.org/10.1007/978-1-4471-5559-1), *Fundamentals of Parameterized Complexity*; [Courcelle 1990](https://doi.org/10.1016/0890-5401(90)90043-h), *The monadic second-order logic of graphs. I: Recognizable sets of finite graphs*


### Monadic Second-Order Logic and MSO Interpretations

`PaperLib.Logic.SecondOrder.Monadic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/Monadic.lean) · 55 public theorems · 39 definitions · 1,492 lines

This module develops monadic second-order logic (`RelModelTheory.MSO`) over relational signatures and instances with constants, proves faithful embeddings between first-order logic, monadic disjunctive datalog (`RelModelTheory.MDDLQuery`), monadic second-order logic, and full second-order logic (`RelModelTheory.SO`), and defines first-order-definable MSO interpretations (`RelModelTheory.MSOInterpretation`) together with formula translation and the preservation theorem.

**Public declarations** (extracted from source; the module docstring lists none)

`BoundedFormula`, `Formula`, `Sentence`, `not`, `not_def`, `topForm`, `topForm_def`, `and`, `and_def`, `or`, `or_def`, `ex`, `ex_def`, `exSet`, `exSet_def`, `evalSet`, `evalSet_def`, `evalSet_inl`, `evalSet_inr`, `Realize`, `realize_falsum`, `realize_equal`, `realize_rel`, `realize_top`, `realize_memSet`, `realize_imp`, `realize_all`, `realize_allSet`, `realize_not`, `realize_topForm`, `realize_and`, `realize_or`, `realize_ex`, `realize_exSet`, `realize_memSet_inr_inl`, `realize_memSet_inr_inr`, `Models`, `models_def`, `models_iff`, `BoundedFormula.iso_realize_iff` …

**Sources**: [Courcelle & Engelfriet 2012](https://doi.org/10.1017/cbo9780511977619), *Graph Structure and Monadic Second-Order Logic*; [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*


### Monadic Second-Order Logic (`MSO₁`) on Digraphs

`PaperLib.Logic.SecondOrder.MonadicDigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/MonadicDigraph.lean) · 23 public theorems · 20 definitions · 620 lines

This module formalizes monadic second-order logic with vertex-set quantification (`MSO₁`) over directed graphs `Digraph V` under standard Lean axioms, together with binary formula encodings and explicit `MSO₁` sentences for proper `k`-colorability:

1. **Syntax and semantics**: `PaperLib.GraphMSO.Formula m n` with `m` free first-order (vertex) variables in `Fin m` and `n` free monadic second-order (vertex-set) variables in `Fin n`, atomic predicates `eq`, `adj`, and `mem`, Boolean connectives, existential/universal vertex and set quantifiers, `PaperLib.GraphMSO.Sentence`, `PaperLib.GraphMSO.Formula.size`, and `PaperLib.GraphMSO.Formula.Realize` on `Digraph V`.
2. **Isomorphism invariance**: `PaperLib.GraphMSO.Formula.realize_digraphIso_iff` and `PaperLib.GraphMSO.Sentence.realize_digraphIso_iff`.
3. **Binary encoding of formulas and sentences**: injective Gödel/prefix bit-list encodings `PaperLib.GraphMSO.encFormula` and `PaperLib.GraphMSO.encSentence`.
4. **Definability of `k`-coloring**: explicit `MSO₁` sentences `PaperLib.GraphMSO.digraphColorable k` (proper `k`-coloring of a digraph) and `PaperLib.GraphMSO.mixedEncodedColorable k` (proper `k`-coloring of a mixed graph encoded via symmetric edges `D(x,y) ∧ D(y,x)` and strict arcs `D(x,y) ∧ ¬ D(y,x)`), with semantic equivalence theorems and linear/quadratic formula-size bounds in `k`.

**Main definitions**

- `PaperLib.GraphMSO.Formula`, `PaperLib.GraphMSO.Sentence`: `MSO₁` formulas and sentences.
- `PaperLib.GraphMSO.Formula.Realize`, `PaperLib.GraphMSO.Sentence.Realize`: satisfaction on `Digraph V`.
- `PaperLib.GraphMSO.Formula.size`: syntactic size of an `MSO₁` formula.
- `PaperLib.GraphMSO.encFormula`, `PaperLib.GraphMSO.encSentence`: injective binary encodings.
- `PaperLib.GraphMSO.digraphColorable`, `PaperLib.GraphMSO.mixedEncodedColorable`: `MSO₁` sentences expressing `k`-coloring and mixed-graph `k`-coloring on encoded digraphs.

**Main results**

- `PaperLib.GraphMSO.Sentence.realize_digraphIso_iff`: `MSO₁` truth is invariant under `PaperLib.Digraph.DigraphIso`.
- `PaperLib.GraphMSO.realize_digraphColorable_iff`: `(digraphColorable k).Realize D` holds iff `∃ c : V → Fin k, ∀ u v, D.Adj u v → c u ≠ c v`.
- `PaperLib.GraphMSO.realize_mixedEncodedColorable_iff`: `(mixedEncodedColorable k).Realize D` holds iff `∃ c : V → Fin k`, symmetric arcs get distinct colors and one-way arcs strictly increase color.

**Sources**: [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Courcelle & Engelfriet 2012](https://doi.org/10.1017/cbo9780511977619), *Graph Structure and Monadic Second-Order Logic*


### Feder–Vardi Characterization of Inverse-Homomorphism-Closed SNP

`PaperLib.Logic.SecondOrder.MonotoneSNP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/MonotoneSNP.lean) · 1 public theorems · 3 definitions · 1,014 lines

This module proves the Feder–Vardi theorem (LICS 2003) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): for any SNP sentence `Φ` over a relational language `L`, the class of finite models of `Φ` is closed under inverse homomorphisms if and only if `Φ` is logically equivalent on finite structures to a monotone SNP sentence without inequality.

**Main results**

- `PaperLib.Logic.SNP.Sentence.invHomClosed_iff_exists_monotone_withoutIneq`: an SNP sentence `Φ` has `SAT(Φ)` closed under inverse homomorphisms on finite structures iff `Φ` is logically equivalent on finite structures to a monotone SNP sentence without inequality.

**Sources**: [Feder & Vardi 2003](https://doi.org/10.1109/lics.2003.1210071), *Homomorphism closed vs. existential positive*


### Quantifier-Free `BIT`-Free Input Cursor over `qfNumericLanguage`

`PaperLib.Logic.SecondOrder.QFInputCursor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/QFInputCursor.lean) · 25 public theorems · 18 definitions · 1,366 lines

This module constructs a quantifier-free, `BIT`-free input cursor over `L.sum FO.Ordered.qfNumericLanguage` (`≤`, successor, `0`, `max`) for canonically encoded finite relational structures `encStructure (FO.Ordered.encode v M)`. Every input-tape head position `0 ≤ p ≤ w.length + 1` is uniquely represented by a finite tag `CursorTag v` and a `K`-tuple `pos : Fin K → Fin M.size` (`1 ≤ K`, `∀ m, v.arity m ≤ K`), such that:

- Moving the cursor by `-1`, `0`, or `+1` (`inputMove`) is expressed by a quantifier-free formula `cursorMoveQF` using only `0`, `max`, equality, and carry successor (`QFNumeric.onFullTuple`).
- Reading the input symbol (`inputAt`) is expressed by a quantifier-free formula `cursorReadsQF` using only atomic relation lookups in `L`.

**Main definitions**

- `PaperLib.Logic.SecondOrder.QFInputCursor.QFLang`: `L.sum FO.Ordered.qfNumericLanguage`.
- `PaperLib.Logic.SecondOrder.QFInputCursor.qfTupleEq`, `PaperLib.Logic.SecondOrder.QFInputCursor.qfTupleSucc`: quantifier-free `K`-tuple equality and carry successor.
- `PaperLib.Logic.SecondOrder.QFInputCursor.CursorTag`, `PaperLib.Logic.SecondOrder.QFInputCursor.cursorValid`, `PaperLib.Logic.SecondOrder.QFInputCursor.cursorPos`: finite cursor tags, validity, and exact position semantics.
- `PaperLib.Logic.SecondOrder.QFInputCursor.cursorValidQF`, `PaperLib.Logic.SecondOrder.QFInputCursor.cursorMoveQF`, `PaperLib.Logic.SecondOrder.QFInputCursor.cursorReadsQF`: quantifier-free cursor formulas.

**Main results**

- `PaperLib.Logic.SecondOrder.QFInputCursor.cursorPos_eq_iff`: injectivity of `cursorPos` on valid cursors.
- `PaperLib.Logic.SecondOrder.QFInputCursor.exists_cursor_of_le_length_succ`: surjectivity of `cursorPos` onto `{0, …, w.length + 1}`.
- `PaperLib.Logic.SecondOrder.QFInputCursor.realize_cursorMoveQF`: exact `inputMove` semantics.
- `PaperLib.Logic.SecondOrder.QFInputCursor.realize_cursorReadsQF`: exact `inputAt` semantics.

**Sources**: [Grädel 1992](https://doi.org/10.1016/0304-3975(92)90149-a), *Capturing complexity classes by fragments of second-order logic*


### Strict NP (SNP) and Its Descriptive-Complexity Fragments

`PaperLib.Logic.SecondOrder.SNP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/SNP.lean) · 48 public theorems · 58 definitions · 1,261 lines

This module defines the syntax and semantics of Strict NP (`SNP`) over arbitrary relational first-order languages and its standard fragments: monotone monadic SNP without inequality (`MMSNP`), its version with inequality (`MMSNPineq`), guarded monotone SNP (`GMSNP`), MMSNP with guarded inequality (`GMMSNPineq`), and the matrix-partition fragments `GMPARTineq` and `MPART`.

**Main definitions**

- `PaperLib.Logic.SNP.NegatedConjunct`, `PaperLib.Logic.SNP.Sentence`: SNP syntax, semantics (`Sentence.Realize`), canonical embedding `Sentence.toESO`, and query language `Sentence.sat`.
- `PaperLib.Logic.SNP.Sentence.IsMonadic`, `IsMonotone`, `IsWithoutIneq`, `IsMMSNP`, `IsMMSNPineq`, `IsGMSNP`, `IsGMMSNPineq`, `IsGMPARTineq`, `IsMPART`, `IsConnected`, `IsEnriched`: the standard syntactic fragments of SNP.
- `PaperLib.Logic.SNP.disjointUnionStructure`: disjoint union of relational `L`-structures.
- `PaperLib.Logic.SNP.MatrixPartition`: Hell's graph matrix-partition problem and its `GMPARTineq` sentence encoding.

**Main results**

- `PaperLib.Logic.SNP.Sentence.realize_toESO`, `PaperLib.Logic.SNP.Sentence.sat_mem_NP`: every SNP sentence embeds faithfully into existential second-order logic and lies in `NP`.
- `PaperLib.Logic.SNP.Sentence.realize_of_hom`: monotone SNP without inequality is closed under inverse homomorphisms.
- `PaperLib.Logic.SNP.MatrixPartition.realize_toSentence`: exact equivalence between `M`-partition of a loopless graph and its `GMPARTineq` sentence.
- `PaperLib.Logic.SNP.exists_mpart_not_equiv_mmsnp`: `MPART` is strictly more expressive than `MMSNP`.

**Sources**: [Hell 2013](https://doi.org/10.1016/j.ejc.2013.06.043), *Graph partitions with prescribed patterns*; [Feder & Vardi 1998](https://doi.org/10.1137/s0097539794266766), *The Computational Structure of Monotone Monadic SNP and Constraint Satisfaction: A Study through Datalog and Group Theory*


### Second-Order Logic Syntax, Universal Second-Order Queries, and Monadic Disjunctive Datalog

`PaperLib.Logic.SecondOrder.Syntax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/SecondOrder/Syntax.lean) · 106 public theorems · 53 definitions · 1,449 lines

This module develops second-order logic over relational signatures and instances (`RelModelTheory.SO`), universal second-order queries (`RelModelTheory.SO.ForallSO`), semantic entailment reductions (`RelModelTheory.FOEntails`, `RelModelTheory.FOEntailsForallSO`, `RelModelTheory.foEntailsForallSO_iff_foEntails_body`), Monadic Disjunctive Datalog queries (`RelModelTheory.MDDLQuery`) with homomorphism closure via pullback, and the computable language instance on `relLanguageWithConst sig C`.

**Public declarations** (extracted from source; the module docstring lists none)

`adjoin`, `adjoin_def`, `adjoin_arity_inl`, `adjoin_arity_inr`, `extend`, `extend_def`, `extend_arity_inl`, `extend_arity_inr`, `adjoinRel`, `adjoinRel_def`, `adjoinRel_domain`, `mem_adjoinRel_facts_inl_iff`, `mem_adjoinRel_facts_inr_iff`, `mem_adjoinRel_facts_inr_of_mem`, `extendRels`, `extendRels_def`, `extendRels_domain`, `mem_extendRels_facts_inl_iff`, `mem_extendRels_facts_inr_iff`, `restrictExtend`, `restrictExtend_def`, `restrictExtend_domain`, `mem_restrictExtend_facts_iff`, `restrictExtend_extendRels`, `eq_extendRels_restrictExtend`, `BoundedFormula`, `Formula`, `Sentence`, `not`, `not_def`, `topForm`, `topForm_def`, `and`, `and_def`, `or`, `or_def`, `ex`, `ex_def`, `exRel`, `exRel_def` …

**Sources**: [Ebbinghaus & Flum 1995](https://doi.org/10.1007/3-540-28788-4), *Finite Model Theory*; [Feier, Kuusisto & Lutz 2019](https://doi.org/10.23638/lmcs-15(2:15)2019), *Rewritability in Monadic Disjunctive Datalog, MMSNP, and Expressive Description Logics*; [Libkin 2004](https://doi.org/10.1007/978-3-662-07003-1), *Elements of Finite Model Theory*; [Courcelle & Engelfriet 2012](https://doi.org/10.1017/cbo9780511977619), *Graph Structure and Monadic Second-Order Logic*


