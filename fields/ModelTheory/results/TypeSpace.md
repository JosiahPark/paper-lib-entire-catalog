# Type Space

Area `PaperLib.ModelTheory.TypeSpace` of DeepMind's PaperLib: 13 modules, 356 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AtomicPrimeVaughtNeverTwo/PrimeAtomicSaturation` | 25 | Atomic and Prime Models, Weak Saturation, and Countable $\aleph_0$-Saturated Models |
| `AtomicPrimeVaughtNeverTwo/VaughtNeverTwo` | 9 | Vaught's Never Two Theorem and Ehrenfeucht's Three-Model Theory |
| `BFScatteredTypeCountInterop/ScatteredClosureRigidity` | 44 | Back-and-Forth Scatteredness, Concentration, Closure Rigidity, and Type-Count Bridge |
| `CantorBendixsonPrimeVaught/CantorBendixsonTypes` | 40 | Cantor–Bendixson Rank, Perfect-Set Dichotomy, and Countable Stone Type Spaces |
| `CantorBendixsonPrimeVaught/VaughtPrimeModels` | 9 | Vaught's Atomic and Prime Model Theorem, Countable Saturation, and Vaught's Never-Two Theorem |
| `LogicTopology` | 10 | Hausdorff Quotient Logic Topologies and Definable Descent |
| `OmittingRyllNardzewski/AtomicPrime` | 43 | Isolated Types, Omitting Types, Atomic Structures, and Prime Models |
| `OmittingRyllNardzewski/StoneTypeSpace` | 36 | Stone Type Spaces, Lindenbaum–Stone Duality, and Ryll–Nardzewski |
| `PrimeModel` | 29 | Atomic Structures and Vaught's Prime Model Theorems |
| `RyllNardzewski` | 30 | Oligomorphic Automorphism Groups and the Engeler–Ryll-Nardzewski–Svenonius Theorem |
| `StoneIsolation` | 42 | Stone-Space Isolation, Atom Formulas, and Baire Category Density |
| `StoneSpace` | 13 | Saturation under Parameter Type Equivalence and Stone-Space Comparison |
| `TypeDefinable` | 26 | Type-Definable Subsets, Logic Topology, and Parameter Type Equivalence |

### Atomic and Prime Models, Weak Saturation, and Countable $\aleph_0$-Saturated Models

`PaperLib.ModelTheory.TypeSpace.AtomicPrimeVaughtNeverTwo.PrimeAtomicSaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/AtomicPrimeVaughtNeverTwo/PrimeAtomicSaturation.lean) · 25 public theorems · 2 definitions · 1,010 lines

This module synthesizes Vaught's prime and atomic model theory for complete countable theories, defines weak saturation over a first-order theory, and constructs countable weakly saturated, $\aleph_0$-saturated, and $\omega$-saturated models of small complete theories together with their universality and isomorphism uniqueness.

**Main definitions**

- `PaperLib.ModelTheory.GrothendieckKeislerVaught.IsWeaklySaturated`: weak saturation of a model over a first-order theory (realizing every finitary complete $n$-type).

**Main results**

- `PaperLib.ModelTheory.GrothendieckKeislerVaught.forall_typeOf_isIsolated_iff_atomic`: equivalence between atomicity and isolation of all realized finitary types.
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.isPrimeModel_iff_omits_all_nonIsolated`: a countable model of a complete theory over a countable language is prime iff it omits every non-isolated finitary type.
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.countablePrimeModel_iff_atomic_isolatedDense`: Vaught's prime--atomic synthesis (characterization, uniqueness, and density criterion).
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.smallTheory_countableTypeSpaces_hasPrimeModel`: every small complete theory over a countable language admits a prime model.
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.exists_countable_weaklySaturated_of_isSmall` and `PaperLib.ModelTheory.GrothendieckKeislerVaught.exists_countable_isOmegaSaturated_of_isSmall`: every small complete theory over a countable language admits countable weakly saturated, $\aleph_0$-saturated, and $\omega$-saturated models.
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.countable_isLambdaSaturated_aleph0_universal` and `PaperLib.ModelTheory.GrothendieckKeislerVaught.countable_isLambdaSaturated_aleph0_unique`: countable universality and isomorphism uniqueness of countable $\aleph_0$-saturated models.

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Vaught 2003](https://doi.org/10.1142/9789812564894_0028), *Denumerable models of complete theories*


### Vaught's Never Two Theorem and Ehrenfeucht's Three-Model Theory

`PaperLib.ModelTheory.TypeSpace.AtomicPrimeVaughtNeverTwo.VaughtNeverTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/AtomicPrimeVaughtNeverTwo/VaughtNeverTwo.lean) · 9 public theorems · 17 definitions · 1,201 lines

This module proves Vaught's Never Two Theorem ($I(T, \aleph_0) \ne 2$) for complete theories over countable languages, and constructs Ehrenfeucht's explicit complete small theory over strict dense linear orders with countably many increasing constants witnessing $I(T, \aleph_0) = 3$.

**Main definitions**

- `PaperLib.ModelTheory.GrothendieckKeislerVaught.ehrenfeuchtLanguage`: the language of strict orders expanded with countably many constant symbols.
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.ehrenfeuchtChainSentence`: the sentence asserting $c_n < c_{n+1}$.
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.ehrenfeuchtTheory`: Ehrenfeucht's theory of strict dense linear orders without endpoints with an increasing $\omega$-chain of constants.

**Main results**

- `PaperLib.ModelTheory.GrothendieckKeislerVaught.vaughtNeverTwoTheorem_completeCountableTheory`: Vaught's Never Two Theorem, showing `isomorphismSpectrum T ℵ₀ ≠ 2` for every complete theory over a language with countably many symbols.
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.ehrenfeuchtTheory_isComplete`: completeness of Ehrenfeucht's theory.
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.ehrenfeuchtTheory_isomorphismSpectrum_aleph0`: exact countable spectrum `isomorphismSpectrum ehrenfeuchtTheory ℵ₀ = 3`.
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.ehrenfeuchtTheory_isSmall`: smallness of Ehrenfeucht's theory.

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Vaught 2003](https://doi.org/10.1142/9789812564894_0028), *Denumerable models of complete theories*


### Back-and-Forth Scatteredness, Concentration, Closure Rigidity, and Type-Count Bridge

`PaperLib.ModelTheory.TypeSpace.BFScatteredTypeCountInterop.ScatteredClosureRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/BFScatteredTypeCountInterop/ScatteredClosureRigidity.lean) · 44 public theorems · 4 definitions · 1,400 lines

This module bridges `TauCeti.BFScattered`, `TauCeti.ConcentratedAtBFLevels`, ordinal back-and-forth equivalence `TauCeti.BFEquiv`, and `TauCeti.BFSmall` with the definable and algebraic closure operators (`FirstOrder.Language.dcl` and `FirstOrder.Language.acl`) and complete tuple types under standard Lean axioms.

**Main results**

- `PaperLib.ModelTheory.BFScatteredClosureInterop.concentratedAtBFLevels_to_bfScattered_mono`, `PaperLib.ModelTheory.BFScatteredClosureInterop.bfScattered_union_iff`, `PaperLib.ModelTheory.BFScatteredClosureInterop.bfScattered_isoSaturation_iff`, `PaperLib.ModelTheory.BFScatteredClosureInterop.concentratedAtBFLevels_isoSaturation_iff`: lattice, countable-union, countable-difference, and isomorphism-saturation invariance laws linking `TauCeti.ConcentratedAtBFLevels` and `TauCeti.BFScattered`.
- `PaperLib.ModelTheory.BFScatteredClosureInterop.bfEquiv_omega0_forall_realize_iff`, `PaperLib.ModelTheory.BFScatteredClosureInterop.bfEquiv_omega0_realize_fiberCardLeFormula_iff`, `PaperLib.ModelTheory.BFScatteredClosureInterop.bfEquivSetoid_omega0_elementarilyEquivalent`: preservation of finitary formulas, fiber-cardinality formulas, and elementary equivalence at level `ω₀`.
- `PaperLib.ModelTheory.BFScatteredClosureInterop.dclGenerated_equiv_of_forall_realize_iff`, `PaperLib.ModelTheory.BFScatteredClosureInterop.aclGenerated_equiv_of_forall_realize_iff`, `comap_isoSetoid_eq_bfEquivSetoid_omega0_of_dclEmpty`, `PaperLib.ModelTheory.BFScatteredClosureInterop.bfScattered_dclGenerated_countableIso`: isomorphism rigidity for `dcl`- and `acl`-generated structures (`ω₀` collapse over `∅` and `ω₀ + ω₀` collapse over finite parameter tuples), yielding countably many isomorphism classes on any back-and-forth scattered or concentrated class and under countable realized type counts.
- `PaperLib.ModelTheory.BFScatteredClosureInterop.finite_autFixing_orbit_of_mem_acl`, `PaperLib.ModelTheory.BFScatteredClosureInterop.finite_tuple_orbit_of_mem_acl`, `PaperLib.ModelTheory.BFScatteredClosureInterop.bfScattered_of_bfSmall_decoded`, `PaperLib.ModelTheory.BFScatteredClosureInterop.bfSmall_single_of_aclEmpty`: finiteness of automorphism-stabilizer and `BFEquiv`-all orbits of algebraic tuples, and the bridge between `TauCeti.BFSmall` and `TauCeti.BFScattered`.
- `PaperLib.ModelTheory.BFScatteredClosureInterop.dcl_empty_toStructure_eq_empty_of_infinite`, `PaperLib.ModelTheory.BFScatteredClosureInterop.acl_empty_toStructure_eq_empty_of_infinite`, `PaperLib.ModelTheory.BFScatteredClosureInterop.pureEquality_emptyTheory_bfScattered`: trivial `dcl`/`acl` on infinite pure-equality structures and back-and-forth scatteredness of pure-equality configuration classes.

**Literature-linked results**

- *theorem, close match* — Closure properties of back-and-forth scattered classes, isomorphism rigidity of dcl(emptyset)- and acl(emptyset)-generated models under elementary equivalence and back-and-forth equivalence, finite orbits of algebraic elements, and scatteredness of acl-generated models of small theories. (11 declarations; Morley 1970; Karp 2014; Keisler 1971; Hodges 1993)

**Sources**: [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Morley 1970](https://doi.org/10.1017/s0022481200092173), *The number of countable models*; [Karp 2014](https://doi.org/10.1016/b978-0-7204-2233-7.50043-5), *Finite-Quantifier Equivalence*


### Cantor–Bendixson Rank, Perfect-Set Dichotomy, and Countable Stone Type Spaces

`PaperLib.ModelTheory.TypeSpace.CantorBendixsonPrimeVaught.CantorBendixsonTypes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/CantorBendixsonPrimeVaught/CantorBendixsonTypes.lean) · 40 public theorems · 12 definitions · 1,249 lines

Flags: 2 formalization caveats

This module develops the Cantor–Bendixson theory of complete type spaces `T.CompleteType α` over arbitrary first-order theories `T : L.Theory`, together with the perfect-set dichotomy, characterizations of countable type spaces, compatibility with finite-order `TopologicalSpace.cantorBendixsonRank`, and a rank-1 sharpness witness under standard Lean axioms.

**Main definitions**

- `PaperLib.ModelTheory.MorleyKPTValued.stoneCBDerivative`: transfinite Cantor–Bendixson derivative on Stone type spaces `T.CompleteType α`.
- `PaperLib.ModelTheory.MorleyKPTValued.IsScatteredStoneSet`: scatteredness of a subset of `T.CompleteType α` via vanishing of its perfect kernel.
- `PaperLib.ModelTheory.MorleyKPTValued.stoneCBRankPoint`, `PaperLib.ModelTheory.MorleyKPTValued.stoneCBRank`, and `PaperLib.ModelTheory.MorleyKPTValued.stoneCBDegree`: ordinal Cantor–Bendixson rank and degree.
- `PaperLib.ModelTheory.MorleyKPTValued.natPredicateSingletonStructure`: singleton-predicate structure on `ℕ` providing a rank-1 scattered witness.

**Main results**

- `PaperLib.ModelTheory.MorleyKPTValued.isScatteredSpace_iff_perfectKernel_eq_empty` and `PaperLib.ModelTheory.MorleyKPTValued.isScatteredStoneSet_tfae`: equivalences between empty perfect kernel, scatteredness, and absence of nonempty perfect subsets.
- `PaperLib.ModelTheory.MorleyKPTValued.cantorBendixsonRank_stoneSpace`: every nonempty closed scattered subset has successor vanishing ordinal `β + 1`, finite nonempty `β`-th derivative, and positive Cantor–Bendixson degree.
- `PaperLib.ModelTheory.MorleyKPTValued.stoneCBRank_le_natCast_iff_cantorBendixsonRank_le` and `PaperLib.ModelTheory.MorleyKPTValued.stoneCBRank_eq_natCast_iff_cantorBendixsonRank_eq`: compatibility with finite-order `TopologicalSpace.cantorBendixsonRank`.
- `PaperLib.ModelTheory.MorleyKPTValued.dense_isIsolated_of_isScatteredSpace`, `PaperLib.ModelTheory.MorleyKPTValued.card_completeType_le_sentence_of_isScatteredSpace`, and `PaperLib.ModelTheory.MorleyKPTValued.countable_completeType_of_isScatteredSpace`: density of isolated types and cardinality bounds on scattered type spaces.
- `PaperLib.ModelTheory.MorleyKPTValued.exists_continuous_surjection_cantor_of_not_isScatteredSpace` and `PaperLib.ModelTheory.MorleyKPTValued.continuum_le_card_completeType_of_not_isScatteredSpace`: continuous Cantor surjection and continuum lower bound on non-scattered type spaces.
- `PaperLib.ModelTheory.MorleyKPTValued.countableTypeSpaces_iff_scattered_allCBFinite` and `PaperLib.ModelTheory.MorleyKPTValued.isScattered_and_countable_of_finite_cantorBendixsonRank`: characterizations of countable type spaces.
- `PaperLib.ModelTheory.MorleyKPTValued.stoneCBRank_natPredicate_singleton`: rank-1 sharpness witness.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Poizat 2000](https://doi.org/10.1007/978-1-4419-8622-1), *A Course in Model Theory*; [Morley 1965](https://doi.org/10.1090/s0002-9947-1965-0175782-0), *Categoricity in power*


### Vaught's Atomic and Prime Model Theorem, Countable Saturation, and Vaught's Never-Two Theorem

`PaperLib.ModelTheory.TypeSpace.CantorBendixsonPrimeVaught.VaughtPrimeModels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/CantorBendixsonPrimeVaught/VaughtPrimeModels.lean) · 9 public theorems · 9 definitions · 1,434 lines

Develops Vaught's countable-model theorems on top of `CantorBendixsonTypes` under standard Lean axioms, together with positive and negative sharpness witnesses.

**Main results**

- All declarations lie in `PaperLib.ModelTheory.MorleyKPTValued`:
- `vaught_atomicPrimeModel_exists_unique`: Vaught's atomic and prime model characterization, uniqueness, and existence criterion (primality and atomicity stated unbundled via `M ↪ₑ[L] N` and `L.BoundedFormula Empty n`).
- `exists_countable_saturated_model_of_isSmall` and `nonempty_equiv_of_countable_isLambdaSaturated_aleph0`: existence and uniqueness of countable $\aleph_0$-saturated models of small complete theories.
- `forall_countable_completeType_of_isomorphismSpectrum_aleph0_lt_continuum`: sub-continuum countable isomorphism spectrum implies smallness.
- `vaught_neverTwoCountableModels_preliminary` and `cantorBendixson_scattered_prime_and_saturated_of_small`: Vaught's never-two theorem $I(T, \aleph_0) \ne 2$ and synthesis for small theories.
- `stoneCBRank_empty_fin_two`, `empty_infiniteTheory_scattered_prime_saturated`, and `not_isScatteredSpace_natPredicate_set_nat`: positive and negative sharpness witnesses.

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Vaught 2003](https://doi.org/10.1142/9789812564894_0028), *Denumerable models of complete theories*


### Hausdorff Quotient Logic Topologies and Definable Descent

`PaperLib.ModelTheory.TypeSpace.LogicTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/LogicTopology.lean) · 10 public theorems · 0 definitions · 235 lines

This file establishes saturated open separation, Hausdorff (`T₂`) and compact normal (`T₄`) separation properties, and clopen/open/closed quotient projections for the model-theoretic quotient logic topology on `Quotient (typeEquivSetoid L M A α)` coinduced from `typeDefinableTopology L M A α`.

**Main definitions**

- This module contains no new definitions; it builds on `PaperLib.FirstOrder.Language.typeDefinableTopology`, `PaperLib.FirstOrder.Language.typeEquivSetoid`, and `PaperLib.Setoid.HasSaturatedOpenSeparation`.

**Main results**

- `PaperLib.FirstOrder.Language.hasSaturatedOpenSeparation_typeEquivSetoid`: saturated open separation of `typeEquivSetoid L M A α` on `(α → M, typeDefinableTopology L M A α)`.
- `PaperLib.FirstOrder.Language.t2Space_quotient_typeEquivSetoid`: Hausdorff (`T₂`) separation of the quotient logic space `Quotient (typeEquivSetoid L M A α)`.
- `PaperLib.FirstOrder.Language.t4Space_quotient_typeEquivSetoid_of_compactSpace`: normal (`T₄`) separation of `Quotient (typeEquivSetoid L M A α)` when `(α → M, typeDefinableTopology L M A α)` is compact.
- `PaperLib.FirstOrder.Language.t2Setoid_le_typeEquivSetoid`: containment of `t2Setoid` in `typeEquivSetoid L M A α` for `typeDefinableTopology L M A α`.
- `PaperLib.Set.Definable.isClopen_image_quotientMk_typeEquivSetoid`, `PaperLib.Set.Definable.isOpen_image_quotientMk_typeEquivSetoid`, and `PaperLib.Set.Definable.isClosed_image_quotientMk_typeEquivSetoid`: clopen, open, and closed descent of `A`-definable sets to `Quotient (typeEquivSetoid L M A α)`.
- `PaperLib.FirstOrder.Language.IsTypeDefinable.isClosed_image_quotientMk_typeEquivSetoid`: closed descent of `A`-type-definable sets to `Quotient (typeEquivSetoid L M A α)`.
- `PaperLib.FirstOrder.Language.t4Space_quotient_typeEquivSetoid_finThree` and `PaperLib.FirstOrder.Language.exists_nontrivial_t4Space_quotient_typeEquivSetoid`: concrete nontrivial `T₄` quotient logic topology witnesses on `Fin 3` over `FirstOrder.Language.empty`.

**Literature-linked results**

- *theorem, close match* — Saturated open separation, Hausdorff and compact normal separation on type-equivalence quotients, and definable/type-definable descent. (9 declarations; Tent & Ziegler 2012; Hodges 1997; Engelking 1989; Newelski 2009)

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Hodges 1997, *A Shorter Model Theory*; Engelking 1989, *General Topology*; [Newelski 2009](https://doi.org/10.2178/jsl/1231082302), *Topological dynamics of definable group actions*


### Isolated Types, Omitting Types, Atomic Structures, and Prime Models

`PaperLib.ModelTheory.TypeSpace.OmittingRyllNardzewski.AtomicPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/OmittingRyllNardzewski/AtomicPrime.lean) · 43 public theorems · 9 definitions · 1,310 lines

This module provides a self-contained, universe-polymorphic formalization of Stone-space isolation in spaces of complete first-order types, the countable Henkin–Orey omitting types theorem, and Vaught's theory of atomic and prime models under standard Lean axioms.

**Main definitions**

- `PaperLib.ModelTheory.TypesNIPSimple.CompleteTypeSpace`, `PaperLib.ModelTheory.TypesNIPSimple.IsIsolatedType`, `PaperLib.ModelTheory.TypesNIPSimple.boundedToFinSentence`, `PaperLib.ModelTheory.TypesNIPSimple.finSentenceToBounded`, `PaperLib.ModelTheory.TypesNIPSimple.IsIsolatingFormula`: Stone type spaces, isolated types, and isolating $n$-formulas.
- `PaperLib.ModelTheory.TypesNIPSimple.IsAtomicModel`, `PaperLib.ModelTheory.TypesNIPSimple.IsPrimeModel`: atomic structures and prime models of first-order theories.

**Main results**

- `PaperLib.ModelTheory.TypesNIPSimple.isIsolatedType_tfae`, `PaperLib.ModelTheory.TypesNIPSimple.dense_isIsolatedType_of_countable`, `PaperLib.ModelTheory.TypesNIPSimple.finite_completeTypeSpace_iff_forall_isIsolatedType`, `PaperLib.ModelTheory.TypesNIPSimple.IsIsolatedType.exists_realization`: topological and syntactic characterizations of isolated types, Baire density, finiteness, and mandatory realization.
- `PaperLib.ModelTheory.TypesNIPSimple.henkinOmittingTypes_countable_partial`, `PaperLib.ModelTheory.TypesNIPSimple.henkinOmittingTypes_countable`, `PaperLib.ModelTheory.TypesNIPSimple.isIsolatedType_iff_realized_in_every_countable_model`: the countable Henkin–Orey omitting types theorem and its converse.
- `PaperLib.ModelTheory.TypesNIPSimple.IsAtomicModel.nonempty_equiv`, `PaperLib.ModelTheory.TypesNIPSimple.isPrimeModel_iff_countable_and_isAtomicModel`, `PaperLib.ModelTheory.TypesNIPSimple.IsPrimeModel.nonempty_equiv`, `PaperLib.ModelTheory.TypesNIPSimple.exists_countable_atomicModel_iff_dense_isolatedTypes`, `PaperLib.ModelTheory.TypesNIPSimple.exists_primeModel_iff_dense_isolatedTypes`, `PaperLib.ModelTheory.TypesNIPSimple.exists_primeModel_of_countable_typeSpace`: Vaught's atomic and prime model theorems, plus canonical witnesses on `Fin 2` and $(\mathbb{Z}, 0, 1, 2, \dots)$.

**Literature-linked results**

- *theorem, exact match* — Henkin-Orey Omitting Types Theorem for countable families of non-isolated partial and complete types in countable languages, and characterization of isolated types as those realized in every countable model. (6 declarations; Henkin 1954; Orey 1956; Marker 2002; Hodges 1997)
- *theorem, exact match* — Vaught's theorems on countable atomic and prime models: back-and-forth isomorphism uniqueness of countable atomic models, prime-iff-countable-and-atomic, and prime model existence iff isolated types are dense in every S_n(T). (6 declarations; Vaught 2003; Chang & Keisler 1966; Marker 2002; Tent & Ziegler 2012)

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Vaught 2003](https://doi.org/10.1142/9789812564894_0028), *Denumerable models of complete theories*; [Henkin 1954](https://doi.org/10.2307/2268617), *A generalization of the concept of ω-consistency*; [Orey 1956](https://doi.org/10.2307/2269096), *On ω-consistency and related properties*; Hodges 1997, *A Shorter Model Theory*


### Stone Type Spaces, Lindenbaum–Stone Duality, and Ryll–Nardzewski

`PaperLib.ModelTheory.TypeSpace.OmittingRyllNardzewski.StoneTypeSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/OmittingRyllNardzewski/StoneTypeSpace.lean) · 36 public theorems · 8 definitions · 1,030 lines

Building on the Stone-space isolation, omitting types, and atomic/prime model theory in `PaperLib.ModelTheory.TypeSpace.OmittingRyllNardzewski.AtomicPrime`, this module provides a universe-polymorphic formalization of parameter-set type spaces, Lindenbaum–Stone duality, oligomorphic automorphism groups, and the Engeler–Ryll-Nardzewski–Svenonius theorem under standard Lean axioms.

**Main definitions**

- `PaperLib.ModelTheory.TypesNIPSimple.CompleteTypeSpaceOver`, `PaperLib.ModelTheory.TypesNIPSimple.typeOfOver`, `PaperLib.ModelTheory.TypesNIPSimple.restrictCompleteTypeOver`: Stone spaces of complete $n$-types over parameter sets $A \subseteq M$ and natural restriction maps for $A \subseteq B$.
- `PaperLib.ModelTheory.TypesNIPSimple.tupleAutOrbitSetoid`, `PaperLib.ModelTheory.TypesNIPSimple.IsOligomorphic`: automorphism-orbit equivalence on finite tuples and oligomorphic structures.

**Main results**

- `PaperLib.ModelTheory.TypesNIPSimple.continuous_restrictCompleteTypeOver`, `PaperLib.ModelTheory.TypesNIPSimple.surjective_restrictCompleteTypeOver`: continuity, surjectivity, and functoriality of parameter-set type restriction.
- `PaperLib.ModelTheory.TypesNIPSimple.isClopen_iff_exists_sentence_completeTypeSpace`, `PaperLib.ModelTheory.TypesNIPSimple.isAtom_lindenbaum_iff`, `PaperLib.ModelTheory.TypesNIPSimple.isAtomic_lindenbaum_iff_dense_isIsolatedType`, `PaperLib.ModelTheory.TypesNIPSimple.finite_lindenbaum_iff_finite_completeTypeSpace`: Stone topology, Lindenbaum–Stone atom duality, and finiteness equivalences.
- `PaperLib.ModelTheory.TypesNIPSimple.IsIsolatedType.exists_realization_over`, `PaperLib.ModelTheory.TypesNIPSimple.IsIsolatedType.exists_realization_over_model`: realization of isolated types over parameter sets.
- `PaperLib.ModelTheory.TypesNIPSimple.ryllNardzewski_tfae`, `PaperLib.ModelTheory.TypesNIPSimple.ryllNardzewski_omegaCategorical_iff_finiteTypes`, `PaperLib.ModelTheory.TypesNIPSimple.ryllNardzewski_completeTheory_iff_isOligomorphic`: the Engeler–Ryll-Nardzewski–Svenonius theorem, illustrated on $(\mathbb{Q}, \le)$ and $(\mathbb{Z}, \le)$.

**Literature-linked results**

- *theorem, exact match* — Compact Hausdorff totally disconnected (Stone) and Baire topology of S_alpha(T), clopen-formula correspondence, and Stone duality between isolated types and atoms of the Lindenbaum-Tarski algebra. (10 declarations; Stone 1936; Hodges 1993; Marker 2002; Tent & Ziegler 2012)
- *theorem, exact match* — Engeler-Ryll-Nardzewski-Svenonius Theorem characterizing aleph_0-categorical countable complete theories via finiteness of S_n(T), universal isolation of types, finiteness of Lindenbaum-Tarski algebras, and oligomorphicity of countable models, illustrated on (Q, &lt;=) vs (Z, &lt;=). (6 declarations; Ryll-Nardzewski 1959; Engeler 1959; Cameron 1990; Hodges 1993)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Cameron 1990](https://doi.org/10.1017/cbo9780511549809), *Oligomorphic Permutation Groups*; [Ryll-Nardzewski 1959](https://zbmath.org/3190329), *On the categoricity in power &lt;= aleph_0*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*; [Engeler 1959](https://doi.org/10.1002/malq.19590051411), *Äquivalenzklassen von n‐Tupeln*


### Atomic Structures and Vaught's Prime Model Theorems

`PaperLib.ModelTheory.TypeSpace.PrimeModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/PrimeModel.lean) · 29 public theorems · 4 definitions · 863 lines

This module develops atomic first-order structures, prime models, and Vaught's structural characterization, uniqueness, and existence theorems, building on the Stone-space isolation and atom-formula infrastructure in `PaperLib.ModelTheory.TypeSpace.StoneIsolation`:

1. **Atomic Structures and Prime Models**: `PaperLib.FirstOrder.Language.IsAtomicStructure` defines atomic `L`-structures via isolation of every finite tuple over `M`, characterized for nonempty models of a complete theory `T` by Stone-space isolation of `T.typeOf a` (`PaperLib.FirstOrder.Language.isAtomicStructure_iff_typeOf_isIsolated`) and realization of `T`-atom formulas (`PaperLib.FirstOrder.Language.isAtomicStructure_iff_exists_isAtomFormula`). `PaperLib.FirstOrder.Language.Theory.IsPrimeModel` formalizes prime models of `T`, with universe-polymorphic elementary embeddings into arbitrary nonempty models (`PaperLib.FirstOrder.Language.Theory.IsPrimeModel.nonempty_elementaryEmbedding`) and isomorphism invariance (`PaperLib.FirstOrder.Language.Equiv.isPrimeModel_iff`).
2. **Vaught's Forth, Uniqueness, Prime–Atomic Equivalence, and Existence Theorems**: Over arbitrary languages, countable nonempty atomic structures satisfy the tuple-preserving elementary forth theorem (`PaperLib.FirstOrder.Language.IsAtomicStructure.exists_elementaryEmbedding_comp_eq`, `PaperLib.FirstOrder.Language.IsAtomicStructure.exists_elementaryEmbedding_of_typeOf_eq`), embed elementarily into elementarily equivalent structures (`PaperLib.FirstOrder.Language.IsAtomicStructure.nonempty_elementaryEmbedding`), give prime models of complete theories (`PaperLib.FirstOrder.Language.Theory.IsComplete.isPrimeModel_of_isAtomicStructure`), and are unique up to isomorphism (`PaperLib.FirstOrder.Language.IsAtomicStructure.nonempty_equiv`). Over countable languages and complete theories, prime models coincide with countable nonempty atomic models (`PaperLib.FirstOrder.Language.Theory.isPrimeModel_iff_countable_and_isAtomicStructure`), are unique up to isomorphism (`PaperLib.FirstOrder.Language.Theory.IsPrimeModel.nonempty_equiv`), exist if and only if isolated `n`-types are dense in `T.CompleteType (Fin n)` for all `n` (`PaperLib.FirstOrder.Language.Theory.exists_countable_atomic_model_iff_dense`, `PaperLib.FirstOrder.Language.Theory.exists_primeModel_iff_dense`), and always exist for small complete theories (`PaperLib.FirstOrder.Language.Theory.exists_primeModel_of_countable_completeType`).
3. **Nontrivial Positive and Negative Witnesses**: Domain-authentic `[Nontrivial]` witnesses for `IsAtomicStructure` (`Fin 2` over `Language.empty` vs `ℤ` over `Language.empty[[ℕ]]`) and `Theory.IsPrimeModel` (`Fin 2` vs `Set ℕ`).

**Main definitions**

- `PaperLib.FirstOrder.Language.IsAtomicStructure`: atomic `L`-structures via single-formula isolation of every finite tuple.
- `PaperLib.FirstOrder.Language.Theory.IsPrimeModel`: prime models of an `L`-theory `T`.

**Main results**

- `PaperLib.FirstOrder.Language.IsAtomicStructure.of_elementaryEmbedding`, `PaperLib.FirstOrder.Language.Equiv.isAtomicStructure_iff`, `PaperLib.FirstOrder.Language.isAtomicStructure_iff_exists_isAtomFormula`, `PaperLib.FirstOrder.Language.isAtomicStructure_iff_typeOf_isIsolated`, `PaperLib.FirstOrder.Language.Theory.IsPrimeModel.nonempty_elementaryEmbedding`, `PaperLib.FirstOrder.Language.Equiv.isPrimeModel_iff`.
- `PaperLib.FirstOrder.Language.IsAtomicStructure.exists_snoc_realize_iff`, `PaperLib.FirstOrder.Language.IsAtomicStructure.exists_elementaryEmbedding_comp_eq`, `PaperLib.FirstOrder.Language.IsAtomicStructure.exists_elementaryEmbedding_of_typeOf_eq`, `PaperLib.FirstOrder.Language.IsAtomicStructure.nonempty_elementaryEmbedding`, `PaperLib.FirstOrder.Language.Theory.IsComplete.isPrimeModel_of_isAtomicStructure`, `PaperLib.FirstOrder.Language.IsAtomicStructure.nonempty_equiv`, `PaperLib.FirstOrder.Language.Theory.isPrimeModel_iff_countable_and_isAtomicStructure`, `PaperLib.FirstOrder.Language.Theory.IsPrimeModel.nonempty_equiv`, `PaperLib.FirstOrder.Language.Theory.exists_countable_atomic_model_iff_dense`, `PaperLib.FirstOrder.Language.Theory.exists_primeModel_iff_dense`, `PaperLib.FirstOrder.Language.Theory.exists_primeModel_of_countable_completeType`.
- `PaperLib.FirstOrder.Language.isAtomicStructure_empty_fin_two`, `PaperLib.FirstOrder.Language.not_isAtomicStructure_empty_withConstants_nat_int`, `PaperLib.FirstOrder.Language.isPrimeModel_empty_fin_two`, `PaperLib.FirstOrder.Language.not_isPrimeModel_empty_infiniteTheory_set_nat`, `PaperLib.FirstOrder.Language.exists_nontrivial_isAtomicStructure`, `PaperLib.FirstOrder.Language.exists_nontrivial_not_isAtomicStructure`, `PaperLib.FirstOrder.Language.exists_nontrivial_isPrimeModel`, `PaperLib.FirstOrder.Language.exists_nontrivial_not_isPrimeModel`.

**Literature-linked results**

- *theorem, exact match* — Atomic first-order structures and prime models (elementarily embedding into all nonempty models of T). (2 declarations; Vaught 2003; Hodges 1993)
- *theorem, exact match* — Vaught's theorems: prime iff countable and atomic (for complete countable theories), uniqueness up to isomorphism, and existence iff isolated types are dense. (6 declarations; Vaught 2003; Hodges 1993; Marker 2002)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Vaught 2003](https://doi.org/10.1142/9789812564894_0028), *Denumerable models of complete theories*


### Oligomorphic Automorphism Groups and the Engeler–Ryll-Nardzewski–Svenonius Theorem

`PaperLib.ModelTheory.TypeSpace.RyllNardzewski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/RyllNardzewski.lean) · 30 public theorems · 9 definitions · 1,277 lines

This module develops automorphism orbits, oligomorphicity, $\omega$-categoricity, and the no-algebraicity property for countable first-order structures:

1. **Automorphism orbits and invariance**: coordinatewise action of `M ≃[L] M` on tuples `α → M`, orbit equivalence `autOrbitSetoid`, invariant relations `IsAutInvariant`, and oligomorphicity `HasFinitelyManyOrbits`.
2. **Type isolation and the Engeler–Ryll-Nardzewski–Svenonius theorem**: equivalence between `IsOmegaCategorical`, finiteness of complete $n$-type spaces `(L.completeTheory M).CompleteType`, first-order $\emptyset$-definability of all `Aut(M)`-invariant finitary relations, and `HasFinitelyManyOrbits`, proved under standard Lean axioms via the first-order omitting types theorem, compactness of Stone type spaces, and countable back-and-forth systems.
3. **First-order expansions, dense linear orders, and no algebraicity**: preservation of oligomorphicity and $\omega$-categoricity under first-order $\emptyset$-definable relational expansions, $\omega$-categoricity and no algebraicity of $(\mathbb{Q}; \le)$, and the infinite pointwise-stabilizer orbit characterization of `HasNoAlgebraicity`.

**Main definitions**

- `PaperLib.ModelTheory.autOrbit`: orbit of a tuple `a : α → M` under `M ≃[L] M`.
- `PaperLib.ModelTheory.autOrbitSetoid`: orbit equivalence relation on `α → M`.
- `PaperLib.ModelTheory.IsAutInvariant`: invariance of `R : Set (α → M)` under `M ≃[L] M`.
- `PaperLib.ModelTheory.HasFinitelyManyOrbits`: oligomorphicity of `M ≃[L] M` on all finite powers.
- `PaperLib.ModelTheory.IsOmegaCategorical`: countably infinite structure whose complete theory has a unique countable model up to isomorphism.
- `PaperLib.ModelTheory.IsPreservedByAllPermutations`: structure invariant under every bijection of its carrier.
- `PaperLib.ModelTheory.HasNoAlgebraicity`: structure in which every parameter-definable unary set is contained in the parameter set or infinite.

**Main results**

- `PaperLib.ModelTheory.ryllNardzewski_tfae`: equivalence of $\omega$-categoricity, finite complete $n$-type spaces, $\emptyset$-definability of `Aut`-invariant relations, and oligomorphicity.
- `PaperLib.ModelTheory.definable_autOrbit_of_isOmegaCategorical`: every `Aut(M)`-orbit on `Fin n → M` is $\emptyset$-definable in an $\omega$-categorical structure.
- `PaperLib.ModelTheory.HasFinitelyManyOrbits.of_definable_relational_expansion`: oligomorphicity transfers to any relational structure whose relations are $\emptyset$-definable in an oligomorphic base structure.
- `PaperLib.ModelTheory.isOmegaCategorical_rat_order`: $(\mathbb{Q}; \le)$ is $\omega$-categorical.
- `PaperLib.ModelTheory.hasNoAlgebraicity_rat_order`: $(\mathbb{Q}; \le)$ has no algebraicity.
- `PaperLib.ModelTheory.HasNoAlgebraicity.infinite_stabilizer_orbit`: under $\omega$-categoricity and `HasNoAlgebraicity`, every element outside a finite parameter tuple has an infinite orbit under the pointwise stabilizer of that tuple.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Cameron 1990](https://doi.org/10.1017/cbo9780511549809), *Oligomorphic Permutation Groups*


### Stone-Space Isolation, Atom Formulas, and Baire Category Density

`PaperLib.ModelTheory.TypeSpace.StoneIsolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/StoneIsolation.lean) · 42 public theorems · 5 definitions · 865 lines

This module develops Stone-space isolation in spaces of complete types `T.CompleteType α` and finitary atom formulas over a first-order theory `T`:

1. **Stone-Space Isolation and Baire Category Density**: `PaperLib.FirstOrder.Language.Theory.CompleteType.IsIsolated` characterizes isolated points in the Stone space `T.CompleteType α` via basic clopen singletons `T.typesWith φ = {p}`, openness of `{p}`, and syntactic implication over `(L.lhomWithConstants α).onTheory T`, packaged as an equivalence list in `PaperLib.FirstOrder.Language.Theory.CompleteType.isIsolated_tfae`. Topological density of isolated complete `α`-types is characterized syntactically by `PaperLib.FirstOrder.Language.Theory.CompleteType.dense_setOf_isIsolated_iff` and holds automatically whenever `T.CompleteType α` is countable by the Baire category theorem (`PaperLib.FirstOrder.Language.Theory.CompleteType.dense_setOf_isIsolated_of_countable`).
2. **Atom Formulas and Mandatory Realization**: `PaperLib.FirstOrder.Language.Theory.IsAtomFormula` defines consistent formulas deciding all formulas of the same arity modulo `T`, bridged to Stone-space isolation on `Fin n` via `PaperLib.FirstOrder.Language.BoundedFormula.toFinSentence` and `PaperLib.FirstOrder.Language.Sentence.toBoundedFormulaFin` (`PaperLib.FirstOrder.Language.Theory.CompleteType.isIsolated_fin_iff_exists_isAtomFormula`, `PaperLib.FirstOrder.Language.Theory.CompleteType.dense_setOf_isIsolated_fin_iff`). Over complete theories, isolated `n`-types are realized in every nonempty model (`PaperLib.FirstOrder.Language.Theory.CompleteType.IsIsolated.exists_typeOf_eq`).
3. **Nontrivial Positive and Negative Witnesses**: Domain-authentic `[Nontrivial]` witnesses for `Theory.CompleteType.IsIsolated` and `Theory.IsAtomFormula` (`Fin 2` over `Language.empty` vs `ℤ` over `Language.empty[[ℕ]]`).

**Main definitions**

- `PaperLib.FirstOrder.Language.Theory.CompleteType.IsIsolated`: topological isolation in `T.CompleteType α`.
- `PaperLib.FirstOrder.Language.BoundedFormula.toFinSentence`: converts `L.BoundedFormula Empty n` to `L[[Fin n]].Sentence`.
- `PaperLib.FirstOrder.Language.Sentence.toBoundedFormulaFin`: converts `L[[Fin n]].Sentence` to `L.BoundedFormula Empty n`.
- `PaperLib.FirstOrder.Language.Theory.IsAtomFormula`: consistent finitary formulas deciding all formulas of the same arity modulo `T`.
- `PaperLib.FirstOrder.Language.Theory.IsAtomFormula.isolatedType`: the unique complete `Fin n`-type isolated by an atom formula.

**Main results**

- `PaperLib.FirstOrder.Language.Theory.typesWith_nonempty_iff`, `PaperLib.FirstOrder.Language.Theory.CompleteType.isIsolated_iff_isOpen_singleton`, `PaperLib.FirstOrder.Language.Theory.CompleteType.isIsolated_iff_exists_models_imp`, and the satisfiability variant `Theory.CompleteType.isIsolated_iff_exists_satisfiable_and_models_imp`, `PaperLib.FirstOrder.Language.Theory.CompleteType.isIsolated_tfae`, `PaperLib.FirstOrder.Language.Theory.CompleteType.dense_setOf_isIsolated_iff`, `PaperLib.FirstOrder.Language.Theory.CompleteType.dense_setOf_isIsolated_of_countable`.
- `PaperLib.FirstOrder.Language.Theory.IsAtomFormula.existsUnique_mem`, `PaperLib.FirstOrder.Language.Theory.CompleteType.IsIsolated.exists_isAtomFormula`, `PaperLib.FirstOrder.Language.Theory.CompleteType.isIsolated_fin_iff_exists_isAtomFormula`, `PaperLib.FirstOrder.Language.Theory.CompleteType.IsIsolated.exists_typeOf_eq`, `PaperLib.FirstOrder.Language.Theory.CompleteType.dense_setOf_isIsolated_fin_iff`.
- `PaperLib.FirstOrder.Language.isAtomFormula_empty_fin_two_eq01`, `PaperLib.FirstOrder.Language.typesWith_eq01_empty_fin_two`, `PaperLib.FirstOrder.Language.isIsolated_typeOf_empty_fin_two_zero_zero`, `PaperLib.FirstOrder.Language.not_isAtomFormula_empty_fin_two_top`, `PaperLib.FirstOrder.Language.not_isIsolated_typeOf_empty_withConstants_nat_int_neg_one`, `PaperLib.FirstOrder.Language.exists_nontrivial_isIsolated`, `PaperLib.FirstOrder.Language.exists_nontrivial_not_isIsolated`, `PaperLib.FirstOrder.Language.exists_nontrivial_isAtomFormula`, `PaperLib.FirstOrder.Language.exists_nontrivial_not_isAtomFormula`.

**Literature-linked results**

- *theorem, exact match* — Isolated complete types, finitary atom (complete) formulas modulo T, and unique type isolated by an atom formula. (3 declarations; Vaught 2003; Hodges 1993)
- *theorem, exact match* — Topological-syntactic equivalence for type isolation and Baire category density of isolated types when S_alpha(T) is countable. (4 declarations; Vaught 2003; Hodges 1993; Marker 2002)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Vaught 2003](https://doi.org/10.1142/9789812564894_0028), *Denumerable models of complete theories*


### Saturation under Parameter Type Equivalence and Stone-Space Comparison

`PaperLib.ModelTheory.TypeSpace.StoneSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/StoneSpace.lean) · 13 public theorems · 1 definitions · 280 lines

This file proves saturation of definable, type-definable, closed, and open subsets of Cartesian powers `α → M` under the parameter type-equivalence setoid `PaperLib.FirstOrder.Language.typeEquivSetoid`, and constructs the canonical Stone-space comparison map from the empty-parameter type-equivalence quotient `Quotient (typeEquivSetoid L M ∅ α)` into `FirstOrder.Language.Theory.CompleteType`.

**Main definitions**

- `PaperLib.FirstOrder.Language.Theory.quotientTypeEquivToCompleteType`: canonical comparison map `Quotient (typeEquivSetoid L M ∅ α) → T.CompleteType α` factoring `T.typeOf`.

**Main results**

- `PaperLib.Set.Definable.isSaturated_typeEquivSetoid`, `PaperLib.FirstOrder.Language.IsTypeDefinable.isSaturated_typeEquivSetoid`, `PaperLib.FirstOrder.Language.isSaturated_typeEquivSetoid_of_isClosed`, and `PaperLib.FirstOrder.Language.isSaturated_typeEquivSetoid_of_isOpen`: every `A`-definable, `A`-type-definable, closed, or open subset in `typeDefinableTopology L M A α` is saturated for `typeEquivSetoid L M A α`.
- `PaperLib.FirstOrder.Language.Theory.continuous_typeOf_typeDefinableTopology`: continuity of `T.typeOf` from `typeDefinableTopology L M ∅ α` to `T.CompleteType α`.
- `PaperLib.FirstOrder.Language.Theory.injective_quotientTypeEquivToCompleteType`, `PaperLib.FirstOrder.Language.Theory.range_quotientTypeEquivToCompleteType`, and `PaperLib.FirstOrder.Language.Theory.continuous_quotientTypeEquivToCompleteType`: injectivity, range identification with `T.realizedTypes M α`, and continuity of `quotientTypeEquivToCompleteType`.
- `PaperLib.FirstOrder.Language.Theory.isClosedEmbedding_quotientTypeEquivToCompleteType`: closed topological embedding into `T.CompleteType α` when `(α → M, typeDefinableTopology L M ∅ α)` is compact.
- `PaperLib.FirstOrder.Language.Theory.nontrivial_quotientTypeEquiv_finThree`, `PaperLib.FirstOrder.Language.Theory.isClosedEmbedding_quotientTypeEquivToCompleteType_finThree`, and `PaperLib.FirstOrder.Language.Theory.exists_nontrivial_quotientTypeEquiv_isClosedEmbedding`: concrete nontrivial closed-embedding witnesses on `Fin 2 → Fin 3` over `FirstOrder.Language.empty`.

**Literature-linked results**

- *theorem, close match* — Saturation of definable/closed subsets under type equivalence and the closed embedding into the Stone space of complete types. (7 declarations; Tent & Ziegler 2012; Hodges 1997; Stone 1938; Newelski 2009)

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Hodges 1997, *A Shorter Model Theory*; Engelking 1989, *General Topology*; [Stone 1938](http://dml.cz/dmlcz/124080), *Topological representations of distributive lattices and Brouwerian logics*; [Newelski 2009](https://doi.org/10.2178/jsl/1231082302), *Topological dynamics of definable group actions*


### Type-Definable Subsets, Logic Topology, and Parameter Type Equivalence

`PaperLib.ModelTheory.TypeSpace.TypeDefinable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/TypeSpace/TypeDefinable.lean) · 26 public theorems · 3 definitions · 414 lines

This file develops first-order type-definable subsets of Cartesian powers `α → M` over a parameter set `A : Set M` in a structure `M` for a first-order language `L`, the closed-set logic topology whose closed sets are the `A`-type-definable subsets, the parameter type-equivalence setoid identifying tuples indistinguishable by `A`-definable sets, its bridge to `FirstOrder.Language.Theory.typeOf` over `∅`, and concrete separation and nontriviality witnesses on `Fin 3` over `FirstOrder.Language.empty`.

**Main definitions**

- `PaperLib.FirstOrder.Language.IsTypeDefinable`: predicate asserting that `S : Set (α → M)` is an intersection of `A`-definable subsets.
- `PaperLib.FirstOrder.Language.typeDefinableTopology`: topology on `α → M` whose closed sets are the `A`-type-definable subsets.
- `PaperLib.FirstOrder.Language.typeEquivSetoid`: equivalence relation on `α → M` identifying tuples that belong to the same `A`-definable sets.

**Main results**

- `PaperLib.FirstOrder.Language.isTypeDefinable_iff_sInter_definable` and `PaperLib.FirstOrder.Language.isTypeDefinable_iff_exists_formula_set`: closure and formula-set characterizations of `A`-type-definable subsets.
- `PaperLib.FirstOrder.Language.isClosed_typeDefinableTopology_iff`, `PaperLib.FirstOrder.Language.isOpen_typeDefinableTopology_iff`, and `PaperLib.Set.Definable.isClopen_typeDefinableTopology`: closed, open, and clopen sets in the type-definable logic topology.
- `PaperLib.FirstOrder.Language.typeEquivSetoid_iff_forall_formula`, `PaperLib.FirstOrder.Language.Theory.typeOf_eq_iff_typeEquivSetoid_empty`, and `PaperLib.FirstOrder.Language.Theory.ker_typeOf_eq_typeEquivSetoid_empty`: syntactic characterization of parameter type equivalence and its identification with the kernel of `T.typeOf` over `∅`.
- `PaperLib.FirstOrder.Language.isTypeDefinable_empty_diagonal_finThree` and `PaperLib.FirstOrder.Language.not_isTypeDefinable_empty_singleton_zero_finThree`: concrete positive and automorphism-based negative separation witnesses over `FirstOrder.Language.empty` on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Lattice closure and formula-set characterizations of type-definable sets and type equivalence kernels. (9 declarations; Tent & Ziegler 2012; Hodges 1997; Newelski 2009; Newelski 2011)

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Newelski 2011](https://doi.org/10.1007/s11856-011-0081-x), *Bounded orbits and measures on a group*; [Newelski 2009](https://doi.org/10.2178/jsl/1231082302), *Topological dynamics of definable group actions*


