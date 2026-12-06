# Complete Lattice

Area `PaperLib.Order.CompleteLattice` of DeepMind's PaperLib: 31 modules, 1,900 public theorems, 297 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Adjoint` | 24 | Poset-Valued Adjoint Functor Theorem |
| `Basic` | 9 | Suprema and infima decompositions in complete lattices |
| `CanonicalExtension` | 53 | Canonical Extensions of Posets and Distributive Lattices |
| `ClarifiedContext` | 32 | Clarified Formal Contexts and Finite-Attribute Concept Generation |
| `CoframeHom` | 88 | Coframe Homomorphisms, Closure Systems, and Erné's Subcoframe Construction |
| `CompleteIrreducible` | 28 | Complete Join- and Meet-Irreducibility and Dense Subsets |
| `CompletePrime` | 45 | Complete Join- and Meet-Primality, Balachandran's Theorem, and Raney–Alexandroff Duality |
| `CompletelyDistributive` | 32 | Completely Distributive Lattices, Prime-Continuity, and the Hofmann--Lawson Lemma |
| `ComplexityTail` | 36 | Lexicographic Complexity Pairs and Upper Complexity Tails |
| `ContextClosure` | 26 | Context Closure Operators, Closed-Set Isomorphisms, and Dense Generating Maps |
| `DcSublattice` | 65 | Down-Complete Sublattices, Down-Interpretations, and Up-Interpretations |
| `Divisibility` | 44 | The Divisibility Complete Lattice on the Natural Numbers |
| `FormalConcept` | 51 | Reduced Contexts and Wille's Fundamental Theorem of Formal Concept Analysis |
| `GroundedRank` | 78 | Predecessor Operators, Accessibility, and Stratified Grounded Rank |
| `Idiom/Defs` | 54 | Upper-Continuous Complete Lattices, Idioms, and Idiom Morphisms |
| `Idiom/Essential` | 146 | Intervals, Diamond Similarity, Essential Elements, and Condition `C₁` in Idioms |
| `Idiom/Nucleus` | 164 | Nuclei, Prenuclei, Fixed-Point Idioms, and Simmons's Division-Set Frame |
| `InflationaryFixedPoint` | 108 | Inflationary and Deflationary Operators, Poset Monads, and Fixed-Point Complete Lattices |
| `KappaDistributive/Basic` | 16 | Distributive Equivalences, Finite Escalation, and Witnesses for $\kappa$-Distributivity |
| `KappaDistributive/Defs` | 25 | $\kappa$-Distributive Complete Lattices and Wide Coframes |
| `MeetContinuous` | 13 | Meet-Continuous Complete Lattices |
| `ObjectOrientedConcept` | 154 | Modal Operators and Object-Oriented Concepts, Semiconcepts, and Protoconcepts |
| `Powerset` | 32 | Saturated Complete Lattices and the Powerset Representation Theorem |
| `RelationAlgebra/Defs` | 87 | Heterogeneous Point-Free Relation Algebras, Residuals, Coreflexives, and Symmetric Divisions |
| `RelationAlgebra/Domains` | 122 | Coreflexive Domains, Partial Equivalence Relations, and Difunctions |
| `TransfiniteIteration` | 51 | Transfinite Ordinal Iteration and Closure Ordinals |
| `ValueQuantale/QuantaleCat` | 38 | Quantale-Enriched Categories and Flagg's Open-Ball Topology |
| `ValueQuantale/ValueLattice` | 54 | Value Distributive Lattices, Integral and Value Quantales, and Quantale Constructions |
| `ValueQuantale/WellBelow` | 20 | The Well-Below Relation and Raney's Completely Distributive Lattice Theorem |
| `WedgeBelow` | 64 | Raney's Wedge-Below and Co-Wedge-Below Relations |
| `XTop` | 141 | X-Top Lattices and Zariski-Like Topologies |

### Poset-Valued Adjoint Functor Theorem

`PaperLib.Order.CompleteLattice.Adjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/Adjoint.lean) · 24 public theorems · 4 definitions · 350 lines

This module develops the poset-valued Adjoint Functor Theorem for maps `f : L → L'` (and duals `u : L → L'`) from a complete lattice `L` into an arbitrary preorder or poset `L'` that need not carry a complete-lattice structure, generalizing the complete-lattice criterion in `PaperLib.Algebra.Order.InvolutiveQuantale`.

**Main declarations**

- `Order.rightAdjointOfIsLUB`: candidate right adjoint `y ↦ sSup {x : L | f x ≤ y}` into a complete lattice `L`.
- `Order.monotone_of_forall_isLUB_sSup`, `Order.galoisConnection_rightAdjointOfIsLUB`, `Order.forall_isLUB_sSup_iff_exists_galoisConnection`, `Order.forall_isLUB_iff_exists_galoisConnection`, `Order.existsUnique_galoisConnection_right_of_isLUB`: a map `L → L'` from a complete lattice into a preorder preserves all arbitrary suprema (in the sense of `IsLUB`) if and only if it admits a (necessarily unique) right adjoint.
- `Order.forall_isLUB_sSup_iff_map_sSup`: identification of the `IsLUB` condition with `f (sSup S) = sSup (f '' S)` when `L'` is itself a complete lattice.
- `Order.leftAdjointOfIsGLB`, `Order.monotone_of_forall_isGLB_sInf`, `Order.galoisConnection_leftAdjointOfIsGLB`, `Order.forall_isGLB_sInf_iff_exists_galoisConnection`, `Order.forall_isGLB_iff_exists_galoisConnection`, `Order.existsUnique_galoisConnection_left_of_isGLB`, `Order.forall_isGLB_sInf_iff_map_sInf`: dual left-adjoint criteria for infimum preservation.
- Concrete poset witnesses into the incomplete poset `ℕ` (`Order.not_bddAbove_univ_nat`, `Order.existsUnique_galoisConnection_finThreeSquare`, `Order.not_exists_galoisConnection_const_one`, `Order.not_exists_galoisConnection_setFinTwoStep`).

**Literature-linked results**

- *theorem, exact match* — Defines the canonical right and left adjoints between a complete lattice and an arbitrary preorder via sSup and sInf. (2 declarations; Ore 1944; Davey & Priestley 2002; Gierz, Hofmann, Keimel et al. 1980)
- *theorem, exact match* — Proves the poset-valued Adjoint Functor Theorem: a map out of a complete lattice into a preorder admits a (unique) right/left adjoint iff it sends all suprema/infima to least upper/greatest lower bounds. (11 declarations; Ore 1944; Davey & Priestley 2002; Gierz, Hofmann, Keimel et al. 1980; Riehl 2017)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; Riehl 2017, *Category theory in context*; [Ore 1944](https://doi.org/10.1090/s0002-9947-1944-0010555-7), *Galois Connexions*


### Suprema and infima decompositions in complete lattices

`PaperLib.Order.CompleteLattice.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/Basic.lean) · 9 public theorems · 0 definitions · 136 lines

This module extends `TauCeti.Order.CompleteLattice.Basic` with dual infimum identities and indexed-family splitting, interval-reversal, ray-truncation, and prefix-stabilization lemmas in complete lattices. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `Order.iInf_fin_succ`: splits an infimum over `Fin (n + 1)` into `f 0` and the infimum over `Fin.succ`.
- `Order.iSup_fin_castSucc`: splits a supremum over `Fin (n + 1)` into the supremum over `Fin.castSucc` and `f (Fin.last n)`.
- `Order.iInf_fin_castSucc`: splits an infimum over `Fin (n + 1)` into the infimum over `Fin.castSucc` and `f (Fin.last n)`.
- `Order.iInf_int_eq_sInf_pos_mul_inf_zero_inf_sInf_pos_mul_neg`: splits an integer-indexed infimum by the sign of `n * c` for `c ≠ 0`.
- `Order.biInf_Iic_ite_tsub_eq_biInf_Icc`: reverses indices `k ↦ m - k` to rewrite a bounded infimum over `Set.Iic (m - n)` as one over `Set.Icc n m`.
- `Order.biInf_Ici_eq_biInf_Icc`: truncates an infimum over `Set.Ici k` to `Set.Icc k m` when the family equals `⊤` strictly above `m`.
- `Order.biSup_Iic_eq_biSup_Icc`: truncates a supremum over `Set.Iic m` to `Set.Icc k m` when the family equals `⊥` strictly below `k`.
- `Order.biInf_Iic_eq_biInf_Icc`: truncates an infimum over `Set.Iic m` to `Set.Icc k m` when the family equals `⊤` strictly below `k`.
- `Order.iSup_mem_range_succ_eq_iSup`: reduces a `ℕ`-indexed supremum to `Finset.range (j₀ + 1)` when `S j ≤ S j₀` for all `j ≥ j₀`.

**Literature-linked results**

- *theorem, close match* — Establishes indexed infimum/supremum decompositions over Fin (n + 1), sign-partitioned Z-infima, bounded interval index reversal, top/bottom ray truncations, and prefix-stabilized N-suprema. (9 declarations; Davey & Priestley 2002; Grätzer 2011; Birkhoff 1940)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Canonical Extensions of Posets and Distributive Lattices

`PaperLib.Order.CompleteLattice.CanonicalExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/CanonicalExtension.lean) · 53 public theorems · 23 definitions · 1,174 lines

This module develops canonical extensions of partially ordered sets and distributive lattices: closed elements (`Order.IsClosedElem`), open elements (`Order.IsOpenElem`), density and compactness (`Order.IsCanonicalExtension`), explicit construction of the canonical extension `Order.CanonicalExt A` via the filter–ideal formal context, uniqueness up to order isomorphism fixing `A` (`Order.IsCanonicalExtension.orderIso`), preservation of existing meets, joins, and bounds, complete distributivity of canonical extensions of distributive lattices (`Order.IsCanonicalExtension.completelyDistribLattice`), canonical extensions of antitone self-adjoint negations (`Order.sigmaNeg`, `Order.piNeg`), and lower/upper canonical extensions (`Order.sigmaExt`, `Order.piExt`) of monotone maps.

**Main declarations**

- `Order.IsClosedElem`, `Order.IsOpenElem`: closed elements $K(A')$ (meets of nonempty down-directed subsets of $A$) and open elements $O(A')$ (joins of nonempty up-directed subsets of $A$) relative to an order-preserving map $e : A \to_o A'$.
- `Order.IsCanonicalExtension`: structure asserting density and compactness of $e : A \to_o A'$, with `Order.IsCanonicalExtension.le_iff_le`, `Order.IsCanonicalExtension.orderEmbedding`, `Order.IsCanonicalExtension.exists_between_of_isClosedElem_le_isOpenElem`, `Order.IsCanonicalExtension.map_inf`, `Order.IsCanonicalExtension.map_sup`, `Order.IsCanonicalExtension.map_top`, `Order.IsCanonicalExtension.map_bot`, `Order.IsCanonicalExtension.isClosedElem_sInf`, and `Order.IsCanonicalExtension.isOpenElem_sSup`.
- `Order.CanonicalExt`, `Order.CanonicalExt.emb`, `Order.CanonicalExt.isCanonicalExtension`: canonical construction of the canonical extension of any poset $A$ via `Concept` polarity between nonempty down-directed upper sets and nonempty up-directed lower sets.
- `Order.IsCanonicalExtension.orderIso`: uniqueness of canonical extensions up to an `OrderIso` commuting with the embeddings of $A$.
- `Order.IsCanonicalExtension.isSupDense_completeSupPrime`, `Order.IsCanonicalExtension.completelyDistribLattice`, `Order.CanonicalExt.instCompletelyDistribLattice`: complete distributivity of canonical extensions of distributive lattices.
- `Order.sigmaNeg`, `Order.piNeg`: $\sigma$- and $\pi$-extensions of antitone self-adjoint maps on a poset.
- `Order.sigmaExt`, `Order.piExt`: $\sigma$- and $\pi$-extensions of monotone maps $A \to A'$.

**Literature-linked results**

- *theorem, exact match* — Defines closed and open elements, canonical extensions via density and compactness, the explicit filter-ideal polarity construction CanonicalExt, and sigma/pi canonical extensions of antitone negations and monotone maps. (14 declarations; Dunn, Gehrke & Palmigiano 2005; Gehrke & Harding 2001; Gehrke, Harding & Venema 2005)
- *theorem, exact match* — Proves existence and uniqueness of canonical extensions of posets, complete join-prime generation and complete distributivity for distributive lattices, involution preservation for self-adjoint antitone negations, and extension/monotonicity properties of sigmaExt and piExt. (14 declarations; Dunn, Gehrke & Palmigiano 2005; Gehrke & Harding 2001; Gehrke, Harding & Venema 2005; Jónsson & Tarski 1951)

**Sources**: [Dunn, Gehrke & Palmigiano 2005](https://doi.org/10.2178/jsl/1122038911), *Canonical extensions and relational completeness of some substructural logics*; [Gehrke & Harding 2001](https://doi.org/10.1006/jabr.2000.8622), *Bounded Lattice Expansions*; [Gehrke, Harding & Venema 2005](https://doi.org/10.1090/s0002-9947-05-03816-x), *MacNeille completions and canonical extensions*; [Jónsson & Tarski 1951](https://doi.org/10.2307/2372123), *Boolean Algebras with Operators. Part I*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Clarified Formal Contexts and Finite-Attribute Concept Generation

`PaperLib.Order.CompleteLattice.ClarifiedContext` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/ClarifiedContext.lean) · 32 public theorems · 4 definitions · 451 lines

This module develops clarified formal contexts (`Concept.IsObjectClarified`, `Concept.IsAttributeClarified`, `Concept.IsClarified`), semiconcept characterizations of object and attribute clarification via `Concept.Semiconcept.ofObj` and `Concept.Semiconcept.ofProp`, universal formal contexts (`Concept.univConcept`), and finite-attribute meet representations of formal concepts inside `Concept.Semiconcept`.

**Main declarations**

- Clarified formal contexts (`Concept`): `IsObjectClarified`, `IsAttributeClarified`, `IsClarified`, `isObjectClarified_iff_forall_mem`, `isAttributeClarified_iff_forall_mem`, `IsClarified.obj_eq`, `IsClarified.prop_eq`, `IsClarified.swap`, and `IsClarified.congr`.
- Semiconcept characterizations (`Concept`, `Concept.Semiconcept`): `Semiconcept.ofObj_sup_self_extent`, `Semiconcept.ofObj_sup_self_intent`, `Semiconcept.ofProp_inf_self_extent`, `Semiconcept.ofProp_inf_self_intent`, `Semiconcept.ofObj_sup_self_dbaLE_iff`, `Semiconcept.ofObj_sup_self_eq_iff`, `Semiconcept.ofProp_inf_self_dbaLE_iff`, `Semiconcept.ofProp_inf_self_eq_iff`, `isObjectClarified_iff_ofObj_sup_self_injective`, and `isAttributeClarified_iff_ofProp_inf_self_injective`.
- Universal contexts and finite-attribute generation (`Concept`): `univConcept`, `univConcept_extent`, `univConcept_intent`, `eq_univConcept_of_forall_rel`, `subsingleton_of_forall_rel`, `toSemiconcept_eq_top_of_intent_empty`, `toSemiconcept_eq_foldl_ofProp`, and `toSemiconcept_eq_top_or_exists_foldl_ofProp`.
- Non-degenerate witnesses (`Concept`): `isClarified_fin2_eq` and `not_isClarified_fin2_const`.

**Literature-linked results**

- *theorem, exact match* — Defines object-clarified, attribute-clarified, and clarified formal contexts together with the universal concept on an all-true incidence relation. (4 declarations; Ganter & Wille 1999; Wille 2000)
- *theorem, close match* — Proves pointwise and semiconcept-injectivity characterizations of object and attribute clarification, duality and context-isomorphism invariance, and finite-attribute meet representations of finite-intent concepts. (8 declarations; Ganter & Wille 1999; Wille 2000)

**Sources**: [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2), *Formal Concept Analysis: Mathematical Foundations*; [Wille 2000](https://doi.org/10.1007/10722280_22), *Boolean Concept Logic*; [Wille 2009](https://doi.org/10.1007/978-3-642-01815-2_23), *RESTRUCTURING LATTICE THEORY: AN APPROACH BASED ON HIERARCHIES OF CONCEPTS*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Coframe Homomorphisms, Closure Systems, and Erné's Subcoframe Construction

`PaperLib.Order.CompleteLattice.CoframeHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/CoframeHom.lean) · 88 public theorems · 25 definitions · 954 lines

This module develops coframe homomorphisms (`CoframeHom`, `CoframeHomClass`) and their left adjoints (`CoframeHom.leftAdjoint`, `CoframeHom.toGaloisConnection`), set-theoretic closure systems (`Order.ClosureSystem`), and Erné's subcoframe construction inside a complete distributive lattice (`Order.CompleteDistribLattice.sInfFinSupClosureSet`, `Order.CompleteDistribLattice.sInfFinSupSubcoframe`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `CoframeHom`, `CoframeHomClass`: morphisms between complete lattices preserving finite joins (`⊔`, `⊥`) and arbitrary meets (`sInf`), dual to `FrameHom` and `FrameHomClass`.
- `CoframeHom.leftAdjoint`: the `sSup`-preserving left adjoint `y ↦ sInf {x | y ≤ f x}` of a coframe homomorphism `f : CoframeHom α β`.
- `OrderIso.toCoframeHom`: an order isomorphism between complete lattices viewed as a `CoframeHom`.
- `Order.ClosureSystem`, `Order.ClosureSystem.IsTopological`: closure systems on a type `X` (set families containing `Set.univ` and closed under `⋂₀`) and topological closure systems (additionally containing `∅` and closed under binary unions).
- `Order.ClosureSystem.toClosureOperator`, `Order.ClosureSystem.ofClosureOperator`: the bijection between closure systems on `X` and `ClosureOperator (Set X)`.
- `Order.ClosureSystem.sInfClosure`, `Order.ClosureSystem.sInfFinSupClosure`: the least closure system and least topological closure system generated by a family `𝒳 : Set (Set X)`.
- `Order.CompleteDistribLattice.finSupSet`, `Order.CompleteDistribLattice.sInfFinSupClosureSet`: finite suprema of elements from `M : Set L` and their closure under arbitrary infima inside a complete distributive lattice `L`.
- `Order.CompleteDistribLattice.sInfFinSupSubcoframe`, `Order.CompleteDistribLattice.sInfFinSupSubtypeCoframeHom`: Erné's subcoframe instance on `{x : L // x ∈ sInfFinSupClosureSet M}` and its canonical inclusion `CoframeHom`.

**Main results**

- `CoframeHom.toGaloisConnection`, `CoframeHom.leftAdjoint_id`, `CoframeHom.leftAdjoint_comp`, `CoframeHom.surjective_iff_apply_leftAdjoint_eq`, `CoframeHom.orderReflecting_iff_leftAdjoint_apply_eq`, `CoframeHom.gciOfSurjective`, `CoframeHom.giOfOrderReflecting`: Galois connection, functoriality, and insertion/coinsertion characterizations of `CoframeHom.leftAdjoint`.
- `Order.ClosureSystem.instCompleteLatticeSubtype`, `Order.ClosureSystem.IsTopological.coframe`, `Order.ClosureSystem.IsTopological.subtypeCoframeHom`: the complete lattice of closed sets of a closure system, and the coframe structure when the system is topological.
- `Order.ClosureSystem.sInfClosure_le_iff`, `Order.ClosureSystem.sInfFinSupClosure_isTopological`, `Order.ClosureSystem.sInfFinSupClosure_le_iff`: universal properties of generated (topological) closure systems.
- `Order.CompleteDistribLattice.sInf_mem_sInfFinSupClosureSet`, `Order.CompleteDistribLattice.sup_mem_sInfFinSupClosureSet`, `Order.CompleteDistribLattice.coe_sup_sInf_eq_biInf`: closure laws and binary join formula in Erné's subcoframe.
- `Order.CompleteDistribLattice.isComplemented_of_mem_finSupSet`, `Order.CompleteDistribLattice.sInfFinSupClosureSet_subset_sInf_isComplemented`, `Order.CompleteDistribLattice.exists_isCompl_residuation_of_mem_finSupSet`: preservation of complementedness and residuation along finite suprema of complemented generators.

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Complete Join- and Meet-Irreducibility and Dense Subsets

`PaperLib.Order.CompleteLattice.CompleteIrreducible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/CompleteIrreducible.lean) · 28 public theorems · 4 definitions · 258 lines

This module develops completely join-irreducible (`CompleteSupIrred`) and completely meet-irreducible (`CompleteInfIrred`) elements of a complete lattice, together with join-dense (`IsSupDense`) and meet-dense (`IsInfDense`) subsets.

**Main declarations**

- `CompleteSupIrred`, `CompleteInfIrred`: completely join-irreducible and completely meet-irreducible elements of a complete lattice, with characterizations `completeSupIrred_iff_sSup_lt` and `completeInfIrred_iff_lt_sInf`, order-dual bridges, `OrderIso` invariance (`OrderIso.completeSupIrred_iff`, `OrderIso.completeInfIrred_iff`), and implications `CompleteSupIrred.supIrred` and `CompleteInfIrred.infIrred`.
- `IsSupDense`, `IsInfDense`: join-dense and meet-dense subsets of a complete lattice, characterized via `isSupDense_iff_eq_sSup` and `isInfDense_iff_eq_sInf`, with order characterizations `IsSupDense.le_iff` and `IsInfDense.le_iff`.

**Literature-linked results**

- *theorem, exact match* — Defines completely join-irreducible and completely meet-irreducible elements and join-dense and meet-dense subsets of a complete lattice. (4 declarations; Davey & Priestley 2002; Grätzer 2011; Birkhoff 1940)
- *theorem, exact match* — Proves strict-predecessor/successor characterizations of complete join- and meet-irreducibility, OrderIso and order-dual invariance, and canonical supremum/infimum and order-reflection characterizations of join-dense and meet-dense subsets. (12 declarations; Davey & Priestley 2002; Grätzer 2011; Birkhoff 1940)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Complete Join- and Meet-Primality, Balachandran's Theorem, and Raney–Alexandroff Duality

`PaperLib.Order.CompleteLattice.CompletePrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/CompletePrime.lean) · 45 public theorems · 11 definitions · 908 lines

This module develops completely join-prime (`CompleteSupPrime`) and completely meet-prime (`CompleteInfPrime`) elements of a complete lattice, join-irreducible spatiality (`Order.IsSupSpatial`), Balachandran's equivalence in frames (`CompleteSupPrime.of_completeSupIrred`), preservation of complete distributivity under complete lattice surjections, and Raney's characterization of completely distributive spatial lattices via Alexandroff-discrete topologies (`LowerSet.alexandrovTopology`, `Order.isSupDense_completeSupPrime_iff_exists_alexandrovOpens`).

**Main declarations**

- `CompleteSupPrime`, `CompleteInfPrime`: completely join-prime and completely meet-prime elements of a complete lattice, with `CompleteSupPrime.ne_bot`, `CompleteSupPrime.supPrime`, `CompleteSupPrime.completeSupIrred`, `CompleteSupPrime.isCompactElement`, dual bridges, `OrderIso` invariance, and Balachandran's theorem `CompleteSupPrime.of_completeSupIrred` in frames.
- `Order.IsSupSpatial`: typeclass asserting that the set of completely join-irreducible elements of a complete lattice is join-dense (`IsSupDense {j : L | CompleteSupIrred j}`), with `OrderIso` invariance (`OrderIso.isSupSpatial_iff`).
- `CompletelyDistribLattice.ofCompleteLatticeHomSurjective`: complete homomorphic images of completely distributive lattices are completely distributive.
- `LowerSet.alexandrovTopology`, `LowerSet.isAlexandrovDiscrete_alexandrovTopology`, `LowerSet.opensOrderIsoLowerSet`: the Alexandroff-discrete topology of lower sets on a poset and its canonical order isomorphism onto `LowerSet P`.
- `Order.orderIsoLowerSetOfIsSupDenseCompleteSupPrime`, `Order.isSupDense_completeSupPrime_iff_exists_alexandrovOpens`: Raney's characterization of complete lattices join-generated by completely join-prime elements, together with the equivalence with complete distributivity plus `Order.IsSupSpatial` and the Davey–Priestley bridge `Order.isCompactlyGenerated_of_completelyDistrib_isSupSpatial`, `Order.isInfDense_completeInfIrred_of_isCompactlyGenerated`, `Order.Frame.minimalAxioms_of_isCompactlyGenerated`, and `Order.isCompactlyGenerated_iff_completelyDistrib_isSupSpatial_of_orderDualIso`.
- Separating witnesses on `PentagonN5` and `DedekindCut ℚ` (`Order.exists_completeSupIrred_not_completeSupPrime`, `Order.exists_isSupSpatial_and_isEmpty_completelyDistribLattice`, `DedekindCut.not_isSupSpatial_rat`).

**Literature-linked results**

- *theorem, exact match* — Defines completely join- and meet-prime elements, join-irreducibly spatial complete lattices, the Alexandroff-discrete topology of lower sets, and Raney's lower-set representation isomorphism. (8 declarations; Raney 1952; Gierz, Hofmann, Keimel et al. 1980; Picado & Pultr 2012)
- *theorem, exact match* — Proves Balachandran's equivalence between complete join-irreducibility and complete join-primality in frames, quotient preservation of complete distributivity, and Raney's characterization of lattices join-generated by complete join-primes as Alexandroff open-set lattices and as completely distributive join-spatial lattices. (10 declarations; Balachandran 1955; Raney 1952; Raney 1953; Gierz, Hofmann, Keimel et al. 1980)

**Sources**: [Raney 1952](https://doi.org/10.1090/s0002-9939-1952-0052392-3), *Completely Distributive Complete Lattices*; [Raney 1953](https://doi.org/10.1090/s0002-9939-1953-0058568-4), *A Subdirect-Union Representation for Completely Distributive Complete Lattices*; [Balachandran 1955](https://doi.org/10.4064/fm-41-1-38-41), *A characterization of ΣΔ-rings of subsets*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Completely Distributive Lattices, Prime-Continuity, and the Hofmann--Lawson Lemma

`PaperLib.Order.CompleteLattice.CompletelyDistributive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/CompletelyDistributive.lean) · 32 public theorems · 3 definitions · 593 lines

This module builds on Raney's wedge-below relation `PaperLib.Order.WedgeBelow` ($\triangleleft$, imported from `PaperLib.Order.CompleteLattice.WedgeBelow`) to formalize prime-continuous complete lattices `PaperLib.Order.IsPrimeContinuous`, bridge `PaperLib.Order.WedgeBelow` to `Order.WayBelow` and join-prime elements, develop the sup-prime density predicate `PaperLib.Order.HasEnoughSupPrimes` alongside the `sInf` characterization of `PaperLib.Order.HasEnoughInfPrimes` (reused from `PaperLib.Order.Lattice.PrimeLattice.Basic`), prove filter/ideal characterizations of `InfPrime` and `SupPrime`, establish the Hofmann--Lawson lemma producing enough meet-primes (and dually enough join-primes) from continuity and distributivity, and assemble the four-way characterization `PaperLib.Order.completelyDistribLattice_tfae` of completely distributive lattices together with concrete `[Nontrivial]` separating witnesses (including `PaperLib.Order.M3` from `PaperLib.Order.CompleteLattice.WedgeBelow`).

**Main definitions**

- `PaperLib.Order.IsPrimeContinuous`: prime-continuous complete lattices (`x = sSup {y | WedgeBelow y x}`).
- `PaperLib.Order.completelyDistribLatticeOfIsPrimeContinuous`: canonical `CompletelyDistribLattice` structure on a prime-continuous complete lattice.
- `PaperLib.Order.HasEnoughSupPrimes`: complete lattices in which every element is the supremum of the join-prime (`SupPrime`) elements below it.

**Main results**

- `PaperLib.Order.WedgeBelow.wayBelow`, `PaperLib.Order.wedgeBelow_of_supPrime_of_wayBelow`: bridges between `PaperLib.Order.WedgeBelow`, `Order.WayBelow`, and join-prime elements in a complete lattice.
- `PaperLib.Order.isPrimeContinuous_def`, `PaperLib.Order.isPrimeContinuous_iff`, `PaperLib.Order.sSup_wedgeBelow_eq_of_isPrimeContinuous`, `PaperLib.Order.instIsPrimeContinuousOfCompletelyDistribLattice`, `PaperLib.Order.isPrimeContinuous_iff_nonempty_completelyDistribLattice`, `PaperLib.Order.isPrimeContinuous_iff_iInf_iSup_eq`: API and Raney characterizations equating prime-continuity with `CompletelyDistribLattice`.
- `PaperLib.Order.hasEnoughSupPrimes_def`, `PaperLib.Order.hasEnoughSupPrimes_iff`, `PaperLib.Order.hasEnoughSupPrimes_iff_forall_not_le`, `PaperLib.Order.hasEnoughInfPrimes_iff_sInf`, `PaperLib.Order.hasEnoughInfPrimes_orderDual_iff`, `PaperLib.Order.hasEnoughSupPrimes_orderDual_iff`, `PaperLib.Order.infPrime_iff_compl_Iic_filter`, `PaperLib.Order.supPrime_iff_compl_Ici_ideal`, `PaperLib.Order.sSup_bot_or_supPrime_eq`: sup-prime and inf-prime density, order-dual bridges, filter/ideal characterizations of primes, and bottom-absorption for sup-prime joins.
- `PaperLib.Order.hasEnoughInfPrimes_of_isContinuousPreorder_distrib`, `PaperLib.Order.hasEnoughInfPrimes_of_isContinuousPreorder_frame`, `PaperLib.Order.hasEnoughSupPrimes_of_isContinuousPreorder_dual_distrib`, `PaperLib.Order.hasEnoughSupPrimes_of_isContinuousPreorder_dual_frame`: the Hofmann--Lawson lemma and its dual.
- `PaperLib.Order.isContinuousPreorder_of_isPrimeContinuous`, `PaperLib.Order.isPrimeContinuous_of_isContinuousPreorder_hasEnoughSupPrimes`, `PaperLib.Order.completelyDistribLattice_tfae`, `PaperLib.Order.completelyDistribLattice_tfae_of_frame`, `PaperLib.Order.isPrimeContinuous_iff_isContinuous_and_dual`: the GHK four-way characterization of completely distributive lattices and its frame specialization.
- `PaperLib.Order.isPrimeContinuous_bool`, `PaperLib.Order.isPrimeContinuous_set_nat`, `PaperLib.Order.M3.isContinuousPreorder`, `PaperLib.Order.M3.isContinuousPreorder_dual`, `PaperLib.Order.M3.not_distrib`, `PaperLib.Order.M3.not_isPrimeContinuous`, `PaperLib.Order.M3.not_hasEnoughSupPrimes`: positive `[Nontrivial]` witnesses on `Bool` and `Set ℕ`, and negative sharpness witnesses on `PaperLib.Order.M3`.

**Literature-linked results**

- *theorem, exact match* — Defines prime-continuous complete lattices (every element is the supremum of elements wedge-below it) and complete lattices with enough join-primes. (3 declarations; Raney 1952; Gierz, Hofmann, Keimel et al. 1980; Hofmann & Lawson 1978)
- *theorem, exact match* — Proves Raney's theorem equating complete distributivity and prime-continuity, the Hofmann-Lawson lemma supplying enough meet-primes in distributive continuous lattices, and the four-way TFAE characterization of completely distributive lattices and frames. (10 declarations; Raney 1952; Raney 1960; Gierz, Hofmann, Keimel et al. 1980; Hofmann & Lawson 1978)

**Sources**: [Raney 1952](https://doi.org/10.1090/s0002-9939-1952-0052392-3), *Completely Distributive Complete Lattices*; [Raney 1960](https://doi.org/10.1090/s0002-9947-1960-0120171-3), *Tight Galois Connections and Complete Distributivity*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Hofmann & Lawson 1978](https://doi.org/10.1090/s0002-9947-1978-0515540-7), *The Spectral Theory of Distributive Continuous Lattices*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Lexicographic Complexity Pairs and Upper Complexity Tails

`PaperLib.Order.CompleteLattice.ComplexityTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/ComplexityTail.lean) · 36 public theorems · 2 definitions · 415 lines

This module introduces lexicographic complexity pairs $L_{r, c}(x) := (r(x), c(x))$ in $\beta \times_{\mathrm{lex}} \gamma$ (`Order.lexRank`) and upper complexity tails $T_{r, c}(n, i) := \{x \in \alpha \mid (n, i) \le_{\mathrm{lex}} (r(x), c(x))\}$ (`Order.complexityTail`) associated with primary and secondary valuation maps $r : \alpha \to \beta$ and $c : \alpha \to \gamma$. It establishes threshold antitonicity, bottom and top-bottom fiber evaluations, rule-preservation theorems across lexicographically non-decreasing transitions, binary maximum rules, extended-natural $+1$ rank shifts in $\mathbb{N}_\infty$, stratified `Order.groundedRank` transitions, sub-threshold membership invariance under closure operators and idempotent poset monads on `Set α`, and concrete separating witnesses on $\mathbb{N}$ and $\mathbb{N} \oplus \mathrm{Bool}$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.lexRank`: the lexicographic complexity pair `toLex (r x, c x) : β ×ₗ γ`.
- `Order.complexityTail`: the upper lexicographic complexity tail `{x : α | toLex (n, i) ≤ lexRank r c x}`.

**Main results**

- `Order.toLex_le_lexRank_iff`, `Order.lexRank_lt_toLex_iff`, `Order.lexRank_le_lexRank_iff`, `Order.lexRank_lt_lexRank_iff`: lexicographic order characterizations of `Order.lexRank`.
- `Order.mem_complexityTail_iff`, `Order.complexityTail_anti`, `Order.le_rank_of_mem_complexityTail`, `Order.notMem_complexityTail_iff`, `Order.complexityTail_bot_bot`, `Order.complexityTail_top_bot`, `Order.complexityTail_zero_zero`, `Order.complexityTail_top_zero`: membership, antitonicity, and boundary fiber evaluations for `Order.complexityTail`.
- `Order.mem_complexityTail_of_le`, `Order.mem_complexityTail_of_max_left`, `Order.mem_complexityTail_of_max_right`, `Order.mem_complexityTail_add_of_max`, `Order.mem_complexityTail_of_max_add_left`, `Order.mem_complexityTail_of_max_add_right`: lexicographic and binary-maximum preservation rules for `Order.complexityTail`.
- `Order.mem_complexityTail_of_le_of_add_one_le`, `Order.mem_complexityTail_of_add_one_le`, `Order.mem_complexityTail_top_bot_of_max_left`, `Order.mem_complexityTail_top_bot_of_max_right`, `Order.mem_complexityTail_top_bot_of_add_one_le`, `Order.mem_complexityTail_groundedRank_of_rel_zero`, `Order.mem_complexityTail_groundedRank_of_rel_succ`: extended-natural $+1$ rank-shift, $(\top, \bot)$ preservation, and stratified `Order.groundedRank` transition rules for `Order.complexityTail`.
- `Order.IsIdempotentPosetMonad.mem_iff_of_lt_complexityTail`, `Order.mem_closure_iff_of_lt_complexityTail`: sub-threshold membership invariance under idempotent poset monads and closure operators on `Set α`.
- `Order.mem_complexityTail_natCast_one`, `Order.notMem_complexityTail_natCast_zero`, `Order.mem_complexityTail_inl_one_chainCycle`, `Order.notMem_complexityTail_inl_zero_chainCycle`: concrete separating and directed-graph realization witnesses on $\mathbb{N}$ and $\mathbb{N} \oplus \mathrm{Bool}$.

**Literature-linked results**

- *theorem, close match* — Defines lexicographic valuation pairs in beta x_lex gamma and upper lexicographic complexity tails {x | (n, i) &lt;=_lex (r x, c x)}. (2 declarations; Davey & Priestley 2002; Grätzer 2011; Birkhoff 1940)
- *theorem, close match* — Establishes lexicographic unfolding, threshold antitonicity, sub-threshold invariance under closure operators and idempotent poset monads, and binary-max, ENat +1, and stratified grounded-rank tail propagation rules. (12 declarations; Davey & Priestley 2002; Grätzer 2011; Gierz, Hofmann, Keimel et al. 1980; Jech 2003)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Context Closure Operators, Closed-Set Isomorphisms, and Dense Generating Maps

`PaperLib.Order.CompleteLattice.ContextClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/ContextClosure.lean) · 26 public theorems · 4 definitions · 426 lines

This module develops closure-operator characterizations and canonical representations of formal concept lattices (`Concept α β r`, `extentClosure r`, and `intentClosure r`) on arbitrary binary relations `r : α → β → Prop` across universe levels:

1. **Membership and closed-set characterizations**: explicit element-wise formulas for `extentClosure r` and `intentClosure r` (`Concept.mem_extentClosure_iff`, `Concept.mem_intentClosure_iff`) and identifications between `(extentClosure r).Closeds`, `Order.IsExtent r`, `(intentClosure r).Closeds`, and `Order.IsIntent r` (`Order.mem_closeds_extentClosure_iff`, `Order.mem_closeds_intentClosure_iff`, `Order.isClosed_extentClosure_iff_isExtent`, `Order.isClosed_intentClosure_iff_isIntent`).
2. **Three-way order isomorphism triangle**: canonical order isomorphisms among the three representations of a concept lattice:
- `Concept.conceptOrderIsoExtentCloseds`: `Concept α β r ≃o (extentClosure r).Closeds`;
- `Concept.conceptOrderIsoIntentClosedsDual`: `Concept α β r ≃o ((intentClosure r).Closeds)ᵒᵈ`;
- `Order.extentClosedsOrderIsoIntentClosedsDual`: `(extentClosure r).Closeds ≃o ((intentClosure r).Closeds)ᵒᵈ`, together with triangle compatibility `Concept.conceptOrderIsoExtentCloseds_trans`.
3. **Join- and meet-density and the Basic Theorem of Formal Concept Analysis**: proves that every concept is the join of its object concepts `Concept.ofObject r a` (`Concept.eq_biSup_ofObject`) and the meet of its attribute concepts `Concept.ofAttribute r b` (`Concept.eq_biInf_ofAttribute`), that `Set.range (Concept.ofObject r)` is join-dense and `Set.range (Concept.ofAttribute r)` is meet-dense (`Concept.isSupDense_range_ofObject`, `Concept.isInfDense_range_ofAttribute`), and reconstructs any complete lattice `L` equipped with maps `f : α → L`, `g : β → L` having join-dense and meet-dense ranges as `L ≃o Concept α β (fun a b ↦ f a ≤ g b)` (`Concept.orderIsoOfDenseMaps`).
4. **Non-vacuity witnesses**: concrete instances verifying density and closed-set identifications on Boolean contexts.

**Main declarations**

- `Concept.mem_extentClosure_iff`, `Concept.mem_intentClosure_iff`
- `Order.mem_closeds_extentClosure_iff`, `Order.mem_closeds_intentClosure_iff`, `Order.isClosed_extentClosure_iff_isExtent`, `Order.isClosed_intentClosure_iff_isIntent`
- `Order.extentClosedsOrderIsoIntentClosedsDual`, `Order.extentClosedsOrderIsoIntentClosedsDual_apply`, `Order.extentClosedsOrderIsoIntentClosedsDual_symm_apply`
- `Concept.conceptOrderIsoExtentCloseds`, `Concept.conceptOrderIsoExtentCloseds_apply`, `Concept.conceptOrderIsoExtentCloseds_symm_apply`
- `Concept.conceptOrderIsoIntentClosedsDual`, `Concept.conceptOrderIsoIntentClosedsDual_apply`, `Concept.conceptOrderIsoIntentClosedsDual_symm_apply`, `Concept.conceptOrderIsoExtentCloseds_trans`
- `Concept.eq_biSup_ofObject`, `Concept.eq_biInf_ofAttribute`, `Concept.isSupDense_range_ofObject`, `Concept.isInfDense_range_ofAttribute`
- `Concept.orderIsoOfDenseMaps`, `Concept.orderIsoOfDenseMaps_apply_extent`, `Concept.orderIsoOfDenseMaps_apply_intent`, `Concept.orderIsoOfDenseMaps_apply_left`, `Concept.orderIsoOfDenseMaps_apply_right`, `Concept.orderIsoOfDenseMaps_symm_apply`, `Concept.orderIsoOfDenseMaps_symm_apply_eq_sInf`

**Literature-linked results**

- *theorem, exact match* — Defines the canonical order isomorphisms among formal concept lattices, closed extents, and dual closed intents, together with the concept-lattice isomorphism induced by join-dense and meet-dense generating maps. (4 declarations; Ganter & Wille 1999; Wille 2009; Davey & Priestley 2002)
- *theorem, exact match* — Proves closed-set characterizations of extents and intents, commutativity of the extent/intent closed-set isomorphism triangle, join-density of object concepts and meet-density of attribute concepts, and dense-map concept lattice reconstruction. (11 declarations; Ganter & Wille 1999; Wille 2009; Davey & Priestley 2002)

**Sources**: [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2), *Formal Concept Analysis: Mathematical Foundations*; [Wille 2009](https://doi.org/10.1007/978-3-642-01815-2_23), *RESTRUCTURING LATTICE THEORY: AN APPROACH BASED ON HIERARCHIES OF CONCEPTS*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*


### Down-Complete Sublattices, Down-Interpretations, and Up-Interpretations

`PaperLib.Order.CompleteLattice.DcSublattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/DcSublattice.lean) · 65 public theorems · 9 definitions · 876 lines

This module develops down-complete sublattices (`Order.IsDcSublattice`, `DcSublattice`) of a partially ordered set or complete lattice `L`—subsets `S : Set L` that form a complete lattice under the restricted order without necessarily inheriting the ambient lattice meets or joins—along with the lower and upper approximation operators `DcSublattice.downInterp` and `DcSublattice.upInterp`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.IsDcSublattice`: predicate asserting that every subset of `S : Set L` admits both a least upper bound and a greatest lower bound in `S` under the restricted order.
- `DcSublattice`: `SetLike`-bundled down-complete sublattice (`DcSublattice.ofSet`, `DcSublattice.ofOrderEmbedding`, `DcSublattice.ofCompleteSublattice`, `DcSublattice.instTop`) equipping `S` with an intrinsic `CompleteLattice S` instance (`DcSublattice.instCompleteLatticeCoe`) via the restricted order.
- `DcSublattice.downInterp`, `DcSublattice.upInterp`: lower approximation `sSup {y : S | (y : L) ≤ x}` and upper approximation `sInf {y : S | x ≤ (y : L)}` in `S`.
- `Order.diamondFourFinThreeSet`, `Order.mThreeFinThreeSet`: explicit finite subsets of `Set (Fin 3)` providing strict generalization and non-distributive sharpness examples.

**Main results**

- `Order.IsDcSublattice.nonempty`, `Order.isDcSublattice_iff_forall_exists_isLUB`, `Order.isDcSublattice_iff_forall_exists_isGLB`, `Order.isDcSublattice_of_orderEmbedding`, `Order.isDcSublattice_of_finite`, `Order.isDcSublattice_univ`, `CompleteSublattice.isDcSublattice`: equivalences, nonemptiness, and closure/inheritance criteria for down-complete sublattices.
- `DcSublattice.downInterp_coe`, `DcSublattice.upInterp_coe`, `DcSublattice.downInterp_mono`, `DcSublattice.upInterp_mono`, `DcSublattice.downInterp_le_upInterp`, `DcSublattice.downInterp_bot`, `DcSublattice.downInterp_top`, `DcSublattice.upInterp_bot`, `DcSublattice.upInterp_top`: fixed-point, monotonicity, ordering, and extremum laws.
- `DcSublattice.sSup_eq_downInterp_sSup`, `DcSublattice.sInf_eq_downInterp_sInf`, `DcSublattice.sSup_eq_upInterp_sSup`, `DcSublattice.sInf_eq_upInterp_sInf`, `DcSublattice.coe_inf_le_inf`, `DcSublattice.sup_le_coe_sup`, `DcSublattice.sSup_downInterp_image_le`, `DcSublattice.downInterp_sInf_le`, `DcSublattice.sSup_upInterp_image_le`, `DcSublattice.upInterp_sInf_le`: intrinsic extremum identities and lax bounds on ambient meets and joins.
- `DcSublattice.downInterp_inf`, `DcSublattice.downInterp_finset_inf`, `DcSublattice.downInterp_sInf_of_finite`, `DcSublattice.upInterp_sup`, `DcSublattice.upInterp_finset_sup`, `DcSublattice.upInterp_sSup_of_finite`, `DcSublattice.inf_sSup_eq_of_finite_distrib`, `DcSublattice.sup_sInf_eq_of_finite_distrib`: finite meet/join commutation under infinite distributivity and automatic verification in finite distributive dc-sublattices.
- `DcSublattice.upInterp_eq_inv_downInterp_inv`, `DcSublattice.downInterp_eq_inv_upInterp_inv`: duality under `S`-invariant antitone involutions.
- `Order.isDcSublattice_diamondFourFinThreeSet`, `Order.not_isDcSublattice_finThreeWithoutBot`, `Order.isDcSublattice_mThreeFinThreeSet`, `DcSublattice.diamondFourFinThree_not_supClosed`, `DcSublattice.not_downInterp_coe_le_diamondFourFinThree`, `DcSublattice.downInterp_inf_ne_of_mThreeFinThree`: separating witnesses in `Set (Fin 3)` establishing strict generalization over sublattices, failure of `(S.downInterp x : L) ≤ x`, and sharpness of the distributivity hypothesis for meet commutation.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### The Divisibility Complete Lattice on the Natural Numbers

`PaperLib.Order.CompleteLattice.Divisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/Divisibility.lean) · 44 public theorems · 3 definitions · 590 lines

This module equips the natural numbers (including `0`) with the divisibility relation `m ∣ n` via the wrapper type `Nat.DvdOrder`, constructing its computable `DistribLattice` and `BoundedOrder` instances (`⊥ = 1`, `⊤ = 0`, `⊓ = Nat.gcd`, `⊔ = Nat.lcm`) together with its `CompleteLattice` structure. We construct the canonical order isomorphism `Nat.dvdOrderIsoIdealIntDual` onto the dual ideal lattice `(Ideal ℤ)ᵒᵈ`, characterize disjointness via coprimality, atoms via prime numbers, and join-prime (`SupPrime`) elements via `0` and prime powers `p ^ k` (`k ≥ 1`), establish join-density of join-prime elements, and prove that `Nat.DvdOrder` fails the infinite-distributive frame law on the odd primes. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Nat.DvdOrder`: natural numbers ordered by divisibility `x.val ∣ y.val`, equipped with `DistribLattice`, `BoundedOrder`, and `CompleteLattice` instances.
- `Nat.DvdOrder.equivNat`: canonical bijection `Nat.DvdOrder ≃ ℕ`.
- `Nat.dvdOrderIsoIdealIntDual`: canonical order isomorphism `Nat.DvdOrder ≃o (Ideal ℤ)ᵒᵈ` sending `x` to `OrderDual.toDual (Ideal.span {(x.val : ℤ)})`.

**Main results**

- `Nat.DvdOrder.le_iff_dvd`, `Nat.DvdOrder.lt_iff_dvd_and_ne`, `Nat.DvdOrder.inf_val`, `Nat.DvdOrder.sup_val`, `Nat.DvdOrder.dvd_sInf_val_iff`, `Nat.DvdOrder.sSup_val_dvd_iff`, `Nat.DvdOrder.sInf_eq_top_iff`, `Nat.DvdOrder.sSup_val_of_finite`, `Nat.DvdOrder.sSup_ne_top_iff`, `Nat.DvdOrder.sSup_eq_top_iff`: order and complete-lattice API for `Nat.DvdOrder`.
- `Nat.ideal_span_gcd_int`, `Nat.ideal_span_lcm_int`: ideal sum and intersection formulas over `ℤ` induced by `Nat.dvdOrderIsoIdealIntDual`.
- `Nat.DvdOrder.disjoint_iff_coprime`, `Nat.DvdOrder.isAtom_iff_prime`: characterizations of lattice disjointness as `Nat.Coprime` and atoms as `Nat.Prime`.
- `Nat.DvdOrder.supPrime_iff_disjoint`, `Nat.DvdOrder.supPrime_iff_eq_top_or_prime_pow`, `Nat.DvdOrder.sSup_supPrime_le_eq`, `Nat.DvdOrder.exists_subset_supPrime_sSup_eq`, `Nat.DvdOrder.exists_subset_top_or_prime_pow_sSup_eq`: characterizations and join-density of join-prime elements in `Nat.DvdOrder`.
- `Nat.DvdOrder.sSup_primes_eq_top`, `Nat.DvdOrder.sSup_odd_primes_eq_top`, `Nat.DvdOrder.ofNat_two_inf_sSup_odd_primes_ne_biSup_inf`, `Nat.DvdOrder.isEmpty_frame`: suprema of primes and odd primes equal `⊤` (`0`), refuting the frame infinite-distributive law.

**Literature-linked results**

- *theorem, exact match* — Defines the divisibility complete distributive lattice Nat.DvdOrder on N (with 1 as bottom, 0 as top, gcd as meet, and lcm as join) and its order isomorphism onto the dual ideal lattice (Ideal Z)^od. (5 declarations; Davey & Priestley 2002; Grätzer 2011; Birkhoff 1940)
- *theorem, exact match* — Proves characterizations of disjointness via coprimality, atoms via primes, and join-primes via 0 and prime powers, join-density of join-primes, and failure of the frame law 2 gcd (lcm_{p odd} p) != lcm_{p odd} (2 gcd p). (8 declarations; Davey & Priestley 2002; Grätzer 2011; Picado & Pultr 2012)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Reduced Contexts and Wille's Fundamental Theorem of Formal Concept Analysis

`PaperLib.Order.CompleteLattice.FormalConcept` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/FormalConcept.lean) · 51 public theorems · 8 definitions · 799 lines

This module develops reduced formal contexts (`Concept.IsObjectReducible`, `Concept.IsAttributeReducible`, `Concept.IsReduced`), context isomorphisms (`Concept.orderIsoCongr`), and Wille's Fundamental Theorem of Formal Concept Analysis (Part II): reconstructing a complete lattice from any join-dense and meet-dense pair of subsets (`Concept.orderIsoOfSupDenseInfDense`), specializing to its complete irreducibles (`Concept.orderIsoOfCompleteIrred`), proving that the canonical irreducible context is reduced (`Concept.isReduced_completeIrred`), and establishing uniqueness of reduced contexts up to context isomorphism (`Concept.exists_equiv_of_isReduced_orderIso`, `Concept.exists_equiv_completeIrred_of_isReduced`).

**Main declarations**

- `Concept.orderIsoOfSupDenseInfDense`: canonical order isomorphism `L ≃o Concept J M (fun x y ↦ (x : L) ≤ (y : L))` for join-dense `J` and meet-dense `M`.
- `Concept.IsObjectReducible`, `Concept.IsAttributeReducible`, `Concept.IsReduced`: reducibility of objects and attributes in a formal context `r : X → Y → Prop`, with bijections `Concept.equivCompleteSupIrredOfIsReduced` and `Concept.equivCompleteInfIrredOfIsReduced` between objects/attributes of a reduced context and completely join- and meet-irreducible concepts.
- `Concept.orderIsoCongr`: order isomorphism `Concept X₁ Y₁ r₁ ≃o Concept X₂ Y₂ r₂` induced by a context isomorphism `(eX, eY)`.
- `Concept.orderIsoOfCompleteIrred`, `Concept.isReduced_completeIrred`, `Concept.exists_equiv_of_isReduced_orderIso`, `Concept.exists_equiv_completeIrred_of_isReduced`: Wille's Fundamental Theorem of Formal Concept Analysis (Part II) and uniqueness of reduced formal contexts.

**Literature-linked results**

- *theorem, exact match* — Defines object/attribute reducibility and reduced formal contexts, context-congruence order isomorphisms, and Wille's canonical concept-lattice reconstructions from dense subsets and from complete irreducibles. (8 declarations; Wille 2009; Wille 1999; Davey & Priestley 2002)
- *theorem, exact match* — Proves Wille's characterization of completely join/meet-irreducible concepts via irreducible objects/attributes, reducedness of the canonical irreducible context (J(L), M(L), &lt;=), and uniqueness of reduced contexts up to context isomorphism when CompleteSupIrred/CompleteInfIrred are dense. (5 declarations; Wille 2009; Wille 1999; Davey & Priestley 2002; Gr\"atzer 2003)

**Sources**: [Wille 2009](https://doi.org/10.1007/978-3-642-01815-2_23), *RESTRUCTURING LATTICE THEORY: AN APPROACH BASED ON HIERARCHIES OF CONCEPTS*; [Wille 1999](https://doi.org/10.1016/s1571-0653(04)00049-6), *Formal Concept Analysis*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Gr\"atzer 2003, *General lattice theory. With appendices with B. A. Davey, R. Freese, B. Ganter, M. Greferath, P. Jipsen, H. A. Priestley, H. Rose, E. T. Schmidt, S. E. Schmidt, F. Wehrung and R. Wille*


### Predecessor Operators, Accessibility, and Stratified Grounded Rank

`PaperLib.Order.CompleteLattice.GroundedRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/GroundedRank.lean) · 78 public theorems · 8 definitions · 832 lines

Flags: 1 formalization caveat

This module develops monotone predecessor operators of binary relations and directed graphs on power-set complete lattices, Knaster–Tarski least fixed-point and inflationary fixed-point characterizations of `Acc`, coinductive and cyclic ungroundedness criteria, relative predecessor closure and stratified `ENat`-valued grounded rank for pairs of binary relations, unconditional complete-lattice rank unfolding equations with finite-list and small-arity specializations, and concrete `Digraph` realizations separating locally finite from infinitely branching predecessor relations.

**Main declarations**

- `Order.accStepOrderHom`: monotone predecessor operator $\Phi_r : \mathcal{P}(\alpha) \to \mathcal{P}(\alpha)$ of a binary relation $r$, whose Knaster–Tarski least fixed point `OrderHom.lfp` equals $\{x \mid \mathrm{Acc}\;r\;x\}$ (`Acc`).
- `Order.RelGrounded`, `Order.relGroundedStepOrderHom`, `Order.groundedStratum`, `Order.groundedRank`: relative weight-$0$ accessible closure $Z_{r_0, r_1}(B)$, finite-rank strata $S_k(r_0, r_1)$, and complete-lattice `ENat`-valued stratified grounded rank $\rho_{r_0, r_1}$ satisfying unconditional supremum unfolding equations.
- `Order.chainCycleZeroDigraph`, `Order.chainCycleSuccDigraph`, `Order.omegaFanDigraph`: concrete `Digraph` constructions realizing all finite grounded ranks, cyclic rank $\top$, and an infinitely branching accessible vertex of rank $\top$.

**Literature-linked results**

- *theorem, close match* — Defines the monotone predecessor operator of a binary relation, relative accessibility closure RelGrounded, finite-rank strata, ENat-valued stratified grounded rank (totalized to top when ungrounded or of infinite rank), and separating digraphs. (8 declarations; Tarski 1955; Aczel 1977; Moschovakis 1974; Jech 2003)
- *theorem, close match* — Proves Knaster-Tarski lfp characterizations of Acc and RelGrounded, coinductive ungroundedness criteria, exact coincidence of finite grounded rank with accessibility under finite predecessor branching, unconditional ENat supremum rank unfolding, and infinite-branching separation via omegaFanDigraph. (10 declarations; Tarski 1955; Aczel 1977; Moschovakis 1974; Jech 2003)

**Sources**: [Tarski 1955](https://doi.org/10.2140/pjm.1955.5.285), *A lattice-theoretical fixpoint theorem and its applications*; [Moschovakis 1974](https://doi.org/10.1016/s0049-237x(08)x7092-2), *Elementary Induction on Abstract Structures*; [Aczel 1977](https://doi.org/10.1016/s0049-237x(08)71120-0), *An Introduction to Inductive Definitions*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*


### Upper-Continuous Complete Lattices, Idioms, and Idiom Morphisms

`PaperLib.Order.CompleteLattice.Idiom.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/Idiom/Defs.lean) · 54 public theorems · 5 definitions · 782 lines

This module develops upper-continuous complete lattices (`PaperLib.Order.IsUpperContinuous`), idioms (`PaperLib.Idiom.IsIdiom`, also known as upper-continuous modular complete lattices or modular preframes), their closure under products, order isomorphisms, homomorphic quotients, and order intervals (`Set.Iic`, `Set.Ici`, `Set.Icc`), the characterization of frames among idioms by binary lattice distributivity, concrete non-distributive submodule idiom witnesses, and idiom morphisms and quotients (`FrameHom`, `PaperLib.Idiom.IsIdiomQuotient`).

**Main definitions**

- `PaperLib.Idiom.Ici.instCompleteLattice`: complete lattice structure on upper ray intervals `Set.Ici a`.
- `PaperLib.Idiom.IsIdiom`, `PaperLib.Idiom.frameOfIsUpperContinuousOfDistrib`: idioms and promotion of distributive upper-continuous complete lattices to `Order.Frame`.
- `PaperLib.Idiom.fstFrameHom`, `PaperLib.Idiom.sndFrameHom`, `PaperLib.Idiom.IsIdiomQuotient`: coordinate projection morphisms and surjective idiom quotients.

**Main results**

- `PaperLib.Idiom.Ici.coe_sSup`, `PaperLib.Idiom.Ici.coe_sSup_of_nonempty`, `PaperLib.Idiom.Ici.coe_iSup`, `PaperLib.Idiom.Ici.coe_iSup_of_nonempty`, `PaperLib.Idiom.Ici.coe_biSup`, `PaperLib.Idiom.Ici.coe_sInf`, `PaperLib.Idiom.Ici.coe_iInf`, `PaperLib.Idiom.Ici.coe_biInf`: coercion simp API on upper ray intervals `[a, ⊤]`.
- `PaperLib.Idiom.isUpperContinuous_of_inf_sSup_directed_le`, `PaperLib.Idiom.isUpperContinuous_iff_nonempty_directed`, `PaperLib.Idiom.inf_sSup_directed_eq`, `PaperLib.Idiom.sSup_inf_directed_eq`, `PaperLib.Idiom.inf_iSup_directed_eq`, `PaperLib.Idiom.iSup_inf_directed_eq`, `PaperLib.Idiom.disjoint_sSup_right_of_directedOn`, `PaperLib.Idiom.disjoint_sSup_left_of_directedOn`, `PaperLib.Idiom.inf_sSup_eq_iSup_finset_sup`, `PaperLib.Idiom.isUpperContinuous_iff_inf_sSup_eq_iSup_finset_sup`, `PaperLib.Idiom.inf_sSup_pair_eq_directedOn`, `PaperLib.Idiom.orderIso_isUpperContinuous`, `PaperLib.Idiom.orderIso_isUpperContinuous_iff`: upper-continuous complete lattices, directed and finite-join commutation laws, and order-isomorphism invariance.
- `PaperLib.Idiom.instIsUpperContinuousOfFrame`, `PaperLib.Idiom.isUpperContinuous_of_wellFoundedGT`, `PaperLib.Idiom.instIsUpperContinuousProd`, `PaperLib.Idiom.instIsUpperContinuousPi`, `PaperLib.Idiom.Iic.instIsUpperContinuous`, `PaperLib.Idiom.Ici.instIsUpperContinuous`, `PaperLib.Idiom.Icc.instIsUpperContinuous`: upper-continuity instances for algebraic lattices, frames, products, and closed/ray intervals.
- `PaperLib.Idiom.isIdiom_iff`, `PaperLib.Idiom.orderIso_isIdiom`, `PaperLib.Idiom.orderIso_isIdiom_iff`, `PaperLib.Idiom.instIsIdiomOfIsCompactlyGenerated`, `PaperLib.Idiom.instIsIdiomOfFrame`, `PaperLib.Idiom.isIdiom_of_wellFoundedGT`, `PaperLib.Idiom.isIdiom_submodule`, `PaperLib.Idiom.isIdiom_ideal`, `PaperLib.Idiom.instIsModularLatticeProd`, `PaperLib.Idiom.instIsIdiomProd`, `PaperLib.Idiom.instIsModularLatticePi`, `PaperLib.Idiom.instIsIdiomPi`, `PaperLib.Idiom.Iic.instIsIdiom`, `PaperLib.Idiom.Ici.instIsIdiom`, `PaperLib.Idiom.Icc.instIsIdiom`: idiom characterizations and canonical algebraic, localic, submodule, ideal, product, and interval instances.
- `PaperLib.Idiom.forall_inf_sSup_eq_iff_distrib`, `PaperLib.Idiom.exists_frame_iff_distrib`, `PaperLib.Idiom.submodule_not_distrib_prod_self`, `PaperLib.Idiom.not_distrib_submodule_zmod_two_prod`, `PaperLib.Idiom.not_exists_frame_submodule_zmod_two_prod`, `PaperLib.Idiom.isIdiom_and_not_distrib_submodule_zmod_two_prod`, `PaperLib.Idiom.exists_isIdiom_not_distrib`: characterization of frames among idioms via binary lattice distributivity and non-distributive submodule idiom separation witnesses.
- `PaperLib.Idiom.frameHom_isModularLattice_of_surjective`, `PaperLib.Idiom.frameHom_isUpperContinuous_of_surjective`, `PaperLib.Idiom.frameHom_isIdiom_of_surjective`, `PaperLib.Idiom.isIdiomQuotient_def`, `PaperLib.Idiom.isIdiomQuotient_iff`, `PaperLib.Idiom.IsIdiomQuotient.id`, `PaperLib.Idiom.IsIdiomQuotient.comp`, `PaperLib.Idiom.orderIso_isIdiomQuotient`, `PaperLib.Idiom.IsIdiomQuotient.isModularLattice`, `PaperLib.Idiom.IsIdiomQuotient.isUpperContinuous`, `PaperLib.Idiom.IsIdiomQuotient.isIdiom`, `PaperLib.Idiom.isIdiomQuotient_fst`, `PaperLib.Idiom.isIdiomQuotient_snd`: quotient preservation of modularity, upper continuity, and idiom structure.

**Sources**: [Călugăreanu 2000](https://doi.org/10.1007/978-94-015-9588-9), *Lattice Concepts of Module Theory*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Simmons 1988](https://doi.org/10.1112/blms/20.1.16), *The Gabriel Dimension and Cantor-Bendixson Rank of a Ring*


### Intervals, Diamond Similarity, Essential Elements, and Condition `C₁` in Idioms

`PaperLib.Order.CompleteLattice.Idiom.Essential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/Idiom/Essential.lean) · 146 public theorems · 26 definitions · 1,438 lines

This module develops closed intervals (`NonemptyInterval α`), diamond similarity, simple, complemented, weakly atomic, uniform, and semisimple intervals, essential elements, relative pseudocomplements, maximal essential extensions, condition `C₁`, and the Cantor–Bendixson essential infimum (`PaperLib.Idiom.essentialInf`) and socle (`PaperLib.Idiom.atomSup`) in idioms.

**Main definitions**

- `PaperLib.Idiom.mkInterval`, `PaperLib.Idiom.trivialIntervals`: interval constructor and trivial intervals.
- `PaperLib.Idiom.IsSimilar`, `PaperLib.Idiom.IsSimple`, `PaperLib.Idiom.simpleIntervals`, `PaperLib.Idiom.IsComplemented`, `PaperLib.Idiom.IsComplementedIn`, `PaperLib.Idiom.IsWeaklyAtomicInterval`, `PaperLib.Idiom.IsWeaklyAtomic`, `PaperLib.Idiom.IsInfPrimeElem`, `PaperLib.Idiom.IsIndepOver`, `PaperLib.Idiom.IsIndepFamilyOver`: interval and lattice predicates and relative supremum independence.
- `PaperLib.Idiom.IsEssentialInInterval`, `PaperLib.Idiom.IsRelPseudocomplement`, `PaperLib.Idiom.IsEssentiallyClosedIn`, `PaperLib.Idiom.IsMaxEssentialExtIn`, `PaperLib.Idiom.IsC1`, `PaperLib.Idiom.IsC1Lattice`: essential elements, relative pseudocomplements, maximal essential extensions, and condition `C₁`.
- `PaperLib.Idiom.essentialInf`, `PaperLib.Idiom.atomSup`, `PaperLib.Idiom.IsSemisimple`, `PaperLib.Idiom.IsSemisimpleFinite`, `PaperLib.Idiom.IsUniform`, `PaperLib.Idiom.HasFiniteUniformDim`: essential infimum, socle, semisimplicity, uniformity, and finite uniform dimension.

**Main results**

- `PaperLib.Idiom.IsSimilar.orderIso`, `PaperLib.Idiom.IsSimilar.exists_le_isSimilar`, `PaperLib.Idiom.IsSimilar.exists_bot_subinterval_isSimilar_and_isEssentialIn_iff`: modular diamond-similarity isomorphism and subinterval transport.
- `PaperLib.Idiom.exists_le_isRelPseudocomplement`, `PaperLib.Idiom.exists_isMaxEssentialExtIn`, `PaperLib.Idiom.IsC1.isComplementedIn_of_isEssentiallyClosedIn`, `PaperLib.Idiom.submodule_isEssentialInInterval_bot_top_iff`, `PaperLib.Idiom.submodule_isEssentialInInterval_bot_iff_comap_subtype`, `PaperLib.Idiom.submodule_isC1Lattice_iff_isExtending`: Zorn existence of relative pseudocomplements and maximal essential extensions, condition `C₁`, and submodule bridges.
- `PaperLib.Idiom.essentialInf_eq_atomSup`, `PaperLib.Idiom.isEssentialInInterval_essentialInf_of_wellFoundedLT`, `PaperLib.Idiom.submodule_atomSup_bot_eq_socle`, `PaperLib.Idiom.IsComplemented.isSemisimple_of_isWeaklyAtomic`, `PaperLib.Idiom.submodule_top_isUniform_iff`, `PaperLib.Idiom.exists_essential_uniform_not_complemented_zmod_four`: socle–essential-infimum equality, semisimplicity, uniformity, and separation benchmark on `Submodule ℤ (ZMod 4)`.

**Sources**: [Călugăreanu 2000](https://doi.org/10.1007/978-94-015-9588-9), *Lattice Concepts of Module Theory*; [Mohamed & Müller 1990](https://doi.org/10.1017/cbo9780511600692), *Continuous and Discrete Modules*; [Simmons 1988](https://doi.org/10.1112/blms/20.1.16), *The Gabriel Dimension and Cantor-Bendixson Rank of a Ring*


### Nuclei, Prenuclei, Fixed-Point Idioms, and Simmons's Division-Set Frame

`PaperLib.Order.CompleteLattice.Idiom.Nucleus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/Idiom/Nucleus.lean) · 164 public theorems · 22 definitions · 1,491 lines

This module develops nuclei and prenuclei on complete lattices and idioms (`PaperLib.Idiom.IsIdiom`), the fixed-point idiom `PaperLib.Idiom.FixedPoints j` and surjective quotient morphism `PaperLib.Idiom.quotientHom j`, the prenucleus lattice and Knaster–Tarski idempotent closure `PaperLib.Idiom.Prenucleus.idempotentClosure`, Simmons's interval-preserving nucleus `PaperLib.Idiom.chi` and collapsing nuclei `PaperLib.Idiom.collapseSet` / `PaperLib.Idiom.collapse`, abstract/basic/congruence/pre-division/division interval sets (`PaperLib.Idiom.DivisionSet`), Simmons's order isomorphism `PaperLib.Idiom.orderIsoDivisionSet : Nucleus A ≃o DivisionSet A`, and the induced `Order.Frame` structures on `PaperLib.Idiom.DivisionSet A` and `Nucleus A`.

**Main definitions**

- `PaperLib.Idiom.FixedPoints`, `PaperLib.Idiom.toFixedPoints`, `PaperLib.Idiom.giFixedPoints`, `PaperLib.Idiom.quotientHom`: fixed-point complete lattice and idiom of a nucleus and its surjective idiom quotient morphism.
- `PaperLib.Idiom.Prenucleus`, `PaperLib.Idiom.Prenucleus.comp`, `PaperLib.Idiom.toPrenucleus`, `PaperLib.Idiom.Prenucleus.directedSup`, `PaperLib.Idiom.Prenucleus.idempotentClosure`: bundled prenuclei, composition, directed suprema on upper-continuous complete lattices, and ordinal-free idempotent closure into `Nucleus A`.
- `PaperLib.Idiom.chi`, `PaperLib.Idiom.collapseSet`, `PaperLib.Idiom.collapse`: Simmons's interval-preserving nucleus and interval-collapsing nuclei.
- `PaperLib.Idiom.IsAbstractIntervalSet`, `PaperLib.Idiom.IsBasicIntervalSet`, `PaperLib.Idiom.IsCongruenceIntervalSet`, `PaperLib.Idiom.IsPreDivisionIntervalSet`, `PaperLib.Idiom.IsDivisionIntervalSet`, `PaperLib.Idiom.DivisionSet`: interval classes and the complete frame of division sets on an idiom.
- `PaperLib.Idiom.divisionSet`, `PaperLib.Idiom.DivisionSet.toNucleus`, `PaperLib.Idiom.orderIsoDivisionSet`, `PaperLib.Idiom.frameOfIsIdiom`, `PaperLib.Idiom.instFrameNucleus`: Simmons's isomorphism and the frame structure on `Nucleus A` for any idiom `A`.

**Main results**

- `PaperLib.Idiom.isIdiomQuotient_quotientHom`, `PaperLib.Idiom.ext_fixedPoints`, `PaperLib.Idiom.FixedPoints.instIsIdiom`: quotient preservation and fixed-point extensionality.
- `PaperLib.Idiom.le_chi_iff`, `PaperLib.Idiom.eq_iInf_chi_top`, `PaperLib.Idiom.chi_inf_left_eq_chi_sup_right`, `PaperLib.Idiom.chi_sup_of_inf_eq`, `PaperLib.Idiom.Prenucleus.idempotentClosure_apply_eq_closureFixedPoint`: calculus of `PaperLib.Idiom.chi` and ordinal-free idempotent closure.
- `PaperLib.Idiom.DivisionSet.divisionSet_toNucleus`, `PaperLib.Idiom.toNucleus_divisionSet`, `PaperLib.Idiom.divisionSet_sSup`, `PaperLib.Idiom.frameOfIsIdiom_himp_eq`, `PaperLib.Idiom.frameOfIsIdiom_compl_eq`: Simmons's isomorphism and frame compatibility.

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Simmons 2014](https://doi.org/10.1007/978-94-017-8860-1_9), *Cantor-Bendixson Properties of the Assembly of a Frame*; [Escardó 2003](https://doi.org/10.1023/a:1023555514029), *Joins in the Frame of Nuclei*; [Simmons 1988](https://doi.org/10.1112/blms/20.1.16), *The Gabriel Dimension and Cantor-Bendixson Rank of a Ring*; [Gordon & Robson 1974](https://doi.org/10.1016/0021-8693(74)90081-7), *The Gabriel dimension of a module*


### Inflationary and Deflationary Operators, Poset Monads, and Fixed-Point Complete Lattices

`PaperLib.Order.CompleteLattice.InflationaryFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/InflationaryFixedPoint.lean) · 108 public theorems · 14 definitions · 910 lines

This module develops inflationary (extensive) and deflationary (contractive) monotone operators on preordered sets, semilattices, and complete lattices, idempotent poset monads (closure operators) and comonads (interior operators), their order-dual symmetries and algebraic closure properties, the Knaster–Tarski least fixed-point closure operator $S^\infty$ (`Order.closureFixedPoint`) and greatest fixed-point interior operator $K_\infty$ (`Order.interiorFixedPoint`) with bridges to `OrderHom.nextFixed`, `OrderHom.prevFixed`, `OrderHom.lfp`, and `OrderHom.gfp`, relativized subfiber induction principles, and the induced complete lattice structures on `Function.fixedPoints`.

**Main declarations**

- `Order.IsInflationaryOperator`, `Order.IsDeflationaryOperator`, `Order.IsIdempotentPosetMonad`, `Order.IsIdempotentPosetComonad`: inflationary and deflationary monotone operators and idempotent poset monads and comonads on preorders, with order-dual equivalences, algebraic closure under identity, composition, iteration, binary joins, and binary meets, power-set fixed-point invariance laws, and bridges to `ClosureOperator`.
- `Order.closureFixedPoint`, `Order.interiorFixedPoint`, `Order.IsInflationaryOperator.closureOperator`, `Order.IsDeflationaryOperator.toDualClosureOperator`: least fixed-point closure operator $S^\infty$ and greatest fixed-point interior operator $K_\infty$ on a complete lattice, bridged to `OrderHom.nextFixed`, `OrderHom.prevFixed`, `OrderHom.lfp`, and `OrderHom.gfp`.
- `Order.closureFixedPoint_prop_of_sSup`, `Order.closureFixedPoint_prop_of_sInf`, `Order.interiorFixedPoint_prop_of_sInf`, `Order.interiorFixedPoint_prop_of_sSup`: relativized subfiber invariance principles for `Order.closureFixedPoint` and `Order.interiorFixedPoint`.
- `Order.IsInflationaryOperator.completeLatticeFixedPoints`, `Order.IsDeflationaryOperator.completeLatticeFixedPoints`: complete lattice structures directly on `Function.fixedPoints` with `@[simp]` coercion projections.

**Literature-linked results**

- *theorem, exact match* — Defines inflationary and deflationary monotone operators, idempotent poset monads and comonads, Knaster-Tarski least-prefixed closure and greatest-postfixed interior operators, and complete-lattice structures on fixed points. (11 declarations; Tarski 1955; Cousot & Cousot 1979; Gierz, Hofmann, Keimel et al. 1980; Davey & Priestley 2002)
- *theorem, exact match* — Proves the Knaster-Tarski fixed-point closure and interior theorems for inflationary and deflationary monotone operators, showing that closureFixedPoint T and interiorFixedPoint T form idempotent poset monads/comonads whose fixed points form complete lattices. (12 declarations; Tarski 1955; Cousot & Cousot 1979; Gierz, Hofmann, Keimel et al. 1980; Birkhoff 1940)

**Sources**: [Tarski 1955](https://doi.org/10.2140/pjm.1955.5.285), *A lattice-theoretical fixpoint theorem and its applications*; [Cousot & Cousot 1979](https://doi.org/10.2140/pjm.1979.82.43), *Constructive versions of Tarski’s fixed point theorems*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*


### Distributive Equivalences, Finite Escalation, and Witnesses for $\kappa$-Distributivity

`PaperLib.Order.CompleteLattice.KappaDistributive.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/KappaDistributive/Basic.lean) · 16 public theorems · 6 definitions · 593 lines

This module establishes the fundamental equivalence theorem (`PaperLib.Order.isKappaDistributive_tfae`) connecting $\kappa$-distributivity, crosscut distributivity, and $\kappa$-bounded matrix distributivity for $\kappa \ge 2$, together with universe-polymorphic and finite-cardinality matrix forms (`PaperLib.Order.IsKappaDistributive.iInf_iSup_eq`, `PaperLib.Order.IsKappaDistributive.iInf_iSup_eq_nat`), the characterization of $\top$-distributivity as complete distributivity (`PaperLib.Order.isKappaDistributive_top_iff_nonempty_minimalAxioms`, `PaperLib.Order.IsKappaDistributive.top_of_completelyDistribLattice`), binary distributivity and finite-index escalation from $3$-distributivity (`PaperLib.Order.IsKappaDistributive.inf_sup_left`, `PaperLib.Order.IsKappaDistributive.distribLattice`, `PaperLib.Order.IsKappaDistributive.of_three_of_lt_aleph0`), and nontrivial positive (`Set ℕ`) and negative (`PaperLib.Order.DiamondFive`) witnesses.

**Main definitions**

- `PaperLib.Order.IsKappaDistributive.distribLattice`: `DistribLattice` structure induced by `3`-distributivity.
- `PaperLib.Order.DiamondFive`: the five-element diamond complete lattice `M₃` separating `2`-distributivity from `3`-distributivity.

**Main results**

- `PaperLib.Order.sInf_crosscutSystem_le`: unconditional upper bound for crosscut joins of meets by meets of joins.
- `PaperLib.Order.IsKappaDistributive.iInf_iSup_eq`, `PaperLib.Order.IsKappaDistributive.iInf_iSup_eq_nat`: universe-polymorphic forward matrix distributivity for arbitrary index types `I : Type v` and `J : I → Type w` (and finite-cardinality specialization via `Nat.card`).
- `PaperLib.Order.IsKappaDistributive.of_iInf_iSup_eq`: backward implication from matrix distributivity to `PaperLib.Order.IsKappaDistributive` for `2 ≤ κ`.
- `PaperLib.Order.isKappaDistributive_tfae`: three-way equivalence (`List.TFAE`) between `PaperLib.Order.IsKappaDistributive L κ`, crosscut distributivity over `PaperLib.Order.kappaCover L κ`, and `κ`-bounded matrix distributivity.
- `PaperLib.Order.isKappaDistributive_top_iff_iInf_iSup_eq`, `PaperLib.Order.isKappaDistributive_top_iff_nonempty_minimalAxioms`, `PaperLib.Order.IsKappaDistributive.top_of_completelyDistribLattice`: identification of `⊤`-distributivity with complete distributivity.
- `PaperLib.Order.IsKappaDistributive.inf_sup_left`, `PaperLib.Order.IsKappaDistributive.of_three_of_lt_aleph0`: binary distributivity at `κ = 3` and inductive escalation to every finite integer `κ ≥ 2`.
- `PaperLib.Order.isKappaDistributive_set_nat`, `PaperLib.Order.isWideCoframe_set_nat`: positive `[Nontrivial]` witness on `Set ℕ`.
- `PaperLib.Order.isKappaDistributive_two_diamondFive`, `PaperLib.Order.not_isKappaDistributive_three_diamondFive`: separation of `2`-distributivity from `3`-distributivity via `PaperLib.Order.DiamondFive`.

**Literature-linked results**

- *theorem, close match* — Characterization of κ-distributive complete lattices (for 2 ≤ κ) via crosscut systems and κ-bounded infinite matrix distributivity, plus escalation from 3-distributivity to all finite thresholds. (5 declarations; Erné 2009)
- *theorem, exact match* — Raney's characterization of completely distributive lattices via the unrestricted infinitary distributive law and totally-below approximations (κ = ⊤). (3 declarations; Raney 1952; Gierz, Hofmann, Keimel et al. 1980; Erné 2009)
- *theorem, close match* — Binary distributivity from 3-distributivity and separation of 2-distributivity from 3-distributivity via the diamond lattice M₃. (3 declarations; Davey & Priestley 2002; Erné 2009)

**Sources**: [Erné 2009](https://doi.org/10.1016/j.topol.2009.03.029), *Infinite distributive laws versus local connectedness and compactness properties*; [Raney 1952](https://doi.org/10.1090/s0002-9939-1952-0052392-3), *Completely Distributive Complete Lattices*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### $\kappa$-Distributive Complete Lattices and Wide Coframes

`PaperLib.Order.CompleteLattice.KappaDistributive.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/KappaDistributive/Defs.lean) · 25 public theorems · 5 definitions · 372 lines

Flags: 1 formalization caveat

This module defines $\kappa$-small covers `PaperLib.Order.kappaCover`, the $\kappa$-way-below approximation set `PaperLib.Order.kappaWayBelow`, crosscut systems `PaperLib.Order.crosscutSystem`, $\kappa$-distributive complete lattices `PaperLib.Order.IsKappaDistributive`, and wide coframes `PaperLib.Order.IsWideCoframe` (corresponding to $\kappa = \aleph_0$), following Ern\'e's cardinal-indexed distributivity hierarchy for $\kappa \in [2, \infty]$.

**Main definitions**

- `PaperLib.Order.kappaCover`: the family of subsets `A : Set L` of cardinality strictly smaller than `κ`.
- `PaperLib.Order.kappaWayBelow`: the intersection of lower closures of `κ`-small covers joining above `b`.
- `PaperLib.Order.crosscutSystem`: the system of subsets `Z ⊆ ⋃₀ 𝒜` meeting every `A ∈ 𝒜`.
- `PaperLib.Order.IsKappaDistributive`: predicate class requiring `sSup (kappaWayBelow κ b) = b` for every `b : L`.
- `PaperLib.Order.IsWideCoframe`: predicate class for `ℵ₀`-distributive complete lattices.

**Main results**

- `PaperLib.Order.kappaCover_def`, `PaperLib.Order.mem_kappaCover_iff`, `PaperLib.Order.kappaCover_top`, `PaperLib.Order.kappaCover_aleph0`, `PaperLib.Order.mem_kappaCover_aleph0_iff`, `PaperLib.Order.kappaCover_mono`, `PaperLib.Order.empty_mem_kappaCover`, `PaperLib.Order.singleton_mem_kappaCover`, `PaperLib.Order.pair_mem_kappaCover`: basic API for `κ`-small covers.
- `PaperLib.Order.kappaWayBelow_def`, `PaperLib.Order.mem_kappaWayBelow_iff`, `PaperLib.Order.kappaWayBelow_bot`, `PaperLib.Order.kappaWayBelow_le`, `PaperLib.Order.sSup_kappaWayBelow_le`, `PaperLib.Order.kappaWayBelow_three_iff`, `PaperLib.Order.kappaWayBelow_antitone`, `PaperLib.Order.kappaWayBelow_mono`: elementary calculus of `κ`-way-below approximation.
- `PaperLib.Order.crosscutSystem_def`, `PaperLib.Order.mem_crosscutSystem_iff`: characterization of crosscut systems.
- `PaperLib.Order.isKappaDistributive_iff`, `PaperLib.Order.isWideCoframe_iff`, `PaperLib.Order.isWideCoframe_iff_isKappaDistributive_aleph0`, `PaperLib.Order.isKappaDistributive_two`, `PaperLib.Order.IsKappaDistributive.of_le`, `PaperLib.Order.IsKappaDistributive.to_isWideCoframe`: unconditional `2`-distributivity, monotonicity in decreasing `κ ≥ 2`, and passage from `⊤`-distributivity to wide coframes.

**Literature-linked results**

- *theorem, close match* — Monotonicity of κ-distributivity in κ ≥ 2, unconditional 2-distributivity, and identification of wide coframes with ℵ₀-distributive complete lattices. (4 declarations; Erné 2009)

**Sources**: [Erné 2009](https://doi.org/10.1016/j.topol.2009.03.029), *Infinite distributive laws versus local connectedness and compactness properties*; [Raney 1952](https://doi.org/10.1090/s0002-9939-1952-0052392-3), *Completely Distributive Complete Lattices*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Meet-Continuous Complete Lattices

`PaperLib.Order.CompleteLattice.MeetContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/MeetContinuous.lean) · 13 public theorems · 1 definitions · 393 lines

This module defines meet-continuous complete lattices (`CompleteLattice.IsMeetContinuous`), establishes their basic infimum-supremum distribution identities and closure under frames, algebraic (compactly generated) lattices, finite complete lattices, binary and indexed products, and order isomorphisms, and equips the completion of finite subsets `Order.FiniteOrUniv α` ($\mathrm{Fin}(\alpha) \cup \{\alpha\}$, from `PaperLib.Order.Heyting.Brouwerian`) with its canonical `CompleteLattice` and `Countable` instances, proving that `Order.FiniteOrUniv α` is meet-continuous if and only if `α` is finite.

**Main declarations**

- `CompleteLattice.IsMeetContinuous`, `CompleteLattice.isMeetContinuous_def`, `CompleteLattice.isMeetContinuous_iff`: typeclass characterizing complete lattices `L` in which binary meet distributes over nonempty directed suprema (`x ⊓ sSup D = ⨆ d ∈ D, x ⊓ d`).
- `CompleteLattice.IsMeetContinuous.inf_sSup_eq_of_directedOn`, `CompleteLattice.IsMeetContinuous.sSup_inf_eq`, `CompleteLattice.IsMeetContinuous.sSup_inf_eq_of_directedOn`, `CompleteLattice.IsMeetContinuous.inf_iSup_eq`, `CompleteLattice.IsMeetContinuous.iSup_inf_eq`: one-sided and indexed directed-supremum distribution laws.
- `CompleteLattice.IsMeetContinuous.instOfFrame`, `CompleteLattice.IsMeetContinuous.instOfIsCompactlyGenerated`, `CompleteLattice.IsMeetContinuous.instProd`, `CompleteLattice.IsMeetContinuous.instPi`, `CompleteLattice.IsMeetContinuous.of_finite`, `CompleteLattice.IsMeetContinuous.of_orderIso`: standard instances and permanence properties.
- `CompleteLattice.isMeetContinuous_set`, `Order.FiniteOrUniv.instCountable`, `Order.FiniteOrUniv.instNontrivial`, `Order.FiniteOrUniv.instCompleteLattice`, `CompleteLattice.isMeetContinuous_finiteOrUniv_of_finite`, `CompleteLattice.not_isMeetContinuous_finiteOrUniv`, `CompleteLattice.isMeetContinuous_finiteOrUniv_iff_finite`: positive and negative witnesses on powersets and `Order.FiniteOrUniv α`.

**Literature-linked results**

- *theorem, exact match* — Defines meet-continuous complete lattices and their instances for frames, compactly generated (algebraic) lattices, binary and indexed products, together with the complete lattice FiniteOrUniv alpha. (6 declarations; Birkhoff 1940; Gierz, Hofmann, Keimel et al. 1980; Grätzer 2011)
- *theorem, close match* — Proves directed meet-supremum distributivity in meet-continuous lattices and shows that FiniteOrUniv alpha is meet-continuous iff alpha is finite. (6 declarations; Gierz, Hofmann, Keimel et al. 1980; Birkhoff 1940; Grätzer 2011)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Kou, Liu & Luo 2003](https://doi.org/10.1007/978-94-017-1291-0_5), *On Meet-Continuous Dcpos*


### Modal Operators and Object-Oriented Concepts, Semiconcepts, and Protoconcepts

`PaperLib.Order.CompleteLattice.ObjectOrientedConcept` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/ObjectOrientedConcept.lean) · 154 public theorems · 22 definitions · 1,445 lines

This module develops Düntsch–Gediga–Yao modal/rough approximation operators $(A^\blacksquare, A^\blacklozenge, B^\square, B^\lozenge)$ associated to a formal context $r : \alpha \to \beta \to \mathrm{Prop}$, together with Wille's algebras of classical protoconcepts and semiconcepts (`Protoconcept`, `Semiconcept`) and the Yao–Howlader–Banerjee theories of object-oriented concepts, semiconcepts, and protoconcepts (`ObjOrientedConcept`, `ObjOrientedSemiconcept`, `ObjOrientedProtoconcept`).

**Main declarations**

- Modal/rough approximation operators: `objNec`, `objPos`, `propNec`, `propPos`, Galois connections `gc_propPos_objNec` and `gc_objPos_propNec`, monotonicity, union/intersection/empty/ univ/sUnion/sInter preservation, complement dualities, complementary-relation bridges to `upperPolar` and `lowerPolar`, triple-operator identities, interior/closure operators `objOrientedInterior` (`Order.IsIdempotentPosetComonad`) and `objOrientedClosure` (`ClosureOperator`), function/bijection specializations, and context-isomorphism equivariance.
- Classical Wille protoconcepts and semiconcepts: `Protoconcept`, `Semiconcept`, their `DoubleBooleanAlgebra` instances, `IsFullyContextual (Protoconcept α β r)`, `IsPure (Semiconcept α β r)`, quasi-order characterizations `dbaLE_iff`, and pure-subalgebra isomorphism `Semiconcept.isoPureSubalgebra`.
- Object-oriented concepts, semiconcepts, and protoconcepts: `ObjOrientedConcept` (with `CompleteLattice` and canonical order isomorphism `ObjOrientedConcept.orderIsoConceptComplDual` to `(Concept α β (fun x y ↦ ¬ r x y))ᵒᵈ`), `ObjOrientedSemiconcept`, `ObjOrientedProtoconcept`, their `DoubleBooleanAlgebra` instances, `IsFullyContextual (ObjOrientedProtoconcept α β r)`, `IsPure (ObjOrientedSemiconcept α β r)`, quasi-order characterizations `dbaLE_iff`, the pure subalgebra isomorphism `ObjOrientedSemiconcept.isoPureSubalgebra`, complementary-context isomorphisms `Protoconcept.isoObjOrientedProtoconceptCompl` and `Semiconcept.isoObjOrientedSemiconceptCompl`, and context-isomorphism transports `ObjOrientedProtoconcept.isoOfContextIso` and `ObjOrientedSemiconcept.isoOfContextIso`.
- Concrete finite witness: `exists_finite_ooProtoconcept_separation` on `Fin 2 × Fin 2` demonstrating that `ObjOrientedProtoconcept` is nontrivial, fully contextual, and not pure, while `ObjOrientedSemiconcept` is nontrivial, pure, and not fully contextual.

**Literature-linked results**

- *theorem, exact match* — Defines modal/rough necessity and possibility operators on formal contexts, classical protoconcepts and semiconcepts, object-oriented concepts, semiconcepts, and protoconcepts, and complementary-context isomorphisms. (14 declarations; Düntsch & Gediga 2003; Yao 2004; Wille 2000; Howlader & Banerjee 2020)
- *theorem, exact match* — Proves Galois connections and complement-polar identities for modal approximation operators, fully contextual and pure double Boolean algebra structures on classical and object-oriented protoconcepts/semiconcepts, and strict separation of concepts, semiconcepts, and protoconcepts. (10 declarations; Düntsch & Gediga 2003; Yao 2004; Wille 2000; Howlader & Banerjee 2020)

**Sources**: [Yao 2004](https://doi.org/10.1007/b97961), *A comparative study of formal concept analysis and rough set theory in data analysis*; [Düntsch & Gediga 2003](https://doi.org/10.1007/b94817), *Approximation operators in qualitative data analysis*; [Wille 2000](https://doi.org/10.1007/10722280_22), *Boolean Concept Logic*; [Howlader & Banerjee 2020](https://doi.org/10.1007/978-3-030-52705-1_23), *Object oriented protoconcepts and logics for double and pure double Boolean algebras*; [Howlader & Banerjee 2023](https://doi.org/10.1007/s00012-023-00811-x), *Topological representation of double Boolean algebras*


### Saturated Complete Lattices and the Powerset Representation Theorem

`PaperLib.Order.CompleteLattice.Powerset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/Powerset.lean) · 32 public theorems · 6 definitions · 496 lines

This module develops saturated (atomistic) complete lattices and the powerset representation theorem for frames and complete distributive lattices, together with principal-downset (`Set.Iic u`) atom, completeness, and atomisticity transfer lemmas.

**Main declarations**

- `Order.isAtom_or_eq_bot_iff`, `Order.isAtomic_iff_forall_ne_bot`: bridge between Mathlib's proper-atom predicate `IsAtom` (`a ≠ ⊥` minimal) and the improper-atom convention `∀ q, q ≤ p ↔ q = p ∨ q = ⊥`, together with the `q ≠ ⊥ ↔ ∃ a, IsAtom a ∧ a ≤ q` characterization of `IsAtomic`.
- `Order.isAtomistic_iff_forall_eq_sSup_atoms`, `Order.isAtomistic_iff_forall_eq_sSup_atoms_or_bot`: saturation characterizations of `IsAtomistic α` in a complete lattice.
- `Order.Frame.atomOrderIso`: explicit powerset order isomorphism `α ≃o Set {a : α // IsAtom a}` for an atomistic frame, with `atomOrderIso_def`, `atomOrderIso_apply`, `mem_atomOrderIso_iff`, `atomOrderIso_symm_apply`, `atomOrderIso_bot`, `atomOrderIso_top`, `atomOrderIso_sup`, and `atomOrderIso_inf`.
- `Order.OrderIso.isAtomistic_iff`: order-isomorphism invariance of `IsAtomistic`.
- `Order.isAtomistic_of_isAtomic_of_complemented`: every complete, modular, atomic, complemented lattice is atomistic.
- `Order.Frame.isAtomistic_tfae`: `List.TFAE` equivalence between `IsAtomistic α`, `IsAtomic α ∧ ComplementedLattice α`, and `Nonempty (α ≃o Set {a : α // IsAtom a})` in any frame `Order.Frame α`, with pairwise equivalence corollaries `Order.Frame.isAtomistic_iff_isAtomic_and_complementedLattice` and `Order.Frame.isAtomistic_iff_nonempty_atomOrderIso`.
- `Order.Frame.completeAtomicBooleanAlgebraOfIsAtomistic`: non-instance upgrade from an atomistic frame to `CompleteAtomicBooleanAlgebra α`.
- `Order.isAtom_Iic_iff`, `Order.Iic.atomEquiv`, `Order.Iic.frame`, `Order.Iic.completeDistribLattice`, `Order.sSup_coe_Iic`, `Order.isAtomistic_Iic_iff`, `Order.isAtomistic_Iic_of_isAtomistic`, `Order.Iic.atomOrderIso`: principal-downset atom, distributivity, supremum, atomisticity, and powerset-isomorphism APIs on `Set.Iic u`.
- `Order.not_complementedLattice_fin_three`, `Order.not_isAtomistic_fin_three`, `Order.set_fin_three_satisfies_isAtomistic_tfae`: hypothesis-sharpness counterexample on `Fin 3` and concrete powerset witness on `Set (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Defines the powerset representation order isomorphism onto sets of atoms for atomistic frames and principal downsets, together with induced CompleteAtomicBooleanAlgebra, Frame, and CompleteDistribLattice structures. (6 declarations; Birkhoff 1940; Davey & Priestley 2002; Picado & Pultr 2012)
- *theorem, exact match* — Proves atomisticity of complete modular atomic complemented lattices and the TFAE powerset representation theorem equating atomistic frames, atomic complemented frames, and powersets of atoms. (7 declarations; Birkhoff 1940; Grätzer 2011; Davey & Priestley 2002; Picado & Pultr 2012)

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Heterogeneous Point-Free Relation Algebras, Residuals, Coreflexives, and Symmetric Divisions

`PaperLib.Order.CompleteLattice.RelationAlgebra.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/RelationAlgebra/Defs.lean) · 87 public theorems · 5 definitions · 789 lines

This module develops the axiomatic foundations of heterogeneous point-free relation algebras over a family of relation types `Rel : Obj → Obj → Type v` whose hom-sets carry complete distributive lattice structures. Each hom-lattice is equipped with identity relations `relId`, associative relational composition `relComp`, involutive monotone contravariant converse `relConv`, right and left residuals (factors) `relUnder` and `relOver` governed by Galois connections with composition, and Dedekind's modularity law.

**Main declarations**

- `PaperLib.Order.RelationAlgebra.RelAlgebra`: heterogeneous point-free relation algebra typeclass with operations `PaperLib.Order.RelationAlgebra.relId`, `PaperLib.Order.RelationAlgebra.relComp`, `PaperLib.Order.RelationAlgebra.relConv`, `PaperLib.Order.RelationAlgebra.relUnder`, and `PaperLib.Order.RelationAlgebra.relOver`.
- `PaperLib.Order.RelationAlgebra.relConvOrderIso`, `PaperLib.Order.RelationAlgebra.relConv_relId`, `PaperLib.Order.RelationAlgebra.relComp_inf_le_right`: converse as an order isomorphism `Rel A B ≃o Rel B A`, invariance of identity relations under converse, and the right-hand Dedekind modularity law.
- `PaperLib.Order.RelationAlgebra.galoisConnection_relComp_left`, `PaperLib.Order.RelationAlgebra.galoisConnection_relComp_right`, `PaperLib.Order.RelationAlgebra.relComp_sSup`, `PaperLib.Order.RelationAlgebra.sSup_relComp`, `PaperLib.Order.RelationAlgebra.relConv_relUnder`, `PaperLib.Order.RelationAlgebra.relConv_relOver`, `PaperLib.Order.RelationAlgebra.relOver_relUnder_assoc`: Galois connections for composition and residuals, join preservation, residual conversion, and residual associativity.
- `PaperLib.Order.RelationAlgebra.IsCoreflexive`, `PaperLib.Order.RelationAlgebra.IsCoreflexive.relConv_eq`, `PaperLib.Order.RelationAlgebra.IsCoreflexive.relComp_eq_inf`, `PaperLib.Order.RelationAlgebra.IsCoreflexive.relComp_self`, `PaperLib.Order.RelationAlgebra.IsCoreflexive.relComp_comm`: coreflexive relations $p \le \mathbb{I}_A$ and their symmetry, idempotence, meet-coincidence, and commutativity laws.
- `PaperLib.Order.RelationAlgebra.symmUnder`, `PaperLib.Order.RelationAlgebra.symmOver`, `PaperLib.Order.RelationAlgebra.le_symmUnder_iff`, `PaperLib.Order.RelationAlgebra.le_symmOver_iff`, `PaperLib.Order.RelationAlgebra.relComp_symmUnder_self`, `PaperLib.Order.RelationAlgebra.symmOver_self_relComp`: symmetric right and left divisions and their equivalence-relation and self-absorption properties.

**Sources**: [Schmidt & Ströhlein 1993](https://doi.org/10.1007/978-3-642-77968-8), *Relations and graphs: discrete mathematics for computer scientists*; [Maddux 2006](https://doi.org/10.1016/s0049-237x(06)x8020-5), *Relation Algebras*; [Tarski 1941](https://doi.org/10.2307/2268577), *On the calculus of relations*


### Coreflexive Domains, Partial Equivalence Relations, and Difunctions

`PaperLib.Order.CompleteLattice.RelationAlgebra.Domains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/RelationAlgebra/Domains.lean) · 122 public theorems · 9 definitions · 997 lines

This module develops the point-free calculus of left and right coreflexive domain operators, functional and injective relations, partial equivalence relations (PERs), Voermans's left and right PER domain operators, and Riguet--Voermans difunctions in heterogeneous relation algebras.

**Main declarations**

- `PaperLib.Order.RelationAlgebra.ldom`, `PaperLib.Order.RelationAlgebra.rdom`, `PaperLib.Order.RelationAlgebra.ldom_relComp_self`, `PaperLib.Order.RelationAlgebra.relComp_rdom_self`, `PaperLib.Order.RelationAlgebra.rdom_le_iff_eq_relComp`, `PaperLib.Order.RelationAlgebra.ldom_le_iff_eq_relComp`, `PaperLib.Order.RelationAlgebra.top_relComp_rdom`, `PaperLib.Order.RelationAlgebra.ldom_relComp_top`, `PaperLib.Order.RelationAlgebra.rdom_relComp`, `PaperLib.Order.RelationAlgebra.ldom_relComp`: left and right coreflexive domain operators and their absorption, leastness, cylindrification, and locality calculus.
- `PaperLib.Order.RelationAlgebra.IsFunctional`, `PaperLib.Order.RelationAlgebra.IsInjective`, `PaperLib.Order.RelationAlgebra.IsBijection`: point-free functionality, injectivity, and bijectivity predicates and their closure under converse, coreflexives, and relational composition.
- `PaperLib.Order.RelationAlgebra.IsPer`, `PaperLib.Order.RelationAlgebra.perRdom`, `PaperLib.Order.RelationAlgebra.perLdom`, `PaperLib.Order.RelationAlgebra.perRdom_eq_symmUnder_relComp_rdom`, `PaperLib.Order.RelationAlgebra.perLdom_eq_ldom_relComp_symmOver`, `PaperLib.Order.RelationAlgebra.eq_relComp_iff_perRdom_eq`, `PaperLib.Order.RelationAlgebra.eq_relComp_iff_perLdom_eq`, `PaperLib.Order.RelationAlgebra.isPer_tfae`: partial equivalence relations, right and left PER domains, kernel-domain commutation, leastness among PERs, and the four-way characterization of PERs.
- `PaperLib.Order.RelationAlgebra.IsDifunctional`, `PaperLib.Order.RelationAlgebra.isDifunctional_tfae`: difunctional relations and the seven-way Riguet--Voermans equivalence theorem, together with difunctionality of PERs, functional relations, injective relations, and bijections.

**Sources**: [Schmidt & Ströhlein 1993](https://doi.org/10.1007/978-3-642-77968-8), *Relations and graphs: discrete mathematics for computer scientists*; [Riguet 1948](https://doi.org/10.24033/bsmf.1401), *Relations binaires, fermetures, correspondances de Galois*


### Transfinite Ordinal Iteration and Closure Ordinals

`PaperLib.Order.CompleteLattice.TransfiniteIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/TransfiniteIteration.lean) · 51 public theorems · 4 definitions · 630 lines

This module develops transfinite ordinal iteration `Order.transfiniteIter` (built directly over Mathlib's `transfiniteIterate`) and closure ordinals `Order.closureOrdinal` of operators on complete lattices, proves monotonicity, limit-union formulas on `Order.Ideal P`, Hartogs--Burali-Forti stabilization, and identification of the closure-ordinal iterate with the Knaster--Tarski least fixed point above the seed (`Order.closureFixedPoint`, `OrderHom.nextFixed`, and `OrderHom.lfp`), establishes the Kleene $\omega$-closure bound under $\omega$-Scott-continuity and Scott-continuity together with its contrapositive transfinite discontinuity criterion, and constructs concrete `[Nontrivial]` benchmarks attaining closure ordinals $\omega$ (on `Order.Ideal ℕ`) and $\omega + 1$ (on `Order.Ideal (WithTop ℕ)`).

**Main declarations**

- `Order.transfiniteIter`: transfinite ordinal iterates `0 ↦ x₀`, `succ α ↦ F (x_α)`, and `limit o ↦ ⨆ β < o, x_β` on a complete lattice `L`, via `transfiniteIterate`, with stage evaluation lemmas and stagewise congruence `Order.transfiniteIter_congr_le`.
- `Order.IsInflationaryOperator.monotone_transfiniteIter`, `Order.IsInflationaryOperator.le_transfiniteIter`, `Order.IsInflationaryOperator.transfiniteIter_omega0`, `Order.Ideal.coe_transfiniteIter_of_isSuccLimit`, `Order.Ideal.mem_transfiniteIter_of_isSuccLimit`, `Order.IsInflationaryOperator.transfiniteIter_eq_of_isFixedPt`, `Order.IsInflationaryOperator.transfiniteIter_le_of_isFixedPt`, `Order.IsInflationaryOperator.exists_isFixedPt_transfiniteIter`: monotonicity, ideal limit-union representations, fixed-point absorption and upper bounds, and unconditional stabilization via `not_small_ordinal`.
- `Order.closureOrdinal`, `Order.IsInflationaryOperator.isLeast_closureOrdinal`, `Order.IsInflationaryOperator.isFixedPt_transfiniteIter_closureOrdinal`, `Order.IsInflationaryOperator.not_isFixedPt_transfiniteIter_of_lt_closureOrdinal`, `Order.IsInflationaryOperator.closureOrdinal_eq_iff`, `Order.IsInflationaryOperator.isLeast_fixedPt_transfiniteIter_closureOrdinal`, `Order.IsInflationaryOperator.transfiniteIter_closureOrdinal_eq_closureFixedPoint`, `Order.IsInflationaryOperator.transfiniteIter_closureOrdinal_eq_nextFixed`, `Order.IsInflationaryOperator.transfiniteIter_closureOrdinal_bot_eq_lfp`: the closure ordinal $\mathrm{cl}(F, x_0)$ and identification of `transfiniteIter F x₀ (closureOrdinal F x₀)` with the least fixed point above `x₀`.
- `Order.IsInflationaryOperator.isFixedPt_transfiniteIter_omega0_of_scottContinuous`, `Order.IsInflationaryOperator.closureOrdinal_le_omega0_of_scottContinuous`, `Order.IsInflationaryOperator.closureOrdinal_eq_omega0_of_scottContinuous`, `Order.IsInflationaryOperator.not_scottContinuous_of_omega0_lt_closureOrdinal`: Kleene $\omega$-closure stabilization under Scott-continuity (and $\omega$-Scott-continuity) and the transfinite closure-ordinal criterion for non-Scott-continuity.
- `Order.Ideal.closureOrdinal_map_natSucc_bot`, `Order.Ideal.gatedWithTopSucc`, `Order.Ideal.closureOrdinal_gatedWithTopSucc_bot`, `Order.Ideal.omega0_lt_closureOrdinal_gatedWithTopSucc_bot`, `Order.Ideal.not_ωScottContinuous_gatedWithTopSucc`, `Order.Ideal.not_scottContinuous_gatedWithTopSucc`: concrete `[Nontrivial]` benchmarks with closure ordinals `Ordinal.omega0` and `Ordinal.omega0 + 1`.

**Literature-linked results**

- *theorem, exact match* — Defines transfinite ordinal iteration from a seed in a complete lattice, closure ordinals of inflationary operators, and a threshold-gated ideal operator attaining closure ordinal omega + 1. (4 declarations; Cousot & Cousot 1979; Moschovakis 1974; Aczel 1977)
- *theorem, exact match* — Proves transfinite stabilization of inflationary operators at the Knaster-Tarski least fixed point above the seed, Kleene's omega bound under omega-Scott/Scott continuity, and concrete realizations of closure ordinals omega and omega + 1. (10 declarations; Cousot & Cousot 1979; Moschovakis 1974; Aczel 1977; Davey & Priestley 2002)

**Sources**: [Cousot & Cousot 1979](https://doi.org/10.2140/pjm.1979.82.43), *Constructive versions of Tarski’s fixed point theorems*; [Moschovakis 1974](https://doi.org/10.1016/s0049-237x(08)x7092-2), *Elementary Induction on Abstract Structures*; [Aczel 1977](https://doi.org/10.1016/s0049-237x(08)71120-0), *An Introduction to Inductive Definitions*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Quantale-Enriched Categories and Flagg's Open-Ball Topology

`PaperLib.Order.CompleteLattice.ValueQuantale.QuantaleCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/ValueQuantale/QuantaleCat.lean) · 38 public theorems · 13 definitions · 591 lines

This file develops the category of quantale-enriched categories `PaperLib.Quantale.QuantaleCat Q` over a quantale `Q`, its morphisms `PaperLib.Quantale.QuantaleFunctor`, separation and symmetry predicates (`IsSeparated`, `IsSymmetric`), **Flagg's open-ball topology** `PaperLib.Quantale.QuantaleCat.topology` and centered-ball topology `PaperLib.Quantale.QuantaleCat.centeredBallTopology` when `Q` is a value quantale, continuity of quantale functors, and concrete witnesses over the Boolean quantale `PaperLib.Quantale.FrameQuantale Bool` and the Lawvere quantale `PaperLib.Quantale.AddQuantaleMul (ℝ≥0∞ᵒᵈ)`. All results are proved using standard Lean axioms.

**Main definitions**

- `PaperLib.Quantale.QuantaleCat`: a `Q`-enriched category `(X, hom)` over a quantale `Q` with `⊤ ≤ hom x x` and `hom x z * hom z y ≤ hom x y`.
- `PaperLib.Quantale.QuantaleCat.IsSeparated`, `PaperLib.Quantale.QuantaleCat.IsSymmetric`: separation and symmetry predicates.
- `PaperLib.Quantale.QuantaleFunctor`: non-expansive / `Q`-enriched functors `X → Y` satisfying `X.hom x y ≤ Y.hom (f x) (f y)`, with `FunLike`, `id`, `comp`, and `Category (QuantaleCat Q)`.
- `PaperLib.Quantale.QuantaleCat.isoMk`: helper constructor for isomorphisms in `QuantaleCat Q`.
- `PaperLib.Quantale.QuantaleCat.openBall`, `PaperLib.Quantale.QuantaleCat.openBallFamily`, `PaperLib.Quantale.QuantaleCat.topology`, `PaperLib.Quantale.QuantaleCat.centeredBallTopology`: **Flagg's open-ball topology** and centered-ball topology for a value quantale `Q`.
- `PaperLib.Quantale.QuantaleCat.ofPreorderBool`, `PaperLib.Quantale.QuantaleCat.lawvereExample`: concrete `Q`-category witnesses over `FrameQuantale Bool` and `AddQuantaleMul (ℝ≥0∞ᵒᵈ)`.

**Main results**

- `PaperLib.Quantale.QuantaleCat.exists_openBall_subset_openBall`, `PaperLib.Quantale.QuantaleCat.isTopologicalBasis_openBallFamily`, `PaperLib.Quantale.QuantaleCat.isOpen_topology_iff`, `PaperLib.Quantale.QuantaleCat.centeredBallTopology_eq_topology`, `PaperLib.Quantale.QuantaleCat.isOpen_openBall`, `PaperLib.Quantale.QuantaleCat.mem_openBall_self`, `PaperLib.Quantale.QuantaleCat.mem_nhds_topology_iff`, `PaperLib.Quantale.QuantaleFunctor.continuous`: topological basis theorem for unital value quantales and functorial continuity.
- `PaperLib.Quantale.instIsAddQuantaleOrderDualENNReal`, `PaperLib.Quantale.instIsQuantaleLawvere`, `PaperLib.Quantale.instIsIntegralQuantaleLawvere`, `PaperLib.Quantale.QuantaleCat.lawvereExample_properties`: Lawvere quantale instances on `AddQuantaleMul (ℝ≥0∞ᵒᵈ)` and separation, symmetry, and basis properties of the discrete two-point Lawvere metric space.

**Literature-linked results**

- *theorem, exact match* — Category structure on QuantaleCat Q, separation and symmetry characterizations, and concrete Boolean and Lawvere metric enriched-category properties. (30 declarations; Lawvere 1973; Flagg 1997; Monoidal Topology: A Categorical Approac 2014)
- *theorem, exact match* — Topological basis theorem for Flagg's open balls over a unital value quantale, coincidence with centeredBallTopology, openness of open balls, and continuity of every QuantaleFunctor. (15 declarations; Flagg 1997; Monoidal Topology: A Categorical Approac 2014)

**Sources**: [Monoidal Topology: A Categorical Approac 2014](https://doi.org/10.1017/cbo9781107517288), *Monoidal Topology: A Categorical Approach to Order, Metric, and Topology*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Flagg 1997](https://doi.org/10.1007/s000120050018), *Quantales and continuity spaces*


### Value Distributive Lattices, Integral and Value Quantales, and Quantale Constructions

`PaperLib.Order.CompleteLattice.ValueQuantale.ValueLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/ValueQuantale/ValueLattice.lean) · 54 public theorems · 9 definitions · 795 lines

This file develops Flagg's (1997) value distributive lattices (`PaperLib.Order.IsValueDistribLattice`), integral quantales (`PaperLib.Quantale.IsIntegralQuantale`), and value quantales (`PaperLib.Quantale.IsValueQuantale`), together with general quantale constructions and Flagg's key interpolation lemma for open-ball topologies over value quantales, proved on standard Lean axioms.

**Main definitions**

- `PaperLib.Order.IsValueDistribLattice`: completely distributive lattices in which `⊥` is well below `⊤` and the set of elements well below `⊤` is closed under binary joins `⊔`.
- `PaperLib.Quantale.IsIntegralQuantale`: unital quantales satisfying `(1 : Q) = ⊤`.
- `PaperLib.Quantale.IsValueQuantale`: quantales whose underlying complete lattice is a value distributive lattice.
- `PaperLib.Pi.instIsQuantale`: pointwise `IsQuantale` on dependent function spaces `∀ i, Q i`.
- `PaperLib.OrderHom.instCompletelyDistribLattice`: pointwise `CompletelyDistribLattice` on `α →o L`.
- `PaperLib.Quantale.PointwiseOrderHom`: wrapper around `α →o Q` carrying pointwise `Semigroup`, `Monoid`, `CommMonoid`, `CompleteLattice`, `CompletelyDistribLattice`, and `IsQuantale` instances without colliding with composition on `α →o α`, together with `PaperLib.Quantale.PointwiseOrderHom.orderIso`.
- `PaperLib.Quantale.FrameQuantale`: wrapper turning any frame `L` into a commutative integral quantale `(L, ⊓, ⊤)` (preserving `CompletelyDistribLattice` and `IsValueDistribLattice`), together with `PaperLib.Quantale.FrameQuantale.orderIso`.
- `PaperLib.Quantale.AddQuantaleMul`: wrapper turning any additive quantale `(Q, +)` into a multiplicative quantale (preserving `Monoid`, `CommMonoid`, `CompleteLattice`, `CompletelyDistribLattice`, and `IsValueDistribLattice`), together with `PaperLib.Quantale.AddQuantaleMul.orderIso`.

**Main results**

- `PaperLib.Order.isValueDistribLattice_iff`, `PaperLib.Order.IsValueDistribLattice.nontrivial`, `PaperLib.Order.IsValueDistribLattice.directedOn_wellBelow_top`, `PaperLib.Order.IsValueDistribLattice.of_orderIso`, `PaperLib.Order.isValueDistribLattice_of_completeLinearOrder`, `PaperLib.Order.not_isValueDistribLattice_set`.
- `PaperLib.Quantale.isIntegralQuantale_iff`, `PaperLib.Quantale.IsIntegralQuantale.mul_le_left`, `PaperLib.Quantale.IsIntegralQuantale.mul_le_right`, `PaperLib.Quantale.IsIntegralQuantale.mul_le_inf`.
- `PaperLib.Quantale.exists_wellBelow_mul_of_wellBelow`, `PaperLib.Quantale.exists_mul_wellBelow_of_wellBelow`: Flagg's multiplicative interpolation lemma in unital completely distributive quantales.

**Literature-linked results**

- *theorem, exact match* — Directedness of elements well below top, value-lattice structure of nontrivial complete linear orders, Flagg's refined interpolation lemma exists_wellBelow_mul_of_wellBelow, and quantale/value-quantale instances for frames and [0, infty]^op. (111 declarations; Flagg 1997; Lawvere 1973; Raney 1952; Monoidal Topology: A Categorical Approac 2014)

**Sources**: [Monoidal Topology: A Categorical Approac 2014](https://doi.org/10.1017/cbo9781107517288), *Monoidal Topology: A Categorical Approach to Order, Metric, and Topology*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Flagg 1997](https://doi.org/10.1007/s000120050018), *Quantales and continuity spaces*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Raney 1952](https://doi.org/10.1090/s0002-9939-1952-0052392-3), *Completely Distributive Complete Lattices*


### The Well-Below Relation and Raney's Completely Distributive Lattice Theorem

`PaperLib.Order.CompleteLattice.ValueQuantale.WellBelow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/ValueQuantale/WellBelow.lean) · 20 public theorems · 2 definitions · 324 lines

This file develops Raney's (1953) / Flagg's totally-below (well-below) relation `PaperLib.Order.WellBelow` ($a \lhd b$) on an arbitrary complete lattice `L`: an element `a` is *well below* `b` if every subset `S : Set L` with `b ≤ sSup S` contains an element `s ∈ S` such that `a ≤ s`.

**Main definitions**

- `PaperLib.Order.WellBelow`: the totally-below / well-below relation $a \lhd b$ on a complete lattice.
- `PaperLib.Order.completelyDistribLatticeOfEqsSupWellBelow`: Raney's constructor of a `CompletelyDistribLattice` from `∀ b, b = sSup {a | WellBelow a b}`.

**Main results**

- `PaperLib.Order.wellBelow_def`, `PaperLib.Order.wellBelow_iff`: definitional and `grind`-indexed characterizations.
- `PaperLib.Order.WellBelow.le`, `PaperLib.Order.WellBelow.trans_le`, `PaperLib.Order.WellBelow.le_trans`, `PaperLib.Order.WellBelow.trans`: order compatibility and transitivity.
- `PaperLib.Order.bot_wellBelow_iff`, `PaperLib.Order.not_wellBelow_bot`, `PaperLib.Order.bot_wellBelow_top_iff`: behavior at `⊥` and `⊤`.
- `PaperLib.Order.wellBelow_sSup_iff`, `PaperLib.Order.wellBelow_iSup_iff`, `PaperLib.Order.wellBelow_sup_iff`, `PaperLib.OrderIso.wellBelow_iff`: interaction with suprema and order isomorphisms.
- `PaperLib.Order.eq_sSup_wellBelow`, `PaperLib.Order.completelyDistribLatticeOfEqsSupWellBelow_def`, `PaperLib.Order.nonempty_completelyDistribLattice_iff_forall_eq_sSup_wellBelow`: **Raney's Theorem**.
- `PaperLib.Order.WellBelow.exists_between`: interpolation property in completely distributive lattices.
- `PaperLib.Order.wellBelow_of_lt`, `PaperLib.Order.wellBelow_iff_lt`, `PaperLib.Order.wellBelow_set_iff`: concrete characterizations on complete linear orders and powersets.

**Literature-linked results**

- *theorem, exact match* — Order-theoretic calculus and dense interpolation of PaperLib.Order.WellBelow, Raney's theorem characterizing completely distributive lattices via b = sSup {a | WellBelow a b}, and characterizations on complete linear orders and powersets. (20 declarations; Raney 1952; Raney 1953; Flagg 1997; Gierz, Hofmann, Keimel et al. 1980)

**Sources**: [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Raney 1952](https://doi.org/10.1090/s0002-9939-1952-0052392-3), *Completely Distributive Complete Lattices*; [Raney 1953](https://doi.org/10.1090/s0002-9939-1953-0058568-4), *A Subdirect-Union Representation for Completely Distributive Complete Lattices*; [Flagg 1997](https://doi.org/10.1007/s000120050018), *Quantales and continuity spaces*


### Raney's Wedge-Below and Co-Wedge-Below Relations

`PaperLib.Order.CompleteLattice.WedgeBelow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/WedgeBelow.lean) · 64 public theorems · 6 definitions · 774 lines

This module develops Raney's wedge-below (`PaperLib.Order.WedgeBelow`) and co-wedge-below (`PaperLib.Order.CoWedgeBelow`) relations in ordered sets and complete lattices, Raney's (1953) characterization of completely distributive lattices, and concrete positive and negative witnesses.

**Main declarations**

- `PaperLib.Order.WedgeBelow`, `PaperLib.Order.CoWedgeBelow`: Raney's wedge-below and co-wedge-below relations, with unfolding lemmas (`PaperLib.Order.wedgeBelow_def`, `PaperLib.Order.wedgeBelow_iff`, `PaperLib.Order.coWedgeBelow_def`, `PaperLib.Order.coWedgeBelow_iff`) and `OrderDual` equivalences (`PaperLib.Order.coWedgeBelow_toDual_iff`, `PaperLib.Order.wedgeBelow_toDual_iff`, `PaperLib.Order.coWedgeBelow_ofDual_iff`, `PaperLib.Order.wedgeBelow_ofDual_iff`, `PaperLib.Order.coWedgeBelow_iff_wedgeBelow_toDual`, `PaperLib.Order.wedgeBelow_iff_coWedgeBelow_ofDual`).
- `PaperLib.Order.not_wedgeBelow_bot`, `PaperLib.Order.not_wedgeBelow_bot_bot`, `PaperLib.Order.bot_wedgeBelow_iff`, `PaperLib.Order.bot_wedgeBelow_of_ne_bot`, `PaperLib.Order.WedgeBelow.mono`, `PaperLib.Order.WedgeBelow.le`, `PaperLib.Order.WedgeBelow.trans`, and duals `PaperLib.Order.not_coWedgeBelow_top`, `PaperLib.Order.not_coWedgeBelow_top_top`, `PaperLib.Order.top_coWedgeBelow_iff`, `PaperLib.Order.top_coWedgeBelow_of_ne_top`, `PaperLib.Order.CoWedgeBelow.mono`, `PaperLib.Order.CoWedgeBelow.le`, `PaperLib.Order.CoWedgeBelow.trans`: complete-lattice monotonicity, reflexivity-bound, and extremum rules.
- `PaperLib.Order.sSup_wedgeBelow_eq`, `PaperLib.Order.sInf_coWedgeBelow_eq`, `PaperLib.Order.completelyDistribLatticeOfWedgeBelow`, `PaperLib.Order.completelyDistribLatticeOfCoWedgeBelow`, `PaperLib.Order.nonempty_completelyDistribLattice_iff_forall_eq_sSup_wedgeBelow`, `PaperLib.Order.nonempty_completelyDistribLattice_iff_forall_eq_sInf_coWedgeBelow`, `PaperLib.Order.nonempty_completelyDistribLattice_toLE_iff_forall_eq_sSup_wedgeBelow`: Raney's (1953) characterization of completely distributive lattices.
- `PaperLib.Order.wedgeBelow_sSup_iff`, `PaperLib.Order.wedgeBelow_iSup_iff`, `PaperLib.Order.wedgeBelow_biSup_iff`, `PaperLib.Order.wedgeBelow_sup_iff`, `PaperLib.Order.coWedgeBelow_sInf_iff`, `PaperLib.Order.coWedgeBelow_iInf_iff`, `PaperLib.Order.coWedgeBelow_biInf_iff`, `PaperLib.Order.coWedgeBelow_inf_iff`, `PaperLib.Order.exists_ne_bot_wedgeBelow_of_ne_bot`, `PaperLib.Order.exists_ne_top_coWedgeBelow_of_ne_top`, `PaperLib.Order.WedgeBelow.exists_between`, `PaperLib.Order.CoWedgeBelow.exists_between`: join/meet-primality, non-bottom/non-top density, and interpolation in completely distributive lattices.
- `PaperLib.Order.wedgeBelow_bool_iff`, `PaperLib.Order.coWedgeBelow_bool_iff`, `PaperLib.Order.sSup_wedgeBelow_eq_bool`, `PaperLib.Order.sInf_coWedgeBelow_eq_bool`, `PaperLib.Order.wedgeBelow_fin_three_iff`, `PaperLib.Order.coWedgeBelow_fin_three_iff`, `PaperLib.Order.sSup_wedgeBelow_eq_fin_three`, `PaperLib.Order.sInf_coWedgeBelow_eq_fin_three`: concrete positive witnesses on `Bool` and `Fin 3`.
- `PaperLib.Order.M3`, `PaperLib.Order.M3.sSup_wedgeBelow_atomA_ne`, `PaperLib.Order.M3.sInf_coWedgeBelow_atomA_ne`, `PaperLib.Order.M3.exists_sSup_wedgeBelow_ne`, `PaperLib.Order.M3.exists_sInf_coWedgeBelow_ne`, `PaperLib.Order.M3.not_nonempty_completelyDistribLattice`, `PaperLib.Order.M3.not_nonempty_completelyDistribLattice_toLE`: negative sharpness witness showing that a general `CompleteLattice` (`M₃`) need not satisfy Raney's identity.

**Literature-linked results**

- *theorem, exact match* — Proves Raney's (1953) characterization of completely distributive lattices via sSup of wedge-below elements (and dual sInf of co-wedge-below elements), the interpolation property, and non-complete-distributivity of the diamond lattice M_3. (7 declarations; Raney 1953)

**Sources**: [Raney 1953](https://doi.org/10.1090/s0002-9939-1953-0058568-4), *A Subdirect-Union Representation for Completely Distributive Complete Lattices*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### X-Top Lattices and Zariski-Like Topologies

`PaperLib.Order.CompleteLattice.XTop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/CompleteLattice/XTop.lean) · 141 public theorems · 34 definitions · 1,420 lines

This module develops relative lattice irreducibility notions, extremality classes (absolutely minimal and barely maximal elements, pointwise variants, max-properties, relative atomicity and coatomicity, and finite joinability of `⊤`), Zariski-like topologies on subsets `X : Set L` of a complete lattice via varieties and the `X`-radical closure, the Abuhlail–Lomp characterization of `Order.IsXTop` in terms of `Order.IsStronglyIrredIn (Order.radicalElems X)`, Noetherian and quasi-sober / spectral consequences, subspace inheritance, finite extremality remarks, the bridge to `PrimeSpectrum R` for any commutative semiring `R`, and concrete lattice witnesses.

**Main declarations**

- `Order.IsIrredIn`, `Order.IsCompletelyIrredIn`, `Order.IsStronglyIrredIn`, `Order.IsCompletelyStronglyIrredIn`: finite and complete (strong) irreducibility relative to a subset `B : Set L`, with antitonicity in `B`, `≠ ⊤`, the implication chain, finite collapse, and the binary-meet characterization `Order.isStronglyIrredIn_iff_binary`.
- `Order.minElems`, `Order.maxElems`, `Order.IsAbsMin`, `Order.IsBarelyMax`, `Order.absMinElems`, `Order.barelyMaxElems`, `Order.IsAMin`, `Order.IsBMax`, `Order.IsPAMin`, `Order.IsPBMax`, `Order.HasMaxPropertyOn`, `Order.HasCompleteMaxPropertyOn`, `Order.HasMaxProperty`, `Order.HasCompleteMaxProperty`, `Order.IsXAtomic`, `Order.IsXCoatomic`, `Order.IsFinitelyJoinableTop`: extremality and relative atomicity classes, with `Order.isAbsMin_iff_mem_minElems_and_csi`, `Order.isBarelyMax_iff_mem_maxElems_and_csi`, and `Order.isFinitelyJoinableTop_iff_isCompactElement_top`.
- `Order.XTop`, `Order.XTop.variety`, `Order.XTop.basicOpen`, `Order.XTop.vanishingInf`, `Order.xRadical`, `Order.radicalElems`, `Order.IsXTop`: carrier, Galois connection, radical closure, Zariski-like topology (`Order.XTop.instTopologicalSpace`), specialization order (`Order.XTop.specializes_iff_le`), `Order.XTop.instT0Space`, `Order.XTop.closedsOrderIsoRadicalElems`, and `Order.XTop.maxElems_eq_maxElems_radicalElems`.
- `Order.XTop.noetherianSpace_iff_wellFoundedGT_radicalElems`, `Order.XTop.isIrreducible_variety_iff`, `Order.XTop.mem_of_isStronglyIrredIn_of_quasiSober`, `Order.XTop.mem_of_isStronglyIrredIn_of_spectralSpace`, `Order.XTop.finite_minElems_of_noetherianSpace`: Noetherian and sober/spectral characterizations.
- `Order.isXTop_iff_forall_isStronglyIrredIn_radicalElems`: the Abuhlail–Lomp characterization of `Order.IsXTop`.
- `Order.IsXTop.of_subset`, `Order.XTop.isEmbedding_inclusion`: subspace inheritance for `X`-top subsets.
- `Ideal.primeSet`, `Ideal.isXTop_primeSet`, `PrimeSpectrum.orderIsoXTop`, `PrimeSpectrum.homeomorphXTop`, `Ideal.isFinitelyJoinableTop`: prime spectrum and ideal-top compactness bridges.

**Literature-linked results**

- *theorem, exact match* — Defines relative irreducibility and strong irreducibility in complete lattices, absolutely minimal and barely maximal extremality classes, Zariski-like varieties and X-radicals, X-top lattices, and the homeomorphism with PrimeSpectrum R. (20 declarations; Abuhlail & Lomp 2015; Abuhlail & Lomp 2017)
- *theorem, exact match* — Proves the Abuhlail-Lomp characterization of IsXTop via strong irreducibility in radicalElems X, Noetherianity and quasi-sober/spectral membership theorems, subspace inheritance, and verification that Ideal.primeSet R is X-top for any commutative semiring R. (13 declarations; Abuhlail & Lomp 2015; Abuhlail & Lomp 2017; Johnstone 1982)

**Sources**: [Abuhlail & Lomp 2015](https://doi.org/10.1142/s0219498816500468), *On topological lattices and their applications to module theory*; [Abuhlail & Lomp 2017](https://doi.org/10.1090/conm/697/14060), *On the strength of some topological lattices*; Johnstone 1982, *Stone Spaces*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


