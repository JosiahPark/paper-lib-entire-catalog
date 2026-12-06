# Double Boolean Algebra

Area `PaperLib.Order.DoubleBooleanAlgebra` of DeepMind's PaperLib: 7 modules, 597 public theorems, 127 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 147 | Double Boolean Algebras: Foundations, Equational Calculus, and Structure |
| `CongruenceQuotient` | 71 | Congruences, Quotients, and Preorder Antisymmetrization for Double Boolean Algebras |
| `KripkeContext` | 83 | Relational Semiconcept Operators and Kripke-Context Representation |
| `Operators` | 104 | Topological Double Boolean Algebras and Operators |
| `PrimeIdeal` | 120 | Filters, Ideals, and Kwuida's Prime Ideal Theorem for Double Boolean Algebras |
| `SahlqvistCorrespondence` | 27 | Sahlqvist Correspondence and S5 Theory for Double Boolean Algebras |
| `SemiconceptEmbedding` | 45 | Semiconcept and Protoconcept Embeddings of Double Boolean Algebras |

### Double Boolean Algebras: Foundations, Equational Calculus, and Structure

`PaperLib.Order.DoubleBooleanAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DoubleBooleanAlgebra/Basic.lean) · 147 public theorems · 36 definitions · 1,444 lines

This module develops Wille's theory of *double Boolean algebras* (dBas): algebras $(D, \sqcup, \sqcap, \neg, \lrcorner, \top, \bot)$ of type $(2, 2, 1, 1, 0, 0)$ satisfying the 23 axioms of Wille (2000), together with their derived quasi-order $\sqsubseteq$, complete equational calculus (Kwuida 2007; Howlader & Banerjee 2020), canonical Boolean subalgebras $D_\sqcap$ and $D_\sqcup$ (Vormbrock & Wille 2005), contextual, fully contextual, and pure classes (Balbiani 2012), largest pure subalgebra $D_p$, homomorphisms and isomorphisms, the canonical bridge from `BooleanAlgebra`, and concrete finite separation witnesses.

**Main declarations**

- `DoubleBooleanAlgebra`, `DoubleBooleanAlgebra.ext`: Wille's equational typeclass and extensionality.
- Derived operations & quasi-order: `bSup`, `bInf`, `infPart`, `supPart`, `dbaLE` (scoped notation `⊑`), `dbaLE_refl`, `dbaLE_trans`, `toPreorder`.
- Equational & negation/opposition calculus: `inf_bot`, `sup_bot`, `bot_dbaLE`, `sup_top`, `inf_top`, `dbaLE_top`, `dbaLE_of_eq`, `dbaLE_antisymm_iff`, `inf_dbaLE_left`, `inf_dbaLE_right`, `dbaLE_sup_left`, `dbaLE_sup_right`, `inf_dbaLE_inf_right`, `sup_dbaLE_sup_right`, `inf_dbaLE_inf`, `sup_dbaLE_sup`, `neg_inf_neg_self`, `opp_sup_opp_self`, `dbaLE_iff_neg_and_opp`, `neg_neg_eq_inf_self`, `opp_opp_eq_sup_self`, `inf_self_idem`, `bSup_inf_self`, `sup_self_idem`, `bInf_sup_self`, `neg_bSup`, `neg_inf`, `opp_bInf`, `opp_sup`, `dbaLE_opp_iff`, `neg_dbaLE_iff`, `neg_neg_neg`, `opp_opp_opp`.
- Canonical Boolean subalgebras: `InfSubalgebra`, `SupSubalgebra`, their `BooleanAlgebra` instances, `toInfSubalgebra`, `toSupSubalgebra`, `dbaLE_iff_infPart_and_supPart`.
- Kwuida–Howlader–Banerjee identities: `inf_neg_sup`, `neg_sup_eq_inf_neg`, `inf_eq_inf_neg_inf_neg`, `sup_inf_neg_eq_sup_inf_self`, `inf_sup_inf_neg`, `sup_opp_inf`, `opp_inf_eq_sup_opp`, `sup_eq_sup_opp_sup_opp`, `inf_sup_opp_eq_inf_sup_self`, `sup_inf_sup_opp`, `sup_inf_sup_opp_dbaLE`, `inf_self_dbaLE_inf_sup_inf_neg`.
- Structural classes & pure subalgebra: `IsContextual`, `IsFullyContextual`, `IsPure`, `IsPure.toIsContextual`, `toPartialOrder`, `subalgebra`, `PureSubalgebra`, `PureSubalgebra.subset_of_isPure`, `PureSubalgebra.range_subset_of_isPure`, `PureSubalgebra.equivSelf`.
- Homomorphisms, isomorphisms, bridge & witnesses: `DoubleBooleanHom`, `DoubleBooleanHom.IsQuasiInjective`, `DoubleBooleanHom.IsQuasiIso`, `DoubleBooleanHom.injective_of_isQuasiInjective`, `DoubleBooleanHom.pureSubalgebraIncl`, `DoubleBooleanIso`, `DoubleBooleanIso.ofBijective`, `DoubleBooleanIso.toHom_isQuasiIso`, `BooleanAlgebra.toDoubleBooleanAlgebra`, `BooleanAlgebra.dbaLE_iff_le`, `BooleanAlgebra.isPure_toDoubleBooleanAlgebra`, `BooleanAlgebra.isFullyContextual_toDoubleBooleanAlgebra`, `exists_nontrivial_boolean_dba`, `exists_nontrivial_fullyContextual_not_pure`, `exists_nontrivial_pure_not_fullyContextual`, `exists_nontrivial_not_contextual`.

**Sources**: [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2), *Formal Concept Analysis: Mathematical Foundations*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Balbiani 2012](https://doi.org/10.1016/j.jal.2012.04.003), *Deciding the word problem in pure double Boolean algebras*; [Kwuida 2007](https://doi.org/10.7151/dmgaa.1130), *Prime ideal theorem for double Boolean algebras*; [Howlader & Banerjee 2023](https://doi.org/10.1007/s00012-023-00811-x), *Topological representation of double Boolean algebras*


### Congruences, Quotients, and Preorder Antisymmetrization for Double Boolean Algebras

`PaperLib.Order.DoubleBooleanAlgebra.CongruenceQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DoubleBooleanAlgebra/CongruenceQuotient.lean) · 71 public theorems · 21 definitions · 951 lines

Universal-algebraic quotient theory for `Order.DoubleBooleanAlgebra` and `Order.DoubleBooleanAlgebra.DoubleBooleanOperators`:

- `DoubleBooleanCon` congruences and quotients (`mkHom`, `Order.DoubleBooleanHom.ker`, `lift`, `quotientIsoOfSurjective`, `IsPure.of_surjective`),
- operator congruences `DoubleBooleanOpCon` (`mkOpHom`, `DoubleBooleanOpHom.ker`, `lift`, `IsTopologicalDBA.of_surjective_opHom`),
- Lindenbaum–Tarski antisymmetrization quotients `DoubleBooleanPreorder` and `DoubleBooleanOpPreorder` (`mk_dbaLE_iff`, `isPure_of_forall`, `isTopologicalDBA_quotient`),
- finite non-vacuity and separation examples.

**Public declarations** (extracted from source; the module docstring lists none)

`DoubleBooleanCon`, `toSetoid_injective`, `ext`, `bot_rel`, `top_rel`, `Quotient`, `mk`, `ind`, `ind₂`, `ind₃`, `sound`, `exact`, `mk_eq_iff`, `mk_surjective`, `quotient_dba_unique`, `mk_inf`, `mk_sup`, `mk_neg`, `mk_opp`, `mk_top`, `mk_bot`, `mk_dbaLE_iff`, `mkHom`, `mkHom_apply`, `mkHom_surjective`, `mkHom_eq_iff`, `ker`, `ker_rel`, `lift`, `lift_mk`, `lift_unique`, `lift_injective`, `quotientIsoOfSurjective`, `isPure_quotient_iff`, `IsPure.of_surjective`, `DoubleBooleanOpCon`, `toDoubleBooleanCon_injective`, `ext`, `bot_rel`, `top_rel` …

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2), *Formal Concept Analysis: Mathematical Foundations*; [Vormbrock 2003](https://openalex.org/W2744086548), *Congruence relations on double Boolean algebras*; [Balbiani 2012](https://doi.org/10.1016/j.jal.2012.04.003), *Deciding the word problem in pure double Boolean algebras*; [Howlader & Banerjee 2022](https://doi.org/10.1007/s10849-022-09370-1), *Kripke Contexts, Double Boolean Algebras with Operators and Corresponding Modal Systems*


### Relational Semiconcept Operators and Kripke-Context Representation

`PaperLib.Order.DoubleBooleanAlgebra.KripkeContext` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DoubleBooleanAlgebra/KripkeContext.lean) · 83 public theorems · 14 definitions · 971 lines

This module develops the relational complex algebra of classical semiconcepts over an unbundled Kripke context `(I : G → M → Prop) (R : G → G → Prop) (S : M → M → Prop)`, the canonical Kripke context `(standardRel, canonicalObjRel, canonicalPropRel)` of a double Boolean algebra with operators, and Jónsson–Tarski / Balbiani representation theorems for pure double Boolean algebras with operators and pure topological double Boolean algebras.

**Main declarations**

- `Order.DoubleBooleanAlgebra.complexOpI`, `Order.DoubleBooleanAlgebra.complexOpC`, `Order.DoubleBooleanAlgebra.complexOperators`, `Order.DoubleBooleanAlgebra.complexOperators_dualI`, `Order.DoubleBooleanAlgebra.complexOperators_dualC`, `Order.DoubleBooleanAlgebra.isTopologicalDBA_complexOperators`: relational operator pair on `Concept.Semiconcept G M I`, dual relational formulas in terms of `PaperLib.RoughSet.upperApprox`, and topological axioms under `[Std.Refl R] [Std.Refl S] [IsTrans G R] [IsTrans M S]`.
- `Order.DoubleBooleanAlgebra.ComplexAlgebra`: type-wrapper carrying the complex algebra of `Concept.Semiconcept G M I` equipped with `DoubleBooleanAlgebra`, `IsPure`, and `DoubleBooleanOperators` instances, `DoubleBooleanIso` `toSemiconceptIso`, `DoubleBooleanOpIso` `toSemiconceptOpIso`, and `ComplexAlgebra.instIsTopologicalDBA` / `ComplexAlgebra.isTopologicalDBA`.
- `Order.DoubleBooleanAlgebra.canonicalObjRel`, `Order.DoubleBooleanAlgebra.canonicalPropRel`: canonical accessibility relations on `PrimaryFilter D` and `PrimaryIdeal D`, box-characterizations `canonicalObjRel_iff` and `canonicalPropRel_iff`, and basic-set approximation identities (`upperApprox_canonicalObjRel_basicSet`, `lowerApprox_canonicalObjRel_basicSet`, `upperApprox_canonicalPropRel_basicSet`, `lowerApprox_canonicalPropRel_basicSet`).
- `Order.DoubleBooleanAlgebra.canonicalOpHom`, `Order.DoubleBooleanAlgebra.canonicalOpHom_isQuasiInjective`, `Order.DoubleBooleanAlgebra.canonicalOpHom_injective`, `Order.DoubleBooleanAlgebra.instReflCanonicalObjRel`, `Order.DoubleBooleanAlgebra.instReflCanonicalPropRel`, `Order.DoubleBooleanAlgebra.instIsTransCanonicalObjRel`, `Order.DoubleBooleanAlgebra.instIsTransCanonicalPropRel`, `Order.DoubleBooleanAlgebra.canonical_topological_representation`, `Order.DoubleBooleanAlgebra.symm_canonicalObjRel_of`, `Order.DoubleBooleanAlgebra.symm_canonicalPropRel_of`: representation theorems and correspondence between Brouwerian axioms and canonical frame properties.
- `Order.DoubleBooleanAlgebra.finTwoRel`, `Order.DoubleBooleanAlgebra.finTwo_complexAlgebra_witness`: concrete finite non-Boolean, non-symmetric, non-identity topological witness on `Fin 2`.

**Sources**: [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2), *Formal Concept Analysis: Mathematical Foundations*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Howlader & Banerjee 2022](https://doi.org/10.1007/s10849-022-09370-1), *Kripke Contexts, Double Boolean Algebras with Operators and Corresponding Modal Systems*; [Jónsson & Tarski 1951](https://doi.org/10.2307/2372123), *Boolean Algebras with Operators. Part I*


### Topological Double Boolean Algebras and Operators

`PaperLib.Order.DoubleBooleanAlgebra.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DoubleBooleanAlgebra/Operators.lean) · 104 public theorems · 16 definitions · 889 lines

This module develops interior and closure operators on double Boolean algebras (`DoubleBooleanOperators`), their dual operators `dualI` and `dualC`, topological double Boolean algebras (`IsTopologicalDBA`), operator-preserving homomorphisms and isomorphisms (`DoubleBooleanOpHom` and `DoubleBooleanOpIso`), and concrete canonical constructions and separation witnesses.

**Main declarations**

- `Order.DoubleBooleanAlgebra.DoubleBooleanOperators`, `Order.DoubleBooleanAlgebra.DoubleBooleanOperators.ext`: interior (`opI`) and closure (`opC`) operators on a double Boolean algebra with derived idempotence and boundary identities.
- `Order.DoubleBooleanAlgebra.dualI`, `Order.DoubleBooleanAlgebra.dualC`: dual operators $\mathbf{I}^d(x) := \neg \mathbf{I}(\neg x)$ and $\mathbf{C}^d(x) := \lrcorner \mathbf{C}(\lrcorner x)$, with monotonicity, involution, and De Morgan calculus.
- `Order.DoubleBooleanAlgebra.IsTopologicalDBA`: topological interior and closure axioms and their dual counterparts (`dualI_dualI`, `dualC_dualC`, `inf_self_dbaLE_dualI`, `dualC_dbaLE_sup_self`).
- `Order.DoubleBooleanAlgebra.DoubleBooleanOpHom`, `Order.DoubleBooleanAlgebra.DoubleBooleanOpIso`: homomorphisms and isomorphisms of double Boolean algebras with operators.
- `Order.DoubleBooleanAlgebra.trivialProjectionOperators`, `Order.DoubleBooleanAlgebra.booleanAlgebraOperators`, `Order.DoubleBooleanAlgebra.indiscreteSetOperators`: canonical operator constructions together with non-trivial topological, non-identity, pure, non-Boolean, non-pure, and non-topological separation witnesses.

**Sources**: [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2), *Formal Concept Analysis: Mathematical Foundations*; [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Howlader & Banerjee 2022](https://doi.org/10.1007/s10849-022-09370-1), *Kripke Contexts, Double Boolean Algebras with Operators and Corresponding Modal Systems*; [Jónsson & Tarski 1951](https://doi.org/10.2307/2372123), *Boolean Algebras with Operators. Part I*; [Howlader & Banerjee 2023](https://doi.org/10.1007/s00012-023-00811-x), *Topological representation of double Boolean algebras*


### Filters, Ideals, and Kwuida's Prime Ideal Theorem for Double Boolean Algebras

`PaperLib.Order.DoubleBooleanAlgebra.PrimeIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DoubleBooleanAlgebra/PrimeIdeal.lean) · 120 public theorems · 29 definitions · 1,277 lines

This module develops filter and ideal theory for double Boolean algebras: filters and ideals, generated filters and ideals via finite meets and joins in `InfSubalgebra D` and `SupSubalgebra D`, filter and ideal bases, properness, primary filters (`PrimaryFilter D`) and primary ideals (`PrimaryIdeal D`), their bijective correspondences with prime filters of `InfSubalgebra D` and prime ideals of `SupSubalgebra D`, Kwuida's Prime Ideal Theorem, extension of proper filters and ideals to primary ones, and Wille's standard context derivation identities.

**Main declarations**

- `DoubleBooleanAlgebra.Filter`, `DoubleBooleanAlgebra.Ideal`: nonempty upward-closed meet-closed filters and nonempty downward-closed join-closed ideals on a double Boolean algebra.
- `Filter.generate`, `Ideal.generate`, `Filter.IsBase`, `Ideal.IsBase`, `Filter.IsProper`, `Ideal.IsProper`: generated filters and ideals, bases, and properness characterizations.
- `Filter.IsPrimary`, `Ideal.IsPrimary`, `DoubleBooleanAlgebra.PrimaryFilter`, `DoubleBooleanAlgebra.PrimaryIdeal`: primary filters and ideals and their bundled types.
- `Filter.toInfPFilter`, `Filter.ofInfPFilter`, `Filter.orderIsoPFilterInf`, `Ideal.toSupIdeal`, `Ideal.ofSupIdeal`, `Ideal.orderIsoIdealSup`, `PrimaryFilter.equivPrimePFilterInf`, `PrimaryIdeal.equivPrimeIdealSup`: correspondences with Boolean filters and ideals of $D_\sqcap$ and $D_\sqcup$ ($\mathcal{F}_{\mathrm{pr}} = \mathcal{F}_{\mathrm{p}}$ and $\mathcal{I}_{\mathrm{pr}} = \mathcal{I}_{\mathrm{p}}$).
- `DoubleBooleanAlgebra.exists_primaryFilter_primaryIdeal_disjoint`, `Filter.IsProper.exists_le_primaryFilter`, `Ideal.IsProper.exists_le_primaryIdeal`: Kwuida's Prime Ideal Theorem and primary filter/ideal extension theorems.
- `PrimaryFilter.basicSet`, `PrimaryIdeal.basicSet`, `DoubleBooleanAlgebra.standardRel`, `DoubleBooleanAlgebra.complStandardRel`, `PrimaryFilter.upperPolar_basicSet`, `PrimaryIdeal.lowerPolar_basicSet`: Wille's standard context $\mathbb{K}(\mathbf{D})$ and its complementary context $\mathbb{K}_{pr}(\mathbf{D})$ together with derivation identities.

**Sources**: [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2), *Formal Concept Analysis: Mathematical Foundations*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Kwuida 2007](https://doi.org/10.7151/dmgaa.1130), *Prime ideal theorem for double Boolean algebras*; [Jeufack, Kembang, Alomo & Kwuida 2024](https://doi.org/10.7151/dmgaa.1466), *Filters, ideals and power of double Boolean algebras*


### Sahlqvist Correspondence and S5 Theory for Double Boolean Algebras

`PaperLib.Order.DoubleBooleanAlgebra.SahlqvistCorrespondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DoubleBooleanAlgebra/SahlqvistCorrespondence.lean) · 27 public theorems · 3 definitions · 562 lines

This module develops universe-polymorphic frame correspondence theorems for formal contexts, Kripke contexts, complex double Boolean algebras (`ComplexAlgebra`), and S5 double Boolean algebras with operators (`IsS5DBA`), together with the canonical S5 Kripke-context representation theorem and concrete finite separation examples.

**Main declarations**

- `semiconcept_top_inf_top_dbaLE_bot_sup_bot_iff`, `semiconcept_top_inf_top_eq_bot_sup_bot_iff`: universal formal context characterization in `Concept.Semiconcept G M I`.
- `IsS5DBA`, `inf_self_dbaLE_opI_dualI`, `opC_dualC_dbaLE_sup_self`, `opI_dualI_eq_dualI`, `opC_dualC_eq_dualC`, `dualI_opI_eq_opI`, `dualC_opC_eq_opC`, `IsTopologicalDBA.of_surjective`, `IsS5DBA.of_surjective`: S5 double Boolean algebras with operators, modal collapse identities, and surjective closure.
- `ComplexAlgebra.forall_opI_dbaLE_iff_refl`, `ComplexAlgebra.forall_dbaLE_opC_iff_refl`, `ComplexAlgebra.forall_opI_dbaLE_opI_opI_iff_trans`, `ComplexAlgebra.forall_opC_opC_dbaLE_opC_iff_trans`, `ComplexAlgebra.isTopologicalDBA_iff_refl_trans`, `ComplexAlgebra.forall_inf_self_dbaLE_opI_dualI_iff_symm`, `ComplexAlgebra.forall_opC_dualC_dbaLE_sup_self_iff_symm`, `ComplexAlgebra.forall_dualI_dbaLE_opI_dualI_iff_euclidean`, `ComplexAlgebra.forall_opC_dualC_dbaLE_dualC_iff_euclidean`, `ComplexAlgebra.isS5DBA_iff_refl_symm_trans`, `ComplexAlgebra.instIsS5DBA`: Sahlqvist frame correspondence on `ComplexAlgebra I R S` for reflexivity, transitivity, symmetry, Euclideanity, S4 (`IsTopologicalDBA`), and S5 (`IsS5DBA`).
- `instSymmCanonicalObjRel`, `instSymmCanonicalPropRel`, `isS5DBA_complexAlgebra_canonical`, `canonical_s5_representation`: canonical S5 Kripke-context representation for pure S5 DBAs.
- `not_isS5DBA_finTwo`, `finTwo_s5_witness`, `finTwo_topological_not_s5_witness`: concrete finite non-Boolean S5 and topological non-S5 separation examples on `Fin 2`.

**Sources**: [Blackburn, de Rijke & Venema 2001](https://doi.org/10.1017/cbo9781107050884), *Modal Logic*; [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2), *Formal Concept Analysis: Mathematical Foundations*; [Howlader & Banerjee 2022](https://doi.org/10.1007/s10849-022-09370-1), *Kripke Contexts, Double Boolean Algebras with Operators and Corresponding Modal Systems*; [Sahlqvist 1975](https://doi.org/10.1016/s0049-237x(08)70728-6), *Completeness and Correspondence in the First and Second Order Semantics for Modal Logic*; [Sambin & Vaccaro 1989](https://doi.org/10.2307/2274758), *A new proof of Sahlqvist's theorem on modal definability and completeness*


### Semiconcept and Protoconcept Embeddings of Double Boolean Algebras

`PaperLib.Order.DoubleBooleanAlgebra.SemiconceptEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DoubleBooleanAlgebra/SemiconceptEmbedding.lean) · 45 public theorems · 8 definitions · 590 lines

This module develops bottom/top negation order laws for double Boolean algebras, idempotence and generator characterizations for classical semiconcepts and formal concepts, Wille's canonical quasi-injective protoconcept representation into the standard context, and Balbiani's injective semiconcept embedding theorem for pure double Boolean algebras.

**Main declarations**

- Bottom/top negation order laws (`Order.DoubleBooleanAlgebra`): `inf_eq_bot_imp_infPart_dbaLE_neg`, `infPart_dbaLE_neg_imp_inf_dbaLE_bot`, `sup_eq_top_imp_opp_dbaLE_supPart`, `opp_dbaLE_supPart_imp_top_dbaLE_sup`, `inf_eq_bot_iff_infPart_dbaLE_neg`, `sup_eq_top_iff_opp_dbaLE_supPart`.
- Semiconcept idempotence, concepts, and generators (`Concept`): `Semiconcept.inf_self_eq_iff`, `Semiconcept.sup_self_eq_iff`, `Concept.toSemiconcept`, `Concept.toSemiconcept_injective`, `Semiconcept.isConcept_iff_inf_and_sup`, `Concept.equivPureIdempotentSemiconcept`, `Semiconcept.ofObj`, `Semiconcept.ofProp`, `Semiconcept.ofObj_inf_self`, `Semiconcept.ofProp_sup_self`, `Semiconcept.ofObj_injective`, `Semiconcept.ofProp_injective`, `Semiconcept.ofObj_dbaLE_ofProp_iff`.
- Standard protoconcept and semiconcept embeddings (`Order.DoubleBooleanAlgebra`): `standardProtoconcept`, `standardProtoconceptHom`, `standardProtoconceptHom_isQuasiInjective`, `standardSemiconcept`, `standardSemiconceptHom`, `standardSemiconceptHom_isQuasiInjective`, `standardSemiconceptHom_injective`, `exists_bool_standardSemiconcept_embedding`, and `semiconcept_fin2_standard_embedding`.

**Sources**: [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2), *Formal Concept Analysis: Mathematical Foundations*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Balbiani 2012](https://doi.org/10.1016/j.jal.2012.04.003), *Deciding the word problem in pure double Boolean algebras*; [Kwuida 2007](https://doi.org/10.7151/dmgaa.1130), *Prime ideal theorem for double Boolean algebras*; [Howlader & Banerjee 2023](https://doi.org/10.1007/s00012-023-00811-x), *Topological representation of double Boolean algebras*


