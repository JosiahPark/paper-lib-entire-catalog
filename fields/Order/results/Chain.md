# Chain

Area `PaperLib.Order.Chain` of DeepMind's PaperLib: 17 modules, 820 public theorems, 181 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BasedPath` | 100 | Saturated Based Paths, Endpoint Projections, and Poset Lifts |
| `BoundedSymmetricChain` | 46 | Bounded-Length Symmetric Chain Decompositions and Katona's Extremal Theorem |
| `ChainDescentOrder` | 80 | The Chain Descent Order on Maximal Chains of a Bounded Poset |
| `ChainDescentSet` | 28 | Descent Sets of Labeled Chains |
| `Cutset` | 38 | Cutsets and Maximal-Chain Atoms in Posets and Power-Set Lattices |
| `DedekindCut` | 18 | Order Cuts, Order-Type Characterization of `ℤ`, and Real Interval Embeddings |
| `DedekindNumber` | 37 | Dedekind Numbers and Hansel's Theorem |
| `EdgeLabeling` | 60 | Edge Labelings, Chain-Edge Labelings, and Label Sequences |
| `LYM` | 34 | Normalized Matching and Rank-Density LYM Inequalities for Chain Products |
| `LexicographicLabeling` | 28 | EL- and CL-Labelings of Partially Ordered Sets |
| `LexicographicShellability` | 13 | Björner–Wachs Non-Pure Lexicographic Shellability |
| `NormalPoset` | 40 | Ranked Posets, Normalized Matching Property, and Engel's Strong Sperner Theorem |
| `PairingFn/Basic` | 30 | Partial Pairing Functions on `ℕ` |
| `PosetContainer` | 38 | Comparable-Pair Supersaturation and Iterated Poset Containers |
| `SaturatedChain` | 53 | Saturated Chains, Chain Operations, and the Proper Part of a Bounded Poset |
| `StrictProduct` | 95 | Strict Chain Product Posets, Diagonals, and Maximal Antichains |
| `SymmetricChain` | 82 | Symmetric Chain Decompositions of Graded Posets and Chain Products |

### Saturated Based Paths, Endpoint Projections, and Poset Lifts

`PaperLib.Order.Chain.BasedPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/BasedPath.lean) · 100 public theorems · 16 definitions · 1,315 lines

This module develops the order theory of finite saturated based paths `Order.BasedPath x₀` on an arbitrary partially ordered set `P` anchored at `x₀ : P` (with specialization `Order.BotPath P` at `⊥`), ordered by vertex-set inclusion:

1. **Carrier, order, and finiteness instances**: `Order.BasedPath`, `Order.BotPath`, `SetLike`, `PartialOrder`, `OrderBot`, `DecidableEq`, `DecidableLE`, `DecidableLT`, `Finite`, and `Fintype`.
2. **Endpoint projection, prefix structure, and covering steps**: greatest-element projection `Order.BasedPath.endpoint`, strict monotonicity `Order.BasedPath.endpoint_strictMono`, the prefix recovery property `Order.BasedPath.mem_of_le_of_le_endpoint` and `Order.BasedPath.le_iff_eq_filter_le`, tree-poset down-set chains `Order.BasedPath.isChain_Iic`, single-step covering extension `Order.BasedPath.extend` with covering characterization `Order.BasedPath.covBy_iff_extend`, path concatenation `Order.BasedPath.append`, and structural induction `Order.BasedPath.induction`.
3. **Locally finite surjectivity, covering-list equivalences, and maximal flags**: endpoint surjectivity `Order.BasedPath.endpoint_surjective_of_locallyFinite` onto `Set.Ici x₀`, equivalences `Order.BasedPath.equivCoveringList` and `Order.BasedPath.equivCoveringChain` with saturated covering lists, maximality characterization `Order.BasedPath.isMax_iff_endpoint_eq_top`, and the bijection `Order.BasedPath.maxBotPathEquivFlag` between maximal `BotPath`s and `Flag P`.
4. **Monotone lifts of poset homomorphisms**: cover-or-collapse functorial pushforward `Order.BasedPath.map`, endpoint compatibility `Order.BasedPath.endpoint_map`, global uniqueness `Order.BasedPath.eq_map_of_endpoint_eq`, strict monotonicity and cardinality preservation (`Order.BasedPath.strictMono_map`, `Order.BasedPath.card_map`), and general monotone lift existence `Order.BasedPath.exists_monotone_lift` when the codomain is locally finite.
5. **Sharpness counterexamples and concrete witnesses**: failure of literal order-convex based chains to reach `⊤` on `Finset (Fin 2)` (`Order.not_exists_ordConnected_chain_top_finset_fin_two`), non-uniqueness of monotone lifts for a bounded lattice homomorphism `Finset (Fin 1) →o Finset (Fin 2)` violating cover-or-collapse (`Order.exists_ne_monotone_lift_finset_fin_one_two`), and a positive witness of `Order.BasedPath.map` on `Finset (Fin 2)` (`Order.map_inter_singleton_finset_fin_two`).

**Main declarations**

- `Order.BasedPath`, `Order.BotPath`, `Order.BasedPath.endpoint`, `Order.BasedPath.truncate`, `Order.BasedPath.extend`, `Order.BasedPath.append`, `Order.BasedPath.induction`.
- `Order.BasedPath.endpoint_mono`, `Order.BasedPath.endpoint_strictMono`, `Order.BasedPath.mem_of_le_of_le_endpoint`, `Order.BasedPath.le_iff_eq_filter_le`, `Order.BasedPath.isChain_Iic`, `Order.BasedPath.covBy_iff_extend`.
- `Order.BasedPath.endpoint_surjective_of_locallyFinite`, `Order.BasedPath.endpoint_surjective_bot`, `Order.BasedPath.IsCoveringChain`, `Order.BasedPath.toList`, `Order.BasedPath.ofCoveringList`, `Order.BasedPath.equivCoveringList`, `Order.BasedPath.equivCoveringChain`, `Order.BasedPath.isMax_iff_endpoint_eq_top`, `Order.BasedPath.maxBotPathEquivFlag`.
- `Order.BasedPath.map`, `Order.BasedPath.endpoint_map`, `Order.BasedPath.eq_map_of_endpoint_eq`, `Order.BasedPath.strictMono_map`, `Order.BasedPath.card_map`, `Order.BasedPath.exists_monotone_lift`.
- `Order.not_exists_ordConnected_chain_top_finset_fin_two`, `Order.exists_ne_monotone_lift_finset_fin_one_two`, `Order.map_inter_singleton_finset_fin_two`.

**Literature-linked results**

- *theorem, close match* — Tree-poset prefix structure of saturated based paths, covering-extension characterization, surjectivity onto Ici x₀ in locally finite posets, and existence of monotone lifts. (7 declarations; Stanley 2012)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Bounded-Length Symmetric Chain Decompositions and Katona's Extremal Theorem

`PaperLib.Order.Chain.BoundedSymmetricChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/BoundedSymmetricChain.lean) · 46 public theorems · 16 definitions · 1,407 lines

This module develops bounded-length symmetric chains and bounded-length symmetric chain decompositions (`IsBoundedSymmetricChain`, `IsBoundedSymmetricChainDecomp`) on finite partial orders equipped with a rank function `ρ : α → ℕ`, following G. O. H. Katona, *Nieuw Archief voor Wiskunde* (3) **20** (1972), 54–67:

1. **Bounded-length symmetric chains and decompositions**: `Order.IsBoundedSymmetricChain` and `Order.IsBoundedSymmetricChainDecomp` for length bound `l : ℕ` and symmetry sum `s : ℕ`, bridges to `Order.IsSymmetricChain`, and transport along order isomorphisms and rank-shifted order embeddings.
2. **Modular rank layers and extremal bounds**: `Order.modRankLayer ρ l r`, unique intersection of every `(l, s)`-bounded symmetric chain (`1 ≤ l`) with the modular rank layer `s / 2` (and `(s + 1) / 2` when `Odd s`), exact chain count `#𝒞 = #(modRankLayer ρ l (s / 2))`, and the sharp bound `#A ≤ #(modRankLayer ρ l (s / 2))` for `l`-rank-spaced subsets `A`.
3. **Katona's L-border construction and finite products of chains**: `Order.katonaBorderPt`, `Order.katonaBorderChain`, 2D rectangle decompositions on `Fin u × Fin v`, inductive lifting `Order.IsBoundedSymmetricChainDecomp.prod_fin`, and constructive existence `Order.exists_isBoundedSymmetricChainDecomp_chainProd` on `(i : ι) → Fin (d i + 1)`.
4. **Boolean hypercube and $k$-difference set families**: exact symmetry sum `Fintype.card β` on `Finset β` (`Order.exists_isBoundedSymmetricChainDecomp_finset`) and Katona's sharp modular binomial sum bound `Order.card_le_sum_choose_mod_of_sdiff_gt`.
5. **Witnesses and parity sharpness**: concrete witnesses on `Fin 2 → Fin 3` (`l = 4`) and parity sharpness on `Fin 1 → Fin 2` (`l = 3`), where `s = 1` succeeds and every even `s` fails.

**Main declarations**

- `Order.IsBoundedSymmetricChain`, `Order.IsBoundedSymmetricChainDecomp`, `Order.OrderIso.isBoundedSymmetricChain_map`, `Order.OrderIso.isBoundedSymmetricChainDecomp_map`, `Order.OrderEmbedding.isBoundedSymmetricChain_map_add`.
- `Order.modRankLayer`, `Order.card_modRankLayer_eq_sum_card_rankLayer`, `Order.le_sub_rank_of_mem_modRankLayer`, `Order.IsBoundedSymmetricChain.existsUnique_mem_modRankLayer`, `Order.IsBoundedSymmetricChain.existsUnique_mem_modRankLayer_succ`, `Order.IsBoundedSymmetricChainDecomp.card_eq_card_modRankLayer`, `Order.IsBoundedSymmetricChainDecomp.card_eq_card_modRankLayer_succ`, `Order.IsBoundedSymmetricChainDecomp.card_inter_le_one`, `Order.IsBoundedSymmetricChainDecomp.card_le_of_le_sub_rank`, `Order.IsBoundedSymmetricChainDecomp.card_le_succ_of_le_sub_rank`.
- `Order.katonaBorderPt`, `Order.katonaBorderChain`, `Order.isBoundedSymmetricChain_katonaBorderChain`, `Order.exists_isBoundedSymmetricChainDecomp_fin_prod`, `Order.boundedProdSymmSum`, `Order.IsBoundedSymmetricChainDecomp.prod_fin`, `Order.exists_isBoundedSymmetricChainDecomp_chainProd`, `Order.card_le_of_le_sub_chainProdRank`.
- `Order.exists_isBoundedSymmetricChainDecomp_chainProd_two`, `Order.exists_isBoundedSymmetricChainDecomp_finset`, `Order.card_le_sum_choose_mod_of_sdiff_gt`, `Order.exists_mod_card_le_sum_choose_of_sdiff_gt`.
- `Order.exists_isBoundedSymmetricChain_and_not_fin_two_three`, `Order.exists_isBoundedSymmetricChainDecomp_and_not_fin_two_three`, `Order.exists_odd_not_even_boundedSymmetricChainDecomp`.

**Literature-linked results**

- *theorem, exact match* — Katona's (1972) bounded-length symmetric chain decomposition of finite chain products and the Boolean lattice, yielding the sharp modular binomial bound for k-difference Sperner families. (8 declarations; Katona 1972)

**Sources**: [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Katona 1972](https://openalex.org/W938800662), *Families of subsets having no subset containing another one with small difference*


### The Chain Descent Order on Maximal Chains of a Bounded Poset

`PaperLib.Order.Chain.ChainDescentOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/ChainDescentOrder.lean) · 80 public theorems · 19 definitions · 1,080 lines

This module develops the chain descent order on maximal chains of a bounded partially ordered set equipped with a chain-edge labeling or edge labeling, under standard Lean axioms.

**Main definitions**

- `Order.DifferByPolygon`: maximal chains `m` and `m'` differing by replacing a saturated interval subchain `c` of length at least `2` from `x` to `z` with a two-step saturated chain `[x, y', z]` (`y' ∉ c`).
- `Order.PolygonMove`, `Order.EdgeLabeling.PolygonMove`: polygon moves from `m` to `m'` replacing an ascending subchain `c` with a non-ascending two-step chain `[x, y', z]`.
- `Order.ChainDescentLE`, `Order.ChainDescentLT`, `Order.ChainDescentCovBy`, `Order.chainDescentPartialOrder`, `Order.ChainDescentPoset`, and their `Order.EdgeLabeling` counterparts: the chain descent preorder, strict relation, covering relation, and bundled poset carrier for CL-labelings.
- `Order.IsPolygonComplete`, `Order.EdgeLabeling.IsPolygonComplete`, `Order.IsPolygonStrong`: polygon completeness and polygon strongness for chain-edge and edge labelings.
- `Order.ChainEdgeLabeling.inversionIndices`, `Order.EdgeLabeling.inversionIndices`, `Order.IsInversionRanked`, `Order.EdgeLabeling.IsInversionRanked`: inversion index sets along labeled chains and inversion-ranked labelings.

**Main results**

- `Order.DifferByPolygon.ne`: maximal chains differing by a polygon are distinct.
- `Order.EdgeLabeling.polygonMove_iff_labelSeq`: unrooted characterization of polygon moves for edge labelings.
- `Order.IsInversionRanked.isPolygonComplete`, `Order.EdgeLabeling.IsInversionRanked.isPolygonComplete`: every inversion-ranked labeling is polygon complete.
- `Order.IsCLLabeling.lexLabelLt_of_polygonMove`, `Order.IsCLLabeling.chainDescentLE_antisymm`: strict lexicographic increase along polygon moves and antisymmetry of the chain descent order for CL-labelings.
- `Order.witness_bool2_chainDescentOrder`: concrete positive witness on the diamond lattice `Finset (Fin 2)` equipped with `bool2StandardEdgeLabeling`.

**Literature-linked results**

- *theorem, close match* — Strict lexicographic increase along polygon moves for CL-labelings, yielding antisymmetry of the chain descent partial order, and polygon completeness of inversion-ranked labelings. (7 declarations; Wachs 2007)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Björner & Wachs 1983](https://doi.org/10.1090/s0002-9947-1983-0690055-6), *On Lexicographically Shellable Posets*; [Wachs 2007](https://doi.org/10.1090/pcms/013/09), *Poset topology: Tools and applications*


### Descent Sets of Labeled Chains

`PaperLib.Order.Chain.ChainDescentSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/ChainDescentSet.lean) · 28 public theorems · 3 definitions · 598 lines

This module develops rooted descent lists, chain descent sets for chain-edge and edge labelings, structural descent lemmas, and concrete diamond-lattice descent witnesses under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`isSaturatedChain_getElem_zero`, `isSaturatedChain_getElem_last`, `ChainEdgeLabeling.rootedDescentList`, `ChainEdgeLabeling.rootedDescentList_nil`, `ChainEdgeLabeling.rootedDescentList_singleton`, `ChainEdgeLabeling.rootedDescentList_pair`, `ChainEdgeLabeling.rootedDescentList_cons_cons_cons`, `ChainEdgeLabeling.mem_rootedDescentList_iff_getElem`, `ChainEdgeLabeling.descentSet`, `ChainEdgeLabeling.descentSet_def`, `ChainEdgeLabeling.mem_descentSet_iff_mem_rootedDescentList`, `ChainEdgeLabeling.mem_descentSet_iff`, `ChainEdgeLabeling.descentSet_subset`, `ChainEdgeLabeling.bot_notMem_descentSet`, `ChainEdgeLabeling.top_notMem_descentSet`, `ChainEdgeLabeling.descentSet_eq_empty_iff_isAscendingLabels`, `ChainEdgeLabeling.descentSet_eq_properPartFinset_iff_isDescendingLabels`, `EdgeLabeling.descentSet`, `EdgeLabeling.descentSet_def`, `EdgeLabeling.mem_descentSet_iff`, `EdgeLabeling.descentSet_subset`, `EdgeLabeling.bot_notMem_descentSet`, `EdgeLabeling.top_notMem_descentSet`, `EdgeLabeling.descentSet_eq_empty_iff_isAscendingLabels`, `EdgeLabeling.descentSet_eq_properPartFinset_iff_isDescendingLabels`, `ChainEdgeLabeling.mem_rootedDescentList_lt`, `ChainEdgeLabeling.rootedDescentList_eq_nil_of_isAscendingLabels`, `ChainEdgeLabeling.isAscendingLabels_of_rootedDescentList_eq_nil`, `ChainEdgeLabeling.mem_rootedDescentList_concat`, `ChainEdgeLabeling.isAscendingLabels_init_of_rootedDescentList_cons`, `witness_bool2_descentSet`

**Literature-linked results**

- *theorem, exact match* — Characterization of rising chains (empty descent set) and falling/homology chains (descent set equal to the full proper part). (4 declarations; Björner & Wachs 1996)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Björner & Wachs 1996](https://doi.org/10.1090/s0002-9947-96-01534-6), *Shellable Nonpure Complexes and Posets. I*


### Cutsets and Maximal-Chain Atoms in Posets and Power-Set Lattices

`PaperLib.Order.Chain.Cutset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/Cutset.lean) · 38 public theorems · 4 definitions · 390 lines

This module develops basic order-theoretic properties of cutsets (transversals of all maximal chains) in preorders and bounded orders, together with the completeness and atomic covering structure of maximal chains in power-set lattices. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Order.IsCutset`: subsets of an ordered type that intersect every maximal chain.
- `Order.IsNontrivialCutset`: cutsets in a bounded order containing neither `⊤` nor `⊥`.
- `Set.maxChainAtom`: for a family `M` of subsets and a point `x`, the intersection `⋂₀ {A ∈ M | x ∈ A}` of all members of `M` containing `x`.
- `Set.maxChainPred`: for a family `M` of subsets and a point `x`, the union `⋃₀ {A ∈ M | x ∉ A}` of all members of `M` avoiding `x`.

**Main results**

- `Order.IsCutset.mono`, `Order.isCutset_univ`, `Order.not_isCutset_empty`, `Order.isCutset_singleton_bot`, `Order.isCutset_singleton_top`, `Order.minimal_isCutset_iff`, `Order.minimal_isCutset_singleton_bot`, `Order.minimal_isCutset_singleton_top`: monotonicity, trivial examples, and inclusion-minimality for cutsets.
- `OrderIso.isCutset_image_iff`, `OrderIso.minimal_isCutset_image_iff`, `OrderIso.isNontrivialCutset_image_iff`, `Equiv.isCutset_image_toOrderIsoSet_iff`, `Equiv.minimal_isCutset_image_toOrderIsoSet_iff`, `Equiv.isNontrivialCutset_image_toOrderIsoSet_iff`: invariance of cutsets, minimal cutsets, and nontrivial cutsets under order isomorphisms and induced power-set bijections.
- `IsMaxChain.sSup_mem`, `IsMaxChain.sInf_mem`, `IsMaxChain.sUnion_mem`, `IsMaxChain.sInter_mem`: closure of maximal chains in complete lattices under arbitrary `sSup` and `sInf`, and in power-set lattices under `⋃₀` and `⋂₀`.
- `Set.maxChainPred_ssubset_maxChainAtom`, `Set.maxChainPred_eq_diff_singleton`, `Set.not_exists_mem_ssubset_between_maxChainPred_maxChainAtom`, `Set.maxChainAtom_injective`, `Set.not_denselyOrdered_of_isMaxChain`: the covering pair `Set.maxChainPred M x = Set.maxChainAtom M x \ {x}`, injectivity of `Set.maxChainAtom M`, and non-density of maximal chains in nonempty power-set lattices.

**Literature-linked results**

- *theorem, close match* — Closure of maximal chains under arbitrary joins/meets in complete lattices and atomic singleton-jump structure (maxChainPred ⊂ maxChainAtom) of maximal chains in power-set lattices. (9 declarations; Grillet 1969)

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Ginsburg, Rival & Sands 1986](https://doi.org/10.4153/cjm-1986-031-3), *Antichains and Finite Sets that Meet all Maximal Chains*; [Grillet 1969](https://doi.org/10.4064/fm-65-2-157-167), *Maximal chains and antichains*


### Order Cuts, Order-Type Characterization of `ℤ`, and Real Interval Embeddings

`PaperLib.Order.Chain.DedekindCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/DedekindCut.lean) · 18 public theorems · 3 definitions · 451 lines

This module develops Dedekind cuts on linear orders and their subsets, Sierpiński's cut characterization of linear orders isomorphic to `ℤ`, the descending-chain characterization of well-founded preorders, and an explicit algebraic order embedding `ℝ ↪o Set.Ioo (0 : ℝ) 1`, all proved under standard Lean axioms.

**Main definitions**

- `Order.IsOrderCut`: a Dedekind cut `[S₁, S₂]` partitioning a linear order `α` into nonempty lower and upper sets with every element of `S₁` strictly below every element of `S₂`.
- `Set.IsOrderCut`: a Dedekind cut `[S₁, S₂]` of a subset `S` of a linear order.
- `Order.realToIooOrderEmbedding`: the explicit algebraic order embedding `y ↦ 1 / 2 + y / (2 * (1 + |y|))` from `ℝ` into `Set.Ioo (0 : ℝ) 1`.

**Main results**

- `Order.IsOrderCut.disjoint`, `Order.IsOrderCut.not_mem_left_iff`, `Order.IsOrderCut.isLowerSet_left`, `Order.IsOrderCut.isUpperSet_right`, `Order.IsOrderCut.of_Iic`, `Order.IsOrderCut.of_Iio`, `Order.IsOrderCut.image_orderIso`: structural properties, principal cuts, and invariance under order isomorphisms.
- `Set.isOrderCut_iff_coe`: equivalence between subset cuts `Set.IsOrderCut S S₁ S₂` and ambient cuts `Order.IsOrderCut` on the subtype `↥S`.
- `Order.nonempty_orderIso_int_iff_isOrderCut`, `Set.nonempty_orderIso_int_iff_isOrderCut`: Sierpiński's characterization of linear orders (and subsets) of order type `ℤ` as those without least or greatest elements in which every cut has a greatest lower element and a least upper element.
- `Order.wellFoundedLT_iff_not_strictAnti`: characterization of well-founded preorders by the absence of infinite strictly decreasing sequences.
- `Order.realToIooOrderEmbedding_apply`: explicit evaluation formula for `Order.realToIooOrderEmbedding`.

**Literature-linked results**

- *theorem, exact match* — Sierpiński's characterization of linear orders of order type ℤ (no endpoints and every cut is a jump), descending-chain criterion for well-orderedness, and explicit order embedding ℝ ↪o (0, 1). (4 declarations; Sierpiński 1958)

**Sources**: Sierpiński 1958, *Cardinal and Ordinal Numbers*; [Harzheim 2005](https://doi.org/10.1007/b104891), *Ordered Sets*; Enderton 1977, *Elements of Set Theory*


### Dedekind Numbers and Hansel's Theorem

`PaperLib.Order.Chain.DedekindNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/DedekindNumber.lean) · 37 public theorems · 20 definitions · 1,224 lines

This module formalizes the Dedekind numbers `Order.dedekindNumber m`, their equivalent characterizations via monotone Boolean functions, upper sets, and antichains of the Boolean lattice `Finset (Fin m)`, exact small values and elementary lower bounds, Hansel's two-step chain-covering lemma for the nested-hook symmetric chain decomposition of the Boolean cube, Hansel's upper bound $M(m) \le 3^{\binom{m}{\lfloor m / 2 \rfloor}}$, and the resulting exponential product inequality for $m \ge 4$:

1. **Monotone Boolean functions, upper sets, and finite antichains**: `Order.upperSetEquivOrderHomBool` and `Order.finsetAntichainEquivOrderHomBool` identify `UpperSet P`, `P →o Bool`, and `{A : Finset P // IsAntichain (· ≤ ·) (A : Set P)}` on any finite poset `P`.
2. **Dedekind numbers, recursive splitting, and exact small values**: `Order.dedekindNumber m` counts `Finset (Fin m) →o Bool` (equivalently `UpperSet (Finset (Fin m))`, antichains of `Finset (Fin m)`, and `(Fin m → Fin 2) →o Bool`). Splitting on `Fin.last m` yields the order isomorphism `Order.finsetSuccOrderHomIso` to monotone pairs `(f₀, f₁)` with `f₀ ≤ f₁`, giving `M(m + 1) ≤ M(m)^2` and the exact evaluations `M(0) = 2`, `M(1) = 3`, `M(2) = 6`, `M(3) = 20`.
3. **Elementary lower bounds**: middle-layer antichains together with `{∅}` yield the strict lower bound `2 ^ (m.choose (m / 2)) < dedekindNumber m` for `1 ≤ m` (`Order.two_pow_choose_half_lt_dedekindNumber`), while cardinality-threshold functions yield `m + 2 ≤ dedekindNumber m` (`Order.add_two_le_dedekindNumber`) and `2 ≤ dedekindNumber m - m` (`Order.two_le_dedekindNumber_sub`).
4. **Hansel's covering lemma, Hansel's theorem, and exponential bounds**: `Order.IsHanselDecomp` captures two-step rank covering by strictly shorter chains, preserved by the nested-hook Boolean step `Order.IsHanselDecomp.prod_fin_one` on `Order.booleanChainDecomp m`. Any finite poset admitting a Hansel symmetric chain decomposition `𝒞` satisfies `Fintype.card (α →o Bool) ≤ 3 ^ #𝒞` (`Order.IsSymmetricChainDecomp.card_orderHom_bool_le_three_pow`), yielding Hansel's theorem `dedekindNumber m ≤ 3 ^ (m.choose (m / 2))` (`Order.dedekindNumber_le_three_pow_choose_half`) and the strict inequality `N.choose m * dedekindNumber m ^ (N - m) < 2 ^ (2 * m.choose (m / 2) * (N - m))` for `4 ≤ m < N` (`Order.choose_mul_dedekindNumber_pow_lt_two_pow`), sharp at `m = 3` (`Order.not_choose_mul_dedekindNumber_pow_lt_two_pow_three`).

**Main declarations**

- `Order.upperSetEquivOrderHomBool`, `Order.card_upperSet_eq_card_orderHom_bool`, `Order.finsetAntichainEquivOrderHomBool`, `Order.card_finsetAntichain_eq_card_orderHom_bool`.
- `Order.dedekindNumber`, `Order.dedekindNumber_eq_card_upperSet`, `Order.dedekindAntichainEquiv`, `Order.dedekindNumber_eq_card_antichain`, `Order.finsetOrderIsoChainProdTwo`, `Order.dedekindNumber_eq_card_chainProd_orderHom`, `Order.boolOrderHomOrderIso`, `Order.finsetSuccSplitOrderIso`, `Order.finsetSuccOrderHomIso`, `Order.dedekindNumber_succ_le_sq`, `Order.dedekindNumber_zero`, `Order.dedekindNumber_one`, `Order.dedekindNumber_two`, `Order.dedekindNumber_three`.
- `Order.two_pow_choose_half_lt_dedekindNumber`, `Order.add_two_le_dedekindNumber`, `Order.two_le_dedekindNumber_sub`.
- `Order.IsHanselDecomp`, `Order.IsHanselDecomp.prod_fin_one`, `Order.OrderIso.isHanselDecomp_map`, `Order.snocBoolCubeOrderIso`, `Order.booleanChainDecomp`, `Order.isSymmetricChainDecomp_booleanChainDecomp`, `Order.card_booleanChainDecomp`, `Order.isHanselDecomp_booleanChainDecomp`, `Order.exists_lt_card_mem_booleanChainDecomp`, `Order.IsSymmetricChainDecomp.card_orderHom_bool_le_three_pow`, `Order.dedekindNumber_le_three_pow_choose_half`, `Order.choose_mul_dedekindNumber_pow_lt_two_pow`, `Order.not_choose_mul_dedekindNumber_pow_lt_two_pow_three`.

**Literature-linked results**

- *theorem, exact match* — Basic Dedekind number evaluations (M(0)=2, M(1)=3, M(2)=6, M(3)=20), recursive squaring bound M(m+1) ≤ M(m)², and middle-layer antichain lower bound 2^{C(m, ⌊m/2⌋)} &lt; M(m). (7 declarations; Kleitman 1969)
- *theorem, exact match* — Hansel's (1966) symmetric chain decomposition of the Boolean cube and Hansel's upper bound M(m) ≤ 3^{C(m, ⌊m/2⌋)}. (7 declarations; Engel 1997)

**Sources**: [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Korshunov 2003](https://doi.org/10.1070/rm2003v058n05abeh000667), *Monotone Boolean functions*; [Kleitman 1969](https://doi.org/10.1090/s0002-9939-1969-0241334-6), *On Dedekind's Problem: The Number of Monotone Boolean Functions*


### Edge Labelings, Chain-Edge Labelings, and Label Sequences

`PaperLib.Order.Chain.EdgeLabeling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/EdgeLabeling.lean) · 60 public theorems · 14 definitions · 600 lines

This module develops edge labelings and chain-edge labelings of partially ordered sets, label sequences along saturated covering chains, ascending and descending label conditions, and strict lexicographic comparison of label lists.

**Main declarations**

- `Order.CovByEdge`, `Order.EdgeLabeling`, `Order.RootedCovByEdge`, `Order.ChainEdgeLabeling`, `Order.EdgeLabeling.toChainEdgeLabeling`: covering edges, rooted edges, and labelings.
- `Order.saturatedChainConcat_assoc`, `Order.saturatedChainConcat_pair_isSaturated`: chain concatenation associativity and single-edge root extension.
- `Order.EdgeLabeling.labelSeq`, `Order.ChainEdgeLabeling.rootedLabelSeq`, `Order.ChainEdgeLabeling.labelSeq`: label sequences along saturated covering chains.
- `Order.IsAscendingLabels`, `Order.IsDescendingLabels`, `Order.LexLabelLt`: ascending/descending label lists and strict lexicographic label comparison.
- `Order.bool2StandardEdgeLabeling`, `Order.witness_bool2_edgeLabelSeq`: standard edge labeling on `Finset (Fin 2)` and its label sequences on maximal chains.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Björner 1980](https://doi.org/10.1090/s0002-9947-1980-0570784-2), *Shellable and Cohen-Macaulay Partially Ordered Sets*; [Björner & Wachs 1983](https://doi.org/10.1090/s0002-9947-1983-0690055-6), *On Lexicographically Shellable Posets*


### Normalized Matching and Rank-Density LYM Inequalities for Chain Products

`PaperLib.Order.Chain.LYM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/LYM.lean) · 34 public theorems · 7 definitions · 1,437 lines

This module develops Harper's normalized matching property (`Order.HasNormalizedMatching`), abstract Lubell–Yamamoto–Meshalkin (LYM) and multi-layer $k$-Sperner inequalities on ranked finite partial orders, Harper's log-concave product theorem for `α × Fin (s + 1)`, and the Anderson–Harper normalized rank-density LYM and unconditional $k$-Sperner inequalities on finite products of chains `(i : ι) → Fin (s i + 1)`:

1. **Rank-layer upward shadows and normalized matching**: `Order.rankUpShadow` and `Order.HasNormalizedMatching` formalize the upward rank-shadow operator and the normalized matching condition `#B * #(rankLayer ρ (k + 1)) ≤ #(rankUpShadow ρ k B) * #(rankLayer ρ k)`, together with order-isomorphism invariance (`Order.OrderIso.hasNormalizedMatching_iff`).
2. **Abstract LYM and $k$-Sperner inequalities**: From `Order.HasNormalizedMatching ρ N` alone, inductive shadow accumulation across rank layers establishes the slice-density and reciprocal rank-layer LYM bounds (`≤ 1` for antichains, `≤ k` for `k`-chain-free families via Mirsky's antichain partition `Finset.isChainFree_coe_iff_exists_antichain_partition`). Combined with rank symmetry and `IsUnimodalFin`, LYM weight minimization yields the unconditional middle-layer $k$-Sperner bound `#𝒜 ≤ ∑ r ∈ centralRankIndices N k, #(rankLayer ρ r)` for all `k : ℕ`.
3. **Harper's log-concave product lifting and chain products**: Discrete sliding-window log-concavity and a max-shift inequality on internal-zero-free log-concave sequences show that `× Fin (s + 1)` preserves both `Order.HasNormalizedMatching` and `IsLogConcaveFin` of rank-layer sizes (`Order.HasNormalizedMatching.prod_fin`). Inducting over finite index types establishes rank-layer positivity, rank-size log-concavity, normalized matching, antichain and $k$-Sperner LYM inequalities, and the unconditional middle-layer $k$-Sperner bound on `(i : ι) → Fin (s i + 1)`.
4. **Non-vacuity and sharpness witnesses**: Concrete witnesses on `Fin 2 → Fin 3` separate `Order.HasNormalizedMatching`, exhibit middle-layer equality `= 1` in the antichain LYM bound, and show that a $2$-element chain exceeds `1`.

**Main declarations**

- `Order.rankUpShadow`, `Order.HasNormalizedMatching`, `Order.OrderIso.hasNormalizedMatching_iff`.
- `Order.HasNormalizedMatching.sum_card_inter_rankLayer_div_le_one_of_isAntichain`, `Order.HasNormalizedMatching.sum_inv_card_rankLayer_le_one_of_isAntichain`, `Order.HasNormalizedMatching.sum_card_inter_rankLayer_div_le_of_isChainFree`, `Order.HasNormalizedMatching.sum_inv_card_rankLayer_le_of_isChainFree`, `Order.HasNormalizedMatching.card_le_sum_centralRankIndices_of_isChainFree`.
- `Order.HasNormalizedMatching.prod_fin`, `Order.rankLayer_chainProdRank_nonempty`, `Order.rankLayer_chainProdRank_nonempty_iff`, `Order.rankLayer_chainProdRank_eq_empty_of_sum_lt`, `Order.card_rankLayer_chainProdRank_pos`, `Order.card_rankLayer_chainProdRank_symm`, `Order.hasNormalizedMatching_chainProd`, `Order.isLogConcaveFin_card_rankLayer_chainProd`.
- `Order.sum_card_inter_rankLayer_div_le_one_of_isAntichain`, `Order.sum_inv_card_rankLayer_le_one_of_isAntichain`, `Order.sum_card_inter_rankLayer_div_le_of_isChainFree`, `Order.sum_inv_card_rankLayer_le_of_isChainFree`, `Order.card_le_sum_centralRankIndices_of_isChainFree_chainProd`.
- `Order.exists_hasNormalizedMatching_and_not_fin_two_three`, `Order.exists_lym_eq_one_and_chain_gt_one_fin_two_three`.

**Literature-linked results**

- *theorem, exact match* — Harper's (1974) product theorem: log-concavity and the normalized matching property are preserved by products with finite chains, hence hold for all finite chain products. (3 declarations; Harper 1974)
- *theorem, broader than source* — Lubell–Yamamoto–Meshalkin (LYM) inequality derived from the normalized matching property and specialized to finite chain products. (4 declarations; Lubell 1966)
- *theorem, exact match* — Multi-layer LYM and strong k-Sperner middle-layer bounds for k-chain-free families (combining NMP with Mirsky's antichain partition). (5 declarations; Greene & Kleitman 1976)

**Sources**: [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Harper 1974](https://doi.org/10.1016/0097-3165(74)90027-2), *The morphology of partially ordered sets*; [Lubell 1966](https://doi.org/10.1016/s0021-9800(66)80035-2), *A short proof of Sperner's lemma*; [Greene & Kleitman 1976](https://doi.org/10.1016/0097-3165(76)90079-0), *Strong versions of Sperner's theorem*


### EL- and CL-Labelings of Partially Ordered Sets

`PaperLib.Order.Chain.LexicographicLabeling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/LexicographicLabeling.lean) · 28 public theorems · 4 definitions · 777 lines

This module defines edge-lexicographic labelings (`IsELLabeling`) and chain-edge lexicographic labelings (`IsCLLabeling`) of partially ordered sets, proves unique ascending chain existence on intervals, establishes interval restriction invariance, derives structural prefix and descent-subset lexicographic comparison lemmas for CL-labelings, and provides positive and negative EL-labeling witnesses on the diamond lattice `Finset (Fin 2)` under standard Lean axioms.

**Main declarations**

- `Order.IsELLabeling`, `Order.IsCLLabeling`, `Order.IsELLabeling.isCLLabeling`: definitions and the implication from EL-labelings to CL-labelings.
- `Order.IsCLLabeling.existsUnique_ascending`, `Order.IsELLabeling.existsUnique_ascending`: unique ascending saturated chains on closed intervals.
- `Order.EdgeLabeling.restrict`, `Order.ChainEdgeLabeling.restrict`, `Order.IsELLabeling.restrict`, `Order.IsCLLabeling.restrict`: interval restrictions and preservation of EL- and CL-labelings.
- `Order.not_prefix_rootedLabelSeq_of_isAscendingLabels`, `Order.lexLabelLt_of_rootedDescentList_subset`: prefix-avoidance and descent-inclusion lexicographic comparison for CL-labelings.
- `Order.bool2StandardEdgeLabeling_isELLabeling`, `Order.not_isELLabeling_const_zero_bool2`: positive and negative EL-labeling witnesses on `Finset (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — EL ⇒ CL, uniqueness of rising chains, interval restriction stability, prefix-avoidance, and descent-inclusion lexicographic comparison for non-pure CL-labelings (Björner–Wachs 1996). (7 declarations; Björner & Wachs 1996)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Björner 1980](https://doi.org/10.1090/s0002-9947-1980-0570784-2), *Shellable and Cohen-Macaulay Partially Ordered Sets*; [Björner & Wachs 1983](https://doi.org/10.1090/s0002-9947-1983-0690055-6), *On Lexicographically Shellable Posets*; [Björner & Wachs 1996](https://doi.org/10.1090/s0002-9947-96-01534-6), *Shellable Nonpure Complexes and Posets. I*


### Björner–Wachs Non-Pure Lexicographic Shellability

`PaperLib.Order.Chain.LexicographicShellability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/LexicographicShellability.lean) · 13 public theorems · 0 definitions · 720 lines

This module establishes the Björner–Wachs non-pure lexicographic shellability theorem for finite bounded posets equipped with CL-labelings or EL-labelings: any total ordering of the maximal chains compatible with strict lexicographic order on label sequences is a non-pure shelling order of the order complex `orderComplex P` whose restriction sets equal the chain descent sets, and removing the bottom and top elements induces a non-pure shelling order of `orderComplex (ProperPart P)` whose homology facets are precisely the maximal chains with descending label sequences.

**Main declarations**

- `Order.eq_of_isSaturatedChain_of_subset`: two saturated chains between the same endpoints with one subset of the other are equal.
- `Order.IsCLLabeling.isNonpureShellingOrder_of_lex`, `Order.IsELLabeling.isNonpureShellingOrder_of_lex`: Björner–Wachs non-pure lexicographic shelling theorems for CL- and EL-labelings on `orderComplex P`.
- `Order.IsNonpureShellingOrder.properPart`, `Order.IsNonpureShellingOrder.isHomologyFacet_properPartFinset_iff`: deleting `⊥` and `⊤` transfers a non-pure shelling order of `orderComplex P` to `orderComplex (ProperPart P)` while preserving restriction sets on `ProperPart P` and characterizing homology facets via descending label sequences.
- `Order.IsCLLabeling.isNonpureShellingOrder_properPart_of_lex`, `Order.IsELLabeling.isNonpureShellingOrder_properPart_of_lex`: induced non-pure shelling orders and homology-facet characterizations on `orderComplex (ProperPart P)`.
- `Order.exists_topological_sort`: any irreflexive transitive relation on a finite type admits a bijective topological sort.
- `Order.ChainEdgeLabeling.exists_lex_bijection`, `Order.IsCLLabeling.orderComplex_isNonpureShellable`, `Order.IsELLabeling.orderComplex_isNonpureShellable`, `Order.IsCLLabeling.properPart_orderComplex_isNonpureShellable`, `Order.IsELLabeling.properPart_orderComplex_isNonpureShellable`: existence of lexicographic bijections and non-pure shellability of `orderComplex P` and `orderComplex (ProperPart P)`.

**Literature-linked results**

- *theorem, exact match* — Björner–Wachs (1996, 1997) non-pure lexicographic shellability theorem for CL- and EL-labeled bounded posets and their proper parts, characterizing homology facets by descending label sequences. (11 declarations; Björner & Wachs 1996)
- *theorem, close match* — Non-pure EL/CL-shellability of proper-part order complexes (Björner–Wachs, Part II). (2 declarations; Björner & Wachs 1997)

**Sources**: [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Björner & Wachs 1996](https://doi.org/10.1090/s0002-9947-96-01534-6), *Shellable Nonpure Complexes and Posets. I*; [Björner & Wachs 1997](https://doi.org/10.1090/s0002-9947-97-01838-2), *Shellable nonpure complexes and posets. II*


### Ranked Posets, Normalized Matching Property, and Engel's Strong Sperner Theorem

`PaperLib.Order.Chain.NormalPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/NormalPoset.lean) · 40 public theorems · 12 definitions · 935 lines

Flags: 2 formalization caveats

This module develops finite ranked and graded posets, Whitney numbers, upper shadows, the normalized matching property (NMP), and Engel's theorem that every normal poset satisfies the Lubell–Yamamoto–Meshalkin (LYM) inequality and the Strong Sperner Property, all proved under standard Lean axioms.

**Main definitions**

- `Order.IsRankFunction`: a function `ρ : α → ℕ` increasing by `1` across every covering relation.
- `Order.IsGradedRank`: a rank function on a nonempty poset whose minimal elements share a common rank and whose maximal elements share a common rank.
- `Order.posetMinRank`, `Order.posetMaxRank`: minimum and maximum ranks attained on a finite poset (totalized to `0` on empty types).
- `Order.whitneyNumber`: the `i`-th Whitney number `#(rankLayer ρ i)`.
- `Order.upperShadow`: the upper shadow `∇(A)` of elements covering some element of `A`.
- `Order.sumTopWhitney`: the sum of the `ℓ` largest Whitney numbers of `(α, ρ)`.
- `Order.IsNormalPoset`: a graded poset satisfying the normalized matching property `|A| / W_i ≤ |∇(A)| / W_{i + 1}` for all `A ⊆ rankLayer ρ i` and `posetMinRank ρ ≤ i < posetMaxRank ρ`.
- `Order.HasSpernerProperty`, `Order.HasStrongSpernerProperty`: the `ℓ`-Sperner property and the Strong Sperner Property.

**Main results**

- `Order.IsRankFunction.lt_of_lt`, `Order.IsRankFunction.le_of_le`, `Order.IsRankFunction.exists_between_rank_eq`: strict monotonicity and intermediate-rank attainment for rank functions on finite posets.
- `Order.IsGradedRank.posetMinRank_le`, `Order.IsGradedRank.le_posetMaxRank`, `Order.IsGradedRank.image_rank_eq_Icc`, `Order.IsGradedRank.whitneyNumber_pos`: full rank interval coverage and strict positivity of Whitney numbers in graded posets.
- `Order.isNormalPoset_iff_mul`: multiplicative characterization of normality.
- `Order.lym_of_normalized_matching`, `Order.IsNormalPoset.sum_card_filter_rank_div_le_one`: the rank-normalized LYM inequality from NMP via inductive upper-shadow propagation.
- `Order.IsNormalPoset.card_le_sumTopWhitney_of_isChainFree`, `Order.IsNormalPoset.hasSpernerProperty`, `Order.IsNormalPoset.hasStrongSpernerProperty`: Engel's Strong Sperner Theorem combining LYM with Mirsky's minimal-element peeling.
- `Order.isNormalPoset_boolCube_fin_three`, `Order.exists_isGradedRank_not_isNormalPoset`: non-vacuity and separation witnesses for normality.

**Literature-linked results**

- *theorem, exact match* — Normal posets satisfy the LYM inequality, Sperner property, and Strong Sperner Property (combining NMP with Mirsky's theorem). (6 declarations; Engel 1997)
- *theorem, close match* — LYM / normalized matching implies the Strong Sperner Property for k-families in ranked posets. (1 declaration; Griggs 1980)
- *theorem, close match* — Uses Mirsky's dual Dilworth decomposition of k-chain-free sets into k antichains to lift LYM to the Strong Sperner bound. (1 declaration; Mirsky 1971)

**Sources**: [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Griggs 1980](https://doi.org/10.1016/0097-3165(80)90082-5), *On chains and Sperner k-families in ranked posets*; [Mirsky 1971](https://doi.org/10.1080/00029890.1971.11992886), *A Dual of Dilworth's Decomposition Theorem*


### Partial Pairing Functions on `ℕ`

`PaperLib.Order.Chain.PairingFn.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/PairingFn/Basic.lean) · 30 public theorems · 9 definitions · 391 lines

This module defines partial pairing functions (`Order.PairingFn`) on `ℕ`: partial functions `ℕ →. ℕ` whose domain equals their range and which act as involutions on their domain (matching elements of `ℕ` in pairs, as opposed to Cantor pairing functions `ℕ × ℕ → ℕ`), together with constructors from involutive functions (`Order.PairingFn.ofInvolution`), two-element swaps (`Order.PairingFn.swap`), the empty pairing (`Order.PairingFn.empty`), and uniform boundedness (`Order.PairingFn.IsBounded`).

**Main definitions**

- `Order.PairingFn`: structure of partial involutions `toPFun : ℕ →. ℕ` with `dom_eq_ran` and `involutive`.
- `Order.PairingFn.Dom`, `Order.PairingFn.apply`, `Order.PairingFn.equivDom`: domain, evaluation on the domain, and induced self-inverse bijection on `↥α.Dom`.
- `Order.PairingFn.empty`, `Order.PairingFn.ofInvolution`, `Order.PairingFn.swap`: canonical empty, involution-induced, and two-element swap constructors.
- `Order.PairingFn.IsBounded`: uniform displacement bound `|α(n) - n| ≤ N` on `α.Dom`.

**Main results**

- `Order.PairingFn.toPFun_injective`, `Order.PairingFn.ext_apply`: injectivity of `toPFun` and pointwise domain-value extensionality.
- `Order.PairingFn.apply_mem_dom`, `Order.PairingFn.apply_apply`, `Order.PairingFn.apply_injective`, `Order.PairingFn.apply_eq_iff`: closure, involution, injectivity, and symmetry laws on `α.Dom`.
- `Order.PairingFn.dom_empty`, `Order.PairingFn.not_mem_dom_empty`, `Order.PairingFn.dom_ofInvolution`, `Order.PairingFn.apply_ofInvolution`, `Order.PairingFn.dom_swap`, `Order.PairingFn.mem_dom_swap_iff`, `Order.PairingFn.apply_swap`, `Order.PairingFn.apply_swap_left`, `Order.PairingFn.apply_swap_right`, `Order.PairingFn.swap_comm`: domain, evaluation, and symmetry API for constructors.
- `Order.PairingFn.isBounded_empty`, `Order.PairingFn.isBounded_swap`, `Order.PairingFn.isBounded_of_finite`, `Order.PairingFn.exists_total_not_isBounded`, `Order.PairingFn.exists_pairingFn_and_not_isBounded`: boundedness for `empty`, `swap`, and finite-domain pairings, together with an unbounded total pairing function.

**Sources**: Enderton 1977, *Elements of Set Theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### Comparable-Pair Supersaturation and Iterated Poset Containers

`PaperLib.Order.Chain.PosetContainer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/PosetContainer.lean) · 38 public theorems · 7 definitions · 1,017 lines

This module formalizes strict comparable-pair counts, comparability neighborhoods, and the deterministic Kleitman–Winston / Balogh–Treglown–Wagner / Noel–Scott–Sudakov isolated-fingerprint poset container method on arbitrary finite partially ordered sets, all proved unconditionally under standard Lean axioms:

1. **Comparable pairs and comparability degree**: `Order.comparablePairs S` counts ordered strict pairs `(x, y) ∈ S ×ˢ S` with `x < y` without requiring decidability binders in public signatures, vanishing if and only if `S` is an antichain. `Order.compNeighbors S v` collects elements of `S` strictly comparable with `v`, satisfying the double-counting identity `∑ v ∈ S, #(compNeighbors S v) = 2 * #(comparablePairs S)`, maximum-degree lower bounds, and the isolated-antichain absorption identity `comparablePairs (F ∪ R) = comparablePairs R`.
2. **One-step isolated-fingerprint poset container lemma**: under comparable-pair supersaturation `d * #S ≤ #(comparablePairs S)` for subsets `S ⊆ B` of cardinality `#S > m`, greedy maximum-degree peeling with an isolated fingerprint produces a container family `𝒞` of cardinality at most `∑ j ≤ ⌊#B / (2 d + 1)⌋₊, (#B).choose j` whose members have size at most `m` and cover every antichain `I ⊆ B` (`Order.exists_posetContainer_step`).
3. **Iterated `k`-step poset container theorems and antichain counting**: iterating the one-step container construction across `k` density scales yields `Order.exists_posetContainers_real` and its integer-parameter specializations `Order.exists_posetContainers_nat` and `Order.exists_posetContainers_nat_sub_one`, together with bundled `Order.Antichain P` covering and cardinality bounds.
4. **Non-vacuity and hypothesis-sharpness witnesses**: concrete witnesses on `Bool × Bool`, `Fin 4`, and the three-element discrete poset `Order.DiscreteThree`, together with the general obstruction `Order.not_exists_containers_of_comparablePairs_univ_eq_empty` showing that comparable-pair supersaturation cannot be omitted.

**Main definitions**

- `Order.comparablePairs`: strict comparable pairs `(x, y) ∈ S ×ˢ S` with `x < y`.
- `Order.compNeighbors`: elements of `S` strictly comparable with `v`.
- `Order.DiscreteThree`: three-element discrete poset providing a hypothesis-sharpness witness.

**Main results**

- `Order.comparablePairs_eq_empty_iff`, `Order.card_comparablePairs_eq_zero_iff_isAntichain`: antichain characterization via vanishing strict comparable pairs.
- `Order.sum_card_compNeighbors_eq_two_mul_card_comparablePairs`, `Order.exists_compNeighbors_ge_of_nonempty`, `Order.exists_max_compNeighbors_ge`: comparability-graph double counting and maximum-degree lower bounds.
- `Order.comparablePairs_union_of_isAntichain`: isolated-antichain absorption identity.
- `Order.compNeighbors_eq_erase`, `Order.card_comparablePairs_of_linearOrder`: linear-order comparability neighborhood and pair count.
- `Order.exists_posetContainer_step`: one-step isolated-fingerprint poset container lemma.
- `Order.exists_posetContainers_real`, `Order.exists_posetContainers_nat`, `Order.exists_posetContainers_nat_sub_one`: iterated `k`-step poset container theorems.
- `Order.exists_mem_containers_subset_of_antichain`, `Order.card_antichain_le_sum_pow_of_containers`, `Order.card_antichain_le_of_containers`, `Order.card_antichain_le_rpow_of_containers`: bundled `Order.Antichain P` covering and counting bounds over a container family.
- `Order.card_comparablePairs_univ_boolProdBool`, `Order.comparablePairs_offDiag_boolProdBool`, `Order.exists_posetContainers_fin_four`, `Order.not_exists_containers_of_comparablePairs_univ_eq_empty`, `Order.comparablePairs_discreteThree`, `Order.not_exists_containers_discreteThree`: non-vacuity evaluations and sharpness obstructions.

**Literature-linked results**

- *theorem, close match* — Kleitman–Winston (1982) greedy maximum-degree fingerprint peeling step in the comparability graph of a finite poset. (4 declarations; Kleitman & Winston 1982)
- *theorem, exact match* — Multi-scale iterated graph/poset container theorem from comparable-pair supersaturation. (4 declarations; Balogh, Treglown & Wagner 2016)
- *theorem, exact match* — Poset container enumeration bounds for the number of antichains via supersaturation. (5 declarations; Noel, Scott & Sudakov 2017)

**Sources**: [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Kleitman & Winston 1982](https://doi.org/10.1016/0012-365x(82)90204-7), *On the number of graphs without 4-cycles*; [Balogh, Treglown & Wagner 2016](https://doi.org/10.1002/rsa.20666), *Applications of graph containers in the Boolean lattice*; [Noel, Scott & Sudakov 2017](https://doi.org/10.1016/j.jcta.2017.08.019), *Supersaturation in posets and applications involving the container method*


### Saturated Chains, Chain Operations, and the Proper Part of a Bounded Poset

`PaperLib.Order.Chain.SaturatedChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/SaturatedChain.lean) · 53 public theorems · 10 definitions · 704 lines

Flags: 2 formalization caveats

This module develops combinatorial and order-complex operations on finite saturated covering chains in partially ordered sets, together with the proper part of a bounded poset.

**Main declarations**

- `Order.ProperPart`: the subposet `{x : P // x ≠ ⊥ ∧ x ≠ ⊤}` of a bounded poset `P`, equipped with `PartialOrder`, `Fintype`, `DecidableEq`, and `@[ext]`.
- `Order.saturatedChainLength`: the step count `c.length - 1` of a finite chain `c`.
- `Order.saturatedChainConcat`: concatenation `c₁ ++ c₂.tail` of two chains sharing a common endpoint.
- `Order.saturatedChainInit`, `Order.saturatedChainTail`, `Order.saturatedChainSub`, `Order.saturatedChainDiff`: initial, terminal, interval, and difference subchains.
- `Order.IsSaturatedChain.strictMono`, `Order.IsSaturatedChain.nodup`, `Order.IsSaturatedChain.mem_orderComplex`: strict monotonicity, duplicate-freeness, and membership of the underlying finite set in `TauCeti.AbstractSimplicialComplex.orderComplex P`.
- `Order.IsSaturatedChain.concat`, `Order.IsSaturatedChain.length_concat`, `Order.IsSaturatedChain.init`, `Order.IsSaturatedChain.tail`, `Order.IsSaturatedChain.sub`, `Order.IsSaturatedChain.concat_init_tail`, `Order.IsSaturatedChain.concat_init_sub_tail`: closure and decomposition laws for saturated covering chains.
- `Order.IsMaximalChain.bot_mem`, `Order.IsMaximalChain.top_mem`, `Order.IsMaximalChain.properPartFinset`, `Order.IsMaximalChain.properPartFinset_mem_orderComplex`: endpoint membership and extraction of faces of `orderComplex (ProperPart P)` from maximal chains.
- Concrete non-degenerate witness on the boolean lattice `Finset (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Closure of saturated chains under concatenation and decomposition, and embedding of saturated chains and maximal proper-part chains into the order complex Δ(P) / Δ(P̄). (5 declarations; Wachs 2007)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Kozlov 2007](https://doi.org/10.1007/978-3-540-71962-5), *Combinatorial Algebraic Topology*; [Wachs 2007](https://doi.org/10.1090/pcms/013/09), *Poset topology: Tools and applications*


### Strict Chain Product Posets, Diagonals, and Maximal Antichains

`PaperLib.Order.Chain.StrictProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/StrictProduct.lean) · 95 public theorems · 17 definitions · 1,062 lines

This module develops strict chain product posets (`∀ i : ι, Fin (n i)` equipped with the coordinatewise strict inequality `PaperLib.Order.StrictChainLT`), diagonal equivalence classes (or shapes), staircases (antichains under `StrictChainLT`), complete staircases (maximal antichains), Tsai's diagonal-transversality and cardinality theorem (2020), complete-staircase trichotomy, and uniqueness of the boundary shell, proved unconditionally under standard Lean axioms:

1. **Strict product order and comparability**: `PaperLib.Order.StrictChainLT` (`∀ i, x i < y i`), irreflexivity, asymmetry, and strict-order instance for `[Nonempty ι]`, transitivity, and `PaperLib.Order.StrictChainComparable`.
2. **Diagonals, canonical origins, and interval parameterization**: `PaperLib.Order.SameDiagonal`, `PaperLib.Order.sameDiagonalSetoid`, canonical minimum shift `PaperLib.Order.diagShift` and upper-boundary origin `PaperLib.Order.diagOrigin` in `PaperLib.Order.diagOrigins`, the quotient equivalence `PaperLib.Order.diagonalQuotEquivDiagOrigins`, exact diagonal count `#(diagOrigins n) = (∏ i, n i) - ∏ i, (n i - 1)`, and chain parameterization `PaperLib.Order.diagStep` up to `PaperLib.Order.diagMaxStep` with top, bottom, and unit-step domination properties.
3. **Staircases, complete staircases, Tsai's theorem, and trichotomy**: `PaperLib.Order.IsStaircase`, `PaperLib.Order.IsCompleteStaircase`, `PaperLib.Order.AboveStaircase`, `PaperLib.Order.BelowStaircase`, the upper bound `PaperLib.Order.card_le_of_isStaircase`, Tsai's theorem (`PaperLib.Order.IsCompleteStaircase.existsUnique_sameDiagonal`, `PaperLib.Order.IsCompleteStaircase.bijOn_diagOrigin`, `PaperLib.Order.IsCompleteStaircase.card_eq`, `PaperLib.Order.isCompleteStaircase_iff_isStaircase_and_card_eq`), and complete-staircase trichotomy (`PaperLib.Order.IsCompleteStaircase.trichotomy`) with mutual exclusivity.
4. **Boundary shell, corner uniqueness, and prefix lifting**: `PaperLib.Order.strictChainCorner`, `PaperLib.Order.strictChainShell`, completeness and corner-uniqueness of `strictChainShell` (`PaperLib.Order.eq_strictChainShell_iff_isCompleteStaircase_and_mem`), and prefix coordinate inclusion `PaperLib.Order.liftPoint` preserving staircases and avoiding the outer shell.
5. **Non-vacuity and separation witnesses**: explicit witnesses on `Fin 3 → Fin 3`.

**Main definitions**

- `PaperLib.Order.StrictChainLT`, `PaperLib.Order.StrictChainComparable`, `PaperLib.Order.SameDiagonal`, `PaperLib.Order.sameDiagonalSetoid`.
- `PaperLib.Order.diagShift`, `PaperLib.Order.diagOrigin`, `PaperLib.Order.diagOrigins`, `PaperLib.Order.diagonalQuotEquivDiagOrigins`, `PaperLib.Order.diagMaxStep`, `PaperLib.Order.diagStep`.
- `PaperLib.Order.IsStaircase`, `PaperLib.Order.IsCompleteStaircase`, `PaperLib.Order.AboveStaircase`, `PaperLib.Order.BelowStaircase`.
- `PaperLib.Order.strictChainCorner`, `PaperLib.Order.liftPoint`, `PaperLib.Order.strictChainShell`.

**Main results**

- `PaperLib.Order.sameDiagonal_iff_diagOrigin_eq`, `PaperLib.Order.card_diagOrigins`, `PaperLib.Order.card_diagonalQuot`.
- `PaperLib.Order.card_le_of_isStaircase`, `PaperLib.Order.IsCompleteStaircase.existsUnique_sameDiagonal`, `PaperLib.Order.IsCompleteStaircase.bijOn_diagOrigin`, `PaperLib.Order.IsCompleteStaircase.card_eq`, `PaperLib.Order.isCompleteStaircase_iff_isStaircase_and_card_eq`, `PaperLib.Order.isCompleteStaircase_of_isStaircase_of_forall_sameDiagonal`, `PaperLib.Order.IsCompleteStaircase.trichotomy`, `PaperLib.Order.IsCompleteStaircase.strictChainLT_of_belowStaircase_of_sameDiagonal`.
- `PaperLib.Order.isCompleteStaircase_strictChainShell`, `PaperLib.Order.eq_strictChainShell_iff_isCompleteStaircase_and_mem`, `PaperLib.Order.not_belowStaircase_strictChainShell`, `PaperLib.Order.IsStaircase.map_liftPoint`, `PaperLib.Order.disjoint_map_liftPoint_strictChainShell`.
- `PaperLib.Order.exists_isCompleteStaircase_ne_strictChainShell_fin_three`, `PaperLib.Order.exists_isStaircase_not_isCompleteStaircase_fin_three`.

**Literature-linked results**

- *theorem, exact match* — Tsai's theorem (2020): every maximal antichain (complete staircase) in a strict chain product poset meets each diagonal uniquely and therefore has maximum cardinality (∏ n_i) − ∏ (n_i − 1). (9 declarations; Tsai 2020)

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; [Tsai 2020](https://doi.org/10.55016/ojs/cdm.v15i3.62663), *Two properties of maximal antichains in strict chain product posets*


### Symmetric Chain Decompositions of Graded Posets and Chain Products

`PaperLib.Order.Chain.SymmetricChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Chain/SymmetricChain.lean) · 82 public theorems · 20 definitions · 1,309 lines

Flags: 2 formalization caveats

This module develops symmetric saturated chains and symmetric chain decompositions (`IsSaturatedChain`, `IsSymmetricChain`, `IsSymmetricChainDecomp`) on arbitrary finite partial orders equipped with a rank function `ρ : α → ℕ` and top rank `N : ℕ`, together with the inductive nested-hook construction of de Bruijn–van Ebbenhorst Tengbergen–Kruyswijk (1951) on finite products of chains `(i : ι) → Fin (s i + 1)`:

1. **Rank layers, saturated chains, and symmetric chain decompositions**: `Order.rankLayer`, `Order.isAntichain_rankLayer`, `Order.IsSaturatedChain`, `Order.IsSymmetricChain`, `Order.chainMinRank`, and `Order.IsSymmetricChainDecomp`, plus the bijection `Order.rankLayerChainProdEquivBoundedWeakCompositions` to `Combinatorics.boundedWeakCompositions`.
2. **Universal consequences of any symmetric chain decomposition**: rank symmetry (`card_rankLayer_symm`), unimodality (`card_rankLayer_mono_le_half`, `card_rankLayer_anti_ge_half`, `card_rankLayer_le_middle`, `isModeOfFin_card_rankLayer`, `isUnimodalFin_card_rankLayer`), chain count (`card_eq_card_rankLayer_half`), first-difference chain-start counts (`card_chains_starting_at`), unique chain-length multiplicities (`count_chain_lengths`, `map_card_eq_of_isSymmetricChainDecomp`), Sperner (`card_antichain_le`), and strong $r$-Sperner (`card_le_of_isChainFree`) with sharpness on `centralRankUnion`.
3. **Nested-hook construction**: `Order.nestedHookStep` decomposes `C ×ˢ Finset.univ` in `α × Fin (s + 1)` into `min #C (s + 1)` disjoint symmetric chains of lengths `#C + s, #C + s - 2, ..., |#C - (s + 1)| + 1`; `Order.IsSymmetricChainDecomp.prod_fin` lifts SCDs inductively with explicit `Multiset` length-split identity; and `Order.exists_isSymmetricChainDecomp_chainProd` proves SCD existence, rank unimodality, Sperner, and strong $r$-Sperner for every finite product of chains.
4. **Non-vacuity witnesses**: positive and negative witnesses on `Fin 2 → Fin 3`.

**Main declarations**

- `Order.chainProdRank`, `Order.rankLayer`, `Order.rankLayerChainProdEquivBoundedWeakCompositions`, `Order.card_rankLayer_chainProdRank_eq_card_boundedWeakCompositions`, `Order.IsSaturatedChain`, `Order.IsSymmetricChain`, `Order.chainMinRank`, `Order.IsSymmetricChainDecomp`.
- `Order.IsSymmetricChainDecomp.card_rankLayer_symm`, `Order.IsSymmetricChainDecomp.card_rankLayer_mono_le_half`, `Order.IsSymmetricChainDecomp.card_rankLayer_anti_ge_half`, `Order.IsSymmetricChainDecomp.card_rankLayer_le_middle`, `Order.IsSymmetricChainDecomp.isModeOfFin_card_rankLayer`, `Order.IsSymmetricChainDecomp.isUnimodalFin_card_rankLayer`, `Order.IsSymmetricChainDecomp.card_eq_card_rankLayer_half`, `Order.IsSymmetricChainDecomp.card_chains_starting_at_zero`, `Order.IsSymmetricChainDecomp.card_chains_starting_at`, `Order.IsSymmetricChainDecomp.count_chain_lengths`, `Order.IsSymmetricChainDecomp.map_card_eq_of_isSymmetricChainDecomp`, `Order.IsSymmetricChainDecomp.card_antichain_le`, `Order.isAntichain_rankLayer`, `Order.centralRankIndices`, `Order.centralRankUnion`, `Order.isChainFree_centralRankUnion`, `Order.IsSymmetricChainDecomp.card_le_of_isChainFree`.
- `Order.nestedHookChain`, `Order.nestedHookStep`, `Order.nestedHookProd`, `Order.IsSymmetricChainDecomp.prod_fin`, `Order.IsSymmetricChainDecomp.map_card_prod_fin`, `Order.exists_isSymmetricChainDecomp_chainProd`, `Order.isUnimodalFin_card_rankLayer_chainProd`, `Order.card_antichain_le_chainProd`, `Order.card_le_of_isChainFree_chainProd`.
- `Order.exists_isSaturatedChain_and_not_fin_two_three`, `Order.exists_isSymmetricChain_and_not_fin_two_three`, `Order.exists_isSymmetricChainDecomp_and_not_fin_two_three`.

**Literature-linked results**

- *theorem, exact match* — The de Bruijn–van Ebbenhorst Tengbergen–Kruyswijk (1951) inductive nested-hook symmetric chain decomposition for finite products of finite chains (divisor lattices). (5 declarations; de Bruijn, van Ebbenhorst Tengbergen & Kruyswijk 1951)
- *theorem, exact match* — Universal consequences of a symmetric chain decomposition: rank symmetry, unimodality, unique chain-length multiplicities, Sperner's theorem, and the strong r-Sperner theorem for finite chain products. (9 declarations; Greene & Kleitman 1976)

**Sources**: [Engel 1997](https://doi.org/10.1017/cbo9780511574719), *Sperner theory*; Stanley 2012, *Enumerative Combinatorics, Volume 1*; [de Bruijn, van Ebbenhorst Tengbergen & Kruyswijk 1951](https://openalex.org/W2097834100), *On the set of divisors of a number*; [Greene & Kleitman 1976](https://doi.org/10.1016/0097-3165(76)90079-0), *Strong versions of Sperner's theorem*


