# Definability

Area `PaperLib.ModelTheory.Definability` of DeepMind's PaperLib: 7 modules, 159 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChangMakkaiPadoaSvenonius/ChangMakkaiOrbit` | 18 | Chang–Makkai Finite-Multiplicity Definability and Special-Model Homogeneity |
| `ChangMakkaiPadoaSvenonius/SaturatedOrbitDichotomy` | 2 | Saturated Bounded-Orbit Dichotomy and Chang–Makkai Separating Witness |
| `ChangMakkaiPadoaSvenonius/SvenoniusChangMakkai` | 12 | Padoa's Method, Craig–Robinson–Beth, and Svenonius Definability for Theories |
| `DclAclFiberCardInterop/ClosureFiberBounds` | 48 | Definable and Algebraic Closure Fiber-Cardinality Bridge |
| `DenseLinearOrder` | 27 | Ryll–Nardzewski Orbits, Infinitary Equivalence, and Definability in Dense Linear Orders |
| `Svenonius` | 9 | Svenonius's Definability Theorem |
| `UltrapowerInvariance` | 43 | Ultrapower Automorphism Invariance and Parameter-Free Definability |

### Chang–Makkai Finite-Multiplicity Definability and Special-Model Homogeneity

`PaperLib.ModelTheory.Definability.ChangMakkaiPadoaSvenonius.ChangMakkaiOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Definability/ChangMakkaiPadoaSvenonius/ChangMakkaiOrbit.lean) · 18 public theorems · 10 definitions · 1,226 lines

This module develops the Chang–Makkai / Kueker–Reyes finite-multiplicity definability theorem for an expanded predicate `addRelSymb L n` in `addRelLang L n` over an arbitrary single-sorted language `L : Language.{u, v}` inside `PaperLib.ModelTheory.Definability`, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). It complements `PaperLib.ModelTheory.Definability.ChangMakkaiPadoaSvenonius.SvenoniusChangMakkai` (Padoa's method, Beth definability, and Svenonius's theorem) and `PaperLib.ModelTheory.Definability.ChangMakkaiPadoaSvenonius.SaturatedOrbitDichotomy` (the saturated bounded-orbit dichotomy and separating witness).

**Main definitions**

- `PaperLib.ModelTheory.Definability.addRelAutOrbit`: the `Aut_L(M)`-orbit of `addRelPred L M`.
- `PaperLib.ModelTheory.Definability.Theory.ExplicitlyDefinesFiniteMultAddRel`: finite-multiplicity explicit definability of `addRelSymb L n` over a theory `T : (addRelLang L n).Theory`.

**Main results**

- `PaperLib.ModelTheory.Definability.addRelAutOrbit_eq_singleton_iff`, `PaperLib.ModelTheory.Definability.encard_addRelAutOrbit_congr`, `PaperLib.ModelTheory.Definability.finite_addRelAutOrbit_iff_of_equiv`: singleton characterization and isomorphism invariance of `addRelAutOrbit` cardinality and finiteness.
- `PaperLib.ModelTheory.Definability.Theory.ExplicitlyDefinesFiniteMultAddRel.exists_all_universes`: first-order compactness transfer of finite-multiplicity definability across all universes.
- `PaperLib.ModelTheory.Definability.isLambdaSaturated_reduct_of_lHom`, `PaperLib.ModelTheory.Definability.isSpecial_isStronglyElementarilyHomogeneous_aleph0`, `PaperLib.ModelTheory.Definability.isSpecial_exists_realize_fin_type`, `PaperLib.ModelTheory.Definability.exists_svenonius_pair_type_finitelySatisfiable`: reduct saturation, strong elementary `ℵ₀`-homogeneity and finite-tuple type realization in special structures, and finite satisfiability of the Svenonius pair type.
- `PaperLib.ModelTheory.Definability.changMakkai_boundedOrbit_finiteDisjAlgebraic`, `PaperLib.ModelTheory.Definability.changMakkai_finiteMult_iff_uniformBoundedOrbit`, `PaperLib.ModelTheory.Definability.changMakkai_finiteMult_iff_forall_finiteOrbit`: the Chang–Makkai / Kueker–Reyes four-way equivalence and uniform/finite-orbit characterizations.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Saturated Bounded-Orbit Dichotomy and Chang–Makkai Separating Witness

`PaperLib.ModelTheory.Definability.ChangMakkaiPadoaSvenonius.SaturatedOrbitDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Definability/ChangMakkaiPadoaSvenonius/SaturatedOrbitDichotomy.lean) · 2 public theorems · 15 definitions · 650 lines

This module complements `PaperLib.ModelTheory.Definability.ChangMakkaiPadoaSvenonius.ChangMakkaiOrbit` by proving the saturated bounded-orbit dichotomy for `addRelAutOrbit` and constructing a concrete `[Nontrivial]` separating witness between Chang–Makkai finite-multiplicity definability and Svenonius `Aut_L`-invariance inside `PaperLib.ModelTheory.Definability`, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.ModelTheory.Definability.isSaturated_definable_and_finite_orbit_of_card_lt`: in any infinite `(addRelLang L n)`-saturated model `M` whose `L`-reduct is strongly elementarily `#M`-homogeneous, `#(addRelAutOrbit L M) < #M` forces `addRelPred L M` to be `L`-definable with parameters from `M` and `addRelAutOrbit L M` to be finite.
- `PaperLib.ModelTheory.Definability.exists_nontrivial_changMakkai_finiteMult_not_svenonius`: over a language with one binary relation `E` axiomatizing an equivalence relation with two nontrivial classes and unary `P` naming one class, `T` explicitly defines `P` with finite multiplicity `2`, fails Svenonius `Aut_L`-invariance, and admits an infinite model on `ℤ ⊕ ℤ` whose `Aut_L`-orbit has cardinality exactly `2`.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Padoa's Method, Craig–Robinson–Beth, and Svenonius Definability for Theories

`PaperLib.ModelTheory.Definability.ChangMakkaiPadoaSvenonius.SvenoniusChangMakkai` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Definability/ChangMakkaiPadoaSvenonius/SvenoniusChangMakkai.lean) · 12 public theorems · 15 definitions · 802 lines

This module develops the classical first-order definability theorems for an expanded predicate `addRelSymb L n` in `addRelLang L n` over an arbitrary single-sorted language `L : Language.{u, v}` inside `PaperLib.ModelTheory.Definability`, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). It complements `PaperLib.ModelTheory.Definability.ChangMakkaiPadoaSvenonius.ChangMakkaiOrbit` (Chang–Makkai finite-multiplicity definability and special-model homogeneity) and `PaperLib.ModelTheory.Definability.ChangMakkaiPadoaSvenonius.SaturatedOrbitDichotomy` (the saturated bounded-orbit dichotomy and separating witness).

**Main definitions**

- `PaperLib.ModelTheory.Definability.Theory.ImplicitlyDefinesAddRel`: implicit definability of `addRelSymb L n` over a theory `T : (addRelLang L n).Theory`.
- `PaperLib.ModelTheory.Definability.Theory.ExplicitlyDefinesAddRel`: explicit definability of `addRelSymb L n` over a theory `T` by a parameter-free `L`-formula.

**Main results**

- `PaperLib.ModelTheory.Definability.Theory.ExplicitlyDefinesAddRel.exists_formula_all_universes`, `PaperLib.ModelTheory.Definability.Theory.ImplicitlyDefinesAddRel.all_universes`: universe transfer of explicit and implicit definability.
- `PaperLib.ModelTheory.Definability.padoaMethod_nonDefinability_automorphismWitness`: Padoa's method via a non-preserving `L`-automorphism.
- `PaperLib.ModelTheory.Definability.explicitlyDefinesAddRel_of_implicitlyDefinesAddRel`, `PaperLib.ModelTheory.Definability.bethExplicitDefinability_iff_implicit`: first-order Craig–Robinson–Beth theorem over arbitrary `L : Language.{u, v}`.
- `PaperLib.ModelTheory.Definability.svenoniusTheorem_autInvariant_iff_disjExplicit`: Svenonius's definability theorem for first-order theories.
- `PaperLib.ModelTheory.Definability.exists_nontrivial_explicitlyDefinesAddRel`, `PaperLib.ModelTheory.Definability.exists_nontrivial_padoaMethod_not_implicitlyDefinesAddRel`, `PaperLib.ModelTheory.Definability.exists_nontrivial_svenonius_disj_ge_two_not_single`: concrete definability, non-definability, and finite-disjunction separation examples.

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; Hodges 1997, *A Shorter Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Definable and Algebraic Closure Fiber-Cardinality Bridge

`PaperLib.ModelTheory.Definability.DclAclFiberCardInterop.ClosureFiberBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Definability/DclAclFiberCardInterop/ClosureFiberBounds.lean) · 48 public theorems · 4 definitions · 957 lines

This module systematizes the interaction between the pigeonhole fiber-cardinality formula `FirstOrder.Language.fiberCardLeFormula`, exact fiber-cardinality formulas `ModelTheory.BFScatteredClosureInterop.fiberCardExactFormula`, and the model-theoretic closure operators `FirstOrder.Language.dcl` and `FirstOrder.Language.acl` from `PaperLib.ModelTheory.Stability.DefinableClosure`. All results are universe-polymorphic in the signature and carrier universes and are proved under standard Lean axioms.

**Main definitions**

- `ModelTheory.BFScatteredClosureInterop.fiberCardExactFormula`: exact finite fiber-cardinality formula on parameter tuples.
- `ModelTheory.BFScatteredClosureInterop.dclSubstructure`: definable closure `L.dcl M A` equipped as an `L`-substructure of `M`.
- `ModelTheory.BFScatteredClosureInterop.aclSubstructure`: algebraic closure `L.acl M A` equipped as an `L`-substructure of `M`.

**Main results**

- `ModelTheory.BFScatteredClosureInterop.realize_fiberCardExactFormula_iff_encard_eq`: exact finite fiber-cardinality characterization and Boolean/monotonicity/relabeling calculus for `FirstOrder.Language.fiberCardLeFormula`.
- `ModelTheory.BFScatteredClosureInterop.fiberCardLeFormula_acl_mem_iff`, `ModelTheory.BFScatteredClosureInterop.fiberCardLeFormula_dcl_mem_iff`, `ModelTheory.BFScatteredClosureInterop.mem_acl_iff_exists_fin_fiberCardLeFormula`: characterizations of membership in `L.acl M A` and `L.dcl M A` via `fiberCardLeFormula`.
- `ModelTheory.BFScatteredClosureInterop.dcl_le_acl_idempotent_closure_simp`, `ModelTheory.BFScatteredClosureInterop.dcl_sUnion_of_directedOn`, `ModelTheory.BFScatteredClosureInterop.acl_sUnion_of_directedOn`: closure-absorption laws and directed-union finite-character hull identities.
- `ModelTheory.BFScatteredClosureInterop.elementaryEmbedding_realize_fiberCardLeFormula_iff`, `ModelTheory.BFScatteredClosureInterop.elementaryEmbedding_image_finite_fiber_eq`, `ModelTheory.BFScatteredClosureInterop.elementaryEmbedding_encard_fiber_eq_of_finite`, `ModelTheory.BFScatteredClosureInterop.elementarySubstructure_coe_image_acl`: preservation of finite definable fibers and closures under elementary embeddings and elementary substructures.
- `ModelTheory.BFScatteredClosureInterop.acl_finiteParam_countable_bound`, `ModelTheory.BFScatteredClosureInterop.acl_countable_of_countable`, `ModelTheory.BFScatteredClosureInterop.lift_card_acl_le`: countable and cardinal bounds on algebraic and definable closures over finite, countable, and general parameter sets.
- `ModelTheory.BFScatteredClosureInterop.exists_infinite_dcl_ssubset_acl_countable_bound`, `ModelTheory.BFScatteredClosureInterop.exists_uncountable_acl_of_uncountable_params`, `ModelTheory.BFScatteredClosureInterop.exists_uncountable_acl_of_uncountable_language`: non-vacuity and hypothesis-sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Bounded-fiber characterizations of definable and algebraic closure, closure absorption and finite-character directed-union laws, invariance under elementary embeddings, and cardinality bounds. (12 declarations; Tent & Ziegler 2012; Hodges 1993; Hodges 1997; Marker 2002)

**Sources**: [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; Hodges 1997, *A Shorter Model Theory*


### Ryll–Nardzewski Orbits, Infinitary Equivalence, and Definability in Dense Linear Orders

`PaperLib.ModelTheory.Definability.DenseLinearOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Definability/DenseLinearOrder.lean) · 27 public theorems · 3 definitions · 1,080 lines

This module establishes the automorphism-orbit, Stone-space, saturation, infinitary-logic, and definability properties of dense linear orders without endpoints (`FirstOrder.Language.order.dlo` and `FirstOrder.Language.strictDLO Language.strictOrder`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.FirstOrder.Language.realLexRat_models_dlo`, `PaperLib.FirstOrder.Language.card_realLexRat`, `PaperLib.FirstOrder.Language.not_nonempty_orderIso_real_realLexRat`, `PaperLib.FirstOrder.Language.not_continuum_categorical_dlo`, `PaperLib.FirstOrder.Language.not_forall_categorical_dlo`: failure of continuum categoricity and uncountable categoricity for `Language.order.dlo`, witnessed by `ℝ` and the lexicographic product `ℝ ×ₗ ℚ`.
- `PaperLib.FirstOrder.Language.exists_aut_comp_eq_iff_le_dlo`, `PaperLib.FirstOrder.Language.finite_tupleOrbitSetoid_of_dlo`, `PaperLib.FirstOrder.Language.finite_completeType_dlo`, `PaperLib.FirstOrder.Language.exists_typesWith_eq_singleton_dlo`, `PaperLib.FirstOrder.Language.exists_principal_formula_of_dlo`, `PaperLib.FirstOrder.Language.isLambdaSaturated_aleph0_of_dlo`, `PaperLib.FirstOrder.Language.finite_lindenbaum_dlo`, `PaperLib.FirstOrder.Language.isFraisse_finite_linearOrder`, `PaperLib.FirstOrder.Language.ryllNardzewski_tfae_dlo`: quantifier-free order-type characterization of `Aut(M)`-orbits, finiteness and isolation of complete `n`-types, atomic-model and `ℵ₀`-saturation properties, Lindenbaum–Tarski finiteness, Fraïssé class of finite linear orders, and the eight-way Ryll–Nardzewski equivalence for `Language.order.dlo`, contrasted with `PaperLib.FirstOrder.Language.infinite_tupleOrbitSetoid_int_two` and `PaperLib.FirstOrder.Language.not_aleph0_categorical_completeTheory_int` on `(ℤ, ≤)`.
- `PaperLib.FirstOrder.Language.realize_sentenceInf_iff_of_dlo`, `PaperLib.FirstOrder.Language.countable_dlo_infEquiv_tfae`: `L_{∞ω}` sentence agreement across arbitrary nonempty models of `Language.order.dlo` and five-way equivalence between `InfEquivAt ℕ`, `PotentialIso`, `InfEquivW`, structure isomorphism, and order isomorphism on countable nonempty models.
- `PaperLib.FirstOrder.Language.isFiniteUnionOfPointsAndIntervals_of_isQF`, `PaperLib.FirstOrder.Language.empty_definable_iff_isQFDefinable_of_dlo`, `PaperLib.FirstOrder.Language.models_strictDLO_iff_models_dlo`, `PaperLib.FirstOrder.Language.decideSentence_dlo_eq_strictDLO_orderToStrictOrder`, `PaperLib.FirstOrder.Language.models_dlo_iff_models_strictDLO_orderToStrictOrder`: interval decomposition of unary quantifier-free formulas, parameter-free quantifier-free definability, and syntactic decision/entailment agreement across `orderToStrictOrder` and `strictOrderToOrder`.

**Literature-linked results**

- *theorem, close match* — Failure of continuum categoricity and uncountable categoricity for dense linear orders without endpoints via ℝ and ℝ ×_lex ℚ. (3 declarations; Cantor 1895; Marker 2002)
- *theorem, close match* — Automorphism-orbit order-type characterization, Stone type isolation, ℵ₀-saturation, Ryll–Nardzewski equivalences, and L_{∞ω} sentence agreement for dense linear orders. (6 declarations; Fraïssé 1954; Ryll-Nardzewski 1959; Keisler 1971)
- *theorem, close match* — Interval decomposition of unary quantifier-free formulas, parameter-free quantifier-free definability, and weak/strict sentence entailment agreement for dense linear orders. (3 declarations; Langford 1926; van den Dries 1998)

**Sources**: [Cantor 1895](https://doi.org/10.1007/bf02124929), *Beiträge zur Begründung der transfiniten Mengenlehre*; [Marker 2002](https://doi.org/10.1007/b98860), *Model Theory*; [Fraïssé 1954](https://doi.org/10.24033/asens.1027), *Sur l'extension aux relations de quelques propriétés des ordres*; [Ryll-Nardzewski 1959](https://zbmath.org/?q=an:0117.01101), *On the categoricity in power ≤ ℵ₀*; [Keisler 1971](https://doi.org/10.1016/s0049-237x(08)x7034-x), *Model Theory For Infinitary Logic*; [Langford 1926](https://doi.org/10.2307/1968390), *Theorems on Deducibility*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and O-Minimal Structures*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Tent & Ziegler 2012](https://doi.org/10.1017/cbo9781139015417), *A Course in Model Theory*


### Svenonius's Definability Theorem

`PaperLib.ModelTheory.Definability.Svenonius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Definability/Svenonius.lean) · 9 public theorems · 14 definitions · 1,255 lines

This module proves Svenonius's definability theorem for arbitrary single-sorted first-order languages $L : \mathrm{Language}.\{u, v\}$ and structures $M : \mathrm{Type}\,w$ strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `FirstOrder.Language.addRelLang`, `FirstOrder.Language.addRelSymb`, `FirstOrder.Language.addRelLHom`, `FirstOrder.Language.addRelStructure`, `FirstOrder.Language.addRelPred`: expansion $L \cup \{P\}$ of a language $L$ by a fresh $n$-ary relation symbol $P$ at the same universe levels $(u, v)$.
- `FirstOrder.Language.exists_mixed_elementary_amalgamation`: mixed elementary amalgamation for an $(L \cup \{P\})$-structure $M_1$ and an $L$-structure $M_2$ sharing the same $L$-type on tuples $a : J \to M_1$ and $b : J \to M_2$.
- `FirstOrder.Language.svenonius_exists_equiv_not_preserve`, `FirstOrder.Language.svenonius_forward`, `FirstOrder.Language.svenonius_iff`: Svenonius's theorem characterizing $\emptyset$-definability of $R \subseteq M^n$ in $M$ via invariance of $S$ under all $L$-automorphisms of all $(L \cup \{P\})$-elementarily equivalent models $(N, S) \equiv_{L \cup \{P\}} (M, R)$ in $\mathrm{Type}\,(\max u\,v\,w)$.

**Literature-linked results**

- *theorem, exact match* — Mixed elementary amalgamation and Svenonius's definability theorem characterizing ∅-definability of an n-ary relation by L-automorphism invariance across all (L ∪ {P})-elementarily equivalent expansions. (4 declarations; Svenonius 1959; Chang & Keisler 1990; Hodges 1993; Hodges 1997)

**Sources**: [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Svenonius 1959](https://doi.org/10.1111/j.1755-2567.1959.tb00301.x), *A theorem on permutations in models*; Hodges 1997, *A Shorter Model Theory*


### Ultrapower Automorphism Invariance and Parameter-Free Definability

`PaperLib.ModelTheory.Definability.UltrapowerInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Definability/UltrapowerInvariance.lean) · 43 public theorems · 3 definitions · 974 lines

This module develops the ultrapower relation extension `PaperLib.FirstOrder.Language.Ultrapower.relExtension` inside `namespace PaperLib`, its preservation under parameter-free first-order definability, and András Simon's ultrapower criterion for parameter-free definability (Madarász, Stannett, and Székely 2026, Theorem 6.12) together with base cases and hypothesis-sharpness counterexamples, proved strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.FirstOrder.Language.Ultrapower.relExtension`: the ultrapower extension $R^{\mathcal{U}} \subseteq (M^{\mathcal{U}})^n$ of an $n$-ary relation $R \subseteq M^n$.
- `PaperLib.FirstOrder.Language.Ultrapower.principalEquiv`: canonical $L$-isomorphism for principal ultrapowers $M^{\mathrm{pure}\,i_0} \simeq_L M$.
- `PaperLib.FirstOrder.Language.Ultrapower.mapULiftEquiv`: canonical $L$-isomorphism for universe-lifted index types $M^{\mathcal{U}.\mathrm{map}\,\mathrm{up}} \simeq_L M^{\mathcal{U}}$.

**Main results**

- `PaperLib.FirstOrder.Language.Ultrapower.relExtension_def`, `PaperLib.FirstOrder.Language.Ultrapower.mem_relExtension_iff_mem_starTupleSet`, `PaperLib.FirstOrder.Language.Ultrapower.mem_relExtension_iff`, `PaperLib.FirstOrder.Language.Ultrapower.coe_mem_relExtension_iff`, `PaperLib.FirstOrder.Language.Ultrapower.const_mem_relExtension_iff`, `PaperLib.FirstOrder.Language.Ultrapower.const_comp_mem_relExtension_iff`: membership characterizations of $R^{\mathcal{U}}$ via filter germs, representatives, and constant tuples.
- `PaperLib.FirstOrder.Language.Ultrapower.relExtension_empty`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_univ`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_mono`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_subset_relExtension_iff`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_inj`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_injective`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_union`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_inter`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_compl`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_sdiff`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_nonempty_iff`: Boolean algebra and monotonicity calculus for ultrapower relation extensions.
- `PaperLib.FirstOrder.Language.Ultrapower.relExtension_eq_setOfPred_of_formula`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_image_ultrapowerEquiv`, `PaperLib.FirstOrder.Language.Ultrapower.principalEquiv_coe`, `PaperLib.FirstOrder.Language.Ultrapower.principalEquiv_const`, `PaperLib.FirstOrder.Language.Ultrapower.principalEquiv_symm_apply`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_principalEquiv_iff`, `PaperLib.FirstOrder.Language.Ultrapower.mapULiftEquiv_coe`, `PaperLib.FirstOrder.Language.Ultrapower.mapULiftEquiv_symm_coe`, `PaperLib.FirstOrder.Language.Ultrapower.mapULiftEquiv_const`, `PaperLib.FirstOrder.Language.Ultrapower.relExtension_mapULift_iff`: Łoś-theorem identification on definable sets, isomorphism equivariance, and evaluation lemmas for principal and universe-lifted ultrapowers.
- `PaperLib.FirstOrder.Language.image_comp_equiv_eq_self_iff`, `PaperLib.FirstOrder.Language.empty_definable_aut_invariant`, `PaperLib.FirstOrder.Language.empty_definable_image_equiv`, `PaperLib.FirstOrder.Language.ultrapower_aut_invariant_of_empty_definable`, `PaperLib.FirstOrder.Language.ultrapower_image_invariant_of_empty_definable`: forward invariance under structure automorphisms and all ultrapower automorphisms for parameter-free definable relations (under standard Lean axioms).
- `PaperLib.FirstOrder.Language.empty_definable_of_isEmpty`, `PaperLib.FirstOrder.Language.empty_definable_of_zero_arity`, `PaperLib.FirstOrder.Language.empty_definable_of_forall_equiv_of_finite`: unconditional base cases for empty structures, nullary relations, and finite structures (under standard Lean axioms).
- `PaperLib.FirstOrder.Language.order_equiv_nat_apply`, `PaperLib.FirstOrder.Language.exists_not_empty_definable_order_nat`, `PaperLib.FirstOrder.Language.exists_not_empty_definable_pure_ultrapower_order_nat`: sharpness counterexamples on $(\mathbb{N}, \le)$ showing that invariance under $\mathrm{Aut}(M)$ alone or under principal ultrapowers does not imply parameter-free definability (under standard Lean axioms).
- `PaperLib.FirstOrder.Language.empty_definable_of_forall_ultrapower_aut_invariant`, `PaperLib.FirstOrder.Language.empty_definable_iff_forall_ultrapower_aut_invariant`, `PaperLib.FirstOrder.Language.empty_definable_of_forall_ultrapower_image_invariant`, `PaperLib.FirstOrder.Language.empty_definable_iff_forall_ultrapower_image_invariant`, `PaperLib.FirstOrder.Language.empty_definable_of_forall_ultrapower_aut_invariant_ulift`: Simon's ultrapower criterion (Madarász, Stannett, and Székely 2026, Theorem 6.12) in pointwise, biconditional, image, and universe-lifted forms, proved from Svenonius's definability theorem and the Keisler–Shelah ultrapower isomorphism theorem under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Łoś's theorem for ultrapower relation extensions of ∅-definable relations and preservation under ultrapower automorphisms. (4 declarations; Łoś 1955; Chang & Keisler 1990; Hodges 1993)
- *theorem, exact match* — András Simon's ultrapower criterion (Madarász–Stannett–Székely Theorem 6.12): a relation R ⊆ M^n is parameter-freely first-order definable iff R^U is preserved by every L-automorphism of every ultrapower M^U. (4 declarations; Madarász, Stannett & Székely 2026)

**Sources**: [Chang & Keisler 1990](https://doi.org/10.1016/s0049-237x(08)x7004-1), *Model Theory*; [Hodges 1993](https://doi.org/10.1017/cbo9780511551574), *Model Theory*; [Madarász, Stannett & Székely 2026](https://doi.org/10.1017/s175502032610118x), *Definable coordinate geometries over fields*; [Łoś 1955](https://doi.org/10.1016/s0049-237x(09)70306-4), *Quelques remarques, théorèmes et problèmes sur les classes définissables d'algèbres*; Hodges 1997, *A Shorter Model Theory*


