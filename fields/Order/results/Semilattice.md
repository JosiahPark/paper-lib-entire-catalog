# Semilattice

Area `PaperLib.Order.Semilattice` of DeepMind's PaperLib: 8 modules, 562 public theorems, 113 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Breadth` | 29 | Join-Semilattice Breadth, Ditor's Cardinality Theorem, and Cofinality-Directedness |
| `Congruence` | 54 | Join-Semilattice Congruences, Quotients, and Ideal-Induced Congruences |
| `Distributive` | 69 | Distributive Semilattices, Directed Subfit Elements, and Grätzer–Stone Representation |
| `Implicative` | 85 | Implicative Meet-Semilattices, Filters, and Implicative Ultrafilters |
| `InfCongruence` | 38 | Meet-Semilattice Congruences, Quotients, and Order Duality |
| `InjectiveHull` | 147 | Admissible Subsets, Distributive Filters, and the Bruns--Lakser Injective Hull |
| `LowerCovering` | 44 | Topped Antichains, Forbidden Join-Embeddings, and Lower Coverings |
| `Subfit` | 96 | Subfit Semigroups, Subfit Semilattices, Ideal Subfitness, and Yosida Frames |

### Join-Semilattice Breadth, Ditor's Cardinality Theorem, and Cofinality-Directedness

`PaperLib.Order.Semilattice.Breadth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Semilattice/Breadth.lean) · 29 public theorems · 2 definitions · 948 lines

This module develops join-semilattice breadth (`Order.HasBreadthLE`, `Order.HasBreadth`) without requiring a bottom element, establishes its finite-subset and low-breadth characterizations, proves Ditor's 1984 cardinality bound theorem for proper ideals and whole join-semilattices of breadth at most $n + 1$, and deduces cofinality-directedness (`κ.ord.cof`) for join-semilattices attaining Ditor's upper bound `(Order.succ)^[n] κ`.

**Main declarations**

- `Order.HasBreadthLE`, `Order.HasBreadth`, `Order.HasBreadthLE.mono`, `Order.HasBreadth.eq`, `OrderIso.hasBreadthLE_iff`, `OrderIso.hasBreadth_iff`, `Order.HasBreadthLE.of_surjective_supHom`, `Order.HasBreadthLE.quotient`, `Order.HasBreadthLE.prod`: join-semilattice breadth at most $n$ and exact breadth $n$, monotonicity, uniqueness, invariance across `OrderIso`, preservation under surjective join-homomorphisms and congruence quotients, and subadditivity on products.
- `Order.hasBreadthLE_zero_iff`, `Order.hasBreadthLE_succ_iff`, `Order.hasBreadthLE_one_iff_isTotal`, `Order.hasBreadth_one_iff`, `Order.hasBreadthLE_iff_forall_card_eq_succ`, `Order.hasBreadthLE_succ_iff_forall_card_eq`: characterizations of breadth $\le 0$ (`Subsingleton`), breadth $\le n + 1$ via nonempty `Finset.sup'`, breadth $\le 1$ (`Std.Total`), and $(n + 1)$-element subset reductions.
- `Order.hasBreadth_fin_two`, `Order.hasBreadth_nat`, `Order.hasBreadth_bool_prod_bool`, `Order.hasBreadth_modularM_fin_three`: concrete `[Nontrivial]` witnesses of exact breadth $1$ and $2$.
- `Order.HasBreadthLE.card_ideal_lt_iterate_succ`, `Order.HasBreadthLE.card_le_iterate_succ`, `Order.HasBreadthLE.hasBreadth_of_card_eq`, `Order.HasBreadthLE.exists_upperBound_of_card_lt_cof`: Ditor's cardinality bounds on proper ideals and join-semilattices, exact breadth at maximum cardinality, and `κ.ord.cof`-directedness at maximum cardinality.

**Literature-linked results**

- *theorem, close match* — Characterization of breadth &lt;= 1 as linear orders and exact breadth computations for Bool x Bool and M_3. (3 declarations; Lawson, Liukkonen & Mislove 1977; Birkhoff 1940)
- *theorem, exact match* — Ditor's 1984 cardinality bounds for proper ideals and join-semilattices of finite breadth, with cofinality-directedness corollary. (4 declarations; Ditor 1984)

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Lawson, Liukkonen & Mislove 1977](https://doi.org/10.2140/pjm.1977.69.125), *Measure algebras of semilattices with finite breadth*; [Ditor 1984](https://doi.org/10.1016/0012-365x(84)90129-8), *Cardinality questions concerning semilattices of finite breadth*


### Join-Semilattice Congruences, Quotients, and Ideal-Induced Congruences

`PaperLib.Order.Semilattice.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Semilattice/Congruence.lean) · 54 public theorems · 10 definitions · 627 lines

This module develops bundled join-semilattice congruences `SupCon P` on a join-semilattice `P`, their complete lattice structure, quotient join-semilattices `c.Quotient`, universal lifting and the first isomorphism theorem `SupCon.quotientKerOrderIsoRange`, congruences `Order.Ideal.supCon` induced by order ideals, ideals `Order.Ideal.span` generated by nonempty subsets together with the quotient principal-ideal formula, and a concrete counterexample on `Fin 3` showing that not every join-semilattice congruence is induced by an order ideal.

**Main declarations**

- `SupCon`, `SupCon.instFunLike`, `SupCon.ext`, `SupCon.instPartialOrder`, `SupCon.instBoundedOrder`, `SupCon.instCompleteLattice`: bundled join-semilattice congruences on `P`, relational coercion, extensionality, and complete lattice structure.
- `SupCon.Quotient`, `SupCon.mkQuotient`, `SupCon.instSemilatticeSupQuotient`, `SupCon.instOrderBotQuotient`, `SupCon.instOrderTopQuotient`, `SupCon.mkHom`, `SupCon.ker`, `SupCon.lift`, `SupCon.quotientKerOrderIsoRange`: quotient join-semilattices $P / c$, canonical projection, universal property, kernel congruence, and first isomorphism order isomorphism $P / \ker(f) \simeq_o \mathrm{im}(f)$.
- `Order.Ideal.supCon`, `Order.Ideal.mkQuotient_le_iff`: the join-semilattice congruence $\sim_I$ induced by an ideal `I : Order.Ideal P` (`∃ z ∈ I, x ⊔ z = y ⊔ z`) and its quotient order characterization (`∃ z ∈ I, x ≤ y ⊔ z`).
- `Order.Ideal.span`, `Order.Ideal.mkQuotient_preimage_Iic_span`, `Order.Ideal.Iic_mkQuotient_span`, `Order.Ideal.Iic_mkQuotient_span_insert`: the ideal generated by a nonempty subset `A : Set P` and the preimage and image formulas for principal downsets in the quotient modulo `span A hA`.
- `SupCon.finThreeUpperCon`, `SupCon.finThreeUpperCon_ne_ideal_supCon`, `SupCon.exists_nontrivial_ne_ideal_supCon`: concrete congruence on `Fin 3` collapsing `{1, 2}` while isolating `0`, proving that not every join-semilattice congruence arises from an ideal.

**Literature-linked results**

- *theorem, close match* — Complete lattice of join congruences, universal quotient property, principal-ideal quotients, and separation from ideal congruences on Fin 3. (6 declarations; Papert 1964)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Papert 1964](https://doi.org/10.1112/jlms/s1-39.1.723), *Congruence Relations in Semi-Lattices*


### Distributive Semilattices, Directed Subfit Elements, and Grätzer–Stone Representation

`PaperLib.Order.Semilattice.Distributive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Semilattice/Distributive.lean) · 69 public theorems · 20 definitions · 1,208 lines

This module develops Riesz-interpolation distributivity on join- and meet-semilattices, absorption-distributivity on multiplicative magmas and semigroups, hereditary and directed closure laws for subfit elements, the algebraic spatial ideal frame of a distributive join-semilattice with bottom, and the Grätzer–Stone representation of bounded distributive join-semilattices via compact open subsets of sober prespectral spaces.

**Main declarations**

- `Semigroup.Absorbs`, `Semigroup.IsAbsorptionDistrib`, `MulEquiv.isAbsorptionDistrib_iff`: multiplicative absorption `x * y = x`, absorption-distributivity on multiplicative carriers, and invariance under multiplicative isomorphisms.
- `Order.IsDistribSup`, `Order.IsDistribInf`, `Order.exists_finset_le_and_sup_eq_of_le_finsetSup`, `Order.isAbsorptionDistrib_supSemigroup_iff`, `Order.isAbsorptionDistrib_meetSemigroup_iff`, `DistribLattice.ofIsDistribSup`, `DistribLattice.ofIsDistribInf`, `Order.isDistribSup_iff_isDistribInf`, `Order.distribLatticeOfFiniteIsDistribSup`, `Order.boundedOrderOfFiniteSemilatticeSup`: distributive join- and meet-semilattices, iterated finite-join interpolation, semigroup bridges, duality, principal cone inheritance, equivalence with lattice distributivity, and canonical bounded distributive lattice upgrade on finite distributive join-semilattices with bottom.
- `Order.IsJoinSubfitElem.mono`, `Order.isLowerSet_isJoinSubfitElem`, `Order.IsMeetSubfitElem.mono`, `Order.isUpperSet_isMeetSubfitElem`, `Order.IsJoinSubfitElem.sup`, `Order.IsMeetSubfitElem.inf`, `Order.isIdeal_isJoinSubfitElem`, `Order.joinSubfitIdeal`, `Order.isPFilter_isMeetSubfitElem`, `Order.meetSubfitPFilter`, `Order.isIdeal_isJoinSubfitElem_of_finite`: order-hereditary and binary join/meet stability laws for join-subfit and meet-subfit elements.
- `Order.NonDistribSixElem`, `Order.not_isDistribSup_nonDistribSixElem`, `Order.isJoinSubfitElem_elemA`, `Order.isJoinSubfitElem_elemB`, `Order.not_isJoinSubfitElem_elemA_sup_elemB`: six-element non-distributive bounded lattice witnessing sharpness of distributivity for binary join stability of join-subfit elements.
- `Order.Ideal.inf_sSup_eq_of_isDistribSup`, `Order.Ideal.instFrameOfIsDistribSup`, `Order.Ideal.isCompactElement_principal_of_isDistribSup`, `Order.Ideal.isCompactElement_iff_exists_principal_of_isDistribSup`, `Order.Ideal.isCompactlyGenerated_of_isDistribSup`, `Order.Ideal.principalOrderIsoCompactOfIsDistribSup`, `Order.Ideal.exists_infPrime_ge_and_notMem`, `Order.Ideal.instIsSpatialOfIsDistribSup`, `Order.Ideal.isYosidaFrame_iff_isJoinSubfit_of_isDistribSup`: algebraic spatial frame structure, compact-element isomorphism, Zorn meet-prime separation, and Yosida characterization on `Order.Ideal A`.
- `Order.GratzerStoneSpace`, `Order.gratzerStoneSpace_t0Space`, `Order.gratzerStoneSpace_quasiSober`, `Order.instPrespectralSpaceGratzerStoneSpace`, `Order.instCompactSpaceGratzerStoneSpace`, `Order.gratzerStoneCompactOpensIso`: the Grätzer–Stone localic point space `Locale.PT (Order.Ideal A)`, its compact sober prespectral topology, and the canonical order isomorphism `A ≃o TopologicalSpace.CompactOpens (Order.GratzerStoneSpace A)`.

**Literature-linked results**

- *theorem, close match* — Equivalence of join and meet Riesz distributivity on lattices, algebraic ideal frame characterization, Grätzer-Stone spectral representation, and non-distributive 6-element witness. (8 declarations; Grätzer 2011; Bezhanishvili & Jansana 2011; Goodearl 2001)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Bezhanishvili & Jansana 2011](https://doi.org/10.1007/s11225-011-9323-5), *Priestley Style Duality for Distributive Meet-semilattices*; [Goodearl 2001](https://doi.org/10.1007/s000120050203), *Representations of distributive semilattices in ideal lattices of various algebraic structures*


### Implicative Meet-Semilattices, Filters, and Implicative Ultrafilters

`PaperLib.Order.Semilattice.Implicative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Semilattice/Implicative.lean) · 85 public theorems · 12 definitions · 1,137 lines

This module develops unbundled implicative (Brouwerian) meet-semilattices (`Order.IsImplicativeSemilattice` and `Order.semilatticeImp`), where binary meets `· ⊓ a` admit right adjoints `Order.semilatticeImp a ·` without requiring binary joins `⊔`. We establish the full residuation calculus, Glivenko's double-negation implication laws (`Order.semilatticeImp_pseudocompl_pseudocompl_right`, `Order.pseudocompl_pseudocompl_semilatticeImp`), Booleanization when double pseudocomplementation is involutive (`Order.IsImplicativeSemilattice.toBooleanAlgebraOfInvolutive`, `Order.IsImplicativeSemilattice.DoubleNegClosed`), closure under products, order isomorphisms, Heyting structures, and principal downsets `Set.Iic p`, generated order filters (`Order.PFilter.span`) with finite-meet and list characterizations, the equivalence between maximal filters and implicative ultrafilters (`Order.PFilter.isMaximal_iff_isImplicativeUltrafilter`), Zorn's Ultrafilter Lemma (`Order.PFilter.exists_isImplicativeUltrafilter_ge`), and concrete separation witnesses (`Order.AboveTwoChain` with no binary joins, and failure of ultrafilter separation on `Fin 3`).

**Main declarations**

- `Order.IsImplicativeSemilattice`, `Order.isImplicativeSemilattice_iff`, `Order.semilatticeImp`, `Order.semilatticeImp_def`, `Order.le_semilatticeImp_iff`, `Order.eq_semilatticeImp_iff`, `Order.semilatticeImp_unique`: residuation of binary meets without binary joins and core adjunction API.
- `Order.inf_semilatticeImp_le`, `Order.le_semilatticeImp_inf`, `Order.le_semilatticeImp_self_right`, `Order.semilatticeImp_mono_right`, `Order.semilatticeImp_anti_left`, `Order.semilatticeImp_inf_right`, `Order.semilatticeImp_semilatticeImp`, `Order.semilatticeImp_comm_left`, `Order.semilatticeImp_self`, `Order.semilatticeImp_top`, `Order.top_semilatticeImp`, `Order.top_le_semilatticeImp_iff`, `Order.semilatticeImp_eq_top_iff`, `Order.bot_semilatticeImp`: general and topped residuation calculus.
- `Order.IsImplicativeSemilattice.toIsPseudocomplemented`, `Order.semilatticeImp_bot_eq_pseudocompl`, `Order.pseudocompl_le_semilatticeImp`, `Order.semilatticeImp_pseudocompl`, `Order.semilatticeImp_pseudocompl_pseudocompl_right`, `Order.pseudocompl_pseudocompl_semilatticeImp`, `Order.IsImplicativeSemilattice.toBooleanAlgebraOfInvolutive`, `Order.IsImplicativeSemilattice.DoubleNegClosed`: induced pseudocomplementation, Glivenko implication identities, Booleanization from involutive pseudocomplementation, and the Boolean regular locus.
- `GeneralizedHeytingAlgebra.toIsImplicativeSemilattice`, `Order.semilatticeImp_eq_himp`, `IsHeytingLattice.toIsImplicativeSemilattice`, `Order.semilatticeImp_eq_heytingImp`, `OrderIso.isImplicativeSemilattice`, `OrderIso.isImplicativeSemilattice_iff`, `OrderIso.map_semilatticeImp`, `Prod.instIsImplicativeSemilattice`, `Pi.instIsImplicativeSemilattice`, `Set.Iic.instIsImplicativeSemilattice`: Heyting bridges, products, order-isomorphism invariance, and principal-downset inheritance.
- `Order.isPFilter_iff_top_and_inf`, `Order.PFilter.span`, `Order.PFilter.mem_span_iff_list`, `Order.PFilter.mem_span_iff_finset`, `Order.PFilter.mem_sup_principal_iff_semilatticeImp_mem`, `Order.PFilter.IsMaximal`, `Order.PFilter.isMaximal_iff_univ`, `Order.PFilter.IsImplicativeUltrafilter`, `Order.PFilter.isImplicativeUltrafilter_iff_xor`, `Order.PFilter.isMaximal_iff_isImplicativeUltrafilter`, `Order.PFilter.exists_isImplicativeUltrafilter_ge`, `Order.PFilter.exists_isImplicativeUltrafilter`: filters, generated filters, deduction, maximal-ultrafilter equivalence, and Zorn extension.
- `Order.AboveTwoChain`, `Order.AboveTwoChain.not_exists_isLUB_left_right`, `Order.AboveTwoChain.not_exists_semilatticeSup`, `Order.fin3_isImplicativeUltrafilter_iff`, `Order.fin3_existsUnique_isImplicativeUltrafilter`, `Order.fin3_not_exists_isImplicativeUltrafilter_separating_two_one`: domain-authentic separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Implicative residuation calculus, Glivenko double-negation translation laws, and Zorn existence of maximal/implicative ultrafilters. (6 declarations; Nemitz 1965)
- *theorem, broader than source* — Agreement with Heyting implication on lattices, joinless Brouwerian semilattice counterexample, and filter generation via relative pseudocomplements. (3 declarations; Köhler 1981; Balbes 1969)

**Sources**: Balbes & Dwinger 1974, *Distributive Lattices*; [Sikorski 1969](https://doi.org/10.1007/978-3-642-85820-8), *Boolean Algebras*; [Nemitz 1965](https://doi.org/10.1090/s0002-9947-1965-0176944-9), *Implicative Semi-Lattices*; [Köhler 1981](https://doi.org/10.2307/1998339), *Brouwerian Semilattices*; [Balbes 1969](https://doi.org/10.1090/s0002-9947-1969-0233741-7), *A Representation Theory for Prime and Implicative Semilattices*


### Meet-Semilattice Congruences, Quotients, and Order Duality

`PaperLib.Order.Semilattice.InfCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Semilattice/InfCongruence.lean) · 38 public theorems · 13 definitions · 478 lines

This module develops unbundled and bundled meet-semilattice congruences (`Order.IsInfCon` and `Order.InfCon`) on a meet-semilattice `S` under standard Lean axioms, establishing their complete lattice structure, kernel congruences of meet-homomorphisms, quotient meet-semilattices `c.Quotient`, universal lifting, the first isomorphism theorem `Order.InfCon.quotientKerOrderIsoRange`, and the canonical order isomorphism `Order.InfCon.dualSupConOrderIso` between meet-semilattice congruences on `S` and join-semilattice congruences `SupCon Sᵒᵈ` on the order dual `Sᵒᵈ`.

**Main declarations**

- `Order.IsInfCon`, `Order.InfCon`, `Order.InfCon.instFunLike`, `Order.InfCon.ext`, `Order.InfCon.isInfCon`, `Order.IsInfCon.toInfCon`, `Order.isInfCon_iff_exists_infCon`: unbundled and bundled meet-semilattice congruences on `S`, relational coercion, extensionality, and bridge equivalences.
- `Order.InfCon.instPartialOrder`, `Order.InfCon.instBoundedOrder`, `Order.InfCon.instMin`, `Order.InfCon.instInfSet`, `Order.InfCon.instCompleteLattice`, `Order.InfCon.ker`: complete lattice structure on `Order.InfCon S` and kernel congruences of meet-homomorphisms.
- `Order.InfCon.Quotient`, `Order.InfCon.mkQuotient`, `Order.InfCon.instSemilatticeInfQuotient`, `Order.InfCon.mkHom`, `Order.InfCon.lift`, `Order.InfCon.quotientKerOrderIsoRange`: quotient meet-semilattices, universal property, and first isomorphism order isomorphism.
- `Order.InfCon.toSupConDual`, `Order.InfCon.ofSupConDual`, `Order.InfCon.dualSupConOrderIso`: canonical order isomorphism `Order.InfCon S ≃o SupCon Sᵒᵈ`.
- `Order.InfCon.finThreeLowerCon`, `Order.InfCon.finThreeLowerCon_ne_bot`, `Order.InfCon.finThreeLowerCon_ne_top`: nontrivial non-vacuity witness on `Fin 3` collapsing `{0, 1}` while isolating `2`.

**Literature-linked results**

- *theorem, close match* — Complete lattice of meet congruences, quotient universal property, and exact duality with join congruences. (4 declarations; Papert 1964)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Papert 1964](https://doi.org/10.1112/jlms/s1-39.1.723), *Congruence Relations in Semi-Lattices*


### Admissible Subsets, Distributive Filters, and the Bruns--Lakser Injective Hull

`PaperLib.Order.Semilattice.InjectiveHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Semilattice/InjectiveHull.lean) · 147 public theorems · 27 definitions · 1,389 lines

This module develops MacNeille's admissible subsets, weakly distributive join-semilattices, the frame `Order.DFilter A` of distributive filters, and the Bruns--Lakser coframe `Order.SupInjectiveHull A = (Order.DFilter A)ᵒᵈ` of a join-semilattice `A`. We establish the categorical characterization of monomorphisms, injectivity of coframes, essentiality of the principal embedding `Order.SupInjectiveHull.eta`, and uniqueness of injective hulls in `SemilatSupCat`, followed by bounded sublattice closures, subfitness invariance along extensions preserving finite admissible infima, and the join-subfitness equivalence between a bounded join-semilattice `A` and its distributive lattice envelope `Order.DistribEnvelope A`.

**Main declarations**

- `Order.IsAdmissibleInf`, `Order.IsAdmissibleSubset`, `Order.IsWeaklyDistribSup`: admissible subsets with distributive infima, translation invariance along `(· ⊔ y)`, and weakly distributive join-semilattices (`Order.instIsWeaklyDistribSupOfDistribLattice`, `Order.isWeaklyDistribSup_iff_sup_inf_right`, `Order.not_isWeaklyDistribSup_setoid_fin_three`).
- `Order.DFilter`, `Order.DFilter.principal`, `Order.SupInjectiveHull`, `Order.SupInjectiveHull.eta`: the complete Heyting frame of distributive filters, its dual Bruns--Lakser coframe, admissible-infimum preservation `Order.SupInjectiveHull.isGLB_image_eta_of_isAdmissibleInf`, meet-density `Order.SupInjectiveHull.eq_sInf_eta_ge`, and order-theoretic essentiality `Order.SupInjectiveHull.injective_of_comp_etaSupHom_injective`.
- `SupHom.map_le_map_iff_of_injective`, `SupBotHom.map_le_map_iff_of_injective`, `Order.Coframe.extendSupBotHom`, `Order.Coframe.exists_supBotHom_comp_eq`, `CategoryTheory.IsEssentialMono`, `SemilatSupCat.mono_iff_injective`, `SemilatSupCat.instInjectiveOfCoframe`, `SemilatSupCat.isEssentialMono_eta`, `SemilatSupCat.exists_orderIso_of_isEssentialMono`: order-reflection of injective join homomorphisms, categorical injectivity of coframes, essentiality of the Bruns--Lakser hull embedding, and uniqueness of injective hulls in `SemilatSupCat`.
- `BoundedSublattice.closure`, `BoundedSublattice.exists_finset_subset_inf_eq_of_mem_closure`, `Order.isJoinSubfit_iff_of_orderEmbedding`, `Order.distribEnvelopeSublattice`, `Order.DistribEnvelope`, `Order.isJoinSubfit_distribEnvelope_iff`: bounded sublattice generation by finite meets in bounded distributive lattices, subfitness invariance along extensions, and equivalence of `PaperLib.Order.IsJoinSubfit` between `A` and `Order.DistribEnvelope A`.

**Literature-linked results**

- *theorem, exact match* — Injectivity of coframes in SemilatSupCat, essentiality and uniqueness of the Bruns-Lakser injective hull, and subfitness transfer to distributive envelopes. (6 declarations; Bruns & Lakser 1970; Horn & Kimura 1971)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [MacNeille 1937](https://doi.org/10.1090/s0002-9947-1937-1501929-x), *Partially Ordered Sets*; [Bruns & Lakser 1970](https://doi.org/10.4153/cmb-1970-023-6), *Injective Hulls of Semilattices*; [Horn & Kimura 1971](https://doi.org/10.1007/bf02944952), *The category of semilattices*


### Topped Antichains, Forbidden Join-Embeddings, and Lower Coverings

`PaperLib.Order.Semilattice.LowerCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Semilattice/LowerCovering.lean) · 44 public theorems · 9 definitions · 964 lines

This module develops topped antichain join-semilattices `Order.AntichainTop α` ($\mathcal{J}(\alpha) = \alpha \sqcup \{\mathbf{1}\}$), forbidden join-embeddings `Order.IsAntichainTopFree P n` ($\mathcal{J}(n)$-freeness), and ideal lower coverings `Order.IsLowerCovering x ℐ` (`Set.Iio x = ⋃ I ∈ ℐ, I`), proving:

1. Uniqueness up to `OrderIso` of `Order.AntichainTop (Fin n)` among $(n + 1)$-element join-semilattices of chain length at most $1$, and the $n$-tuple characterization of `Order.IsAntichainTopFree P n`.
2. Principality of upper-bounded ideals in lower-finite join-semilattices (`Order.Ideal.exists_eq_principal_of_bddAbove_of_finite_Iic`), the equivalence between $\mathcal{J}(n + 1)$-freeness and existence of lower coverings of size at most $n$ (`Order.isAntichainTopFree_succ_iff_exists_isLowerCovering`), the breadth bound `Order.IsAntichainTopFree.hasBreadthLE`, existence and uniqueness of the canonical least finite lower covering (`Order.existsUnique_least_finite_isLowerCovering`), and the product law `Order.IsAntichainTopFree.prod`.
3. Concrete `[Nontrivial]` witnesses on `ℚ` ($\mathcal{J}(2)$-free with zero lower covers) and `ModularM (Fin 3)` ($\mathcal{J}(4)$-free, not $\mathcal{J}(3)$-free, while having exact breadth $2$).

**Main declarations**

- `Order.AntichainTop`, `Order.AntichainTop.instDecidableEq`, `Order.AntichainTop.instPartialOrder`, `Order.AntichainTop.instOrderTop`, `Order.AntichainTop.instSemilatticeSup`, `Order.AntichainTop.card_eq_and_not_lt_lt_iff_nonempty_orderIso`: topped antichain join-semilattices $\mathcal{J}(\alpha)$ and uniqueness of $\mathcal{J}(n)$ up to `OrderIso`.
- `Order.IsAntichainTopFree`, `Order.IsAntichainTopFree.mono`, `OrderIso.isAntichainTopFree_iff`, `Order.IsAntichainTopFree.of_injective_supHom`, `Order.isAntichainTopFree_iff_forall_tuple`, `Order.isAntichainTopFree_zero_iff`, `Order.isAntichainTopFree_one_iff`, `Order.isAntichainTopFree_two_iff_isTotal`: $\mathcal{J}(n)$-free join-semilattices and their tuple and small-$n$ characterizations.
- `Order.IsLowerCovering`, `Order.Ideal.exists_eq_principal_of_bddAbove_of_finite_Iic`, `Order.IsLowerCovering.exists_eq_principal_of_finite_Iic`, `Order.isAntichainTopFree_succ_iff_exists_isLowerCovering`, `Order.IsAntichainTopFree.exists_fin_isLowerCovering`: lower coverings by ideals, lower-finite principality, and the equivalence with $\mathcal{J}(n + 1)$-freeness.
- `Order.IsAntichainTopFree.hasBreadthLE`, `Order.existsUnique_least_finite_isLowerCovering`, `Order.Ideal.prod`, `Order.IsAntichainTopFree.prod`: breadth upper bound, canonical least finite lower covering, and product preservation.
- `Order.isAntichainTopFree_rat_two`, `Order.not_covBy_rat`, `Order.isAntichainTopFree_modularM_fin_three_four`, `Order.not_isAntichainTopFree_modularM_fin_three_three`: concrete `[Nontrivial]` separation witnesses.

**Literature-linked results**

- *theorem, close match* — Equivalence between J(n+1)-freeness and bounded-size ideal lower coverings, breadth implication, uniqueness of minimal lower coverings, and J(n) uniqueness. (5 declarations; Freese, Jezek & Nation 1995; McKenzie 1972)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Freese, Jezek & Nation 1995](https://doi.org/10.1090/surv/042), *Free Lattices*; [McKenzie 1972](https://doi.org/10.1090/s0002-9947-1972-0313141-1), *Equational Bases and Nonmodular Lattice Varieties*


### Subfit Semigroups, Subfit Semilattices, Ideal Subfitness, and Yosida Frames

`PaperLib.Order.Semilattice.Subfit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Semilattice/Subfit.lean) · 96 public theorems · 20 definitions · 1,117 lines

This module develops Pierce's absorbing-element subfitness criterion for multiplicative magmas and commutative semigroups alongside its order-theoretic specializations to join-semilattices, meet-semilattices, principal intervals, order-ideal completions, and Yosida frames.

**Main declarations**

- `PaperLib.Semigroup.IsAbsorbingElem`, `PaperLib.Semigroup.IsSubfitWith`: two-sided absorbing elements and Pierce semigroup subfitness with respect to a distinguished element, uniqueness in magmas, existential separation, and `MulEquiv` invariance (`PaperLib.MulEquiv.isAbsorbingElem_iff`, `PaperLib.MulEquiv.isSubfitWith_iff`).
- `PaperLib.Order.SupSemigroup`, `PaperLib.Order.MeetSemigroup`: multiplicative semigroup and monoid views of `(A, ⊔)` and `(A, ⊓)` with absorbing top and bottom elements.
- `PaperLib.Order.IsJoinSubfit`, `PaperLib.Order.IsMeetSubfit`: join-subfit and meet-subfit semilattice typeclasses, Pierce characterizations (`PaperLib.Order.isSubfitWith_top_supSemigroup_iff`, `PaperLib.Order.isSubfitWith_bot_meetSemigroup_iff`), order duality, `OrderIso` transfer (`PaperLib.OrderIso.isJoinSubfit_iff`, `PaperLib.OrderIso.isMeetSubfit_iff`), frame bridge `PaperLib.Order.isSubfitFrame_iff_isJoinSubfit`, Boolean algebra instances, and `Fin 3` counterexamples.
- `PaperLib.Order.IsJoinSubfitElem`, `PaperLib.Order.IsMeetSubfitElem`: join-subfit and meet-subfit elements via principal intervals `Set.Iic a` and `Set.Ici a`, interval-free characterizations, boundary laws, duality, and `OrderIso` invariance (`PaperLib.OrderIso.isJoinSubfitElem_iff`, `PaperLib.OrderIso.isMeetSubfitElem_iff`).
- `PaperLib.Order.IsIdeallySubfit`, `PaperLib.Order.IsYosidaFrame`: ideal subfitness of join-semilattices with `⊥` and Yosida frames, bounded equivalence `PaperLib.Order.isIdeallySubfit_iff_isJoinSubfit`, `OrderIso` invariance (`PaperLib.OrderIso.isIdeallySubfit_iff`, `PaperLib.OrderIso.isYosidaFrame_iff`, `PaperLib.IsCompactElement.map_orderIso`), compact algebraic, coherent, and ideal frame characterizations (`PaperLib.Order.isYosidaFrame_iff_isJoinSubfit_compactElements_of_isCompactElement_top`, `PaperLib.Order.isYosidaFrame_iff_isJoinSubfit_compactElements`, `PaperLib.Order.Ideal.isYosidaFrame_iff_isJoinSubfit`), regularity bridge `PaperLib.Order.IsRegularFrame.isYosidaFrame` yielding `PaperLib.Order.instIsYosidaFrameSet`, and `Fin 3` counterexample `PaperLib.Order.not_isYosidaFrame_fin_three`.

**Literature-linked results**

- *theorem, close match* — Equivalence of join-subfitness with Isbell's frame subfitness and regularity/Yosida implications. (4 declarations; Isbell 1972)
- *theorem, exact match* — Yosida frame characterization via subfitness of compact elements and Pierce semigroup equivalence. (5 declarations; Martínez & Zenk 2005)

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Johnstone 1982, *Stone Spaces*; [Isbell 1972](https://doi.org/10.7146/math.scand.a-11409), *Atomless Parts of Spaces.*; [Martínez & Zenk 2005](https://doi.org/10.1016/j.jpaa.2005.05.010), *Yosida frames*


