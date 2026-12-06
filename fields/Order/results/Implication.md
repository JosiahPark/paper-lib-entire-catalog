# Implication

Area `PaperLib.Order.Implication` of DeepMind's PaperLib: 1 modules, 77 public theorems, 14 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 77 | Closure Families, Implicational Closure Operators, and Union-Irreducible Generation |

### Closure Families, Implicational Closure Operators, and Union-Irreducible Generation

`PaperLib.Order.Implication.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Implication/Basic.lean) · 77 public theorems · 14 definitions · 921 lines

This module develops set-family complementation (`Set.complFamily`), binary closure families (`Set.IsClosureFamily`), compatibility with canonical closure systems (`PaperLib.Set.IsClosureSystem` from `PaperLib.Order.Closure.ImplicationalBase.ClosureSystem`) including equivalence on finite carriers and dual complete lattice structures, formal implications $X \to y$ (`Order.Implication`) with their embedding into set-valued implications (`Order.Implication.toSetImplication`, `PaperLib.Set.IsImplicationalBase`, `PaperLib.Set.forwardChain` from `PaperLib.Order.Closure.ImplicationalBase.Defs`), implicational closure operators (`Order.implicationClosure`, `Order.implicationClosedFamily`), the Alexandroff singleton-premise representation of union closures (`Order.unionClosure`, `Order.singletonImplications`, `Order.mem_unionClosure_iff_subset_and_isImplicationClosed`), and union-irreducible generation of union-closed set families on finite carriers (`Order.IsUnionIrred`, `Order.eq_sUnion_isUnionIrred_of_mem`), together with infinite-carrier sharpness counterexamples on `ℕ`.

**Main declarations**

- `Set.complFamily`, `Set.mem_complFamily_iff`, `Set.complFamily_complFamily`, `Set.complFamily_inj`, `Set.complFamilyOrderIso`: involutive set-family complementation and the inclusion-reversing order isomorphism `ℱ ≃o (complFamily ℱ)ᵒᵈ`.
- `Set.IsClosureFamily`, `PaperLib.Set.IsClosureSystem.isClosureFamily`, `Set.isClosureFamily_iff_isClosureSystem`, `PaperLib.Set.IsClosureSystem.sUnion_mem_complFamily`, `PaperLib.Set.IsClosureSystem.completeLattice`, `PaperLib.Set.IsClosureSystem.complCompleteLattice`, `Set.exists_isClosureFamily_not_isClosureSystem_nat`: binary closure families, equivalence with `PaperLib.Set.IsClosureSystem` under `[Finite α]`, complete lattice and dual complete lattice structures, and infinite-carrier separation on `ℕ`.
- `Order.Implication`, `Order.Implication.Respects`, `Order.Implication.toSetImplication`, `Order.Implication.respects_iff_satisfiedBy`, `Order.IsImplicationClosed`, `Order.isImplicationClosed_iff_satisfiesBase`, `Order.implicationClosure`, `Order.implicationClosedFamily`, `Order.isClosureSystem_implicationClosedFamily`, `Order.isClosureFamily_implicationClosedFamily`, `Order.implicationClosedFamily_eq_baseClosedSets`, `Order.isImplicationalBase_implicationClosedFamily`, `Order.implicationClosure_eq_convexityHull`, `Order.implicationClosure_eq_forwardChain`: formal implications $X \to y$, embedding into `PaperLib.Set.Implication α`, `Σ`-closed sets, the bundled `ClosureOperator (Set α)` sending $S$ to $S^\Sigma$, and its closed-set range $\mathcal{F}_\Sigma$.
- `Order.unionClosure`, `Order.inter_mem_unionClosure`, `Order.singletonImplications`, `Order.mem_singletonImplications_self`, `Order.mem_singletonImplications_trans`, `Order.mem_unionClosure_iff_subset_and_isImplicationClosed`, `Order.exists_subset_and_isImplicationClosed_not_mem_unionClosure_nat`: union closures, preservation of binary intersections, singleton-premise implications $\Sigma_d(\mathcal{F})$, exact representation of $\mathcal{U}(\mathcal{F})$ on finite carriers, and infinite-carrier sharpness on `ℕ`.
- `Order.IsUnionIrred`, `Order.eq_sUnion_isUnionIrred_of_mem`, `Order.unionClosure_setOf_isUnionIrred`, `Order.exists_mem_ne_sUnion_isUnionIrred_nat`: union-irreducible elements and generation of union-closed families on finite carriers, with infinite-carrier sharpness on `ℕ`.

**Sources**: [Birkhoff 1940](https://doi.org/10.1090/coll/025), *Lattice Theory*; [Caspard & Monjardet 2003](https://doi.org/10.1016/s0166-218x(02)00209-3), *The lattices of closure systems, closure operators, and implicational systems on a finite set: a survey*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


