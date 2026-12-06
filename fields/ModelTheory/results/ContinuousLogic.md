# Continuous Logic

Area `PaperLib.ModelTheory.ContinuousLogic` of DeepMind's PaperLib: 7 modules, 405 public theorems, 159 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `MetricStabilityGrothend/ContinuousMetricTypes` | 44 | Continuous Theories, Type Spaces, Type Metric, and Stone–Weierstrass Definability |
| `MetricStabilityGrothend/GrothendieckMetricStability` | 14 | Grothendieck's Double-Limit Stability and Definable Types in Continuous Logic |
| `MetricUltraproduct/ContinuousLosCompactness` | 83 | Metric Continuous Logic, Ultraproducts, Łoś Theorem, and Compactness |
| `Randomization/Basic` | 87 | Randomizations of First-Order Structures: Random Variables and Event Maps |
| `Randomization/DecidablePresentation` | 49 | Decidable Presentations of Structures and Aware Computable Randomizations |
| `Randomization/Presentation` | 63 | Computable Presentations, Fast Names, and Awareness for Randomizations |
| `Randomization/RatSimple` | 65 | Rational Interval Events and Parameterized Rational Simple Random Variables |

### Continuous Theories, Type Spaces, Type Metric, and Stone–Weierstrass Definability

`PaperLib.ModelTheory.ContinuousLogic.MetricStabilityGrothend.ContinuousMetricTypes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ContinuousLogic/MetricStabilityGrothend/ContinuousMetricTypes.lean) · 44 public theorems · 19 definitions · 1,017 lines

Flags: 1 formalization caveat

Develops continuous first-order theories, complete type spaces, the type metric, and continuous definable predicates directly on the canonical bounded complete continuous-logic carriers from `ModelTheory.AECContinuousRobinson`:

1. Variable relabeling (`relabelTerm`, `relabelFormula`) and finite formula combinators (`maxListForm`, `infLast`, `infN`).
2. `ContinuousTheory`, `ModelsTheory`, `completeTheory`, `IsCompleteContinuousTheory`, and preservation of theories under `MetricUltraproduct`.
3. `realizedType`, `RealizedTypes`, `CompleteContinuousType` with its compact Hausdorff logic topology (`TopologicalSpace`, `T2Space`, `CompactSpace`, `CompleteContinuousType.eval_continuous`), compactness realization (`continuousCompactness_realize_type`), the type metric (`typeDist`, `typeDist_def`, `typeDistMetricSpace`), and topology refinement (`formulaTypeEval_uniformContinuous_typeDist`, `typeDist_refines_logicTopology`).
4. `ContinuousDefinablePred`, the Stone–Weierstrass uniform-approximation characterization `continuousDefinablePred_uniformLimit_formulas`, and a non-degenerate witness on `HilbertUnitBall ℝ`. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`relabelTerm`, `evalTerm_relabelTerm`, `relabelFormula`, `evalFormula_relabelFormula`, `maxListForm`, `eval_maxListForm_le`, `le_eval_maxListForm`, `infLast`, `eval_infLast_le`, `exists_lt_of_eval_infLast_lt`, `infN`, `eval_infN_le`, `exists_lt_of_eval_infN_lt`, `ContinuousTheory`, `ModelsTheory`, `modelsTheory_def`, `modelsTheory_iff`, `completeTheory`, `completeTheory_def`, `mem_completeTheory`, `modelsTheory_completeTheory`, `IsCompleteContinuousTheory`, `isCompleteContinuousTheory_def`, `isCompleteContinuousTheory_iff`, `modelsTheory_completeTheory_eval_eq`, `isCompleteContinuousTheory_completeTheory`, `modelsTheory_ultraproduct`, `realizedType`, `realizedType_def`, `realizedType_apply_val`, `RealizedTypes`, `realizedTypes_def`, `mem_realizedTypes`, `CompleteContinuousType`, `CompleteContinuousType.eval_injective`, `CompleteContinuousType.isInducing_eval`, `CompleteContinuousType.isEmbedding_eval`, `CompleteContinuousType.eval_continuous`, `CompleteContinuousType.eval_val_continuous`, `continuousCompactness_realize_type` …

**Literature-linked results**

- *theorem, exact match* — Continuous first-order theories, compact Hausdorff logic topology and d-metric on complete n-type spaces S_n(T), realization via metric ultraproducts, and Stone–Weierstrass characterization of continuous definable predicates as uniform limits of formulas. (17 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)
- *theorem, close match* — Topometric structure of continuous type spaces (logic topology and metric d), definable predicates, and Hilbert space unit-ball type spaces. (6 declarations; Ben Yaacov & Usvyatsov 2010)

**Sources**: [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*; [Ben Yaacov & Usvyatsov 2010](https://doi.org/10.1090/s0002-9947-10-04837-3), *Continuous first order logic and local stability*


### Grothendieck's Double-Limit Stability and Definable Types in Continuous Logic

`PaperLib.ModelTheory.ContinuousLogic.MetricStabilityGrothend.GrothendieckMetricStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ContinuousLogic/MetricStabilityGrothend/GrothendieckMetricStability.lean) · 14 public theorems · 14 definitions · 839 lines

Develops local stability and definable type theory for continuous first-order logic directly on the canonical bounded complete continuous-logic carriers from `ModelTheory.AECContinuousRobinson` and `ContinuousMetricTypes`:

1. Local stability (`IsContinuousEpsilonStable`, `IsContinuousStableFormula`), double-limit commutation (`HasDoubleLimitCommutation`), Grothendieck's double-limit equivalence (`grothendieckDoubleLimit_continuousStable_iff`), and the weak-compactness bridge in `C(Z, ℝ)` (`doubleLimitCommutation_of_isCompact_toWeakSpace_continuousMap`).
2. Reflexive weak-compact definability of `φ`-types via Eberlein–Šmulian and Mazur's lemma (`reflexiveWeakCompact_doubleLimit_definableType`), instantiated on the canonical rescaled closed unit ball `AECContinuousRobinson.HilbertUnitBall` (`innerProdFormula`, `hilbertBallTheory`, `stableContinuousFormula_definableType_hilbert`, `hilbertBall_nonvacuous_real`), together with an unstable counterexample witness on `(ℕ, <)` (`DiscreteNat`, `orderSig`, `orderFormula`, `unstableFormula_discreteNat_order_witness`). All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsContinuousEpsilonStable`, `isContinuousEpsilonStable_def`, `isContinuousEpsilonStable_iff`, `IsContinuousStableFormula`, `isContinuousStableFormula_def`, `isContinuousStableFormula_iff`, `HasDoubleLimitCommutation`, `hasDoubleLimitCommutation_def`, `hasDoubleLimitCommutation_iff`, `grothendieckDoubleLimit_continuousStable_iff`, `doubleLimitCommutation_of_isCompact_toWeakSpace_continuousMap`, `reflexiveWeakCompact_doubleLimit_definableType`, `innerProdFormula`, `eval_innerProdFormula`, `hilbertBallTheory`, `stableContinuousFormula_definableType_hilbert`, `OrderPredSymbol`, `DiscreteNat`, `orderSig`, `orderFormula`, `eval_orderFormula`, `orderNatTheory`, `unstableFormula_discreteNat_order_witness`, `hilbertBall_nonvacuous_real`

**Literature-linked results**

- *theorem, exact match* — Local ε-stability and formula stability in continuous first-order logic, equivalence with Grothendieck's double-limit commutation, definability of φ-types, stability of Hilbert space inner products, and instability of discrete linear order. (8 declarations; Ben Yaacov & Usvyatsov 2010)
- *theorem, close match* — Grothendieck's double-limit criterion connecting weak compactness in C(Z, ℝ) and reflexive Banach spaces to commutation of iterated limits. (3 declarations; Grothendieck 1952)

**Sources**: [Ben Yaacov & Usvyatsov 2010](https://doi.org/10.1090/s0002-9947-10-04837-3), *Continuous first order logic and local stability*; [Grothendieck 1952](https://doi.org/10.2307/2372076), *Critères de compacité dans les espaces fonctionnels généraux*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*


### Metric Continuous Logic, Ultraproducts, Łoś Theorem, and Compactness

`PaperLib.ModelTheory.ContinuousLogic.MetricUltraproduct.ContinuousLosCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ContinuousLogic/MetricUltraproduct/ContinuousLosCompactness.lean) · 83 public theorems · 51 definitions · 1,398 lines

Flags: 2 formalization caveats

This module develops `[0, 1]`-valued continuous first-order model theory for bounded complete metric structures following Ben Yaacov, Berenstein, Henson, and Usvyatsov:

1. **Continuous signatures and bounded metric structures**: `ContModulus`, `RespectsModulus`, `ContinuousSignature`, `IsBoundedMetricOne`, and `BoundedMetricStructure`.
2. **Continuous terms and formulas**: `ContinuousTerm`, `ContinuousFormula`, smart constructors for standard connectives (`const`, `neg`, `tsub`, `half`, `min`, `max`, `absDiff`), `sup`/`inf` quantifiers, inherited uniform-continuity moduli (`termModulus`, `formulaModulus`), and uniform modulus respect for `evalFormula`.
3. **Metric ultraproducts and completeness**: `ultraLim`, `MetricUltraproduct`, its metric space structure, completeness via the unified fast-Cauchy subsequence proof, and its canonical `BoundedMetricStructure` instance.
4. **Continuous Łoś theorem**: `metricUltraproduct_losTheorem`.
5. **Compactness**: `continuousLogic_compactness` and the closed-interval corollary `continuousLogic_compactness_le`.
6. **Canonical concrete instances and witnesses**: the rescaled closed unit ball of a real Hilbert space (`HilbertUnitBall`) with a concrete witness on `ℝ`, and the probability measure algebra (`ProbMeasureEvent`, realized as `{0, 1}`-valued equivalence classes in `MeasureTheory.Lp ℝ 1 μ`) with completeness via convergence in measure and a concrete witness on `Bool` with uniform probability measure. All proofs use standard Lean axioms only.

**Public declarations** (extracted from source; the module docstring lists none)

`ContModulus`, `ContModulus.id`, `ContModulus.constOne`, `ContModulus.half`, `ContModulus.inf`, `ContModulus.comp`, `ContModulus.finInf`, `ContModulus.id_toFun`, `ContModulus.constOne_toFun`, `ContModulus.half_toFun`, `ContModulus.inf_toFun`, `ContModulus.comp_toFun`, `ContModulus.finInf_le`, `RespectsModulus`, `respectsModulus_iff`, `RespectsModulus.mono`, `ContinuousSignature`, `IsBoundedMetricOne`, `BoundedMetricStructure`, `ContinuousTerm`, `ContinuousFormula`, `ContinuousSentence`, `ContModulus.ofContinuousConnective`, `ContModulus.ofContinuousConnective_spec`, `termModulus`, `formulaModulus`, `evalTerm`, `evalTerm_var`, `evalTerm_func`, `evalTerm_respectsModulus`, `evalFormula`, `evalFormula_mem_Icc`, `evalFormula_nonneg`, `evalFormula_le_one`, `evalFormula_distEq`, `evalFormula_pred`, `evalFormula_connective`, `evalFormula_sup`, `evalFormula_inf`, `evalSentence` …

**Literature-linked results**

- *theorem, exact match* — Foundations of [0, 1]-valued continuous first-order logic: uniform-continuity moduli, bounded complete metric structures, completeness of metric ultraproducts, the continuous Łoś theorem, compactness, Hilbert space unit balls, and probability measure algebras. (19 declarations; Ben Yaacov, Berenstein, Henson & Usvyatsov 2008)
- *theorem, close match* — Continuous first-order syntax with dyadic/continuous connectives, metric ultraproducts, continuous Łoś theorem, compactness, and Hilbert space structures. (4 declarations; Ben Yaacov & Usvyatsov 2010)

**Sources**: [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*; [Ben Yaacov & Usvyatsov 2010](https://doi.org/10.1090/s0002-9947-10-04837-3), *Continuous first order logic and local stability*


### Randomizations of First-Order Structures: Random Variables and Event Maps

`PaperLib.ModelTheory.ContinuousLogic.Randomization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ContinuousLogic/Randomization/Basic.lean) · 87 public theorems · 20 definitions · 1,348 lines

Flags: 1 formalization caveat

This module develops the foundational measure-theoretic and model-theoretic infrastructure for randomizations of discrete countable first-order structures over probability spaces, together with the canonical binary-expansion isomorphism between Cantor space `(ℕ → Bool, fairCoinMeasure)` and the half-open unit interval `([0, 1), unitIcoMeasure)`.

**Main declarations**

- `PaperLib.FirstOrder.Language.RandomVar`, `PaperLib.FirstOrder.Language.RandomVar.mk`, `PaperLib.FirstOrder.Language.RandomVar.const`, `PaperLib.FirstOrder.Language.RandomVar.constSet`, `PaperLib.FirstOrder.Language.RandomVar.instEMetricSpace`, `PaperLib.FirstOrder.Language.RandomVar.instMetricSpace`, `PaperLib.FirstOrder.Language.RandomVar.instCompleteSpace`: random-variable sort modulo almost-everywhere equality, constant embedding, disagreement metric, closedness of constants, and Borel–Cantelli metric completeness.
- `PaperLib.FirstOrder.Language.eventMap`, `PaperLib.FirstOrder.Language.eventMap_ne_measure_toReal`, `PaperLib.FirstOrder.Language.dist_eventMap_le_sum`, `PaperLib.FirstOrder.Language.dist_eventMap_unary_le`: formula-event maps into `MeasureTheory.MeasureAlgebra μ`, Boolean laws, disagreement distance identity, and Lipschitz continuity.
- `PaperLib.FirstOrder.Language.RandomVar.fiberMap`, `PaperLib.FirstOrder.Language.eventMap_fiberMap`, `PaperLib.FirstOrder.Language.RandomVar.measurable_piecewise_aut`: fiberwise `L`-automorphism actions, isometry, bijectivity, and invariance of formula events.
- `PaperLib.MeasureTheory.MeasurePreservingAEIso`, `PaperLib.MeasureTheory.MeasurePreservingAEIso.mapMeasureAlgebra`, `PaperLib.MeasureTheory.MeasurePreservingAEIso.mapRandomVar`: almost-everywhere measure-preserving isomorphisms and induced metric/Boolean/randomization transfers.
- `PaperLib.MeasureTheory.UnitIco`, `PaperLib.MeasureTheory.unitIcoMeasure`, `PaperLib.MeasureTheory.dyadicLeft`, `PaperLib.MeasureTheory.unitIcoToBin`, `PaperLib.MeasureTheory.binVal`, `PaperLib.MeasureTheory.binToUnitIco`, `PaperLib.MeasureTheory.binaryExpansionIso`: Lebesgue measure on `[0, 1)` and its measure-preserving almost-everywhere isomorphism with Cantor space `(ℕ → Bool, fairCoinMeasure)`.

**Literature-linked results**

- *theorem, close match* — Unit-distance discreteness and closedness of the embedded constant sort, and Borel-Cantelli metric completeness of RandomVar M μ. (4 declarations; Ben Yaacov & Keisler 2009)
- *theorem, close match* — Boolean algebra identities, disagreement-metric identity d(f, g) = μ(⟦f ≠ g⟧), and 1-Lipschitz continuity per coordinate for formula-event maps. (10 declarations; Ben Yaacov & Keisler 2009; Keisler 1999)
- *theorem, close match* — Bijectivity, isometry, and formula-event invariance of fiberwise L-automorphism actions, including measurable piecewise automorphisms. (4 declarations; Ben Yaacov & Keisler 2009; Keisler 1999)
- *theorem, close match* — Preservation of measure, Fréchet-Nikodym distance, disagreement distance, and formula-event maps under a.e. measure-preserving isomorphisms. (4 declarations; Fremlin 2010; Ben Yaacov & Keisler 2009)
- *theorem, close match* — Measure preservation and almost-everywhere inverse identities establishing the binary-expansion isomorphism between Cantor space and [0, 1). (5 declarations; Kechris 1995; Fremlin 2010)

**Sources**: [Keisler 1999](https://doi.org/10.1006/aima.1998.1793), *Randomizing a Model*; [Ben Yaacov & Keisler 2009](https://doi.org/10.1142/s1793744209000080), *Randomizations of models as metric structures*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*; Fremlin 2010, *Measure theory. Vol. 2*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Decidable Presentations of Structures and Aware Computable Randomizations

`PaperLib.ModelTheory.ContinuousLogic.Randomization.DecidablePresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ContinuousLogic/Randomization/DecidablePresentation.lean) · 49 public theorems · 18 definitions · 1,321 lines

This module formalizes computable and decidable presentations of countable first-order structures over arbitrary computable languages `ComputableLanguage L`, establishes formula-decoder invariance for `Presentation.IsComputablePresentation`, `Presentation.IsComputableMap`, and `Presentation.IsComputableIso`, constructs the induced presentation on `[0, 1)` from any surjective enumeration, and proves **Cuervo Ovalle–Goldbring's characterization**: a countable discrete `L`-structure `M` admits a decidable presentation if and only if its Borel randomization over `([0, 1), unitIcoMeasure)` admits an aware computable presentation.

**Main declarations**

- `PaperLib.FirstOrder.Language.IsComputableEnumeration`, `PaperLib.FirstOrder.Language.HasComputablePresentation`, `PaperLib.FirstOrder.Language.IsDecidableEnumeration`, `PaperLib.FirstOrder.Language.HasDecidablePresentation`: computable and decidable enumerations/presentations over any `ComputableLanguage L`, together with atomic-tag characterization, `HasDecidablePresentation.hasComputablePresentation`, and isomorphism invariance (`Equiv.hasComputablePresentation_iff`, `Equiv.hasDecidablePresentation_iff`).
- `PaperLib.FirstOrder.Language.Randomization.BTermCode.fold`, `PaperLib.FirstOrder.Language.Randomization.BTermCode.computable_fold`, `PaperLib.FirstOrder.Language.Randomization.BTermCode.mapEvent`, `PaperLib.FirstOrder.Language.Randomization.Presentation.evalBTerm_mapEvent`, `Presentation.IsComputablePresentation.of_computable_decoder`, `Presentation.IsComputableMap.of_computable_decoder`, `Presentation.IsComputableIso.of_computable_decoder`: structural recursion on `BTermCode` and invariance of computable presentations, maps, and isomorphisms under computable formula-code translations.
- `PaperLib.FirstOrder.Language.Randomization.inducedPresentation`, `PaperLib.FirstOrder.Language.Randomization.isComputablePresentation_inducedPresentation`, `PaperLib.FirstOrder.Language.Randomization.isAware_inducedPresentation`, `hasDecidablePresentation_of_isAware_isComputablePresentation`, `hasDecidablePresentation_iff_exists_isAware_isComputablePresentation`: induced `[0, 1)` presentation and Cuervo Ovalle–Goldbring's characterization theorem.
- `PaperLib.FirstOrder.Language.Randomization.hasDecidablePresentation_empty_bool`, `PaperLib.FirstOrder.Language.Randomization.exists_isAware_isComputablePresentation_empty_bool`, `PaperLib.FirstOrder.Language.Randomization.exists_nontrivial_not_hasComputablePresentation`: nontrivial positive and negative separation witnesses.

**Literature-linked results**

- *theorem, close match* — Every decidable presentation is computable, and both properties are invariant under L-isomorphism. (4 declarations; Ash & Knight 2000; Harizanov 1998)
- *theorem, close match* — Invariance of computable presentations, computable maps, and computable isomorphisms of randomizations under effective translations of formula decoders. (5 declarations; Ovalle & Goldbring 2026)
- *theorem, exact match* — Cuervo Ovalle-Goldbring characterization: a countable discrete L-structure M has a decidable presentation iff its Borel randomization over ([0, 1), unitIcoMeasure) admits an aware computable presentation. (5 declarations; Ovalle & Goldbring 2026)
- *theorem, narrower than source* — Positive and negative separation witnesses for decidable presentations and aware computable randomization presentations. (3 declarations; Ovalle & Goldbring 2026; Ash & Knight 2000)

**Sources**: [Ovalle & Goldbring 2026](https://doi.org/10.1017/jsl.2026.10233), *Computable presentations of randomizations*; [Ben Yaacov & Keisler 2009](https://doi.org/10.1142/s1793744209000080), *Randomizations of models as metric structures*; [Ash & Knight 2000](https://doi.org/10.1016/s0049-237x(00)x8001-9), *Computable Structures and the Hyperarithmetical Hierarchy*; [Montalbán 2021](https://doi.org/10.1017/9781108525749), *Computable Structure Theory*; [Harizanov 1998](https://doi.org/10.1016/s0049-237x(98)80002-5), *Chapter 1 Pure computable model theory*


### Computable Presentations, Fast Names, and Awareness for Randomizations

`PaperLib.ModelTheory.ContinuousLogic.Randomization.Presentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ContinuousLogic/Randomization/Presentation.lean) · 63 public theorems · 19 definitions · 1,437 lines

Flags: 1 formalization caveat

This module develops the effective metric structure theory of Keisler–Borel randomizations over probability spaces, following Cuervo Ovalle–Goldbring:

1. **Syntactic $\mathbb{B}$-terms (`BTermCode`)**: inductive syntax for event terms generated from $\mathbb{B}$-special points by Boolean operations (`⊥`, `⊤`, `·ᶜ`, `⊔`, `⊓`) and formula-event symbols `⟦φ(p_{i₁}, ..., p_{iₙ})⟧`, with a primitive-recursive `Denumerable`/`Primcodable` encoding and primitive-recursive constructors.
2. **Presentations and computable presentations (`Presentation`, `GeneratedB`, `IsPresentation`, `IsComputablePresentation`)**: two-sorted generator pairs `(kSpecial, bSpecial)` of `(RandomVar M μ, MeasureAlgebra μ)` with dense $\mathbb{K}$-special points, generated $\mathbb{B}$-events `GeneratedB` and presentation density `IsPresentation`, syntactic evaluation `evalBTerm`, and computable presentations `IsComputablePresentation P decodeF` (relative to an arbitrary, typically surjective/effective, formula enumeration `decodeF`) requiring dense generated $\mathbb{B}$-terms together with computable rational approximation of the `RandomVar` metric, `MeasureAlgebra` metric, and measure (in arbitrary-`ε : ℚ` and dyadic `2⁻¹ ^ k` forms).
3. **Computable points, sequences, fast names, and computable maps (`IsComputablePoint`, `IsComputableSeq`, `IsFastName`, `IsComputableMap`, `IsComputableIso`)**: equivalence between computable points and partial/total fast names, preservation of computable points and sequences under computable isometries, and canonical transport of presentations along fiberwise `L`-automorphisms (`transportFiberMap`) and measure-preserving almost-everywhere isomorphisms (`transportAEIso`).
4. **C.e. closed sets and awareness (`IsCEClosed`, `IsAware`)**: computably enumerable open-ball intersection predicate, awareness of the embedded constants `RandomVar.constSet M μ`, and the uniform computable enumeration criterion `isAware_iff_exists_computableSeq_constSet`.
5. **Concrete examples on `Bool` and `∅`**: explicit examples of computable and non-computable points in `RandomVar Bool unitIcoMeasure`, non-c.e. closed singletons, and c.e. closedness of `∅`.

**Main declarations**

- All public declarations live in namespace `PaperLib.FirstOrder.Language.Randomization`:
- `BTermCode`, `BTermCode.instDenumerable`, `BTermCode.primrec_spec`, `BTermCode.primrec_compl`, `BTermCode.primrec₂_sup`, `BTermCode.primrec₂_inf`, `BTermCode.primrec₂_event`: syntactic $\mathbb{B}$-terms and primitive-recursive encoding.
- `Presentation`, `Presentation.GeneratedB`, `Presentation.IsPresentation`, `Presentation.evalBTerm`, `Presentation.denseRange_evalBTerm_iff_isPresentation`, `Presentation.denseRange_evalBTerm_of_dense_bSpecial`, `Presentation.IsComputablePresentation`, `Presentation.isComputablePresentation_iff_dyadic`: presentations of randomizations, generated $\mathbb{B}$-events, term evaluation, and computability characterizations (relative to a formula enumeration `decodeF`).
- `Presentation.IsComputablePoint`, `Presentation.IsComputableSeq`, `Presentation.IsFastName`, `Presentation.isComputablePoint_iff_exists_isFastName`, `Presentation.isComputablePoint_iff_exists_computable_fastName`: computable points, computable sequences, and fast-name equivalences.
- `Presentation.IsComputableMap`, `Presentation.IsComputableIso`, `Presentation.IsComputableMap.isComputablePoint`, `Presentation.IsComputableMap.isComputableSeq`, `Presentation.transportFiberMap`, `Presentation.isComputablePresentation_transportFiberMap`, `Presentation.isComputableIso_fiberMap`, `Presentation.transportAEIso`, `Presentation.isComputablePresentation_transportAEIso`, `Presentation.isComputableIso_aeIso`: computable maps/isomorphisms and transport along fiberwise automorphisms and measure-preserving almost-everywhere isomorphisms.
- `Presentation.IsCEClosed`, `Presentation.IsAware`, `Presentation.isAware_iff_exists_computableSeq_constSet`: c.e. closed subsets, awareness, and the computable-enumeration criterion.
- `exists_isComputablePoint_and_not_isComputablePoint_bool`, `not_isCEClosed_singleton_of_not_isComputablePoint`, `Presentation.isCEClosed_empty`: concrete examples on `Bool` over `PaperLib.MeasureTheory.unitIcoMeasure` and on `∅`.

**Literature-linked results**

- *theorem, close match* — Characterization of presentation density via evalBTerm and equivalence between arbitrary-rational and dyadic (2⁻¹^k) computability of a presentation. (4 declarations; Weihrauch 1993; Ben Yaacov & Keisler 2009)
- *theorem, close match* — Equivalence between computable points and existence of total computable or partial-recursive fast Cauchy names. (2 declarations; Weihrauch 1993; Brattka, Hertling & Weihrauch 2007)
- *theorem, close match* — Preservation of computable points and sequences under computable maps, and preservation of computable presentations under fiberwise-automorphism and a.e. measure-preserving transport. (6 declarations; Weihrauch 1993; Ben Yaacov & Keisler 2009)
- *theorem, close match* — Uniform computable-sequence enumeration criterion for c.e. closedness (awareness) of the discrete closed set of constants, together with concrete examples on Bool over unitIcoMeasure and on the empty set. (5 declarations; Ovalle & Goldbring 2026; Weihrauch 1993; Brattka, Hertling & Weihrauch 2007; Ben Yaacov & Keisler 2009)

**Sources**: [Ovalle & Goldbring 2026](https://doi.org/10.1017/jsl.2026.10233), *Computable presentations of randomizations*; [Ben Yaacov & Keisler 2009](https://doi.org/10.1142/s1793744209000080), *Randomizations of models as metric structures*; [Ben Yaacov, Berenstein, Henson & Usvyatsov 2008](https://doi.org/10.1017/cbo9780511735219.011), *Model theory for metric structures*; [Weihrauch 1993](https://doi.org/10.1016/0304-3975(93)90001-a), *Computability on computable metric spaces*; [Brattka, Hertling & Weihrauch 2007](https://doi.org/10.1007/978-0-387-68546-5_18), *A Tutorial on Computable Analysis*


### Rational Interval Events and Parameterized Rational Simple Random Variables

`PaperLib.ModelTheory.ContinuousLogic.Randomization.RatSimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/ContinuousLogic/Randomization/RatSimple.lean) · 65 public theorems · 18 definitions · 1,025 lines

Flags: 8 formalization caveats

Reusable computable-analysis infrastructure on `(UnitIco, unitIcoMeasure)` supporting computable presentations of Borel randomizations: rational interval events (`List (ℚ × ℚ)`, exact Boolean operations, rational measure, and density in `MeasureAlgebra unitIcoMeasure`), rational simple random variables (`evalRatSimple`, `evalRatSimpleRV`, `ratSimpleLevelSet`, density, and parameterized lifting `evalRatSimpleOn` / `evalRatSimpleOnRV`), and `tupleLevelSets` partitions.

**Main declarations**

- `PaperLib.FirstOrder.Language.Randomization.computable_list_foldr`, `PaperLib.FirstOrder.Language.Randomization.computable_list_flatMap`, `PaperLib.FirstOrder.Language.Randomization.computable_list_filter`.
- `PaperLib.FirstOrder.Language.Randomization.evalRatIntervalUnion`, `PaperLib.FirstOrder.Language.Randomization.evalRatEvent`, `PaperLib.FirstOrder.Language.Randomization.ratEventBot`, `PaperLib.FirstOrder.Language.Randomization.ratEventTop`, `PaperLib.FirstOrder.Language.Randomization.ratEventUnion`, `PaperLib.FirstOrder.Language.Randomization.ratEventInter`, `PaperLib.FirstOrder.Language.Randomization.ratListDiffOne`, `PaperLib.FirstOrder.Language.Randomization.ratEventCompl`, `PaperLib.FirstOrder.Language.Randomization.ratEventSymmDiff`, `PaperLib.FirstOrder.Language.Randomization.ratIntervalUnionMeasure`, `PaperLib.FirstOrder.Language.Randomization.evalRatEvent_measure_toReal`, `PaperLib.FirstOrder.Language.Randomization.exists_evalRatIntervalUnion_dist_lt`, `PaperLib.FirstOrder.Language.Randomization.denseRange_evalRatEvent`.
- `PaperLib.FirstOrder.Language.Randomization.evalRatSimple`, `PaperLib.FirstOrder.Language.Randomization.evalRatSimpleRV`, `PaperLib.FirstOrder.Language.Randomization.ratSimpleConst`, `PaperLib.FirstOrder.Language.Randomization.ratSimpleTwoPiece`, `PaperLib.FirstOrder.Language.Randomization.ratSimpleLevelSet`, `PaperLib.FirstOrder.Language.Randomization.exists_evalRatSimpleRV_dist_lt`, `PaperLib.FirstOrder.Language.Randomization.denseRange_evalRatSimpleRV_nat`, `PaperLib.FirstOrder.Language.Randomization.evalRatSimpleOn`, `PaperLib.FirstOrder.Language.Randomization.evalRatSimpleOnRV`, `PaperLib.FirstOrder.Language.Randomization.denseRange_evalRatSimpleOnRV`.
- `PaperLib.FirstOrder.Language.Randomization.tupleLevelSets`, `PaperLib.FirstOrder.Language.Randomization.mem_tupleLevelSets_length`, `PaperLib.FirstOrder.Language.Randomization.exists_mem_tupleLevelSets_iff`, `PaperLib.FirstOrder.Language.Randomization.evalRatIntervalUnion_filter_tupleLevelSets`, `PaperLib.FirstOrder.Language.Randomization.computable_tupleLevelSets`.
- Separation witnesses: `PaperLib.FirstOrder.Language.Randomization.evalRatEvent_bot_ne_top`, `PaperLib.FirstOrder.Language.Randomization.dist_evalRatSimpleOnRV_twoPiece_const`.

**Literature-linked results**

- *theorem, close match* — Soundness and computability of Boolean operations and rational measure on rational interval unions, and L¹/Fréchet-Nikodym density in MeasureAlgebra unitIcoMeasure. (8 declarations; Weihrauch 1993; Fremlin 2010)
- *theorem, close match* — Exactness and computability of level sets and density of rational simple random variables in RandomVar M unitIcoMeasure. (6 declarations; Ovalle & Goldbring 2026; Ben Yaacov & Keisler 2009)
- *theorem, close match* — Correctness and computability of tupleLevelSets for decomposing Boolean/formula events on finite tuples of rational simple random variables. (4 declarations; Ovalle & Goldbring 2026)

**Sources**: [Ovalle & Goldbring 2026](https://doi.org/10.1017/jsl.2026.10233), *Computable presentations of randomizations*; [Ben Yaacov & Keisler 2009](https://doi.org/10.1142/s1793744209000080), *Randomizations of models as metric structures*; [Weihrauch 1993](https://doi.org/10.1016/0304-3975(93)90001-a), *Computability on computable metric spaces*; Fremlin 2010, *Measure theory. Vol. 2*


