# Ultraproduct

Area `PaperLib.ModelTheory.Ultraproduct` of DeepMind's PaperLib: 7 modules, 194 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CategoricityFragmentInterop/TotalCategoricityBridge` | 26 | Categoricity, Łoś–Vaught Completeness, Effective QE, Infinitary Fragments, and `ACF` |
| `CountablyIncompleteSaturation/AlephOneSaturation` | 28 | Regular Ultrafilters, Keisler $\aleph_1$-Saturation, Cardinality Dichotomy, and Uniqueness |
| `LosCompactness/UltraproductLosKeisler` | 75 | Ultraproducts, Łoś's Theorem, Compactness, and Łoś–Tarski Preservation |
| `RegularUltrafilterKeisler/KeislerOrderExtrema` | 29 | Keisler's Saturation Order, Uniformly Bounded Definable Types, and Maximal Theories |
| `RegularUltrafilterKeisler/PrefixTreeLaminar` | 21 | Ultrafilter Saturation, Strict Order Property, and Prefix-Tree Laminar Embeddings |
| `RegularUltrafilterKeisler/RegularUltrafilterSaturation` | 13 | Regular Ultrafilters and Chang--Keisler Saturation |
| `RegularUltrafilterKeisler/StrictOrderGoodness` | 2 | Shelah's Theorem VI.2.6: Strict Order Property and $\kappa^+$-Goodness |

### Categoricity, Łoś–Vaught Completeness, Effective QE, Infinitary Fragments, and `ACF`

`PaperLib.ModelTheory.Ultraproduct.CategoricityFragmentInterop.TotalCategoricityBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Ultraproduct/CategoricityFragmentInterop/TotalCategoricityBridge.lean) · 26 public theorems · 1 definitions · 703 lines

This module provides modular interoperability bridges between categoricity in power (`Cardinal.Categorical`), total categoricity (`PaperLib.FirstOrder.Language.Theory.IsTotallyCategorical`), Łoś–Vaught completeness criteria, first-order language equivalences (`FirstOrder.Language.LEquiv`), effective quantifier elimination (`FirstOrder.Language.Theory.EffectiveQE`), the first-order embedding `BoundedFormula.toOmega` and negation-closed fragments (`Fragment.negationClosure`) in $\mathcal{L}_{\omega_1\omega}$, and countable models of `FirstOrder.Language.Theory.ACF p`, all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- **Language-equivalence transport**: `isTotallyCategorical_categorical_onTheory_of_small`, `lEquiv_onTheory_model_reduct_iff`, `lEquiv_elementarilyEquivalent_reduct_iff`, `lEquiv_completeTheory_reduct`, `lEquiv_onTheory_isSatisfiable_iff`, `lEquiv_onTheory_isComplete_iff`, `lEquiv_onTheory_models_sentence_iff`, `lEquiv_isTotallyCategorical_elementarilyEquivalent_onTheory`, `lEquiv_isTotallyCategorical_isComplete_onTheory`, `lEquiv_realize_toOmega_onSentence_reduct_iff`.
- **Łoś–Vaught completeness and deductive closure**: `isTotallyCategorical_deductiveClosure_eq_completeTheory`, `isTotallyCategorical_realize_sentence_iff_models`, `categorical_deductiveClosure_eq_completeTheory`, `completeTheory_deductiveClosure_eq`, `isComplete_iff_isSatisfiable_forall_models_or_not`, `isComplete_iff_isSatisfiable_elementarilyEquivalent_lift`, `isComplete_iff_isSatisfiable_completeTheory_eq`, `isComplete_iff_exists_universal_model`.
- **Infinitary fragment and effective QE bridges**: `toOmega_mem_negationClosure_singleton`, `theory_model_realize_image_toOmega`, `isTotallyCategorical_realize_toOmega_iff_of_infinite_models`, `effectiveQE_realize_toOmega_iff_decideSentence`, `decidableRealizeToOmegaOfEffectiveQE`.
- **Algebraically closed fields**: `cardinalMk_algebraicClosure_le_aleph0`, `not_aleph0_categorical_ACF_of_primeField`, `not_aleph0_categorical_ACF`, `elementarilyEquivalent_algebraicClosure_rat_fractionRing`.

**Literature-linked results**

- *theorem, close match* — Los-Vaught completeness and deductive closure from categoricity without finite models, invariance of completeness and categoricity across language equivalences, failure of aleph0-categoricity of ACF_p, and completeness transfer to the first-order infinitary fragment. (7 declarations; Łoś 1954; Vaught 1954; Morley 1965; Marker 2002)

**Sources**: [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Łoś 1954](https://doi.org/10.4064/cm-3-1-58-62), *On the categoricity in power of elementary deductive systems and some related problems*; [Vaught 1954](https://doi.org/10.1016/s1385-7258(54)50058-2), *Applications of the Löwenheim–Skolem–Tarski Theorem to Problems of Completeness and Decidability*; [Morley 1965](https://doi.org/10.1090/s0002-9947-1965-0175782-0), *Categoricity in power*


### Regular Ultrafilters, Keisler $\aleph_1$-Saturation, Cardinality Dichotomy, and Uniqueness

`PaperLib.ModelTheory.Ultraproduct.CountablyIncompleteSaturation.AlephOneSaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Ultraproduct/CountablyIncompleteSaturation/AlephOneSaturation.lean) · 28 public theorems · 5 definitions · 1,076 lines

This module extends `PaperLib.ModelTheory.Saturation.CountablyIncomplete` and `PaperLib.ModelTheory.Saturation.KappaOneStep` under standard Lean axioms, building directly on the canonical upstream carriers `Filter.IsCountablyIncomplete`, `FirstOrder.Language.IsFinitelySatisfiableOver`, and `FirstOrder.Language.IsLambdaSaturated`:

- **Countable incompleteness functoriality and $\kappa$-regular ultrafilters** (`namespace PaperLib.Ultrafilter`): nonprincipal ultrafilters on $\mathbb{N}$ are countably incomplete (`PaperLib.Ultrafilter.isCountablyIncomplete_of_nonprincipal_nat`), pullback/pushforward/equivalence functoriality (`PaperLib.Ultrafilter.isCountablyIncomplete_of_map`, `PaperLib.Ultrafilter.isCountablyIncomplete_map_of_injective`, `PaperLib.Ultrafilter.isCountablyIncomplete_map_equiv_iff`), and $\kappa$-regular ultrafilters (`PaperLib.Ultrafilter.IsRegular`), including monotonicity, functoriality, and the equivalence `PaperLib.Ultrafilter.isRegular_aleph0_iff_isCountablyIncomplete` between $\aleph_0$-regularity and countable incompleteness.
- **Keisler's $\aleph_1$-saturation for arbitrary languages and finite tuples** (`namespace PaperLib.FirstOrder.Language.Ultraproduct`): over any countably incomplete ultrafilter `U` and any language `L` (without assuming `Countable L.Symbols`), every countable finitely satisfiable partial $1$-type (`exists_realize_of_countable_isFinitelySatisfiableOver`) and partial $n$-type (`exists_realize_fin_tuple_of_countable_isFinitelySatisfiableOver`) over parameters in `(U : Filter I).Product M` is realized in `(U : Filter I).Product M`, proved via `Ultrafilter.IsCountablyIncomplete.exists_forall_eventually_mem` and Łoś's theorem.
- **Cardinality dichotomy for countably incomplete ultraproducts** (`PaperLib.FirstOrder.Language.Ultraproduct.finite_or_continuum_le_card`): every countably incomplete ultraproduct of nonempty types is either finite or has cardinality at least the continuum $\mathfrak{c} = 2^{\aleph_0}$, with infinite ultraproduct and ultrapower corollaries.
- **Cantor back-and-forth uniqueness and $\kappa$-saturated uniqueness** (`namespace PaperLib.FirstOrder.Language`): explicit Cantor back-and-forth isomorphism for countable elementarily equivalent $\aleph_0$-saturated structures (`PaperLib.FirstOrder.Language.elementaryEquiv_countablySaturated_backForth`), uniqueness of elementarily equivalent $\kappa$-saturated structures of cardinality $\kappa$ (`PaperLib.FirstOrder.Language.elementaryEquiv_kappaSaturated_nonempty_equiv`), and concrete positive and negative sharpness witnesses on `Filter.hyperfilter ℕ`, `pure 0`, and `Language.empty`.

**Public declarations** (extracted from source; the module docstring lists none)

`isCountablyIncomplete_of_nonprincipal_nat`, `isCountablyIncomplete_of_map`, `isCountablyIncomplete_map_of_injective`, `isCountablyIncomplete_map_equiv_iff`, `IsRegular`, `isRegular_iff`, `isRegular_def`, `isRegular_zero`, `IsRegular.mono`, `isRegular_aleph0_iff_isCountablyIncomplete`, `IsRegular.isCountablyIncomplete`, `exists_isRegular_nat_aleph0`, `not_isRegular_pure`, `IsRegular.of_map`, `IsRegular.map_of_injective`, `isRegular_map_equiv_iff`, `exists_realize_of_countable_isFinitelySatisfiableOver`, `exists_realize_fin_tuple_of_countable_isFinitelySatisfiableOver`, `ultrapower_exists_realize_of_countable_isFinitelySatisfiableOver`, `eventually_fin_embedding_of_infinite`, `finite_or_continuum_le_card`, `continuum_le_card_of_infinite`, `ultrapower_continuum_le_card_of_infinite`, `ultrapower_uncountable_of_infinite`, `elementaryEquiv_countablySaturated_backForth`, `elementaryEquiv_kappaSaturated_nonempty_equiv`, `isLambdaSaturated_empty_aleph0`, `exists_regular_nat_ultrapower_saturated_continuum`, `nat_elementarilyEquivalent_int_empty`

**Literature-linked results**

- *theorem, exact match* — Definition of a kappa-regular ultrafilter via a regularizing family of cardinality kappa with finite point-fibers. (1 declaration; Frayne, Morel & Scott 1962; Keisler 1964; Chang & Keisler 1966; Comfort & Negrepontis 1974)
- *theorem, exact match* — Equivalence of aleph_0-regularity and countable incompleteness, Keisler's theorem that ultraproducts of countable-language structures modulo countably incomplete ultrafilters are aleph_1-saturated, finite-or-continuum cardinality dichotomy, and back-and-forth uniqueness. (9 declarations; Keisler 1964; Frayne, Morel & Scott 1962; Chang & Keisler 1966; Comfort & Negrepontis 1974)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts : An Introduction*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Frayne, Morel & Scott 1962](https://doi.org/10.4064/fm-51-3-195-228), *Reduced direct products*; [Keisler 1964](https://doi.org/10.1016/s1385-7258(64)50021-9), *Ultraproducts and Saturated Models*


### Ultraproducts, Łoś's Theorem, Compactness, and Łoś–Tarski Preservation

`PaperLib.ModelTheory.Ultraproduct.LosCompactness.UltraproductLosKeisler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Ultraproduct/LosCompactness/UltraproductLosKeisler.lean) · 75 public theorems · 24 definitions · 1,345 lines

This module develops a reusable API for first-order ultraproducts on Mathlib's canonical carrier `(u : Filter I).Product M`, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ultraproduct carrier and functoriality**: `UltraproductCarrier`, quotient projection `mk`, equality criterion `mk_eq_mk_iff`, term realization `term_realize_mk`, expansion compatibility `isExpansionOn_ultraproduct`, functorial maps (`mapHom`, `mapEmbedding`, `mapEquiv`), principal ultrafilter isomorphism `pureUltraproductEquiv`, and finite-index / finite-structure rigidity (`finiteIndexUltraproductEquiv`, `finiteStructureUltrapowerEquiv`).
2. **Łoś's theorem**: direct structural induction on `FirstOrder.Language.BoundedFormula` (`losTheorem_boundedFormula_iff`, `losTheorem_formula_iff`, `losTheorem_satisfies_iff`), agreement with `Ultraproduct.sentence_realize`, and transfer lemmas for Boolean connectives, existential formulas, theories, and universal/existential fragments.
3. **Diagonal elementary embedding and proper extensions**: `ultrapowerDiag`, `ultrapowerDiag_isElementaryEmbedding`, Tarski's elementary equivalence `ultrapower_elementarilyEquivalent`, and non-surjectivity witnesses including the nonstandard element `[(id : ℕ → ℕ)]` dominating all standard naturals in `(ℕ, ≤)`.
4. **Compactness via ultraproducts**: direct finite-subtheory filter `finSubtheoryFilter`, ultrafilter extension, `compactness_via_ultraproducts`, indexed-union and entailment compactness, plus a nonstandard non-well-founded linear order modeling `Th(ℕ, ≤)`.
5. **Łoś–Tarski universal class characterization**: `losTarski_universalClass_iff` characterizing universal classes as classes closed under embeddings (equivalently substructures and isomorphisms) and ultraproducts, bridging to `PaperLib.ModelTheory.Semantics.Diagram.LosTarski`, with positive witnesses (`Theory.simpleGraph`, `Language.order.linearOrderTheory`) and negative witnesses (`Language.order.dlo` and the existential loop-graph theory).

**Public declarations** (extracted from source; the module docstring lists none)

`UltraproductCarrier`, `ultraproductCarrier_def`, `mk`, `mk_def`, `mk_apply`, `mk_surjective`, `exists_rep`, `mk_eq_mk_iff`, `ultraproductCarrier_nonempty`, `ultraproductCarrier_nonempty_iff`, `nonempty_index_of_ultrafilter`, `funMap_mk`, `relMap_mk_iff`, `term_realize_mk`, `isExpansionOn_ultraproduct`, `mapHom`, `mapHom_mk`, `mapHom_id_and_comp`, `mapEmbedding`, `mapEmbedding_mk`, `mapEquiv`, `mapEquiv_mk`, `pureUltraproductEquiv`, `pureUltraproductEquiv_apply`, `pureUltraproductEquiv_symm_mk`, `pureUltrapowerEquiv`, `pureUltrapowerEquiv_apply`, `finiteIndexUltraproductEquiv`, `finiteStructureUltrapowerEquiv`, `finiteStructureUltrapowerEquiv_apply`, `losTheorem_boundedFormula_iff`, `losTheorem_boundedFormula_eq_mathlib`, `losTheorem_formula_iff`, `losTheorem_satisfies_iff`, `losTheorem_satisfies_eq_mathlib`, `losTheorem_not_iff`, `losTheorem_inf_iff`, `losTheorem_sup_iff`, `losTheorem_ex_boundedFormula_iff`, `losTheorem_theory_model_of_eventually` …

**Literature-linked results**

- *theorem, exact match* — Definitions of ultraproduct quotient structures, functorial ultraproduct maps, principal and finite-carrier ultrapower isomorphisms, diagonal elementary embeddings, finite-subtheory cone filters, and universal model classes. (18 declarations; Łoś 1955; Frayne, Morel & Scott 1962; Bell & Slomson 1969; Chang & Keisler 1966)
- *theorem, exact match* — Los's Fundamental Theorem of ultraproducts, elementarity of the diagonal ultrapower embedding, nonstandard elementary extensions of N, and the Frayne-Morel-Scott ultraproduct proof of First-Order Compactness. (12 declarations; Łoś 1955; Frayne, Morel & Scott 1962; Bell & Slomson 1969; Chang & Keisler 1966)
- *theorem, exact match* — Los-Tarski universal preservation theorem: a class of L-structures (or first-order theory) is universally axiomatizable iff it is closed under substructures, isomorphisms, and ultraproducts. (7 declarations; Łoś 1955; Tarski 1954; Chang & Keisler 1966; Hodges 1993)

**Sources**: [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts : An Introduction*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Łoś 1955](https://doi.org/10.1016/s0049-237x(09)70306-4), *Quelques remarques, théorèmes et problèmes sur les classes définissables d'algèbres*; [Frayne, Morel & Scott 1962](https://doi.org/10.4064/fm-51-3-195-228), *Reduced direct products*; [Tarski 1954](https://doi.org/10.1016/s1385-7258(54)50074-0), *Contributions to the Theory of Models. I*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*


### Keisler's Saturation Order, Uniformly Bounded Definable Types, and Maximal Theories

`PaperLib.ModelTheory.Ultraproduct.RegularUltrafilterKeisler.KeislerOrderExtrema` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Ultraproduct/RegularUltrafilterKeisler/KeislerOrderExtrema.lean) · 29 public theorems · 11 definitions · 1,231 lines

This module develops Keisler's saturation preorder $\trianglelefteq$ on first-order theories across $\kappa$-regular ultrafilters (`PaperLib.Ultrafilter.IsRegular`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), building on `RegularUltrafilterSaturation`, `PrefixTreeLaminar`, and Shelah's Theorem VI.2.6 in `StrictOrderGoodness`:

1. **Keisler's Saturation Preorder (`KeislerLe`)**:
- `KeislerLe T₁ T₂`: across all infinite cardinals `κ` and `κ`-regular ultrafilters `U` on index types of cardinality `κ`, saturation of `T₂` by `U` (`IsUltrafilterSaturating T₂ U κ`) implies saturation of `T₁` by `U`, with reflexivity (`keislerLe_refl`) and transitivity (`keislerLe_trans`).
2. **Uniformly Bounded Definable `φ`-Types (Uniform Bounded Exclusion) and Minimal Theories**:
- `HasUniformlyBoundedDefinableTypes T`: uniform strong minimality / bounded finite-or-cofinite exclusion for every formula `φ(x, y)` across models of `T` (a sufficient condition for NFCP and regular-ultrafilter saturation without goodness).
- `isUltrafilterSaturating_of_boundedExclusion`: every countable-language theory with `HasUniformlyBoundedDefinableTypes` is saturated at `κ⁺` by every `κ`-regular ultrafilter (without goodness).
- `keislerOrder_emptyInfinite_isMinimal`: `Language.empty.infiniteTheory` is minimal in Keisler's order (`KeislerLe Language.empty.infiniteTheory T` for all `T`).
3. **Keisler's Goodness Characterization and Maximality of `finSetTheory`, SOP Theories, and `DLO`**:
- `finSetLanguage`, `FinSetCarrier`, `finSetTheory`: complete countable-language theory of an infinite atom domain with finite subsets and finite families of finite subsets under membership, with `isUltrafilterSaturating_finiteSetTheory_iff_isKappaGood` and `keislerOrder_finiteSetTheory_isMaximal`.
- `keislerOrder_isMaximal_of_hasStrictOrderProperty`: by Shelah's Theorem VI.2.6, every countable-language theory with the strict order property (`HasStrictOrderProperty T`) belongs to the maximum Keisler class (`∀ T', KeislerLe T' T`).
- `hasStrictOrderProperty_dlo`, `hasStrictOrderProperty_strictDLO`, `hasStrictOrderProperty_finSetTheory`, `not_hasStrictOrderProperty_emptyInfinite`, `isUltrafilterSaturating_dlo_iff_isKappaGood`, `not_keislerLe_dlo_emptyInfinite`, `exists_regularGood_saturating_dlo`, and `keislerOrder_dloIsMaximal_underRegularGood`: `Language.order.dlo` saturates at `κ⁺` iff `U` is `κ⁺`-good, lies strictly above `Language.empty.infiniteTheory` (via a non-good `2^ℵ₀`-regular Fubini-product ultrafilter), and belongs to the maximum Keisler class among all countable-language theories!

**Public declarations** (extracted from source; the module docstring lists none)

`KeislerLe`, `keislerLe_iff`, `keislerLe_def`, `keislerLe_refl`, `keislerLe_trans`, `HasUniformlyBoundedDefinableTypes`, `hasUniformlyBoundedDefinableTypes_iff`, `hasUniformlyBoundedDefinableTypes_def`, `isUltrafilterSaturating_of_boundedExclusion`, `hasUniformlyBoundedDefinableTypes_of_empty`, `keislerOrder_emptyInfinite_isMinimal`, `not_hasUniformlyBoundedDefinableTypes_dlo`, `exists_nontrivial_hasUniformlyBoundedDefinableTypes`, `FinSetRel`, `finSetLanguage`, `finSetLanguage_def`, `FinSetCarrier`, `finSetMemPred`, `finSetStructure_relMap_mem`, `finSetMemPred_atom_set`, `finSetMemPred_set_family`, `finSetTheory`, `finSetTheory_def`, `finSetCarrier_model_finSetTheory`, `isComplete_finSetTheory`, `isUltrafilterSaturating_finiteSetTheory_iff_isKappaGood`, `keislerOrder_finiteSetTheory_isMaximal`, `hasStrictOrderProperty_dlo`, `hasStrictOrderProperty_strictDLO`, `hasStrictOrderProperty_finSetTheory`, `not_hasStrictOrderProperty_emptyInfinite`, `keislerOrder_isMaximal_of_hasStrictOrderProperty`, `isUltrafilterSaturating_dlo_iff_isKappaGood`, `not_keislerLe_dlo_emptyInfinite`, `exists_regularGood_saturating_dlo`, `keislerOrder_dloIsMaximal_underRegularGood`

**Literature-linked results**

- *theorem, exact match* — Definitions of Keisler's preorder T_1 &lt;=_K T_2 across regular ultrafilters, uniform boundedness of definable Exclusion types, and the three-sorted theory of finite sets and families. (7 declarations; Keisler 1967; Shelah 1978; Chang & Keisler 1966)
- *theorem, exact match* — Extrema of Keisler's order: minimality of infinite pure equality, Keisler-Shelah maximality of every countable theory with the strict order property (including DLO and finite set theory), and strict separation between the minimal and maximal classes via Kunen's ZFC existence of kappa^+-good regular ultrafilters vs non-good regular ultrafilters. (12 declarations; Keisler 1967; Shelah 1978; Kunen 1972; Keisler 1964)

**Sources**: [Shelah 1978](https://doi.org/10.1016/s0049-237x(08)x7005-3), *Classification Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Keisler 1967](https://doi.org/10.2307/2271240), *Ultraproducts which are not saturated*; [Kunen 1972](https://doi.org/10.1090/s0002-9947-1972-0314619-7), *Ultrafilters and Independent Sets*; [Keisler 1964](https://doi.org/10.2307/1970549), *Good Ideals in Fields of Sets*


### Ultrafilter Saturation, Strict Order Property, and Prefix-Tree Laminar Embeddings

`PaperLib.ModelTheory.Ultraproduct.RegularUltrafilterKeisler.PrefixTreeLaminar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Ultraproduct/RegularUltrafilterKeisler/PrefixTreeLaminar.lean) · 21 public theorems · 7 definitions · 814 lines

Provides the shared foundations for Shelah's Theorem VI.2.6 and Keisler's saturation preorder:

1. `IsUltrafilterSaturating`: $\kappa^+$-saturation of ultrapowers of all nonempty models of a first-order theory `T`, with antitonicity `IsUltrafilterSaturating.of_le` and saturation under $\kappa^+$-good regular ultrafilters (`IsUltrafilterSaturating.of_isKappaGood`).
2. `HasStrictOrderProperty` and `DefinesStrictPartialOrderIn`: theory-level strict order property bridged to `FirstOrder.Language.Formula.HasStrictOrderProperty`, `Formula.HasOrderPropertyIn`, `Formula.HasSOPIn`, and `Theory.IsStable`.
3. `exists_realize_fin_of_directed` and `exists_realize_fin_of_isFinitelySatisfiableOver`: realization of finitely satisfiable finite-tuple types in $\lambda$-saturated structures.
4. `prefMaskNat`, `prefixExtLe`, and `exists_prefixTree_laminar_intervals`: finite prefix-tree depth-first laminar interval embedding.

**Public declarations** (extracted from source; the module docstring lists none)

`IsUltrafilterSaturating`, `isUltrafilterSaturating_iff`, `isUltrafilterSaturating_def`, `IsUltrafilterSaturating.of_le`, `IsUltrafilterSaturating.of_isKappaGood`, `HasStrictOrderProperty`, `hasStrictOrderProperty_iff`, `hasStrictOrderProperty_def`, `HasStrictOrderProperty.not_isStable`, `DefinesStrictPartialOrderIn`, `definesStrictPartialOrderIn_iff`, `definesStrictPartialOrderIn_def`, `DefinesStrictPartialOrderIn.hasStrictOrderProperty`, `DefinesStrictPartialOrderIn.hasOrderPropertyIn`, `DefinesStrictPartialOrderIn.hasSOPIn`, `exists_realize_fin_of_directed`, `exists_realize_fin_of_isFinitelySatisfiableOver`, `prefMaskNat`, `prefMaskNat_def`, `prefixExtLe`, `prefixExtLe_iff`, `prefixExtLe_def`, `prefMaskNat_zero`, `prefMaskNat_mono`, `prefMaskNat_filter_orderEmb`, `exists_prefixTree_laminar_intervals`

**Literature-linked results**

- *theorem, close match* — Definitions of ultrafilter kappa^+-saturation of a theory, the strict order property, definable strict partial orders, and prefix-tree extension orderings. (5 declarations; Keisler 1967; Shelah 1978; Chang & Keisler 1966)
- *theorem, close match* — Keisler's theorem that kappa^+-good countably incomplete ultrafilters kappa^+-saturate every countable theory, instability of SOP theories, and construction of laminar nested interval families indexed by finite prefix trees in models of SOP theories. (6 declarations; Keisler 1967; Keisler 1964; Shelah 1978; Chang & Keisler 1966)

**Sources**: [Shelah 1978](https://doi.org/10.1016/s0049-237x(08)x7005-3), *Classification Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Keisler 1967](https://doi.org/10.2307/2271240), *Ultraproducts which are not saturated*; [Keisler 1964](https://doi.org/10.2307/1970549), *Good Ideals in Fields of Sets*


### Regular Ultrafilters and Chang--Keisler Saturation

`PaperLib.ModelTheory.Ultraproduct.RegularUltrafilterKeisler.RegularUltrafilterSaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Ultraproduct/RegularUltrafilterKeisler/RegularUltrafilterSaturation.lean) · 13 public theorems · 0 definitions · 249 lines

This module builds on the canonical `PaperLib.Ultrafilter.IsRegular` predicate from `PaperLib.ModelTheory.Ultraproduct.CountablyIncompleteSaturation.AlephOneSaturation`, proving the Chang--Keisler existence of $\kappa$-regular ultrafilters on every infinite cardinal, the Chang--Keisler ultrapower cardinality lower bound $2^\kappa \le |M^{\mathcal{U}}|$, and Chang--Keisler $\aleph_1$-saturation for countably incomplete and regular ultraproducts and ultrapowers over countable languages together with sharpness on principal ultrafilters.

**Main declarations**

- `PaperLib.ModelTheory.GrothendieckKeislerVaught.exists_isRegularUltrafilter_finset`, `PaperLib.ModelTheory.GrothendieckKeislerVaught.isRegularUltrafilter_existsOn_everyInfiniteCard`, `PaperLib.ModelTheory.GrothendieckKeislerVaught.exists_isRegularUltrafilter_of_card_eq`, `PaperLib.ModelTheory.GrothendieckKeislerVaught.isRegular_isSeqCountablyIncomplete`: existence of $\kappa$-regular ultrafilters (`PaperLib.Ultrafilter.IsRegular`) on every infinite cardinal and on every index type of cardinality $\kappa$, plus the sequential countable-incompleteness bridge.
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.two_pow_lift_le_card_ultrapower_of_isRegular`, `PaperLib.ModelTheory.GrothendieckKeislerVaught.two_pow_le_card_ultrapower_of_isRegular`: the Chang--Keisler ultrapower cardinality lower bound $2^\kappa \le |M^{\mathcal{U}}|$.
- `PaperLib.ModelTheory.GrothendieckKeislerVaught.countablyIncomplete_alephOneSaturated_ultraprod`, `PaperLib.ModelTheory.GrothendieckKeislerVaught.countablyIncomplete_alephOneSaturated_ultrapower`, `PaperLib.ModelTheory.GrothendieckKeislerVaught.isRegular_alephOneSaturated_ultraprod`, `PaperLib.ModelTheory.GrothendieckKeislerVaught.exists_nontrivial_alephOneSaturated_ultrapower`, `PaperLib.ModelTheory.GrothendieckKeislerVaught.not_alephOneSaturated_ultrapower_pure`, `PaperLib.ModelTheory.GrothendieckKeislerVaught.not_alephOneSaturated_ultraprod_pure`, and `PaperLib.ModelTheory.GrothendieckKeislerVaught.isCountablyIncomplete_iff_isSeqCountablyIncomplete`: Chang--Keisler $\aleph_1$-saturation for countably incomplete and $\kappa$-regular ultraproducts over countable languages, plus non-saturation sharpness on principal ultrafilters `pure 0`.

**Literature-linked results**

- *theorem, exact match* — Existence of kappa-regular ultrafilters on Finset(kappa) and on every set of infinite cardinality kappa, exponential ultrapower cardinality bound 2^kappa &lt;= |M^I / U|, and Keisler's aleph_1-saturation of ultraproducts modulo countably incomplete/regular ultrafilters. (10 declarations; Frayne, Morel & Scott 1962; Keisler 1964; Chang & Keisler 1966; Comfort & Negrepontis 1974)

**Sources**: [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Bell & Slomson 1969](https://openalex.org/W1809048060), *Models and Ultraproducts : An Introduction*; [Frayne, Morel & Scott 1962](https://doi.org/10.4064/fm-51-3-195-228), *Reduced direct products*; [Keisler 1964](https://doi.org/10.1016/s1385-7258(64)50021-9), *Ultraproducts and Saturated Models*


### Shelah's Theorem VI.2.6: Strict Order Property and $\kappa^+$-Goodness

`PaperLib.ModelTheory.Ultraproduct.RegularUltrafilterKeisler.StrictOrderGoodness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Ultraproduct/RegularUltrafilterKeisler/StrictOrderGoodness.lean) · 2 public theorems · 39 definitions · 1,395 lines

This module formalizes Shelah's characterization of $\kappa^+$-good ultrafilters via saturation of theories with the strict order property (Shelah, *Classification Theory*, Theorem VI.2.6): for every theory $T$ with the strict order property over a countable language and every $\kappa$-regular ultrafilter $\mathcal{U}$ ($\kappa \ge \aleph_0$), $\mathcal{U}$ saturates $T$ at $\kappa^+$ if and only if $\mathcal{U}$ is $\kappa^+$-good.

**Main declarations**

- `isKappaGood_succ_of_isLambdaSaturated_ultrapower_of_hasStrictOrderProperty`: single-model form of Shelah's Theorem VI.2.6 (arbitrary language $L$).
- `isUltrafilterSaturating_iff_isKappaGood_of_hasStrictOrderProperty`: theory-level equivalence between $\kappa^+$-saturation and $\kappa^+$-goodness for theories with the strict order property over countable languages.

**Literature-linked results**

- *theorem, exact match* — Shelah's SOP-to-goodness theorem (Classification Theory, Theorem VI.2.6): for any countable complete theory T with the strict order property and countably incomplete ultrafilter U, U kappa^+-saturates T if and only if U is kappa^+-good. (2 declarations; Shelah 1978; Keisler 1967; Keisler 1964; Chang & Keisler 1966)

**Sources**: [Shelah 1978](https://doi.org/10.1016/s0049-237x(08)x7005-3), *Classification Theory*; [Chang & Keisler 1966](https://openalex.org/W2799061192), *Model Theory*; [Comfort & Negrepontis 1974](https://doi.org/10.1007/978-3-642-65780-1), *The Theory of Ultrafilters*; [Keisler 1967](https://doi.org/10.2307/2271240), *Ultraproducts which are not saturated*; [Keisler 1964](https://doi.org/10.2307/1970549), *Good Ideals in Fields of Sets*


