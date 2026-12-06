# Covering

Area `PaperLib.Topology.Covering` of DeepMind's PaperLib: 12 modules, 774 public theorems, 161 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Degree` | 46 | Covering Degree, Finite-Cover Towers, Deck Divisibility, and the Normalizer Theorem |
| `DoubleCover` | 83 | Double Covers, Sheet-Exchange Involutions, and Free Hausdorff Involutions |
| `FiberProduct` | 127 | Fiber Products, Base Change, Induced Deck Actions, and Self-Pullback Trivializations |
| `GraphQuotient` | 53 | Quotient-Covering Subgroup Towers, Metric Graph Orbit Quotients, and Degree-Sum Coverings |
| `InvolutionQuotient` | 15 | Fundamental Groups and Smooth Manifold Quotients of Free Involutions |
| `MonodromyOrbit` | 75 | Fundamental-Groupoid Orbit Decomposition, Deck Equivariance, and Fixed Points of Monodromy |
| `Permanence` | 91 | Topological Permanence, Products, Coproducts, and Non-Hausdorff Covering Quotients |
| `ProperHomeomorph` | 38 | Proper Local Homeomorphisms, Munkres' Criterion, and Invariance-of-Domain Gluing |
| `Section` | 54 | Sections, Sheet Splitting, Monodromy Fixed Points, and Global Triviality of Covering Maps |
| `Semicovering/Basic` | 89 | Semicovering Maps and Compact-Open Lifting |
| `Semicovering/Monodromy` | 70 | Semicovering Monodromy and the Quasitopological Fundamental Group |
| `UniversalCoverCriteria` | 33 | Universal Covering Criteria, Covering-Theoretic Simple Connectivity, and Obstructions |

### Covering Degree, Finite-Cover Towers, Deck Divisibility, and the Normalizer Theorem

`PaperLib.Topology.Covering.Degree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/Degree.lean) · 46 public theorems · 6 definitions · 896 lines

This module develops the quantitative theory of `IsCoveringMap.degree` and `TauCeti.IsFiniteCover` on top of `TauCeti.Topology.Covering` and `TauCeti.AlgebraicTopology.UniversalCover`, guarding `Nat.card`'s totalized value `0` on both empty and infinite fibres and eliminating unnecessary connectedness or universal-cover hypotheses on the base space.

**Main declarations**

- `TauCeti.IsFiniteCover.degree_pos`, `IsCoveringMap.isFiniteCover_iff_degree_pos`, `IsCoveringMap.isFiniteCover_iff_degree_pos_of_preconnected`: positivity characterizations of finite covers via `IsCoveringMap.degree`.
- `isHomeomorph_iff_isCoveringMap_and_bijective`, `IsCoveringMap.isHomeomorph_iff_degree_eq_one`, `IsCoveringMap.isHomeomorph_iff_degree_eq_one_of_preconnected`: covering-map and degree-one characterizations of homeomorphisms.
- `compFiberEquiv`, `compFiberEquiv_def`, `compFiberEquiv_apply`, `compFiberEquiv_symm_apply`, `Cardinal.lift_mk_preimage_comp_singleton`, `Cardinal.mk_preimage_comp_singleton`: composite fibre sigma-equivalence and cardinal sum identities.
- `IsCoveringMap.degree_comp_eq_finsum`, `TauCeti.IsFiniteCover.degree_comp_eq_finsum`, `IsCoveringMap.degree_comp`, `TauCeti.IsFiniteCover.degree_comp`: guarded `finsum` and preconnected multiplicative tower degree formulas.
- `TauCeti.IsFiniteCover.of_comp_left`, `TauCeti.IsFiniteCover.of_comp_right`, `TauCeti.IsFiniteCover.of_comp_left_of_preconnected`, `TauCeti.IsFiniteCover.of_comp_right_of_connected`: tower cancellation of finite covers.
- `IsCoveringMap.finite_deck`, `IsCoveringMap.natCard_deck_pos`, `IsCoveringMap.degree_eq_natCard_fiberOrbitQuotient_mul_natCard_deck`, `IsCoveringMap.natCard_deck_dvd_degree`, `TauCeti.IsFiniteCover.finite_deck`, `TauCeti.IsFiniteCover.natCard_deck_pos`, `TauCeti.IsFiniteCover.degree_eq_natCard_fiberOrbitQuotient_mul_natCard_deck`, `TauCeti.IsFiniteCover.natCard_deck_dvd_degree`, `TauCeti.IsFiniteCover.isRegular_iff_natCard_deck_eq_degree`, `TauCeti.IsFiniteCover.subsingleton_deck_or_isRegular_of_prime_degree`: deck-order divisibility, numerical regularity criterion, and prime-degree dichotomy.
- `IsCoveringMap.deckMulEquivNormalizerQuotientOp`, `IsCoveringMap.deckMulEquivNormalizerQuotientOp_symm_op_mk_smul`, `IsCoveringMap.deckMulEquivNormalizerQuotientOp_apply_eq_op_mk_iff`, `IsCoveringMap.deckMulEquivNormalizerQuotient`, `IsCoveringMap.deckMulEquivNormalizerQuotient_apply_eq_mk_iff`, `IsCoveringMap.deckMulEquivNormalizerQuotient_symm_mk_smul`: universal-cover-free normalizer isomorphisms for `deck p`.
- `AddCircle.isFiniteCover_nsmul`, `AddCircle.degree_nsmul`, `AddCircle.isRegular_nsmul`, `AddCircle.degree_nsmul_three_comp_two`, `AddCircle.isRegular_nsmul_three_comp_two`, `addCircleInfFiberProj`, `addCircleInfFiberProj_def`, `addCircleInfFiberProj_inl`, `addCircleInfFiberProj_inr`, `isCoveringMap_addCircleInfFiberProj`, `isFiniteCover_prodFst_bool`, `degree_comp_addCircleInfFiberProj_eq_zero`, `finsum_degree_addCircleInfFiberProj_eq_one`, `exists_nontrivial_degree_comp_ne_finsum`: nontrivial tower witnesses and infinite-fibre sharpness witness.

**Literature-linked results**

- *theorem, exact match* — Tower fiber decomposition equivalence, normalizer-quotient group isomorphisms for the deck group Deck(p) ≃* (N_G(H)/H)ᵒᵖ, and infinite-fiber disconnected circle witness. (4 declarations; Hatcher 2001; Spanier 1981)
- *theorem, exact match* — Degree-one homeomorphism criterion, tower degree formula, normalizer-quotient deck group representation, and circle multiplication-by-n degree witnesses. (6 declarations; Hatcher 2001; Munkres 2000; Spanier 1981)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Double Covers, Sheet-Exchange Involutions, and Free Hausdorff Involutions

`PaperLib.Topology.Covering.DoubleCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/DoubleCover.lean) · 83 public theorems · 10 definitions · 1,010 lines

This module develops the topological and deck-group theory of two-sheeted covering maps (`IsDoubleCover`) on arbitrary topological spaces, establishes unconditional regularity via the canonical sheet-exchange involution without connectedness or separation hypotheses, proves the converse quotient construction for fixed-point-free continuous involutions on Hausdorff spaces, and exhibits connected, disconnected, and higher-degree witnesses on `AddCircle (1 : ℝ)`.

**Main declarations**

- `IsDoubleCover`, `isDoubleCover_def`, `isDoubleCover_iff`, `isDoubleCover_iff_exists_degree_eq_two`: two-sheeted covering maps and degree-two characterizations.
- `IsDoubleCover.isCoveringMap`, `IsDoubleCover.surjective`, `IsDoubleCover.isOpenQuotientMap`, `IsDoubleCover.isFiniteCover`, `IsDoubleCover.degree_eq_two`, `IsDoubleCover.of_natCard_fiber_eq_two`, `IsDoubleCover.comp_homeomorph_iff`, `IsDoubleCover.homeomorph_comp_iff`, `IsDoubleCover.prod_fst_of_natCard_eq_two`: structural properties, single-fiber criterion over preconnected bases, homeomorphism invariance, and trivial two-sheeted products.
- `IsDoubleCover.existsUnique_other_sheet`, `IsDoubleCover.sheetSwapFun`, `IsDoubleCover.proj_eq_iff_eq_or_eq_sheetSwapFun`, `IsDoubleCover.continuous_sheetSwapFun`, `IsDoubleCover.sheetSwapHomeomorph`, `IsDoubleCover.sheetSwap`, `IsDoubleCover.proj_eq_iff_eq_or_eq_sheetSwap`: the canonical fixed-point-free sheet-exchange involution of a double cover, proved continuous without separation or connectedness hypotheses.
- `IsDoubleCover.isQuotientCoveringMap_zpowers_sheetSwap`, `IsDoubleCover.isRegular`, `IsDoubleCover.zpowersSheetSwapMulEquiv`, `IsDoubleCover.isQuotientCoveringMap_deck_iff`, `IsDoubleCover.isQuotientCoveringMap_deck_of_preconnectedSpace`, `IsDoubleCover.isQuotientCoveringMap_deck`, `IsDoubleCover.deck_eq_pair_of_preconnectedSpace`, `IsDoubleCover.deck_eq_pair`, `IsDoubleCover.deckMulEquivOfPreconnectedSpace`, `IsDoubleCover.deckMulEquiv`: unconditional quotient-covering presentation over the cyclic group generated by `sheetSwap`, unconditional `TauCeti.Deck.IsRegular` regularity, sharp equivalence `IsQuotientCoveringMap p (deck p) ↔ PreconnectedSpace X`, and explicit identifications `Multiplicative (ZMod 2) ≃* deck p` over preconnected bases and total spaces.
- `Homeomorph.mem_zpowers_iff_eq_one_or_eq`, `Homeomorph.finite_zpowers_of_involutive`, `Homeomorph.natCard_zpowers_le_two`, `Homeomorph.zpowersMulEquivZMod2`, `Homeomorph.properlyDiscontinuousSMul_zpowers`, `Homeomorph.exists_isOpen_disjoint_image`, `Homeomorph.exists_nhds_smul_disjoint_zpowers`, `Homeomorph.t2Space_orbitRelQuotient_zpowers`, `Homeomorph.isQuotientCoveringMap_orbitRelQuotient_zpowers`, `Homeomorph.isDoubleCover_orbitRelQuotient_zpowers`, `Homeomorph.sheetSwapHomeomorph_orbitRelQuotient_zpowers`: orbit quotients of fixed-point-free continuous involutions on Hausdorff spaces are Hausdorff double covers whose sheet-exchange homeomorphism recovers the given involution.
- `AddCircle.isDoubleCover_two_nsmul`, `AddCircle.sheetSwapFun_two_nsmul`, `AddCircle.sheetSwapHomeomorph_two_nsmul`, `AddCircle.isDoubleCover_prod_fst_zmod2`, `AddCircle.not_preconnectedSpace_prod_zmod2`, `AddCircle.isFiniteCover_three_nsmul`, `AddCircle.not_isDoubleCover_three_nsmul`, `IsDoubleCover.isDoubleCover_prod_fst_bool_zmod2`, `IsDoubleCover.not_isQuotientCoveringMap_deck_bool_zmod2`: connected, disconnected, and negative witnesses on `[Nontrivial]` carriers.

**Literature-linked results**

- *theorem, exact match* — Two-sheeted covering predicate, canonical sheet-exchange homeomorphism and deck involution, and group isomorphisms identifying Deck(p) with Multiplicative (ZMod 2). (8 declarations; Hatcher 2001; Lee 2012)
- *theorem, exact match* — Degree-two characterization, Hausdorff quotient double cover under free involutions, and failure of full Deck(p)-quotient regularity on disconnected double covers. (6 declarations; Hatcher 2001; Munkres 2000; Lee 2012)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Fiber Products, Base Change, Induced Deck Actions, and Self-Pullback Trivializations

`PaperLib.Topology.Covering.FiberProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/FiberProduct.lean) · 127 public theorems · 18 definitions · 1,071 lines

This module develops the topological and deck-group theory of fiber products `Function.Pullback f g` for covering maps on top of `Mathlib.Data.Set.Prod` and `TauCeti.Topology.Covering.Pullback`, working on canonical carriers without connectedness, finiteness, surjectivity, or separation assumptions unless mathematically required. It establishes symmetry, identity base change, pullback pasting, universal lifts, and the section-lift correspondence; constructs second-projection and joint base covering maps (intersecting evenly covered neighborhoods $U_1 \cap U_2$ directly with zero finiteness or surjectivity hypotheses) with cardinal, `@[simp]` `Set.ncard`, and degree formulas; proves base-change stability for `TauCeti.IsFiniteCover`, `IsDoubleCover`, `IsGloballyTrivial`, and `TauCeti.Deck.IsRegular`; splits self-pullbacks along `Function.pullbackDiagonal g` and constructs `IsQuotientCoveringMap.pullbackSelfHomeomorph : Z × G ≃ₜ g.PullbackSelf` via `IsLocalHomeomorph.toHomeomorphOfBijective`; and exhibits `[Nontrivial]` circle witnesses.

**Main declarations**

- `Function.Pullback.base`, `Function.Pullback.commHomeomorph`, `Function.Pullback.idLeftHomeomorph`, `Function.Pullback.idRightHomeomorph`, `Function.Pullback.pasteHomeomorph`, `Function.Pullback.lift`, `Function.Pullback.continuousLiftEquiv`, `Function.Pullback.sectionEquivLift`.
- `Function.Pullback.sndPreimageEquiv`, `Function.Pullback.basePreimageEquiv`, `IsEvenlyCovered.pullback_snd`, `IsCoveringMap.pullback_snd`, `IsEvenlyCovered.pullback_base`, `IsCoveringMap.pullback_base`, `IsCoveringMap.degree_pullback_fst`, `IsCoveringMap.degree_pullback_snd`, `IsCoveringMap.degree_pullback_base`, `TauCeti.IsFiniteCover.pullback_base`, `IsDoubleCover.pullback_fst`, `IsGloballyTrivial.pullback_fst`.
- `Function.Pullback.deckMapFst`, `Function.Pullback.deckPullbackFstHom`, `TauCeti.Deck.IsRegular.pullback_fst`, `IsCoveringMap.isClopen_pullbackDiagonal`, `IsCoveringMap.domRestrict_compl_pullbackDiagonal`, `IsQuotientCoveringMap.pullbackSelfHomeomorph`, `IsQuotientCoveringMap.isGloballyTrivial_pullbackSelf`, `IsDoubleCover.isGloballyTrivial_pullbackSelf`.

**Literature-linked results**

- *theorem, exact match* — Symmetry, identity, and pasting homeomorphisms of topological pullbacks, universal lift/section bijections, induced deck homomorphism, and canonical trivialization Pullback p p ≃ₜ E × G. (7 declarations; Hatcher 2001; Spanier 1981; Bourbaki 1989)
- *theorem, exact match* — Global triviality of self-pullbacks of regular and double coverings and degree computation for circle fiber products. (5 declarations; Hatcher 2001; Spanier 1981; Bourbaki 1989)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*


### Quotient-Covering Subgroup Towers, Metric Graph Orbit Quotients, and Degree-Sum Coverings

`PaperLib.Topology.Covering.GraphQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/GraphQuotient.lean) · 53 public theorems · 17 definitions · 1,261 lines

This module develops three complementary facets of covering theory for group quotients and graphs:

1. **General quotient-covering subgroup towers and monodromy functoriality** (`IsQuotientCoveringMap`): for a quotient covering map `qG : E → BG` by `G` factoring through an intermediate quotient covering map `qH : E → BH` by a subgroup `H ≤ G`, the induced map `p : BH → BG` is a covering map (`isCoveringMap_subgroupQuotientTower`), its fibers identify canonically with the coset space `G ⧸ H` (`subgroupQuotientTowerFiberEquiv`), giving degree `H.index` (`degree_subgroupQuotientTower`) and finite-cover status under `[H.FiniteIndex]` (`isFiniteCover_subgroupQuotientTower`), and the quotient-covering monodromy homomorphisms and isomorphisms intertwine along `FundamentalGroup.map` via `H.subtype` (`monodromyGroupHom_comp_tower`, `monodromyGroupMulEquiv_comp_tower`).
2. **Combinatorial actions and metric graph orbit quotients** (`MetricGraph`): for a group `Γ` acting combinatorially on a rayless metric multigraph `G : MetricGraph V BEdge Empty` (`MetricGraph.CombAction`), each group element acts by a global metric isometry on `G.Point` (`CombAction.isometryEquiv`), and the combinatorial quotient `G.orbitQuotient Γ` inherits a natural metric projection `orbitQuotientMk Γ : G.Point → (G.orbitQuotient Γ).Point`. When `Γ` acts freely on vertices and `G` has edge lengths bounded below by `ℓ₀ > 0`, non-identity elements displace every point by at least `ℓ₀ / 3` (`CombAction.le_dist_smul_of_ne_one`), segment walks lift preserving length (`exists_segWalk_lift_orbitQuotientMk`), `orbitQuotientMk` realizes the infimal-orbit metric, admits uniform local isometry radius `ℓ₀ / 12` (`hasUniformLocalIsometryRadius_orbitQuotientMk`), is a covering and quotient covering map (`isCoveringMap_orbitQuotientMk`, `isQuotientCoveringMap_orbitQuotientMk`), and every subgroup `H ≤ Γ` induces an intermediate covering tower `G.orbitQuotient H → G.orbitQuotient Γ` (`isCoveringMap_orbitQuotientTowerMap`, `isFiniteCover_orbitQuotientTowerMap`, `monodromyGroupHom_orbitQuotientTowerMap`, `monodromyGroupMulEquiv_orbitQuotientTowerMap`).
3. **Average-degree locally-injective coverings of generalized graphs** (`PaperLib.SemiEdgeGraph`): a vertex-surjective, locally dart-injective morphism `(f, g) : G₁ → G₂` into a finite `d`-regular generalized graph satisfying the global dart-count bound `|V₁| * d ≤ |D₁|` forces `G₁` to be `d`-regular and promotes `(f, g)` to a `PaperLib.SemiEdgeGraph.CoveringMap G₁ G₂` (`PaperLib.SemiEdgeGraph.coveringMapOfInjOnDartSetOfCardLe`), illustrated by a $2$-sheeted covering from the $2$-regular dipole to the $1$-loop bouquet (`PaperLib.SemiEdgeGraph.dipoleTwoCoveringBouquet`).

**Main declarations**

- `IsQuotientCoveringMap.monodromyGroupHom_of_smul_eq`, `IsQuotientCoveringMap.isCoveringMap_subgroupQuotientTower`, `IsQuotientCoveringMap.subgroupQuotientTowerFiberEquiv`, `IsQuotientCoveringMap.degree_subgroupQuotientTower`, `IsQuotientCoveringMap.isFiniteCover_subgroupQuotientTower`, `IsQuotientCoveringMap.monodromyGroupHom_comp_tower`, `IsQuotientCoveringMap.monodromyGroupMulEquiv_comp_tower`
- `MetricGraph.CombAction`, `MetricGraph.pointMulAction`, `MetricGraph.orbitQuotient`, `MetricGraph.orbitQuotientMk`, `MetricGraph.CombAction.le_dist_smul_of_ne_one`, `MetricGraph.dist_orbitQuotientMk_eq_iInf`, `MetricGraph.hasUniformLocalIsometryRadius_orbitQuotientMk`, `MetricGraph.isCoveringMap_orbitQuotientMk`, `MetricGraph.isQuotientCoveringMap_orbitQuotientMk`, `MetricGraph.orbitQuotientTowerMap`, `MetricGraph.isCoveringMap_orbitQuotientTowerMap`, `MetricGraph.isFiniteCover_orbitQuotientTowerMap`, `MetricGraph.monodromyGroupHom_orbitQuotientTowerMap`, `MetricGraph.monodromyGroupMulEquiv_orbitQuotientTowerMap`
- `PaperLib.SemiEdgeGraph.degree_eq_of_injOn_dartSet_of_card_le`, `PaperLib.SemiEdgeGraph.coveringMapOfInjOnDartSetOfCardLe`, `PaperLib.SemiEdgeGraph.dipoleTwoCoveringBouquet`

**Literature-linked results**

- *theorem, close match* — Subgroup quotient covering towers, isometric combinatorial group actions and orbit quotients of metric graphs, and dart-injective semi-edge graph coverings. (9 declarations; Hatcher 2001; Spanier 1981)
- *theorem, close match* — Covering-map property, index-equal sheet degree, and monodromy functoriality of subgroup orbit towers and metric/combinatorial graph coverings. (7 declarations; Hatcher 2001; Spanier 1981)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Fundamental Groups and Smooth Manifold Quotients of Free Involutions

`PaperLib.Topology.Covering.InvolutionQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/InvolutionQuotient.lean) · 15 public theorems · 8 definitions · 625 lines

This module extends the topological double-cover theory of `PaperLib.Topology.Covering.DoubleCover` in three directions:

1. **Deck and fundamental groups of free Hausdorff involution quotients**: for a fixed-point-free involutive self-homeomorphism `τ : E ≃ₜ E` of a Hausdorff space `E`, the double cover `q : E → MulAction.orbitRel.Quotient (Subgroup.zpowers τ) E` is unconditionally regular (`PaperLib.Topology.Covering.isRegular_orbitRelQuotient_zpowers`), has deck group isomorphic to `Multiplicative (ZMod 2)` when `E` is nonempty and preconnected (`PaperLib.Topology.Covering.orbitRelQuotientDeckZMod2Equiv`), and when `E` is simply connected yields an isomorphism `FundamentalGroup (MulAction.orbitRel.Quotient (Subgroup.zpowers τ) E) x₀ ≃*` `Multiplicative (ZMod 2)` of cardinality `2` (`PaperLib.Topology.Covering.orbitRelQuotientFundamentalGroupZMod2Equiv`, `PaperLib.Topology.Covering.natCard_fundamentalGroup_orbitRelQuotient`).
2. **Smooth manifold structure on free smooth involution quotients**: when `τ` acts by `C^n` maps on a Hausdorff locally compact `C^n` manifold `M`, the cyclic subgroup `Subgroup.zpowers τ` acts continuously, freely, properly discontinuously, and by `C^n` diffeomorphisms (`PaperLib.Topology.Covering.continuousConstSMul_zpowers`, `PaperLib.Topology.Covering.isCancelSMul_zpowers`, `PaperLib.Topology.Covering.contMDiffConstSMul_zpowers`), so `TauCeti.instIsManifoldQuotient` and `TauCeti.isLocalDiffeomorph_quotientMk` endow the orbit quotient with a `C^n` manifold structure for which the quotient projection is a `C^n` local diffeomorphism (`PaperLib.Topology.Covering.orbitRelQuotientChartedSpace`, `PaperLib.Topology.Covering.isManifold_orbitRelQuotient_zpowers`, `PaperLib.Topology.Covering.isLocalDiffeomorph_orbitRelQuotientMk_zpowers`, `PaperLib.Topology.Covering.contMDiff_orbitRelQuotientMk_zpowers`).
3. **Non-vacuity and sharpness witnesses on `S²`**: unnamed `example` checks on `Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1` verify non-vacuity via the antipodal involution `x ↦ -x` (yielding `ℝP² = S² / ⟨-id⟩`, a nonempty compact Hausdorff `C^ω` `2`-manifold whose projection is a smooth local diffeomorphism and regular double cover with fundamental group `≃* Multiplicative (ZMod 2)` of cardinality `2`), sharpness of fixed-point-freeness via coordinate reflection fixing `(0, 1, 0)`, and sharpness of connectedness via coordinate swap on `S² ⊕ S²`.

**Main declarations**

- `PaperLib.Topology.Covering.isRegular_orbitRelQuotient_zpowers`, `PaperLib.Topology.Covering.orbitRelQuotientDeckZMod2Equiv`, `PaperLib.Topology.Covering.orbitRelQuotientDeckZMod2Equiv_def`, `PaperLib.Topology.Covering.orbitRelQuotientDeckZMod2Equiv_symm_ofAdd_one`, `PaperLib.Topology.Covering.orbitRelQuotientDeckZMod2Equiv_sheetSwap`, `PaperLib.Topology.Covering.deck_orbitRelQuotient_comm`, `PaperLib.Topology.Covering.orbitRelQuotientFundamentalGroupZMod2EquivOfLift`, `PaperLib.Topology.Covering.orbitRelQuotientFundamentalGroupZMod2EquivOfLift_def`, `PaperLib.Topology.Covering.orbitRelQuotientFundamentalGroupZMod2Equiv`, `PaperLib.Topology.Covering.natCard_fundamentalGroup_orbitRelQuotient`, `PaperLib.Topology.Covering.nontrivial_fundamentalGroup_orbitRelQuotient`, `PaperLib.Topology.Covering.not_simplyConnectedSpace_orbitRelQuotient`: regularity, deck group, fundamental group, and non-simple-connectivity of free Hausdorff involution quotients.
- `PaperLib.Topology.Covering.continuousConstSMul_zpowers`, `PaperLib.Topology.Covering.isCancelSMul_zpowers`, `PaperLib.Topology.Covering.contMDiffConstSMul_zpowers`, `PaperLib.Topology.Covering.orbitRelQuotientChartedSpace`, `PaperLib.Topology.Covering.isManifold_orbitRelQuotient_zpowers`, `PaperLib.Topology.Covering.isLocalDiffeomorph_orbitRelQuotientMk_zpowers`, `PaperLib.Topology.Covering.contMDiff_orbitRelQuotientMk_zpowers`: smooth manifold structure and local diffeomorphism projection on free smooth involution quotients.

**Literature-linked results**

- *theorem, close match* — Multiplicative Z/2Z deck and fundamental-group equivalences and induced quotient charted-space structure for free continuous and smooth involutions. (4 declarations; Lee 2012; Hatcher 2001)
- *theorem, close match* — Regularity, commutativity of deck group, order-2 fundamental group of quotients of simply connected spaces, and smooth quotient manifold and local diffeomorphism theorems. (10 declarations; Lee 2012; Hatcher 2001; Munkres 2000)

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*


### Fundamental-Groupoid Orbit Decomposition, Deck Equivariance, and Fixed Points of Monodromy

`PaperLib.Topology.Covering.MonodromyOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/MonodromyOrbit.lean) · 75 public theorems · 35 definitions · 1,302 lines

This module develops the orbit, stabilizer, automorphism, and section theory for fundamental-groupoid actions `F : FundamentalGroupoid X ⥤ Type u` and covering-space monodromy functors `(TauCeti.CoveringSpace.monodromyFunctor X).obj p`, all proved under standard Lean axioms.

**Main declarations**

- **Orbits, orbit components, and component decomposition**: `orbitRel`, `orbitSetoid`, `isFiberwisePretransitive_iff_subsingleton_quotient`, `isFiberwiseTransitive_iff_unique_quotient`, `totalOrbitRel`, `totalOrbitSetoid`, `OrbitComponent`, `orbitComponentFunctor`, `orbitComponentInclusion`, `orbitComponentPretransitive`, `orbitComponentTransitive`, `monodromyOrbitDecompositionEquiv`, `monodromy_orbitDecomposition_components`, `monodromyOrbitDecompositionNatIso`, and `coveringMonodromyOrbitDecomposition`.
- **Point stabilizers and path conjugation**: `pointStabilizer`, `conjAut`, `pointStabilizer_map_eq_conj`, `pointStabilizer_loop_conj`, and `pointStabilizer_covering_eq_map_range`.
- **Forgetful and monodromy functor unification**: `transitiveToPretransitive_forget_faithful_simp`, `transitiveToPretransitiveForgetCompForgetIso`, `connectedMonodromyFunctorCompForgetIso`, `transitiveLiftCompForgetIso`, `transitiveLiftCompForgetForgetIso`, `transitiveMonodromyFunctor_forget_obj`, and `transitiveMonodromyFunctorObjIso`.
- **Deck automorphisms and monodromy equivariance**: `coveringAutEquivDeck`, `deckFiberMap`, `monodromyFunctor_autGroup_deckEquivariant`, `monodromyFunctor_mapAut_injective`, `monodromyFunctorAutMulEquiv`, and `deckEquivMonodromyAut`.
- **Monodromy fixed points and global sections**: `MonodromyFixedPoints`, `GlobalActionSections`, `globalActionSectionsEquivFixedPoints`, `monodromyFixedPointsGlobalSectionsEquiv`, `monodromy_fixedPoints_globalSections_equiv`, and `continuousSectionsEquivGlobalActionSections`.

**Literature-linked results**

- *theorem, close match* — Fundamental-groupoid fiberwise orbit components, point stabilizers, deck-automorphism equivalences, and global action / monodromy fixed-point section spaces. (12 declarations; Hatcher 2001; Spanier 1981)
- *theorem, close match* — Orbit-component transitivity, faithfulness of monodromy on covering automorphisms, and natural equivalence between continuous global sections and monodromy fixed points. (4 declarations; Hatcher 2001; Spanier 1981)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Topological Permanence, Products, Coproducts, and Non-Hausdorff Covering Quotients

`PaperLib.Topology.Covering.Permanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/Permanence.lean) · 91 public theorems · 9 definitions · 1,044 lines

Upward and downward permanence of separation, compactness, local connectedness, local path-connectedness, local compactness, countability, separability, and Urysohn metrizability along covering maps and finite covers; categorical permanence under Cartesian products and binary/indexed coproducts; and the hyperbolic $\mathbb{Z}$-quotient of $\mathbb{R}^2 \setminus \{(0, 0)\}$ with non-Hausdorff base.

**Main declarations**

- Separation, compactness, local properties, countability, and metrizability: `IsCoveringMap.t0Space`, `IsCoveringMap.t0Space_of_surjective`, `IsCoveringMap.t0Space_iff_of_surjective`, `IsCoveringMap.t1Space`, `IsCoveringMap.t1Space_of_surjective`, `IsCoveringMap.t1Space_iff_of_surjective`, `IsCoveringMap.isLocallyHausdorff`, `IsCoveringMap.isLocallyHausdorff_of_surjective`, `IsCoveringMap.isLocallyHausdorff_iff_of_surjective`, `IsCoveringMap.regularSpace`, `IsCoveringMap.t3Space`, `TauCeti.IsFiniteCover.t2Space_of_domain`, `TauCeti.IsFiniteCover.t2Space_iff`, `TauCeti.IsFiniteCover.regularSpace_of_domain`, `TauCeti.IsFiniteCover.regularSpace_iff`, `TauCeti.IsFiniteCover.t3Space_of_domain`, `TauCeti.IsFiniteCover.t3Space_iff`, `TauCeti.IsFiniteCover.normalSpace_of_domain`, `TauCeti.IsFiniteCover.t4Space_of_domain`, `TauCeti.IsFiniteCover.compactSpace_of_base`, `TauCeti.IsFiniteCover.compactSpace_of_domain`, `TauCeti.IsFiniteCover.compactSpace_iff`, `IsCoveringMap.locallyConnectedSpace`, `IsCoveringMap.locallyConnectedSpace_of_surjective`, `IsCoveringMap.locallyConnectedSpace_iff_of_surjective`, `IsCoveringMap.locallyPathConnectedSpace_of_surjective`, `IsCoveringMap.locallyPathConnectedSpace_iff_of_surjective`, `IsCoveringMap.locallyCompactSpace`, `IsCoveringMap.locallyCompactSpace_of_surjective`, `IsCoveringMap.locallyCompactSpace_iff_of_surjective`, `IsCoveringMap.weaklyLocallyCompactSpace_of_surjective`, `IsCoveringMap.firstCountableTopology`, `IsCoveringMap.firstCountableTopology_of_surjective`, `IsCoveringMap.firstCountableTopology_iff_of_surjective`, `IsCoveringMap.secondCountableTopology`, `IsCoveringMap.secondCountableTopology_of_surjective`, `IsCoveringMap.countable_fiber_of_secondCountableTopology`, `IsCoveringMap.secondCountableTopology_iff_of_surjective`, `TauCeti.IsFiniteCover.secondCountableTopology_iff`, `IsCoveringMap.metrizableSpace_of_secondCountable`, `IsCoveringMap.metrizableSpace_of_separableSpace`, `TauCeti.IsFiniteCover.secondCountable_and_metrizableSpace_iff`, `TauCeti.IsFiniteCover.separable_and_metrizableSpace_iff`.
- Products, coproducts, and the hyperbolic punctured-plane quotient: `prodMapFiberEquiv`, `IsCoveringMap.degree_prodMap`, `TauCeti.IsFiniteCover.prodMap`, `TauCeti.IsFiniteCover.of_prodMap_left`, `TauCeti.IsFiniteCover.of_prodMap_right`, `TauCeti.IsFiniteCover.prodMap_iff`, `IsGloballyTrivial.prodMap`, `deckProdMapHom`, `deckProdMapHom_injective`, `IsCoveringMap.sumMap`, `IsCoveringMap.sumMap_iff`, `sumMapInlFiberEquiv`, `sumMapInrFiberEquiv`, `IsCoveringMap.degree_sumMap_inl`, `IsCoveringMap.degree_sumMap_inr`, `TauCeti.IsFiniteCover.sumMap_iff`, `IsDoubleCover.sumMap_iff`, `TauCeti.isCoveringMap_sigmaMap_iff`, `IsCoveringMap.degree_sigmaMap`, `TauCeti.isFiniteCover_sigmaMap_iff`, `IsDoubleCover.sigmaMap_iff`, `PuncturedPlane`, `PuncturedPlaneQuotient`, `puncturedPlaneQuotientMk`, `puncturedPlaneQuotientMk_smul`, `isQuotientCoveringMap_puncturedPlaneQuotient`, `puncturedPlaneQuotientFiberEquivInt`, `nonempty_puncturedPlaneQuotientFiberEquivInt`, `isCoveringMap_puncturedPlaneQuotient`, `surjective_puncturedPlaneQuotientMk`, `t1Space_puncturedPlaneQuotient`, `isLocallyHausdorff_puncturedPlaneQuotient`, `locallyCompactSpace_puncturedPlaneQuotient`, `secondCountableTopology_puncturedPlaneQuotient`, `puncturedPlaneQuotientMk_one_zero_ne_zero_one`, `not_exists_isOpen_disjoint_puncturedPlaneQuotientMk`, `not_t2Space_puncturedPlaneQuotient`, `exists_surjective_isCoveringMap_t2Space_not_t2Space`.

**Literature-linked results**

- *theorem, close match* — Product and sum covering fiber equivalences, product deck homomorphism, and the hyperbolic scaling quotient (ℝ² \ {0})/ℤ with non-Hausdorff base. (8 declarations; Bourbaki 1989; Hatcher 2001)
- *theorem, close match* — Bidirectional permanence of T₀, T₁, and local Hausdorffness along surjective coverings, descent of Hausdorffness along finite covers, and failure of Hausdorff descent along the infinite-sheeted covering ℝ² \ {0} → (ℝ² \ {0})/ℤ. (10 declarations; Bourbaki 1989; Munkres 2000; Engelking 1989)

**Sources**: [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*; Munkres 2000, *Topology*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; Engelking 1989, *General Topology*


### Proper Local Homeomorphisms, Munkres' Criterion, and Invariance-of-Domain Gluing

`PaperLib.Topology.Covering.ProperHomeomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/ProperHomeomorph.lean) · 38 public theorems · 8 definitions · 1,348 lines

This module develops local-to-global homeomorphism criteria and invariance-of-domain gluing principles on top of `Mathlib`, `TauCeti.Topology.Covering.Proper`, `TauCeti.Topology.Homotopy.Covering`, `TauCeti.AlgebraicTopology.Singular.JordanBrouwer`, and `TauCeti.AlgebraicTopology.Singular.InvarianceOfDomain`:

1. **Ho's Local-to-Global Homeomorphism Theorem**: Every proper local homeomorphism `f : E → X` out of a Hausdorff space is a covering map (`IsLocalHomeomorph.isCoveringMap_of_isProperMap`). When `E` is path-connected and `X` is simply connected, properness of a local homeomorphism is equivalent to bijectivity and to being a global homeomorphism (`IsLocalHomeomorph.toHomeomorphOfIsProperMap`, `IsLocalHomeomorph.isProperMap_iff_bijective`, `IsLocalHomeomorph.isHomeomorph_iff_isProperMap`), with direct Euclidean specializations and `[Nontrivial]` positive (`2 • ·`) and negative (`Real.exp`) witnesses.
2. **Euclidean Jordan–Brouwer Separation and Munkres' Ball/Sphere Criterion**: Via one-point compactification `OnePoint (EuclideanSpace ℝ (Fin n)) ≃ₜ Sⁿ` and `TauCeti.natCard_connectedComponents_sphere_compl_range_eq_two`, the complement of an embedded sphere `h : Metric.sphere c r → EuclideanSpace ℝ (Fin n)` (`0 < r`) has a unique bounded connected component, namely `TauCeti.filledHull (Set.range h) \ Set.range h`, which is open, nonempty, path-connected, and has frontier `Set.range h`. Combining this with Ho's theorem proves Munkres' criterion: if `f` is continuous on `Metric.closedBall c r`, injective on `Metric.sphere c r`, a local homeomorphism on `Metric.ball c r`, and the bounded complementary component `D` of `f '' Metric.sphere c r` is simply connected, then `f '' Metric.ball c r = D` and `f` restricts to homeomorphisms `Metric.ball c r ≃ₜ D` and `Metric.closedBall c r ≃ₜ f '' Metric.closedBall c r`.
3. **Invariance-of-Domain Homeomorphism Gluing**: If `F, G : E → F'` are continuous and injective on a connected open subset `Ω` of a finite-dimensional real normed space (with `Module.finrank ℝ E = Module.finrank ℝ F'`) and agree outside a compact subset `K ⊆ Ω`, then `F '' Ω = G '' Ω` (`IsOpen.image_eq_of_eqOn_sdiff_isCompact`). Consequently, for nested open sets `Ω₂ ⊆ Ω₁` with `Ω₂` connected, gluing `G` on `Ω₂` with `F` on `Ω₁ \ Ω₂` along `Ω₂ \ K` produces a continuous, injective map on `Ω₁`, an open embedding onto `F '' Ω₁`, and a homeomorphism `Ω₁ ≃ₜ (F '' Ω₁)`.

**Main declarations**

- `IsLocalHomeomorph.isCoveringMap_of_isProperMap`, `IsLocalHomeomorph.bijective_of_isProperMap`, `IsLocalHomeomorph.toHomeomorphOfIsProperMap`, `IsLocalHomeomorph.toHomeomorphOfIsProperMap_apply`, `IsLocalHomeomorph.isHomeomorph_iff_isProperMap`, `IsLocalHomeomorph.isProperMap_iff_bijective`, `IsLocalHomeomorph.isHomeomorph_iff_bijective`: Ho's local-to-global homeomorphism theorem.
- `EuclideanSpace.isLocalHomeomorphToHomeomorphOfIsProperMap`, `EuclideanSpace.isLocalHomeomorph_isProperMap_iff_bijective`, `EuclideanSpace.isLocalHomeomorph_isHomeomorph_iff_isProperMap`, `isLocalHomeomorph_exp`, `not_isProperMap_exp`, `exists_isLocalHomeomorph_isProperMap_nontrivial`, `exists_isLocalHomeomorph_not_isProperMap_nontrivial`: Euclidean specializations and `[Nontrivial]` witnesses for Ho's theorem.
- `EuclideanSpace.isOpen_filledHull_sdiff_range_sphere`, `EuclideanSpace.isBounded_filledHull_sdiff_range_sphere`, `EuclideanSpace.isConnected_filledHull_sdiff_range_sphere`, `EuclideanSpace.isPathConnected_filledHull_sdiff_range_sphere`, `EuclideanSpace.frontier_filledHull_sdiff_range_sphere`, `EuclideanSpace.connectedComponentIn_compl_range_sphere_eq_filledHull_sdiff`, `EuclideanSpace.existsUnique_bounded_connectedComponentIn_compl_range_sphere`: Euclidean Jordan–Brouwer bounded-component characterization via `TauCeti.filledHull`.
- `EuclideanSpace.image_ball_eq_filledHull_sdiff_of_isLocalHomeomorph_of_injOn_sphere`, `EuclideanSpace.image_ball_eq_of_isLocalHomeomorph_of_injOn_sphere`, `EuclideanSpace.injOn_closedBall_of_isLocalHomeomorph_of_injOn_sphere`, `EuclideanSpace.image_closedBall_eq_filledHull_sphere`, `EuclideanSpace.ballHomeomorphOfSphereInjOn`, `EuclideanSpace.closedBallHomeomorphOfSphereInjOn`: Munkres' ball/sphere homeomorphism criterion.
- `IsOpen.image_eq_of_eqOn_sdiff_isCompact`, `EuclideanSpace.image_eq_of_eqOn_sdiff_isCompact`, `IsOpen.continuousOn_of_eqOn_sdiff_isCompact`, `IsOpen.injOn_of_eqOn_sdiff_isCompact`, `IsOpen.image_eq_of_nested_eqOn_sdiff_isCompact`, `IsOpen.isOpenEmbedding_domRestrict_of_eqOn_sdiff_isCompact`, `IsOpen.piecewiseHomeomorphOfEqOn`, `IsOpen.continuousOn_piecewise_of_eqOn_sdiff_isCompact`, `IsOpen.injOn_piecewise_of_eqOn_sdiff_isCompact`, `IsOpen.image_piecewise_eq_of_eqOn_sdiff_isCompact`, `IsOpen.isOpenEmbedding_domRestrict_piecewise_of_eqOn_sdiff_isCompact`: invariance-of-domain homeomorphism gluing.

**Literature-linked results**

- *theorem, exact match* — Global homeomorphisms promoted from proper local homeomorphisms, ball/closed-ball homeomorphisms from boundary-sphere injectivity, and compact-rel-glued piecewise homeomorphisms. (5 declarations; Ho 1975; Munkres 2000; Brouwer 1911)
- *theorem, exact match* — Ho–Palais proper local homeomorphism theorem over connected locally compact Hausdorff targets, Euclidean sphere-to-ball injectivity extension, and open-embedding gluing via invariance of domain. (5 declarations; Ho 1975; Munkres 2000; Brouwer 1911)

**Sources**: Munkres 2000, *Topology*; [Bourbaki 1989](https://doi.org/10.1007/978-3-642-61703-4), *General Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Ho 1975](https://doi.org/10.1090/s0002-9939-1975-0370471-3), *A note on proper maps*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*


### Sections, Sheet Splitting, Monodromy Fixed Points, and Global Triviality of Covering Maps

`PaperLib.Topology.Covering.Section` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/Section.lean) · 54 public theorems · 7 definitions · 970 lines

This module develops the theory of globally trivial covering maps, product projections with discrete fibers, clopen sheet splitting along continuous sections of arbitrary covering maps, the bijection between continuous global sections and monodromy-invariant basepoint lifts, global triviality criteria via trivial monodromy and universal sections, and concrete positive and negative witnesses on the unit circle `AddCircle (1 : ℝ)`.

**Main declarations**

- `IsGloballyTrivial`, `isGloballyTrivial_def`, `isGloballyTrivial_iff`, `isGloballyTrivial_iff_fiber`, `IsGloballyTrivial.isCoveringMap`, `IsGloballyTrivial.comp_homeomorph`, `IsGloballyTrivial.comp_homeomorph_iff`, `IsGloballyTrivial.homeomorph_comp`, `IsGloballyTrivial.homeomorph_comp_iff`: predicate for maps `p : E → X` isomorphic over `X` to a product projection `X × F → X` with discrete fiber `F`, concrete basepoint-fiber characterization, covering-map bridge, and invariance under total-space and base homeomorphisms.
- `IsEvenlyCovered.prod_fst`, `isCoveringMap_prod_fst`, `isCoveringMap_prod_snd`, `isGloballyTrivial_prod_fst`, `prodFstFiberEquiv`, `degree_isCoveringMap_prod_fst`, `isFiniteCover_prod_fst`, `isFiniteCover_prod_fst_iff`, `prodFstDeckMulEquiv`: covering-map structure, fiber equivalence, `TauCeti.IsCoveringMap.degree` evaluation, `TauCeti.IsFiniteCover` characterization, and deck-transformation group isomorphism `Equiv.Perm F ≃* deck Prod.fst` for product projections with discrete fiber (allowing finite or infinite `F`).
- `IsCoveringMap.isOpenEmbedding_of_leftInverse`, `IsCoveringMap.isClosed_range_of_leftInverse`, `IsCoveringMap.isClosedEmbedding_of_leftInverse`, `IsCoveringMap.isClopen_range_of_leftInverse`, `IsCoveringMap.domRestrict_compl_range_of_leftInverse`, `IsCoveringMap.sectionSplitHomeomorph`, `IsCoveringMap.eq_of_leftInverse_of_apply_eq`: without any separation, connectedness, or finiteness hypotheses, every continuous section `s : X → E` of a covering map `p : E → X` is both an open and a closed embedding with clopen range, `p` restricts to a covering map on the complementary sheets `(Set.range s)ᶜ` even when fibers are infinite, `E` splits over `X` via `X ⊕ ↥(Set.range s)ᶜ ≃ₜ E`, and sections over a preconnected base are uniquely determined by one value.
- `IsCoveringMap.sectionEquivFixedPoints`, `IsCoveringMap.isGloballyTrivial_iff_monodromyPerm_eq_one`, `IsCoveringMap.isGloballyTrivial_iff_forall_existsUnique_section`, `IsCoveringMap.isGloballyTrivial_of_simplyConnectedSpace`: over a path-connected, locally path-connected base, evaluation at `x₀` identifies continuous sections of `p` with `π₁(X, x₀)`-fixed points in `p ⁻¹' {x₀}`, global triviality is equivalent both to trivial monodromy `hp.monodromyPerm x₀ = 1` and to existence and uniqueness of a continuous section through every total-space point, and every covering map over a simply connected locally path-connected space is globally trivial.
- `addCircleTrivialSectionZero`, `addCircleTrivialSectionOne`, `isGloballyTrivial_prod_fst_addCircle_fin_two`, `exists_ne_continuous_sections_addCircle_fin_two`, `isFiniteCover_nsmul_two_addCircle`, `not_exists_continuous_leftInverse_nsmul_two_addCircle`, `not_isGloballyTrivial_nsmul_two_addCircle`, `exists_isGloballyTrivial_nontrivial`, `exists_isFiniteCover_and_not_isGloballyTrivial`: nontrivial positive and negative circle covering witnesses separating `TauCeti.IsFiniteCover` from `IsGloballyTrivial`.

**Literature-linked results**

- *theorem, exact match* — Trivial-covering fiber and deck-permutation equivalences, global triviality predicate, clopen sheet-complement decomposition homeomorphism, and section–monodromy fixed-point bijection. (5 declarations; Hatcher 2001; Spanier 1981)
- *theorem, exact match* — Characterization of globally trivial coverings via trivial monodromy action or unique global sections through every total-space point, automatic triviality over simply connected locally path-connected bases, and S¹ doubling counterexample. (5 declarations; Hatcher 2001; Munkres 2000; Spanier 1981)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Semicovering Maps and Compact-Open Lifting

`PaperLib.Topology.Covering.Semicovering.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/Semicovering/Basic.lean) · 89 public theorems · 18 definitions · 844 lines

This module develops the point-set and homotopy-theoretic foundations of semicovering maps in the sense of Brazas under standard Lean axioms: compact-open spaces of endpoint-preserving based homotopies, parameterized homotopy lifting for local homeomorphisms without separation assumptions, and the equivalence between continuous lifting of paths and homotopies in the compact-open topology and set-theoretic path lifting together with unique path lifting.

**Main declarations**

- `PaperLib.Topology.BasedHomotopy`: subspace of `C(I × I, Y)` consisting of endpoint-preserving path homotopies based at `y₀`, with `PaperLib.Topology.BasedHomotopy.mk`, `PaperLib.Topology.BasedHomotopy.continuous_iff`, `PaperLib.Topology.BasedHomotopy.refl`, `PaperLib.Topology.BasedHomotopy.mapOfEq`, `PaperLib.Topology.BasedHomotopy.map`, `PaperLib.Topology.BasedHomotopy.homeomorphOfEq`, and `PaperLib.Topology.BasedHomotopy.homeomorph`.
- `PaperLib.BasedPath.homeomorphOfEq`, `PaperLib.BasedPath.homeomorph`, `PaperLib.BasedPath.liftHomeomorph`.
- `PaperLib.Topology.HasUniquePathLiftingProperty`, `PaperLib.Topology.hasPathLiftingProperty_iff_continuousMap`, `PaperLib.Topology.hasPathLiftingProperty_iff_basedPath`, `PaperLib.Topology.HasContinuousPathLifting`, `PaperLib.Topology.HasContinuousHomotopyLifting`, `PaperLib.Topology.IsSemicoveringMap`.
- `PaperLib.IsLocallyInjective.eq_of_comp_eq`, `PaperLib.IsLocalHomeomorph.eq_of_comp_eq`, `PaperLib.IsLocalHomeomorph.hasUniquePathLiftingProperty`, `PaperLib.IsLocalHomeomorph.continuous_lift_of_hasUniquePathLiftingProperty`, `PaperLib.IsLocalHomeomorph.existsUnique_homotopy_lift`.
- `PaperLib.Topology.BasedHomotopy.liftHomeomorph`, `PaperLib.Topology.isSemicoveringMap_iff`, `PaperLib.IsCoveringMap.isSemicoveringMap`, `PaperLib.IsHomeomorph.isSemicoveringMap`, `PaperLib.Homeomorph.isSemicoveringMap`, `PaperLib.Topology.IsSemicoveringMap.id`, `PaperLib.Topology.IsSemicoveringMap.comp`.
- Concrete witnesses on `ℝ`: `PaperLib.Topology.isSemicoveringMap_id_real`, `PaperLib.Topology.isLocalHomeomorph_val_Ioo_real`, `PaperLib.Topology.hasUniquePathLiftingProperty_val_Ioo_real`, `PaperLib.Topology.not_hasPathLiftingProperty_val_Ioo_real`, `PaperLib.Topology.not_isSemicoveringMap_val_Ioo_real`.

**Literature-linked results**

- *theorem, exact match* — Unique lifting, continuous lifting equivalences, composition stability, and covering-to-semicovering implication. (8 declarations; Brazas 2012; Kowkabi, Mashayekhy & Torabi 2017; Hatcher 2002)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Brazas 2012](https://doi.org/10.4310/hha.2012.v14.n1.a3), *Semicoverings: a generalization of covering space theory*; [Kowkabi, Mashayekhy & Torabi 2017](https://doi.org/10.1007/s40306-017-0205-4), *When is a Local Homeomorphism a Semicovering Map?*


### Semicovering Monodromy and the Quasitopological Fundamental Group

`PaperLib.Topology.Covering.Semicovering.Monodromy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/Semicovering/Monodromy.lean) · 70 public theorems · 19 definitions · 910 lines

This module develops the monodromy theory of semicovering maps and the quasitopological fundamental group under standard Lean axioms.

**Main declarations**

- `PaperLib.Topology.IsSemicoveringMap.liftBasedPath`, `PaperLib.Topology.IsSemicoveringMap.pathTransport`, `PaperLib.Topology.IsSemicoveringMap.liftPath`, `PaperLib.Topology.IsSemicoveringMap.pathTransportEquiv`: parallel transport of fibers along paths in the base, homotopy invariance, functoriality, and fiber equinumerosity across path components.
- `PaperLib.Topology.IsSemicoveringMap.monodromySMul`, `PaperLib.Topology.IsSemicoveringMap.fundamentalGroupMulAction`, `PaperLib.Topology.IsSemicoveringMap.fundamentalGroupMap_injective`, `PaperLib.Topology.IsSemicoveringMap.fundamentalGroupMapOfEq_injective`, `PaperLib.Topology.IsSemicoveringMap.stabilizer_fundamentalGroupMulAction_eq_range`, `PaperLib.Topology.IsSemicoveringMap.isPretransitive_fundamentalGroupMulAction`, `PaperLib.Topology.IsSemicoveringMap.quotientRangeEquivFiber`, `PaperLib.Topology.IsSemicoveringMap.natCard_fiber_eq_index`, `PaperLib.Topology.IsSemicoveringMap.finite_fiber_iff_finiteIndex`: left monodromy action of the fundamental group, injectivity of `p_*`, stabilizer recovery, orbit-stabilizer bijection, and sheet-index identity for semicovering maps.
- `PaperLib.Topology.QuasitopologicalFundamentalGroup`: the fundamental group equipped with the quotient topology coinduced from the compact-open based loop space, with continuous inversion, continuous left and right translations, conjugation homeomorphisms, functorial continuous homomorphisms, and openness and closedness of semicovering subgroups `p_*(π₁(E, e₀))`.

**Literature-linked results**

- *theorem, exact match* — Homotopy invariance of fiber transport, injectivity on pi_1, fiber-index theorem, and open/closed induced subgroup in pi_1^qtop. (8 declarations; Brazas 2012; Brazas 2011; Torabi, Pakdaman & Mashayekhy 2012; Hatcher 2002)

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Brazas 2012](https://doi.org/10.4310/hha.2012.v14.n1.a3), *Semicoverings: a generalization of covering space theory*; [Brazas 2011](https://doi.org/10.1016/j.topol.2011.01.022), *The topological fundamental group and free topological groups*; [Torabi, Pakdaman & Mashayekhy 2012](https://doi.org/10.48550/arxiv.1207.4394), *On the Spanier Groups and Covering and Semicovering Spaces*


### Universal Covering Criteria, Covering-Theoretic Simple Connectivity, and Obstructions

`PaperLib.Topology.Covering.UniversalCoverCriteria` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Covering/UniversalCoverCriteria.lean) · 33 public theorems · 6 definitions · 513 lines

This module develops foundational criteria for universal coverings and covering-theoretic simple connectivity, all proved under standard Lean axioms.

**Main declarations**

- `TopologicalSpace.CoveringIso`: isomorphism of covering maps over a common base space, together with reflexivity, symmetry, transitivity, extensionality, and the induced deck-group isomorphism `TopologicalSpace.CoveringIso.deckMulEquiv`.
- `TopologicalSpace.IsCoveringSimplyConnected`: covering-theoretic simple connectivity requiring connectedness, local connectedness, and that every surjective covering map from a connected, locally connected space be isomorphic over the base to the identity map, together with `TopologicalSpace.isGloballyTrivial_of_isUniversalCoveringMap_comp`, `TopologicalSpace.nonempty_coveringIso_id_of_isCoveringMap_of_simplyConnected`, and `TopologicalSpace.isCoveringSimplyConnected_of_simplyConnectedSpace`.
- `TopologicalSpace.isUniversalCoveringMap_universalCover_proj`, `TopologicalSpace.exists_isUniversalCoveringMap_of_semilocallySimplyConnected`, `TopologicalSpace.nonempty_coveringIso_of_isUniversalCoveringMap`, `TopologicalSpace.nonempty_deckMulEquiv_of_isUniversalCoveringMap`, and `TopologicalSpace.exists_isUniversalCoveringMap_iff_semilocallySimplyConnected`: existence, uniqueness up to covering isomorphism, deck-group invariance, and exact characterization of universal coverings via semilocal simple connectivity.
- `TopologicalSpace.semilocallySimplyConnectedSpace_of_isUniversalCoveringMap`, `TopologicalSpace.locallyPathConnectedSpace_pi`, `TopologicalSpace.not_exists_isUniversalCoveringMap_pi_circle`, `TopologicalSpace.not_exists_isUniversalCoveringMap_nat_pi_circle`, `TopologicalSpace.not_exists_isUniversalCoveringMap_nat_pi_circle_type`, `TopologicalSpace.nat_pi_circle_connected_and_no_universalCover`, and `TopologicalSpace.not_exists_isUniversalCoveringMap_hawaiianEarring`: necessity of semilocal simple connectivity and explicit obstructions on infinite products of circles (including `ℕ → Circle`, which is connected, locally connected, path-connected, and locally path-connected) and on the Hawaiian earring.
- `TopologicalSpace.simplyConnectedSpace_iff_forall_loop_homotopic_refl`, `TopologicalSpace.continuousMap_homotopic_const_of_path`, and `TopologicalSpace.circle_paths_freely_homotopic_const_and_not_simplyConnected`: characterization of simple connectivity via endpoint-fixing loop null-homotopies contrasted with the universal free null-homotopy of every path.

**Literature-linked results**

- *theorem, exact match* — Base-preserving covering space isomorphisms, induced deck-group conjugation equivalence, and covering-theoretic simple connectivity. (6 declarations; Hatcher 2001; Spanier 1981)
- *theorem, exact match* — Uniqueness of universal covers, necessary and sufficient semilocal simple connectivity criterion, non-existence of universal covers on ∏_ℕ S¹ and the Hawaiian earring, and endpoint-fixed vs free loop homotopy distinction on S¹. (6 declarations; Hatcher 2001; Munkres 2000; Spanier 1981)

**Sources**: [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; Munkres 2000, *Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


