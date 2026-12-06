# Closure

Area `PaperLib.Order.Closure` of DeepMind's PaperLib: 10 modules, 883 public theorems, 137 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AntimatroidMeetDistribCPO/ConvexGeometryAntimatroid` | 69 | Convex Geometries, Meet-Distributive Lattices, Antimatroids, and Finite Krein–Milman |
| `EdelmanJamisonAntimatroid/ConvexGeometryAntimatroid` | 74 | Anti-Exchange Closures, Convex Geometries, Antimatroids, and Meet-Distributive Lattices |
| `FormalConceptDuquenne/DuquenneGuiguesBase` | 132 | Formal Concept Analysis, Armstrong's Calculus, and the Duquenne–Guigues Base |
| `ImplicationalBase/ClosureSystem` | 88 | Closure Systems, Extreme Points, Quasi-Closed Sets, and Saturation Operators |
| `ImplicationalBase/Defs` | 137 | Implications, Forward Chaining, Implicational Bases, and Optimality Measures |
| `ImplicationalBase/Optimality` | 32 | Saturation via Bases, Canonical Base Minimality, and Optimality Decomposition |
| `MooreAlgebraic/MooreAlgebraicClosure` | 81 | Moore Families, Algebraic Closure Operators, and Exchange Closures |
| `RoughSet/Basic` | 149 | Pawlak Approximation Spaces, Product Indiscernibility, and Three-Valued Rough Membership |
| `RoughSet/RelationalApprox` | 64 | Relational Rough Set Approximation Operators |
| `RoughSet/RoughSemiconcept` | 57 | Rough Approximations of Classical Semiconcepts |

### Convex Geometries, Meet-Distributive Lattices, Antimatroids, and Finite Krein–Milman

`PaperLib.Order.Closure.AntimatroidMeetDistribCPO.ConvexGeometryAntimatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Closure/AntimatroidMeetDistribCPO/ConvexGeometryAntimatroid.lean) · 69 public theorems · 15 definitions · 1,386 lines

Flags: 2 formalization caveats

This module develops the unified order-theoretic and combinatorial theory of finite convex geometries (anti-exchange closure operators) following Edelman–Jamison (1985) and Korte–Lovász–Schrader (1991).

**Main declarations**

- **Anti-exchange closures & meet-distributive lattices**:
- `PaperLib.Order.AntimatroidBekicSemimod.IsAntiExchangeClosure`: anti-exchange predicate on `ClosureOperator (Set α)`, together with equivalence transport (`mapEquiv`), restriction (`restrictClosure`), and finite accessibility (`isAntiExchangeClosure_iff_accessible`).
- `PaperLib.Order.AntimatroidBekicSemimod.lowerCoverInf`, `PaperLib.Order.AntimatroidBekicSemimod.IsMeetDistributiveLattice`: meet of lower covers and the Boolean-interval meet-distributivity condition on complete lattices.
- `PaperLib.Order.AntimatroidBekicSemimod.isAntiExchangeClosure_iff_meetDistributiveLat` and `PaperLib.Order.AntimatroidBekicSemimod .isMeetDistributiveLattice_iff_exists_antiExchangeClosure`: characterization of anti-exchange closures via meet-distributive closed-set lattices with subsingleton covering steps, and the full Edelman–Jamison representation of finite meet-distributive lattices over their join-irreducibles.
- **Finite Krein–Milman reconstruction**:
- `PaperLib.Order.AntimatroidBekicSemimod.extremePoints`, `PaperLib.Order.AntimatroidBekicSemimod.closure_extremePoints_eq`, `PaperLib.Order.AntimatroidBekicSemimod.closure_eq_iff_extremePoints_subset`, `PaperLib.Order.AntimatroidBekicSemimod.convexGeometry_finiteKreinMilman_extremeHull`: every closed set `A` in a finite anti-exchange closure is the closure of its extreme points, and a subset `B ⊆ A` generates `A` iff `extremePoints c A ⊆ B`.
- **Dual antimatroids, greedoid shelling & Helly bound**:
- `PaperLib.Order.AntimatroidBekicSemimod.dualAntimatroid`, `PaperLib.Order.AntimatroidBekicSemimod.maxExtremeCard`, `PaperLib.Order.AntimatroidBekicSemimod.antimatroidFeasible_greedoidShelling_hellyNum`: duality with `PaperLib.Greedoid.IsAntimatroid`, greedoid augmentation and shelling chains, and the Helly number bound `max 1 (maxExtremeCard c)`.
- **Poset ideals, tree path convexity & non-vacuity witnesses**:
- `PaperLib.Order.AntimatroidBekicSemimod.downsetClosureOp`, `PaperLib.Order.AntimatroidBekicSemimod.IsPathConvex`, `PaperLib.Order.AntimatroidBekicSemimod.treeConvexClosure`.
- All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Literature-linked results**

- *theorem, exact match* — Defines anti-exchange closure operators, extreme points, lower-cover infima (totalized to x when x has no lower covers), meet-distributive lattices, dual antimatroids, maximum extreme-set cardinality, poset downset closures, and tree path-convex closures. (10 declarations; Edelman & Jamison 1985; Edelman 1980; Korte, Lovász & Schrader 1991)
- *theorem, exact match* — Proves Edelman-Jamison's finite Krein-Milman extreme-point hull theorem, the equivalence between finite anti-exchange closures and meet-distributive lattices, complementation duality with antimatroids, Caratheodory/Helly bounds bounded by maximum extreme-point cardinality, and poset/tree realizations. (11 declarations; Edelman & Jamison 1985; Edelman 1980; Korte, Lovász & Schrader 1991; Adaricheva, Горбунов & Tumanov 2003)

**Sources**: [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [Korte, Lovász & Schrader 1991](https://doi.org/10.1007/978-3-642-58191-5), *Greedoids*; [Björner & Ziegler 1992](https://doi.org/10.1017/cbo9780511662041.009), *Introduction to Greedoids*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Edelman 1980](https://doi.org/10.1007/bf02482912), *Meet-distributive lattices and the anti-exchange closure*; [Adaricheva, Горбунов & Tumanov 2003](https://doi.org/10.1016/s0001-8708(02)00011-7), *Join-semidistributive lattices and convex geometries*


### Anti-Exchange Closures, Convex Geometries, Antimatroids, and Meet-Distributive Lattices

`PaperLib.Order.Closure.EdelmanJamisonAntimatroid.ConvexGeometryAntimatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Closure/EdelmanJamisonAntimatroid/ConvexGeometryAntimatroid.lean) · 74 public theorems · 17 definitions · 1,389 lines

Flags: 1 formalization caveat

Finite anti-exchange closures, convex geometries, antimatroids, greedy optimization, and meet-distributive lattices (Edelman, Edelman–Jamison, Farber–Jamison, Korte–Lovász–Schrader) under standard Lean axioms. Main: `IsAntiExchangeClosure`, `extremePoints`, `lowerCoverInf`, `antiExchange_and_steinitzExchange_iff_discrete`, `edelmanJamison_extremePoints_kreinMilman`, `convexGeometryDualAntimatroidEquiv`, `closedsOrderIsoDualAntimatroid`, `finiteConvexClosure`, `antimatroid_greedy_maxWeight_avoid`, `monophonicClosure`, `antimatroid_meetDistributiveLattice_iff`, `isAntiExchangeClosure_downClosure`, `SimplicialEliminationPrefix`, `isAntimatroid_simplicialEliminationPrefix`. 1:1.

**Public declarations** (extracted from source; the module docstring lists none)

`IsAntiExchangeClosure`, `isAntiExchangeClosure_def`, `isAntiExchangeClosure_iff`, `IsAntiExchangeClosure.antiExchange`, `isAntiExchangeClosure_and_empty_iff_isConvexGeometry`, `mapClosureOperator`, `mapClosureOperator_apply`, `isClosed_mapClosureOperator_iff`, `mapClosureOperator_empty_eq_empty_iff`, `isAntiExchangeClosure_mapClosureOperator_iff`, `isAntiExchangeClosure_iff_of_equiv`, `eq_id_iff_forall_apply`, `isAntiExchangeClosure_id`, `antiExchange_and_steinitzExchange_iff_discrete`, `extremePoints`, `extremePoints_def`, `mem_extremePoints_iff`, `extremePoints_subset`, `extremePoints_eq_diff_of_closed`, `extremePoints_subset_of_closure_eq`, `upwardExtension_of_isAntiExchange`, `edelmanJamison_extremePoints_kreinMilman`, `closure_extremePoints_eq`, `closure_eq_iff_extremePoints_subset`, `closure_insert_eq_iff_mem_closure`, `mem_of_mem_extremePoints_closure`, `dualAntimatroidFamily`, `dualAntimatroidFamily_def`, `mem_dualAntimatroidFamily_iff`, `isAntimatroid_dualAntimatroidFamily`, `dualClosureOperator`, `isClosed_dualClosureOperator_iff`, `isClosed_compl_dualClosureOperator_iff`, `dualClosureOperator_empty`, `isAntiExchangeClosure_dualClosureOperator`, `convexGeometryDualAntimatroidEquiv`, `convexGeometryDualAntimatroidEquiv_apply`, `convexGeometryDualAntimatroidEquiv_symm_apply`, `closedsOrderIsoDualAntimatroid`, `coe_closedsOrderIsoDualAntimatroid_symm_apply` …

**Literature-linked results**

- *theorem, exact match* — Defines anti-exchange closures, extreme points, dual antimatroid families and dual closure operators, meet-distributive lattices, simplicial elimination prefixes and monophonic graph closures, and finite real-vector-space convex closures. (11 declarations; Edelman & Jamison 1985; Korte, Lovász & Schrader 1991; Farber & Jamison 1986)
- *theorem, exact match* — Proves discreteness of simultaneous Steinitz and anti-exchange closures, the combinatorial Krein-Milman theorem, convex-geometry/antimatroid duality, greedy optimality on antimatroids, Edelman's meet-distributive lattice equivalence, and anti-exchange for finite Euclidean convex hulls. (11 declarations; Edelman & Jamison 1985; Edelman 1980; Korte, Lovász & Schrader 1991)
- *theorem, exact match* — Proves Farber-Jamison's theorem that the monophonic closure on a finite graph is anti-exchange iff the graph is chordal, together with the simplicial-elimination antimatroid characterization. (4 declarations; Farber & Jamison 1986; Korte, Lovász & Schrader 1991)

**Sources**: [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [Korte, Lovász & Schrader 1991](https://doi.org/10.1007/978-3-642-58191-5), *Greedoids*; [Farber & Jamison 1986](https://doi.org/10.1137/0607049), *Convexity in Graphs and Hypergraphs*; [Björner & Ziegler 1992](https://doi.org/10.1017/cbo9780511662041.009), *Introduction to Greedoids*; [Edelman 1980](https://doi.org/10.1007/bf02482912), *Meet-distributive lattices and the anti-exchange closure*


### Formal Concept Analysis, Armstrong's Calculus, and the Duquenne–Guigues Base

`PaperLib.Order.Closure.FormalConceptDuquenne.DuquenneGuiguesBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Closure/FormalConceptDuquenne/DuquenneGuiguesBase.lean) · 132 public theorems · 20 definitions · 1,344 lines

This module develops the foundational theory of Formal Concept Analysis (Ganter–Wille, 1999), Armstrong's implication calculus (Armstrong, 1974), and the Duquenne–Guigues canonical stem base (Guigues–Duquenne, 1986) over canonical `Concept` and `PaperLib.Set.Implication` carriers.

**Main declarations**

- `PaperLib.Order.GanterMeasureArguesian.FormalContext`: canonical carrier alias `G → M → Prop` with `ConceptLattice` (`Concept G M K`), polar maps `extentPolar` and `intentPolar`, closure operators `extentClosureOp` and `intentClosureOp`, object/attribute embeddings `gamma` and `mu`, and closure systems `intentClosureSystem` and `extentClosureSystem`.
- `PaperLib.Order.GanterMeasureArguesian.ganterWille_fundamentalConceptLattice_thm`: Ganter–Wille's Basic Theorem on Concept Lattices (Parts I and II), establishing complete-lattice inf/sup formulas, join-density of `Set.range K.gamma`, meet-density of `Set.range K.mu`, and the exact order reconstruction equivalence `Nonempty (L ≃o K.ConceptLattice)`.
- `PaperLib.Order.GanterMeasureArguesian.ArmstrongDerives`, `armstrongDerives_sound`, `armstrongDerives_complete`, `armstrongDerives_iff_validIn`: Armstrong's inference system (`ax`, `refl`, `aug`, `trans`), derived rules, soundness, and finite completeness.
- `PaperLib.Order.GanterMeasureArguesian.FormalContext.IsPseudoIntent`, `FormalContext.isPseudoIntent_iff_ganterWille`, `FormalContext.duquenneGuiguesBase`, and `PaperLib.Order.GanterMeasureArguesian.duquenneGuigues_pseudoIntent_minImplBase`: Ganter–Wille's recursive characterization of pseudo-intents, the Duquenne–Guigues canonical base, exact minimum cardinality, Armstrong completeness, and premise-minimality.
- Non-vacuity and sharpness witnesses on a non-modular 5-element pentagon (`N₅`) context over `Fin 3 → Fin 3 → Prop`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Defines formal contexts and concept lattices, extent/intent polars and closure operators, object/attribute embeddings, reduced contexts, Armstrong's implication derivation system, Ganter-Wille pseudo-intents, and the Duquenne-Guigues stem base. (12 declarations; Ganter & Wille 1999; Wille 2009; Armstrong 1974; Guigues & Duquenne 1986)
- *theorem, exact match* — Proves the Basic Theorem on Concept Lattices (Parts I and II), establishing complete-lattice infimum/supremum formulas, join- and meet-density of object/attribute concepts, and characterization of complete lattices isomorphic to a concept lattice. (7 declarations; Ganter & Wille 1999; Wille 2009; Davey & Priestley 2002)
- *theorem, exact match* — Proves soundness and completeness of Armstrong's implication rules and the Guigues-Duquenne theorem that pseudo-intent implications form an implicational base of minimum cardinality. (8 declarations; Armstrong 1974; Guigues & Duquenne 1986; Ganter & Wille 1999)

**Sources**: [Ganter & Wille 1999](https://doi.org/10.1007/978-3-642-59830-2), *Formal Concept Analysis: Mathematical Foundations*; [Wille 2009](https://doi.org/10.1007/978-3-642-01815-2_23), *RESTRUCTURING LATTICE THEORY: AN APPROACH BASED ON HIERARCHIES OF CONCEPTS*; [Guigues & Duquenne 1986](https://zbmath.org/?q=an:1504.68217), *Familles minimales d'implications informatives résultant d'un tableau de données binaires*; [Armstrong 1974](https://zbmath.org/?q=an:0296.68038), *Dependency structures of data base relationships*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Closure Systems, Extreme Points, Quasi-Closed Sets, and Saturation Operators

`PaperLib.Order.Closure.ImplicationalBase.ClosureSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Closure/ImplicationalBase/ClosureSystem.lean) · 88 public theorems · 13 definitions · 1,187 lines

This module develops closure systems on `Set α`, their hull and extreme-point operators, finite convex geometry characterizations, lower covers (predecessors) in the lattice of closed sets, quasi-closed, pseudo-closed, and essential closed sets, and the saturation operator following Edelman–Jamison (1985), Guigues–Duquenne (1986), Wild (1994), and Caspard–Monjardet (2003).

**Main declarations**

- `PaperLib.Set.IsClosureSystem`, `PaperLib.Set.isClosureSystem_of_finite`, `PaperLib.Set.IsClosureSystem.closureOperator`, `PaperLib.Set.IsConvexityFamily.isClosureSystem`, `PaperLib.Set.isConvexityFamily_iff_isClosureSystem_and_empty_mem`: closure system axioms, finite binary intersection criterion, bundled `ClosureOperator (Set α)`, and abstract convexity comparison.
- `PaperLib.Set.IsSpanningSet`, `PaperLib.Set.IsGenerator`, `PaperLib.Set.closureExt`, `PaperLib.Set.closureExt_eq_convexityExt_of_mem`, `PaperLib.Set.closureExt_subset_of_isSpanningSet`: spanning sets, non-trivial generators, and extreme points of arbitrary and closed subsets.
- `PaperLib.Set.isConvexGeometryFamily_iff_shelling`, `PaperLib.Set.isConvexGeometryFamily_iff_unique_minimal_isSpanningSet`, `PaperLib.Set.IsClosedPredecessor`, `PaperLib.Set.isClosedPredecessor_iff_exists_closureExt`: characterizations of finite convex geometries via upward shelling and unique minimal spanning sets, together with closed predecessors.
- `PaperLib.Set.IsQuasiClosed`, `PaperLib.Set.IsPseudoClosed`, `PaperLib.Set.IsEssentialClosed`, `PaperLib.Set.IsQuasiClosed.inter_closed_mem`, `PaperLib.Set.IsClosureSystem.isQuasiClosed_sep_subset_iff`, `PaperLib.Set.IsClosureSystem.isPseudoClosed_sep_subset_iff`, `PaperLib.Set.exists_isPseudoClosed_subset_of_isQuasiClosed`, `PaperLib.Set.isEssentialClosed_iff_exists_isPseudoClosed`: quasi-closed, pseudo-closed, and essential closed sets, closed-trace stability, and closed-set restriction invariance.
- `PaperLib.Set.saturationStep`, `PaperLib.Set.saturation`, `PaperLib.Set.IsClosureSystem.saturationClosureOperator`, `PaperLib.Set.saturation_eq_self_iff`, `PaperLib.Set.isQuasiClosed_iff_saturation`, `PaperLib.Set.saturation_inter_eq_self`, `PaperLib.Set.IsPseudoClosed.saturation_eq_of_subset_of_convexityHull_eq`, `PaperLib.Set.IsPseudoClosed.eq_of_exists_spanning_subset`, `PaperLib.Set.IsConvexGeometryFamily.existsUnique_isPseudoClosed_of_isEssentialClosed`: saturation closure operator, fixed-point characterization, Duquenne–Guigues identity, and uniqueness of the pseudo-closed set `saturation C (closureExt C K)` for each essential set `K` of a convex geometry.
- `PaperLib.Set.nonEmptyClosureFin3`, `PaperLib.Set.isClosureSystem_nonEmptyClosureFin3`, `PaperLib.Set.not_isConvexityFamily_nonEmptyClosureFin3`, `PaperLib.Set.isPseudoClosed_chainConvexityFin3_two`, `PaperLib.Set.isQuasiClosed_chainConvexityFin3_zero_two`, `PaperLib.Set.not_isPseudoClosed_chainConvexityFin3_zero_two`, `PaperLib.Set.isPseudoClosed_nonAntiExchangeConvexityFin3_zero_two`, `PaperLib.Set.isPseudoClosed_nonAntiExchangeConvexityFin3_one_two`: concrete `Fin 3` benchmark witnesses.

**Sources**: [Caspard & Monjardet 2003](https://doi.org/10.1016/s0166-218x(02)00209-3), *The lattices of closure systems, closure operators, and implicational systems on a finite set: a survey*; [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Wild 2016](https://doi.org/10.1016/j.tcs.2016.03.018), *The joy of implications, aka pure Horn formulas: Mainly a survey*; [Edelman & Jamison 1985](https://doi.org/10.1007/bf00149365), *The theory of convex geometries*; [Wild 1994](https://doi.org/10.1006/aima.1994.1069), *A Theory of Finite Closure Spaces Based on Implications*; [Kuznetsov & Obiedkov 2007](https://doi.org/10.1016/j.dam.2007.04.014), *Some decision and counting problems of the Duquenne–Guigues basis of implications*


### Implications, Forward Chaining, Implicational Bases, and Optimality Measures

`PaperLib.Order.Closure.ImplicationalBase.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Closure/ImplicationalBase/Defs.lean) · 137 public theorems · 26 definitions · 1,345 lines

Flags: 3 formalization caveats

This module develops the foundational theory of attribute implications, forward chaining, implicational bases of closure systems, premise-closure equivalence classes, and cardinality-based size, optimality, and reducibility predicates over a ground type `α`, following Maier (1980, 1983), Mannila–Räihä (1983), Ausiello–D'Atri–Saccà (1986), Guigues–Duquenne (1986), Wild (1994, 2017), and Ganter–Wille (1999).

**Main declarations**

- `PaperLib.Set.Implication`, `PaperLib.Set.Implication.equivProd`, `PaperLib.Set.Implication.instFinite`, `PaperLib.Set.Implication.SatisfiedBy`, `PaperLib.Set.SatisfiesBase`, `PaperLib.Set.baseClosedSets`: implications over `α`, satisfaction by subsets, and intersection-closed induced families.
- `PaperLib.Set.forwardChainStep`, `PaperLib.Set.forwardChain`, `PaperLib.Set.satisfiesBase_forwardChain`, `PaperLib.Set.forwardChain_eq_convexityHull_baseClosedSets`, `PaperLib.Set.forwardChain_idem`, `PaperLib.Set.satisfiesBase_iff_forwardChain_eq_self`: single-step and iterated forward chaining and finite stabilization to the induced closure hull.
- `PaperLib.Set.Implication.ValidIn`, `PaperLib.Set.Implication.validIn_iff_subset_convexityHull`, `PaperLib.Set.ValidSubbase`, `PaperLib.Set.IsImplicationalBase`, `PaperLib.Set.AreEquivalentBases`, `PaperLib.Set.implicationClass`, `PaperLib.Set.implicationEquivClasses`: validity, implicational bases, base equivalence, and premise-closure equivalence-class partitions.
- `PaperLib.Set.leftSize`, `PaperLib.Set.rightSize`, `PaperLib.Set.totalSize`, `PaperLib.Set.totalSize_eq_leftSize_add_rightSize`, `PaperLib.Set.leftSize_eq_finsum_implicationClass`, `PaperLib.Set.rightSize_eq_finsum_implicationClass`, `PaperLib.Set.totalSize_eq_finsum_implicationClass`: premise, conclusion, and total size functionals and their finite class-partition additivity.
- `PaperLib.Set.IsMinimumBase`, `PaperLib.Set.IsLeftOptimumBase`, `PaperLib.Set.IsRightOptimumBase`, `PaperLib.Set.IsOptimumBase`, `PaperLib.Set.IsOptimumEquivClass`, `PaperLib.Set.IsLeftReducedBase`, `PaperLib.Set.IsRightReducedBase`, `PaperLib.Set.IsReducedBase`: cardinality-minimum, size-optimum, class-optimum, and reduced bases.
- `PaperLib.Set.chainOptimumBaseFin3`, `PaperLib.Set.chainFullBaseFin3`, `PaperLib.Set.isOptimumBase_chainOptimumBaseFin3`, `PaperLib.Set.isLeftOptimumBase_chainFullBaseFin3`, `PaperLib.Set.not_isRightReducedBase_chainFullBaseFin3`, `PaperLib.Set.not_isOptimumBase_chainFullBaseFin3`: concrete `Fin 3` witnesses on `Set.chainConvexityFin3`.

**Sources**: [Maier 1983](https://openalex.org/W146964180), *The Theory of Relational Databases*; [Caspard & Monjardet 2003](https://doi.org/10.1016/s0166-218x(02)00209-3), *The lattices of closure systems, closure operators, and implicational systems on a finite set: a survey*; [Wild 2016](https://doi.org/10.1016/j.tcs.2016.03.018), *The joy of implications, aka pure Horn formulas: Mainly a survey*; [Wild 1994](https://doi.org/10.1006/aima.1994.1069), *A Theory of Finite Closure Spaces Based on Implications*


### Saturation via Bases, Canonical Base Minimality, and Optimality Decomposition

`PaperLib.Order.Closure.ImplicationalBase.Optimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Closure/ImplicationalBase/Optimality.lean) · 32 public theorems · 5 definitions · 1,090 lines

This module establishes the structural characterization and optimality theory of implicational bases of finite closure systems over `Set α`, following Maier (1980, 1983), Mannila–Räihä (1983), Ausiello–D'Atri–Saccà (1986), Guigues–Duquenne (1986), Wild (1994, 2017), Ganter–Wille (1999), and Bichoupan (2022).

**Main declarations**

- `PaperLib.Set.saturation_eq_forwardChain_diff`, `PaperLib.Set.saturation_eq_forwardChain_diff_implicationClass`: Wild's formula computing `PaperLib.Set.saturation C Y` by forward chaining on `Γ` minus the premise-closure class of `Set.convexityHull C Y`.
- `PaperLib.Set.isImplicationalBase_iff_forall_isQuasiClosed`, `PaperLib.Set.IsImplicationalBase.exists_mem_of_isQuasiClosed`, `PaperLib.Set.CoversQuasiClosedOf`, `PaperLib.Set.isImplicationalBase_iff_forall_coversQuasiClosedOf`, `PaperLib.Set.IsImplicationalBase.sdiff_implicationClass_union`: quasi-closed characterization of valid implicational bases and independent splicing of premise-closure classes.
- `PaperLib.Set.canonicalBase`, `PaperLib.Set.isImplicationalBase_canonicalBase`, `PaperLib.Set.ncard_canonicalBase`, `PaperLib.Set.IsImplicationalBase.exists_premise_subset_of_isPseudoClosed`, `PaperLib.Set.IsImplicationalBase.ncard_isPseudoClosed_le`, `PaperLib.Set.isMinimumBase_canonicalBase`, `PaperLib.Set.IsLeftOptimumBase.exists_min_premise_of_isPseudoClosed`: canonical Duquenne–Guigues base minimality and left-optimum premise minimality.
- `PaperLib.Set.exists_isLeftOptimumBase`, `PaperLib.Set.exists_isRightOptimumBase`, `PaperLib.Set.exists_isOptimumBase`, `PaperLib.Set.isOptimumBase_iff_isLeftOptimumBase_and_isRightOptimumBase`, `PaperLib.Set.IsLeftOptimumBase.isMinimumBase_of_empty_mem`, `PaperLib.Set.IsOptimumBase.isMinimumBase_of_empty_mem`, `PaperLib.Set.IsOptimumBase.isOptimumEquivClass`, `PaperLib.Set.isOptimumBase_iff_forall_isOptimumEquivClass`, `PaperLib.Set.isOptimumBase_iff_forall_implicationClass_le`: left–right and equivalence-class optimality decompositions and empty-set guarded cardinality minimality.
- `PaperLib.Set.exists_isOptimumBase_not_isMinimumBase_of_empty_notMem_fin2`, `PaperLib.Set.exists_convexGeometry_emptyImp_isOptimumBase_not_isMinimumBase_fin2`: `Fin 2` counterexamples establishing sharpness of `∅ ∈ C` and `⟨∅, ∅⟩ ∉ Γ`.

**Sources**: [Wild 2016](https://doi.org/10.1016/j.tcs.2016.03.018), *The joy of implications, aka pure Horn formulas: Mainly a survey*; [Caspard & Monjardet 2003](https://doi.org/10.1016/s0166-218x(02)00209-3), *The lattices of closure systems, closure operators, and implicational systems on a finite set: a survey*; [Maier 1983](https://openalex.org/W146964180), *The Theory of Relational Databases*; [Kuznetsov & Obiedkov 2007](https://doi.org/10.1016/j.dam.2007.04.014), *Some decision and counting problems of the Duquenne–Guigues basis of implications*; [Wild 1994](https://doi.org/10.1006/aima.1994.1069), *A Theory of Finite Closure Spaces Based on Implications*; [Bichoupan 2023](https://doi.org/10.48550/arxiv.2304.06837), *Independence of Essential Sets in Finite Implication Bases*


### Moore Families, Algebraic Closure Operators, and Exchange Closures

`PaperLib.Order.Closure.MooreAlgebraic.MooreAlgebraicClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Closure/MooreAlgebraic/MooreAlgebraicClosure.lean) · 81 public theorems · 14 definitions · 1,305 lines

This file develops the order-theoretic foundations of Moore families, algebraic (finitary) closure operators, the Birkhoff–Frink representation theorem for algebraic lattices, and Steinitz–MacLane exchange closure operators with finite and transfinite basis equicardinality.

**Main results**

- `PaperLib.OrderTheory.ClosureModular.IsMooreFamily`, `PaperLib.OrderTheory.ClosureModular.MooreFamily`, `PaperLib.OrderTheory.ClosureModular.closureOperator_le_iff`, and `PaperLib.OrderTheory.ClosureModular.closureOpEquivMooreFamily`: the dual order isomorphism between closure operators on a complete lattice `α` and Moore families in `α`, together with the `CompleteLattice` structure on `c.Closeds` via `c.gi`.
- `PaperLib.OrderTheory.ClosureModular.IsAlgebraicClosureOp`, `PaperLib.OrderTheory.ClosureModular.isAlgebraicClosureOp_iff_map_sSup`, `PaperLib.OrderTheory.ClosureModular.isAlgebraicClosureOp_iff_dirSupClosed_isClosed`, and `PaperLib.OrderTheory.ClosureModular.isAlgebraicClosureOp_set_iff_finitary`: Scott-continuity, directed-supremum closure, and finitary characterizations of algebraic closure operators.
- `PaperLib.OrderTheory.ClosureModular.isCompactlyGenerated_closeds_of_isAlgebraic`, `PaperLib.OrderTheory.ClosureModular.birkhoffFrinkOrderIso`, and `PaperLib.OrderTheory.ClosureModular.birkhoffFrink_representation`: the Birkhoff–Frink theorem characterizing algebraic (compactly generated) complete lattices as lattices of closed sets of algebraic closure operators.
- `PaperLib.OrderTheory.ClosureModular.HasExchangeProperty`, `PaperLib.OrderTheory.ClosureModular.IsClosureIndep`, `PaperLib.OrderTheory.ClosureModular.IsClosureSpanning`, `PaperLib.OrderTheory.ClosureModular.IsClosureBasis`, `PaperLib.OrderTheory.ClosureModular.steinitz_card_le`, `PaperLib.OrderTheory.ClosureModular.exists_isClosureBasis_superset`, and `PaperLib.OrderTheory.ClosureModular.mk_eq_of_isClosureBasis`: the Steinitz exchange lemma, existence of bases extending any independent set, and cardinal equicardinality of bases.
- Non-vacuity and sharpness witnesses separating algebraic, non-algebraic, exchange, and non-exchange closure operators.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Defines Moore families and their dual order equivalence with closure operators, algebraic closure operators and compact ideals, the Birkhoff-Frink representation isomorphism, and Steinitz-MacLane exchange closures with independent/spanning sets and bases. (12 declarations; Birkhoff 1940; Birkhoff & Frink 1948; Mac Lane 1938; Burris & Sankappanavar 1981)
- *theorem, exact match* — Proves the Moore-family/closure-operator correspondence and the Birkhoff-Frink representation theorem identifying compactly generated complete lattices with closed-set lattices of algebraic closure operators. (7 declarations; Birkhoff & Frink 1948; Burris & Sankappanavar 1981; Grätzer 2011)
- *theorem, exact match* — Proves the Steinitz-MacLane exchange lemma, existence of bases for algebraic exchange closures via Zorn's lemma, and finite and transfinite cardinal invariance of bases. (8 declarations; Mac Lane 1938; Birkhoff 1940; Grätzer 2011)

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Birkhoff & Frink 1948](https://doi.org/10.1090/s0002-9947-1948-0027263-2), *Representations of lattices by sets*; [Mac Lane 1938](https://doi.org/10.1215/s0012-7094-38-00438-7), *A lattice formulation for transcendence degrees and p-bases*


### Pawlak Approximation Spaces, Product Indiscernibility, and Three-Valued Rough Membership

`PaperLib.Order.Closure.RoughSet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Closure/RoughSet/Basic.lean) · 149 public theorems · 16 definitions · 1,388 lines

This module develops reusable order-theoretic and set-theoretic foundations for **Pawlak rough set theory** (Pawlak 1982) and **$n$-ary product approximation spaces** (Sheeja 2021) directly on Mathlib's canonical equivalence-relation carrier `Setoid U`:

1. **Pawlak approximations, boundary, and crisp sets (`PaperLib.Setoid.lowerApprox`, `PaperLib.Setoid.upperApprox`, `PaperLib.Setoid.roughBoundary`, `PaperLib.Setoid.IsCrisp`)**: equivalence-class characterizations via `PaperLib.Setoid.equivClass`, sandwiching, monotonicity, De Morgan duality, preservation of arbitrary intersections/unions, one-way dual inclusions with strict-inequality witnesses on `Bool`, $\mathbf{S5}$ idempotence and cross-absorption, the five-way `List.TFAE` characterization and complete Boolean closure of `PaperLib.Setoid.IsCrisp`, bundled `ClosureOperator` instances on `Set U` and `(Set U)ᵒᵈ`, and refinement/coarsening laws across the `Setoid U` complete lattice.
2. **Three-valued rough membership (`PaperLib.Setoid.roughMembership`, `PaperLib.Setoid.quotientRoughMembership`)**: level-set characterizations into `Fin 3`, indiscernibility invariance and descent to `Quotient s → Fin 3`, rough-equality classification, sharp lattice inequalities (with `Bool` strictness witnesses and exact equality when one operand is crisp), Kleene reversal via `Fin.rev`, and bi-Heyting pseudocomplement/supplement modalities on `Fin 3`.
3. **Product approximation spaces and quotient tuple relations (`PaperLib.Setoid.piSetoid`, `PaperLib.Setoid.powSetoid`, `PaperLib.Setoid.quotientLowerRel`, `PaperLib.Setoid.quotientUpperRel`)**: unconditional Cartesian box factorization for arbitrary indexed products and `Fin n → U`, `Finset.univ.inf` rough-membership factorization on boxes, crispness of nonempty boxes, and pullback/equality characterizations of quotient $n$-ary relations on `Fin n → Quotient s`.
4. **Two-point splitting realization (`PaperLib.Setoid.fstSetoid`, `PaperLib.Setoid.roughPairLift`)**: simultaneous realization of every nested pair `R₁ ⊆ R₂` of $n$-ary relations (`[NeZero n]`) as the lower and upper approximations of a single lifted relation on `Fin n → U × Bool`, together with the `n = 0` vacuous-quantification sharpness counterexample on `![]`.

**Main definitions**

- `PaperLib.Setoid.equivClass`, `PaperLib.Setoid.lowerApprox`, `PaperLib.Setoid.upperApprox`, `PaperLib.Setoid.roughBoundary`, `PaperLib.Setoid.IsCrisp`
- `PaperLib.Setoid.upperClosureOperator`, `PaperLib.Setoid.lowerInteriorOperator`
- `PaperLib.Setoid.roughMembership`, `PaperLib.Setoid.quotientRoughMembership`
- `PaperLib.Setoid.piSetoid`, `PaperLib.Setoid.powSetoid`, `PaperLib.Setoid.quotientLowerRel`, `PaperLib.Setoid.quotientUpperRel`
- `PaperLib.Setoid.fstSetoid`, `PaperLib.Setoid.fstSetoidQuotientEquiv`, `PaperLib.Setoid.roughPairLift`

**Main results**

- `PaperLib.Setoid.isCrisp_tfae`
- `PaperLib.Setoid.roughMembership_eq_iff`, `PaperLib.Setoid.roughMembership_compl`
- `PaperLib.Setoid.powSetoid_lowerApprox_pi_univ`, `PaperLib.Setoid.powSetoid_upperApprox_pi_univ`
- `PaperLib.Setoid.mem_upperApprox_roughPairLift_iff`, `PaperLib.Setoid.mem_lowerApprox_roughPairLift_iff`, `PaperLib.Setoid.vecEmpty_mem_lowerApprox_roughPairLift_zero`

**Sources**: [Pawlak 1982](https://doi.org/10.1007/bf01001956), *Rough sets*


### Relational Rough Set Approximation Operators

`PaperLib.Order.Closure.RoughSet.RelationalApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Closure/RoughSet/RelationalApprox.lean) · 64 public theorems · 5 definitions · 537 lines

This module develops generalized rough set approximation operators induced by an arbitrary binary relation `R : W → W → Prop` on a universe `W : Type*`, following Yao's relational rough set framework and extending Pawlak's equivalence-based operators in `PaperLib.Order.Closure.RoughSet.Basic`:

1. **Relational operators (`PaperLib.RoughSet.afterSet`, `PaperLib.RoughSet.lowerApprox`, `PaperLib.RoughSet.upperApprox`, `PaperLib.RoughSet.roughBoundary`)**: successor (after-)sets $R_s(x) = \{y \mid R\,x\,y\}$, relational lower and upper approximations, boundary regions, and after-set membership characterizations.
2. **Algebra for arbitrary binary relations**: De Morgan complement duality, empty/universe evaluations (with explicit seriality/totality hypotheses where required), monotonicity, exact distributivity over binary and arbitrary intersections/unions, and one-way dual inclusions.
3. **Structured relations (`Std.Refl`, `IsTrans`, `Std.Symm`)**: contractivity, extensivity, transitivity inclusions, **S4** idempotence for preorders, **B** cross-inclusions under symmetry, **5** cross-absorptions under symmetry and transitivity, and **S5** equations for equivalence relations.
4. **Bridge to Pawlak `Setoid` spaces and definable categories (`PaperLib.RoughSet.IsCategory`)**: exact identification with `PaperLib.Setoid.lowerApprox`, `PaperLib.Setoid.upperApprox`, and `PaperLib.Setoid.roughBoundary`, equivalence between equivalence-class unions (`PaperLib.RoughSet.IsCategory`) and `PaperLib.Setoid.IsCrisp`, fixed-point characterizations, and Boolean closure properties.
5. **Preorder separation witness (`PaperLib.RoughSet.finTwo_le_separation`)**: explicit proof on `Fin 2` ordered by `≤` that a reflexive, transitive, non-symmetric relation can violate `upperApprox R (lowerApprox R {1}) = lowerApprox R {1}`.

**Main definitions**

- `PaperLib.RoughSet.afterSet`, `PaperLib.RoughSet.lowerApprox`, `PaperLib.RoughSet.upperApprox`, `PaperLib.RoughSet.roughBoundary`, `PaperLib.RoughSet.IsCategory`

**Main results**

- `PaperLib.RoughSet.upperApprox_eq_compl_lowerApprox_compl`, `PaperLib.RoughSet.lowerApprox_eq_compl_upperApprox_compl`, `PaperLib.RoughSet.lowerApprox_compl`, `PaperLib.RoughSet.upperApprox_compl`, `PaperLib.RoughSet.lowerApprox_inter`, `PaperLib.RoughSet.upperApprox_union`
- `PaperLib.RoughSet.lowerApprox_subset`, `PaperLib.RoughSet.subset_upperApprox`, `PaperLib.RoughSet.lowerApprox_lowerApprox`, `PaperLib.RoughSet.upperApprox_upperApprox`, `PaperLib.RoughSet.subset_lowerApprox_upperApprox`, `PaperLib.RoughSet.upperApprox_lowerApprox_subset`, `PaperLib.RoughSet.upperApprox_lowerApprox`, `PaperLib.RoughSet.lowerApprox_upperApprox`
- `PaperLib.RoughSet.lowerApprox_setoid_eq`, `PaperLib.RoughSet.upperApprox_setoid_eq`, `PaperLib.RoughSet.roughBoundary_setoid_eq`, `PaperLib.RoughSet.isCategory_iff_isCrisp`
- `PaperLib.RoughSet.finTwo_le_separation`

**Sources**: [Pawlak 1982](https://doi.org/10.1007/bf01001956), *Rough sets*; [Yao 1996](https://doi.org/10.1016/s0888-613x(96)00071-0), *Two views of the theory of rough sets in finite universes*


### Rough Approximations of Classical Semiconcepts

`PaperLib.Order.Closure.RoughSet.RoughSemiconcept` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Closure/RoughSet/RoughSemiconcept.lean) · 57 public theorems · 6 definitions · 874 lines

This module develops Pawlak rough set approximations for classical Wille semiconcepts `_root_.Concept.Semiconcept G M I` over a formal context `I : G → M → Prop`:

1. **Context indiscernibility spaces (`PaperLib.Concept.objIndiscernibility`, `PaperLib.Concept.propIndiscernibility`)**: equivalence relations on objects `G` and attributes `M` identifying elements with identical incidence profiles (equivalently, equal singleton polars), together with `PaperLib.RoughSet.IsCategory` and approximation fixed-point theorems for `upperPolar` and `lowerPolar`.
2. **Definable semiconcepts (`PaperLib.Concept.Semiconcept.IsDefinable`)**: semiconcepts whose extent and intent are unions of object and attribute indiscernibility classes, embedding of formal concepts (`PaperLib.Concept.toSemiconcept_isDefinable`), and single-component criteria for left (`s ⊓ s = s`) and right (`s ⊔ s = s`) semiconcepts.
3. **Rough lower and upper semiconcept approximations (`PaperLib.Concept.Semiconcept.roughLower`, `PaperLib.Concept.Semiconcept.roughUpper`)**: piecewise construction via `complexOpI`, `dualI`, `dualC`, and `complexOpC` from `Order.DoubleBooleanAlgebra.complexOperators`, concept-fixpoint equations, relational operator identities for all left and right semiconcepts, and explicit extent/intent formulas.
4. **Algebraic and order-theoretic properties**: definability of rough approximations, fixpoint characterization on definable semiconcepts, idempotence, Wille quasi-order sandwiching `roughLower I s ⊑ s` and `s ⊑ roughUpper I s`, extent/intent approximation inclusions, set-complement inclusions, and double-Boolean negation/opposition dualities.

**Main definitions**

- `PaperLib.Concept.objIndiscernibility`, `PaperLib.Concept.propIndiscernibility`
- `PaperLib.Concept.Semiconcept.IsDefinable`
- `PaperLib.Concept.Semiconcept.roughLower`, `PaperLib.Concept.Semiconcept.roughUpper`

**Main results**

- `PaperLib.Concept.objIndiscernibility_iff_upperPolar_eq`, `PaperLib.Concept.propIndiscernibility_iff_lowerPolar_eq`, `PaperLib.Concept.isCategory_upperPolar`, `PaperLib.Concept.isCategory_lowerPolar`
- `PaperLib.Concept.toSemiconcept_isDefinable`, `PaperLib.Concept.Semiconcept.isDefinable_iff_isCategory_extent_of_inf_self`, `PaperLib.Concept.Semiconcept.isDefinable_iff_isCategory_intent_of_sup_self`
- `PaperLib.Concept.Semiconcept.roughLower_of_isConcept`, `PaperLib.Concept.Semiconcept.roughUpper_of_isConcept`, `PaperLib.Concept.Semiconcept.roughLower_eq_complexOpI_of_inf_self`, `PaperLib.Concept.Semiconcept.roughUpper_eq_dualI_of_inf_self`, `PaperLib.Concept.Semiconcept.roughLower_eq_dualC_of_sup_self`, `PaperLib.Concept.Semiconcept.roughUpper_eq_complexOpC_of_sup_self`
- `PaperLib.Concept.Semiconcept.isDefinable_roughLower`, `PaperLib.Concept.Semiconcept.isDefinable_roughUpper`, `PaperLib.Concept.Semiconcept.roughLower_eq_self_of_isDefinable`, `PaperLib.Concept.Semiconcept.roughUpper_eq_self_of_isDefinable`, `PaperLib.Concept.Semiconcept.roughLower_roughLower`, `PaperLib.Concept.Semiconcept.roughUpper_roughUpper`, `PaperLib.Concept.Semiconcept.roughLower_dbaLE`, `PaperLib.Concept.Semiconcept.dbaLE_roughUpper`, `PaperLib.Concept.Semiconcept.roughLower_extent_subset_lowerApprox`, `PaperLib.Concept.Semiconcept.upperApprox_intent_subset_roughLower_intent`, `PaperLib.Concept.Semiconcept.lowerApprox_extent_subset_roughUpper_extent`, `PaperLib.Concept.Semiconcept.roughUpper_intent_subset_upperApprox`

**Sources**: [Kent 1994](https://doi.org/10.1007/978-1-4471-3238-7_30), *Rough Concept Analysis*; [Vormbrock 2006](https://openalex.org/W2742670252), *The Structure of Double Boolean Algebras*; [Balbiani 2012](https://doi.org/10.1016/j.jal.2012.04.003), *Deciding the word problem in pure double Boolean algebras*; [Wille 2009](https://doi.org/10.1007/978-3-642-01815-2_23), *RESTRUCTURING LATTICE THEORY: AN APPROACH BASED ON HIERARCHIES OF CONCEPTS*; [Pawlak 1982](https://doi.org/10.1007/bf01001956), *Rough sets*


