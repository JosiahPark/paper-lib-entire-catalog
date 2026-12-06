# Counting

Area `PaperLib.ModelTheory.Counting` of DeepMind's PaperLib: 8 modules, 523 public theorems, 114 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Borel` | 65 | Carrier Invariance, Borel Isomorphism, and Level Concentration |
| `BorelCompleteness` | 72 | Friedman–Stanley Borel Reducibility and Borel Completeness |
| `BorelTransfer` | 38 | Borel Completeness Transfer Problems and Parameter Reflection |
| `Calculus` | 66 | Disjunction Calculus, Scott Decomposition, and Exact Countable Model Spectra |
| `ExactClass` | 71 | Multidimensional Exact Classes, Wolf's Projection Lemma, and Ultraproduct Bridges |
| `GraphTranslation` | 52 | Graph Translation Over Arbitrary Signatures and Polymorphic Vaught Conjectures |
| `SmallTheory` | 78 | Small First-Order Theories, Stone-Space Dichotomy, and Parameter-Naming Spectra |
| `Theory` | 81 | Infinitary Theories and First-Order Isomorphism Spectra |

### Carrier Invariance, Borel Isomorphism, and Level Concentration

`PaperLib.ModelTheory.Counting.Borel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Counting/Borel.lean) · 65 public theorems · 9 definitions · 980 lines

This module develops carrier-invariant back-and-forth scatteredness on arbitrary relational configuration spaces (`IsBFScattered`, quotient equivalences `Equiv.quotientIsoSetoidOnEquiv` and `Equiv.quotientBfEquivSetoidOnEquiv`, countable-union closure, and disjunction closure of `IsThinOnNatModels`), the four-way `List.TFAE` characterization of Borel restricted isomorphism on model classes with its unconditional `HasVaughtDichotomy` and `HasVaughtCount` consequences, and the four-way splitting characterization and coherent $\aleph_1$-large branch structure (`ConcentratedAtBFLevels.largeBFClass`) of concentrated thin sentences.

**Main declarations**

- `TauCeti.RelationalConfiguration.IsBFScattered`, `isBFScattered_nat_iff`, `isBFScattered_image_configurationHomeomorph_iff`, `isBFScattered_modelsOf_iff`
- `Equiv.modelsOfEquiv`, `Equiv.quotientIsoSetoidOnEquiv`, `Equiv.quotientBfEquivSetoidOnEquiv`, `Equiv.lift_mk_quotient_isoSetoidOn_eq`
- `TauCeti.RelationalConfiguration.IsBFScattered.of_countable_isoClasses`, `IsBFScattered.mono`, `IsBFScattered.union`, `IsBFScattered.iUnion`, `TauCeti.BFScattered.union`, `TauCeti.BFScattered.iUnion`, `TauCeti.IsThinOnNatModels.sup`, `TauCeti.IsThinOnNatModels.iSup`
- `TauCeti.RelationalConfiguration.isBFScattered_modelsOf_int_empty_top`, `TauCeti.RelationalConfiguration.not_isBFScattered_modelsOf_int_equivalenceRelationSentence`
- `TauCeti.RelationalConfiguration.measurableSet_comap_isoSetoid_tfae`, `TauCeti.RelationalConfiguration.measurableSet_isoSetoidOn_nat_tfae`, `measurableSet_setOf_isoSetoidOn_nat_iff_exists_eq_bfEquivSetoidOn`, `TauCeti.hasVaughtDichotomy_of_measurableSet_isoSetoidOn`, `TauCeti.hasVaughtCount_of_measurableSet_isoSetoidOn`
- `TauCeti.concentratedAtBFLevels_modelsOf_tfae`, `TauCeti.concentratedAtBFLevels_modelsOf_iff_forall_sentence_split`, `TauCeti.ConcentratedAtBFLevels.existsUnique_uncountable_bfEquivSetoidOn`, `TauCeti.ConcentratedAtBFLevels.largeBFClass`, `TauCeti.ConcentratedAtBFLevels.countable_quotient_ne_largeBFClass`, `TauCeti.ConcentratedAtBFLevels.mk_quotient_largeBFClass_eq_aleph_one`, `TauCeti.ConcentratedAtBFLevels.mk_eq_of_le_of_not_countable`, `TauCeti.ConcentratedAtBFLevels.mk_eq_largeBFClass_of_le`

**Literature-linked results**

- *theorem, close match* — Back-and-forth scatteredness on relational configuration spaces, equivalence between Borelness of restricted isomorphism and bounded Scott/back-and-forth rank, and resulting Vaught dichotomy for Borel isomorphism classes. (8 declarations; Becker & Kechris 1996)
- *theorem, close match* — Descriptive set-theoretic analysis of thin (scattered) L_{ω₁,ω} model classes, Borel isomorphism criteria, and coherent ℵ₁-large back-and-forth branch concentration. (7 declarations; Sami 1994)

**Sources**: [Becker & Kechris 1996](https://doi.org/10.1017/cbo9780511735264), *The Descriptive Set Theory of Polish Group Actions*; [Sami 1994](https://doi.org/10.1090/s0002-9947-1994-1022169-2), *Polish Group Actions and the Vaught Conjecture*; [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Marker 2016](https://doi.org/10.1017/cbo9781316855560), *Lectures on Infinitary Model Theory*


### Friedman–Stanley Borel Reducibility and Borel Completeness

`PaperLib.ModelTheory.Counting.BorelCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Counting/BorelCompleteness.lean) · 72 public theorems · 14 definitions · 943 lines

This module develops Friedman–Stanley (1989) Borel reducibility and Borel completeness for $\mathcal{L}_{\omega_1\omega}$ sentences over relational signatures and for first-order theories over arbitrary countable signatures, working on the canonical Polish/standard Borel spaces `TauCeti.RelationalConfiguration.modelsOf (V := ℕ) φ` equipped with restricted isomorphism `TauCeti.RelationalConfiguration.isoSetoidOn ℕ φ`.

**Main declarations**

- `FirstOrder.Language.SentenceBorelReducible`, `FirstOrder.Language.SentenceBorelBireducible`: Borel reducibility and bireducibility of $\mathcal{L}_{\omega_1\omega}$ sentences on their $\mathbb{N}$-model spaces, together with preorder/equivalence laws, quotient cardinality monotonicity, pullback of Borel isomorphism graphs, language-equivalence invariance (`FirstOrder.Language.LEquiv.sentenceBorelReducible_onBoundedFormulaInf`, `FirstOrder.Language.LEquiv.sentenceBorelBireducible_onBoundedFormulaInf`), and semantic equivalence invariance on $\mathbb{N}$-models.
- `FirstOrder.Language.Theory.graphTranslationSentence`, `FirstOrder.Language.Theory.realize_graphTranslationSentence_iff`, `FirstOrder.Language.Theory.carrierModelEquivGraphTranslation`, `FirstOrder.Language.Theory.carrierModelClassesEquivGraphTranslation`, `FirstOrder.Language.Theory.isomorphismSpectrum_aleph0_eq_mk_quotient_graphTranslation`: graph-translated $\mathcal{L}_{\omega_1\omega}$ sentence of a first-order theory over `[Countable L.Symbols]` and canonical bridges to `T.CarrierModelClasses ℕ` and `T.isomorphismSpectrum ℵ₀`.
- `FirstOrder.Language.Theory.BorelReducible`, `FirstOrder.Language.Theory.BorelBireducible`, `FirstOrder.Language.Theory.HasBorelIsomorphism`, `FirstOrder.Language.LEquiv.borelBireducible_onTheory`: Borel reducibility, bireducibility, and Borelness of isomorphism on $\mathbb{N}$-models for arbitrary countable-signature first-order theories, including preorder/equivalence laws, spectral monotonicity and invariance, language equivalence invariance, agreement with relational conjunctions when `[L.IsRelational]`, and pullback/preservation of `HasBorelIsomorphism`.
- `FirstOrder.Language.IsBorelCompleteSentence`, `FirstOrder.Language.isBorelCompleteSentence_iff_polymorphic`, `FirstOrder.Language.Theory.IsBorelComplete`, `FirstOrder.Language.LEquiv.isBorelComplete_onTheory_iff`: Friedman–Stanley Borel completeness for sentences and first-order theories, polymorphic equivalence across all universe levels, upward closure under Borel reducibility, language-equivalence invariance, continuum-many $\mathbb{N}$-models (`mk_quotient_eq_continuum` and `isomorphismSpectrum_aleph0_eq_continuum`), and non-smoothness (`not_isSmooth`).
- `FirstOrder.Language.not_isBorelCompleteSentence_empty_top`, `FirstOrder.Language.sentenceBorelReducible_empty_top_equivalenceRelationSentence`, `FirstOrder.Language.not_sentenceBorelReducible_equivalenceRelationSentence_empty_top`, `FirstOrder.Language.Theory.not_isBorelComplete_of_language_empty`, `FirstOrder.Language.Theory.not_isBorelComplete_empty_completeTheory_nat`, `FirstOrder.Language.Theory.borelReducible_empty_theory_simpleGraph`, `FirstOrder.Language.Theory.not_borelReducible_simpleGraph_empty_theory`: concrete positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Invariant descriptive set theory of countable structures (Chapter 13): graph-translation bireducibility, language-equivalence invariance, pullback of Borel isomorphism, and Borel completeness properties. (9 declarations; Gao 2008)

**Sources**: [Friedman & Stanley 1989](https://doi.org/10.2307/2274750), *A Borel reducibility theory for classes of countable structures*; [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*; [Becker & Kechris 1996](https://doi.org/10.1017/cbo9780511735264), *The Descriptive Set Theory of Polish Group Actions*


### Borel Completeness Transfer Problems and Parameter Reflection

`PaperLib.ModelTheory.Counting.BorelTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Counting/BorelTransfer.lean) · 38 public theorems · 15 definitions · 686 lines

Flags: states conjecture(s)

This module formalizes canonical open transfer and reflection problems in Friedman–Stanley Borel reducibility for countable-signature first-order theories—discrete-order interpretability, Laskowski's constant-naming problem, small-theory finite-parameter reflection, and definable-relativization reflection—together with constant-expansion language equivalences, finite-parameter order reductions, parameter-tuple induction, spectrum consequences, and concrete witnesses on $\mathbb{N}$, $\mathbb{Z}$, and $\mathrm{Fin}\;2$.

**Main declarations**

- `FirstOrder.Language.LEquiv.onTheory_completeTheory`, `FirstOrder.Language.LEquiv.isBorelComplete_completeTheory_iff`, `FirstOrder.Language.LEquiv.withConstantsInsert`, `FirstOrder.Language.LEquiv.withConstantsRangeCons`, `FirstOrder.Language.exists_range_isInterpretableIn_of_interpretable_order`.
- `FirstOrder.Language.Theory.AdmitsEmptyInterpretableInfiniteDiscreteOrder`, `FirstOrder.Language.Theory.AdmitsInterpretableInfiniteDiscreteOrder`, `FirstOrder.Language.Theory.DiscreteOrderBorelCompletenessQuestion`, `FirstOrder.Language.Theory.ParametricDiscreteOrderBorelCompletenessQuestion`, `FirstOrder.Language.Theory.ConstantNamingNoGainBorelCompletenessQuestion`, `FirstOrder.Language.Theory.ConstantNamingNoLossBorelCompletenessQuestion`, `FirstOrder.Language.Theory.ConstantNamingBorelCompletenessQuestion`, `FirstOrder.Language.Theory.SmallParamBorelCompletenessQuestion`, `FirstOrder.Language.Theory.RelativizedBorelCompletenessQuestion`.
- `FirstOrder.Language.Theory.smallParamBorelCompletenessQuestion_of_single_constant`, `FirstOrder.Language.Theory.smallParamBorelCompletenessQuestion_of_constantNamingNoGain`, `FirstOrder.Language.Theory.parametricDiscreteOrderBorelCompletenessQuestion_of_noGain`, `FirstOrder.Language.Theory.isomorphismSpectrum_aleph0_eq_continuum_of_discreteOrderQuestion`.

**Literature-linked results**

- *conjecture, exact match* — Open transfer and reflection questions on Borel completeness of countable-signature complete theories (Laskowski 2015; Tanović 2024): discrete-order interpretability, constant-naming no-gain/no-loss, small-theory parameter reflection, and definable relativization. (9 declarations; Tanović 2024)
- *theorem, close match* — Finite-parameter reduction for interpretable orders, induction from single-constant reflection to finite parameter tuples, equivalence between parameter-free and parametric discrete-order Borel completeness under no-gain, and continuum spectrum consequences. (8 declarations; Tanović 2024)
- *theorem, related* — Borel completeness for complete first-order theories and behavior of Borel complexity under naming finite parameter tuples. (4 declarations; Laskowski & Shelah 2015)
- *theorem, related* — Invariance of Friedman–Stanley Borel completeness across expansion language equivalences and complete-theory models. (3 declarations; Friedman & Stanley 1989)

**Sources**: [Tanović 2024](https://doi.org/10.1215/00294527-2024-0014), *Vaught's Conjecture for Theories of Discretely Ordered Structures*; [Laskowski & Shelah 2015](https://doi.org/10.4064/fm229-1-1), *Borel completeness of some ℵ0-stable theories*; [Friedman & Stanley 1989](https://doi.org/10.2307/2274750), *A Borel reducibility theory for classes of countable structures*; [Gao 2008](https://doi.org/10.1201/9781584887942), *Invariant Descriptive Set Theory*


### Disjunction Calculus, Scott Decomposition, and Exact Countable Model Spectra

`PaperLib.ModelTheory.Counting.Calculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Counting/Calculus.lean) · 66 public theorems · 8 definitions · 978 lines

Boolean and lattice calculus of `TauCeti.CountableModelClasses` and `TauCeti.countableModelCount`, downward Löwenheim–Skolem countable reflection over arbitrary relational languages, the Makkai–Scott countable-disjunction characterization of $\mathcal{L}_{\omega_1\omega}$ sentences with `countableModelCount φ ≤ ℵ₀`, and exact spectrum realizations across finite, countable, $\aleph_0$-categorical, and singleton-continuum tiers.

**Main declarations**

- `TauCeti.countableModelCount_bot`, `TauCeti.isEmpty_countableModelClasses_iff`, `TauCeti.countableModelCount_eq_zero_iff_forall`, `TauCeti.countableModelCount_eq_zero_iff`, `TauCeti.countableModelCount_pos_iff`, `FirstOrder.Language.exists_countable_model_iff_exists_model`, `TauCeti.countableModelCount_pos_iff_exists_model`, `TauCeti.countableModelCount_eq_zero_iff_forall_not_realize`, `FirstOrder.Language.forall_realize_iff_of_forall_countable`, `TauCeti.countableModelClassesCongr`, `TauCeti.countableModelCount_congr`, `TauCeti.hasPerfectlyManyCountableModels_congr`, `TauCeti.hasVaughtDichotomy_congr`, `TauCeti.hasVaughtCount_congr`.
- `TauCeti.countableModelCount_sup_le`, `TauCeti.lift_countableModelCount_iSup_le`, `TauCeti.countableModelCount_iSup_le`, `TauCeti.countableModelCount_iSup_nat_le`, `TauCeti.countableModelClassesSupEquiv`, `TauCeti.countableModelCount_sup_of_disjoint`, `TauCeti.countableModelCount_inf_not_infiniteSentence`, `TauCeti.countableModelCount_eq_inf_infiniteSentence_add`, `TauCeti.hasPerfectlyManyCountableModels_iSup_iff`, `TauCeti.hasPerfectlyManyCountableModels_sup_iff`, `TauCeti.HasVaughtDichotomy.iSup`, `TauCeti.HasVaughtDichotomy.sup`, `TauCeti.HasVaughtCount.iSup`, `TauCeti.HasVaughtCount.sup`.
- `TauCeti.IsScottSentence.countableModelCount_eq_one`, `TauCeti.countableModelCount_scottSentence`, `TauCeti.countableModelCount_le_aleph0_tfae`, `TauCeti.countableModelCount_le_aleph0_iff_exists_scottSentence_iSup`, `TauCeti.countableModelCount_le_aleph0_iff_exists_le_one_iSup`, `TauCeti.emptySizeSpectrumSentence`, `TauCeti.countableModelClassesEmptySizeSpectrumEquiv`, `TauCeti.countableModelCount_emptySizeSpectrumSentence`, `TauCeti.countableModelCount_nonemptyDloSentence`, `TauCeti.countableModelCount_randomGraphSentence`, `TauCeti.singletonPredicateSentence`, `TauCeti.countableModelCount_singletonPredicateSentence`.

**Literature-linked results**

- *theorem, close match* — Downward Löwenheim–Skolem reflection for L_{ω₁,ω} sentences, disjunction calculus of countable model counts, uniqueness of countable models of Scott sentences, and countable Scott-sentence disjunction characterization of sentences with at most ℵ₀ countable models. (12 declarations; Keisler 1971)
- *theorem, close match* — Scott sentence decomposition when I(φ, ℵ₀) ≤ ℵ₀, closure of Vaught's dichotomy under countable disjunctions, and exact countable model spectra on DLO, the Rado random graph, and unary-predicate continuum examples. (7 declarations; Marker 2016)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Marker 2016](https://doi.org/10.1017/cbo9781316855560), *Lectures on Infinitary Model Theory*


### Multidimensional Exact Classes, Wolf's Projection Lemma, and Ultraproduct Bridges

`PaperLib.ModelTheory.Counting.ExactClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Counting/ExactClass.lean) · 71 public theorems · 19 definitions · 1,478 lines

Flags: 1 formalization caveat

This module develops multidimensional exact classes over arbitrary first-order signatures and parameter families `M : I → Type w` (`FirstOrder.Language.ClassParamSet`, `FirstOrder.Language.IsClassDefinable`, `FirstOrder.Language.IsDefinableClassPartition`, `FirstOrder.Language.fiberCard`, `FirstOrder.Language.IsExactClassForAt`, `FirstOrder.Language.IsMultidimensionalExactClass`, `FirstOrder.Language.IsMultidimensionalExactClassPos`, and polynomial specializations `FirstOrder.Language.IsPolynomialExactClass` and `FirstOrder.Language.twoVarPolySet`), proves Wolf's projection lemma reducing arbitrary-arity exactness over finite structures to $1$-variable exactness valued in `Subsemiring.closure R`, establishes ultraproduct germ and finite first-order transfer theorems (`partitionSentence`, `cardExactFormula`, `ultraproduct_fiberCard_of_isExactClass`), and supplies `[Nontrivial]` positive and negative sharpness witnesses.

**Main declarations**

- `ClassParamSet`, `IsClassDefinable`, `IsDefinableClassPartition`, `isDefinableClassPartition_iff`: parameter spaces $\mathcal{C}(m)$, Boolean closure, and finite definable partitions.
- `fiberCard`, `fiberCard_top`, `fiberCard_bot`, `fiberCard_sum_partition`, `fiberCard_zero_eq_one_or_zero`, `fiberCard_succ_eq_sum`: fiber cardinalities and splitting laws.
- `IsExactClassForAt`, `isExactClassForAt_iff_exists_partition`, `IsMultidimensionalExactClass`, `IsMultidimensionalExactClassPos`, `IsPolynomialExactClass`, `twoVarPolySet`: exactness predicates and polynomial evaluation families.
- `IsExactClassForAt.of_oneVar`, `isMultidimensionalExactClass_of_oneVar`, `isMultidimensionalExactClassPos_of_oneVar`, `isPolynomialExactClass_of_oneVar`: Wolf's projection lemma and polynomial specializations.
- `toFilterGerm`, `partitionSentence`, `cardExactFormula`, `ultraproduct_fiberCard_of_isExactClass`, `forall_eventually_cofinite_realize_iff`: ultraproduct germ bridges and finite first-order transfer.
- `isPolynomialExactClass_fin_add_two_empty`, `exists_nontrivial_polynomialExactClass`, `exists_oneVar_exact_not_twoVar_exact`: `[Nontrivial]` positive and negative sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Multidimensional exact and polynomial exact classes of finite structures, Wolf's projection lemma reducing n-variable exactness to 1-variable exactness in the generated subsemiring of counting functions, ultraproduct germ transfer, and subsemiring sharpness. (15 declarations; Wolf 2020)

**Sources**: [Wolf 2020](https://doi.org/10.1017/jsl.2020.37), *Multidimensional exact classes, smooth approximation and bounded 4-types*; [Macpherson & Steinhorn 2007](https://doi.org/10.1090/s0002-9947-07-04382-6), *One-dimensional asymptotic classes of finite structures*; [Elwes & Macpherson 2008](https://doi.org/10.1017/cbo9780511735219.004), *A survey of asymptotic classes and measurable structures*


### Graph Translation Over Arbitrary Signatures and Polymorphic Vaught Conjectures

`PaperLib.ModelTheory.Counting.GraphTranslation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Counting/GraphTranslation.lean) · 52 public theorems · 24 definitions · 1,001 lines

This module extends countable model counting from relational vocabularies to arbitrary single-sorted languages `L : Language.{u, v}` possibly carrying function and constant symbols. We define `StructureModelClasses V φ`, `AllCountableModelClasses φ` across `ℕ` and all `Fin n`, and `allCountableModelCount φ`. For `[Countable (Σ k, L.Functions k)]` and `φ : L.Sentenceω`, we define `graphTranslationSentence φ : L.graphLanguage.Sentenceω`, construct `structureModelClassesEquivGraphTranslation` on **every** carrier `V` (including `Fin 0`), deduce Morley's countable model dichotomy and Morley's first-order countable spectrum dichotomy over `[Countable L.Symbols]` with no countability hypothesis on `T`, and prove 3-way polymorphic `List.TFAE` equivalences for Vaught's conjecture and the cardinal Vaught conjecture.

**Main declarations**

- `FirstOrder.Language.StructureModel`, `FirstOrder.Language.StructureModelClasses`, `FirstOrder.Language.AllCountableModelClasses`, `FirstOrder.Language.allCountableModelCount`, `FirstOrder.Language.allClassOf`, `FirstOrder.Language.graphTranslationSentence`
- `FirstOrder.Language.structureModelClassesEquivIsoSetoidOn`, `FirstOrder.Language.allCountableModelClassesEquiv`, `FirstOrder.Language.structureModelClassesEquivGraphTranslation`, `FirstOrder.Language.allCountableModelClassesEquivGraphTranslation`, `FirstOrder.Language.allCountableModelCount_eq_graphTranslation`
- `FirstOrder.Language.morley_allCountableModelCount`, `FirstOrder.Language.Theory.carrierModelClassesEquivStructureModelClasses`, `FirstOrder.Language.Theory.isomorphismSpectrum_aleph0_le_aleph_one_or_eq_continuum`, `FirstOrder.Language.Theory.allCountableModelCount_conjunction_image_toOmega`
- `TauCeti.vaughtConjecture_polymorphic_tfae`, `TauCeti.cardinalVaughtConjecture_polymorphic_tfae`

**Literature-linked results**

- *theorem, close match* — Morley's countable model dichotomy (I(φ, ℵ₀) ≤ ℵ₁ or I(φ, ℵ₀) = 2^{ℵ₀}) extended via relational graph translation to arbitrary countable-symbol L_{ω₁,ω} sentences and first-order theories. (3 declarations; Morley 1970)
- *theorem, close match* — Relational graph translation replacing function and constant symbols by their graph relations and inducing exact isomorphism-class bijections across all carriers. (9 declarations; Hodges 1993)
- *theorem, close match* — Equivalence of relational and general-signature formulations of Vaught's conjecture and the cardinal Vaught conjecture via graph translation. (5 declarations; Marker 2016)

**Sources**: [Morley 1970](https://doi.org/10.1017/s0022481200092173), *The number of countable models*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2016](https://doi.org/10.1017/cbo9781316855560), *Lectures on Infinitary Model Theory*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*


### Small First-Order Theories, Stone-Space Dichotomy, and Parameter-Naming Spectra

`PaperLib.ModelTheory.Counting.SmallTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Counting/SmallTheory.lean) · 78 public theorems · 11 definitions · 1,094 lines

This module develops small first-order theories (`FirstOrder.Language.Theory.IsSmall`), Baire-category isolation in countable closed subsets of compact Hausdorff spaces and Stone type spaces (`T.CompleteType α`), Polish topology and the Cantor–Bendixson continuum dichotomy on type spaces over countable signatures, the equality $I(T, \aleph_0) = \mathfrak{c}$ for non-small complete theories with infinite models, and countable spectrum bounds under naming finitely many parameters ($I(T(A), \aleph_0) \le I(T, \aleph_0) \cdot \aleph_0$).

**Main declarations**

- `IsClosed.exists_isOpen_inter_eq_singleton`, `FirstOrder.Language.Theory.CompleteType.exists_typesWith_inter_eq_singleton`, `FirstOrder.Language.Theory.CompleteType.exists_formula_typesWith_inter_eq_singleton`, `FirstOrder.Language.Theory.CompleteType.exists_boundedFormula_typesWith_inter_eq_singleton`
- `FirstOrder.Language.Theory.CompleteType.comap`, `FirstOrder.Language.Theory.CompleteType.reindexHomeomorph`, `FirstOrder.Language.Theory.IsSmall`, `FirstOrder.Language.Theory.isSmall_iff_countable_sigma`, `FirstOrder.Language.Theory.IsSmall.countable_completeType`, `FirstOrder.Language.Theory.IsSmall.exists_primeModel`
- `FirstOrder.Language.namedParamCompleteTypeMap`, `FirstOrder.Language.rangeCompleteTypeMap`, `FirstOrder.Language.singletonCompleteTypeMap`, `FirstOrder.Language.countable_completeType_singleton_of_countable_fin_two`, `FirstOrder.Language.Theory.IsSmall.withConstants_of_finite`
- `FirstOrder.Language.Theory.CompleteType.instPolishSpace`, `FirstOrder.Language.Theory.CompleteType.card_eq_continuum_of_not_countable`, `FirstOrder.Language.Theory.CarrierModelClasses.realizedTypes`, `FirstOrder.Language.Theory.IsComplete.exists_carrierModel_nat_mem_realizedTypes`, `FirstOrder.Language.Theory.IsComplete.isomorphismSpectrum_aleph0_eq_continuum_of_not_isSmall`, `FirstOrder.Language.Theory.IsComplete.isSmall_of_isomorphismSpectrum_aleph0_lt_continuum`
- `FirstOrder.Language.Theory.reductCarrierModelClasses`, `FirstOrder.Language.Theory.isomorphismSpectrum_aleph0_le_lift_mul_aleph0_of_onTheory_subset`, `FirstOrder.Language.isomorphismSpectrum_withConstants_aleph0_le_lift_mul_aleph0`, `FirstOrder.Language.isomorphismSpectrum_withConstants_aleph0_le_mul_aleph0`, `FirstOrder.Language.isomorphismSpectrum_singleton_aleph0_le_lift_mul_aleph0`, `FirstOrder.Language.isomorphismSpectrum_singleton_aleph0_le_mul_aleph0`, `FirstOrder.Language.isomorphismSpectrum_aleph0_eq_continuum_of_withConstants_finite`, `FirstOrder.Language.isomorphismSpectrum_aleph0_eq_continuum_of_withConstants_singleton`
- `FirstOrder.Language.isSmall_completeTheory_empty_nat`, `FirstOrder.Language.isomorphismSpectrum_completeTheory_empty_nat_aleph0`, `FirstOrder.Language.natPredicateSetStructure`, `FirstOrder.Language.not_isSmall_completeTheory_natPredicate_set_nat`, `FirstOrder.Language.isomorphismSpectrum_completeTheory_natPredicate_set_nat_aleph0`

**Literature-linked results**

- *theorem, close match* — Small complete theories over countable languages, existence of prime models, preservation of smallness under naming finitely many parameters, and continuum countable spectrum I(T, ℵ₀) = 𝔠 for non-small theories (§§4.2–4.3). (7 declarations; Marker 2002)
- *theorem, close match* — Isolated points in countable closed subsets of Stone spaces S_n(T), parameter-naming type maps, and the countable spectrum bound I(T(A), ℵ₀) ≤ I(T, ℵ₀) · ℵ₀ (§§6.3, 7.2). (5 declarations; Hodges 1993)
- *theorem, close match* — Baire-category isolation in countable closed subsets of compact Hausdorff spaces and the Cantor–Bendixson perfect-set continuum dichotomy on Polish Stone spaces (§§6.A–6.B). (5 declarations; Kechris 1995)

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Infinitary Theories and First-Order Isomorphism Spectra

`PaperLib.ModelTheory.Counting.Theory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Counting/Theory.lean) · 81 public theorems · 14 definitions · 980 lines

This module extends configuration model loci and tiered countable model counting to arbitrary $\mathcal{L}_{\omega_1\omega}$ theories (`FirstOrder.Language.Theoryω`), proves enumeration-free agreement with coded countable conjunctions, and connects infinitary theory counts to first-order fixed-carrier model classes (`FirstOrder.Language.Theory.CarrierModelClasses`) and cardinal isomorphism spectra $I(T, \kappa)$ (`FirstOrder.Language.Theory.isomorphismSpectrum`).

**Main declarations**

- `modelsOfTheoryω`, `isoSetoidOnTheoryω`, `CountableTheoryωModelClasses`, `countableTheoryωModelCount`, `theoryωClassOf`, `HasPerfectlyManyCountableTheoryωModels`, `HasTheoryωVaughtDichotomy`, `HasTheoryωVaughtCount`: model loci, restricted isomorphism setoids, countable model classes across `ℕ` and `Fin n`, cardinal counts, universe-polymorphic classes, and Vaught dichotomies for $\mathcal{L}_{\omega_1\omega}$ theories.
- `countableTheoryωModelCount_anti`, `countableTheoryωModelCount_le_continuum`, `LEquiv.countableTheoryωModelClassesEquiv`, `countableTheoryωModelClassesEquivConjunction`, `morley_countableTheoryωModelCount_le_aleph_one_or_hasPerfectlyMany`, `hasTheoryωVaughtDichotomy_of_scottHeight_le`: lattice identities, antitonicity, language transport, conjunction reduction, Morley's dichotomy, bounded-rank Vaught, and witnesses.
- `Theory.carrierModelClassesEquivIsoSetoidOnTheoryω`, `Theory.isomorphismSpectrum_aleph0_eq_lift_mk_quotient`, `Theory.lift_countableTheoryωModelCount_image_toOmega`, `Cardinal.categorical_aleph0_iff_mk_quotient_le_one`, `Theory.IsComplete.mk_quotient_isoSetoidOnTheoryω_fin_le_one`, `Theory.isomorphismSpectrum_aleph0_le_aleph_one_or_eq_continuum_of_isRelational`: bridge to first-order fixed-carrier classes, spectra, categoricity, completeness, and Morley's dichotomy.

**Literature-linked results**

- *theorem, close match* — Morley's theorem for countable L_{ω₁,ω} theories and relational first-order theories: the number of countable models up to isomorphism is either at most ℵ₁ or has a perfect set of size 2^{ℵ₀}. (3 declarations; Morley 1970)
- *theorem, close match* — Infinitary L_{ω₁,ω} theories, enumeration-free equivalence with countable conjunctions, bounded-Scott-rank Vaught dichotomy, and bridge to first-order countable isomorphism spectra I(T, ℵ₀). (11 declarations; Keisler 1971)

**Sources**: [Morley 1970](https://doi.org/10.1017/s0022481200092173), *The number of countable models*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Marker 2016](https://doi.org/10.1017/cbo9781316855560), *Lectures on Infinitary Model Theory*


