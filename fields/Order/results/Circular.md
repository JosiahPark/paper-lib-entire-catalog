# Circular

Area `PaperLib.Order.Circular` of DeepMind's PaperLib: 9 modules, 498 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BasepointCut` | 57 | Basepoint Cuts of Circular Orders and Classification of Finite Circular Orders |
| `Composition` | 31 | Composite Fiber Orders and Composition of Cyclic Order Morphisms |
| `Coproduct` | 80 | Universal Coproduct Property and Multicyclic Component Decomposition |
| `Defs` | 63 | Huntington--Novák Cyclic Orders, Disjoint Unions, and Linear-to-Cyclic Representations |
| `Lexicographic` | 38 | Lexicographic Cyclic Orders and Fiberwise Extensions |
| `MonotoneCircleMap` | 81 | Circular Arcs, Cyclic Separation, and Monotone Circle Maps |
| `Morphism` | 71 | Morphisms of Totally and Partially Cyclically Ordered Sets |
| `Pancake` | 64 | Pancake Merging and Open-Interval Cutting of Circular Orders |
| `WordRotation` | 13 | Cyclic Word Rotations and Enumeration of Finite Cyclic Orders |

### Basepoint Cuts of Circular Orders and Classification of Finite Circular Orders

`PaperLib.Order.Circular.BasepointCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Circular/BasepointCut.lean) · 57 public theorems · 9 definitions · 589 lines

Cutting a circularly ordered set $\alpha$ at a chosen basepoint $o \in \alpha$ unrolls $\alpha$ clockwise into a linear order in which $o$ is the minimum element and all remaining elements are ordered via strict cyclic betweenness `sbtw o a b`. Conversely, both non-strict cyclic betweenness `btw` and strict cyclic betweenness `sbtw` are reconstructed from the cut linear order by their three-case cyclic disjunctions. Applying the increasing enumeration of a finite linear order to a basepoint cut classifies every finite `CircularOrder` up to `CircleOrderEquiv` as `Fin n` equipped with its canonical circular order.

**Main declarations**

- `Order.Circular.cutLT`, `Order.Circular.cutLE`, `Order.Circular.cutLT_iff`, `Order.Circular.cutLE_iff`: the strict and non-strict basepoint-cut relations on a `CircularOrder` making the basepoint $o$ the minimum element.
- `Order.Circular.BasepointCut`, `Order.Circular.BasepointCut.instLinearOrder`, `Order.Circular.BasepointCut.instOrderBot`, `Order.Circular.BasepointCut.equiv`: wrapper carrier equipping $\alpha$ with the `LinearOrder` and `OrderBot` induced by cutting at $o$.
- `Order.Circular.sbtw_of_cutLT_trans`, `Order.Circular.sbtw_iff_cutLT`, `Order.Circular.btw_iff_cutLE`: bidirectional reconstruction of `sbtw` and `btw` from `cutLT o` and `cutLE o`.
- `Order.Circular.preservesCyclicOrder_of_cutLT_mono`, `Order.Circular.cutLT_mono_of_preservesCyclicOrder`, `Order.Circular.preservesCyclicOrder_iff_strictMono_cut`: characterization of `PreservesCyclicOrder` for injective basepoint-preserving maps via strict monotonicity on cuts.
- `Order.Circular.exists_fin_circleOrderEquiv`, `Order.Circular.exists_fin_equiv_preservesCyclicOrder`: every finite `CircularOrder` is circular-order equivalent to `Fin n` for some $n \in \mathbb{N}$.
- `Order.Circular.fin_sbtw_zero_iff`, `Order.Circular.cutLT_zero_fin_iff`, `Order.Circular.cutLE_zero_fin_iff`, `Order.Circular.strictMono_preservesCyclicOrder_fin`, `Order.Circular.strictMono_of_preservesCyclicOrder_of_map_zero`: comparison between the canonical circular order and standard linear order on `Fin n`.
- `Order.Circular.finFourShift`, `Order.Circular.finFourReflect`: concrete clockwise shift and reflection witnesses on `Fin 4`.

**Literature-linked results**

- *theorem, exact match* — Three-case cyclic reconstruction of btw and sbtw from a basepoint-cut linear order, equivalence of cyclic-order preservation with cut monotonicity, and classification of finite circular orders up to isomorphism as Fin n. (5 declarations; Novák 1982)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Novák 1984](https://doi.org/10.21136/cmj.1984.101955), *Cuts in cyclically ordered sets*; [Novák 1982](https://doi.org/10.21136/cmj.1982.101821), *Cyclically ordered sets*


### Composite Fiber Orders and Composition of Cyclic Order Morphisms

`PaperLib.Order.Circular.Composition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Circular/Composition.lean) · 31 public theorems · 7 definitions · 902 lines

This module constructs the composite lexicographic fiber relation `PaperLib.Order.Circular.compFiberLE` along composable carrier maps $\sigma : C_1 \to C_2$ and $\tau : C_2 \to C_3$, proves that the range of any total cyclic order morphism out of a totally cyclically ordered domain inherits a total cyclic order, and establishes closure of unbundled and bundled total and partial cyclic order morphisms under composition, left and right identity laws, and concrete finite-circle composition examples.

**Main definitions**

- `PaperLib.Order.Circular.compFiberLE`: composite lexicographic fiber `LE` relation on $\{x \in C_1 \mid \tau(\sigma(x)) = d\}$.
- `PaperLib.Order.Circular.TotalCyclicOrderHom.compOfPartial`, `PaperLib.Order.Circular.TotalCyclicOrderHom.comp`: bundled composition of total cyclic order morphisms with partial and total cyclic order morphisms.
- `PaperLib.Order.Circular.CyclicOrderHom.comp`: bundled composition of partial cyclic order morphisms via support-restricted composite fiber relations.
- `PaperLib.Order.Circular.collapseFinThreeHom`, `PaperLib.Order.Circular.compCollapseHom`: concrete two-stage non-injective composition example on `Fin 4 → Fin 3 → Fin 3` exercising both disjuncts of `compFiberLE`.

**Main results**

- `PaperLib.Order.Circular.compFiberLE_le_iff`, `PaperLib.Order.Circular.fiberLE_compFiberLE_iff`: fiberwise comparison characterizations of `compFiberLE`.
- `PaperLib.Order.Circular.IsTotalCyclicOrderHom.isTotalCyclicOrder_comap_range`: range total-cyclic-order transfer along a total cyclic order morphism.
- `PaperLib.Order.Circular.IsTotalCyclicOrderHom.compOfPartial`, `PaperLib.Order.Circular.IsTotalCyclicOrderHom.comp`, `PaperLib.Order.Circular.TotalCyclicOrderHom.id_comp`, `PaperLib.Order.Circular.TotalCyclicOrderHom.comp_id`: unbundled composition and left/right identity laws for total cyclic order morphisms.
- `PaperLib.Order.Circular.IsCyclicOrderHom.comp`, `PaperLib.Order.Circular.CyclicOrderHom.id_comp`, `PaperLib.Order.Circular.CyclicOrderHom.comp_id`: unbundled composition and left/right identity laws for partial cyclic order morphisms.
- `PaperLib.Order.Circular.isTotalCyclicOrderHom_compCollapseHom`, `PaperLib.Order.Circular.isCyclicOrderHom_compCollapseHom`, `PaperLib.Order.Circular.fiberLE_compCollapseHom_zero_one`, `PaperLib.Order.Circular.fiberLE_compCollapseHom_one_two`, `PaperLib.Order.Circular.not_fiberLE_compCollapseHom_two_zero`: concrete examples illustrating composite morphisms and both disjuncts of `compFiberLE`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Riehl 2017, *Category theory in context*


### Universal Coproduct Property and Multicyclic Component Decomposition

`PaperLib.Order.Circular.Coproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Circular/Coproduct.lean) · 80 public theorems · 18 definitions · 1,235 lines

This module establishes the universal mapping properties of indexed (`sigmaRel`) and binary (`sumRel`) disjoint unions of totally cyclically ordered sets with respect to morphisms of partially cyclically ordered sets, defines bundled component-preserving multicyclic morphisms `PaperLib.Order.Circular.MulticyclicOrderHom`, proves their canonical decomposition into target component indices and componentwise `TotalCyclicOrderHom`s, and gives concrete finite-circle examples and nonexistence results.

**Main definitions**

- `PaperLib.Order.Circular.sigmaInlFiberLE`, `PaperLib.Order.Circular.sigmaGlueFiberLE`: summand fiber restriction and disjoint-union fiber gluing for indexed families.
- `PaperLib.Order.Circular.CyclicOrderHom.sigmaInl`, `PaperLib.Order.Circular.TotalCyclicOrderHom.sigmaGlue`, `PaperLib.Order.Circular.sigmaCyclicOrderHomEquiv`: summand restriction, gluing, and `CyclicOrderHom (sigmaRel r') r'' ≃ ∀ i : ι, TotalCyclicOrderHom (r' i) r''`.
- `PaperLib.Order.Circular.sumInlFiberLE`, `PaperLib.Order.Circular.sumInrFiberLE`, `PaperLib.Order.Circular.sumGlueFiberLE`: binary summand fiber restrictions and glued fiber relation.
- `PaperLib.Order.Circular.CyclicOrderHom.sumInl`, `PaperLib.Order.Circular.CyclicOrderHom.sumInr`, `PaperLib.Order.Circular.TotalCyclicOrderHom.sumGlue`, `PaperLib.Order.Circular.sumCyclicOrderHomEquiv`: binary coproduct restriction, gluing, and `CyclicOrderHom (sumRel r'₁ r'₂) r'' ≃ TotalCyclicOrderHom r'₁ r'' × TotalCyclicOrderHom r'₂ r''`.
- `PaperLib.Order.Circular.MulticyclicOrderHom`, `PaperLib.Order.Circular.MulticyclicOrderHom.component`, `PaperLib.Order.Circular.MulticyclicOrderHom.ofComponents`, `PaperLib.Order.Circular.multicyclicOrderHomEquiv`: bundled component-preserving multicyclic morphisms and their canonical equivalence with `∀ i : ι, Σ j : κ, TotalCyclicOrderHom (r' i) (r'' j)`.
- `PaperLib.Order.Circular.multicyclicCollapseArcHom`: concrete two-component multicyclic morphism over `Bool` applying `collapseArcMap`.

**Main results**

- `PaperLib.Order.Circular.comapRel_sigmaMk_sigmaRel`, `PaperLib.Order.Circular.eq_fst_of_isTotalCyclicOrder_comap_sigmaRel`: summand pullback and single-summand support for totally cyclically ordered subsets of `sigmaRel r'`.
- `PaperLib.Order.Circular.IsCyclicOrderHom.sigmaInl`, `PaperLib.Order.Circular.IsTotalCyclicOrderHom.sigmaGlue`: indexed summand restriction and gluing of cyclic order morphisms.
- `PaperLib.Order.Circular.IsCyclicOrderHom.sumInl`, `PaperLib.Order.Circular.IsCyclicOrderHom.sumInr`, `PaperLib.Order.Circular.IsTotalCyclicOrderHom.sumGlue`: binary summand restrictions and gluing of cyclic order morphisms.
- `PaperLib.Order.Circular.MulticyclicOrderHom.isTotalCyclicOrderHom_component`, `PaperLib.Order.Circular.MulticyclicOrderHom.isCyclicOrderHom_ofComponents`: component extraction and assembly for multicyclic order morphisms.
- `PaperLib.Order.Circular.isCyclicOrderHom_multicyclicCollapseArcHom`, `PaperLib.Order.Circular.not_exists_multicyclicOrderHom_finFourReflect`, `PaperLib.Order.Circular.not_exists_multicyclicOrderHom_bool_finFourReflect`, `PaperLib.Order.Circular.nontrivial_multicyclicOrderHom_finFour`: concrete existence, nonexistence, and nontriviality results for `MulticyclicOrderHom` over `Fin 4` and `Fin 3`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Riehl 2017, *Category theory in context*


### Huntington--Novák Cyclic Orders, Disjoint Unions, and Linear-to-Cyclic Representations

`PaperLib.Order.Circular.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Circular/Defs.lean) · 63 public theorems · 7 definitions · 685 lines

This module develops Huntington--Novák reflexive partial and total cyclic orders on arbitrary types, their canonical equivalence with Mathlib's `CircularOrder`, maximality and small-cardinality uniqueness of total cyclic orders, induced circular order structures on subtypes, injective pullbacks and binary and indexed disjoint unions of partial cyclic orders, the ternary cyclic relation represented by a binary relation, and concrete finite-circle witnesses.

**Main declarations**

- `Order.Circular.IsPartialCyclicOrder`, `Order.Circular.IsPartialCyclicOrder.rev`, `Order.Circular.IsTotalCyclicOrder`, `Order.Circular.IsTotalCyclicOrder.rev`: Huntington--Novák axioms for reflexive ternary partial and total cyclic orders and their orientation reversals.
- `Order.Circular.btw_isTotalCyclicOrder`, `Order.Circular.IsTotalCyclicOrder.toCircularOrder`, `Order.Circular.IsTotalCyclicOrder.eq_of_imp`, `Order.Circular.isTotalCyclicOrder_true_of_natCard_le_two`: bidirectional equivalence between `IsTotalCyclicOrder` and `CircularOrder`, maximality under implication, and uniqueness on types of cardinality at most $2$.
- `Order.Circular.instSubtypeBtw`, `Order.Circular.instSubtypeSBtw`, `Order.Circular.instSubtypeCircularPreorder`, `Order.Circular.instSubtypeCircularPartialOrder`, `Order.Circular.instSubtypeCircularOrder`: scoped circular order hierarchy instances on subtypes.
- `Order.Circular.comapRel`, `Order.Circular.sumRel`, `Order.Circular.sigmaRel`: injective pullbacks and binary and indexed disjoint unions of ternary cyclic relations.
- `Order.Circular.linearToCyclicRel`, `Order.Circular.linearToCyclicRel_isTotalCyclicOrder`: ternary cyclic relation represented by a binary relation $\le$ and proof that it forms a total cyclic order on any linear order.

**Literature-linked results**

- *theorem, close match* — Maximality of total cyclic orders, uniqueness on sets of size ≤ 2, closure of partial cyclic orders under injective pullbacks and disjoint unions, and totality of linearly represented cyclic orders. (6 declarations; Megiddo 1976)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Huntington 1916](https://doi.org/10.1073/pnas.2.11.630), *A Set of Independent Postulates for Cyclic Order*; [Novák 1982](https://doi.org/10.21136/cmj.1982.101821), *Cyclically ordered sets*; [Megiddo 1976](https://doi.org/10.1090/s0002-9904-1976-14020-7), *Partial and complete cyclic orders*


### Lexicographic Cyclic Orders and Fiberwise Extensions

`PaperLib.Order.Circular.Lexicographic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Circular/Lexicographic.lean) · 38 public theorems · 7 definitions · 772 lines

This module develops fiberwise ordering relations along an arbitrary map $\sigma : C' \to C''$, the lexicographic cyclic relation $\mathrm{Lex}(\sigma, r'', \{\le_c\})$ splicing fiber binary relations into a base ternary relation, preservation of Huntington--Novák partial and total cyclic orders under lexicographic extension, reconstruction of circular betweenness from basepoint cuts via linearly represented cyclic relations, specializations to injective maps and one-point targets, and concrete finite-fiber witnesses.

**Main declarations**

- `Order.Circular.fiberLE`, `Order.Circular.fiberLE_iff_of_map_eq`, `Order.Circular.fiberLE_refl`, `Order.Circular.fiberLE_trans`, `Order.Circular.fiberLE_antisymm`, `Order.Circular.fiberLE_total`: fiberwise binary comparison along $\sigma : C' \to C''$ and its preorder, partial-order, and linear-order properties.
- `Order.Circular.lexTwoFiberClause`, `Order.Circular.lexOneFiberClause`, `Order.Circular.lexCyclicOrder`: two-fiber and single-fiber clauses and the lexicographic cyclic relation $\mathrm{Lex}(\sigma, r'', \{\le_c\})$.
- `Order.Circular.IsPartialCyclicOrder.lex`, `Order.Circular.IsTotalCyclicOrder.lex`: preservation of partial cyclic orders under partially ordered fibers and total cyclic orders under linearly ordered fibers.
- `Order.Circular.linearToCyclicRel_basepointCut_iff_btw`, `Order.Circular.lexCyclicOrder_of_injective_of_refl`, `Order.Circular.lexCyclicOrder_of_injective`, `Order.Circular.unitFiberLinearOrder`, `Order.Circular.lexCyclicOrder_unit_eq_linearToCyclicRel`: basepoint-cut reconstruction, injective pullback specialization under reflexive or preordered fibers, and one-point target specialization recovering `linearToCyclicRel`.
- `Order.Circular.prodFstFiberLinearOrder`, `Order.Circular.isTotalCyclicOrder_lex_finThree_bool`: concrete non-injective two-point fiber extension on `Fin 3 × Bool → Fin 3` and positive/negative witnesses for `fiberLE` and `lexCyclicOrder`.

**Literature-linked results**

- *theorem, exact match* — Lexicographic extension preserves partial and total cyclic orders and generalizes the linear-to-cyclic construction over a one-point base. (4 declarations; Novák 1982)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Novák 1982](https://doi.org/10.21136/cmj.1982.101821), *Cyclically ordered sets*


### Circular Arcs, Cyclic Separation, and Monotone Circle Maps

`PaperLib.Order.Circular.MonotoneCircleMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Circular/MonotoneCircleMap.lean) · 81 public theorems · 20 definitions · 679 lines

This module develops closed circular arcs, cyclic separation pairs, cyclic-order-preserving maps, circular order equivalences, and monotone circle maps (cyclic-order-preserving maps whose point fibers are carriers of closed circular arcs), establishing reflection of strict cyclic betweenness across fiber arcs and concrete finite-circle witnesses.

**Main declarations**

- `Order.Circular.ClosedArc`, `Order.Circular.ClosedArc.IsProper`, `Order.Circular.ClosedArc.singleton`, `Order.Circular.ClosedArc.carrier`, `Order.Circular.ClosedArc.interiorSet`: closed circular arcs (including singleton arcs), proper arcs, carriers, and open interiors.
- `Order.Circular.AreCyclicallySeparated`: cyclic separation of point pairs $(a, c)$ and $(b, d)$ into opposite open circular arcs.
- `Order.Circular.PreservesCyclicOrder`, `Order.Circular.CircleOrderEquiv`: cyclic-order-preserving maps and orientation-preserving circular order equivalences.
- `Order.Circular.IsMonotoneCircleMap`, `Order.Circular.MonotoneCircleMap`, `Order.Circular.MonotoneCircleMap.fiberArc`: unbundled and bundled monotone circle maps with closed-arc fibers.
- `Order.Circular.MonotoneCircleMap.sbtw_of_sbtw_of_mem_fiberArc`, `Order.Circular.MonotoneCircleMap.preservesCyclicOrder_of_exists_sbtw_fiberArc`: reflection of strict cyclic betweenness across fiber arcs and the family fiber-arc criterion for cyclic-order preservation.
- `Order.Circular.decidableBtwFin`, `Order.Circular.decidableSbtwFin`, `Order.Circular.collapseArcMap`: decidability helpers on `Fin n` and a concrete non-injective monotone circle map from `Fin 4` to `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Disjoint closed-arc fiber decomposition and reflection of strict cyclic betweenness across fibers of a monotone circle map. (5 declarations; Ghys 2001)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Glass 1999](https://doi.org/10.1142/3811), *Partially Ordered Groups*; [Ghys 2001](https://doi.org/10.5169/seals-65441), *Groups acting on the circle*


### Morphisms of Totally and Partially Cyclically Ordered Sets

`PaperLib.Order.Circular.Morphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Circular/Morphism.lean) · 71 public theorems · 19 definitions · 989 lines

This module develops unbundled and bundled morphisms of totally and partially cyclically ordered sets, basic functoriality (identity, restriction, congruence, and fiber-relation uniqueness), injective source and target characterizations, bridges to cyclic-order-preserving maps, circular order equivalences, and monotone circle maps, and concrete finite-circle witnesses.

**Main declarations**

- `Order.Circular.IsTotalCyclicOrderHom`, `Order.Circular.TotalCyclicOrderHom`: unbundled and bundled morphisms from $(C', r')$ to $(C'', r'')$ equipping the fibers of $\sigma : C' \to C''$ with linear orders reconstructing $r'$ via `lexCyclicOrder`.
- `Order.Circular.restrictFiberLE`, `Order.Circular.supportedFiberLE`, `Order.Circular.IsCyclicOrderHom`, `Order.Circular.CyclicOrderHom`: restricted and support-restricted fiber relations and unbundled and bundled morphisms of partially cyclically ordered sets.
- `Order.Circular.idFiberLE`, `Order.Circular.IsTotalCyclicOrderHom.id`, `Order.Circular.IsCyclicOrderHom.id`, `Order.Circular.IsTotalCyclicOrderHom.restrict`, `Order.Circular.isCyclicOrderHom_iff_isTotalCyclicOrderHom`, `Order.Circular.IsCyclicOrderHom.leFib_eq_of_restrict_eq`: identity morphisms, subset restrictions, total-domain equivalence, and global uniqueness of fiber relations.
- `Order.Circular.exists_isTotalCyclicOrderHom_of_injective_iff`, `Order.Circular.postcompFiberLE`, `Order.Circular.precompTargetFiberLE`, `Order.Circular.postcompTotalCyclicOrderHomEquiv`, `Order.Circular.TotalCyclicOrderHom.postcomp`, `Order.Circular.postcompBundledTotalCyclicOrderHomEquiv`: injective-source characterization and injective-target fiber-transport equivalences.
- `Order.Circular.IsTotalCyclicOrderHom.preservesCyclicOrder`, `Order.Circular.IsTotalCyclicOrderHom.circleOrderEquivOfBijective`, `Order.Circular.monotoneCircleMapFiberLE`, `Order.Circular.MonotoneCircleMap.isTotalCyclicOrderHom`, `Order.Circular.MonotoneCircleMap.toTotalCyclicOrderHom`: bidirectional bridges between total cyclic order morphisms and circle maps.

**Literature-linked results**

- *theorem, close match* — Global uniqueness of fiber orders, characterization of injective cyclic morphisms, cyclic-order preservation, and canonical conversion of monotone circle maps into total cyclic order morphisms. (7 declarations; Novák 1982)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Riehl 2017, *Category theory in context*; [Novák 1982](https://doi.org/10.21136/cmj.1982.101821), *Cyclically ordered sets*


### Pancake Merging and Open-Interval Cutting of Circular Orders

`PaperLib.Order.Circular.Pancake` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Circular/Pancake.lean) · 64 public theorems · 17 definitions · 1,038 lines

Puncturing two circularly ordered sets $C_1$ and $C_2$ at chosen basepoints $x \in C_1$ and $y \in C_2$ and concatenating their basepoint-cut linear orders defines the *pancake merge* `PaperLib.Order.Circular.PancakeMerge C₁ C₂ x y`. This module establishes that pancake merging equips the punctured disjoint union $(C_1 \setminus \{x\}) \sqcup (C_2 \setminus \{y\})$ with a canonical total cyclic order and `CircularOrder`, proves symmetry and four-block associativity of pancake merging up to `CircleOrderEquiv`, constructs the mutually inverse circular order equivalences between open-interval cutting of $C \setminus \{u, v\}$ along distinct points $u \neq v$ and pancake merging of the pointed half-open arcs $\{u\} \cup (u, v)_{\mathrm{cyc}}$ and $\{v\} \cup (v, u)_{\mathrm{cyc}}$, and exhibits concrete `Fin 3` nontriviality and betweenness witnesses.

**Main definitions**

- `PaperLib.Order.Circular.PancakeMerge`, `PaperLib.Order.Circular.PancakeMerge.ofSum`, `PaperLib.Order.Circular.PancakeMerge.inl`, `PaperLib.Order.Circular.PancakeMerge.inr`, `PaperLib.Order.Circular.PancakeMerge.equivSum`: carrier, summand inclusions, and disjoint-sum equivalence for the punctured disjoint union $(C_1 \setminus \{x\}) \sqcup (C_2 \setminus \{y\})$.
- `PaperLib.Order.Circular.pancakeMergeCutLE`, `PaperLib.Order.Circular.PancakeMerge.instBtw`, `PaperLib.Order.Circular.PancakeMerge.instSBtw`, `PaperLib.Order.Circular.PancakeMerge.instCircularOrder`: concatenated cut relation, cyclic betweenness, and induced `CircularOrder` on `PancakeMerge`.
- `PaperLib.Order.Circular.pancakeMergeSymmEquiv`: symmetry circular order equivalence swapping the two punctured summands.
- `PaperLib.Order.Circular.pancakeMergeAssocUnderlyingEquiv`, `PaperLib.Order.Circular.pancakeMergeAssocEquiv`: associativity circular order equivalence for distinct merging basepoints $y \neq c$ in the middle circle $C_2$.
- `PaperLib.Order.Circular.pancakeCutEquiv`, `PaperLib.Order.Circular.pointedOpenArcEquiv`, `PaperLib.Order.Circular.pancakeMergeCutUnderlyingEquiv`, `PaperLib.Order.Circular.pancakeMergeCutEquiv`, `PaperLib.Order.Circular.pancakeCutMergeEquiv`: open-interval cutting bijections and mutually inverse circular order equivalences between pancake merging of pointed arcs and $C \setminus \{u, v\}$.

**Main results**

- `PaperLib.Order.Circular.PancakeMerge.isTotalCyclicOrder_btw`: `Btw.btw` on `PancakeMerge` satisfies `IsTotalCyclicOrder`.
- `PaperLib.Order.Circular.preservesCyclicOrder_pancakeMergeAssocUnderlyingEquiv`: the four-block reassociation bijection preserves cyclic betweenness.
- `PaperLib.Order.Circular.disjoint_cIoo_cIoo`, `PaperLib.Order.Circular.cIoo_union_cIoo_eq_compl_pair`, `PaperLib.Order.Circular.sbtw_or_sbtw_of_ne`: disjointness and coverage of complementary open circular intervals for distinct points $u \neq v$.
- `PaperLib.Order.Circular.preservesCyclicOrder_pancakeMergeCutUnderlyingEquiv`: open-interval cutting and merging of pointed arcs preserves cyclic betweenness.
- `PaperLib.Order.Circular.pancakeMerge_finThree_nontrivial`, `PaperLib.Order.Circular.pancakeMergeCutLE_finThree_inl_two_inr_one`, `PaperLib.Order.Circular.not_pancakeMergeCutLE_finThree_inr_one_inl_two`, `PaperLib.Order.Circular.btw_pancakeMerge_finThree`, `PaperLib.Order.Circular.not_btw_pancakeMerge_finThree`, `PaperLib.Order.Circular.sbtw_pancakeMerge_finThree`, `PaperLib.Order.Circular.not_sbtw_pancakeMerge_finThree`: concrete `Nontrivial`, cut-order, and cyclic-betweenness witnesses on `PancakeMerge (Fin 3) (Fin 3) 0 0`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Cyclic Word Rotations and Enumeration of Finite Cyclic Orders

`PaperLib.Order.Circular.WordRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Circular/WordRotation.lean) · 13 public theorems · 5 definitions · 520 lines

Duplicate-free finite lists on an arbitrary carrier $\alpha$ (with no decidability assumption on equality in $\alpha$) represent finite total cyclic orders uniquely up to cyclic word rotation (`List.IsRotated`). On any finite nonempty set $S$ of cardinality $n \ge 1$, fixing a numbering of $S$, cutting at the basepoint, and restricting $0$-fixing permutations of $\{0, \dots, n - 1\}$ yields a bijection between the set of total cyclic orders on $S$ and the symmetric group on $\{0, \dots, n - 2\}$, so there are $(n - 1)!$ total cyclic orders on $S$.

**Main definitions**

- `PaperLib.Order.Circular.listIdxOf`: classical first-occurrence index in a list on an arbitrary type $\alpha$.
- `PaperLib.Order.Circular.listCyclicRel`: `DecidableEq`-free total cyclic order on the elements of a list induced by pulling back `linearToCyclicRel` along `listIdxOf`.
- `PaperLib.Order.Circular.totalCyclicOrderEquivPerm`, `PaperLib.Order.Circular.instFiniteTotalCyclicOrder`: noncomputable equivalence between total cyclic orders on a finite nonempty set $S$ and `Equiv.Perm (Fin (Nat.card S - 1))`, together with the `Finite` instance on total cyclic orders over any `Finite` set.

**Main results**

- `PaperLib.Order.Circular.listIdxOf_eq_idxOf`, `PaperLib.Order.Circular.listIdxOf_lt_length_of_mem`, `PaperLib.Order.Circular.listIdxOf_inj`: agreement of `listIdxOf` with `List.idxOf`, upper length bound, and injectivity on list members.
- `PaperLib.Order.Circular.listCyclicRel_iff`, `PaperLib.Order.Circular.listCyclicRel_iff_idxOf`, `PaperLib.Order.Circular.listCyclicRel_isTotalCyclicOrder`, `PaperLib.Order.Circular.listCyclicRel_append_comm`, `PaperLib.Order.Circular.listCyclicRel_eq_iff_isRotated`: characterization of `listCyclicRel`, total cyclic order property, block-swap invariance, and exact classification of duplicate-free list representations up to `List.IsRotated`.
- `PaperLib.Order.Circular.natCard_totalCyclicOrder_eq_factorial`, `PaperLib.Order.Circular.card_totalCyclicOrder_eq_factorial`, `PaperLib.Order.Circular.natCard_totalCyclicOrder_finFour`: the $(n - 1)!$ cardinality formula for total cyclic orders on a finite nonempty set and its `Fin 4` evaluation.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


