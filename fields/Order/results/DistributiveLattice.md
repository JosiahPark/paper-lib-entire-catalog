# Distributive Lattice

Area `PaperLib.Order.DistributiveLattice` of DeepMind's PaperLib: 14 modules, 870 public theorems, 184 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BirkhoffMedian/PentagonDiamondMedian` | 65 | Birkhoff's $M_3$--$N_5$ Theorem, Ternary Medians, and Unique Complements |
| `CanonicalExtTripleInterop/CanonicalExtensionBridge` | 39 | Triple-Silo Unification of Canonical Lattice and Boolean Algebra Extensions |
| `CanonicalExtension/Basic` | 27 | Canonical Extensions: Irreducible Density, `kappaIso`, and Uniqueness |
| `CanonicalExtension/Defs` | 35 | Canonical Extensions: Definitions, Open/Closed Elements, and Concrete Construction |
| `CanonicalExtension/DualSpace` | 31 | Canonical Extensions: Dual Priestley Space on Completely Meet-Irreducible Elements |
| `CanonicalExtension/Extensions` | 35 | Canonical Extensions: Sigma and Pi Extensions, Smoothness, Adjoints, and Products |
| `CanonicalExtension/Operators` | 63 | Canonical Extensions: Three-Sorted Double Operators and Dual Partial Operations |
| `FormalTopCoverFrameInterop/CoverFrameBridge` | 91 | Basic, Convergent, and Inductive Formal Cover Frame Bridge |
| `PriestleyDuality/Basic` | 85 | Priestley Duality for Bounded Distributive Lattices |
| `PriestleyDuality/Category` | 46 | Categorical Priestley Duality Between `BddDistLatᵒᵖ` and `PaperLib.Order.PriestleySpaceCat` |
| `PriestleyDuality/Semicontinuity` | 44 | Ordered-Space Semicontinuity, Nachbin Order-Equalizer Closure, and Open Down-Set Topologies |
| `PrimeFilterPriestley` | 65 | Prime-Filter Separation and Priestley Space Duality |
| `PrimeIdealPriestley` | 114 | Prime-Ideal Priestley Duality, Categorical Equivalence, and Birkhoff Specialization |
| `QuantaleWordLatticeSilo/QuantaleUnitIdempotentWordLatticeUnification` | 130 | Unital and Upward Power-Set Quantales over Commutative Words |

### Birkhoff's $M_3$--$N_5$ Theorem, Ternary Medians, and Unique Complements

`PaperLib.Order.DistributiveLattice.BirkhoffMedian.PentagonDiamondMedian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/BirkhoffMedian/PentagonDiamondMedian.lean) · 65 public theorems · 15 definitions · 960 lines

This module develops the classical characterization of distributive lattices via forbidden sublattices ($N_5$ and $M_3$), lattice cancellation, the Birkhoff--Kiss ternary median operation, Sholander's equational laws, metric-style ternary betweenness, and uniqueness of complements in bounded distributive lattices. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.PriestleySikorski.IsDistributiveLattice`, `Order.PriestleySikorski.distribLatticeOfIsDistributive`: `Prop`-level distributivity predicate and definitional upgrade to `DistribLattice`.
- `Order.PriestleySikorski.HasLatticeCancellation`: lattice cancellation law (`a ⊓ x = a ⊓ y → a ⊔ x = a ⊔ y → x = y`).
- `Order.PriestleySikorski.IsPentagonConfig`, `Order.PriestleySikorski.IsDiamondTuple`: five-tuple characterizations of embedded pentagon ($N_5$) and diamond ($M_3$) configurations.
- `Order.PriestleySikorski.latticeMedian`, `Order.PriestleySikorski.latticeDualMedian`: Birkhoff--Kiss ternary lattice median and its dual.
- `Order.PriestleySikorski.MedianBetween`: ternary median betweenness (`latticeMedian a x b = x`).
- `Order.PriestleySikorski.booleanAlgebraOfDistribComplemented`: `BooleanAlgebra` upgrade on a complemented bounded lattice satisfying `IsDistributiveLattice`.

**Main results**

- `Order.PriestleySikorski.isDistributiveLattice_iff_hasLatticeCancellation`: equivalence of distributivity and lattice cancellation.
- `Order.PriestleySikorski.distributive_iff_noPentagonNoDiamond`, `Order.PriestleySikorski.distributive_iff_noPentagonTupleNoDiamondTuple`, `Order.PriestleySikorski.distributive_tfae`: Birkhoff's $M_3$--$N_5$ theorem in sublattice, homomorphism, and tuple forms, combined into a six-way `List.TFAE` equivalence.
- `Order.PriestleySikorski.latticeMedian_le_latticeDualMedian`, `Order.PriestleySikorski.distributive_iff_medianSelfDual`: general-lattice median comparison and the Birkhoff--Kiss self-duality characterization of distributivity.
- `Order.PriestleySikorski.latticeMedian_distrib`, `Order.PriestleySikorski.latticeMedian_distrib_right`, `Order.PriestleySikorski.latticeMedian_distrib_three`, `Order.PriestleySikorski.latticeMedian_absorb_left`, `Order.PriestleySikorski.latticeMedian_absorb_right`: Sholander equational laws.
- `Order.PriestleySikorski.medianBetween_iff_mem_Icc`, `Order.PriestleySikorski.medianBetween_antisymm`, `Order.PriestleySikorski.medianBetween_convex`, `Order.PriestleySikorski.medianBetween_triple_iff`: interval characterization, metric axioms, and unique-median property of ternary betweenness.
- `Order.PriestleySikorski.compl_unique_of_distribLattice`, `Order.PriestleySikorski.compl_unique_of_isDistributiveLattice`: uniqueness of complements in bounded distributive lattices.
- `Order.PriestleySikorski.boolProd_distrib_median_compl_witness`, `Order.PriestleySikorski.pentagonN5_sharpness_witness`, `Order.PriestleySikorski.modularM_fin_three_sharpness_witness`: positive witness on `Bool × Bool` and sharpness witnesses on `PentagonN5` and `ModularM (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Birkhoff's M₃–N₅ characterization of distributive lattices, equivalence with lattice cancellation, and uniqueness of complements in bounded distributive lattices. (6 declarations; Birkhoff 1940)
- *theorem, close match* — Characterization of distributive lattices via self-duality of the ternary median operation and distributivity identities of the Birkhoff–Kiss median. (4 declarations; Birkhoff & Kiss 1947)
- *theorem, close match* — Sholander's median-algebra axioms, interval characterization of betweenness, and unique-median intersection property in distributive lattices. (5 declarations; Sholander 1954)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Birkhoff & Kiss 1947](https://doi.org/10.1090/s0002-9904-1947-08864-9), *A ternary operation in distributive lattices*; [Sholander 1952](https://doi.org/10.1090/s0002-9939-1952-0048405-5), *Trees, Lattices, Order, and Betweenness*; [Sholander 1954](https://doi.org/10.1090/s0002-9939-1954-0064750-3), *Medians, Lattices, and Trees*


### Triple-Silo Unification of Canonical Lattice and Boolean Algebra Extensions

`PaperLib.Order.DistributiveLattice.CanonicalExtTripleInterop.CanonicalExtensionBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/CanonicalExtTripleInterop/CanonicalExtensionBridge.lean) · 39 public theorems · 4 definitions · 893 lines

This module unifies the three canonical extension formulations across `PaperLib.Order`:

1. The concept-lattice filter–ideal construction `Order.CanonicalExtension A` (`PaperLib.Order.Lattice.CanonicalExtension.Basic`),
2. The Jónsson–Tarski Boolean algebra predicate `BooleanAlgebra.IsCanonicalExtension` and Stone power-set realization `StoneSpectrum.canonicalExtensionEmb` (`PaperLib.Order.BooleanAlgebra.CanonicalExtension`), and
3. The Gehrke–Jónsson–Harding poset/lattice predicate `Order.IsCanonicalExtension` and formal-context realization `Order.CanonicalExt A` (`PaperLib.Order.CompleteLattice.CanonicalExtension`).

**Main declarations**

- `Order.CanonicalExtSiloInterop.isDownDirected_iff`, `Order.CanonicalExtSiloInterop.isUpDirected_iff`, `Order.CanonicalExtSiloInterop.closedOpenElem_siloEquivalence_iff`, `Order.CanonicalExtSiloInterop.isClosed_iff_isClosedElem`, `Order.CanonicalExtSiloInterop.isOpen_iff_isOpenElem`, `Order.CanonicalExtSiloInterop.isClosedElem_iff_exists_pfilter_sInf`, `Order.CanonicalExtSiloInterop.isOpenElem_iff_exists_ideal_sSup`: bidirectional equivalence of closed (filter-meet) and open (ideal-join) element predicates across all three silos.
- `Order.CanonicalExtSiloInterop.canonicalExtension_isLatticeCanonicalExt`, `Order.CanonicalExtSiloInterop.canonicalExtensionOrderIsoCanonicalExt`: proof that `Order.CanonicalExtension A` satisfies `Order.IsCanonicalExtension` and is uniquely order-isomorphic to `Order.CanonicalExt A` fixing `A`.
- `Order.CanonicalExtSiloInterop.booleanCanonicalExt_isLatticeCanonicalExt`, `Order.CanonicalExtSiloInterop.latticeCanonicalExt_isBooleanCanonicalExt`, `Order.CanonicalExtSiloInterop.booleanCanonicalExt_iff_latticeCanonicalExt`, `Order.CanonicalExtSiloInterop.stoneSpectrum_isLatticeCanonicalExt`, `Order.CanonicalExtSiloInterop.canonicalExtensionOrderIsoStoneSpectrumSet`, `Order.CanonicalExtSiloInterop.canonicalExtOrderIsoStoneSpectrumSet`: bidirectional equivalence of `BooleanAlgebra.IsCanonicalExtension` and `Order.IsCanonicalExtension` on Boolean algebras, Stone spectrum transport, and ultrafilter-atom closedness.
- `Order.CanonicalExtSiloInterop.isClosedElem_map_orderIso`, `Order.CanonicalExtSiloInterop.isOpenElem_map_orderIso`, `Order.CanonicalExtSiloInterop.isCanonicalExtension_transfer_orderIso`, `Order.CanonicalExtSiloInterop.canonicalExtension_uniqueUpToOrderIso`, `Order.CanonicalExtSiloInterop.canonicalExtension_unique_orderIso_toCompleteLatticeHom`, `Order.CanonicalExtSiloInterop.distributiveCanonicalExtension_completelyDistrib`: density/compactness transport, essential uniqueness of `L^δ` up to unique `A`-fixing `OrderIso`, and complete distributivity transport for distributive lattices.
- `Order.CanonicalExtSiloInterop.finiteLattice_selfIsCanonicalExtension`, `Order.CanonicalExtSiloInterop.finiteBooleanAlgebra_selfIsCanonicalExtension`, `Order.CanonicalExtSiloInterop.finiteLatticeOrderIsoCanonicalExtension`: self-canonical-extension theorems for finite complete lattices and finite Boolean algebras.
- `Order.CanonicalExtSiloInterop.natCofiniteBoolean_tripleSilo_witness`, `Order.CanonicalExtSiloInterop.boolProd_finiteSelfCanonicalExt_witness`: infinite and finite non-degenerate triple-silo witnesses under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Equivalence between Jónsson–Tarski Boolean canonical extensions (realized via Stone's ultrafilter powerset embedding) and abstract density/compactness lattice canonical extensions. (5 declarations; Jónsson & Tarski 1951)
- *theorem, close match* — Filter-meet and ideal-join characterizations of closed and open elements, existence and essential uniqueness of the canonical extension L^δ of a bounded lattice, complete distributivity of canonical extensions of distributive lattices, and triviality on finite lattices. (7 declarations; Gehrke & Harding 2001)
- *theorem, close match* — Canonical extension of bounded distributive lattices and uniqueness of complete-lattice isomorphisms fixing the base lattice. (2 declarations; Gehrke & Jónsson 2004)

**Sources**: [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Jónsson & Tarski 1951](https://doi.org/10.2307/2372123), *Boolean Algebras with Operators. Part I*; [Gehrke & Harding 2001](https://doi.org/10.1006/jabr.2000.8622), *Bounded Lattice Expansions*; [Gehrke & Jónsson 2004](https://doi.org/10.7146/math.scand.a-14428), *Bounded distributive lattice expansions*


### Canonical Extensions: Irreducible Density, `kappaIso`, and Uniqueness

`PaperLib.Order.DistributiveLattice.CanonicalExtension.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/CanonicalExtension/Basic.lean) · 27 public theorems · 6 definitions · 540 lines

This module proves the structural properties of any canonical extension `e : A → C`: irreducible density (`CompleteInfIrred` and `CompleteSupIrred`), the prime-filter correspondence `PaperLib.Order.DistributiveLattice.CanonicalExtension.primeFilterInf`/ `PaperLib.Order.DistributiveLattice.CanonicalExtension.primeFilterSup`, complete primality, the canonical order isomorphism `PaperLib.Order.DistributiveLattice.CanonicalExtension.kappaIso e :` `{j : C // CompleteSupIrred j} ≃o {m : C // CompleteInfIrred m}`, and uniqueness of canonical extensions up to unique `OrderIso` fixing `A`.

**Main declarations**

- In `PaperLib.Order.DistributiveLattice.CanonicalExtension`:
- `IsCanonicalExtension.mem_openElems_of_completeInfIrred`, `IsCanonicalExtension.mem_closedElems_of_completeSupIrred`.
- `IsCanonicalExtension.isInfDense_completeInfIrred`, `IsCanonicalExtension.isSupDense_completeSupIrred`.
- `IsCanonicalExtension.sInf_le_iff_of_completeInfIrred`, `IsCanonicalExtension.le_sSup_iff_of_completeSupIrred`, `IsCanonicalExtension.inf_le_iff_of_completeInfIrred`, `IsCanonicalExtension.le_sup_iff_of_completeSupIrred`.
- `PaperLib.Order.DistributiveLattice.CanonicalExtension.kappa`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.kappaInv`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.kappaIso`, `IsCanonicalExtension.le_kappaIso_iff`, `IsCanonicalExtension.kappaIso_symm_le_iff`.
- `IsCanonicalExtension.uniqueOrderIso`, `IsCanonicalExtension.existsUnique_orderIso_fixing`.

**Literature-linked results**

- *theorem, exact match* — Density and complete primality of completely join- and meet-irreducible elements in a canonical extension of a bounded distributive lattice, and their bijection with prime filters. (10 declarations; Gehrke & Jónsson 2004)
- *theorem, exact match* — The canonical complementation isomorphism κ : J^∞(C) ≃o M^∞(C) and uniqueness of canonical extensions up to unique order isomorphism fixing A. (6 declarations; Gehrke & Harding 2001)

**Sources**: [Gehrke & van Gool 2024](https://doi.org/10.1017/9781009349680), *Topological Duality for Distributive Lattices: Theory and Applications*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gehrke & Jónsson 2004](https://doi.org/10.7146/math.scand.a-14428), *Bounded distributive lattice expansions*; [Gehrke & Harding 2001](https://doi.org/10.1006/jabr.2000.8622), *Bounded Lattice Expansions*


### Canonical Extensions: Definitions, Open/Closed Elements, and Concrete Construction

`PaperLib.Order.DistributiveLattice.CanonicalExtension.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/CanonicalExtension/Defs.lean) · 35 public theorems · 9 definitions · 510 lines

This module defines open and closed elements relative to a bounded lattice homomorphism `e : BoundedLatticeHom A C`, the density and compactness axioms `PaperLib.Order.DistributiveLattice.CanonicalExtension.IsCanonicalExtension`, basic duality and interpolation lemmas, and the concrete realization `PaperLib.Order.DistributiveLattice.CanonicalExtension.CanonicalExt A` as lower sets of prime filters ordered by reverse inclusion.

**Main declarations**

- `PaperLib.Order.DistributiveLattice.BoundedLatticeHom.prodMap`: product of two bounded lattice homomorphisms.
- `PaperLib.Order.DistributiveLattice.CanonicalExtension.OpenElems`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.ClosedElems`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.IsCanonicalExtension.IsDense`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.IsCanonicalExtension.IsCompact`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.IsCanonicalExtension`: axioms and basic open/closed closure properties.
- `PaperLib.Order.DistributiveLattice.CanonicalExtension.IsCanonicalExtension.exists_embed_between`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.IsCanonicalExtension.inf_mem_openElems`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.IsCanonicalExtension.sup_mem_closedElems`: interpolation and finite lattice closure of open/closed elements.
- `PaperLib.Order.DistributiveLattice.CanonicalExtension.CanonicalExt`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.canonicalExtEmbed`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.isCanonicalExtension_canonicalExtEmbed`: concrete existence of canonical extensions for every bounded distributive lattice `A`.

**Literature-linked results**

- *theorem, exact match* — Order duality, interpolation between closed and open elements, and existence of the concrete canonical extension of any bounded distributive lattice via prime filters (generalizing Jónsson–Tarski 1951). (7 declarations; Gehrke & Jónsson 2004)
- *theorem, broader than source* — Original canonical extension existence theorem for Boolean algebras (Jónsson–Tarski 1951), here generalized to bounded distributive lattices. (1 declaration; Jónsson & Tarski 1951)

**Sources**: [Gehrke & van Gool 2024](https://doi.org/10.1017/9781009349680), *Topological Duality for Distributive Lattices: Theory and Applications*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gehrke & Harding 2001](https://doi.org/10.1006/jabr.2000.8622), *Bounded Lattice Expansions*; [Gehrke & Jónsson 2004](https://doi.org/10.7146/math.scand.a-14428), *Bounded distributive lattice expansions*; [Jónsson & Tarski 1951](https://doi.org/10.2307/2372123), *Boolean Algebras with Operators. Part I*


### Canonical Extensions: Dual Priestley Space on Completely Meet-Irreducible Elements

`PaperLib.Order.DistributiveLattice.CanonicalExtension.DualSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/CanonicalExtension/DualSpace.lean) · 31 public theorems · 9 definitions · 381 lines

This module develops the dual Priestley space `PaperLib.Order.DistributiveLattice.CanonicalExtension.CanonExtDual e` on completely meet-irreducible elements of a canonical extension `e : A → C`, subbasic clopen sets `PaperLib.Order.DistributiveLattice.CanonicalExtension.hatSet e a`, compactness, Hausdorffness, Priestley separation, `OrderClosedTopology`, open lower/upper set bases, the Priestley isomorphism `PaperLib.Order.DistributiveLattice.CanonicalExtension.kappaDual`, and dual morphisms `PaperLib.Order.DistributiveLattice.CanonicalExtension.canonExtHomDual` of bounded lattice homomorphisms.

**Main declarations**

- In `PaperLib.Order.DistributiveLattice.CanonicalExtension`:
- `CanonExtDual`, `CanonExtDual.val`, `CanonExtDual.completeInfIrred`, `CanonExtDual.mk`.
- `hatSet`, `isClopen_hatSet`, `isClopen_compl_hatSet`.
- `CanonExtDual.instTopologicalSpace`, `CanonExtDual.instCompactSpace`, `CanonExtDual.instT2Space`, `CanonExtDual.instPriestleySpace`, `CanonExtDual.instOrderClosedTopology`.
- `CanonExtDual.exists_hatSet_subset_of_isOpen_isLowerSet`, `CanonExtDual.exists_compl_hatSet_subset_of_isOpen_isUpperSet`.
- `kappaDual`, `canonExtHomDual`, `monotone_canonExtHomDual`, `continuous_canonExtHomDual`.

**Literature-linked results**

- *theorem, exact match* — Construction of the compact Priestley dual space on completely meet-irreducible elements of a canonical extension with subbasic clopen sets â and âᶜ. (7 declarations; Priestley 1970)
- *theorem, exact match* — Open down-set/up-set bases on the dual Priestley space, κ-identification with J^∞(C), and continuous order-preserving dual morphisms induced by bounded lattice homomorphisms. (6 declarations; Gehrke & Jónsson 2004)

**Sources**: [Gehrke & van Gool 2024](https://doi.org/10.1017/9781009349680), *Topological Duality for Distributive Lattices: Theory and Applications*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Priestley 1970](https://doi.org/10.1112/blms/2.2.186), *Representation of Distributive Lattices by means of ordered Stone Spaces*; [Gehrke & Jónsson 2004](https://doi.org/10.7146/math.scand.a-14428), *Bounded distributive lattice expansions*


### Canonical Extensions: Sigma and Pi Extensions, Smoothness, Adjoints, and Products

`PaperLib.Order.DistributiveLattice.CanonicalExtension.Extensions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/CanonicalExtension/Extensions.lean) · 35 public theorems · 7 definitions · 593 lines

This module constructs the lower (`PaperLib.Order.DistributiveLattice.CanonicalExtension.sigmaExt`) and upper (`PaperLib.Order.DistributiveLattice.CanonicalExtension.piExt`) extensions of maps between bounded distributive lattices, proves comparison and open/closed agreement, join and meet preservation, smoothness of bounded lattice homomorphisms (`PaperLib.Order.DistributiveLattice.CanonicalExtension.canonExtHom`), existence of adjoints preserving complete irreducibility, and the canonical extension of binary products (`PaperLib.Order.DistributiveLattice.CanonicalExtension.IsCanonicalExtension.prod`).

**Main declarations**

- `PaperLib.Order.DistributiveLattice.CanonicalExtension.sigmaExtClosed`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.sigmaExt`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.piExtOpen`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.piExt`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.sigmaExt_le_piExt`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.sigmaExt_eq_piExt_of_mem_open_or_closed`.
- `PaperLib.Order.DistributiveLattice.CanonicalExtension.sigmaExt_sSup_of_nonempty`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.sigmaExt_sSup`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.piExt_sInf_of_nonempty`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.piExt_sInf`.
- `PaperLib.Order.DistributiveLattice.CanonicalExtension.sigmaExt_eq_piExt_of_supBotHom`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.sigmaExt_eq_piExt_of_infTopHom`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.sigmaExt_eq_piExt_of_boundedLatticeHom`.
- `PaperLib.Order.DistributiveLattice.CanonicalExtension.canonExtHom`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.canonExtHomLeftAdj`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.canonExtHomRightAdj`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.gc_canonExtHomLeftAdj_canonExtHom`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.gc_canonExtHom_canonExtHomRightAdj`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.completeSupIrred_canonExtHomLeftAdj`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.completeInfIrred_canonExtHomRightAdj`.
- `PaperLib.Order.DistributiveLattice.CanonicalExtension.openElems_prodMap`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.closedElems_prodMap`, `PaperLib.Order.DistributiveLattice.CanonicalExtension.IsCanonicalExtension.prod`.

**Literature-linked results**

- *theorem, exact match* — Comparison f^σ ≤ f^π, agreement on open/closed elements, smoothness of bounded lattice homomorphisms, preservation of complete irreducibility by adjoints, and commutation of canonical extensions with finite products. (14 declarations; Gehrke & Jónsson 2004)

**Sources**: [Gehrke & van Gool 2024](https://doi.org/10.1017/9781009349680), *Topological Duality for Distributive Lattices: Theory and Applications*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gehrke & Jónsson 2004](https://doi.org/10.7146/math.scand.a-14428), *Bounded distributive lattice expansions*


### Canonical Extensions: Three-Sorted Double Operators and Dual Partial Operations

`PaperLib.Order.DistributiveLattice.CanonicalExtension.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/CanonicalExtension/Operators.lean) · 63 public theorems · 11 definitions · 1,439 lines

This module develops extended Priestley duality for three-sorted double operators `h : A → B → C` between bounded distributive lattices via canonical extensions `eA : A → CA`, `eB : B → CB`, `eC : C → CC` and their dual Priestley spaces `PaperLib.Order.DistributiveLattice.CanonicalExtension.CanonExtDual`:

1. **Coordinate-wise preservation of `h^π` and `h^σ`**: `doubleOpPi` preserves arbitrary meets in each coordinate and `doubleOpSigma` preserves nonempty joins in each coordinate and top elements.
2. **Three-sorted double operators (`IsThreeSortedDoubleOp`)**: unary slice `@(a) = h a ⊥`, its dual Priestley map `sliceDual : PaperLib.Order.DistributiveLattice.CanonicalExtension.CanonExtDual eC →` `PaperLib.Order.DistributiveLattice.CanonicalExtension.CanonExtDual eA`, agreement `@^δ u = f u ⊥ = g u ⊥` on open and closed elements, partial adjoints `firstLeftAdj` ($f_1^\flat$) and `secondRightAdj` ($g_1^\#$).
3. **Dual partial operations**: `firstPartialOp` ($-$ on `firstPartialDom`, a closed up-set of `Z × Xᵒᵈ`), lower semicontinuity and recovery of `doubleOpPi`, `secondPartialOp` ($\sim$ on `secondPartialDom`, an open up-set of `Z × Xᵒᵈ`), upper semicontinuity, and second-order definability of `secondPartialOp` as a join of `firstPartialOp` values.

**Main declarations**

- `PaperLib.Order.DistributiveLattice.CanonicalExtOp.doubleOpPi`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.doubleOpSigma`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.doubleOpPi_sInf_right`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.doubleOpPi_sInf_left`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.doubleOpSigma_sSup_right_of_nonempty`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.doubleOpSigma_sSup_left_of_nonempty`.
- `PaperLib.Order.DistributiveLattice.CanonicalExtOp.IsThreeSortedDoubleOp`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.sliceAtZero`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.sliceDual`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.canonExtHom_sliceAtZero_eq_doubleOpPi`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.canonExtHom_sliceAtZero_eq_doubleOpSigma`.
- `PaperLib.Order.DistributiveLattice.CanonicalExtOp.firstLeftAdj`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.firstLeftAdj_sInf_left`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.firstLeftAdj_ne_bot_iff`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.firstPartialDom`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.firstPartialOp`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.isClosed_firstPartialDom`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.isUpperSet_firstPartialDom`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.isOrderLowerSemicontinuous_firstPartialOp`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.doubleOpPi_eq_sInf_firstPartialOp`.
- `PaperLib.Order.DistributiveLattice.CanonicalExtOp.secondRightAdj`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.doubleOpSigma_kappaInv_bot_le_iff`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.secondPartialDom`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.secondPartialOp`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.isOpen_secondPartialDom`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.isUpperSet_secondPartialDom`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.isOrderUpperSemicontinuous_secondPartialOp`, `PaperLib.Order.DistributiveLattice.CanonicalExtOp.secondPartialOp_eq_sSup_firstPartialOp`.
- `PaperLib.Order.DistributiveLattice.CanonicalExtOp.sup_isThreeSortedDoubleOp_fin3`: concrete nontrivial witness on `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Dual partial operations on Priestley spaces with closed/open up-set domains, order lower/upper semicontinuity, exact recovery of h^π, and second-order definability of the second partial operation from the first. (15 declarations; Gehrke & Priestley 2007)

**Sources**: [Gehrke & van Gool 2024](https://doi.org/10.1017/9781009349680), *Topological Duality for Distributive Lattices: Theory and Applications*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gehrke & Priestley 2006](https://doi.org/10.1016/j.jpaa.2006.06.001), *Canonical extensions of double quasioperator algebras: An algebraic perspective on duality for certain algebras with binary operations*; [Gehrke & Priestley 2007](https://doi.org/10.1007/s11225-007-9045-x), *Duality for Double Quasioperator Algebras via their Canonical Extensions*


### Basic, Convergent, and Inductive Formal Cover Frame Bridge

`PaperLib.Order.DistributiveLattice.FormalTopCoverFrameInterop.CoverFrameBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/FormalTopCoverFrameInterop/CoverFrameBridge.lean) · 91 public theorems · 22 definitions · 1,177 lines

Connects the formal-topology cover hierarchy (`BasicCover`, `ConvergentCover`, `IndCov`) with closure operators, saturated-subset lattices, frame nuclei on powerset and lower-set frames, universal minimality of inductively generated covers, and distributive-localization stability of `coverDown`. All results are proved under standard Lean axioms.

**Main declarations**

- **Part 1 (Cover saturation, `SaturatedSet`, and `IsJoinSuplatticeOp` unification)**: `coverSaturation`, `coverSaturationClosure`, `SaturatedSet`, `SaturatedSet.instCompleteLattice`, `coverSaturatedRep`, `saturatedSetOrderIsoCoverQuotient`, `coverSaturationClosedsOrderIsoSaturatedSet`, `joinSuplatticeCoverQuotientOrderIso`, `joinSuplatticeCoverOrderIsoUnivBase`.
- **Part 2 (Frame nuclei from saturated subsets and lower-set sites)**: `IsMeetLocalizedCover`, `isMeetLocalizedCover_iff_coverSaturation_inter`, `basicCoverSaturatedSetsFrameNucleus`, `basicCoverSaturatedSetsNucleusRangeOrderIso`, `basicCoverSaturatedSetsFrameNucleus_discrete_eq_bot`, `CoverSite`, `coverSiteSaturation`, `isConvergentCover_iff_lowerSet_inf`, `convergentCoverLowerSetFrameNucleus`, `convergentCoverLowerSetNucleusRangeOrderIso`.
- **Part 3 (Universal minimality of `IndCov` and discrete collapse)**: `SatisfiesAxiomSet`, `indCov_satisfiesAxiomSet`, `indCov_le_of_satisfiesAxiomSet`, `indCov_leastBasicCover_iff`, `indCov_fixedPoint_leastBasicCover_iff`, `indCov_tfae`, `indCov_iff_forall_basicCover`, `indOpenOrderIsoCoverQuotient`, `discreteAxiomSet_indCov_memIff_simp`, `discreteAxiomSet_indCovOp_eq`, `discreteAxiomSet_coverDown_eq`, `discreteAxiomSet_coverSaturation_eq`, `discreteAxiomSet_toBasicCover_eq`, `discreteAxiomSetIndOpenOrderIsoSet`.
- **Part 4 (`coverDown` meet stability and positive/negative witnesses)**: `convergentCover_coverDown_meetStability_simp`, `convergentCover_cov_coverDown_iff`, `convergentCover_coverDown_saturation_left`, `convergentCover_coverDown_saturation_right`, `convergentCover_coverDown_assoc_subsetEquiv`, `convergentCover_coverDown_idem_subsetEquiv`, `convergentCover_coverDown_univ_right_subsetEquiv`, `convergentCover_coverDown_sUnion_right_mk`, `isConvergentCover_iff_coverDown_meetStability`, `finTwo_discrete_frameNucleus_witness`, `iciInt_lowerSetNucleus_not_setNucleus_witness`, `finThree_nonConvergent_not_meetStability_witness`.

**Literature-linked results**

- *theorem, close match* — Equivalence between basic/convergent formal covers and frame nuclei on powerset/down-set frames, and characterization of convergent covers via coverDown meet stability. (4 declarations; Sambin 2003)
- *theorem, close match* — Inductive generation theorem: IndCov is the least basic cover satisfying a given axiom set. (5 declarations; Coquand, Sambin, Smith & Valentini 2003)

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Sambin 1987](https://doi.org/10.1007/978-1-4613-0897-3_12), *Intuitionistic Formal Spaces — A First Communication*; [Sambin 2003](https://doi.org/10.1016/s0304-3975(02)00704-1), *Some points in formal topology*; [Coquand, Sambin, Smith & Valentini 2003](https://doi.org/10.1016/s0168-0072(03)00052-6), *Inductively generated formal topologies*


### Priestley Duality for Bounded Distributive Lattices

`PaperLib.Order.DistributiveLattice.PriestleyDuality.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/PriestleyDuality/Basic.lean) · 85 public theorems · 17 definitions · 1,010 lines

This module develops general Priestley duality between bounded distributive lattices and compact partially ordered Priestley spaces under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Order.PriestleySpectrum`, `PaperLib.Order.PriestleySpectrum.basicSet`, `PaperLib.Order.PriestleySpectrum.indicator`, `PaperLib.Order.PriestleySpectrum.instTopologicalSpace`, `PaperLib.Order.PriestleySpectrum.basicClopenUpper`: prime filter spectrum of a bounded distributive lattice `D`, ordered by inclusion and topologized via indicator maps into `D → Bool`, together with basic clopen upper sets.
- `PaperLib.Order.PriestleySpectrum.clopenUpperSetOrderIso`: algebraic Priestley representation `D ≃o ClopenUpperSet (PaperLib.Order.PriestleySpectrum D)` sending `a` to `basicClopenUpper a`.
- `PaperLib.ContinuousOrderHom.comapClopenUpperSet`, `PaperLib.Order.PriestleySpectrum.comap`: contravariant pullback functors on clopen upper sets and prime filter spectra.
- `PaperLib.PriestleySpace.evalSpectrum`, `PaperLib.PriestleySpace.evalOrderIso`, `PaperLib.PriestleySpace.evalHomeomorph`: spatial evaluation map and spatial Priestley duality isomorphisms for compact Priestley spaces.
- `PaperLib.PriestleySpace.orderIsoOfContinuousBijective`, `PaperLib.PriestleySpace.homeomorphOfContinuousBijective`, `PaperLib.PriestleySpace.clopenUpperSetOrderIsoOfContinuousBijective`, `PaperLib.Order.PriestleySpectrum.clopenUpperSetOrderIsoOfContinuousBijective`: continuous order-embedding bijection lifting to homeomorphisms and clopen-upper-set order isomorphisms.
- `PaperLib.ClopenUpperSet.orderIsoClopensOfDiscreteOrder`, `PaperLib.Order.PriestleySpectrum.clopensOrderIso`: Boolean specialization identifying clopen upper sets on discrete-ordered spaces with clopen sets (`B ≃o TopologicalSpace.Clopens`).

**Main results**

- `PaperLib.Order.PriestleySpectrum.nonempty_iff_nontrivial`, `PaperLib.Order.PriestleySpectrum.basicSet_injective`, `PaperLib.Order.PriestleySpectrum.isClopen_basicSet`, `PaperLib.Order.PriestleySpectrum.priestleyTopology_eq_generateFrom`, `PaperLib.Order.PriestleySpectrum.isClosedEmbedding_indicator`, `PaperLib.Order.PriestleySpectrum.instCompactSpace`, `PaperLib.Order.PriestleySpectrum.instT2Space`, `PaperLib.Order.PriestleySpectrum.instPriestleySpace`: spectral separation, subbasis coincidence, closed embedding into `D → Bool`, and compact Hausdorff Priestley structure.
- `PaperLib.Order.PriestleySpectrum.basicClopenUpper_surjective`, `PaperLib.PriestleySpace.evalSpectrum_le_iff`, `PaperLib.PriestleySpace.evalSpectrum_surjective`, `PaperLib.PriestleySpace.evalSpectrum_bijective`: surjectivity of basic clopen upper sets and spatial representation via point evaluation.
- `PaperLib.Order.PriestleySpectrum.le_iff_eq`, `PaperLib.Order.PriestleySpectrum.exists_lt_fin3`: discrete dual order on Boolean algebras and strict comparability witness in `PaperLib.Order.PriestleySpectrum (Fin 3)`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Cignoli, Lafalce & Petrovich 1991](https://doi.org/10.1007/bf00383451), *Remarks on Priestley duality for distributive lattices*; [Priestley 1970](https://doi.org/10.1112/blms/2.2.186), *Representation of Distributive Lattices by means of ordered Stone Spaces*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*


### Categorical Priestley Duality Between `BddDistLatᵒᵖ` and `PaperLib.Order.PriestleySpaceCat`

`PaperLib.Order.DistributiveLattice.PriestleyDuality.Category` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/PriestleyDuality/Category.lean) · 46 public theorems · 17 definitions · 953 lines

This module lifts point-set and algebraic Priestley duality from `PaperLib.Order.DistributiveLattice.PriestleyDuality.Basic` to the concrete category `PaperLib.Order.PriestleySpaceCat.{u}` of compact partially ordered Priestley spaces and continuous monotone maps (`ContinuousOrderHom`), proves arrow and epi–mono / order-embedding morphism dualities, establishes the categorical equivalence `PaperLib.BddDistLat.priestleyDualityEquivalence :` `BddDistLat.{u}ᵒᵖ ≌ PaperLib.Order.PriestleySpaceCat.{u}`, and gives concrete nontrivial witnesses on `Fin 3`, `Bool`, and non-isomorphic continuous monotone bijections. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Order.PriestleySpaceCat`, `PaperLib.Order.PriestleySpaceCat.of`, `PaperLib.Order.PriestleySpaceCat.Hom`, `PaperLib.Order.PriestleySpaceCat.ofHom`, `PaperLib.Order.PriestleySpaceCat.isoOfHomeomorph`, `PaperLib.Order.PriestleySpaceCat.isoOfContinuousBijective`: concrete category of compact Priestley spaces and continuous monotone maps.
- `PaperLib.PriestleySpace.evalContinuousOrderHom`, `PaperLib.PriestleySpace.evalSymmContinuousOrderHom`, `PaperLib.ContinuousOrderHom.comapEquiv`: continuous monotone point-evaluation morphisms and contravariant arrow duality bijection.
- `PaperLib.BddDistLat.priestleySpecFunctor`, `PaperLib.Order.PriestleySpaceCat.clopenUpperSetFunctor`, `PaperLib.BddDistLat.priestleyDualityUnitIso`, `PaperLib.BddDistLat.priestleyDualityCounitIso`, `PaperLib.BddDistLat.priestleyDualityEquivalence`: contravariant Priestley duality functors, natural isomorphisms, and categorical equivalence `BddDistLat.{u}ᵒᵖ ≌ PaperLib.Order.PriestleySpaceCat.{u}`.

**Main results**

- `PaperLib.Order.PriestleySpaceCat.isIso_iff_bijective_and_map_le_iff`: characterization of categorical isomorphisms in `PaperLib.Order.PriestleySpaceCat` as bijective order-embeddings.
- `PaperLib.PriestleySpace.comap_comapClopenUpperSet_evalSpectrum`, `PaperLib.Order.PriestleySpectrum.surjective_comap_iff_injective`, `PaperLib.ContinuousOrderHom.injective_comapClopenUpperSet_iff_surjective`, `PaperLib.ContinuousOrderHom.surjective_comapClopenUpperSet_iff_map_le_iff`, `PaperLib.Order.PriestleySpectrum.map_le_iff_comap_iff_surjective`: arrow and epi–mono / order-embedding morphism dualities.
- `PaperLib.BddDistLat.instIsEquivalencePriestleySpecFunctor`, `PaperLib.Order.PriestleySpaceCat.instIsEquivalenceClopenUpperSetFunctor`: equivalence instances for the contravariant Priestley duality functors.
- `PaperLib.BddDistLat.priestleyDualityUnitIso_fin3_nontrivial`, `PaperLib.BddDistLat.priestleyDualityCounitIso_bool_nontrivial`, `PaperLib.BddDistLat.priestleyDuality_fin3_direct`, `PaperLib.Order.PriestleySpaceCat.exists_bijective_hom_not_isIso`: concrete nontrivial witnesses on `Fin 3` and `Bool`, and a continuous monotone bijection failing `IsIso`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Riehl 2017, *Category theory in context*; [Cornish 1975](https://openalex.org/W2738091747), *On H. Priestley's dual of the category of bounded distributive lattices*; [Priestley 1972](https://doi.org/10.1112/plms/s3-24.3.507), *Ordered Topological Spaces and the Representation of Distributive Lattices*


### Ordered-Space Semicontinuity, Nachbin Order-Equalizer Closure, and Open Down-Set Topologies

`PaperLib.Order.DistributiveLattice.PriestleyDuality.Semicontinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/PriestleyDuality/Semicontinuity.lean) · 44 public theorems · 7 definitions · 573 lines

This module develops order-topological semicontinuity, Nachbin's order-equalizer closure theorem, and the open down-set topology `PaperLib.Order.OpenDownSet X` ($X^{\downarrow}$) whose open sets are `{U : Set X | IsOpen U ∧ IsLowerSet U}`.

**Main definitions**

- `PaperLib.Order.IsOrderLowerSemicontinuous`, `PaperLib.Order.IsOrderUpperSemicontinuous`: preimages of open lower (resp. upper) sets are open.
- `PaperLib.Order.OpenDownSet`, `PaperLib.Order.OpenDownSet.toOpenDownSet`, `PaperLib.Order.OpenDownSet.ofOpenDownSet`, `PaperLib.Order.OpenDownSet.instTopologicalSpace`: type synonym equipping an ordered topological space with its open down-set topology $X^{\downarrow}$.
- `PaperLib.Order.OpenDownSet.map`, `PaperLib.Order.OpenDownSet.mapContinuousOrderHom`: induced continuous maps between open down-set spaces.

**Main results**

- `PaperLib.Continuous.isOrderLowerSemicontinuous`, `PaperLib.Continuous.isOrderUpperSemicontinuous`, `PaperLib.Order.IsOrderLowerSemicontinuous.const`, `PaperLib.Order.IsOrderUpperSemicontinuous.const`, `PaperLib.Order.IsOrderLowerSemicontinuous.comp_continuous`, `PaperLib.Order.IsOrderUpperSemicontinuous.comp_continuous`, `PaperLib.Order.IsOrderLowerSemicontinuous.comp`, `PaperLib.Order.IsOrderUpperSemicontinuous.comp`, `PaperLib.Order.isOrderLowerSemicontinuous_orderDual_iff`, `PaperLib.Order.isOrderUpperSemicontinuous_orderDual_iff`: continuity implications, composition laws, and `OrderDual` equivalences.
- `PaperLib.Order.isClosed_setOf_le_of_upper_lower_semicontinuous`, `PaperLib.Order.isClosed_sep_le_of_upper_lower_semicontinuous`, `PaperLib.Order.isClosed_sep_le_of_upper_lower_semicontinuous_on`, `PaperLib.Order.isClosed_setOf_eq_of_orderSemicontinuous`: Nachbin's order-equalizer closure theorem asserting that `{x : X | g x ≤ f x}` is closed whenever `f` is order-lower semicontinuous and `g` is order-upper semicontinuous into a compact order-closed space.
- `PaperLib.Order.OpenDownSet.isOpen_openDownSet_iff`, `PaperLib.Order.OpenDownSet.continuous_openDownSet_iff`, `PaperLib.Order.OpenDownSet.specializes_iff_le`, `PaperLib.Order.OpenDownSet.instT0Space`: open-set characterization, universal continuity equivalence with order-lower semicontinuity, topological specialization recovering the order on Priestley spaces, and $T_0$ separation.
- `PaperLib.Order.OpenDownSet.not_discreteTopology_fin2`, `PaperLib.Order.OpenDownSet.ofOpenDownSet_isOrderLowerSemicontinuous_not_upper_fin2`, `PaperLib.Order.OpenDownSet.isClosed_setOf_le_witness_fin2`, `PaperLib.Order.OpenDownSet.not_isClosed_setOf_le_without_upper_fin2`: nontrivial separation and hypothesis-sharpness witnesses on `Fin 2`.

**Sources**: [Nachbin 1965](https://openalex.org/W2062990109), *Topology and order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*


### Prime-Filter Separation and Priestley Space Duality

`PaperLib.Order.DistributiveLattice.PrimeFilterPriestley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/PrimeFilterPriestley.lean) · 65 public theorems · 18 definitions · 769 lines

This module develops Birkhoff's prime-filter and prime-ideal separation theorems for bounded distributive lattices, the compact totally order-disconnected Priestley space structure on the spectrum of prime filters, the full Priestley representation isomorphism with contravariant functoriality and morphism bijection, the recovery of Stone duality for Boolean algebras when the Priestley order is discrete, and concrete separation and sharpness witnesses on `Bool` and `Fin 3`.

**Main definitions**

- `PaperLib.Order.DistributiveLattice.LatticePrimeFilter`: prime-filter spectrum of a bounded distributive lattice, reusing `Order.PriestleySpectrum`.
- `PaperLib.Order.DistributiveLattice.latticePrimeFilterEquivPrimeIdeal`, `PaperLib.Order.DistributiveLattice.latticePrimeFilterEquivBoolHom`: bijections between prime filters, prime ideals, and `Bool`-valued bounded lattice homomorphisms.
- `PaperLib.Order.DistributiveLattice.PriestleySpace`, `PaperLib.Order.DistributiveLattice.priestleyBasicClopenUpper`: compact totally order-disconnected Priestley spaces and basic clopen upper sets on the prime-filter spectrum.
- `PaperLib.Order.DistributiveLattice.priestleyClopenUpsetLatticeIso`, `PaperLib.Order.DistributiveLattice.priestleyClopenUpsetBoundedLatticeHom`, `PaperLib.Order.DistributiveLattice.priestleyEvalOrderIso`, `PaperLib.Order.DistributiveLattice.priestleyEvalHomeomorph`, `PaperLib.Order.DistributiveLattice.priestleyComapClopenUpperSet`, `PaperLib.Order.DistributiveLattice.priestleySpectrumComap`, `PaperLib.Order.DistributiveLattice.priestleyHomEquiv`: algebraic and spatial Priestley representation isomorphisms, contravariant pullbacks, and full morphism bijection.
- `PaperLib.Order.DistributiveLattice.clopenUpperSetOrderIsoClopensOfDiscrete`, `PaperLib.Order.DistributiveLattice.stoneDualityClopensIso`: Stone duality for Boolean algebras via discrete-ordered Priestley spaces.

**Main results**

- `PaperLib.Order.DistributiveLattice.birkhoff_primeFilter_separation`, `PaperLib.Order.DistributiveLattice.birkhoff_primeIdeal_separation`, `PaperLib.Order.DistributiveLattice.exists_latticePrimeFilter_mem_notMem_of_not_le`, `PaperLib.Order.DistributiveLattice.le_iff_forall_latticePrimeFilter`, `PaperLib.Order.DistributiveLattice.eq_iff_forall_latticePrimeFilter`: Birkhoff's prime-filter and prime-ideal separation theorems and principal separation corollaries.
- `PaperLib.Order.DistributiveLattice.PriestleySpace.t2Space`, `PaperLib.Order.DistributiveLattice.PriestleySpace.totallyDisconnectedSpace`, `PaperLib.Order.DistributiveLattice.PriestleySpace.isClosed_Ici`, `PaperLib.Order.DistributiveLattice.PriestleySpace.isClosed_Iic`, `PaperLib.Order.DistributiveLattice.priestleySpace_latticePrimeFilter`: Hausdorff separation, total disconnectedness, closed order cones, and the Priestley structure on `LatticePrimeFilter L`.
- `PaperLib.Order.DistributiveLattice.priestleyClopenUpset_naturality`: naturality of Priestley representation with respect to bounded lattice homomorphisms.
- `PaperLib.Order.DistributiveLattice.latticePrimeFilter_discrete_of_booleanAlgebra`, `PaperLib.Order.DistributiveLattice.complementedLattice_of_discrete_latticePrimeFilter`, `PaperLib.Order.DistributiveLattice.complementedLattice_iff_discrete_latticePrimeFilter`: Boolean specialization and characterization of complemented bounded distributive lattices.
- `PaperLib.Order.DistributiveLattice.priestleySpace_bool`, `PaperLib.Order.DistributiveLattice.discrete_latticePrimeFilter_bool`, `PaperLib.Order.DistributiveLattice.exists_lt_latticePrimeFilter_fin3`, `PaperLib.Order.DistributiveLattice.not_complementedLattice_fin3`, `PaperLib.Order.DistributiveLattice.not_priestleySpace_indiscrete_bool`: concrete separation and sharpness witnesses on `Bool` and `Fin 3`.

**Sources**: [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Prime-Ideal Priestley Duality, Categorical Equivalence, and Birkhoff Specialization

`PaperLib.Order.DistributiveLattice.PrimeIdealPriestley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/PrimeIdealPriestley.lean) · 114 public theorems · 23 definitions · 1,462 lines

This module develops prime-ideal Priestley duality for bounded distributive lattices (prime ideals ordered by reverse inclusion), establishes full contravariant morphism and categorical equivalence with compact Priestley spaces, proves the finite specialization recovering Birkhoff's representation theorem `L ≃o LowerSet {a : L // SupIrred a}`, and verifies concrete separation and embedding properties on `Bool`, `Fin 3`, and `Fin 2 × Fin 2`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Order.DistributiveLattice.PrimeIdealSpectrum`: prime-ideal Priestley spectrum of a bounded distributive lattice, ordered by reverse inclusion and equipped with the Priestley topology.
- `PaperLib.Order.DistributiveLattice.primeIdealToFilterEquiv`, `PaperLib.Order.DistributiveLattice.primeIdealEquivFilterOrderIso`, `PaperLib.Order.DistributiveLattice.primeIdealEquivFilterHomeomorph`: canonical order isomorphism and homeomorphism with the prime-filter spectrum `Order.PriestleySpectrum`.
- `PaperLib.Order.DistributiveLattice.PrimeIdealSpectrum.basicUpSet`, `PaperLib.Order.DistributiveLattice.PrimeIdealSpectrum.basicClopenUp`: basic clopen upper sets defined by non-membership.
- `PaperLib.Order.DistributiveLattice.priestleyDualityClopenUpSetLatticeIso`, `PaperLib.Order.DistributiveLattice.priestleyDualityClopenUpBoundedLatticeHom`: algebraic Priestley representation `L ≃o ClopenUpperSet (PrimeIdealSpectrum L)`.
- `PaperLib.Order.DistributiveLattice.primeIdealEval`, `PaperLib.Order.DistributiveLattice.primeIdealEvalOrderIso`, `PaperLib.Order.DistributiveLattice.primeIdealEvalHomeomorph`: spatial Priestley representation `X ≃o PrimeIdealSpectrum (ClopenUpperSet X)` and homeomorphism.
- `PaperLib.Order.DistributiveLattice.primeIdealComap`, `PaperLib.Order.DistributiveLattice.primeIdealComapEquiv`: contravariant spectral pullback and full bijection on homomorphisms.
- `PaperLib.Order.DistributiveLattice.primeIdealSpecFunctor`, `PaperLib.Order.DistributiveLattice.primeIdealUnitIso`, `PaperLib.Order.DistributiveLattice.primeIdealCounitIso`, `PaperLib.Order.DistributiveLattice.primeIdealPriestleyEquivalence`: categorical Priestley equivalence `BddDistLat.{u}ᵒᵖ ≌ Order.PriestleySpaceCat.{u}`.
- `PaperLib.Order.DistributiveLattice.finitePrimeIdealOrderIsoDualSupIrred`, `PaperLib.Order.DistributiveLattice.birkhoffFiniteClopenUpOrderIso`: finite specialization identifying `PrimeIdealSpectrum L` with `({a : L // SupIrred a})ᵒᵈ` and clopen upper sets with lower sets of join-irreducible elements.

**Main results**

- `PaperLib.Order.DistributiveLattice.PrimeIdealSpectrum.exists_notMem_mem_of_not_le`, `PaperLib.Order.DistributiveLattice.PrimeIdealSpectrum.nonempty_iff_nontrivial`, `PaperLib.Order.DistributiveLattice.PrimeIdealSpectrum.priestleyTopology_eq_generateFrom`: prime-ideal separation, nonemptiness iff nontrivial, and subbasis characterization of the Priestley topology.
- `PaperLib.Order.DistributiveLattice.surjective_primeIdealComap_iff_injective`, `PaperLib.Order.DistributiveLattice.isEmbedding_primeIdealComap_iff_surjective`, `PaperLib.Order.DistributiveLattice.surjective_comapClopenUpperSet_iff_isEmbedding_and_map_le_iff` and `PaperLib.Order.DistributiveLattice.priestleyMorphism_boundedHom_contravariant`: contravariant epi–mono and Priestley embedding morphism dualities.
- `PaperLib.Order.DistributiveLattice.discreteTopology_of_finite_priestleySpace`, `PaperLib.Order.DistributiveLattice.birkhoffFiniteClopenUpOrderIso_comp`, `PaperLib.Order.DistributiveLattice.birkhoffFiniteClopenUpOrderIso_apply_latticeIso`: discreteness of finite Priestley spaces and exact recovery of Birkhoff's finite distributive lattice representation `OrderIso.lowerSetSupIrredOfFinite`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Nachbin 1965](https://openalex.org/W2062990109), *Topology and order*; [Priestley 1970](https://doi.org/10.1112/blms/2.2.186), *Representation of Distributive Lattices by means of ordered Stone Spaces*; [Priestley 1972](https://doi.org/10.1112/plms/s3-24.3.507), *Ordered Topological Spaces and the Representation of Distributive Lattices*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*


### Unital and Upward Power-Set Quantales over Commutative Words

`PaperLib.Order.DistributiveLattice.QuantaleWordLatticeSilo.QuantaleUnitIdempotentWordLatticeUnification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/DistributiveLattice/QuantaleWordLatticeSilo/QuantaleUnitIdempotentWordLatticeUnification.lean) · 130 public theorems · 19 definitions · 1,286 lines

This module unifies quantale unit uniqueness and surjective preservation, finite and arbitrary join distributivity, full power-set quantales over `AddIdempSemiring.CommWord α` and `WithOne (AddIdempSemiring.CommWord α)`, upward-closed subword quantales (`UpwardCommWordQuantale`, `UnitalUpwardCommWordQuantale`), nucleus homomorphisms, idempotence classification (`U * U = U ↔ U = ⊥ ∨ U = ⊤`), and the two-element Joyal–Tierney subquantale `{⊥, ⊤}`, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Order.DistributiveLattice.UpwardCommWordQuantale`: upward-closed subsets of nonempty commutative words under `CommWord.IsSubword`, forming a non-unital completely distributive commutative quantale (and frame).
- `PaperLib.Order.DistributiveLattice.upwardClosureNucleus`, `PaperLib.Order.DistributiveLattice.upwardClosure`: the upward-closure quantale nucleus and surjective quantale homomorphism onto `UpwardCommWordQuantale α`.
- `PaperLib.Order.DistributiveLattice.WithOneSubword`: multiset-inclusion subword order on `WithOne (CommWord α)`.
- `PaperLib.Order.DistributiveLattice.UnitalUpwardCommWordQuantale`: unital upward-closed subsets of `WithOne (CommWord α)` with unit `1 = ⊤`, forming a unital completely distributive commutative quantale (and frame).
- `PaperLib.Order.DistributiveLattice.unitalUpwardClosureNucleus`, `PaperLib.Order.DistributiveLattice.unitalUpwardClosure`: the unital upward-closure nucleus and surjective quantale homomorphism onto `UnitalUpwardCommWordQuantale α`.
- `PaperLib.Order.DistributiveLattice.unitalUpwardIdempotentSubquantale`, `PaperLib.Order.DistributiveLattice.unitalUpwardIdempotentSubquantaleFrame`: the two-element idempotent subquantale `{⊥, ⊤}` equipped with its Joyal–Tierney frame structure.

**Main results**

- `PaperLib.Order.DistributiveLattice.quantale_leftRightUnit_unique_eq`, `PaperLib.Order.DistributiveLattice.quantale_hom_map_isTwoSidedUnit_of_surjective`: uniqueness and surjective preservation of quantale units.
- `PaperLib.Order.DistributiveLattice.not_exists_isLeftUnit_set_commWord`, `PaperLib.Order.DistributiveLattice.not_exists_isLeftUnit_upwardCommWordQuantale`: non-unitality of `Set (CommWord α)` and `UpwardCommWordQuantale α` over nonempty alphabets.
- `PaperLib.Order.DistributiveLattice.unitalUpwardCommWordQuantale_isIdempotent_iff`: classification of idempotents in `UnitalUpwardCommWordQuantale α` as `{⊥, ⊤}`.
- `PaperLib.Order.DistributiveLattice.unitalUpwardIdempotentSubquantale_isSimple`: simplicity of the two-element idempotent subquantale `{⊥, ⊤}`.

**Literature-linked results**

- *theorem, close match* — Unit uniqueness and surjective preservation in quantales, power-set quantale structures over free commutative semigroups/monoids, quantic nucleus axioms for upward subword closure (yielding integral/two-sided-top-unit quantales), and classification of idempotent elements. (8 declarations; Rosenthal 1990)
- *theorem, close match* — Simplicity and two-element {⊥, ⊤} structure of the idempotent subquantale. (2 declarations; Joyal & Tierney 1984)

**Sources**: Rosenthal 1990, *Quantales and their Applications*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Joyal & Tierney 1984](https://doi.org/10.1090/memo/0309), *An extension of the Galois theory of Grothendieck*


