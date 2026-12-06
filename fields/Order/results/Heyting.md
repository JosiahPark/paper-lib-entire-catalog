# Heyting

Area `PaperLib.Order.Heyting` of DeepMind's PaperLib: 20 modules, 1,265 public theorems, 301 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Brouwerian` | 65 | Brouwerian Lattices and Pseudocomplemented Semilattices |
| `DeMorganHeyting/Basic` | 28 | De Morgan Heyting Algebras and Infinite Distributivity |
| `DeMorganHeyting/Models` | 19 | Finite Separating Models of Complete De Morgan Heyting Algebras |
| `EsakiaDuality` | 58 | Esakia Spaces, Bounded p-Morphisms, Heyting Algebra Duality, and Rooted Cones |
| `HilbertAlgebra` | 130 | Hilbert Algebras, Brouwerian Semilattices, Deductive Filters, and Algebraic Signatures |
| `PosetComb` | 81 | Finite Poset Depth, Stack-Depth, Boolean Sums, and Combs |
| `PseudocomplementedPoset` | 35 | Distributive Posets, Pseudocomplemented Posets, and Stone Posets |
| `RefutationFiltration` | 50 | Survival Valuations, Exact Refutation Filtrations, and Hilbert Axiom Exclusion |
| `RegularSubalgebra` | 104 | Heyting Subalgebras, Regular Functoriality, and Regular Generation |
| `RiegerNishimura` | 48 | The Rieger–Nishimura Sequence, Ladder Posets, and Jankov Characteristic Terms |
| `SectionalPseudocomplement` | 49 | Relatively and Sectionally Pseudocomplemented Posets |
| `SemiHeyting/Basic` | 90 | Semi-Heyting Algebras and Dually Hemimorphic Semi-Heyting Algebras |
| `SemiHeyting/Category` | 55 | Categories of Semi-Heyting Algebras and Dually Hemimorphic Semi-Heyting Algebras |
| `SemiHeyting/Pseudocomplement` | 30 | Pseudocomplemented Lattices and Dense Elements |
| `SemiHeyting/PseudocomplementedPoset` | 33 | Pseudocomplemented Posets |
| `Semilattice` | 81 | Heyting Semilattices, Implicative Ideals, Continuous Morphisms, and Nuclear Ranges |
| `StageHierarchy` | 49 | Complement Deductive Stability and Well-Founded Transfinite Stage Hierarchies |
| `Subdirect` | 74 | Order Filter Quotients and Subdirect Representation of Heyting Algebras |
| `Subresiduated` | 66 | Subresiduated Lattices |
| `Term` | 120 | Heyting Homomorphisms, Implicative Filters, Oprema, Terms, and Local Finiteness |

### Brouwerian Lattices and Pseudocomplemented Semilattices

`PaperLib.Order.Heyting.Brouwerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/Brouwerian.lean) · 65 public theorems · 8 definitions · 637 lines

This module develops unbundled `Prop`-class formulations of pseudocomplemented meet-semilattices (`IsPseudocomplemented`) and Brouwerian/Heyting bounded lattices (`IsHeytingLattice`), avoiding data-carrying typeclass diamonds on existing `Lattice`/`BoundedOrder` structures while recovering the full Heyting calculus (`pseudocompl`, `heytingImp`), distributivity, definitional-order coherence with Mathlib's `HeytingAlgebra` (`IsHeytingLattice.toHeytingAlgebra`, `isHeytingLattice_iff_exists_heytingAlgebra`), order-isomorphism invariance, product/function-space closure, and separating positive and negative witnesses.

**Main declarations**

- `IsPseudocomplemented`, `isPseudocomplemented_iff`, `pseudocompl`, `pseudocompl_def`, `le_pseudocompl_iff`, `eq_pseudocompl_iff`, `pseudocompl_unique`, `inf_pseudocompl_eq_bot`, `pseudocompl_inf_eq_bot`, `pseudocompl_anti`, `le_pseudocompl_pseudocompl`, `pseudocompl_bot`, `pseudocompl_top`, `pseudocompl_sup`, `OrderIso.isPseudocomplemented`, `OrderIso.isPseudocomplemented_iff`, `OrderIso.map_pseudocompl`, `Prod.instIsPseudocomplemented`, `Pi.instIsPseudocomplemented`: unbundled pseudocomplemented meet-semilattice calculus and closure.
- `IsHeytingLattice`, `isHeytingLattice_iff`, `heytingImp`, `heytingImp_def`, `le_heytingImp_iff`, `eq_heytingImp_iff`, `heytingImp_unique`, `heytingImp_inf_le`, `inf_heytingImp_le`, `heytingImp_mono_right`, `heytingImp_anti_left`, `heytingImp_bot_eq_pseudocompl`, `IsHeytingLattice.toIsPseudocomplemented`: unbundled Heyting lattice calculus and induced pseudocomplementation.
- `IsHeytingLattice.isDistribLattice`, `IsHeytingLattice.toDistribLattice`, `IsHeytingLattice.toHeytingAlgebra`, `HeytingAlgebra.toIsHeytingLattice`, `isHeytingLattice_iff_exists_heytingAlgebra`, `isHeytingLattice_iff_exists_heytingAlgebra_eq_lattice`, `OrderIso.isHeytingLattice`, `OrderIso.isHeytingLattice_iff`, `OrderIso.map_heytingImp`, `Prod.instIsHeytingLattice`, `Pi.instIsHeytingLattice`: distributivity, `HeytingAlgebra` characterization, and closure.
- `Order.fin3_isHeytingLattice`, `Order.fin3_isPseudocomplemented`, `Order.fin3_not_isCompl_one`, `Order.fin3_not_complementedLattice`, `Order.fin3_pseudocompl_one`, `Order.FiniteOrUniv`, `Order.FiniteOrUniv.not_exists_pseudocompl_singleton_zero`, `Order.not_isPseudocomplemented_finiteOrUniv`, `Order.not_isHeytingLattice_finiteOrUniv`: positive non-Boolean witness on `Fin 3` and negative bounded distributive lattice witness on `{S : Set ℕ // S.Finite ∨ S = Set.univ}`.

**Literature-linked results**

- *theorem, exact match* — Pseudocomplemented meet-semilattices, Glivenko's double-pseudocomplement meet law, and De Morgan's law for joins. (7 declarations; Frink 1962)

**Sources**: [Frink 1962](https://doi.org/10.1215/s0012-7094-62-02951-4), *Pseudo-complements in semi-lattices*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### De Morgan Heyting Algebras and Infinite Distributivity

`PaperLib.Order.Heyting.DeMorganHeyting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/DeMorganHeyting/Basic.lean) · 28 public theorems · 7 definitions · 414 lines

This module defines De Morgan Heyting algebras (`PaperLib.DeMorganHeytingAlgebra`) and complete De Morgan Heyting algebras (`PaperLib.CompleteDeMorganHeytingAlgebra`) on top of `HeytingAlgebra`, `Order.Frame`, and `InvolutionLattice.DeMorganAlgebra`, and develops:

1. **Axioms and JID/MID equivalence**: equivalence between the join-infinite distributive law (JID) and frame/Heyting structure on a complete lattice (`PaperLib.Order.jid_iff_exists_frame`), arbitrary supremum/infimum De Morgan laws (`PaperLib.InvolutionLattice.inv_sSup`, `PaperLib.InvolutionLattice.inv_sInf`, `PaperLib.InvolutionLattice.inv_iSup`, `PaperLib.InvolutionLattice.inv_iInf`), and automatic verification of the meet-infinite distributive law (MID) (`PaperLib.CompleteDeMorganHeytingAlgebra.sup_sInf_eq`, `PaperLib.CompleteDeMorganHeytingAlgebra.sup_iInf_eq`) and coframe/complete-distributive structure.
2. **Canonical constructions**: Boolean algebras and complete Boolean algebras (`PaperLib.BooleanAlgebra.toDeMorganHeytingAlgebra`, `PaperLib.CompleteBooleanAlgebra.toCompleteDeMorganHeytingAlgebra`), binary products (`PaperLib.Prod.instDeMorganHeytingAlgebra`, `PaperLib.Prod.instCompleteDeMorganHeytingAlgebra`), and pointwise indexed function algebras (`PaperLib.Pi.instDeMorganHeytingAlgebra`, `PaperLib.Pi.instCompleteDeMorganHeytingAlgebra`).
3. **De Morgan implication**: the unary-involution implication `PaperLib.InvolutionLattice.deMorganImp` ($a \to b := a' \vee b$), its boundary and monotonicity laws, and its coincidence with Heyting implication on Boolean algebras (`PaperLib.InvolutionLattice.deMorganImp_eq_himp_of_boolean`).

**Main declarations**

- `PaperLib.DeMorganHeytingAlgebra`, `PaperLib.CompleteDeMorganHeytingAlgebra`, `PaperLib.CompleteDeMorganHeytingAlgebra.ofMinimalAxioms`, `PaperLib.CompleteDeMorganHeytingAlgebra.ofFrame`: typeclasses and constructors for De Morgan Heyting algebras and complete De Morgan Heyting algebras.
- `PaperLib.Order.jid_iff_exists_frame`, `PaperLib.InvolutionLattice.inv_sSup`, `PaperLib.InvolutionLattice.inv_sInf`, `PaperLib.InvolutionLattice.inv_iSup`, `PaperLib.InvolutionLattice.inv_iInf`, `PaperLib.CompleteDeMorganHeytingAlgebra.sup_sInf_eq`, `PaperLib.CompleteDeMorganHeytingAlgebra.sInf_sup_eq`, `PaperLib.CompleteDeMorganHeytingAlgebra.sup_iInf_eq`, `PaperLib.CompleteDeMorganHeytingAlgebra.iInf_sup_eq`, `PaperLib.CompleteDeMorganHeytingAlgebra.coframeMinimalAxioms`, `PaperLib.CompleteDeMorganHeytingAlgebra.toCoframe`, `PaperLib.CompleteDeMorganHeytingAlgebra.toCompleteDistribLattice`: JID equivalence, infinitary De Morgan laws, MID identities, and coframe/complete-distributive bridges.
- `PaperLib.BooleanAlgebra.toDeMorganHeytingAlgebra`, `PaperLib.CompleteBooleanAlgebra.toCompleteDeMorganHeytingAlgebra`, `PaperLib.Prod.instDeMorganHeytingAlgebra`, `PaperLib.Prod.instCompleteDeMorganHeytingAlgebra`, `PaperLib.Pi.instDeMorganHeytingAlgebra`, `PaperLib.Pi.instCompleteDeMorganHeytingAlgebra`: standard algebraic and pointwise function instances.
- `PaperLib.InvolutionLattice.deMorganImp`: De Morgan implication $a' \vee b$ and its calculus.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Monteiro 1980](https://openalex.org/W2284627727), *Sur les algèbres de Heyting symétriques*; [Sankappanavar 1985](https://doi.org/10.2140/pjm.1985.117.405), *Heyting algebras with dual pseudocomplementation*


### Finite Separating Models of Complete De Morgan Heyting Algebras

`PaperLib.Order.Heyting.DeMorganHeyting.Models` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/DeMorganHeyting/Models.lean) · 19 public theorems · 2 definitions · 210 lines

This module equips the four-element De Morgan diamond `DeMorganDiamond` ($\mathcal{L}_2^2$) and the three-element Kleene chain `KleeneThreeChain` ($\mathcal{L}_3$) with canonical `PaperLib.CompleteDeMorganHeytingAlgebra` instances, and establishes the separation theorems contrasting De Morgan implication (`PaperLib.InvolutionLattice.deMorganImp`, $a \to b := a' \vee b$) with Heyting implication (`⇨`):

1. **Four-element De Morgan diamond (`DeMorganDiamond`)**: computable `Fintype`, `HeytingAlgebra`, and noncomputable `PaperLib.CompleteDeMorganHeytingAlgebra` instances, along with canonical incomparable atoms `PaperLib.DeMorganDiamond.atomA` and `PaperLib.DeMorganDiamond.atomB`, proving that `deMorganImp` fails to form a residuated lattice with meet (`PaperLib.DeMorganDiamond.not_residuated_deMorganImp`).
2. **Three-element Kleene chain (`KleeneThreeChain`)**: `PaperLib.CompleteDeMorganHeytingAlgebra` instance with computable linear-order Heyting implication, witnessing that `deMorganImp` and `⇨` are pointwise incomparable (`PaperLib.KleeneThreeChain.deMorganImp_mid_lt_himp_mid` and `PaperLib.KleeneThreeChain.himp_mid_bot_lt_deMorganImp_mid_bot`).
3. **Non-vacuity and separation witnesses**: existence of nontrivial non-Boolean complete De Morgan Heyting algebras (`PaperLib.CompleteDeMorganHeytingAlgebra.exists_nonBoolean`), non-residuated De Morgan implication witnesses (`PaperLib.DeMorganHeytingAlgebra.exists_not_residuated_deMorganImp`), and implication-incomparability witnesses (`PaperLib.DeMorganHeytingAlgebra.exists_himp_incomparable_deMorganImp`).

**Main declarations**

- `PaperLib.DeMorganDiamond.instFintype`, `PaperLib.DeMorganDiamond.instHeytingAlgebra`, `PaperLib.DeMorganDiamond.instCompleteDeMorganHeytingAlgebra`, `PaperLib.DeMorganDiamond.atomA`, `PaperLib.DeMorganDiamond.atomB`: finite complete De Morgan Heyting algebra structure on $\mathcal{L}_2^2$.
- `PaperLib.KleeneThreeChain.instCompleteDeMorganHeytingAlgebra`: finite complete De Morgan Heyting algebra structure on $\mathcal{L}_3$.
- `PaperLib.DeMorganDiamond.not_residuated_deMorganImp`, `PaperLib.KleeneThreeChain.deMorganImp_mid_lt_himp_mid`, `PaperLib.KleeneThreeChain.himp_mid_bot_lt_deMorganImp_mid_bot`, `PaperLib.CompleteDeMorganHeytingAlgebra.exists_nonBoolean`, `PaperLib.DeMorganHeytingAlgebra.exists_not_residuated_deMorganImp`, `PaperLib.DeMorganHeytingAlgebra.exists_himp_incomparable_deMorganImp`: separating theorems for non-Boolean complete De Morgan Heyting algebras and De Morgan implication.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Monteiro 1980](https://openalex.org/W2284627727), *Sur les algèbres de Heyting symétriques*


### Esakia Spaces, Bounded p-Morphisms, Heyting Algebra Duality, and Rooted Cones

`PaperLib.Order.Heyting.EsakiaDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/EsakiaDuality.lean) · 58 public theorems · 12 definitions · 882 lines

This module develops topological characterizations of compact Esakia spaces, converse Priestley implication characterizations, explicit bounded p-morphism bridges, categorical and Stone–Boolean duality, rooted Esakia cones, and finite Birkhoff–Esakia poset duality inside `namespace PaperLib.Order.Heyting`, extending `PaperLib.Logic.NonClassical.EsakiaCategory` and `PaperLib.Order.BooleanAlgebra.StoneDuality`.

**Main definitions**

- `PaperLib.Order.Heyting.IsEsakiaSpace`: predicate characterizing compact Priestley spaces in which the downward closure of every clopen set is clopen.
- `PaperLib.Order.Heyting.booleanEsakiaClopensIso`: Stone–Boolean representation `B ≃o TopologicalSpace.Clopens (HeytingSpectrum B)` recovered via Esakia duality.
- `PaperLib.Order.Heyting.IsBoundedPMorphism`: upper-cone-image characterization `f '' Set.Ici x = Set.Ici (f x)` of bounded p-morphisms between preorders.
- `PaperLib.Order.Heyting.esakiaHomEquivContinuousBoundedPMorphism`, `PaperLib.Order.Heyting.heytingHomEquivContinuousBoundedPMorphism`, `PaperLib.Order.Heyting.heytingHomEquivSpectrumBoundedPMorphism`: explicit bijections between `EsakiaHom`, `HeytingHom`, and continuous bounded p-morphisms.
- `PaperLib.Order.Heyting.IsRootedEsakiaCone`: compact Esakia spaces possessing an isolated least element.
- `PaperLib.Order.Heyting.finitePosetClopenUpperSetOrderIso`, `PaperLib.Order.Heyting.finiteHeytingUpperSetOrderIso`, `PaperLib.Order.Heyting.finitePosetSpectrumUpperSetOrderIso`: finite Birkhoff–Esakia poset duality isomorphisms `ClopenUpperSet X ≃o OrderDual (UpperSet X)`, `H ≃o OrderDual (UpperSet (HeytingSpectrum H))`, and `P ≃o HeytingSpectrum (OrderDual (UpperSet P))`.

**Main results**

- `PaperLib.Order.Heyting.isClosed_le_of_priestley`, `PaperLib.Order.Heyting.isClosed_lowerClosure_of_isClosed_priestley`, `PaperLib.Order.Heyting.isClosed_upperClosure_of_isClosed_priestley`: closedness of the order relation and of downward/upward closures of closed sets in compact Priestley spaces.
- `PaperLib.Order.Heyting.isTopologicalBasis_clopen_of_priestley`, `PaperLib.Order.Heyting.isEsakiaSpace_iff_priestley_isOpen_lowerClosure_of_isOpen`: clopen basis theorem and Esakia's open-downward-closure characterization.
- `PaperLib.Order.Heyting.esakiaDuality_clopenUpset_isHeytingAlgebra`, `PaperLib.Order.Heyting.isEsakiaSpace_iff_clopenUpperSet_closed_under_himp`, `PaperLib.Order.Heyting.isEsakiaSpace_iff_clopenUpperSet_himp_set_isClopen`: clopen upper-set Heyting representation and converse Priestley characterizations via `U ⇨ V`.
- `PaperLib.Order.Heyting.esakia_discrete_iff_boolean_clopenUpset`, `PaperLib.Order.Heyting.heytingSpectrum_discrete_iff_complemented`, `PaperLib.Order.Heyting.esakia_discrete_stoneClopensIso`: Stone–Boolean recovery from Esakia duality when the spectrum order is discrete.
- `PaperLib.Order.Heyting.comap_lifts_to_heytingHom_iff_isBoundedPMorphism`, `PaperLib.Order.Heyting.heytingHom_iff_esakiaBoundedPMorphism_dual`: morphism-level and categorical contravariant duality `HeytAlg.{u}ᵒᵖ ≌ EsakiaCat.{u}`.
- `PaperLib.Order.Heyting.isSubdirectlyIrreducible_clopenUpperSet_iff_rooted_esakia`, `PaperLib.Order.Heyting.isSubdirectlyIrreducible_heyting_iff_rooted_esakia`, `PaperLib.Order.Heyting.exists_rooted_isEsakiaSpace_not_isRootedEsakiaCone`: subdirect irreducibility duality for rooted Esakia cones and sharpness counterexample.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*


### Hilbert Algebras, Brouwerian Semilattices, Deductive Filters, and Algebraic Signatures

`PaperLib.Order.Heyting.HilbertAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/HilbertAlgebra.lean) · 130 public theorems · 55 definitions · 1,476 lines

This module develops the universe-polymorphic theory of **Hilbert algebras** (implicative subreducts $(A, \Rightarrow, \top)$ of Heyting algebras, Diego 1966) and **Brouwerian semilattices** (meet-semilattices with relative pseudocomplementation $(B, \sqcap, \Rightarrow, \top)$, Monteiro 1955 and Köhler 1981), their deductive filters, quotient Hilbert algebras, and congruence lattice isomorphisms, together with their canonical first-order algebraic signatures in `FirstOrder.Language`.

**Main declarations**

- `Order.HilbertAlgebra`, `Order.HilbertAlgebra.ext`: Equational typeclass `(H1)–(H4)` and implication-only extensionality; calculus (`himp_top`, `himp_idem_left`, `himp_self_right`, `eq_of_himp_eq_top`, `himp_himp_of_himp_eq_top`, `himp_left_comm`, `hilbertLe`, `toPartialOrder`, `toOrderTop`, `foldr_himp_eq_of_forall_mem_iff`, `foldr_himp_perm`).
- `Order.BrouwerianSemilattice`, `Order.BrouwerianSemilattice.ext`: Relative pseudocomplemented meet-semilattices, equational constructors `ofEquational` and `ofInfDistrib`, identities `inf_himp_eq_inf`, `inf_himp`, `himp_inf_distrib`, `le_iff_himp_eq_top`, and subreduct bridges `toHilbertAlgebra` and `ofGeneralizedHeytingAlgebra`.
- `Order.HilbertFilter`, `Order.HilbertCongruence`: Bundled deductive filters (`SetLike`, `CompleteLattice`), `principal`, algebraic deduction theorem (`mem_sup_principal`, `mem_closure_iff`), `orderIsoPFilter`, quotient Hilbert algebras, and `congruenceOrderIso`.
- `FirstOrder.Language`: Algebraic signatures `hilbertLanguage`, `hilbertZeroLanguage`, `brouwerianLanguage`, `brouwerianZeroLanguage` (`IsAlgebraic`), syntactic term constructors and `@[simp]` `Term.realize` lemmas, two-way equational structure bridges, congruence transport (`hilbertFilterOrderIsoCongruence`, `brouwerianFilterOrderIsoCongruence`), and finite witnesses (`Bool`, `Fin 3`, and `Order.ThreeVHilbert`).

**Literature-linked results**

- *theorem, exact match* — Diego's equational theory of Hilbert algebras (implicational subreducts of Heyting algebras), deductive filters, quotient Hilbert algebras, and the filter–congruence lattice isomorphism. (7 declarations; Diego 1966)
- *theorem, exact match* — Brouwerian semilattices, bridges to Hilbert and generalized Heyting algebras, and the deductive-filter/congruence lattice isomorphism. (5 declarations; Köhler 1981)

**Sources**: [Diego 1966](https://openalex.org/W7024867260), *Sur les algèbres de Hilbert*; [Köhler 1981](https://doi.org/10.2307/1998339), *Brouwerian Semilattices*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The Mathematics of Metamathematics*


### Finite Poset Depth, Stack-Depth, Boolean Sums, and Combs

`PaperLib.Order.Heyting.PosetComb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/PosetComb.lean) · 81 public theorems · 20 definitions · 816 lines

Finite poset depth invariants (`Order.IsUpperChain`, `Order.HasBoundedAntichainWidth`, `Order.posetPointDepth`, `Order.posetDepth`) bridged to `Set.chainHeight` (`Order.posetPointDepth_cast_eq_chainHeight`, `Order.posetDepth_cast_eq_chainHeight`), antichain depth layers (`Order.depthLayer`, `Order.layerCard`), $k$-stacks and stack-depth (`Order.HasKStack`, `Order.stackDepth`), Boolean sums (`Order.IsBooleanSum`), and standard/broken combs (`Order.CombPoset`, `Order.IsBrokenComb`, `Order.IsBrokenCombRelation`, `Order.BrokenCombPoset`, `Order.CombPoset.orderIsoBrokenCombPoset`), with nontrivial separation witnesses.

**Main declarations**

- `Order.IsUpperChain`, `Order.HasBoundedAntichainWidth`, `StrictMono.card_le_fintype_card`, `Order.posetPointDepth`, `Order.posetDepth`, `Order.posetPointDepth_cast_eq_chainHeight`, `Order.posetDepth_cast_eq_chainHeight`: upper chains, width bounds, finite poset depths, and canonical bridges to `Set.chainHeight`.
- `Order.depthLayer`, `Order.layerCard`, `Order.HasKStack`, `Order.stackDepth`, `Order.sum_layerCard_eq_card`, `Order.card_le_of_bounded_width_and_stack`, `Order.stack_or_comb_quantitative_dichotomy`: depth layers, stack-depth, and stack bounds.
- `Order.IsBooleanSum`: Boolean sum decompositions of preorders along a linear order.
- `Order.CombPoset`, `Order.IsBrokenComb`, `Order.IsBrokenCombRelation`, `Order.BrokenCombPoset`, `Order.isBrokenCombRelation_eq`, `Order.instFactIsBrokenCombRelationEq`, `Order.CombPoset.orderIsoBrokenCombPoset`: standard combs, embedded broken combs, abstract broken comb partial orders, and the canonical order isomorphism `CombPoset n ≃o BrokenCombPoset n (· = ·)`.

**Sources**: [Bezhanishvili & Grigolia 2005](https://doi.org/10.1007/s00012-005-1958-5), *Locally finite varieties of Heyting algebras*; [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*; [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*


### Distributive Posets, Pseudocomplemented Posets, and Stone Posets

`PaperLib.Order.Heyting.PseudocomplementedPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/PseudocomplementedPoset.lean) · 35 public theorems · 7 definitions · 476 lines

Order-theoretic theory of Larmerová–Rachůnek distributive posets and unary pseudocomplemented and Stone posets (Frink, 1962; Venkatanarasimhan, 1971; Niederle, 2001) without assuming binary joins or meets.

**Main declarations**

- `Order.IsDistribPoset`, `Order.isDistribPoset_def`, `Order.isDistribPoset_iff`, `Order.isDistribPoset_iff_lowerBounds`, `Order.IsDistribPoset.orderDual`, `Order.isDistribPoset_orderDual_iff`, `Order.isDistribPoset_of_distribLattice`: Larmerová–Rachůnek distributivity, dual lower-cone characterization, self-duality, and the `DistribLattice` bridge.
- `Order.ModularDiamondPoset`, `Order.not_isDistribPoset_modularDiamondPoset`: five-element modular diamond witness failing `Order.IsDistribPoset`.
- `Order.IsPseudocomplementedQuadruple`, `Order.IsStoneQuadruple`, `Order.IsPseudocomplementedPoset`, `Order.IsStonePoset`, `Order.isPseudocomplementedQuadruple_iff_three`, `Order.isPseudocomplementedPoset_iff_two`, `Order.lowerBounds_pair_eq_singleton_bot_iff_isGLB`, `Order.isPseudocomplementedPoset_iff_of_isDistribPoset`, `Order.isPseudocomplementedPoset_compl`, `Order.isStonePoset_compl`: unary pseudocomplemented and Stone posets, characterizations, directedness/antitonicity, and triple-star laws, distributive cone characterization, and Heyting/Boolean algebra bridges.

**Literature-linked results**

- *theorem, exact match* — Pseudocomplemented and Stone ordered sets and cone characterizations in distributive posets. (4 declarations; Niederle 2001)

**Sources**: [Larmerová & Rachůnek 1988](https://openalex.org/W2610241812), *Translations of distributive and modular ordered sets*; [Venkatanarasimhan 1971](https://doi.org/10.1090/s0002-9939-1971-0272687-x), *Pseudo-Complements in Posets*; [Niederle 2001](https://doi.org/10.1023/a:1011941926286), *On Pseudocomplemented and Stone Ordered Sets*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Survival Valuations, Exact Refutation Filtrations, and Hilbert Axiom Exclusion

`PaperLib.Order.Heyting.RefutationFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/RefutationFiltration.lean) · 50 public theorems · 5 definitions · 541 lines

Kripke-style survival valuations (`Order.survivalValuation`) and exact refutation filtrations (`Order.IsExactRefutationFiltration`) along preorders into `OrderDual (UpperSet Pᵒᵈ)`, with operation preservation, Modus Ponens on `Order.validComplement`, commutation with `HeytingAlgebra.Term.evalSyntax`, bundled `HeytingHom`s, exclusion of upset tautologies and intuitionistic Hilbert axiom schemes from $\bigcup_{p \in P} F(p)$, and canonical representation (`Order.canonicalRefutationFiltration`) with nontrivial $\mathbb{N}$-indexed separation witnesses.

**Main declarations**

- `Order.survivalValuation`, `Order.IsExactRefutationFiltration`, `Order.IsExactRefutationFiltration.survivalValuationHeytingHom`: survival valuations, exact refutation filtrations, syntactic term commutation, and bundled Heyting homomorphisms.
- `Order.IsExactRefutationFiltration.evalSyntax_notMem_iUnion_of_tautology`, `Order.IsExactRefutationFiltration.term_eval_notMem_iUnion_of_tautology`: tautology and Hilbert axiom scheme exclusion from $\bigcup_{p \in P} F(p)$.
- `Order.canonicalRefutationFiltration`, `Order.isExactRefutationFiltration_canonical`, `Order.natInitialSegmentUpset`, `Order.canonicalRefutationFiltration_nat_strictMono`: canonical upset representation and nontrivial $\mathbb{N}$-indexed witnesses.

**Literature-linked results**

- *theorem, close match* — Kripke upset valuations into complete Heyting algebras of downward-closed sets, Heyting homomorphism representation, and exclusion of intuitionistic tautologies and Hilbert axioms. (8 declarations; Chagrov & Zakharyaschev 1997)
- *theorem, broader than source* — Soundness of intuitionistic Hilbert axiom schemes under Kripke/Heyting upset valuations. (2 declarations; Troelstra & van Dalen 1988)

**Sources**: [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*; [Troelstra & van Dalen 1988](https://doi.org/10.1016/s0049-237x(09)x7019-9), *Constructivism in Mathematics - An Introduction*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The Mathematics of Metamathematics*


### Heyting Subalgebras, Regular Functoriality, and Regular Generation

`PaperLib.Order.Heyting.RegularSubalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/RegularSubalgebra.lean) · 104 public theorems · 16 definitions · 729 lines

Bundled Heyting subalgebras (`HeytingSubalgebra`, extending Mathlib's `Sublattice`), their complete lattice structure, canonical bridges (`HeytingSubalgebra.toSublattice`, `HeytingSubalgebra.copy`, `HeytingSubalgebra.inclusion`, `BooleanSubalgebra.toHeytingSubalgebra`), Galois insertion of subalgebra closure (`HeytingSubalgebra.closure`), image/preimage functoriality along Heyting homomorphisms, covariant Boolean functoriality of regular elements (`Heyting.Regular.map`), and regularly generated Heyting algebras (`Heyting.IsRegularlyGenerated`).

**Main declarations**

- `IsHeytingSubalgebra`, `HeytingSubalgebra`: predicate and `SetLike` bundled Heyting subalgebras extending `Sublattice`, inheriting `HeytingAlgebra` with injective inclusions `HeytingSubalgebra.subtype` and `HeytingSubalgebra.inclusion`, `HeytingSubalgebra.copy`, and the forgetful embedding `BooleanSubalgebra.toHeytingSubalgebra`.
- `HeytingSubalgebra.closure`, `HeytingSubalgebra.gi`, `HeytingSubalgebra.closure_induction`: generated Heyting subalgebra, Galois insertion into `Set A`, and structural induction.
- `HeytingSubalgebra.comap`, `HeytingSubalgebra.map`, `HeytingHom.range`, `HeytingHom.rangeRestrict`: preimage, direct image, `HeytingSubalgebra.gc_map_comap`, `HeytingSubalgebra.map_closure`, and range corestriction.
- `Heyting.isRegular_iff_exists_compl`, `HeytingHomClass.map_compl_compl`, `Heyting.IsRegular.map`, `Heyting.Regular.map`: characterization and covariant Boolean functoriality of Heyting-regular elements under `HeytingHom`.
- `HeytingSubalgebra.regularClosure`, `Heyting.IsRegularlyGenerated`: regular closure and regular generation, quotient/isomorphism preservation, `Heyting.isRegularlyGenerated_regularClosure`, and `[Nontrivial]` witnesses on `Bool` and `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Heyting subalgebras, Glivenko regularization onto Boolean algebras of regular elements, covariant Boolean functoriality, and regularly generated Heyting algebras. (9 declarations; Rasiowa & Sikorski 1963)

**Sources**: [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The Mathematics of Metamathematics*; [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*


### The Rieger–Nishimura Sequence, Ladder Posets, and Jankov Characteristic Terms

`PaperLib.Order.Heyting.RiegerNishimura` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/RiegerNishimura.lean) · 48 public theorems · 19 definitions · 533 lines

This module formalizes the Rieger–Nishimura sequence and syntactic Rieger–Nishimura terms (`HeytingAlgebra.riegerNishimuraSeq`, `HeytingAlgebra.Term.riegerNishimuraTerm`), the infinite Rieger–Nishimura ladder (`Order.LadderPoset`) and finite Rieger–Nishimura upsets (`Order.RnPoset`, `Order.RnStarPoset`) with their step-by-step order retractions (`Order.rnRetract`), the proof that `OrderDual (UpperSet Order.LadderPoset)` is not locally finite (`Order.LadderPoset.not_isLocallyFinite_orderDual_upperSet`), and Jankov's diagram and characteristic term theorem (`HeytingAlgebra.jankovDiagram`, `HeytingAlgebra.jankovTerm`) for finite subdirectly irreducible Heyting algebras.

**Main declarations**

- `HeytingAlgebra.riegerNishimuraSeq`, `HeytingAlgebra.Term.riegerNishimuraTerm`: algebraic and syntactic Rieger–Nishimura sequences in one generator, monotonicity, homomorphism preservation, and collapse at $n \ge 1$ in Boolean algebras.
- `Order.rnLe`, `Order.RnPoset`, `Order.RnStarPoset`, `Order.rnRetract`: the Rieger–Nishimura partial order on $\mathbb{N}$, finite upsets $P_m$ and $P_n^*$, and surjective order retractions $r_m : P_{m+1} \to_o P_m$.
- `Order.LadderPoset`, `Order.LadderPoset.generator`, `Order.LadderPoset.mem_ofDual_riegerNishimuraSeq_generator_iff`, `Order.LadderPoset.riegerNishimuraSeq_generator_injective`, `Order.LadderPoset.not_isLocallyFinite_orderDual_upperSet`: the infinite Rieger–Nishimura ladder and injectivity of the $1$-generator Rieger–Nishimura sequence, refuting local finiteness.
- `HeytingAlgebra.jankovDiagram`, `HeytingAlgebra.jankovTerm`, `HeytingAlgebra.eval_jankovDiagram_eq_top_iff_isHeytingHom`, `HeytingAlgebra.exists_injective_isHeytingHom_iff_exists_eval_jankovDiagram`, `HeytingAlgebra.not_forall_eval_jankovTerm_eq_top_of_injective_isHeytingHom`, `HeytingAlgebra.not_le_of_eval_jankovTerm_lt_top`: Jankov diagrams, characteristic terms, and subalgebra embedding characterizations.

**Literature-linked results**

- *theorem, exact match* — The Rieger–Nishimura sequence and ladder poset, refuting local finiteness of the 1-generated free Heyting algebra. (9 declarations; Nishimura 1960)
- *theorem, exact match* — Jankov's diagram and characteristic term theorem for finite subdirectly irreducible Heyting algebras. (5 declarations; Jankov 1969)

**Sources**: [Nishimura 1960](https://doi.org/10.2307/2963526), *On formulas of one variable in intuitionistic propositional calculus*; [Jankov 1969](https://doi.org/10.1070/im1969v003n01abeh000744), *Conjunctively indecomposable formulas in propositional calculi*; [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*


### Relatively and Sectionally Pseudocomplemented Posets

`PaperLib.Order.Heyting.SectionalPseudocomplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/SectionalPseudocomplement.lean) · 49 public theorems · 6 definitions · 598 lines

Order-theoretic theory of relatively pseudocomplemented posets (Rudeanu, 1985; Chajda and Länger,

**Main definitions**

- `Order.IsRelPseudocomplementedQuadruple`, `Order.IsRelPseudocomplementedPoset`: relatively pseudocomplemented quadruples `(imp, one)` and posets with top `⊤`.
- `Order.IsSectPseudocomplementedPoset`, `Order.IsSectPseudocomplementedWithTop`: sectionally pseudocomplemented posets (with and without a distinguished top element `one`).
- `Order.IsStronglySectPseudocomplementedQuadruple`, `Order.IsStronglySectPseudocomplementedPoset`: strongly sectionally pseudocomplemented quadruples `(sectImp, one)` and posets with top `⊤` satisfying `x ≤ sectImp (sectImp x y) y`.

**Main results**

- `Order.isRelPseudocomplementedQuadruple_iff_three`, `Order.isRelPseudocomplementedPoset_iff_two`, `Order.isTop_imp_self_of_forall_isGreatest`, `Order.IsRelPseudocomplementedQuadruple.lowerBounds_pair_subset_iff_le_imp`, `Order.IsRelPseudocomplementedPoset.isPseudocomplementedPoset`, `Order.isRelPseudocomplementedPoset_himp`: characterization, residuation, fundamental identities, induced unary pseudocomplementation, and Heyting algebra bridge for relatively pseudocomplemented posets.
- `Order.IsRelPseudocomplementedQuadruple.isDistribPoset`, `Order.IsRelPseudocomplementedPoset.isDistribPoset`: the Chajda–Länger theorem proving that every relatively pseudocomplemented poset is a Larmerová–Rachůnek distributive poset.
- `Order.isSectPseudocomplementedPoset_iff_three`, `Order.lowerBounds_insert_upperBounds_eq_iff_isGLB`, `Order.IsSectPseudocomplementedPoset.isGLB_sectImp_of_le`, `Order.IsSectPseudocomplementedPoset.isGLB_iff_le_and_le_sectImp_of_le`, `Order.IsSectPseudocomplementedPoset.le_sectImp_sectImp_of_le`, `Order.IsSectPseudocomplementedPoset.isPseudocomplementedPoset`: characterization, sectional greatest-lower-bound residuation laws, and induced unary pseudocomplementation for sectionally pseudocomplemented posets.
- `Order.IsRelPseudocomplementedQuadruple.isStronglySectPseudocomplementedQuadruple`, `Order.IsRelPseudocomplementedPoset.isStronglySectPseudocomplementedPoset`, `Order.isStronglySectPseudocomplementedPoset_of_heytingAlgebra`: embedding of relatively pseudocomplemented posets and Heyting algebras into strongly sectionally pseudocomplemented posets.

**Literature-linked results**

- *theorem, exact match* — Relatively pseudocomplemented posets and the Chajda–Länger theorem proving every relatively pseudocomplemented poset is distributive. (7 declarations; Chajda & Länger 2018)

**Sources**: [Chajda & Länger 2018](https://doi.org/10.21136/mb.2017.0037-16), *Relatively pseudocomplemented posets*; [Chajda, Länger & Paseka 2021](https://doi.org/10.1007/s11083-021-09555-6), *Sectionally Pseudocomplemented Posets*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Semi-Heyting Algebras and Dually Hemimorphic Semi-Heyting Algebras

`PaperLib.Order.Heyting.SemiHeyting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/SemiHeyting/Basic.lean) · 90 public theorems · 38 definitions · 1,260 lines

This module formalizes Sankappanavar's variety of semi-Heyting algebras (`PaperLib.SemiHeytingAlgebra`), their derived Heyting implication and pseudocomplementation structures (Abad--Cornejo--Diaz Varela), morphisms and equivalences, dually hemimorphic semi-Heyting algebras (`PaperLib.DuallyHemimorphicSemiHeyting`), and finite separating witnesses.

**Main declarations**

- `PaperLib.SemiHeytingAlgebra`, `PaperLib.SemiHeytingAlgebra.ext`: Typeclass of bounded lattices with binary semi-Heyting implication `himp` satisfying `(SH2)-(SH4)`, together with extensionality on underlying order and implication.
- Derived Heyting, distributive lattice, and pseudocomplement structures: `PaperLib.SemiHeytingAlgebra.heytingImp`, `PaperLib.SemiHeytingAlgebra.toHeytingAlgebra`, `PaperLib.SemiHeytingAlgebra.toDistribLattice`, `PaperLib.SemiHeytingAlgebra.pcompl`, `PaperLib.SemiHeytingAlgebra.toPseudocomplementedLattice`, `PaperLib.SemiHeytingAlgebra.isDense_iff_exists_sup_pcompl`, `PaperLib.PseudocomplementedLattice.isDense_iff_exists_sup_pcompl`, `PaperLib.SemiHeytingAlgebra.IsHeyting`, and `PaperLib.SemiHeytingAlgebra.isHeyting_iff_heytingImp_eq_himp`.
- Canonical bridges and products: `PaperLib.HeytingAlgebra.toSemiHeytingAlgebra`, `PaperLib.BooleanAlgebra.toSemiHeytingAlgebra`, and `PaperLib.SemiHeytingAlgebra.prod`.
- Morphisms and equivalences: `PaperLib.SemiHeytingHom`, `PaperLib.SemiHeytingHomClass`, `PaperLib.SemiHeytingEquiv`, and `PaperLib.SemiHeytingHomClass.toHeytingHom`.
- Dually hemimorphic semi-Heyting algebras: `PaperLib.DuallyHemimorphicSemiHeyting`, `PaperLib.DuallyHemimorphicSemiHeyting.ext`, `PaperLib.DuallyHemimorphicSemiHeyting.dhNeg_anti`, `PaperLib.DuallyHemimorphicSemiHeyting.prod`, `PaperLib.BooleanAlgebra.toDuallyHemimorphicSemiHeyting`, `PaperLib.DuallyHemimorphicSemiHeytingHom`, `PaperLib.DuallyHemimorphicSemiHeytingHomClass`, and `PaperLib.DuallyHemimorphicSemiHeytingEquiv`.
- Finite separating witnesses: `PaperLib.NonHeytingTwo`, `PaperLib.NonHeytingTwo.not_isHeyting`, `PaperLib.NonHeytingTwo.isDense_iff_eq_top`, and `PaperLib.DuallyHemimorphicSemiHeyting.exists_not_dhNeg_inf`.

**Literature-linked results**

- *theorem, exact match* — Distributivity of semi-Heyting lattices, derived Heyting adjunction, pseudocomplement characterization, and separation from Heyting algebras via NonHeytingTwo. (5 declarations; Sankappanavar 2008)
- *theorem, exact match* — Antitonicity and dual-hemimorphic inequality for negation in dually hemimorphic semi-Heyting algebras, with strict failure of De Morgan meet distributivity. (3 declarations; Sankappanavar 2011; Cornejo & Sankappanavar 2022)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Sankappanavar 2008, *Semi-Heyting algebras: an abstraction from Heyting algebras*; [Sankappanavar 2011](https://doi.org/10.1007/s11225-011-9322-6), *Expansions of Semi-Heyting Algebras I: Discriminator Varieties*; [Cornejo & Sankappanavar 2022](https://doi.org/10.18778/0138-0680.2022.23), *A Logic for Dually Hemimorphic Semi-Heyting Algebras and its Axiomatic Extensions*


### Categories of Semi-Heyting Algebras and Dually Hemimorphic Semi-Heyting Algebras

`PaperLib.Order.Heyting.SemiHeyting.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/SemiHeyting/Category.lean) · 55 public theorems · 20 definitions · 623 lines

This module defines the bundled concrete categories `PaperLib.SemiHeytAlg` of semi-Heyting algebras and `PaperLib.DuallyHemimorphicSemiHeytAlg` of dually hemimorphic semi-Heyting algebras, their morphism and isomorphism APIs, forgetful functors to `BddLat` and `PaperLib.SemiHeytAlg`, the full and faithful inclusion functor `PaperLib.SemiHeytAlg.heytingFunctor : HeytAlg ⥤ SemiHeytAlg`, concrete non-Heyting instantiations on `PaperLib.NonHeytingTwo`, and isomorphism invariance of `PaperLib.SemiHeytingAlgebra.IsHeyting`.

**Main declarations**

- `PaperLib.SemiHeytAlg`, `PaperLib.SemiHeytAlg.of`, `PaperLib.SemiHeytAlg.Hom`, `PaperLib.SemiHeytAlg.ofHom`, `PaperLib.SemiHeytAlg.Iso.mk`, `PaperLib.SemiHeytAlg.Iso.toSemiHeytingEquiv`, `PaperLib.SemiHeytAlg.hasForgetToBddLat`, `PaperLib.HeytingHom.toSemiHeytingHom`, `PaperLib.SemiHeytAlg.heytingFunctor`: bundled concrete category of semi-Heyting algebras, forgetful functor to bounded lattices, and full faithful inclusion of Heyting algebras.
- `PaperLib.DuallyHemimorphicSemiHeytAlg`, `PaperLib.DuallyHemimorphicSemiHeytAlg.of`, `PaperLib.DuallyHemimorphicSemiHeytAlg.Hom`, `PaperLib.DuallyHemimorphicSemiHeytAlg.ofHom`, `PaperLib.DuallyHemimorphicSemiHeytAlg.Iso.mk`, `PaperLib.DuallyHemimorphicSemiHeytAlg.Iso.toDuallyHemimorphicSemiHeytingEquiv`, `PaperLib.DuallyHemimorphicSemiHeytAlg.hasForgetToSemiHeytAlg`: bundled concrete category of dually hemimorphic semi-Heyting algebras and forgetful functor to `PaperLib.SemiHeytAlg`.
- `PaperLib.SemiHeytAlg.not_isHeyting_nonHeytingTwo`, `PaperLib.DuallyHemimorphicSemiHeytAlg.not_isHeyting_nonHeytingTwo`, `PaperLib.SemiHeytAlg.isHeyting_of_iso`, `PaperLib.SemiHeytAlg.isHeyting_iff_of_iso`, `PaperLib.SemiHeytAlg.isEmpty_iso_heytingFunctor_nonHeytingTwo`: isomorphism invariance of `(H)` and concrete non-Heyting witness separating `PaperLib.SemiHeytAlg` from `HeytAlg`.

**Literature-linked results**

- *theorem, close match* — Essential image and non-surjectivity properties of the embedding from Heyting algebras into semi-Heyting algebras witnessed by NonHeytingTwo. (5 declarations; Sankappanavar 2008; Cornejo & Sankappanavar 2022)

**Sources**: Riehl 2017, *Category theory in context*; Sankappanavar 2008, *Semi-Heyting algebras: an abstraction from Heyting algebras*; [Cornejo & Sankappanavar 2022](https://doi.org/10.18778/0138-0680.2022.23), *A Logic for Dually Hemimorphic Semi-Heyting Algebras and its Axiomatic Extensions*


### Pseudocomplemented Lattices and Dense Elements

`PaperLib.Order.Heyting.SemiHeyting.Pseudocomplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/SemiHeyting/Pseudocomplement.lean) · 30 public theorems · 6 definitions · 369 lines

This module formalizes pseudocomplemented bounded lattices, their equational and order-theoretic calculus (Balbes--Dwinger), the canonical filter of dense elements, bridges from `BooleanAlgebra` and `HeytingAlgebra`, and separating finite witnesses.

**Main declarations**

- `PaperLib.PseudocomplementedLattice`, `PaperLib.PseudocomplementedLattice.ext`: Typeclass of bounded lattices equipped with a unary pseudocomplement `pcompl` satisfying `(x ⊓ y)*` absorption and boundary conditions `⊥* = ⊤`, `⊤* = ⊥`, together with order-determined extensionality.
- Equational and order calculus: `PaperLib.PseudocomplementedLattice.inf_pcompl_self`, `PaperLib.PseudocomplementedLattice.pcompl_inf_self`, `PaperLib.PseudocomplementedLattice.le_pcompl_iff_inf_eq_bot`, `PaperLib.PseudocomplementedLattice.le_pcompl_comm`, `PaperLib.PseudocomplementedLattice.pcompl_antitone`, `PaperLib.PseudocomplementedLattice.le_pcompl_pcompl`, `PaperLib.PseudocomplementedLattice.pcompl_pcompl_pcompl`, `PaperLib.PseudocomplementedLattice.pcompl_sup` (`(x ⊔ y)* = x* ⊓ y*`, without distributivity), `PaperLib.PseudocomplementedLattice.pcompl_sup_pcompl`, `PaperLib.PseudocomplementedLattice.pcompl_eq_bot_of_le`, and `PaperLib.PseudocomplementedLattice.pcompl_inf_eq_bot`.
- Dense elements: `PaperLib.PseudocomplementedLattice.IsDense`, `PaperLib.PseudocomplementedLattice.denseSet`, `PaperLib.PseudocomplementedLattice.densePFilter`, `PaperLib.PseudocomplementedLattice.isDense_top`, `PaperLib.PseudocomplementedLattice.isDense_sup_pcompl`, `PaperLib.PseudocomplementedLattice.IsDense.mono`, and `PaperLib.PseudocomplementedLattice.IsDense.inf`.
- Canonical bridges and witnesses: `PaperLib.BooleanAlgebra.toPseudocomplementedLattice`, `PaperLib.HeytingAlgebra.toPseudocomplementedLattice`, `PaperLib.PseudocomplementedLattice.isDense_bool_iff`, and `PaperLib.PseudocomplementedLattice.exists_isDense_ne_top_finThree`.

**Literature-linked results**

- *theorem, close match* — Pseudocomplement involution/De Morgan laws and the dense element filter on pseudocomplemented bounded lattices. (8 declarations; Balbes & Dwinger 1974; Cornish 1973)

**Sources**: Balbes & Dwinger 1974, *Distributive Lattices*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Cornish 1973](https://doi.org/10.1017/s0004972700042404), *Congruences on distributive pseudocomplemented lattices*


### Pseudocomplemented Posets

`PaperLib.Order.Heyting.SemiHeyting.PseudocomplementedPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/SemiHeyting/PseudocomplementedPoset.lean) · 33 public theorems · 3 definitions · 365 lines

This module develops unbundled `Prop`-class foundations for pseudocomplemented partially ordered sets (`PaperLib.Order.HasPosetPCompl`), generalizing pseudocomplemented meet-semilattices and pseudocomplemented lattices to arbitrary partially ordered sets with bottom element `⊥` where binary meets and joins need not exist. Every element `a` admits a greatest element `c` disjoint from `a` (`∀ x, x ≤ c ↔ Disjoint x a`), yielding a pure order-theoretic calculus for `PaperLib.Order.posetPCompl`, the class of `*-closed` elements (`PaperLib.Order.IsPComplClosed`), canonical bridges from `IsPseudocomplemented`, `PaperLib.PseudocomplementedLattice`, and `OrderIso`, and separating positive and negative witnesses under standard Lean axioms.

**Main declarations**

- `PaperLib.Order.HasPosetPCompl`, `PaperLib.Order.hasPosetPCompl_iff`, `PaperLib.Order.hasPosetPCompl_iff_exists_isGreatest`, `PaperLib.Order.posetPCompl_unique`, `PaperLib.Order.posetPCompl`, `PaperLib.Order.posetPCompl_def`, `PaperLib.Order.le_posetPCompl_iff`, `PaperLib.Order.eq_posetPCompl_iff`, `PaperLib.Order.isGreatest_disjoint_posetPCompl`: unbundled definition, uniqueness, and Galois/greatest-element characterization of pseudocomplements on posets.
- `PaperLib.Order.disjoint_self_posetPCompl`, `PaperLib.Order.disjoint_posetPCompl_self`, `PaperLib.Order.posetPCompl_anti`, `PaperLib.Order.posetPCompl_antitone`, `PaperLib.Order.le_posetPCompl_posetPCompl`, `PaperLib.Order.le_posetPCompl_comm`, `PaperLib.Order.posetPCompl_pcompl_pcompl`, `PaperLib.Order.posetPCompl_bot`, `PaperLib.Order.posetPCompl_top`: pure poset calculus without lattice meets or joins.
- `PaperLib.Order.IsPComplClosed`, `PaperLib.Order.isPComplClosed_def`, `PaperLib.Order.isPComplClosed_iff`, `PaperLib.Order.isPComplClosed_iff_exists_posetPCompl`, `PaperLib.Order.isPComplClosed_posetPCompl`, `PaperLib.Order.isPComplClosed_bot`, `PaperLib.Order.isPComplClosed_top`: `posetPCompl`-closed elements.
- `PaperLib.Order.hasPosetPCompl_of_isPseudocomplemented`, `PaperLib.Order.posetPCompl_eq_pseudocompl`, `PaperLib.Order.hasPosetPCompl_of_pseudocomplementedLattice`, `PaperLib.Order.posetPCompl_eq_pcompl`, `PaperLib.Order.hasPosetPCompl_of_orderIso`, `PaperLib.Order.hasPosetPCompl_iff_of_orderIso`, `PaperLib.Order.map_posetPCompl_of_orderIso`: canonical bridges from `IsPseudocomplemented`, `PaperLib.PseudocomplementedLattice`, and `OrderIso`.
- `PaperLib.Order.fin3_hasPosetPCompl`, `PaperLib.Order.fin3_posetPCompl_one`, `PaperLib.Order.fin3_not_isPComplClosed_one`, `PaperLib.Order.not_exists_posetPCompl_withBot_discreteAntichain_zero`, `PaperLib.Order.not_hasPosetPCompl_withBot_discreteAntichain`: positive non-Boolean witness on `Fin 3` and negative witness on `WithBot (Order.DiscreteAntichain (Fin 3))`.

**Literature-linked results**

- *theorem, exact match* — Greatest-element characterization, uniqueness, closure laws of double pseudocomplementation on posets, and non-existence on bottom-adjoined antichains. (8 declarations; Venkatanarasimhan 1971)
- *theorem, close match* — Compatibility between poset pseudocomplements and lattice/meet-semilattice pseudocomplements. (2 declarations; Chajda, Länger & Paseka 2021)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Venkatanarasimhan 1971](https://doi.org/10.1090/s0002-9939-1971-0272687-x), *Pseudo-Complements in Posets*; [Chajda, Länger & Paseka 2021](https://doi.org/10.1007/s11083-021-09555-6), *Sectionally Pseudocomplemented Posets*


### Heyting Semilattices, Implicative Ideals, Continuous Morphisms, and Nuclear Ranges

`PaperLib.Order.Heyting.Semilattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/Semilattice.lean) · 81 public theorems · 11 definitions · 831 lines

A *Heyting semilattice* (also known as a Brouwerian semilattice or implicative meet-semilattice) is a meet-semilattice with top element `⊤` equipped with a binary implication `⇨` right-adjoint to meet: `a ≤ b ⇨ c ↔ a ⊓ b ≤ c`. Every generalized Heyting algebra is a Heyting semilattice, while general Heyting semilattices need not admit binary joins.

**Main declarations**

- `HeytingSemilattice`, `HeytingSemilattice.instOfGeneralizedHeytingAlgebra`: class of Heyting semilattices and canonical instance from `GeneralizedHeytingAlgebra`.
- `HeytingSemilattice.le_himp_iff'`, `HeytingSemilattice.le_himp_comm`, `HeytingSemilattice.le_himp`, `HeytingSemilattice.himp_self`, `HeytingSemilattice.himp_eq_top_iff`, `HeytingSemilattice.top_himp`, `HeytingSemilattice.himp_top`, `HeytingSemilattice.himp_inf_distrib`, `HeytingSemilattice.himp_himp`, `HeytingSemilattice.himp_himp_comm`, `HeytingSemilattice.le_himp_himp_self`, `HeytingSemilattice.himp_himp_inf_himp`: fundamental identities of Heyting semilattices.
- `HeytingSemilattice.openSet`, `HeytingSemilattice.closedSet`, `HeytingSemilattice.topSingleton`, `HeytingSemilattice.openSet_eq_setOf_himp_eq`, `HeytingSemilattice.closedSet_subset_closedSet_iff`, `HeytingSemilattice.openSet_subset_openSet_iff`, `HeytingSemilattice.closedSet_bot`, `HeytingSemilattice.closedSet_top`, `HeytingSemilattice.closedSet_inf`, `HeytingSemilattice.closedSet_sup`, `HeytingSemilattice.openSet_bot`, `HeytingSemilattice.openSet_top`, `HeytingSemilattice.openSet_inf`, `HeytingSemilattice.openSet_sup`: open and closed sets and their Heyting-algebra calculus.
- `HeytingSemilattice.Ideal`, `HeytingSemilattice.Ideal.instCompleteLattice`, `HeytingSemilattice.Ideal.sup_coe_eq_image2_inf`, `HeytingSemilattice.Ideal.instDistribLattice`, `HeytingSemilattice.closedIdeal`, `HeytingSemilattice.openIdeal`, `HeytingSemilattice.isCompl_closedIdeal_openIdeal`: complete distributive lattice of ideals and complementation of closed and open ideals.
- `HeytingSemilattice.IsContinuous`, `HeytingSemilattice.isContinuous_iff_frobenius`: continuous maps between Heyting semilattices and their Frobenius reciprocity characterization.
- `HeytingSemilattice.IsNuclearRange`, `HeytingSemilattice.Nucleus.himp_apply_left`, `HeytingSemilattice.Nucleus.map_himp_le`, `HeytingSemilattice.Nucleus.map_himp_right`, `HeytingSemilattice.openNucleus`, `HeytingSemilattice.isNuclearRange_openSet`, `HeytingSemilattice.forall_isNuclearRange_closedSet_iff_exists_generalizedHeytingAlgebra`, `HeytingSemilattice.forall_isNuclearRange_closedSet_nonempty_generalizedHeytingAlgebra`, `HeytingSemilattice.IsContinuous.image_isNuclearRange`, `HeytingSemilattice.Nucleus.range_eq_sInter`: nuclear ranges, open nuclei, generalized Heyting algebra criterion, continuous direct image preservation, and canonical intersection formula.

**Literature-linked results**

- *theorem, exact match* — Nuclei (modal operators) on Heyting semilattices, open and closed nuclear ranges, and preservation under continuous direct images. (5 declarations; Macnab 1981)

**Sources**: [Nemitz 1965](https://doi.org/10.1090/s0002-9947-1965-0176944-9), *Implicative Semi-Lattices*; [Köhler 1981](https://doi.org/10.2307/1998339), *Brouwerian Semilattices*; [Macnab 1981](https://doi.org/10.1007/bf02483860), *Modal operators on Heyting algebras*; Johnstone 1982, *Stone Spaces*


### Complement Deductive Stability and Well-Founded Transfinite Stage Hierarchies

`PaperLib.Order.Heyting.StageHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/StageHierarchy.lean) · 49 public theorems · 7 definitions · 569 lines

This module develops two order-theoretic constructions underlying stage-indexed refutation filtrations and transfinite inflationary recursion on power sets:

1. **Global Refuted Union and Valid Complement**: given an indexed family of subsets $F : \iota \to \mathcal{P}(\alpha)$, we define the global refuted union $U(F) = \bigcup_{i \in \iota} F(i)$ (`Order.refutedUnion`) and valid complement $C(F) = U(F)^{\mathrm{c}}$ (`Order.validComplement`), establishing exclusion of refuted bottom elements, closure under conjunction, cross-level Modus Ponens stability (with $\mathbb{N}$-indexed successor and same-or-successor specializations), and cross-level modal release stability.
2. **Well-Founded Transfinite Stage Hierarchies and Lexicographic Level Boundaries**: along a well-founded relation or order $(I, <)$ and a stage-indexed operator $\mathrm{step} : I \to \mathcal{P}(\alpha) \to \mathcal{P}(\alpha)$, we define by well-founded recursion the post-stage $F_{\le i}$ (`Order.stageAfter`), pre-stage $F_{< i} = \bigcup_{j < i} F_{\le j}$ (`Order.stageBefore`), and global stage union $F_\infty = \bigcup_{i \in I} F_{\le i}$ (`Order.stageUnion`), prove monotonicity under extensivity and `Order.IsInflationaryOperator`, the least-entry principle (with bounded least-entry over preorders and uniqueness over linear orders), simultaneous stepwise exclusion, outer level unions $L_p = \bigcup_{q \in Q} F_{\le (p, q)}$ (`Order.levelUnion`) and limit-boundary equations over $\mathbb{N} \times_{\mathrm{lex}} Q$, and exhibit a concrete strictly growing inflationary stage hierarchy `Order.shiftedLexStep` on $\mathbb{N} \times_{\mathrm{lex}} \mathbb{N}$.

**Main declarations**

- `Order.refutedUnion`, `Order.validComplement`: global union $\bigcup_i F(i)$ of refuted elements and its complement $(\bigcup_i F(i))^{\mathrm{c}}$, with deductive and modal release stability theorems (`Order.bot_notMem_validComplement`, `Order.validComplement_and_mem`, `Order.validComplement_mp`, `Order.validComplement_mp_nat_succ`, `Order.validComplement_mp_nat_self_or_succ`, `Order.validComplement_release_of_exists`, `Order.validComplement_release`).
- `Order.stageAfter`, `Order.stageBefore`, `Order.stageUnion`: well-founded transfinite post-stages, pre-stages, and global stage union along $[LT\ I]\ [WellFoundedLT\ I]$, with monotonicity, least-entry principles (`Order.mem_stageUnion_iff_exists_least_entry`, `Order.exists_le_mem_stageAfter_notMem_stageBefore`, `Order.mem_stageUnion_iff_existsUnique_least_entry`), and simultaneous stepwise exclusion (`Order.notMem_stageUnion_of_step_diff`).
- `Order.levelUnion`: outer level unions along $\mathbb{N} \times_{\mathrm{lex}} Q$, decomposing `Order.stageUnion` and satisfying limit-boundary identities (`Order.stageBefore_zero_bot`, `Order.stageBefore_succ_bot`).
- `Order.shiftedLexStep`: concrete strictly growing inflationary stage operator on $\mathbb{N} \times_{\mathrm{lex}} \mathbb{N}$ witnessing strict stagewise growth, strict outer level growth, non-emptiness of `Order.stageUnion`, and non-triviality of `Order.validComplement`.

**Literature-linked results**

- *theorem, broader than source* — Deductive stability of valid complements (conjunction, cross-level Modus Ponens, modal release) and well-founded transfinite inflationary stage hierarchies. (10 declarations; Chagrov & Zakharyaschev 1997)

**Sources**: [Chagrov & Zakharyaschev 1997](https://doi.org/10.1093/oso/9780198537793.001.0001), *Modal Logic*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Order Filter Quotients and Subdirect Representation of Heyting Algebras

`PaperLib.Order.Heyting.Subdirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/Subdirect.lean) · 74 public theorems · 13 definitions · 950 lines

Bridges generated Heyting subalgebras to syntactic term spans, equips Mathlib's `Order.PFilter P` with its canonical `CompleteLattice` structure (lifted from `Order.Ideal Pᵒᵈ`) and chain unions (`Order.PFilter.chainUnion`), proves the algebraic deduction theorem (`Order.PFilter.mem_sup_principal`), defines Heyting homomorphism kernels (`HeytingHom.ker`), constructs quotient Heyting algebras via Mathlib's `HasQuotient` (`Order.PFilter.instHasQuotient`, `Order.PFilter.HeytingQuotient := A ⧸ F`), establishes their universal bijection (`Order.PFilter.heytingLiftEquiv`) and the First Isomorphism Theorem (`HeytingHom.quotientKerEquivOfSurjective`, `HeytingHom.rangeKerEquiv`), characterizes subdirectly irreducible quotients via completely meet-irreducible filters (`IsCompletelyMeetIrred`), and proves the Birkhoff–Zorn subdirect representation theorem.

**Main declarations**

- `HeytingSubalgebra.coe_closure_image_finset`: carrier equality between `HeytingSubalgebra.closure (v '' S)` and `HeytingAlgebra.heytingSpan v S`.
- `Order.PFilter.instLattice`, `Order.PFilter.instInfSet`, `Order.PFilter.instSupSet`, `Order.PFilter.instCompleteLattice`, `Order.PFilter.chainUnion`, `Order.PFilter.mem_sup_principal`: complete lattice of order filters, chain unions, and algebraic deduction theorem.
- `HeytingHom.ker`, `HeytingHom.injective_iff_ker_eq_bot`, `Order.PFilter.heytingSetoid`, `Order.PFilter.instHasQuotient`, `Order.PFilter.HeytingQuotient` (`= A ⧸ F`), `Order.PFilter.heytingMk`, `Order.PFilter.heytingLift`, `Order.PFilter.heytingLiftEquiv`: Heyting homomorphism kernels, quotient Heyting algebras, and universal property.
- `HeytingHom.quotientKerEquivOfSurjective`, `HeytingHom.rangeKerEquiv`: First Isomorphism Theorem.
- `IsCompletelyMeetIrred`, `Order.PFilter.isOpremum_heytingMk_iff`, `Order.PFilter.isSubdirectlyIrreducible_heytingQuotient_iff`: completely meet-irreducible elements and subdirectly irreducible quotients.
- `HeytingAlgebra.IsSubdirectEmbedding`, `HeytingAlgebra.SubdirectIndex`, `HeytingAlgebra.subdirectEmbedding`, `HeytingAlgebra.exists_subdirectEmbedding`, `Heyting.IsRegularlyGenerated.exists_subdirectEmbedding`: Birkhoff–Zorn separation and subdirect representation.

**Literature-linked results**

- *theorem, exact match* — Birkhoff's subdirect representation theorem specialized to Heyting algebras via completely meet-irreducible implicative filters. (8 declarations; Birkhoff 1944)
- *theorem, exact match* — Algebraic deduction theorem for implicative filters, quotient Heyting algebras, First Isomorphism Theorem, and subdirect irreducibility characterization. (7 declarations; Rasiowa & Sikorski 1963)

**Sources**: [Birkhoff 1944](https://doi.org/10.1090/s0002-9904-1944-08235-9), *Subdirect unions in universal algebra*; [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The Mathematics of Metamathematics*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*


### Subresiduated Lattices

`PaperLib.Order.Heyting.Subresiduated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/Subresiduated.lean) · 66 public theorems · 22 definitions · 923 lines

This module formalizes Epstein--Horn's variety of subresiduated lattices (`SubresiduatedLattice`), their equational and order-theoretic calculus (including the modal box $\square a := \top \Rightarrow a$, the nested implication laws of Castiglioni--Fernández--Mallea--San Martín, and pseudocomplementation $a^* := a \Rightarrow \bot$ with dense elements), the exact equivalence with the pair presentation $(A, D)$ via the designated bounded sublattice `residuatedSublattice A`, canonical bridges from `HeytingAlgebra`, `BooleanAlgebra`, and `IsHeytingLattice`, closure under binary and indexed Cartesian products, morphisms and isomorphisms (`SubresiduatedHom`, `SubresiduatedHomClass`, `SubresiduatedEquiv`), and a four-element non-Heyting witness on `Bool × Bool`. All definitions and proofs are formalized under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `SubresiduatedLattice`: Typeclass of bounded distributive lattices equipped with strict implication `srimp` ($a \Rightarrow b$) satisfying the Epstein--Horn identities.
- `SubresiduatedLattice.residuatedSublattice`, `SubresiduatedLattice.ofSublattice`: The designated bounded sublattice $D_A = \{x \in A \mid (\top \Rightarrow x) = x\}$ and the pair constructor from a top-containing sublattice admitting relative pseudocomplements in `D`.
- `SubresiduatedLattice.pcompl`, `SubresiduatedLattice.denseSet`: Pseudocomplementation $a^* := a \Rightarrow \bot$ and the set of dense elements $\{a \in A \mid a^* = \bot\}$.
- `HeytingAlgebra.toSubresiduatedLattice`, `BooleanAlgebra.toSubresiduatedLattice`, `SubresiduatedLattice.IsHeyting`, `SubresiduatedLattice.IsHeyting.toHeytingAlgebra`, `SubresiduatedLattice.prod`, `SubresiduatedLattice.pi`: Canonical bridges and product closures.
- `SubresiduatedHom`, `SubresiduatedHomClass`, `SubresiduatedEquiv`: Morphisms and isomorphisms preserving bounded lattice operations and strict implication.
- `SubresiduatedLattice.twoElemSublattice`, `SubresiduatedLattice.boolProdTwo`: Four-element non-Heyting witness on `Bool × Bool`.

**Main results**

- `SubresiduatedLattice.ext`: Order-and-implication extensionality for `SubresiduatedLattice`.
- `SubresiduatedLattice.srimp_anti_left`, `SubresiduatedLattice.srimp_mono_right`, `SubresiduatedLattice.srimp_top`, `SubresiduatedLattice.bot_srimp`, `SubresiduatedLattice.srimp_eq_top_of_le`, `SubresiduatedLattice.inf_le_of_le_srimp`, `SubresiduatedLattice.top_srimp_le`, `SubresiduatedLattice.top_srimp_srimp`, `SubresiduatedLattice.top_srimp_anti_le`, `SubresiduatedLattice.top_srimp_le_srimp_inf`, `SubresiduatedLattice.srimp_srimp_le`, `SubresiduatedLattice.top_srimp_srimp_comm`: Equational and modal-box calculus of strict implication.
- `SubresiduatedLattice.mem_residuatedSublattice_iff`, `SubresiduatedLattice.residuatedSublattice_eq_range`, `SubresiduatedLattice.le_srimp_iff_of_mem`, `SubresiduatedLattice.ofSublattice_residuatedSublattice_eq`: Characterization of the designated sublattice and round-trip recovery.
- `SubresiduatedLattice.inf_pcompl_self`, `SubresiduatedLattice.pcompl_sup`, `SubresiduatedLattice.pcompl_le_srimp`, `SubresiduatedLattice.srimp_eq_pcompl_of_inf_eq_bot`, `SubresiduatedLattice.pcompl_sup_pcompl_self`, `SubresiduatedLattice.mem_denseSet_iff_exists_sup_pcompl`: Pseudocomplement and dense-element identities.
- `SubresiduatedLattice.isHeyting_iff_top_srimp_eq`, `SubresiduatedLattice.IsHeyting.isHeytingLattice`, `SubresiduatedLattice.IsHeyting.heytingImp_eq_srimp`, `SubresiduatedLattice.IsHeyting.toHeytingAlgebra_himp`, `SubresiduatedLattice.IsHeyting.toHeytingAlgebra_compl`, `HeytingAlgebra.isHeyting_toSubresiduatedLattice`: Exact correspondence with Heyting algebras.
- `SubresiduatedLattice.not_isHeyting_boolProdTwo`, `SubresiduatedLattice.not_inf_closed_denseSet_boolProdTwo`: Separation from Heyting algebras and failure of meet-closure on dense elements.

**Sources**: [Epstein & Horn 1976](https://doi.org/10.1002/malq.19760220128), *Logics Which Are Characterized by Subresiduated Lattices*; [Celani, Nagy & San Martín 2021](https://doi.org/10.1007/s00012-021-00752-3), *Dualities for subresiduated lattices*; [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*


### Heyting Homomorphisms, Implicative Filters, Oprema, Terms, and Local Finiteness

`PaperLib.Order.Heyting.Term` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Heyting/Term.lean) · 120 public theorems · 24 definitions · 909 lines

This module develops dual upset Heyting implication (`UpperSet.mem_ofDual_himp_iff`), indexed product `HeytingHom`s (`HeytingHom.eval`, `HeytingHom.pi`), unbundled Heyting homomorphisms (`HeytingAlgebra.IsHeytingHom`), implicative filters (`HeytingAlgebra.IsImplicativeFilter`) and their canonical bridges to Mathlib's `Order.IsPFilter` / `Order.PFilter`, oprema (`HeytingAlgebra.IsOpremum`) and their equivalence with `IsGreatest {x : H | x < ⊤}`, subdirect irreducibility (`HeytingAlgebra.IsSubdirectlyIrreducible`), algebraic Heyting terms (`HeytingAlgebra.Term`), bounded implication-depth spans (`HeytingAlgebra.heytingBoundedSpan`), and Birkhoff closure of locally and uniformly finite Heyting algebras (`HeytingAlgebra.IsLocallyFinite`, `HeytingAlgebra.IsUniformlyFinite`).

**Main declarations**

- `UpperSet.mem_sdiff_iff`, `UpperSet.mem_hnot_iff`, `UpperSet.mem_ofDual_himp_iff`, `UpperSet.mem_ofDual_compl_iff`, `UpperSet.nontrivial_orderDual_of_nonempty`.
- `HeytingHom.eval`, `HeytingHom.pi`, `HeytingHom.eval_comp_pi`: indexed product `HeytingHom`s.
- `HeytingAlgebra.IsHeytingHom`, `HeytingHomClass.isHeytingHom`, `HeytingHom.ofIsHeytingHom`, `HeytingAlgebra.IsImplicativeFilter`, `HeytingAlgebra.isImplicativeFilter_iff_isPFilter`, `HeytingAlgebra.IsImplicativeFilter.toPFilter`, `Order.PFilter.isImplicativeFilter`, `Order.PFilter.mp_mem`, `Order.PFilter.himp_mem_of_mem`, `HeytingAlgebra.IsHeytingHom.isPFilter_ker`, `HeytingHomClass.isPFilter_ker`, `HeytingAlgebra.IsOpremum`, `HeytingAlgebra.isOpremum_iff_isGreatest_lt_top`, `HeytingAlgebra.IsSubdirectlyIrreducible`: morphisms, filters, `Order.PFilter` bridges, oprema, subdirect irreducibility.
- `HeytingAlgebra.Term`, `HeytingAlgebra.heytingSpan`, `HeytingAlgebra.heytingBoundedSpan`, `HeytingAlgebra.IsLocallyFinite`, `HeytingAlgebra.IsUniformlyFinite`: terms, spans, finiteness.

**Literature-linked results**

- *theorem, close match* — Bounded implication-depth spans, local finiteness, and uniform finiteness of Heyting algebras. (6 declarations; Bezhanishvili & Bezhanishvili 2016)

**Sources**: [Rasiowa & Sikorski 1963](https://openalex.org/W1480405493), *The Mathematics of Metamathematics*; [Bezhanishvili & Bezhanishvili 2016](https://doi.org/10.1215/00294527-3691563), *Locally Finite Reducts of Heyting Algebras and Canonical Formulas*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*


