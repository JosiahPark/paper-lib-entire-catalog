# Galois Connection

Area `PaperLib.Order.GaloisConnection` of DeepMind's PaperLib: 7 modules, 455 public theorems, 94 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ActionGalois` | 36 | Base-Filtered Polarity Galois Correspondence and Closed-Subbasis Realizability |
| `FiniteInt` | 35 | Galois Connections Between Finite Subsets of `ℤ` |
| `FormalConceptDuquenneGuig/FormalConceptBasis` | 118 | Formal Concept Lattices, Ganter–Wille Theorem, Guigues–Duquenne Basis, and Next-Closure |
| `FormalCoverContactAlgInterop/CoverContactBridge` | 104 | Formal Cover, Nucleus, and Boolean Contact Galois Bridge |
| `Polarity/Defs` | 39 | Ordered Polarities and Presented Concept Lattices |
| `Polarity/Intermediate` | 66 | Intermediate Structures and Separating Ordered Polarities |
| `ResiduatedCanExtInterop/ResiduatedExtensionBridge` | 57 | Gehrke–Harding `σ`/`π`-Extensions, Adjoint Lifts, and Residuated Canonical Extensions |

### Base-Filtered Polarity Galois Correspondence and Closed-Subbasis Realizability

`PaperLib.Order.GaloisConnection.ActionGalois` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/GaloisConnection/ActionGalois.lean) · 36 public theorems · 4 definitions · 754 lines

This module develops two general order-theoretic and topological constructions across universe levels:

1. **Base-filtered polarity Galois correspondence (`namespace Order`)**: Given a binary relation `r : α → β → Prop` and a base set `B : Set α`, we define the family `Order.extentsAbove r B` of `r`-extents containing `B` and the family `Order.intentsOfAbove r B` of `r`-intents realized as upper polars of supersets of `B`. We establish membership, closure-operator, and intersection properties (noting the nonemptiness hypothesis required for intersections in `Order.intentsOfAbove r B`), together with the order isomorphism `Order.extentsAboveOrderIsoIntentsOfAbove` between `(Order.extentsAbove r B)ᵒᵈ` and `Order.intentsOfAbove r B` and its compatibility with `Order.extentClosedsOrderIsoIntentClosedsDual`.
2. **Coarsest topology realizing a closed subbasis (`namespace TopologicalSpace`)**: Given a family `ℱ : Set (Set X)`, `TopologicalSpace.ofClosedSubbasis ℱ` is the coarsest topology in which every member of `ℱ` is closed (`TopologicalSpace.le_ofClosedSubbasis_iff`). We characterize closed sets of `TopologicalSpace.ofClosedSubbasis ℱ` as arbitrary intersections of finite unions from `ℱ` (`TopologicalSpace.isClosed_ofClosedSubbasis_iff` and its nonempty refinement `TopologicalSpace.isClosed_ofClosedSubbasis_nonempty_iff`), prove the realizability equivalence `TopologicalSpace.closedSubbasis_realizable_tfae` relative to a target family `𝒜 : Set (Set X)` with `∅ ∉ 𝒜` and a top-bounding member `s₀ ∈ ℱ`, derive sufficient closure conditions (`TopologicalSpace.closedSubbasis_realizable_of_union_closed`), and establish a binary-union characterization (`TopologicalSpace.closedSubbasis_realizable_iff_union_closed`) when `𝒜` is union-closed and `ℱ` is closed under nonempty intersections.
3. **Concrete non-vacuity and sharpness witnesses**: Explicit constructions on `Fin 3` exhibiting a nontrivial base-filtered polarity correspondence as well as both realizable and non-realizable closed subbases.

**Main declarations**

- `Order.extentsAbove`, `Order.extentsAbove_def`, `Order.mem_extentsAbove_iff`, `Order.mem_extentsAbove_iff_eq`, `Order.mem_extentsAbove_iff_isClosed_extentClosure`, `Order.univ_mem_extentsAbove`, `Order.lowerPolar_mem_extentsAbove_of_subset`, `Order.sInter_mem_extentsAbove`, `Order.iInter_mem_extentsAbove`
- `Order.iInter_lowerPolar_eq`, `Order.iInter_upperPolar_eq`
- `Order.intentsOfAbove`, `Order.intentsOfAbove_def`, `Order.mem_intentsOfAbove_iff`, `Order.mem_intentsOfAbove_iff_eq`, `Order.mem_intentsOfAbove_iff_isClosed_intentClosure`, `Order.upperPolar_mem_intentsOfAbove`, `Order.upperPolar_mem_intentsOfAbove_self`, `Order.subset_upperPolar_of_mem_intentsOfAbove`, `Order.sInter_mem_intentsOfAbove`, `Order.iInter_mem_intentsOfAbove`
- `Order.extentsAboveOrderIsoIntentsOfAbove`, `Order.extentsAboveOrderIsoIntentsOfAbove_apply`, `Order.extentsAboveOrderIsoIntentsOfAbove_apply_coe`, `Order.extentsAboveOrderIsoIntentsOfAbove_symm_apply`, `Order.extentsAboveOrderIsoIntentsOfAbove_symm_apply_coe`, `Order.extentsAboveOrderIsoIntentsOfAbove_coe_eq_ambient`
- `TopologicalSpace.ofClosedSubbasis`, `TopologicalSpace.ofClosedSubbasis_def`, `TopologicalSpace.le_ofClosedSubbasis_iff`, `TopologicalSpace.isClosed_of_mem_ofClosedSubbasis`, `TopologicalSpace.isClosed_ofClosedSubbasis_iff`, `TopologicalSpace.isClosed_ofClosedSubbasis_nonempty_iff`, `TopologicalSpace.subset_le_ofClosedSubbasis`, `TopologicalSpace.closedSubbasis_realizable_tfae`, `TopologicalSpace.closedSubbasis_realizable_of_union_closed`, `TopologicalSpace.closedSubbasis_realizable_iff_union_closed`

**Literature-linked results**

- *theorem, close match* — Base-filtered polarity Galois correspondence between closed extents above a base set and their dual intents. (4 declarations; Erne, Koslowski, Melton & Strecker 1993)
- *theorem, close match* — Polarity closure systems and the coarsest topology realizing a prescribed closed subbasis. (5 declarations; Davey & Priestley 2002)

**Sources**: [Erne, Koslowski, Melton & Strecker 1993](https://doi.org/10.1111/j.1749-6632.1993.tb52513.x), *A Primer on Galois Connections*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Denecke, Erné & Wismath 2004](https://doi.org/10.1007/978-1-4020-1898-5), *Galois Connections and Applications*


### Galois Connections Between Finite Subsets of `ℤ`

`PaperLib.Order.GaloisConnection.FiniteInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/GaloisConnection/FiniteInt.lean) · 35 public theorems · 5 definitions · 597 lines

Flags: 1 formalization caveat

This module develops the order-theoretic and arithmetic theory of Galois connections between nonempty finite linear orders and finite subsets or integer intervals `Finset.Icc (0 : ℤ) (k : ℤ)`. It provides scoped bounded-order structure on nonempty finite subsets of a linear order, characterization identities and fiber cardinalities for Galois connections, and a general construction of Galois connections from a pair of maps hitting the extremal values.

**Main declarations**

- `Finset.coeBoundedOrder`, `Finset.coe_bot_coeBoundedOrder`, `Finset.coe_top_coeBoundedOrder`, `Finset.instFactNonemptyIccZeroNat`, `Finset.coe_bot_iccZeroNat`, `Finset.coe_top_iccZeroNat`: scoped bounded-order instances on nonempty finite subsets of a linear order and integer intervals `Finset.Icc (0 : ℤ) (k : ℤ)`.
- `GaloisConnection.intApply`, `GaloisConnection.intApply_def`, `GaloisConnection.intApply_of_mem`, `GaloisConnection.intApply_coe`, `GaloisConnection.intApply_of_notMem`, `GaloisConnection.intApply_mem`: `ℤ`-valued extension of maps between finite subsets of `ℤ`.
- `GaloisConnection.apply_eq_min'_filter`, `GaloisConnection.symm_apply_eq_max'_filter`, `GaloisConnection.apply_eq_bot_iff`, `GaloisConnection.apply_eq_iff_of_ne_bot`, `GaloisConnection.apply_eq_iff_of_ne_min'`, `GaloisConnection.apply_icc_eq_iff`, `GaloisConnection.card_filter_apply_eq_sub`, `GaloisConnection.card_filter_apply_eq_toNat_sub`: characterization and fiber cardinality identities for Galois connections.
- `GaloisConnection.galoisLeft`, `GaloisConnection.galoisRight`, `GaloisConnection.galoisConnection_of_range_top_bot`, `GaloisConnection.galoisLeftInt`, `GaloisConnection.galoisRightInt`, `GaloisConnection.galoisConnection_int_of_range_max'_min'`: construction of Galois connections from arbitrary (possibly infinite) source types `X`.
- `GaloisConnection.exists_icc_halving_double`, `GaloisConnection.exists_int_of_finset_card`: concrete non-vacuity witnesses for integer-interval fiber cardinalities and range-pair Galois connections.

**Literature-linked results**

- *theorem, close match* — Extremal left/right adjoint formulas and constructors for Galois connections between finite linear orders and integer intervals. (7 declarations; Erne, Koslowski, Melton & Strecker 1993)

**Sources**: [Erne, Koslowski, Melton & Strecker 1993](https://doi.org/10.1111/j.1749-6632.1993.tb52513.x), *A Primer on Galois Connections*; [Denecke, Erné & Wismath 2004](https://doi.org/10.1007/978-1-4020-1898-5), *Galois Connections and Applications*


### Formal Concept Lattices, Ganter–Wille Theorem, Guigues–Duquenne Basis, and Next-Closure

`PaperLib.Order.GaloisConnection.FormalConceptDuquenneGuig.FormalConceptBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/GaloisConnection/FormalConceptDuquenneGuig/FormalConceptBasis.lean) · 118 public theorems · 30 definitions · 1,403 lines

This module develops Ganter–Wille Formal Concept Analysis for binary incidence contexts `(G, M, I)` and attribute-implication closure theories under standard Lean axioms, reusing canonical carriers from `Mathlib.Order.Concept`, `CompleteIrreducible`, `ContextClosure`, `FormalConcept`, `ImplicationalBase`, and `DuquenneGuiguesBase`.

**Main Results**

- **Galois Connections & Canonical Concept API**: `FormalConcept G M I` (`abbrev` for `Concept G M I`), `conceptGaloisConnection`, `objectConcept`, `attributeConcept`, `objectConcept_le_attributeConcept_iff`, and Galois order isomorphisms onto `(extentClosure I).Closeds` and `((intentClosure I).Closeds)ᵒᵈ`.
- **Clarification & Context Morphisms**: `clarifiedContext` quotienting duplicate objects and attributes with `clarifiedConceptOrderIso`, plus Galois-compatible `ContextMorphism` pairs `(f : G₁ → G₂, g : M₂ → M₁)` inducing an adjunction `GaloisConnection φ.map φ.comap` preserving arbitrary joins and meets.
- **Ganter–Wille Fundamental Theorem**: `ganterWille_fundamentalTheorem_conceptLattice` and standard-context representation `finiteCompleteLatticeStandardContextOrderIso` on `CompleteSupIrred` × `CompleteInfIrred`.
- **Guigues–Duquenne Minimum Basis**: `intentClosureSystem`, `IsPseudoIntent`, `duquenneGuiguesCanonicalBase`, `isPseudoIntent_recursive_iff`, and `duquenneGuigues_pseudoIntent_minimumBasis` establishing soundness, Armstrong completeness, exact cardinality, and global minimum cardinality.
- **Lectic Order & Ganter's Next-Closure Algorithm**: `lecticLT` proved to satisfy `IsStrictTotalOrder`, `lecticPlus`, `nextClosureStep`, and `ganter_nextClosure_thm` showing `nextClosureStep` computes the unique lectically least closed set strictly above `A`.
- **Non-Vacuity & Sharpness Witnesses**: Concrete witnesses on `Fin 4` and `Fin 3` demonstrating clarification reduction, context morphisms, strict minimality over a reduced non-minimum base, and lectic enumeration via `nextClosureStep`.

**Literature-linked results**

- *theorem, exact match* — Formal concept lattices, context clarification, Galois-compatible context morphisms, and the Ganter–Wille Fundamental Theorem with standard-context representation. (10 declarations; Wille 2009)
- *theorem, exact match* — Pseudo-intents and the Guigues–Duquenne minimum canonical implication basis of a finite formal context. (4 declarations; Guigues & Duquenne 1986)

**Sources**: [Wille 2009](https://doi.org/10.1007/978-3-642-01815-2_23), *RESTRUCTURING LATTICE THEORY: AN APPROACH BASED ON HIERARCHIES OF CONCEPTS*; [Guigues & Duquenne 1986](https://zbmath.org/?q=an:1504.68217), *Familles minimales d'implications informatives résultant d'un tableau de données binaires*; [Distel & Sertkaya 2011](https://doi.org/10.1016/j.dam.2010.12.004), *On the complexity of enumerating pseudo-intents*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Formal Cover, Nucleus, and Boolean Contact Galois Bridge

`PaperLib.Order.GaloisConnection.FormalCoverContactAlgInterop.CoverContactBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/GaloisConnection/FormalCoverContactAlgInterop/CoverContactBridge.lean) · 104 public theorems · 21 definitions · 1,196 lines

This module constructs an interoperable bridge across formal topology (`BasicCover`, `ConvergentCover`, `BasicTopology`, `AxiomSet`, `IndCov`, `CoverQuotient`), frame nuclei and Booleanization sublocales (`Nucleus`, `Sublocale.booleanization`, `Heyting.Regular`), De Vries well-inside structures (`Order.RatherBelow`, `PaperLib.Order.DeVries`), and Boolean contact algebras (`PaperLib.BooleanContactAlgebra.IsContactRelation`, `overlapContact`, `wellInsideOfContact`, `ContactIso`), all verified under standard Lean axioms.

**Main declarations**

- **Galois connections induced by `BasicCover` saturation and positivity**:
- `Order.FormalCoverContactInterop.downCover`, `interiorCover`, and `basicCover_interiorCover_galoisConnection` (`downCover 𝒮 ⊣ interiorCover 𝒮`), together with the closure operator `downCoverClosureOperator` and fixpoint identities.
- `Order.FormalCoverContactInterop.coverQuotientRep` and `basicCoverQuotientGaloisInsertion` (`CoverQuotient.mk ⊣ coverQuotientRep 𝒮`).
- `Order.FormalCoverContactInterop.toPosRestFix`, `basicTopologyPosRestGaloisCoinsertion` (coinsertion between positivity fixpoints and `Set 𝒯`), and `posRest_upper_of_compatible`.
- **Regular-open Boolean algebras of convergent covers and frame-closure contact**:
- `Order.FormalCoverContactInterop.frameClosureContact` on `Heyting.Regular L`, proved to be a Boolean contact relation via `(DV1)`–`(DV5)` on `Order.RatherBelow` (`isContactRelation_frameClosureContact`, `wellInsideOfContact_frameClosureContact_iff`, `overlapContact_le_frameClosureContact`).
- `Order.FormalCoverContactInterop.coverRegularContact` on convergent covers, `coverRegularOverlap_iff_quotientPosPred`, contact isomorphism along `Sublocale.booleanizationOrderIsoRegular` (`booleanizationContactIsoRegular`), and the topological characterization `frameClosureContact_opens_iff` together with `regularOpenOrderIsoHeytingRegularOpens`.
- **Nontangential well-inside laws and discrete overlap contact**:
- Complete Boolean contact calculus for `PaperLib.BooleanContactAlgebra.wellInsideOfContact` (`booleanContact_nontangentialPart_trans` and companion lattice/complement laws).
- `booleanAlgebra_overlapContact_iff_meetNeBot`, `booleanAlgebra_overlapContact_iff_wellInside_le`, `booleanAlgebra_overlapContact_tfae`, and overlap collapse for complete Boolean algebras and discrete covers (`booleanFrame_frameClosureContact_isOverlapContact`, `discreteAxiomSet_frameClosureContact_isOverlapContact`).
- **Cantor clopen contact + `IndCov` witness and topological separation witness**:
- `cantorCylinderSet`, `cantorCylinder`, `cantorAxiomSet`, `indCov_cantorAxiomSet_cylinders`, and `cantorClopenContact_indCov_witness`.
- `regularOpensIoo` and `realRegularOpen_overlap_lt_frameClosure_witness` separating `overlapContact < frameClosureContact` on `Heyting.Regular (TopologicalSpace.Opens ℝ)`.

**Literature-linked results**

- *theorem, close match* — Galois connections induced by formal cover saturation and quotient suplattice embeddings in formal topology. (3 declarations; Sambin 1987)
- *theorem, exact match* — Basic topologies and the positivity Galois coinsertion in Sambin's formal topology. (3 declarations; Sambin 2003)
- *theorem, exact match* — Boolean contact relations on regular-open algebras of frames and convergent covers and their well-inside / rather-below correspondence. (5 declarations; Düntsch & Winter 2005)
- *theorem, close match* — Proximity/de Vries well-inside duality for Boolean contact algebras on regular-open Boolean algebras. (3 declarations; Dimov & Vakarelov 2006)

**Sources**: [Sambin 1987](https://doi.org/10.1007/978-1-4613-0897-3_12), *Intuitionistic Formal Spaces — A First Communication*; [Sambin 2003](https://doi.org/10.1016/s0304-3975(02)00704-1), *Some points in formal topology*; [Düntsch & Winter 2005](https://doi.org/10.1016/j.tcs.2005.06.030), *A representation theorem for Boolean contact algebras*; [Dimov & Vakarelov 2006](https://doi.org/10.3233/fun-2006-742-303), *Contact Algebras and Region-based Theory of Space: A Proximity Approach – I*; Johnstone 1982, *Stone Spaces*


### Ordered Polarities and Presented Concept Lattices

`PaperLib.Order.GaloisConnection.Polarity.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/GaloisConnection/Polarity/Defs.lean) · 39 public theorems · 8 definitions · 478 lines

This module defines ordered polarities (`PaperLib.Order.Polarity`) between two preorders $\mathcal{O}$ and $\mathcal{K}$—relations $R : \mathcal{K} \to \mathcal{O} \to \mathrm{Prop}$ that are antitone on the left and monotone on the right—together with their dual polarities (`PaperLib.Order.Polarity.dual`), canonical preorder polarities (`PaperLib.Order.Polarity.ofPreorder`), and the complete lattice presented by a polarity via Mathlib's `Concept`.

**Main declarations**

- `PaperLib.Order.Polarity`: an antitone-monotone binary relation `rel : K → O → Prop` between preorders `O` and `K`, with `PaperLib.Order.Polarity.rel_of_le`, `PaperLib.Order.Polarity.dual`, `PaperLib.Order.Polarity.dual_rel`, `PaperLib.Order.Polarity.dual_dual`, and `PaperLib.Order.Polarity.ofPreorder`.
- `PaperLib.Order.Polarity.conceptOpen`, `PaperLib.Order.Polarity.conceptClosed`: canonical monotone maps `O →o Concept K O P.rel` and `K →o Concept K O P.rel`, with join-density (`PaperLib.Order.Polarity.isSupDense_range_conceptClosed`), meet-density (`PaperLib.Order.Polarity.isInfDense_range_conceptOpen`), and order equivalence `PaperLib.Order.Polarity.conceptClosed_le_conceptOpen_iff`.
- `PaperLib.Order.Polarity.orderIsoConcept`: uniqueness of the complete lattice presented by a join-dense map `p : K →o L` and meet-dense map `q : O →o L` satisfying `p A ≤ q U ↔ P.rel A U`.
- `PaperLib.Order.Polarity.dualConceptOrderIso`: canonical order isomorphism `Concept Oᵒᵈ Kᵒᵈ P.dual.rel ≃o (Concept K O P.rel)ᵒᵈ` intertwining `conceptOpen` and `conceptClosed`.

**Sources**: [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2_1), *Order-theoretic Foundations*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Wille 2009](https://doi.org/10.1007/978-3-642-01815-2_23), *RESTRUCTURING LATTICE THEORY: AN APPROACH BASED ON HIERARCHIES OF CONCEPTS*


### Intermediate Structures and Separating Ordered Polarities

`PaperLib.Order.GaloisConnection.Polarity.Intermediate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/GaloisConnection/Polarity/Intermediate.lean) · 66 public theorems · 13 definitions · 654 lines

This module develops the intermediate preorder structure `PaperLib.Order.Polarity.Intermediate` of an ordered polarity `P : PaperLib.Order.Polarity O K`, explicit characterizations of all four order cases on `P.Intermediate`, duality symmetry (`PaperLib.Order.Polarity.dualIntermediateOrderIso`), separating polarities (`PaperLib.Order.Polarity.IsSeparating`), order embeddings into `Concept K O P.rel` and `P.Intermediate`, and preservation of existing greatest lower bounds and least upper bounds under separating polarities.

**Main declarations**

- `PaperLib.Order.Polarity.Intermediate`, `PaperLib.Order.Polarity.equivSum`, `PaperLib.Order.Polarity.iotaOpen`, `PaperLib.Order.Polarity.iotaClosed`: the intermediate structure wrapping `O ⊕ K` with the preorder pulled back from `Concept K O P.rel` via `Preorder.lift`, together with the monotone map `PaperLib.Order.Polarity.toConcept : P.Intermediate →o Concept K O P.rel`.
- `PaperLib.Order.Polarity.iotaClosed_le_iotaOpen_iff`, `PaperLib.Order.Polarity.iotaOpen_le_iotaOpen_iff`, `PaperLib.Order.Polarity.iotaClosed_le_iotaClosed_iff`, `PaperLib.Order.Polarity.iotaOpen_le_iotaClosed_iff`: explicit relation characterizations of the four polarity-order cases, plus `PaperLib.Order.Polarity.monotone_iotaOpen`, `PaperLib.Order.Polarity.monotone_iotaClosed`, and `PaperLib.Order.Polarity.dualIntermediateOrderIso`.
- `PaperLib.Order.Polarity.IsSeparating`: separating ordered polarities, with `PaperLib.Order.Polarity.isSeparating_def`, `PaperLib.Order.Polarity.isSeparating_iff`, `PaperLib.Order.Polarity.isSeparating_iff_rel`, `PaperLib.Order.Polarity.IsSeparating.dual`, `PaperLib.Order.Polarity.isSeparating_dual_iff`, and order embeddings `PaperLib.Order.Polarity.IsSeparating.conceptOpenOrderEmbedding`, `PaperLib.Order.Polarity.IsSeparating.conceptClosedOrderEmbedding`, `PaperLib.Order.Polarity.IsSeparating.iotaOpenOrderEmbedding`, and `PaperLib.Order.Polarity.IsSeparating.iotaClosedOrderEmbedding`.
- `PaperLib.Order.Polarity.IsSeparating.isGLB_image`, `PaperLib.Order.Polarity.IsSeparating.isLUB_image` (and their specializations to `P.conceptClosed`, `P.conceptOpen`, `P.iotaClosed`, and `P.iotaOpen`): preservation of existing infima and suprema under separating polarities.
- `PaperLib.Order.Polarity.isSeparating_ofPreorder`, `PaperLib.Order.Polarity.isSeparating_ofPreorder_bool`, `PaperLib.Order.Polarity.exists_not_isSeparating_bool_punit`, and `PaperLib.Order.Polarity.exists_not_isSeparating_bool`: positive and negative separating polarity witnesses.

**Sources**: [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2_1), *Order-theoretic Foundations*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Wille 2009](https://doi.org/10.1007/978-3-642-01815-2_23), *RESTRUCTURING LATTICE THEORY: AN APPROACH BASED ON HIERARCHIES OF CONCEPTS*


### Gehrke–Harding `σ`/`π`-Extensions, Adjoint Lifts, and Residuated Canonical Extensions

`PaperLib.Order.GaloisConnection.ResiduatedCanExtInterop.ResiduatedExtensionBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/GaloisConnection/ResiduatedCanExtInterop/ResiduatedExtensionBridge.lean) · 57 public theorems · 13 definitions · 1,391 lines

This module develops Gehrke–Harding lower (`f^σ`) and upper (`f^π`) canonical extensions of monotone maps, lifts Galois connections to adjoint pairs `(f^σ, g^π)`, constructs unique smooth `CompleteLatticeHom` lifts of `BoundedLatticeHom`s, equips canonical extensions of bounded commutative residuated lattices with `(sigmaMul, piHimp)`, and connects `HeytingAlgebra.toCommResiduatedLattice`, `LinearOrder.toCommResiduatedLattice`, `RLHom.toBoundedLatticeHom`, and `RLHom.id` (`PaperLib.Order.Lattice.ResiduatedSpectrum.Basic`) with Heyting-implication-preserving lifts on `L^δ`.

**Main declarations**

- **Gehrke–Harding `σ`/`π`-extensions**: `mapSigmaExtClosed`, `mapSigmaExt`, `mapPiExtOpen`, `mapPiExt` (with monotonicity, closed/open evaluation, and embedding lemmas), `isClosedElem_mapSigmaExt_of_isClosedElem`, `isOpenElem_mapPiExt_of_isOpenElem`, `mapSigmaExt_le_mapPiExt`, `mapSigmaExt_eq_mapPiExt_of_isClosedElem`, `mapSigmaExt_eq_mapPiExt_of_isOpenElem`, `mapSigmaExt_eq_sigmaExt`, `mapPiExt_eq_piExt`, `mapSigmaExt_id`, `mapPiExt_id`.
- **Galois connection and smooth lifts**: `sigmaPiExtension_galoisConnection_adj`, `mapSigmaExt_sSup_of_galoisConnection`, `mapPiExt_sInf_of_galoisConnection`, `canonicalExtension_sigmaPi_galoisConnection_adj`, `mapSigmaExt_sSup_of_supBotHom`, `mapPiExt_sInf_of_infTopHom`, `mapSigmaExt_eq_mapPiExt_of_supBotHom`, `mapSigmaExt_eq_mapPiExt_of_infTopHom`, `completeLatticeHom_eq_of_emb_eq`, `smoothLift`, `smoothLift_eq_mapPiExt`, `smoothLift_emb`, `smoothLift_id`, `smoothLift_comp`, `canonicalExt_boundedLatticeHom_smoothLift`.
- **Residuated and Heyting canonical extensions**: `sigmaMulClosed`, `sigmaMul`, `piHimpClosedOpen`, `piHimp`, `sigmaMul_of_isClosedElem`, `sigmaMul_le_iff_le_piHimp`, `sigmaMul_comm`, `sigmaMul_assoc`, `sigmaMul_one_right`, `one_sigmaMul`, `canonCommResiduatedLattice`, `isIntegralResiduated_canonCommResiduatedLattice`, `embRLHom`, `embRLHom_apply`, `isCanonicalExtension_map_himp`, `heytingEmbRLHom`, `heytingEmbRLHom_apply`, `heytingToResiduated_rlHom_preservesImp`, `heytingToResiduated_rlHom_id`, `linearOrder_toCommResiduatedLattice_eq_heyting`, `linearOrder_isCanonicalExtension_map_godelImp`.
- **Separation example**: `exists_monotone_sigmaExt_lt_piExt`.

**Literature-linked results**

- *theorem, exact match* — Gehrke–Harding lower (σ) and upper (π) canonical extensions of monotone maps, Galois connection lifting (f^σ ⊣ g^π), and unique smooth lifts of bounded lattice homomorphisms. (9 declarations; Gehrke & Harding 2001)
- *theorem, close match* — Canonical extensions of residuated operations (σ-multiplication and π-implication) on bounded commutative residuated lattices and Heyting algebras. (5 declarations; Gehrke & Jónsson 2000)

**Sources**: [Gehrke & Harding 2001](https://doi.org/10.1006/jabr.2000.8622), *Bounded Lattice Expansions*; [Gehrke & Jónsson 2000](https://doi.org/10.1023/a:1005298632302), *Duality and Canonical Extensions of Bounded Distributive Lattices with Operators, and Applications to the Semantics of Non-Classical Logics I*; [Galatos, Jipsen, Kowalski & Ono 2007](https://doi.org/10.1016/s0049-237x(07)x8002-9), *Residuated Lattices: An Algebraic Glimpse at Substructural Logics*


