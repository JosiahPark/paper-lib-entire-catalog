# Antisymmetrization

Area `PaperLib.Order.Antisymmetrization` of DeepMind's PaperLib: 5 modules, 398 public theorems, 152 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LawvereEnrichedPreorder/CauchyBlockSplit` | 100 | Preorder Antisymmetrization, Lawvere `{0, ∞}`-Metric Core, and Gallai Modular Decomposition |
| `PosetReflectionCondensation/PreorderReflectionCondensation` | 104 | Poset Reflection, Bound Preservation, and SCC DAG Condensation of Preorders and Digraphs |
| `PreorderCondensationRefl/AntisymmetrizationConvexCondensation` | 90 | Preorder Antisymmetrization Reflectors and Convex Equivalence-Relation Condensations |
| `QuasiOrderBlockDuality/PreorderAlexandroffDuality` | 63 | Preorder Antisymmetrization, Alexandroff Duality, Lawvere Condensation, and Reduction Uniqueness |
| `TarjanSCCBlockCutPoset/StrongComponentCondensationTransitiveReduce` | 41 | Strong Component Condensation, AGU Transitive Reduction, and Minimal Preorder Digraphs |

### Preorder Antisymmetrization, Lawvere `{0, ∞}`-Metric Core, and Gallai Modular Decomposition

`PaperLib.Order.Antisymmetrization.LawvereEnrichedPreorder.CauchyBlockSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antisymmetrization/LawvereEnrichedPreorder/CauchyBlockSplit.lean) · 100 public theorems · 37 definitions · 1,473 lines

Structural theory of preorder antisymmetrization, `{0, ∞}`-enriched Lawvere metric cores, preservation of arbitrary joins, meets, Galois connections, bi-Heyting lower-set frames, and interval convexity, together with autonomous block quotients, lexicographic wreath inflation, and Gallai's modular decomposition theorem for finite posets, proved under standard Lean axioms.

**Main results**

- **Antisymmetrization reflector and Lawvere `{0, ∞}`-metric core**: `preorderCondensation_universalPosetAdj`, `preordToCatAntisymmetrizationEquiv`, `preorderLawvereDist`, `lawverePreorder_isLawvereMetric`, `lawverePreorder_isSeparated_iff`, `lawverePreorder_antisymmetrization_isometry`, `IsCauchyCoreRetraction`, and `cauchyCoreOrderIsoAntisymmetrization`.
- **Joins, meets, Galois connections, Heyting implications, and interval convexity**: `antisymmetrization_preservesAllSupsInfs`, `completeLatticeAntisymmetrizationOfExistsIsLUB`, `galoisConnection_antisymmetrization_iff`, `lowerSetAntisymmetrizationOrderIso`, `lowerSetAntisymmetrizationHeytingHom`, `lowerSetAntisymmetrizationBiheytingHom`, `IsPreorderHImp`, `image_toAntisymmetrization_Icc`, and `ordConnected_iff_image_and_saturated`.
- **Wreath inflation, autonomous block quotients, and Gallai modular decomposition**: `IsAutonomousModule`, `isAutonomousModule_union_inter_sdiff_of_overlap`, `AutonomousBlockPartition`, `BlockQuotient`, `WreathPreorder`, `blockPreorderWreathInflationOrderIso`, `overlap_maximal_proper_modules_implies_sum_or_ordinalSum`, `IsModularPrime`, `primeWreathDecomp_unique`, `blockPreorder_gallaiModular_quotient`, `isModularPrime_not_isNFree`, `isNFree_iff_no_prime_gallai_factor`, and concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Reflector adjunction Preord ⊣ PartOrd and preservation of arbitrary joins/meets, Galois connections, and bi-Heyting lower-set operations. (8 declarations; Erne, Koslowski, Melton & Strecker 1993)
- *theorem, exact match* — Lawvere's correspondence between preorders and {0, ∞}-enriched categories/metrics, identifying antisymmetrization with the separated Cauchy core. (7 declarations; Lawvere 1973)
- *theorem, exact match* — Gallai's modular decomposition theorem for finite posets (parallel, series, or unique prime quotient) and characterization of N-free posets. (7 declarations; Gallai 1967)

**Sources**: Riehl 2017, *Category theory in context*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Denecke, Erné & Wismath 2004](https://doi.org/10.1007/978-1-4020-1898-5), *Galois Connections and Applications*; [Erne, Koslowski, Melton & Strecker 1993](https://doi.org/10.1111/j.1749-6632.1993.tb52513.x), *A Primer on Galois Connections*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Gallai 1967](https://doi.org/10.1007/bf02020961), *Transitiv orientierbare Graphen*


### Poset Reflection, Bound Preservation, and SCC DAG Condensation of Preorders and Digraphs

`PaperLib.Order.Antisymmetrization.PosetReflectionCondensation.PreorderReflectionCondensation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antisymmetrization/PosetReflectionCondensation/PreorderReflectionCondensation.lean) · 104 public theorems · 19 definitions · 1,394 lines

This module develops the universal poset-reflection adjunction of `Antisymmetrization α (· ≤ ·)`, exact reflection and preservation of order-theoretic limits and Galois adjunctions, and the bridge to strongly connected component (SCC) condensation of directed graphs, strict chain height, topological leveling, and quotient factorization under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`toAntisymmetrizationHom`, `coe_toAntisymmetrizationHom`, `toAntisymmetrizationHom_apply`, `toAntisymmetrizationHom_surjective`, `toAntisymmetrizationHom_le_iff`, `toAntisymmetrizationHom_lt_iff`, `toAntisymmetrizationHom_eq_iff`, `toAntisymmetrizationHom_comp_ofAntisymmetrization`, `antisymReflectLift`, `antisymReflectLift_apply_mk`, `antisymReflectLift_comp_toAntisymmetrizationHom`, `antisymReflectLift_unique`, `antisymReflectLift_eq_iff`, `antisymReflectLift_mono`, `antisymReflectLift_le_iff`, `antisymReflectLift_toAntisymmetrizationHom`, `antisymReflectLift_comp`, `orderHom_antisymmetrization_id`, `orderHom_antisymmetrization_comp`, `orderHom_antisymmetrization_comp_toAntisymmetrizationHom`, `antisymReflectLift_comp_antisymmetrization`, `partialOrderAntisymIso`, `partialOrderAntisymIso_apply_mk`, `partialOrderAntisymIso_symm_apply`, `partialOrderAntisymIso_toOrderHom`, `antisymReflectIdem`, `antisymReflectIdem_apply_mk`, `antisymReflectIdem_symm_apply`, `antisymReflect_universalOrderIso`, `antisymReflect_universalOrderIso_apply`, `antisymReflect_universalOrderIso_symm_apply`, `antisymReflect_universalOrderIso_natural_right`, `antisymReflect_universalOrderIso_symm_natural_right`, `antisymReflect_universalOrderIso_natural_left`, `antisymReflect_universalOrderIso_symm_natural_left`, `dualAntisymmetrization_apply_toDual`, `mem_upperBounds_image_toAntisymmetrization_iff`, `mem_lowerBounds_image_toAntisymmetrization_iff`, `upperBounds_image_toAntisymmetrization`, `lowerBounds_image_toAntisymmetrization` …

**Literature-linked results**

- *theorem, close match* — Natural Hom-order isomorphism of poset reflection and preservation of bounds, suprema/infima, directed sets, and Galois connections. (8 declarations; Erne, Koslowski, Melton & Strecker 1993)
- *theorem, close match* — Strong-component condensation DAG isomorphism, chain-height invariance, strict topological leveling, and universal factorization through SCCs. (9 declarations; Aho, Garey & Ullman 1972; Habib, Morvan & Rampon 1993)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; Riehl 2017, *Category theory in context*; [Erne, Koslowski, Melton & Strecker 1993](https://doi.org/10.1111/j.1749-6632.1993.tb52513.x), *A Primer on Galois Connections*; [Aho, Garey & Ullman 1972](https://doi.org/10.1137/0201008), *The Transitive Reduction of a Directed Graph*; [Habib, Morvan & Rampon 1993](https://doi.org/10.1016/0012-365x(93)90164-o), *On the calculation of transitive reduction—closure of orders*


### Preorder Antisymmetrization Reflectors and Convex Equivalence-Relation Condensations

`PaperLib.Order.Antisymmetrization.PreorderCondensationRefl.AntisymmetrizationConvexCondensation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antisymmetrization/PreorderCondensationRefl/AntisymmetrizationConvexCondensation.lean) · 90 public theorems · 34 definitions · 1,396 lines

This module develops the universal left-adjoint reflector from preorders to partial orders via `Antisymmetrization` together with general convex equivalence-relation condensations on preorders and posets. It pairs one-to-one with the companion LaTeX outline (`AntisymmetrizationConvexCondensation.tex`).

**Main results**

- **Categorical reflection `Preord ⥤ PartOrd`**:
- `Order.MacNeilleHausdorffScattered.preordReflectorFunctor` and `Order.MacNeilleHausdorffScattered.preordReflectorAdjunction` connect `preordToPartOrd` and `preordToPartOrdForgetAdjunction` to `toAntisymmetrization`.
- `Order.MacNeilleHausdorffScattered.preordReflector_unit_apply`, `Order.MacNeilleHausdorffScattered.preordReflector_counit_isIso`, `Order.MacNeilleHausdorffScattered.preordReflectorHomEquivOrderIso`, and `Order.MacNeilleHausdorffScattered.antisymmetrizationIdempotentIso`.
- **Preservation of joins, meets, Galois connections, and residual operations**:
- `Order.MacNeilleHausdorffScattered.antisymmetrization_preserves_isLUB`, `Order.MacNeilleHausdorffScattered.antisymmetrization_preserves_isGLB`, `Order.MacNeilleHausdorffScattered.antisymmetrization_galoisConnection_iff`, and `Order.MacNeilleHausdorffScattered.antisymmetrizationGaloisInsertionLift`.
- `Order.MacNeilleHausdorffScattered.IsPreorderRightResidual`, `Order.MacNeilleHausdorffScattered.IsPreorderLeftResidual`, and descended operations `antisymMul`, `antisymRDiv`, and `antisymLDiv`.
- `Order.MacNeilleHausdorffScattered.antisymmetrization_leftAdjoint_latticeLift` constructs canonical `Lattice` and `HeytingAlgebra` structures on `Antisymmetrization P (· ≤ ·)` extending its partial order with unique `LatticeHom` lifting.
- **Convex equivalence-relation condensations on preorders and posets**:
- `Order.MacNeilleHausdorffScattered.QuotientStepLe`, `Order.MacNeilleHausdorffScattered.IsConvexEquivRelation`, `Order.MacNeilleHausdorffScattered.IsQuotientOrderAntisymm`, and `Order.MacNeilleHausdorffScattered.IsOrderQuotientSetoid`.
- Equivalence of convexity and quotient antisymmetry (plus transitivity) on linear orders, comparison with `Relation.ReflTransGen (QuotientStepLe r)` and kernels `Setoid.ker f`.
- `Order.MacNeilleHausdorffScattered.convexEquivRelation_quotientOrder_factor` characterizes `IsOrderQuotientSetoid r` via `quotientOrderPartialOrder`, `quotientOrderMk`, and `quotientOrderLift`.
- **Concrete non-vacuity and sharpness witnesses**:
- `TwoCycleFin3` (`≃ Fin 3`) witness for `antisymmetrization_leftAdjoint_latticeLift` and preorder residuation; `Fin 2 × Fin 2` projection quotient witness; and two four-element poset counterexamples (`Fin4CrossedPoset`, `Fin4DisjointPoset`) separating convexity, quotient antisymmetry, and transitivity of `QuotientStepLe`.
- All proofs in this module rely only on standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Full reflective subcategory adjunction Preord ⊣ PartOrd and descent of joins, meets, Galois connections, and residuated implications. (8 declarations; Erne, Koslowski, Melton & Strecker 1993)
- *theorem, close match* — Characterization of equivalence relations whose quotient preorder is a partial order, universal quotient factorization, and 4-element counterexamples. (6 declarations; Birkhoff 1937)

**Sources**: Riehl 2017, *Category theory in context*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Denecke, Erné & Wismath 2004](https://doi.org/10.1007/978-1-4020-1898-5), *Galois Connections and Applications*; [Erne, Koslowski, Melton & Strecker 1993](https://doi.org/10.1111/j.1749-6632.1993.tb52513.x), *A Primer on Galois Connections*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*


### Preorder Antisymmetrization, Alexandroff Duality, Lawvere Condensation, and Reduction Uniqueness

`PaperLib.Order.Antisymmetrization.QuasiOrderBlockDuality.PreorderAlexandroffDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antisymmetrization/QuasiOrderBlockDuality/PreorderAlexandroffDuality.lean) · 63 public theorems · 39 definitions · 1,344 lines

Develops four facets of block-quotient duality for preorders, Alexandroff-discrete spaces, Lawvere metric spaces, and finite directed acyclic condensations under standard Lean axioms:

1. **Poset reflection & preservation**: `antisymmetrization_leftAdjoint_posetReflect` (adjunction `preordToPartOrd ⊣ forget₂`, colimits, counit iso, universal factorization, product/dual isos, and `PreservesLimitsOfShape (Discrete ι)`).
2. **Alexandroff duality & `T₀`-quotient**: `AlexandrovTop`, `T0AlexandrovTop`, equivalences with `Preord`/`PartOrd`, `alexandroffPreorder_topologicalEquiv_upSets`, `SeparationQuotient` homeomorphism, and witnesses (`sierpinski_bool_witness`, `fin2Indiscrete_collapse_witness`, `not_alexandrovDiscrete_real_witness`).
3. **Lawvere condensation**: `{0, ⊤}`-valued `preorderLawvereDist`, `LawvereCondensation` with separated `condensationDist` and universal factorization, and `OrderIso` to `Antisymmetrization`.
4. **Transitive reduction uniqueness**: `preorderInterval_transitiveReduction_uniqueness` (Hasse cover uniqueness, `D.condensation` acyclicity, unique reduction and minimum-arc-count uniqueness) plus `Fin 3`, 4-element block preorder, and `ℚ` witnesses.

**Main declarations**

- **Poset reflection**: `Order.PreorderRollerMacNeille.antisymQuotHom`, `antisymmetrizationPiOrderIso`, `antisymmetrizationProdOrderIso`, `antisymmetrizationDualOrderIso`, `preservesLimitsOfShape_discrete_preordToPartOrd`, `not_preservesLimitsOfShape_walkingCospan_preordToPartOrd`, `antisymmetrization_leftAdjoint_posetReflect`.
- **Alexandroff duality**: `AlexandrovTop`, `T0AlexandrovTop`, `preordEquivAlexandrovTop`, `partOrdEquivT0AlexandrovTop`, `separationQuotientWithUpperSetHomeomorph`, `alexandroffPreorder_topologicalEquiv_upSets`, `sierpinski_bool_witness`, `fin2Indiscrete_collapse_witness`, `not_alexandrovDiscrete_real_witness`.
- **Lawvere condensation**: `preorderLawvereDist`, `LawvereCondensation`, `condensationDist`, `lawvereCondensation_universal_factorization`, `lawvereCondensationPreorderOrderIso`.
- **Reduction uniqueness**: `isAcyclic_condensation_via_antisymReachOrderIsoSCC`, `finite_condensation_unique_transitiveReduction_and_minArcs`, `preorderInterval_transitiveReduction_uniqueness`, `fin4BlockPreorder_transitiveReduction_witness`, `completeFin3_cyclic_nonunique_transitiveReduction_witness`, `rat_nonIntervalFinite_no_transitiveReduction_witness`.

**Literature-linked results**

- *theorem, close match* — Preservation of arbitrary products by the left adjoint Preord ⥤ PartOrd together with failure to preserve pullbacks. (5 declarations; Erne, Koslowski, Melton & Strecker 1993)
- *theorem, exact match* — Alexandroff's equivalence between preorders and Alexandroff spaces (restricting to posets and T_0 Alexandroff spaces) and compatibility of Antisymmetrization with the T_0 separation quotient. (4 declarations; Alexandroff 1937; Birkhoff 1937)
- *theorem, exact match* — Universal separated metric factorization of Lawvere preorder spaces and isometric correspondence with poset reflection. (8 declarations; Lawvere 1973)
- *theorem, exact match* — Uniqueness and arc-minimality of the Hasse transitive reduction on finite condensation DAGs and locally finite posets, contrasted with cyclic non-uniqueness on K_3 and non-existence on ℚ. (5 declarations; Aho, Garey & Ullman 1972; Habib, Morvan & Rampon 1993)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Gierz, Hofmann, Keimel et al. 1980](https://doi.org/10.1007/978-3-642-67678-9), *A Compendium of Continuous Lattices*; Riehl 2017, *Category theory in context*; [Alexandroff 1937](https://zbmath.org/?q=an:0018.09105), *Diskrete Räume*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*; [Lawvere 1973](https://doi.org/10.1007/bf02924844), *Metric spaces, generalized logic, and closed categories*; [Erne, Koslowski, Melton & Strecker 1993](https://doi.org/10.1111/j.1749-6632.1993.tb52513.x), *A Primer on Galois Connections*; [Aho, Garey & Ullman 1972](https://doi.org/10.1137/0201008), *The Transitive Reduction of a Directed Graph*; [Habib, Morvan & Rampon 1993](https://doi.org/10.1016/0012-365x(93)90164-o), *On the calculation of transitive reduction—closure of orders*


### Strong Component Condensation, AGU Transitive Reduction, and Minimal Preorder Digraphs

`PaperLib.Order.Antisymmetrization.TarjanSCCBlockCutPoset.StrongComponentCondensationTransitiveReduce` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Antisymmetrization/TarjanSCCBlockCutPoset/StrongComponentCondensationTransitiveReduce.lean) · 41 public theorems · 23 definitions · 1,367 lines

This module establishes the structural interaction between digraph reachability, strong component condensation, preorder antisymmetrization, order-ideal lattices, and minimum-arc equivalent digraphs over standard Lean axioms:

1. **Hasse cover relations and Aho–Garey–Ullman uniqueness**: The general cover relation `Order.GreeneBollobasFishburn.hasseCoverRel` coincides with `(· ⋖ ·)` on strict orders, generates transitive reachability on finite acyclic digraphs, and gives the Aho–Garey–Ullman theorem `Order.GreeneBollobasFishburn.ahoGareyUllman_finiteDAG_uniqueTransitiveReduction`: every finite acyclic digraph `D` admits a unique unconstrained transitive reduction (even among arbitrary digraphs not constrained to be subdigraphs of `D`), which equals `Digraph.minimalEdges D` and uniquely minimizes `arcCount`.
2. **Universal property of preorder antisymmetrization and condensation isomorphism**: `Order.GreeneBollobasFishburn.preorderCondensation_universalPosetQuotient` and `Order.GreeneBollobasFishburn.preorderCondensationHomEquiv` show that `Antisymmetrization α (· ≤ ·)` is the universal partial-order quotient of a preorder `α`, while `Order.GreeneBollobasFishburn.sccOrderIsoAntisymmetrization` identifies the condensation poset `@Quiver.StronglyConnectedComponent V ⟨D.AdjHom⟩` with the antisymmetrization of reflexive- transitive reachability.
3. **Order-ideal lattice isomorphisms**: `Order.GreeneBollobasFishburn.lowerSetOrderIsoAntisymmetrization` and `Order.GreeneBollobasFishburn.upperSetOrderIsoAntisymmetrization` show that the complete lattices of lower sets and upper sets of a preorder depend only on its antisymmetrization, preserving `⊥`, `⊤`, `⊔`, `⊓`, `sSup`, and `sInf`.
4. **Moylan / Aho–Garey–Ullman classification for arbitrary finite preorders**: `Order.GreeneBollobasFishburn.preorder_minimalEquivalentDigraph_classification` proves that the minimum arc count among digraphs generating a finite preorder `α` is `Order.GreeneBollobasFishburn.preorderMinEquivalentArcCount α`, achieved precisely by digraphs with no arcs in singleton blocks, a directed Hamiltonian cycle (`IsBlockHamiltonianCycle`) on each block of size at least `2`, and a unique representative arc for each Hasse cover of `Antisymmetrization α (· ≤ ·)`.
5. **Sharpness and non-vacuity witnesses**: Explicit `4`-vertex examples witness unique transitive reduction on a diamond DAG and non-uniqueness of minimum-arc equivalent digraphs in the presence of a `3`-element cycle block.

**Public declarations** (extracted from source; the module docstring lists none)

`hasseCoverRel`, `hasseCoverRel_iff`, `hasseCoverRel_lt_iff_covBy`, `hasseCoverRel_le_of_transGen_eq`, `transGen_hasseCoverRel_lt_eq`, `transGen_hasseCoverRel_eq`, `hasseCoverRel_transGen_eq_minimalEdges`, `IsUnconstrainedTransitiveReduction`, `isUnconstrainedTransitiveReduction_iff`, `arcCount`, `arcCount_eq_digraph_arcCount`, `arcCount_eq_card_filter`, `arcCount_mono`, `eq_of_le_of_arcCount_eq`, `ahoGareyUllman_finiteDAG_uniqueTransitiveReduction`, `toAntisymmetrizationOrderHom`, `toAntisymmetrizationOrderHom_apply`, `preorderCondensationHomEquiv`, `preorderCondensationHomEquiv_apply_mk`, `preorderCondensationHomEquiv_symm_apply`, `preorderCondensation_universalPosetQuotient`, `reachabilityPreorder`, `reachabilityPreorder_le_iff`, `reachabilityAntisymmetrizationPartialOrder`, `sccOrderIsoAntisymmetrization`, `sccOrderIsoAntisymmetrization_apply_mk`, `sccOrderIsoAntisymmetrization_symm_apply_mk`, `lowerSetOrderIsoAntisymmetrization`, `upperSetOrderIsoAntisymmetrization`, `mem_lowerSetOrderIsoAntisymmetrization_mk`, `mem_lowerSetOrderIsoAntisymmetrization_symm`, `lowerSetOrderIsoAntisymmetrization_preserves_completeLattice`, `mem_upperSetOrderIsoAntisymmetrization_mk`, `mem_upperSetOrderIsoAntisymmetrization_symm`, `upperSetOrderIsoAntisymmetrization_preserves_completeLattice`, `preorderBlock`, `mem_preorderBlock_iff`, `preorderBlock_nonempty`, `IsBlockHamiltonianCycle`, `isBlockHamiltonianCycle_iff` …

**Literature-linked results**

- *theorem, exact match* — Aho–Garey–Ullman theorem that every finite DAG has a unique unconstrained transitive reduction equal to its Hasse covering subgraph. (3 declarations; Aho, Garey & Ullman 1972)
- *theorem, close match* — Universal poset-quotient property of antisymmetrization and complete-lattice isomorphisms of lower sets and upper sets with those of the condensation poset. (3 declarations; Birkhoff 1937)
- *theorem, close match* — Structural characterization and exact minimum arc count of minimal reachability-equivalent digraphs of a finite preorder via directed Hamiltonian cycles on nontrivial blocks plus Hasse covers between blocks. (5 declarations; Aho, Garey & Ullman 1972; Martello 1979)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Aho, Garey & Ullman 1972](https://doi.org/10.1137/0201008), *The Transitive Reduction of a Directed Graph*; [Martello 1979](https://doi.org/10.1007/bf02253052), *An algorithm for finding a minimal equivalent graph of a strongly connected digraph*; [Birkhoff 1937](https://doi.org/10.1215/s0012-7094-37-00334-x), *Rings of sets*


