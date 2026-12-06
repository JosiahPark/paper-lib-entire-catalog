# Transfer Lattice

Area `PaperLib.Order.TransferLattice` of DeepMind's PaperLib: 7 modules, 275 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChainTamari` | 39 | Poset Transport, Saturated Transfer Orders, and the Tamari Lattice Realization on Finite Chains |
| `Decomposition` | 63 | Poset Restriction, Minimal-Fibrant Decomposition, and Bottom Removal for Transfer Orders |
| `Defs` | 55 | Transfer Orders on Partial Orders |
| `Duality` | 47 | Self-Duality of Transfer Order Lattices and Infinite Counterexample |
| `Generation` | 36 | Transfer Closure, the Rubin Construction, and Minimal Generating Sets |
| `GridMaxExtendable` | 15 | Bottom-Row-Maximal and Top-Row-Minimal Grid Transfer Systems |
| `WeakFactorization` | 20 | Weak Factorization Systems and Transfer Orders on Lattices |

### Poset Transport, Saturated Transfer Orders, and the Tamari Lattice Realization on Finite Chains

`PaperLib.Order.TransferLattice.ChainTamari` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/TransferLattice/ChainTamari.lean) · 39 public theorems · 11 definitions · 588 lines

This module establishes finiteness, decidable equality, and order-isomorphism transport (`Order.TransferOrder.congrOrderIso`) for transfer orders on arbitrary partial orders, characterizes saturated transfer orders via the two-out-of-three property and enumerates the `2 ^ n` saturated transfer orders on `Fin (n + 1)`, constructs the canonical order isomorphisms identifying `Order.TransferOrder (Fin (n + 1))` with the Tamari lattice of Pallo bracket vectors `PalloVec (n + 1)` and rooted binary trees `BinaryTree.treesOfNumNodesEq (n + 1)` of Catalan cardinality `catalan (n + 1)`, and provides concrete separation and cardinality witnesses under standard Lean axioms.

**Main declarations**

- `Order.TransferOrder.instFinite`, `Order.TransferOrder.instFintype`, `Order.TransferOrder.instDecidableEq`: finiteness and decidable equality for transfer orders.
- `Order.TransferOrder.congrOrderIso`: functorial order isomorphism `TransferOrder P₁ ≃o TransferOrder P₂` induced by `e : P₁ ≃o P₂`, together with `Order.TransferOrder.congrOrderIso_rel`, `Order.TransferOrder.congrOrderIso_symm_rel`, `Order.TransferOrder.congrOrderIso_apply_rel`, `Order.TransferOrder.congrOrderIso_symm`, `Order.TransferOrder.congrOrderIso_refl`, and `Order.TransferOrder.congrOrderIso_trans`.
- `Order.TransferOrder.IsSaturated`, `Order.TransferOrder.isSaturated_iff_two_of_three`, `Order.TransferOrder.chainTransfer`, `Order.TransferOrder.saturatedFinEquiv`, `Order.TransferOrder.instFintypeSubtypeIsSaturated`, `Order.TransferOrder.card_saturated_fin`: saturated transfer orders, two-out-of-three characterization, covering-step bijection onto `Fin n → Bool`, and the `2 ^ n` enumeration on `Fin (n + 1)`.
- `Order.TransferOrder.upperFinset`, `Order.TransferOrder.upperMax`, `Order.TransferOrder.rel_iff_le_upperMax`, `Order.TransferOrder.toPalloVecFun`, `Order.TransferOrder.toPalloVec`, `Order.TransferOrder.ofPalloVec`, `Order.TransferOrder.finOrderIsoPalloVec`, `Order.TransferOrder.finOrderIsoTrees`, `Order.TransferOrder.card_transferOrder_fin`: upper-interval endpoints on `Fin (n + 1)`, Tamari lattice order isomorphisms with `PalloVec (n + 1)` and `BinaryTree.treesOfNumNodesEq (n + 1)`, and the Catalan count `catalan (n + 1)`.
- `Order.TransferOrder.nontrivial_of_exists_lt`, `Order.TransferOrder.instNontrivialFinTwoProd`, `Order.TransferOrder.exists_not_isSaturated_fin_three`, `Order.TransferOrder.card_transferOrder_fin_three`, `Order.TransferOrder.card_saturated_fin_three`: concrete nontriviality, non-saturation, and cardinality witnesses.

**Literature-linked results**

- *theorem, exact match* — Balchin-Barnes-Roitzheim theorem identifying transfer systems on [n] with the Tamari lattice of Catalan size, and 2^n enumeration of saturated transfer systems. (5 declarations; Balchin, Barnes & Roitzheim 2021; Pallo 1986)

**Sources**: [Associahedra, Tamari Lattices and Relate 2012](https://doi.org/10.1007/978-3-0348-0405-9), *Associahedra, Tamari Lattices and Related Structures*; [Stanley 2012](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Balchin, Barnes & Roitzheim 2021](https://doi.org/10.2140/pjm.2021.315.285), *N∞-operads and associahedra*; [Pallo 1986](https://doi.org/10.1093/comjnl/29.2.171), *Enumerating, Ranking and Unranking Binary Trees*


### Poset Restriction, Minimal-Fibrant Decomposition, and Bottom Removal for Transfer Orders

`PaperLib.Order.TransferLattice.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/TransferLattice/Decomposition.lean) · 63 public theorems · 21 definitions · 1,027 lines

This module develops the structural decomposition theory of transfer orders (`Order.TransferOrder`) on partial orders, meet-semilattices, and lattices:

1. **Maximal-lower-bound poset characterization and separation**: `Order.IsPosetTransferRel` axiomatizes binary relations closed under pullbacks along maximal lower bounds, linked to `Maximal` via `Order.TransferOrder.isMax_iff_maximal`. While `IsPosetTransferRel` implies `Order.IsTransferRel` on every partial order (`Order.IsPosetTransferRel.isTransferRel`) and coincides with `IsTransferRel` both on every meet-semilattice (`Order.isPosetTransferRel_iff_isTransferRel`) and on `Set.Ioi (⊥ : L)` for any bounded-below meet-semilattice (`Order.isPosetTransferRel_ioi_iff_isTransferRel`), adjoining a top element to the four-element bowtie poset `Order.BowtieFour` separates the two notions on general partial orders (`Order.exists_isTransferRel_not_isPosetTransferRel_withTop_bowtieFour`).
2. **Fibrant elements, sub-structures, and duality**: `Order.TransferOrder.IsFibrant`, closure of fibrant elements under binary meets, sublattice structure on `Set.Ici x` (`Order.TransferOrder.iciSublattice`), sub-meet-semilattice structure on the complement `Order.TransferOrder.IciCompl x` (`Order.TransferOrder.iciComplSubsemilatticeInf`), the unique minimal fibrant element `Order.TransferOrder.minFibrant` on finite meet-semilattices with `⊤`, and compatibility with `Order.TransferOrder.dualMap` (`Order.TransferOrder.minFibrant_dualMap`).
3. **Minimal-fibrant decomposition and bottom removal**: restrictions `restrictIci` and `restrictIciCompl`, absence of cross-relations across `(IciCompl R.minFibrant, Set.Ici R.minFibrant)` (`rel_iff_restrict_of_eq_minFibrant`), restriction-closed pairs (`IsRestrictionClosedPair`), disjoint-union reconstruction (`disjUnion`, `decompEquiv`), undirected-connectedness characterization of `IsFibrant ⊥` (`isFibrant_bot_iff_connected`), bottom-removal order isomorphism `removeBotOrderIso` onto `TransferOrder (Set.Ioi (⊥ : L))`, and concrete witnesses on `Fin 2 × Fin 2`.

**Main declarations**

- `Order.IsPosetTransferRel`, `Order.IsPosetTransferRel.isTransferRel`, `Order.TransferOrder.isMax_iff_maximal`, `Order.isPosetTransferRel_iff_isTransferRel`, `Order.isPosetTransferRel_ioi_iff_isTransferRel`, `Order.TransferOrder.rel_of_le_of_rel`.
- `Order.BowtieFour`, `Order.bowtieTopRel`, `Order.isTransferRel_bowtieTopRel`, `Order.not_isPosetTransferRel_bowtieTopRel`, `Order.exists_isTransferRel_not_isPosetTransferRel_withTop_bowtieFour`, `Order.exists_isTransferRel_not_isPosetTransferRel`.
- `Order.TransferOrder.IsFibrant`, `Order.TransferOrder.iciSublattice`, `Order.TransferOrder.iciComplSubsemilatticeInf`, `Order.TransferOrder.IciCompl`, `Order.TransferOrder.minFibrant`, `Order.TransferOrder.minFibrant_dualMap`.
- `Order.TransferOrder.restrictIci`, `Order.TransferOrder.restrictIciCompl`, `Order.TransferOrder.rel_iff_restrict_of_eq_minFibrant`, `Order.TransferOrder.IsRestrictionClosedPair`, `Order.TransferOrder.disjUnion`, `Order.TransferOrder.decompEquiv`.
- `Order.TransferOrder.isFibrant_bot_iff_connected`, `Order.TransferOrder.restrictIoi`, `Order.TransferOrder.addBot`, `Order.TransferOrder.removeBotOrderIso`, `Order.TransferOrder.removeBotEquiv`.
- `Order.TransferOrder.exists_not_isFibrant_bot_fin_two_prod`, `Order.TransferOrder.exists_nontrivial_minFibrant_fin_two_prod`, `Order.TransferOrder.exists_no_inf_in_Ioi_bot_fin_two_prod`.

**Literature-linked results**

- *theorem, close match* — Minimal-fibrant decomposition theorem, bottom-removal bijection for connected transfer orders, and bowtie separation between GLB-pullback and maximal-lower-bound axioms. (7 declarations; Balchin, Barnes & Roitzheim 2021; Balchin, MacBrough & Ormsby 2024)

**Sources**: [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Franchere, Ormsby, Osorno et al. 2022](https://doi.org/10.4310/hha.2022.v24.n2.a6), *Self-duality of the lattice of transfer systems via weak factorization systems*; [Balchin, Barnes & Roitzheim 2021](https://doi.org/10.2140/pjm.2021.315.285), *N∞-operads and associahedra*; [Balchin, MacBrough & Ormsby 2024](https://doi.org/10.1017/s0017089524000211), *The combinatorics of $N_\infty$ operads for $C_{qp^n}$ and $D_{p^n}$*


### Transfer Orders on Partial Orders

`PaperLib.Order.TransferLattice.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/TransferLattice/Defs.lean) · 55 public theorems · 8 definitions · 608 lines

This module introduces transfer orders (also known as transfer systems or indexing systems on posets) on an arbitrary partial order `P`, develops their complete lattice structure and categorical equivalence with multiplicative, base-change-stable morphism properties on the preorder category `P`, defines the downward extension morphism property `TransferOrder.downwardExt`, and provides nontriviality witnesses on `Fin 3`.

**Main declarations**

- `Order.IsTransferRel`: typeclass predicate characterizing binary relations `R : P → P → Prop` that respect `≤`, are reflexive and transitive, and are closed under greatest lower bounds (`IsGLB`).
- `Order.TransferOrder`: bundled transfer order on a partial order `P`, with `@[ext]` extensionality, `Order.TransferOrder.mkOfInf` for meet-semilattices, `Order.TransferOrder.ofRel` from `IsTransferRel`, and `@[simp]`/`@[grind]` relation APIs.
- `Order.TransferOrder.instPartialOrder`, `Order.TransferOrder.instCompleteLattice`: the complete lattice (and bounded order) of transfer orders on `P` ordered by inclusion, with `⊥` equality, `⊤` the ambient order `≤`, pointwise infima, and suprema via infima of upper bounds.
- `Order.TransferOrder.toMorphismProperty`, `Order.isPullback_iff_isGLB`, `Order.TransferOrder.exists_toMorphismProperty_eq_iff`: monotone embedding of `TransferOrder P` into `CategoryTheory.MorphismProperty P` identifying transfer orders with multiplicative, base-change-stable morphism properties.
- `Order.TransferOrder.downwardExtRel`, `Order.TransferOrder.downwardExt`: the downward extension relation `∃ x, z ≤ x ∧ x < y ∧ R.rel x y` and its associated morphism property on `P`.
- `Order.TransferOrder.finThreeZeroOne`, `Order.TransferOrder.bot_lt_finThreeZeroOne`, `Order.TransferOrder.finThreeZeroOne_lt_top`, `Order.TransferOrder.bot_ne_top_finThree`, `Order.TransferOrder.instNontrivialFinThree`: concrete nontriviality witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Pullback-GLB equivalence in preorder categories and classification of transfer orders as multiplicative pullback-stable subcategories. (4 declarations; Rubin 2021; Balchin, Barnes & Roitzheim 2021; Rubin 2020)

**Sources**: Riehl 2017, *Category theory in context*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Balchin, Barnes & Roitzheim 2021](https://doi.org/10.2140/pjm.2021.315.285), *N∞-operads and associahedra*; [Rubin 2020](https://doi.org/10.1017/s001708952000021x), *DETECTING STEINER AND LINEAR ISOMETRIES OPERADS*


### Self-Duality of Transfer Order Lattices and Infinite Counterexample

`PaperLib.Order.TransferLattice.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/TransferLattice/Duality.lean) · 47 public theorems · 7 definitions · 605 lines

This module develops the order-reversing duality `Order.TransferOrder.dualMap` induced by a poset duality `e : P ≃o Pᵒᵈ` on a lattice `P`, its identification with opposite-category weak factorization system transport on finite lattices, the order anti-isomorphism `Order.TransferOrder.dualOrderIso` on finite self-dual lattices, its explicit downward-extension characterization, concrete computations on `Fin 3`, and the sharpness counterexample on `unitInterval` showing that `[Finite P]` cannot be dropped.

**Main declarations**

- `Order.dualInv`, `Order.dualOpEquiv`: inverse duality `P ≃o Pᵒᵈ` and the categorical equivalence `Pᵒᵖ ≌ P` associated with `e : P ≃o Pᵒᵈ`.
- `Order.TransferOrder.dualMap`, `Order.TransferOrder.dualMap_rel_iff`, `Order.TransferOrder.dualMap_rel_iff_of_involutive`, `Order.TransferOrder.dualMap_antitone`, `Order.TransferOrder.dualMap_bot`, `Order.TransferOrder.dualMap_top`: the explicit duality map on `TransferOrder P` for an arbitrary lattice `P`, together with its categorical identifications `Order.TransferOrder.toMorphismProperty_dualMap_eq_inverseImage`, `Order.TransferOrder.toMorphismProperty_dualMap_eq_map`, and `Order.TransferOrder.toMorphismProperty_dualMap_eq_compl_map_downwardExt`.
- `Order.TransferOrder.instIsWeakFactorizationSystem_dualMap`, `Order.TransferOrder.dualMap_eq_wfs_op_dual`, `Order.TransferOrder.dualMap_eq_wfs_op_map`, `Order.TransferOrder.dualMap_dualMap_dualInv`, `Order.TransferOrder.dualMap_dualMap_of_involutive`, `Order.TransferOrder.dualOrderIso`: on a finite lattice `P`, `dualMap` coincides with weak factorization system opposite-dual transport and defines an order isomorphism `TransferOrder P ≃o (TransferOrder P)ᵒᵈ` that is an involution whenever `e` is involutive.
- `Order.finChainDual`, `Order.TransferOrder.dualMap_finThreeZeroOne`, `Order.TransferOrder.dualMap_finThreeZeroLe`, `Order.TransferOrder.dualMap_finThreeOneTwo`, `Order.TransferOrder.finThreeZeroOne_ne_finThreeZeroLe`: finite `[Nontrivial]` witnesses on `Fin 3`.
- `Order.unitIntervalDual`, `Order.unitIntervalTransfer`, `Order.unitIntervalTransfer_ne_top`, `Order.downwardExtRel_unitIntervalTransfer`, `Order.dualMap_unitIntervalTransfer`, `Order.dualMap_top_unitInterval`, `Order.dualMap_unitIntervalTransfer_eq_dualMap_top`, `Order.dualMap_dualMap_unitIntervalTransfer`, `Order.dualMap_dualMap_unitIntervalTransfer_ne`, `Order.not_hasFactorization_unitIntervalTransfer`: sharpness counterexample on `unitInterval` demonstrating that without `[Finite P]`, factorization and bijectivity/involutivity of `dualMap` fail.

**Literature-linked results**

- *theorem, exact match* — Franchere-Ormsby-Osorno-Qin-Waugh self-duality theorem for transfer lattices on finite self-dual lattices, WFS interpretation, and non-involutivity counterexample on [0,1]. (7 declarations; Franchere, Ormsby, Osorno et al. 2022)

**Sources**: [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Franchere, Ormsby, Osorno et al. 2022](https://doi.org/10.4310/hha.2022.v24.n2.a6), *Self-duality of the lattice of transfer systems via weak factorization systems*


### Transfer Closure, the Rubin Construction, and Minimal Generating Sets

`PaperLib.Order.TransferLattice.Generation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/TransferLattice/Generation.lean) · 36 public theorems · 7 definitions · 511 lines

Flags: 1 formalization caveat

This module develops generation theory for transfer orders on a partial order `P`: the transfer closure operator `Order.transferClosure`, Rubin's explicit reflexive-transitive restriction construction on a meet-semilattice `P`, generating sets, minimal generating sets, the minimal generating number `Order.TransferOrder.minGenNumber`, and exact witness computations on `Fin 3`.

**Main declarations**

- `Order.transferClosure`: the least transfer order containing a relation `F : P → P → Prop`, together with `Order.le_transferClosure`, `Order.transferClosure_le_iff`, `Order.transferClosure_mono`, `Order.transferClosure_rel`, `Order.transferClosure_transferClosure`, `Order.transferClosure_false`, `Order.transferClosure_eq`, `Order.transferClosure_le`, `Order.transferClosure_sup`, and `Order.transferClosure_erase_diag`.
- `Order.transferClosure_eq_reflTransGen_restrict`: Rubin's explicit characterization of `(transferClosure F).rel` on a meet-semilattice `P` as the reflexive-transitive closure of single-step meet restrictions.
- `Order.TransferOrder.IsGeneratingSet`, `Order.TransferOrder.minGenNumber`, `Order.TransferOrder.IsMinGenSet`: generating sets, minimal generating sets, and minimal generating numbers of transfer orders, with `Order.TransferOrder.minGenNumber_le_of_isGeneratingSet`, `Order.TransferOrder.IsMinGenSet.ncard_eq`, `Order.TransferOrder.IsMinGenSet.lt_of_rel`, `Order.TransferOrder.exists_isMinGenSet`, `Order.TransferOrder.minGenNumber_bot`, and `Order.TransferOrder.minGenNumber_eq_zero_iff`.
- `Order.TransferOrder.finThreeOneTwo`, `Order.TransferOrder.finThreeZeroLe`, `Order.TransferOrder.minGenNumber_bot_finThree`, `Order.TransferOrder.minGenNumber_finThreeZeroOne`, `Order.TransferOrder.minGenNumber_top_finThree`: explicit minimal generating number computations on `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Rubin's inductive restriction-followed-by-transitive-closure theorem for generated transfer systems and minimal generating number calculations on Fin 3. (5 declarations; Rubin 2021; Rubin 2020)

**Sources**: [Balchin, Barnes & Roitzheim 2021](https://doi.org/10.2140/pjm.2021.315.285), *N∞-operads and associahedra*; [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Rubin 2020](https://doi.org/10.1017/s001708952000021x), *DETECTING STEINER AND LINEAR ISOMETRIES OPERADS*


### Bottom-Row-Maximal and Top-Row-Minimal Grid Transfer Systems

`PaperLib.Order.TransferLattice.GridMaxExtendable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/TransferLattice/GridMaxExtendable.lean) · 15 public theorems · 10 definitions · 406 lines

Flags: states conjecture(s)

This module studies bottom-row-maximal (`Order.TransferOrder.IsBotRowMax`) and top-row-minimal (`Order.TransferOrder.IsTopRowBot`) categorical transfer systems on the $2 \times (n + 1)$ grid poset `Fin 2 × Fin (n + 1)`, proves their self-duality bijection and equinumerosity, formulates the open rooted-subtree enumeration conjecture of Scott Balchin, Ethan MacBrough, and Kyle Ormsby (*Glasgow Mathematical Journal* 66 (2024), 382–398), and proves the `n = 0` and `n = 1` base cases unconditionally under standard Lean axioms.

**Main declarations**

- `Order.TransferOrder.IsBotRowMax`, `Order.TransferOrder.isBotRowMax_def`, `Order.TransferOrder.isBotRowMax_iff`, `Order.TransferOrder.isBotRowMax_iff_forall_bot_rel`, `Order.TransferOrder.top_isBotRowMax`, `Order.TransferOrder.instFintypeSubtypeIsBotRowMax`: transfer systems on `Fin 2 × Fin (n + 1)` containing every relation along the bottom row.
- `Order.TransferOrder.IsTopRowBot`, `Order.TransferOrder.isTopRowBot_def`, `Order.TransferOrder.isTopRowBot_iff`, `Order.TransferOrder.bot_isTopRowBot`, `Order.TransferOrder.instFintypeSubtypeIsTopRowBot`: transfer systems on `Fin 2 × Fin (n + 1)` whose restriction to the top row is discrete.
- `Order.TransferOrder.isBotRowMaxEquivIsTopRowBot`, `Order.TransferOrder.card_isBotRowMax_eq_card_isTopRowBot`: self-duality equivalence and cardinality equality between bottom-row-maximal and top-row-minimal transfer systems.
- `Order.TransferOrder.GridMaxExtendableConjecture`, `Order.TransferOrder.gridMaxExtendableConjecture_def`, `Order.TransferOrder.gridMaxExtendableConjecture_iff`, `Order.TransferOrder.GridMaxExtendableConjecture.card_isTopRowBot`: canonical `Prop` statement of the Balchin–MacBrough–Ormsby rooted-subtree enumeration conjecture and its dual corollary.
- `Order.TransferOrder.card_isBotRowMax_zero`, `Order.TransferOrder.card_isTopRowBot_zero`, `Order.TransferOrder.card_isBotRowMax_one`, `Order.TransferOrder.card_isTopRowBot_one`: unconditional proofs of the `n = 0` (count `2`) and `n = 1` (count `7`) cases.

**Literature-linked results**

- *theorem, exact match* — Equinumerosity of bottom-row-maximal and top-row-minimal grid transfer systems with base values for n = 0, 1. (4 declarations; Balchin, MacBrough & Ormsby 2024)
- *conjecture, exact match* — Balchin-MacBrough-Ormsby rooted-subtree enumeration conjecture for top-row-minimal / bottom-row-maximal grid transfer systems on [1] x [n]. (1 declaration; Balchin, MacBrough & Ormsby 2024)

**Sources**: [Rubin 2021](https://doi.org/10.2140/agt.2021.21.3513), *Combinatorial N∞ operads*; [Balchin, MacBrough & Ormsby 2024](https://doi.org/10.1017/s0017089524000211), *The combinatorics of $N_\infty$ operads for $C_{qp^n}$ and $D_{p^n}$*


### Weak Factorization Systems and Transfer Orders on Lattices

`PaperLib.Order.TransferLattice.WeakFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/TransferLattice/WeakFactorization.lean) · 20 public theorems · 3 definitions · 418 lines

This module establishes the correspondence between transfer orders on a lattice `P` and weak factorization systems (`CategoryTheory.MorphismProperty.IsWeakFactorizationSystem`) on the associated preorder category `P`.

**Main declarations**

- `Order.hasLiftingProperty_iff_le`: elementary characterization of `HasLiftingProperty` in a preorder category `P` in terms of `≤`.
- `Order.isStableUnderRetracts_of_partialOrder`: in a partial order category `P`, every morphism property is automatically closed under arrow retracts.
- `Order.transferOrderOfWFS`, `Order.toMorphismProperty_transferOrderOfWFS`: the transfer order determined by the right class `R` of any weak factorization system `(L, R)` on a partial order `P`.
- `Order.TransferOrder.toMorphismProperty_llp_apply`, `Order.TransferOrder.toMorphismProperty_llp_eq_compl_downwardExt`: explicit characterization of the left lifting class `R.toMorphismProperty.llp` on an arbitrary lattice `P` as the complement `R.downwardExtᶜ` of the downward extension morphism property.
- `Order.TransferOrder.instHasFactorization_llp_toMorphismProperty`, `Order.TransferOrder.instIsWeakFactorizationSystem_llp_toMorphismProperty`, `Order.TransferOrder.eq_llp_of_isWeakFactorizationSystem`, `Order.TransferOrder.existsUnique_isWeakFactorizationSystem`: existence and uniqueness of the weak factorization system `(R.toMorphismProperty.llp, R.toMorphismProperty)` for any transfer order `R` on a finite lattice `P`.
- `Order.transferOrderEquivWFS`, `Order.transferOrderEquivLeftWFS`: order isomorphism between `TransferOrder P` and right classes of weak factorization systems on a finite lattice `P`, and the induced order anti-isomorphism with left classes via `PaperLib.CategoryTheory.MorphismProperty.wfsOrderIso`.

**Literature-linked results**

- *theorem, exact match* — Lifting-property characterization on finite lattices and unique WFS correspondence with transfer systems. (6 declarations; Franchere, Ormsby, Osorno et al. 2022; Adámek, Herrlich, Rosický & Tholen 2002)

**Sources**: [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Franchere, Ormsby, Osorno et al. 2022](https://doi.org/10.4310/hha.2022.v24.n2.a6), *Self-duality of the lattice of transfer systems via weak factorization systems*; [Adámek, Herrlich, Rosický & Tholen 2002](https://doi.org/10.1023/a:1015270120061), *Weak Factorization Systems and Topological Functors*


