# Fuzzy Order

Area `PaperLib.Order.FuzzyOrder` of DeepMind's PaperLib: 6 modules, 400 public theorems, 146 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 91 | Fuzzy Ordered Sets, Lower Sets, and Weighted Suprema |
| `Boolean` | 13 | Boolean Correspondence for Fuzzy Ordered Sets and Quantitative Domains |
| `Continuous` | 51 | Way-Below Approximation and Pointwise Completeness |
| `Ideals` | 71 | Forward-Cauchy Ideals, Yoneda Completeness, and Yoneda Continuity |
| `Monoidal` | 11 | Monoidal Closure and Gödel Classification of Yoneda-Complete Fuzzy Domains |
| `ResiduatedFuzzyGalois/ResiduatedFuzzyConcept` | 163 | Complete Residuated Lattices, Fuzzy Preorders, Valverde Yoneda, and Fuzzy Concept Lattices |

### Fuzzy Ordered Sets, Lower Sets, and Weighted Suprema

`PaperLib.Order.FuzzyOrder.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FuzzyOrder/Basic.lean) · 91 public theorems · 31 definitions · 1,041 lines

This module develops the foundational theory of $T$-fuzzy ordered sets (categories enriched over the quantale $([0, 1], T, R_T)$ for a triangular norm $T$), fuzzy-order-preserving maps, fuzzy lower sets $\mathcal{P}_T X$, direct and inverse image functors, the fuzzy Yoneda lemma, fuzzy suprema, and weighted suprema, together with canonical concrete carriers (`PUnit`, Cartesian and tensor products, Boolean enrichment, and the truth-value order with its dual).

**Main definitions**

- `PaperLib.Order.FuzzyRel`, `PaperLib.Order.IsFuzzyOrder`, `PaperLib.Order.FuzzyRel.leZero`, `PaperLib.Order.underlyingPartialOrder`, `PaperLib.Order.IsPointedFuzzyOrder`, `PaperLib.Order.IsSymmetricFuzzyOrder`: fuzzy relations, $T$-fuzzy ordered sets, crisp underlying partial order, and pointedness/symmetry predicates.
- `PaperLib.Order.instFuzzyRelPUnit`, `PaperLib.Order.instIsFuzzyOrderPUnit`, `PaperLib.Order.instFuzzyRelProd`, `PaperLib.Order.instIsFuzzyOrderProd`, `PaperLib.Order.FuzzyTensor`, `PaperLib.Order.instFuzzyRelFuzzyTensor`, `PaperLib.Order.instIsFuzzyOrderFuzzyTensor`, `PaperLib.Order.BooleanFuzzy`, `PaperLib.Order.BooleanFuzzy.instIsFuzzyOrder`, `PaperLib.Order.TruthOrder`, `PaperLib.Order.DualTruthOrder`: canonical fuzzy order carriers.
- `PaperLib.Order.FuzzyOrderHom`, `PaperLib.Order.FuzzyOrderHom.id`, `PaperLib.Order.FuzzyOrderHom.comp`, `PaperLib.Order.FuzzyOrderHom.const`, `PaperLib.Order.FuzzyOrderHom.fst`, `PaperLib.Order.FuzzyOrderHom.snd`, `PaperLib.Order.FuzzyOrderHom.prodMk`, `PaperLib.Order.FuzzyOrderHom.prodMap`, `PaperLib.Order.FuzzyOrderHom.tensorMap`, `PaperLib.Order.instFuzzyRelFuzzyOrderHom`, `PaperLib.Order.instIsFuzzyOrderFuzzyOrderHom`: fuzzy-order-preserving maps and their pointwise fuzzy order.
- `PaperLib.Order.FuzzyLowerSet`, `PaperLib.Order.FuzzyLowerSet.instCompleteLattice`, `PaperLib.Order.FuzzyLowerSet.smul`, `PaperLib.Order.FuzzyLowerSet.subdeg`, `PaperLib.Order.FuzzyLowerSet.principal`: fuzzy lower sets, complete lattice structure, scalar action, inclusion degree, and principal fuzzy lower sets.
- `PaperLib.Order.FuzzyOrderHom.directImage`, `PaperLib.Order.FuzzyOrderHom.inverseImage`: direct and inverse images of fuzzy lower sets.
- `PaperLib.Order.IsFuzzySup`, `PaperLib.Order.IsWeightedSup`: fuzzy suprema and weighted suprema.

**Main results**

- `PaperLib.Order.isFuzzyOrder_iff`, `PaperLib.Order.TruthOrder.isFuzzyOrder`, `PaperLib.Order.DualTruthOrder.isFuzzyOrder`: characterizations of fuzzy ordered sets and truth-value order instances.
- `PaperLib.Order.FuzzyLowerSet.isFuzzyOrder`, `PaperLib.Order.FuzzyLowerSet.le_subdeg_iff`, `PaperLib.Order.FuzzyLowerSet.subdeg_principal`, `PaperLib.Order.FuzzyLowerSet.subdeg_principal_principal`, `PaperLib.Order.FuzzyLowerSet.eq_iSup_smul_principal`: inclusion degree adjunction and the fuzzy Yoneda lemma.
- `PaperLib.Order.FuzzyOrderHom.subdeg_directImage`, `PaperLib.Order.FuzzyOrderHom.directImage_principal`, `PaperLib.Order.FuzzyOrderHom.directImage_comp`, `PaperLib.Order.FuzzyOrderHom.directImage_id`: direct/inverse image adjunction and functoriality.
- `PaperLib.Order.isFuzzySup_iff`, `PaperLib.Order.IsFuzzySup.unique`, `PaperLib.Order.IsFuzzySup.le_hom`, `PaperLib.Order.IsFuzzySup.principal`, `PaperLib.Order.IsFuzzySup.subdeg_le_hom`, `PaperLib.Order.IsFuzzySup.const_eq`, `PaperLib.Order.isWeightedSup_iff`: uniqueness, monotonicity, and characterizations of fuzzy and weighted suprema.

**Sources**: [Venugopalan 1992](https://doi.org/10.1016/0165-0114(92)90134-p), *Fuzzy ordered sets*; [Lai & Zhang 2007](https://doi.org/10.1016/j.tcs.2007.09.012), *Complete and directed complete Ω-categories*; [Stubbe 2005](https://doi.org/10.70930/tac/3d34lf7w), *Categorical structures enriched in a quantaloid: categories, distributors and functors*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


### Boolean Correspondence for Fuzzy Ordered Sets and Quantitative Domains

`PaperLib.Order.FuzzyOrder.Boolean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FuzzyOrder/Boolean.lean) · 13 public theorems · 6 definitions · 473 lines

This module establishes the Boolean correspondence between quantitative domain theory over a continuous triangular norm $T$ and classical domain theory via the Boolean enrichment `PaperLib.Order.BooleanFuzzy P`: forward-Cauchy ideals correspond to characteristic lower sets of nonempty directed lower sets, Yoneda completeness corresponds to directed completeness (`Order.IsDirectedComplete`), the way-below degree recovers the classical way-below relation $x \ll y$ (`Order.WayBelow`), continuous quantitative domains correspond to continuous posets (`Order.IsContinuousPreorder`), Yoneda continuity corresponds to Scott continuity (`ScottContinuous`), and continuous function spaces correspond to pointwise posets of Scott-continuous maps.

**Main declarations**

- `PaperLib.Order.FuzzyOrderIso`: bundled fuzzy-order isomorphism preserving fuzzy relation degrees identically.
- `PaperLib.Order.BooleanFuzzy.charLowerSet`, `PaperLib.Order.BooleanFuzzy.map`: $\{0, 1\}$-valued characteristic fuzzy lower sets of lower sets and lifts of monotone maps to `BooleanFuzzy`.
- `PaperLib.Order.isCanonicalIdeal_booleanFuzzy_iff`, `PaperLib.Order.isFuzzyIdeal_booleanFuzzy_iff`: characterization of ideals on `BooleanFuzzy P` as characteristic lower sets of nonempty directed lower sets.
- `PaperLib.Order.isYonedaComplete_booleanFuzzy_iff`: equivalence between Yoneda completeness of `BooleanFuzzy P` and directed completeness (`Order.IsDirectedComplete P`).
- `PaperLib.Order.wayBelowDeg_booleanFuzzy_eq_zero_or_one`, `PaperLib.Order.wayBelowDeg_booleanFuzzy_eq_one_iff`, `PaperLib.Order.isContinuousFuzzyOrder_booleanFuzzy_iff`: $\{0, 1\}$-valuedness of `wayBelowDeg` on `BooleanFuzzy P`, coincidence `wayBelowDeg T (of x) (of y) = 1 ↔ Order.WayBelow x y`, and equivalence between continuous quantitative domains and continuous posets.
- `PaperLib.Order.isYonedaContinuous_booleanFuzzy_iff`, `PaperLib.Order.fuzzyContHomBooleanFuzzyIso`: equivalence between Yoneda continuity and Scott continuity, and fuzzy-order isomorphism between `FuzzyContHom T (BooleanFuzzy D) (BooleanFuzzy E)` and `BooleanFuzzy {f : D → E // ScottContinuous f}`.

**Literature-linked results**

- *theorem, exact match* — Boolean correspondence identifying Yoneda completeness, continuity, and Yoneda continuity on Boolean-enriched posets with classical dcpos, continuous posets, and Scott continuity. (6 declarations; Lai & Zhang 2007)
- *theorem, close match* — Reduction of quantitative domain continuity and way-below degrees to classical domain theory in the crisp/Boolean case. (2 declarations; Zhang & Fan 2005)

**Sources**: [Lai & Zhang 2007](https://doi.org/10.1016/j.tcs.2007.09.012), *Complete and directed complete Ω-categories*; [Zhang & Fan 2005](https://doi.org/10.1016/j.fss.2005.01.007), *Continuity in quantitative domains*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Way-Below Approximation and Pointwise Completeness

`PaperLib.Order.FuzzyOrder.Continuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FuzzyOrder/Continuous.lean) · 51 public theorems · 20 definitions · 1,103 lines

Continuous quantitative domains via the way-below degree (`PaperLib.Order.wayBelowDeg`), external tensor products of forward-Cauchy ideals and Fubini weighted suprema, and pointwise Yoneda completeness of products, tensor products, finite separated fuzzy ordered sets, and continuous function spaces.

**Main definitions**

- `PaperLib.Order.wayBelowDeg`, `PaperLib.Order.wayBelowLowerSet`, `PaperLib.Order.IsContinuousFuzzyOrder`: way-below degree, way-below slices, and continuous quantitative domains.
- `PaperLib.Order.FuzzyLowerSet.tensor`, `PaperLib.Order.FuzzyIdeal.tensor`, `PaperLib.Order.FuzzyOrderHom.curryLeft`, `PaperLib.Order.FuzzyOrderHom.curryRight`, `PaperLib.Order.FuzzyOrderHom.supLeft`, `PaperLib.Order.FuzzyOrderHom.supRight`, `PaperLib.Order.instIsYonedaCompleteFuzzyTensor`: external tensor products of ideals, slicewise weighted suprema, and Yoneda completeness of `FuzzyTensor T A B`.
- `PaperLib.Order.instIsYonedaCompleteProd`, `PaperLib.Order.instIsYonedaCompleteFuzzyContHom`, `PaperLib.Order.FuzzyContHom.evalAtCont`, `PaperLib.Order.FuzzyContHom.precomp`, `PaperLib.Order.FuzzyContHom.postcomp`, `PaperLib.Order.FuzzyContHom.eval`, `PaperLib.Order.FuzzyContHom.tensorMap`, `PaperLib.Order.FuzzyContHom.curry`, `PaperLib.Order.FuzzyContHom.uncurry`: Yoneda completeness of products and continuous function spaces, evaluation, composition, currying, and uncurrying.

**Main results**

- `PaperLib.Order.wayBelowDeg_le_hom`, `PaperLib.Order.hom_mul_wayBelowDeg_le`, `PaperLib.Order.isContinuousFuzzyOrder_iff`: basic calculus of the way-below degree and characterization of continuous quantitative domains.
- `PaperLib.Order.isCanonicalIdeal_tensor`, `PaperLib.Order.isFuzzyIdeal_tensor`, `PaperLib.Order.idealSup_tensor_eq_left`, `PaperLib.Order.idealSup_tensor_eq_right`, `PaperLib.Order.idealSup_fuzzyTensor`: Fubini iterated weighted supremum identities and coordinatewise ideal suprema on `FuzzyTensor`.
- `PaperLib.Order.idealSup_prod`, `PaperLib.Order.fst_idealSup`, `PaperLib.Order.snd_idealSup`, `PaperLib.Order.isYonedaContinuous_fst`, `PaperLib.Order.isYonedaContinuous_snd`, `PaperLib.Order.isYonedaContinuous_prodMk`, `PaperLib.Order.idealSup_fuzzyContHom`, `PaperLib.Order.isYonedaContinuous_evalAt`, `PaperLib.Order.isYonedaContinuous_precomp`, `PaperLib.Order.isYonedaContinuous_postcomp`, `PaperLib.Order.isYonedaContinuous_eval`, `PaperLib.Order.isYonedaContinuous_tensorMap`, `PaperLib.Order.isYonedaComplete_of_finite`, `PaperLib.Order.isContinuousFuzzyOrder_of_finite`, `PaperLib.Order.isYonedaContinuous_of_finite`: pointwise completeness, Yoneda continuity of evaluation/currying, and finiteness criteria.

**Literature-linked results**

- *theorem, exact match* — Yoneda continuity of evaluation and tensor product maps for Yoneda-complete T-fuzzy ordered sets. (2 declarations; Yao 2013)

**Sources**: [Zhang & Fan 2005](https://doi.org/10.1016/j.fss.2005.01.007), *Continuity in quantitative domains*; [Yao 2009](https://doi.org/10.1016/j.fss.2009.06.018), *Quantitative domains via fuzzy sets: Part I: Continuity of fuzzy directed complete posets*; [Yao 2013](https://doi.org/10.1016/j.fss.2013.07.015), *Two cartesian closed subcategories of fuzzy domains*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Forward-Cauchy Ideals, Yoneda Completeness, and Yoneda Continuity

`PaperLib.Order.FuzzyOrder.Ideals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FuzzyOrder/Ideals.lean) · 71 public theorems · 23 definitions · 1,228 lines

This module develops the theory of forward-Cauchy nets, generated fuzzy lower sets, forward-Cauchy ideals, Yoneda limits, Yoneda completeness, and Yoneda-continuous maps for $T$-fuzzy ordered sets over a continuous triangular norm $T$. It establishes the bracket limit formula and the representation theorem identifying forward-Cauchy ideals with canonical ideals preserving scalar multiplication, binary suprema, and the bottom fuzzy lower set.

**Main definitions**

- `PaperLib.Order.IsForwardCauchy`, `PaperLib.Order.generatedLowerSet`: forward-Cauchy nets in fuzzy ordered sets and the fuzzy lower sets they generate.
- `PaperLib.Order.IsCanonicalIdeal`, `PaperLib.Order.IsFuzzyIdeal`: canonical ideal laws and forward-Cauchy ideals.
- `PaperLib.Order.FuzzyIdeal`, `PaperLib.Order.FuzzyIdeal.instFuzzyRel`, `PaperLib.Order.FuzzyIdeal.principal`, `PaperLib.Order.FuzzyOrderHom.directImageIdeal`: the fuzzy ordered set of forward-Cauchy ideals $\mathcal{I} X$.
- `PaperLib.Order.IsYonedaLimit`, `PaperLib.Order.IsYonedaComplete`, `PaperLib.Order.idealSup`: Yoneda limits, Yoneda completeness, and canonical ideal suprema.
- `PaperLib.Order.IsYonedaContinuous`, `PaperLib.Order.FuzzyContHom`, `PaperLib.Order.instFuzzyRelFuzzyContHom`, `PaperLib.Order.instIsFuzzyOrderFuzzyContHom`, `PaperLib.Order.FuzzyContHom.evalAt`: Yoneda-continuous maps and the pointwise fuzzy ordered space $[X, Y]_{\mathcal{I}}$.

**Main results**

- `PaperLib.Order.isForwardCauchy_iff_forall_lt`, `PaperLib.Order.IsForwardCauchy.nonempty`, `PaperLib.Order.isForwardCauchy_const`, `PaperLib.Order.IsForwardCauchy.comp`: basic properties of forward-Cauchy nets.
- `PaperLib.Order.isCanonicalIdeal_iff`, `PaperLib.Order.IsCanonicalIdeal.iSup_eq_one`, `PaperLib.Order.IsCanonicalIdeal.nonempty`, `PaperLib.Order.IsCanonicalIdeal.principal`, `PaperLib.Order.IsCanonicalIdeal.directImage`: properties and closure of canonical ideals.
- `PaperLib.Order.isFuzzyIdeal_iff`, `PaperLib.Order.tendsto_apply_of_isForwardCauchy`, `PaperLib.Order.iSup_iInf_eq_subdeg_of_isForwardCauchy`, `PaperLib.Order.iSup_iInf_hom_eq_subdeg_principal_of_isForwardCauchy`, `PaperLib.Order.isCanonicalIdeal_generatedLowerSet`, `PaperLib.Order.exists_forwardCauchy_of_isCanonicalIdeal`, `PaperLib.Order.isFuzzyIdeal_iff_isCanonicalIdeal`, `PaperLib.Order.isFuzzyIdeal_generatedLowerSet`, `PaperLib.Order.isFuzzyIdeal_principal`, `PaperLib.Order.IsFuzzyIdeal.directImage`, `PaperLib.Order.IsFuzzyIdeal.iSup_eq_one`, `PaperLib.Order.FuzzyIdeal.isFuzzyOrder`: forward-Cauchy bracket limit lemma and representation equivalence between forward-Cauchy ideals and canonical ideals.
- `PaperLib.Order.isYonedaLimit_iff_isFuzzySup`, `PaperLib.Order.IsYonedaLimit.unique`, `PaperLib.Order.isYonedaComplete_iff`, `PaperLib.Order.isYonedaComplete_iff_isFuzzyIdeal`, `PaperLib.Order.isYonedaComplete_iff_isYonedaLimit`, `PaperLib.Order.isFuzzySup_idealSup`, `PaperLib.Order.idealSup_principal`, `PaperLib.Order.idealSup_subdeg_le`, `PaperLib.Order.idealSup_const`: characterizations and calculus of Yoneda limits and Yoneda completeness.
- `PaperLib.Order.isYonedaContinuous_iff_directImage`, `PaperLib.Order.isYonedaContinuous_iff_idealSup`, `PaperLib.Order.isYonedaContinuous_iff_isYonedaLimit`, `PaperLib.Order.isYonedaContinuous_id`, `PaperLib.Order.IsYonedaContinuous.comp`, `PaperLib.Order.isYonedaContinuous_const`: characterizations and closure properties of Yoneda-continuous maps.

**Literature-linked results**

- *theorem, close match* — Yoneda limits and Yoneda completeness for generalized metric / enriched ordered spaces. (4 declarations; Bonsangue, van Breugel & Rutten 1998)
- *theorem, exact match* — Representation of forward-Cauchy ideals as canonical/flat fuzzy ideals and characterization of Yoneda completeness and Yoneda continuity via fuzzy ideal suprema. (7 declarations; Li, Lai & Zhang 2016)

**Sources**: [Wagner 1997](https://doi.org/10.1016/s0304-3975(96)00223-x), *Liminf convergence in Ω-categories*; [Bonsangue, van Breugel & Rutten 1998](https://doi.org/10.1016/s0304-3975(97)00042-x), *Generalized metric spaces: Completion, topology, and powerdomains via the Yoneda embedding*; [Li, Lai & Zhang 2016](https://doi.org/10.1016/j.fss.2016.06.009), *Yoneda completeness and flat completeness of ordered fuzzy sets*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Monoidal Closure and Gödel Classification of Yoneda-Complete Fuzzy Domains

`PaperLib.Order.FuzzyOrder.Monoidal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FuzzyOrder/Monoidal.lean) · 11 public theorems · 35 definitions · 632 lines

The symmetric monoidal closed category `PaperLib.Order.YCCat` of nonempty Yoneda-complete $T$-fuzzy ordered sets (together with its full subcategories `PaperLib.Order.ContCat` and `PaperLib.Order.ContCatBot` of continuous and pointed continuous quantitative domains), finite categorical products in `YCCat`, and the Gödel classification showing that `YCCat` is Cartesian closed if and only if $T$ is the Gödel t-norm.

**Main definitions**

- `PaperLib.Order.YCCat`, `PaperLib.Order.ContCat`, `PaperLib.Order.ContCatBot`: categories of nonempty Yoneda-complete, continuous, and pointed continuous $T$-fuzzy ordered sets.
- `PaperLib.Order.YCCat.tensorObj`, `PaperLib.Order.YCCat.tensorUnit`, `PaperLib.Order.YCCat.ihomObj`, `PaperLib.Order.YCCat.prodObj`, `PaperLib.Order.YCCat.instMonoidalCategory`, `PaperLib.Order.YCCat.instSymmetricCategory`, `PaperLib.Order.YCCat.instMonoidalClosed`, `PaperLib.Order.YCCat.curryEquiv`, `PaperLib.Order.YCCat.instHasFiniteProducts`: symmetric monoidal closed structure, natural currying bijection, and finite products on `YCCat`.
- `PaperLib.Order.IsCartesianClosed`: predicate asserting finite products and left-adjointness of every product functor `Limits.prod.functor.obj X`.

**Main results**

- `PaperLib.Order.isCartesianClosed_of_cartesianMonoidalClosed`, `PaperLib.Order.exists_cartesianMonoidalClosed_of_isCartesianClosed`: equivalence between `IsCartesianClosed` and `CartesianMonoidalCategory` + `MonoidalClosed`.
- `PaperLib.Order.YCCat.isCartesianClosed_iff_eq_godel`: Gödel classification theorem proving `IsCartesianClosed (YCCat hT) ↔ T = TNorm.godel`.

**Literature-linked results**

- *theorem, exact match* — Symmetric monoidal closed structure on Yoneda-complete T-fuzzy ordered sets and Gödel classification of Cartesian closedness. (3 declarations; Yao 2013)

**Sources**: [Yao 2009](https://doi.org/10.1016/j.fss.2009.06.018), *Quantitative domains via fuzzy sets: Part I: Continuity of fuzzy directed complete posets*; [Yao 2013](https://doi.org/10.1016/j.fss.2013.07.015), *Two cartesian closed subcategories of fuzzy domains*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Complete Residuated Lattices, Fuzzy Preorders, Valverde Yoneda, and Fuzzy Concept Lattices

`PaperLib.Order.FuzzyOrder.ResiduatedFuzzyGalois.ResiduatedFuzzyConcept` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FuzzyOrder/ResiduatedFuzzyGalois/ResiduatedFuzzyConcept.lean) · 163 public theorems · 31 definitions · 1,469 lines

This module develops complete commutative residuated lattices, canonical wrapped truth-value scales (`FrameScale`, `GodelUnit`, `LukasiewiczUnit`, `ProductUnit`, `BoolScale`), `L`-valued fuzzy preorders and equivalences with their `α`-cut characterization, Valverde's fuzzy Yoneda representation theorem, and Bělohlávek's fuzzy Galois connections and Fundamental Theorem of Fuzzy Formal Concept Analysis, verified entirely under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.FuzzyOrder.CompleteResiduatedLattice`: complete lattice with commutative monoid multiplication and residuum `⇨` satisfying `a * b ≤ c ↔ a ≤ b ⇨ c`.
- `PaperLib.Order.FuzzyOrder.IsIntegralResiduated`, `IsIdempotentResiduated`: integrality (`∀ a, a ≤ 1`) and idempotency (`∀ a, a * a = a`).
- `FrameScale`, `GodelUnit`, `LukasiewiczUnit`, `ProductUnit`, `BoolScale`: wrapped scales avoiding orphan instances on upstream types.
- `FuzzyPreorder`, `FuzzyEquivalence`, `alphaCut`: `L`-valued preorders, equivalences, and cuts.
- `fuzzySubsethood`, `fuzzyYoneda`: graded subsethood and principal fuzzy downset embedding.
- `fuzzyExtentDeriv`, `fuzzyIntentDeriv`, `FuzzyConcept`, `objectConcept`, `attributeConcept`: fuzzy formal concept operators, complete fuzzy concept lattice, and scaled concepts.

**Main results**

- `CompleteResiduatedLattice.mul_eq_inf_of_isIntegral_isIdempotent`: `a * b = a ⊓ b` in any integral idempotent complete residuated lattice.
- `fuzzyPreorder_alphaCut_characterization`: equivalence with all `α`-cuts being preorders for integral idempotent scales, plus a sharpness counterexample on `LukasiewiczUnit`.
- `valverde_fuzzyYoneda_representation` and `exists_valverde_representation_iff`: Valverde's fuzzy Yoneda identity and full representation theorem.
- `fuzzySubsethood_extentDeriv_eq_intentDeriv` and `belohlavek_fuzzyConceptLattice_complete`: graded fuzzy adjointness and Bělohlávek's Fundamental Theorem of Fuzzy FCA.

**Literature-linked results**

- *theorem, exact match* — L-valued fuzzy preorders/equivalences, α-cut characterization, and Valverde's representation theorem via fuzzy Yoneda embeddings. (7 declarations; Valverde 1985)
- *theorem, exact match* — Bělohlávek's Fundamental Theorem of Fuzzy Formal Concept Analysis for complete fuzzy concept lattices. (5 declarations; Bělohlávek 2004)

**Sources**: [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*; [Valverde 1985](https://doi.org/10.1016/0165-0114(85)90096-x), *On the structure of F-indistinguishability operators*; [Bělohlávek 1999](https://doi.org/10.1002/malq.19990450408), *Fuzzy Galois Connections*; [Bělohlávek 2004](https://doi.org/10.1016/j.apal.2003.01.001), *Concept lattices and order in fuzzy logic*


