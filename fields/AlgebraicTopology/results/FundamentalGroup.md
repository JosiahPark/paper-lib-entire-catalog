# Fundamental Group

Area `PaperLib.AlgebraicTopology.FundamentalGroup` of DeepMind's PaperLib: 21 modules, 1,205 public theorems, 339 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Abelianization` | 68 | Abelianization of the Fundamental Group and Mayer--Vietoris Exactness |
| `BasepointSet` | 75 | Representative Basepoint Sets, Retractions, Homotopy Invariance, and Products for `Π₁(X, S)` |
| `Cone` | 32 | Topological Cones and Unconditional Contractibility |
| `CoverClassification` | 58 | Subgroup Covering Classification, Covering Isomorphisms, and Double Covers |
| `CoveringLocalSystemInterop/CoveringSectionBridge` | 78 | Sheaves of covering sections, flat associated sections, and simplicial open stars |
| `FreeClassification` | 29 | Classification of Bouquets of Circles and Finitely Punctured Complex Planes |
| `FundamentalGroupoid/Cech` | 69 | Cosheaf Descent and Čech Refinement Invariance for Fundamental Groupoids |
| `FundamentalGroupoid/ConnectedComponents` | 62 | Totally Path-Disconnected Spaces and Connected Components of Fundamental Groupoids |
| `FundamentalGroupoid/Coproduct` | 53 | Coproducts in `Grpd` and Fundamental Groupoids of Disjoint Unions |
| `FundamentalGroupoid/LassoTopology` | 92 | Spanier Subgroups and the Lasso Topology on Fundamental Groupoids |
| `Graph` | 17 | Fundamental Groups and Singular Homology of Finite Graphs |
| `HSpace` | 33 | H-Space Multiplication Bifunctors, Circle Winding Loops, and Serre's Eckmann–Hilton Theorem |
| `HurewiczQuotient` | 75 | First Singular Homology Quotients, Resolution Diagrams, and Finite-Quotient Combinations |
| `HypographComplement` | 18 | Simple Connectedness of Complements of Pairwise Disjoint Hypographs |
| `MappingCone` | 27 | Topological Mapping Cones and Fundamental-Group Presentations |
| `Quasitopological` | 164 | The Compact-Open Based Loop Space and the Quasitopological Fundamental Group |
| `Retract` | 40 | Pointed Homotopies, Retractions, and H-Space Commutativity |
| `Subdivision` | 19 | Uniform Lebesgue Subdivision and Cover Generation of Fundamental Groupoids |
| `Suspension` | 47 | Unreduced Suspensions and Fundamental-Group Connectivity |
| `TwoCellAttachment` | 35 | Fundamental Group of Two-Cell Attachments and Cyclic Two-Cell Complexes |
| `Whisker` | 114 | Spanier's Whisker Topology and the Whisker Fundamental Group |

### Abelianization of the Fundamental Group and Mayer--Vietoris Exactness

`PaperLib.AlgebraicTopology.FundamentalGroup.Abelianization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/Abelianization.lean) · 68 public theorems · 11 definitions · 1,204 lines

This module develops the functorial theory of abelianized fundamental groups $\pi_1(X, x)^{\mathrm{ab}}$, proves canonical path-independence of basepoint transport and free-homotopy invariance without basepoint-preserving hypotheses, and establishes the abelianized Seifert--van Kampen pushout in `CommGrpCat` together with the additive Mayer--Vietoris right-exact sequence on $\pi_1(-, x)^{\mathrm{ab}}$.

**Main declarations**

- `FundamentalGroup.abelianizationMap`, `FundamentalGroup.abelianizationMapOfEq`, `FundamentalGroup.homeomorphAbelianizationMulEquiv`, `FundamentalGroup.homeomorphAbelianizationMulEquivOfEq`, `ContinuousMap.HomotopyEquiv.abelianizationFundamentalGroupMulEquiv`, `TauCeti.FundamentalGroup.abelianizationProdMulEquiv`: induced homomorphisms and group isomorphisms on abelianized fundamental groups, with product compatibility
- `FundamentalGroup.abelianizationMulEquivOfPath`, `FundamentalGroup.abelianizationMulEquivOfPath_loop_eq_refl`, `FundamentalGroup.abelianizationMulEquivOfPath_eq`, `FundamentalGroup.abelianizationMulEquivOfPathConnected`, `ContinuousMap.Homotopy.abelianizationMulEquivOfPath_evalAt_abelianizationMap`, `ContinuousMap.Homotopic.abelianizationMulEquivOfPathConnected_comp_abelianizationMap`, `ContinuousMap.Homotopic.abelianizationMapOfEq_eq`: basepoint transport on $\pi_1(X, x)^{\mathrm{ab}}$, triviality of inner automorphisms along closed loops, path-independence, and canonical free-homotopy invariance
- `TauCeti.isPushoutSquare_fundamentalGroup`, `TauCeti.isPushoutSquare_fundamentalGroup_mapOfEq`, `TauCeti.isPushout_commGrpCat_abelianization_fundamentalGroup`, `TauCeti.isPushout_commGrpCat_abelianization_fundamentalGroup_mapOfEq`, `TauCeti.existsUnique_abelianization_fundamentalGroup`, `TauCeti.mayerVietorisAbDiff`, `TauCeti.mayerVietorisAbSum`, `TauCeti.mayerVietorisAbSum_comp_mayerVietorisAbDiff`, `TauCeti.surjective_mayerVietorisAbSum`, `TauCeti.ker_mayerVietorisAbSum_eq_range_mayerVietorisAbDiff`, `TauCeti.mayerVietorisAbQuotientAddEquiv`, `TauCeti.mayerVietorisAb_circle_prod_real_proper_cover`, `TauCeti.not_surjective_mayerVietorisAbSum_circle_punctured`: abelianized Seifert--van Kampen pushout in `CommGrpCat`, the additive Mayer--Vietoris right-exact sequence, induced quotient isomorphism, and proper-cover positive and disconnected-overlap sharpness witnesses

**Literature-linked results**

- *theorem, close match* — Triviality of loop conjugation on `π₁(X, x)^ab`, unpointed homotopy invariance on path-connected spaces, Seifert–van Kampen pushout in `CommGrp`, and Mayer–Vietoris exactness. (68 declarations; Hatcher 2002; Massey 1991; Spanier 1981)

**Sources**: Hatcher 2002, *Algebraic topology*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Representative Basepoint Sets, Retractions, Homotopy Invariance, and Products for `Π₁(X, S)`

`PaperLib.AlgebraicTopology.FundamentalGroup.BasepointSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/BasepointSet.lean) · 75 public theorems · 23 definitions · 1,066 lines

For `S : Set X`, `TauCeti.FundamentalGroupoidOn S` is the full subgroupoid `Π₁(X, S)` of `FundamentalGroupoid X` on `S` (R. Brown, *Topology and Groupoids*, §§6.4–6.7): we develop `PaperLib.FundamentalGroupoid.MeetsPathComponents`, `PaperLib.FundamentalGroupoid.MeetsPathComponentsIn`, subset monotonicity, vertex groups, `{x₀}`/`Set.univ`/`∅` specializations, equivalence criteria, retractions, relative homotopy invariance, and products `Π₁(X, S) × Π₁(Y, T) ≅ Π₁(X × Y, S ×ˢ T)`.

**Main definitions**

- `PaperLib.FundamentalGroupoid.MeetsPathComponents`, `PaperLib.FundamentalGroupoid.MeetsPathComponentsIn`: representative basepoint-set predicates for a space and for a subspace.
- `PaperLib.FundamentalGroupoidOn.inclusion`, `PaperLib.FundamentalGroupoidOn.fullyFaithfulInclusion`: full and faithful inclusion functor `Π₁(X, S₁) ⥤ Π₁(X, S₂)` for `S₁ ⊆ S₂`.
- `PaperLib.FundamentalGroupoidOn.endMulEquivFundamentalGroup`: vertex-group isomorphism `End s ≃* FundamentalGroup X s.1`.
- `PaperLib.FundamentalGroupoidOn.fromSingleObj`, `PaperLib.FundamentalGroupoidOn.toSingleObj`, `PaperLib.FundamentalGroupoidOn.singletonEquiv`, `PaperLib.FundamentalGroupoidOn.singletonIso`, `PaperLib.FundamentalGroupoidOn.fromFundamentalGroupoid`, `PaperLib.FundamentalGroupoidOn.univIso`, `PaperLib.FundamentalGroupoidOn.emptyToGrpd`, `PaperLib.FundamentalGroupoidOn.isInitialEmpty`: specializations at `{x₀}`, `Set.univ`, and `∅`.
- `PaperLib.FundamentalGroupoidOn.fullyFaithfulIncl`, `PaperLib.FundamentalGroupoidOn.retraction`, `PaperLib.FundamentalGroupoidOn.retractionCompInclNatIso`: full faithfulness of `incl` and deformation retraction functors onto `Π₁(X, S)`.
- `PaperLib.FundamentalGroupoidOn.homotopicMapsNatIso`, `PaperLib.FundamentalGroupoidOn.equivOfHomotopy`, `PaperLib.FundamentalGroupoidOn.isoOfHomotopyRel`: free homotopy natural isomorphisms and pair homotopy equivalences / strict `Grpd` isomorphisms.
- `PaperLib.FundamentalGroupoidOn.prodToProdOn`, `PaperLib.FundamentalGroupoidOn.prodOnToProd`, `PaperLib.FundamentalGroupoidOn.prodEquiv`, `PaperLib.FundamentalGroupoidOn.prodIso`: product functors, equivalence, and strict `Grpd` isomorphism `Π₁(X, S) × Π₁(Y, T) ≅ Π₁(X × Y, S ×ˢ T)`.

**Main results**

- `PaperLib.FundamentalGroupoid.meetsPathComponents_iff`, `PaperLib.FundamentalGroupoid.meetsPathComponents_iff_surjective_zerothHomotopy`, `PaperLib.FundamentalGroupoid.meetsPathComponentsIn_iff`, `PaperLib.FundamentalGroupoid.meetsPathComponentsIn_univ`, `PaperLib.FundamentalGroupoid.meetsPathComponentsIn_iff_preimage`, `PaperLib.FundamentalGroupoid.MeetsPathComponents.mono`, `PaperLib.FundamentalGroupoid.MeetsPathComponentsIn.mono_basepoints`, `PaperLib.FundamentalGroupoid.MeetsPathComponents.image_of_surjective`, `PaperLib.FundamentalGroupoid.MeetsPathComponents.image_of_homotopy_right_inv`, `PaperLib.FundamentalGroupoid.MeetsPathComponents.image_of_homotopyEquiv`, `PaperLib.FundamentalGroupoid.isPushout_fundamentalGroupoidOn_of_meetsPathComponentsIn`: characterizations, functorial transport, and two-set Seifert–van Kampen pushout.
- `PaperLib.FundamentalGroupoidOn.inclusion_eq_map_id`, `PaperLib.FundamentalGroupoidOn.inclusion_refl`, `PaperLib.FundamentalGroupoidOn.inclusion_comp_inclusion`, `PaperLib.FundamentalGroupoidOn.inclusion_comp_incl`, `PaperLib.FundamentalGroupoidOn.inclusion_comp_map`, `PaperLib.FundamentalGroupoidOn.endMulEquivFundamentalGroup_map`, `PaperLib.FundamentalGroupoidOn.endMulEquivFundamentalGroup_map_eq_mapOfEq`, `PaperLib.FundamentalGroupoidOn.endMulEquivFundamentalGroup_conj`, `PaperLib.FundamentalGroupoidOn.endMulEquivFundamentalGroup_conj_mk`: subset inclusion laws and vertex-group transport.
- `PaperLib.FundamentalGroupoidOn.fromSingleObj_comp_toSingleObj`, `PaperLib.FundamentalGroupoidOn.toSingleObj_comp_fromSingleObj`, `PaperLib.FundamentalGroupoidOn.fromSingleObj_comp_incl`: strict inverse and compatibility laws for `{x₀}`.
- `PaperLib.FundamentalGroupoidOn.isEquivalence_incl_iff`, `PaperLib.FundamentalGroupoidOn.isEquivalence_inclusion_iff`, `PaperLib.FundamentalGroupoidOn.incl_comp_retraction`, `PaperLib.FundamentalGroupoidOn.exists_retraction_iff_meetsPathComponents`, `PaperLib.FundamentalGroupoid.meetsPathComponents_singleton_zero_real`, `PaperLib.FundamentalGroupoid.not_meetsPathComponents_empty_real`, `PaperLib.FundamentalGroupoid.meetsPathComponents_one_neg_one_realNeZero`, `PaperLib.FundamentalGroupoid.not_meetsPathComponents_singleton_one_realNeZero`: equivalence and retraction criteria with concrete `ℝ` and `ℝ \ {0}` witnesses.
- `PaperLib.FundamentalGroupoidOn.whiskerRight_homotopicMapsNatIso_incl_hom`, `PaperLib.FundamentalGroupoidOn.isoWhiskerRight_homotopicMapsNatIso_incl`, `PaperLib.FundamentalGroupoidOn.eq_on_basepoints_of_homotopyRel`, `PaperLib.FundamentalGroupoidOn.map_eq_of_homotopyRel`: whiskering, basepoint agreement, and strict relative homotopy invariance.
- `PaperLib.FundamentalGroupoidOn.prodToProdOn_comp_prodOnToProd`, `PaperLib.FundamentalGroupoidOn.prodToProdOn_comp_incl`, `PaperLib.FundamentalGroupoidOn.prodOnToProd_comp_prodToProdOn`, `PaperLib.FundamentalGroupoidOn.prodOnToProd_comp_incl`: strict inverse and inclusion compatibility for product groupoids.

**Sources**: Hatcher 2002, *Algebraic topology*


### Topological Cones and Unconditional Contractibility

`PaperLib.AlgebraicTopology.FundamentalGroup.Cone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/Cone.lean) · 32 public theorems · 8 definitions · 322 lines

This module constructs the topological cone `TauCeti.TopCone X` of an arbitrary topological space `X` with unconditional apex point `TopCone.apex X` (valid even when `X` is empty), establishes its quotient universal property (`TopCone.lift`, `TopCone.hom_ext`, `TopCone.map`), and constructs an explicit straight-line relative deformation retraction (`TopCone.contraction`) onto `{apex X}`, proving unconditional contractibility and simple connectedness of `TopCone X`.

**Main declarations**

- `TauCeti.TopCone`, `TauCeti.TopCone.apex`, `TauCeti.TopCone.mkCone`, `TauCeti.TopCone.incl`, `TauCeti.TopCone.instNontrivial`, `TauCeti.TopCone.lift`, `TauCeti.TopCone.hom_ext`, `TauCeti.TopCone.lift_unique`, `TauCeti.TopCone.map`
- `TauCeti.TopCone.contraction`, `TauCeti.TopCone.instContractibleSpace`, `TauCeti.TopCone.instSimplyConnectedSpace`, `TauCeti.TopCone.nontrivial_contractible_simplyConnected_bool`, `TauCeti.TopCone.subsingleton_empty`

**Literature-linked results**

- *theorem, exact match* — Universal property of `TopCone X`, closed/open subset characterization, contractibility, and simple connectedness. (37 declarations; Hatcher 2002; Spanier 1981)

**Sources**: Hatcher 2002, *Algebraic topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; Munkres 2000, *Topology*


### Subgroup Covering Classification, Covering Isomorphisms, and Double Covers

`PaperLib.AlgebraicTopology.FundamentalGroup.CoverClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/CoverClassification.lean) · 58 public theorems · 12 definitions · 1,038 lines

This module connects TauCeti's categorical covering-space classification machinery (`TauCeti.ConnectedCoveringSpace`, `TauCeti.ConnectedCover`, `TauCeti.ConnectedPointedCover`, `TauCeti.ConnectedPointedCoverIso`, `TauCeti.UniversalCover.SubgroupQuotient`, `TauCeti.UniversalCover.subgroupQuotientProj`, `TauCeti.ConnectedCoveringSpace.pullback`) with explicit over-base homeomorphisms, `TauCeti.Deck.conjMulEquiv`, and PaperLib's `IsDoubleCover` APIs, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). All public declarations live in `namespace PaperLib.AlgebraicTopology.FundamentalGroup.CoverClassification`.

**Main definitions**

- `homeomorphOverOfConnectedCoverIso`, `connectedCoveringSpaceIsoOfHomeomorphOver`, `homeomorphOverEquivConnectedCoveringSpaceIso`, and `deckMulEquivOfConnectedCoverIso`: convert between categorical isomorphisms `c₁ ≅ c₂` in `TauCeti.ConnectedCoveringSpace X` and explicit over-base homeomorphisms, including conjugation of deck transformation groups via `TauCeti.Deck.conjMulEquiv`.
- `subgroupQuotientIndexTwoDeckMulEquivZMod2` and `subgroupQuotientIndexTwoQuotientMulEquivZMod2`: identify both the deck transformation group and the quotient group `FundamentalGroup X x₀ ⧸ H` with `Multiplicative (ZMod 2)` for an index-2 subgroup `H`.
- `subgroupInclusionMap`, `subgroupInclusionFiberEquivQuotient`, and `subgroupInclusionCoveringMorphism`: construct the intermediate covering map and categorical morphism induced by a subgroup inclusion `H ≤ K`, together with the bijection between its basepoint fiber and `K ⧸ H.subgroupOf K`.
- `unitAddCircleZMultiplesSubgroup` and `addCircleDoubleCoverConnected`: concrete circle-covering objects on `AddCircle (1 : ℝ)`.

**Main results**

- `exists_homeomorphOver_of_connectedPointedCoverIso` and `nonempty_homeomorphOver_of_connectedCoverClass_eq`: extract over-base homeomorphisms from connected pointed cover isomorphisms and cover equivalence classes.
- `subgroupQuotient_indexTwo_isDoubleCover` and `subgroupQuotient_isDoubleCover_iff_indexTwo`: characterize double covers among subgroup quotients over a locally path-connected, semilocally simply connected, preconnected base by `H.index = 2`.
- `isDoubleCover_deckInvolution_free` and `isDoubleCover_existsUnique_deck_involution`: establish that every double cover over a preconnected base has a unique non-identity deck transformation (`hp.sheetSwap`), acting freely as an involution.
- `pullbackCover_preserves_isDoubleCover` and `pullbackCover_sheetSwapHomeomorph_apply`: prove pullback stability of `IsDoubleCover` and pointwise preservation of `sheetSwapHomeomorph` under base homeomorphisms.
- `isIso_subgroupInclusionCoveringMorphism_iff`, `natCard_fiber_subgroupInclusionMap`, and `isDoubleCover_subgroupInclusionMap_iff`: characterize isomorphisms and double covers among subgroup-inclusion covering maps via `H = K` and relative index `H.relIndex K = 2`.

**Literature-linked results**

- *theorem, close match* — Classification of connected double covers by index-2 subgroups of `π₁`, normality and unique free involutive deck transformation of 2-sheeted covers, pullback stability, and `AddCircle` witnesses. (58 declarations; Hatcher 2002; Massey 1991; Munkres 2000)

**Sources**: Hatcher 2002, *Algebraic topology*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; Munkres 2000, *Topology*


### Sheaves of covering sections, flat associated sections, and simplicial open stars

`PaperLib.AlgebraicTopology.FundamentalGroup.CoveringLocalSystemInterop.CoveringSectionBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/CoveringLocalSystemInterop/CoveringSectionBridge.lean) · 78 public theorems · 45 definitions · 1,388 lines

This module bridges three interrelated perspectives on covering spaces and local systems under standard Lean axioms:

1. **Sheaves of continuous local sections (`sheafOfSectionsOfCovering`)**: Continuous local sections of `p : TauCeti.CoveringSpace X` form a functorial sheaf of types on `X`, unique on connected opens, locally equivalent to `LocallyConstant V F`, and isomorphic to `TopCat.locallyConstantPresheaf X R` for `X × R → X`.
2. **Associated vector bundle sections (`associatedSectionEquivEquivariantMap`)**: For `hp : IsQuotientCoveringMap p G` and `ρ : G →* (F →L[𝕜] F)ˣ`, `hp.associatedSectionEquiv ρ` refines to `𝕜`-linear equivalences identifying sections, continuous sections, and flat sections with `G`-equivariant maps, continuous `G`-equivariant maps, and locally constant `G`-equivariant maps (and `G`-fixed vectors when `E` is connected), plus `characterCore` and `ρ = 1` compatibility.
3. **Simplicial realizations and open stars (`simplicialRealization_star_locallyConnected`)**: Standard simplices and `AbstractSimplicialComplex.Realization K` are locally path-connected and locally connected; every open star `K.openStarRealization v` is open, locally connected, path-connected, contractible, and trivializes every covering map over `Realization K`.

**Public declarations** (extracted from source; the module docstring lists none)

`covering_isEvenlyCovered_prodFst`, `covering_isCoveringMap_prodFst`, `coveringProdFst`, `covering_prodFst_coe`, `covering_prodFst_proj_apply`, `presheafOfSectionsOfCovering`, `presheafOfSectionsOfCovering_obj_def`, `presheafOfSectionsOfCovering_map_apply`, `isSheaf_presheafOfSectionsOfCovering`, `sheafOfSectionsOfCovering`, `sheafOfSectionsOfCovering_presheaf`, `presheafOfSectionsOfCoveringMap`, `presheafOfSectionsOfCoveringMap_app_apply`, `sheafOfSectionsOfCoveringMap`, `sheafOfSectionsOfCoveringMap_hom`, `sheafOfSectionsOfCoveringMap_hom_app_apply`, `sheafOfSectionsOfCoveringMap_id`, `sheafOfSectionsOfCoveringMap_comp`, `sheafOfSectionsOfCoveringFunctor`, `sheafOfSectionsOfCoveringFunctor_obj`, `sheafOfSectionsOfCoveringFunctor_map`, `sheafOfSectionsOfCovering_eq_of_apply_eq`, `sheafOfSectionsOfCovering_eq_of_isPreconnected`, `sheafOfSectionsOfCoveringEquivLocallyConstantOfTrivialization`, `sheafOfSectionsOfCovering_equiv_locallyConstant_of_trivialization_apply`, `sheafOfSectionsOfCovering_equiv_locallyConstant_of_trivialization_symm_apply`, `sheafOfSectionsOfCovering_equiv_locallyConstant_of_trivialization_map`, `sheafOfSectionsOfCoveringEquivFiberOfTrivialization`, `sheafOfSectionsOfCoveringEquivLocallyConstantOfIsEvenlyCovered`, `sheafOfSectionsOfCovering_equiv_locallyConstant_of_isEvenlyCovered_apply`, `sheafOfSectionsOfCovering_equiv_locallyConstant_of_isEvenlyCovered_symm_apply`, `sheafOfSectionsOfCovering_equiv_locallyConstant_of_isEvenlyCovered_map`, `sheafOfSectionsOfCoveringEquivFiberOfIsEvenlyCovered`, `sheafOfSectionsOfCovering_exists_nhds_equiv_locallyConstant`, `sheafOfSectionsOfCoveringProdFstEquivLocallyConstant`, `sheafOfSectionsOfCovering_prodFst_equiv_locallyConstant_apply`, `sheafOfSectionsOfCovering_prodFst_equiv_locallyConstant_symm_apply`, `sheafOfSectionsOfCoveringProdFstEquiv`, `sheafOfSectionsOfCovering_prodFstEquiv_apply`, `sheafOfSectionsOfCovering_prodFstEquiv_symm_apply` …

**Literature-linked results**

- *theorem, close match* — Sheaf condition and local constancy for covering sections, correspondence between flat sections of `E ×_G F` and `G`-invariant vectors on connected Galois covers, and contractibility/even-covering of simplicial open stars. (78 declarations; Bredon 1997; Spanier 1981; Hatcher 2002)

**Sources**: [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; Hatcher 2002, *Algebraic topology*


### Classification of Bouquets of Circles and Finitely Punctured Complex Planes

`PaperLib.AlgebraicTopology.FundamentalGroup.FreeClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/FreeClassification.lean) · 29 public theorems · 7 definitions · 599 lines

This module applies free-group rank invariance (obtained via abelianization in `Equiv.ofFreeGroupEquiv`) to classify bouquets of circles and complements of finite subsets of the complex plane up to homeomorphism, homotopy equivalence, and fundamental-group isomorphism. It constructs reindexing homeomorphisms on arbitrary wedge sums of pointed spaces, identifies the abelianized fundamental group of a bouquet of circles with `FreeAbelianGroup`, normalizes arbitrary finite subsets of $\mathbb{C}$ to standard integer points via Lagrange-interpolated polynomial shears, and proves the complete six-way classification equivalence for finitely punctured complex planes.

**Main declarations**

- `TauCeti.WedgeSum.reindexMap`, `TauCeti.WedgeSum.reindexHomeomorph`, `TauCeti.WedgeSum.abelianizationCircleFundamentalGroupAddEquiv`, `TauCeti.WedgeSum.nonempty_circleFundamentalGroupMulEquiv_iff`, `TauCeti.WedgeSum.nonempty_circleHomotopyEquiv_iff`, `TauCeti.WedgeSum.nonempty_circleHomeomorph_iff`, `TauCeti.WedgeSum.tfae_circle`: reindexing homeomorphisms of wedge sums, free-abelian identification of $\pi_1(\bigvee_i S^1)^{\mathrm{ab}}$, and classification of bouquets of circles
- `TauCeti.exists_homeomorph_complex_image_eq_range_ncard`, `TauCeti.exists_homeomorph_image_eq_iff_ncard_eq`, `TauCeti.nonempty_compl_homotopyEquiv_iff_ncard_eq`, `TauCeti.nonempty_compl_homeomorph_iff_ncard_eq`, `TauCeti.tfae_finite_compl_complex`: polynomial shear normalization of finite subsets of $\mathbb{C}$ and complete ambient homeomorphism, punctured-plane homeomorphism, homotopy-equivalence, and fundamental-group classification

**Literature-linked results**

- *theorem, close match* — TFAE classification of bouquets of circles `⋁_i S¹` up to homeomorphism, homotopy equivalence, `π₁`-isomorphism, and cardinal equality, plus classification of finitely punctured planes `ℂ \ s` by `#s`. (29 declarations; Hatcher 2002; Massey 1991)

**Sources**: Hatcher 2002, *Algebraic topology*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*


### Cosheaf Descent and Čech Refinement Invariance for Fundamental Groupoids

`PaperLib.AlgebraicTopology.FundamentalGroup.FundamentalGroupoid.Cech` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/FundamentalGroupoid/Cech.lean) · 69 public theorems · 18 definitions · 1,035 lines

This module develops cosheaf descent for functors, natural transformations, and natural isomorphisms out of fundamental groupoids along arbitrary neighbourhood covers, together with Čech colimit existence, refinement-map invariance, pullback open covers, and homotopy naturality of covered maps in `Grpd`, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.TopCat.pullbackOpens`: pullback of an open family along `f : X ⟶ Y` in `TopCat`.
- `PaperLib.FundamentalGroupoid.IsCompatibleFunctorFamily`, `PaperLib.FundamentalGroupoid.glueEquiv`: pairwise compatibility of local functors and descent equivalence with `FundamentalGroupoid X ⥤ D`.
- `PaperLib.FundamentalGroupoid.IsCompatibleNatTransFamily`, `PaperLib.FundamentalGroupoid.glueNatTrans`, `PaperLib.FundamentalGroupoid.glueNatTransEquiv`: compatibility and descent equivalence for natural transformations along neighbourhood covers.
- `PaperLib.FundamentalGroupoid.glueNatIso`: gluing of compatible local natural isomorphisms.
- `PaperLib.FundamentalGroupoid.cechRefinementRestrictCocone`, `PaperLib.FundamentalGroupoid.cechRefinementCocone`, `PaperLib.FundamentalGroupoid.isColimitCechCoconeIso`, `PaperLib.FundamentalGroupoid.cechColimitIso`, `PaperLib.FundamentalGroupoid.cechColimitCoverIso`, `PaperLib.FundamentalGroupoid.cechColimitRefinementHom`: Čech refinement cocones, colimit comparison isomorphisms, and refinement-induced colimit morphisms.
- `PaperLib.FundamentalGroupoid.cechMapRestrictCocone`, `PaperLib.FundamentalGroupoid.cechColimitMapHom`, `PaperLib.FundamentalGroupoid.cechMapDescFunctor`, `PaperLib.FundamentalGroupoid.cechMapDescHomotopicNatIso`: covered-map Čech cocones, induced colimit morphisms, descended functors, and trace-path natural isomorphisms.

**Main results**

- `PaperLib.TopCat.isOpenCover_pullbackOpens`: pullback of an open cover along `f : X ⟶ Y` is an open cover.
- `PaperLib.FundamentalGroupoid.natTrans_ext_iff`, `PaperLib.FundamentalGroupoid.isIso_natTrans_iff_forall_cover`: local extensionality and local invertibility criteria for natural transformations along neighbourhood covers.
- `PaperLib.FundamentalGroupoid.hasColimit_cechDiagram`, `PaperLib.FundamentalGroupoid.isColimit_desc_cechRefinementCocone`, `PaperLib.FundamentalGroupoid.cechRefinement_desc_eq`, `PaperLib.FundamentalGroupoid.isIso_cechColimitRefinementHom`, `PaperLib.FundamentalGroupoid.cechColimitRefinementHom_indep`: Čech colimit existence, strict identity refinement descent, and refinement-map independence.
- `PaperLib.FundamentalGroupoid.isColimit_desc_pullbackOpens`, `PaperLib.FundamentalGroupoid.cechColimitMapHom_comp_cechColimitIso`, `PaperLib.FundamentalGroupoid.cechMapDescFunctor_eq_map`, `PaperLib.FundamentalGroupoid.cechMapDescHomotopicNatIso_hom_app`: pullback-cover naturality and trace-path natural isomorphisms between Čech-descended functors of homotopic covered maps.

**Literature-linked results**

- *theorem, close match* — Unique descent of functors and natural transformations out of `FundamentalGroupoid X` from open-cover restrictions and canonical isomorphism of Čech colimits across cover refinements. (69 declarations; Brown 2006)

**Sources**: [Brown 2006](https://zbmath.org/?q=an:1093.55001), *Topology and groupoids*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Totally Path-Disconnected Spaces and Connected Components of Fundamental Groupoids

`PaperLib.AlgebraicTopology.FundamentalGroup.FundamentalGroupoid.ConnectedComponents` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/FundamentalGroupoid/ConnectedComponents.lean) · 62 public theorems · 17 definitions · 939 lines

This module develops totally path-disconnected spaces (`PaperLib.TotallyPathDisconnectedSpace`), the discrete characterization of the fundamental groupoid `FundamentalGroupoid X`, the component bijection `CategoryTheory.ConnectedComponents (FundamentalGroupoid X) ≃ ZerothHomotopy X`, and the equivalence between the fundamental groupoid of a path component and the corresponding categorical connected component of `FundamentalGroupoid X`, all proved under standard Lean axioms:

1. **Totally path-disconnected spaces and discrete fundamental groupoids**: we define `PaperLib.TotallyPathDisconnectedSpace`, prove characterizations via constant paths, singleton path components, and injectivity of `ZerothHomotopy.mk`, establish closure under continuous injections, embeddings, subspaces, products, and indexed/binary disjoint unions, exhibit `ℚ` as a nontrivial totally path-disconnected space whose topology is not discrete (and `ℝ` as a nontrivial negative witness), and prove that `PaperLib.FundamentalGroupoid.discreteFunctor X` is an equivalence (or an isomorphism in `Grpd`) if and only if `X` is totally path-disconnected.
2. **Connected components and path-component subgroupoids**: we prove `Zigzag x y ↔ Nonempty (x ⟶ y)` in any groupoid, construct `PaperLib.FundamentalGroupoid.connectedComponentsEquivZerothHomotopy` without local assumptions (and `PaperLib.FundamentalGroupoid.connectedComponentsEquivTopological` under `LocallyPathConnectedSpace X`), establish `IsConnected (FundamentalGroupoid X) ↔ PathConnectedSpace X`, prove full faithfulness of `FundamentalGroupoid.map (ContinuousMap.subtypeVal (pathComponent x₀))`, and construct the explicit equivalence `PaperLib.FundamentalGroupoid.pathComponentEquivComponent` (and strict `Grpd` isomorphism `PaperLib.FundamentalGroupoid.pathComponentIsoComponent`).

**Main definitions**

- `PaperLib.TotallyPathDisconnectedSpace`, `PaperLib.ZerothHomotopy.equivOfTotallyPathDisconnected`, `PaperLib.ZerothHomotopy.map`: totally path-disconnected spaces and induced maps and bijections on `ZerothHomotopy`.
- `PaperLib.FundamentalGroupoid.discreteFunctor`, `PaperLib.FundamentalGroupoid.toDiscrete`, `PaperLib.FundamentalGroupoid.discreteEquivOfTotallyPathDisconnected`, `PaperLib.FundamentalGroupoid.discreteIsoOfTotallyPathDisconnected`, `PaperLib.FundamentalGroupoid.discreteIso`, `PaperLib.FundamentalGroupoid.isInitialOfIsEmpty`: comparison functors with `Discrete X` and initiality of `FundamentalGroupoid X` for empty `X`.
- `PaperLib.CategoryTheory.ObjectProperty.FullSubcategory.instGroupoid`: induced groupoid structure on any full subcategory of a groupoid.
- `PaperLib.FundamentalGroupoid.connectedComponentsEquivZerothHomotopy`, `PaperLib.FundamentalGroupoid.connectedComponentsEquivTopological`: natural bijections from categorical connected components of `FundamentalGroupoid X` to `ZerothHomotopy X` and topological `ConnectedComponents X`.
- `PaperLib.FundamentalGroupoid.fullyFaithfulMapPathComponent`, `PaperLib.FundamentalGroupoid.pathComponentToComponent`, `PaperLib.FundamentalGroupoid.componentToPathComponent`, `PaperLib.FundamentalGroupoid.pathComponentIsoComponent`, `PaperLib.FundamentalGroupoid.pathComponentEquivComponent`: equivalence and `Grpd` isomorphism between `FundamentalGroupoid ↥(pathComponent x₀)` and the categorical component subgroupoid.

**Main results**

- `PaperLib.totallyPathDisconnectedSpace_iff_forall_path_const`, `PaperLib.totallyPathDisconnectedSpace_iff_pathComponent_eq_singleton`, `PaperLib.ZerothHomotopy.mk_injective_iff_totallyPathDisconnectedSpace`: characterizations of totally path-disconnected spaces.
- `PaperLib.Rat.instTotallyPathDisconnectedSpace`, `PaperLib.exists_nontrivial_totallyPathDisconnected_not_discrete`, `PaperLib.not_totallyPathDisconnectedSpace_of_pathConnectedSpace`, `PaperLib.Real.not_totallyPathDisconnectedSpace`, `PaperLib.exists_nontrivial_not_totallyPathDisconnectedSpace`: permanence, positive witness `ℚ`, and negative witness `ℝ`.
- `PaperLib.FundamentalGroupoid.isFull_discreteFunctor_iff`, `PaperLib.FundamentalGroupoid.isEquivalence_discreteFunctor_iff`, `PaperLib.FundamentalGroupoid.isIso_discreteFunctor_iff`, `PaperLib.FundamentalGroupoid.isTotallyDisconnected_iff`: characterizations of when `FundamentalGroupoid X` is discrete or totally disconnected.
- `PaperLib.CategoryTheory.Groupoid.zag_iff_nonempty_hom`, `PaperLib.CategoryTheory.Groupoid.zigzag_iff_nonempty_hom`, `PaperLib.CategoryTheory.Groupoid.connectedComponents_mk_eq_mk_iff_nonempty_hom`, `PaperLib.FundamentalGroupoid.nonempty_hom_iff_joined`, `PaperLib.FundamentalGroupoid.zigzag_iff_joined`, `PaperLib.ContinuousMap.Homotopic.zerothHomotopy_map_eq`, `PaperLib.FundamentalGroupoid.isPreconnected_iff_forall_joined`, `PaperLib.FundamentalGroupoid.isConnected_iff_pathConnectedSpace`: groupoid zigzags, homotopy invariance of `PaperLib.ZerothHomotopy.map`, and connectedness characterizations.

**Literature-linked results**

- *theorem, close match* — Equivalence between `FundamentalGroupoid X` and `Discrete X` iff `X` is totally path-disconnected (with `ℚ` as non-discrete witness), plus natural bijection `π₀(Π₁ X) ≃ π₀(X)` and full-subcategory decomposition into path components. (82 declarations; Brown 2006; Riehl 2017; Munkres 2000)

**Sources**: [Brown 2006](https://zbmath.org/?q=an:1093.55001), *Topology and groupoids*; [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*; Munkres 2000, *Topology*


### Coproducts in `Grpd` and Fundamental Groupoids of Disjoint Unions

`PaperLib.AlgebraicTopology.FundamentalGroup.FundamentalGroupoid.Coproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/FundamentalGroupoid/Coproduct.lean) · 53 public theorems · 24 definitions · 970 lines

This module equips indexed and binary disjoint unions of groupoids with `Groupoid` structures, constructs arbitrary indexed and binary coproducts in `Grpd`, and proves that the fundamental groupoid functor preserves indexed (`Σ i, X i`) and binary (`X ⊕ Y`) disjoint unions up to strict `Grpd` isomorphism and categorical equivalence, all proved under standard Lean axioms:

1. **Groupoid coproducts**: we construct `PaperLib.CategoryTheory.Sigma.instGroupoid` on `Σ i, C i` and `PaperLib.CategoryTheory.Sum.instGroupoid` on `C ⊕ D`, build explicit colimit cofans `PaperLib.CategoryTheory.Grpd.sigmaCofan` and `PaperLib.CategoryTheory.Grpd.binaryCofan`, and register `Limits.HasCoproducts.{u} Grpd.{u, u}` (`PaperLib.CategoryTheory.Grpd.hasCoproducts`) and `Limits.HasBinaryCoproducts Grpd.{u, u}` (`PaperLib.CategoryTheory.Grpd.hasBinaryCoproducts`).
2. **Fundamental groupoids of indexed disjoint unions**: via `Path.Homotopic.Quotient.sigma_fst_eq` and `exists_map_sigmaMk_eq`, we prove `PaperLib.FundamentalGroupoid.sigmaMk_homotopic_iff`, construct mutually inverse functors `PaperLib.FundamentalGroupoid.sigmaToSigmaTop` and `PaperLib.FundamentalGroupoid.sigmaTopToSigma`, bundle them into `PaperLib.FundamentalGroupoid.sigmaIso` and `PaperLib.FundamentalGroupoid.sigmaEquiv`, and prove that `FundamentalGroupoid (Σ i, X i)` is a colimit cofan in `Grpd.{u, u}` (`PaperLib.FundamentalGroupoid.isColimitSigmaCofan`).
3. **Fundamental groupoids of binary disjoint unions**: we construct mutually inverse functors `PaperLib.FundamentalGroupoid.sumToSumTop` and `PaperLib.FundamentalGroupoid.sumTopToSum`, bundle them into `PaperLib.FundamentalGroupoid.sumIso` and `PaperLib.FundamentalGroupoid.sumEquiv`, and prove that `FundamentalGroupoid (X ⊕ Y)` is a binary coproduct cofan in `Grpd.{u, u}` (`PaperLib.FundamentalGroupoid.isColimitSumBinaryCofan`).
4. **Locally path-connected decomposition**: under `[LocallyPathConnectedSpace X]`, we construct `PaperLib.ZerothHomotopy.sigmaPathComponentHomeomorph`, `PaperLib.FundamentalGroupoid.zerothHomotopySigmaIso`, and `PaperLib.FundamentalGroupoid.zerothHomotopySigmaEquiv`.

**Main definitions**

- `PaperLib.CategoryTheory.Sigma.SigmaHom.inv`, `PaperLib.CategoryTheory.Sigma.instGroupoid`, `PaperLib.CategoryTheory.Sum.instGroupoid`: groupoid structures on indexed and binary disjoint unions of groupoids.
- `PaperLib.CategoryTheory.Grpd.sigmaCofan`, `PaperLib.CategoryTheory.Grpd.sigmaCofanIsColimit`, `PaperLib.CategoryTheory.Grpd.hasCoproducts`, `PaperLib.CategoryTheory.Grpd.sigmaIsoSigma`, `PaperLib.CategoryTheory.Grpd.binaryCofan`, `PaperLib.CategoryTheory.Grpd.binaryCofanIsColimit`, `PaperLib.CategoryTheory.Grpd.hasBinaryCoproduct`, `PaperLib.CategoryTheory.Grpd.hasBinaryCoproducts`, `PaperLib.CategoryTheory.Grpd.sumIsoCoprod`: explicit indexed and binary coproduct cofans and canonical isomorphisms in `Grpd.{u, u}`.
- `PaperLib.FundamentalGroupoid.sigmaToSigmaTop`, `PaperLib.FundamentalGroupoid.fullyFaithfulSigmaToSigmaTop`, `PaperLib.FundamentalGroupoid.sigmaTopToSigma`, `PaperLib.FundamentalGroupoid.sigmaIso`, `PaperLib.FundamentalGroupoid.sigmaEquiv`, `PaperLib.FundamentalGroupoid.sigmaTopCofan`, `PaperLib.FundamentalGroupoid.isColimitSigmaCofan`: comparison functors, strict `Grpd` isomorphism, equivalence, and colimit cofan for `FundamentalGroupoid (Σ i, X i)`.
- `PaperLib.FundamentalGroupoid.sumToSumTop`, `PaperLib.FundamentalGroupoid.fullyFaithfulSumToSumTop`, `PaperLib.FundamentalGroupoid.sumTopToSum`, `PaperLib.FundamentalGroupoid.sumIso`, `PaperLib.FundamentalGroupoid.sumEquiv`, `PaperLib.FundamentalGroupoid.sumTopBinaryCofan`, `PaperLib.FundamentalGroupoid.isColimitSumBinaryCofan`: comparison functors, strict `Grpd` isomorphism, equivalence, and binary colimit cofan for `FundamentalGroupoid (X ⊕ Y)`.
- `PaperLib.ZerothHomotopy.sigmaPathComponentHomeomorph`, `PaperLib.FundamentalGroupoid.zerothHomotopySigmaIso`, `PaperLib.FundamentalGroupoid.zerothHomotopySigmaEquiv`: locally path-connected coproduct decomposition over `ZerothHomotopy X`.

**Main results**

- `PaperLib.CategoryTheory.Sigma.groupoidInv_mk`, `PaperLib.CategoryTheory.Sigma.inv_mk`, `PaperLib.CategoryTheory.Sum.inv_inl_down`, `PaperLib.CategoryTheory.Sum.inv_inr_down`: inversion formulas in disjoint-union groupoids.
- `PaperLib.Joined.not_inl_inr`, `PaperLib.FundamentalGroupoid.sigmaMk_homotopic_iff`, `PaperLib.FundamentalGroupoid.instFullSigmaToSigmaTop`, `PaperLib.FundamentalGroupoid.instFaithfulSigmaToSigmaTop`, `PaperLib.FundamentalGroupoid.sigmaToSigmaTop_comp_sigmaTopToSigma`, `PaperLib.FundamentalGroupoid.sigmaTopToSigma_comp_sigmaToSigmaTop`: homotopy separation across summands and strict inverse functor laws for indexed disjoint unions.
- `PaperLib.FundamentalGroupoid.instFullSumToSumTop`, `PaperLib.FundamentalGroupoid.instFaithfulSumToSumTop`, `PaperLib.FundamentalGroupoid.sumToSumTop_comp_sumTopToSum`, `PaperLib.FundamentalGroupoid.sumTopToSum_comp_sumToSumTop`: full faithfulness and strict inverse functor laws for binary disjoint unions.
- `PaperLib.ZerothHomotopy.mk_preimage_singleton`, `PaperLib.ZerothHomotopy.isOpen_mk_preimage_singleton`, `PaperLib.FundamentalGroupoid.incl_comp_zerothHomotopySigmaIso_hom`: open path-component fibres and summand-inclusion compatibility.

**Literature-linked results**

- *theorem, exact match* — Existence of small and binary coproducts in `Grpd`, preservation of topological disjoint unions by `FundamentalGroupoid`, and decomposition of locally path-connected spaces into path components. (62 declarations; Brown 2006; Riehl 2017)

**Sources**: [Brown 2006](https://zbmath.org/?q=an:1093.55001), *Topology and groupoids*; [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Spanier Subgroups and the Lasso Topology on Fundamental Groupoids

`PaperLib.AlgebraicTopology.FundamentalGroup.FundamentalGroupoid.LassoTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/FundamentalGroupoid/LassoTopology.lean) · 92 public theorems · 22 definitions · 1,484 lines

This module develops open-cover Spanier subgroups $\pi_1(\mathcal{U}, x) \trianglelefteq \pi_1(Y, x)$ and the Lasso topology $\Pi_1^{\mathrm{l}}(Y)$ on the total arrow space of the fundamental groupoid of a topological space $Y$, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), establishing topological groupoid structure on locally path-connected spaces (sharp on `ℚ`), functoriality, and homotopy pushforwards.

**Main definitions**

- `PaperLib.ContinuousMap.Prod.mk`, `PaperLib.FundamentalGroupoid.IsOpenCover`, `PaperLib.FundamentalGroupoid.homotopySliceCover`: slice embeddings and open covers.
- `PaperLib.FundamentalGroup.spanierGenerators`, `PaperLib.FundamentalGroup.spanierSubgroup`, `PaperLib.FundamentalGroup.spanierSubgroupMulEquivOfPath`: Spanier subgroups and conjugation.
- `PaperLib.FundamentalGroupoid.Lasso`, `PaperLib.FundamentalGroupoid.Lasso.basicSet`, `PaperLib.FundamentalGroupoid.Lasso.basis`, `PaperLib.FundamentalGroupoid.Lasso.invMap`, `PaperLib.FundamentalGroupoid.Lasso.map`, `PaperLib.FundamentalGroupoid.Lasso.mapTotal`, `PaperLib.FundamentalGroupoid.Lasso.sliceMap`, `PaperLib.FundamentalGroupoid.Lasso.homotopyMap`.

**Main results**

- `PaperLib.FundamentalGroup.normal_spanierSubgroup`, `PaperLib.FundamentalGroup.spanierSubgroup_mono`, `PaperLib.FundamentalGroup.map_mem_spanierSubgroup`, `PaperLib.FundamentalGroup.map_homotopy_mem_spanierSubgroup`, `PaperLib.FundamentalGroup.spanierSubgroup_eq_bot_of_isSimplyConnected`.
- `PaperLib.FundamentalGroupoid.Lasso.isTopologicalBasis_basis`, `PaperLib.FundamentalGroupoid.Lasso.mem_nhds_iff`, `PaperLib.FundamentalGroupoid.Lasso.instIsTopologicalGroupoid`, `PaperLib.FundamentalGroupoid.Lasso.not_continuous_unit_rat`, `PaperLib.FundamentalGroupoid.Lasso.isTopologicallyContinuous_map`, `PaperLib.FundamentalGroupoid.Lasso.isEmbedding_mapTotal_of_leftInverse`, `PaperLib.FundamentalGroupoid.Lasso.exists_strong_deformation_retraction_of_homotopy`.

**Literature-linked results**

- *theorem, exact match* — Normality, conjugation transport along paths, refinement monotonicity, and functoriality of open-cover Spanier subgroups. (30 declarations; Spanier 1981)
- *theorem, exact match* — Topological basis axioms, continuity of source, target, inversion, and composition on `Π₁^{lasso}(X)`, characterization of unit-section continuity (`IsTopologicalGroupoid`) by local path-connectedness (failing on `ℚ`), and homotopy deformation retractions. (67 declarations; Brodskiy, Dydak, Labuz & Mitra 2012; Pakdaman & Shahini 2021)

**Sources**: [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Brown 2006](https://zbmath.org/?q=an:1093.55001), *Topology and groupoids*; [Brodskiy, Dydak, Labuz & Mitra 2012](https://doi.org/10.4064/fm218-1-2), *Covering maps for locally path-connected spaces*; [Pakdaman & Shahini 2021](https://doi.org/10.1016/j.topol.2021.107838), *The fundamental groupoid as a topological groupoid: Lasso topology*


### Fundamental Groups and Singular Homology of Finite Graphs

`PaperLib.AlgebraicTopology.FundamentalGroup.Graph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/Graph.lean) · 17 public theorems · 8 definitions · 1,138 lines

This module develops the geometric realization, homotopy type, fundamental group, and singular homology of simple graphs modeled as `1`-dimensional abstract simplicial complexes, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Graph simplicial complex (`SimpleGraph.toSimplicialComplex`)**: given any simple graph `G` on `V`, its `1`-dimensional simplicial complex `G.toSimplicialComplex` has faces consisting of all singleton vertices `{v}` and all adjacent pairs `{u, v}` (never filling triangles), with canonical vertex embedding `G.vertexRealization v` into the weak geometric realization `AbstractSimplicialComplex.Realization G.toSimplicialComplex`. Connectedness of `G` yields path connectedness of `|G|` (`SimpleGraph.Connected.pathConnectedSpace_realization`).
2. **Contractibility of finite trees (`SimpleGraph.IsTree.contractibleSpace_realization`)**: every finite tree `T` has contractible geometric realization `|T|`, proved by induction on vertex cardinality via an explicit barycentric straight-line deformation retraction collapsing a leaf onto its unique neighbor. In particular, `|T|` is simply connected and has trivial fundamental group at every basepoint.
3. **Fundamental group of a finite connected graph (`SimpleGraph.Connected.nonempty_fundamentalGroup_realization_mulEquiv_freeGroup`)**: extracting a spanning tree `T ≤ G` realizes `|T|` as a contractible CW subcomplex of `|G|` (hence having the homotopy extension property by `TauCeti.hasHomotopyExtensionProperty_base`). Collapsing `|T|` to the wedge point gives a quotient map from `|G|` onto the wedge of circles indexed by the off-tree edges `S = G.edgeSet \ T.edgeSet`, which is a homotopy equivalence by `TauCeti.HasHomotopyExtensionProperty.collapseHomotopyEquiv`. Combining with `TauCeti.WedgeSum.circleFundamentalGroupMulEquiv` identifies `π₁(|G|, x)` with `FreeGroup (Fin (G.edgeSet.ncard + 1 - Nat.card V))` (and `FreeGroup (Fin (G.edgeFinset.card + 1 - Fintype.card V))` in the `Fintype` variant).
4. **Singular homology of `1`-dimensional complexes and finite connected graphs**: vanishing of `Hₙ(|K|; R)` for `n ≥ 2` on any `1`-dimensional simplicial complex `K` with coefficients in an `AB4` abelian category, `H₀(|K|; R) ≃ₗ[R] R` for path-connected `|K|`, and `H₁(|G|; ℤ) ≃ₗ[ℤ] (Fin (G.edgeSet.ncard + 1 - Nat.card V) → ℤ)` via the degree-one Hurewicz isomorphism (`TauCeti.HurewiczOne.hurewiczHomologyAddEquiv`).

**Main definitions**

- `SimpleGraph.toSimplicialComplex`: the `1`-dimensional abstract simplicial complex of a simple graph.
- `SimpleGraph.vertexRealization`: the canonical vertex embedding into the geometric realization.
- `SimpleGraph.Connected.singularHomologyZeroRealizationLinearEquiv`, `AbstractSimplicialComplex.singularHomologyZeroRealizationLinearEquiv`: `H₀(|K|; R) ≃ₗ[R] R` for path-connected realizations.

**Main results**

- `SimpleGraph.Connected.pathConnectedSpace_realization`: path connectedness of connected graph realizations.
- `SimpleGraph.IsTree.contractibleSpace_realization`, `SimpleGraph.IsTree.subsingleton_fundamentalGroup_realization`: contractibility and trivial fundamental groups of finite trees.
- `SimpleGraph.Connected.nonempty_fundamentalGroup_realization_mulEquiv_freeGroup`, `SimpleGraph.Connected.nonempty_fundamentalGroup_realization_mulEquiv_freeGroup_fin`: free-group identification of `π₁(|G|, x)` for finite connected graphs.
- `AbstractSimplicialComplex.isZero_singularHomology_of_dim_le_one`: vanishing of `Hₙ(|K|; R)` for `n ≥ 2` on `1`-dimensional simplicial complexes.
- `SimpleGraph.Connected.nonempty_singularHomologyOne_realization_linearEquiv`, `SimpleGraph.Connected.finrank_singularHomologyOne_realization`: first integral singular homology and first Betti number of finite connected graphs.

**Sources**: Hatcher 2002, *Algebraic topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*


### H-Space Multiplication Bifunctors, Circle Winding Loops, and Serre's Eckmann–Hilton Theorem

`PaperLib.AlgebraicTopology.FundamentalGroup.HSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/HSpace.lean) · 33 public theorems · 9 definitions · 529 lines

Let `Y` be a topological H-space (`[TopologicalSpace Y] [HSpace Y]`) with continuous binary multiplication `HSpace.hmul` (`y₁ ⋀ y₂`) and homotopy neutral element `HSpace.e`. Building on `TauCeti.AlgebraicTopology.FundamentalGroupoid.HSpace` and `TauCeti.AlgebraicTopology.UniversalCover.Circle.FundamentalGroup`, this module develops the H-multiplication bifunctor on `FundamentalGroupoid Y`, explicit exponential winding loops on `Circle`, and Serre's Eckmann–Hilton commutativity theorem for `FundamentalGroup Y`, all proved under standard Lean axioms:

1. **Exponential winding loops and `π₁(S¹, 1) ≅ ℤ`**: for `n : ℤ`, the `n`-fold exponential loop `PaperLib.Circle.expWindingLoop n` (`t ↦ exp(2πint)` based at `1 : Circle`) has winding degree `n`, and sending `Multiplicative.ofAdd n` to its path-homotopy class defines an explicit group isomorphism `PaperLib.Circle.zpowersExpLoopEquiv` from `Multiplicative ℤ` to `FundamentalGroup Circle 1` inverse to `Circle.fundamentalGroupMulEquiv 1`.
2. **H-multiplication bifunctor and unitors**: `HSpace.pathHmul` assembles into a bifunctor `PaperLib.HSpace.hmulFunctor` factoring through `FundamentalGroupoidFunctor.prodToProdTop` and `FundamentalGroupoid.map HSpace.hmul`. Fixing either argument at `⟨HSpace.e⟩` yields endofunctors naturally isomorphic to `𝟭 (FundamentalGroupoid Y)` via the trace paths of `HSpace.eHmul` and `HSpace.hmulE`, coherent at `⟨HSpace.e⟩` with `eqToHom (congrArg FundamentalGroupoid.mk HSpace.hmul_e_e)`.
3. **Loop H-product and Serre's Eckmann–Hilton theorem**: transporting `HSpace.pathHmul` along `HSpace.hmul_e_e` (via `HSpace.loopHmul`) defines a unital binary operation `PaperLib.HSpace.loopProduct` on `FundamentalGroup Y HSpace.e` satisfying middle-four interchange with loop concatenation. By `EckmannHilton`, the two operations coincide and `FundamentalGroup Y y` is abelian at `HSpace.e`, across its path component, and globally when `Y` is path-connected, with nontriviality on `Metric.sphere (0 : ℂ) 1`.

**Main definitions**

- `PaperLib.Circle.expWindingLoop`: the `n`-fold exponential winding loop `t ↦ exp(2πint)` based at `1 : Circle`.
- `PaperLib.Circle.zpowersExpLoopEquiv`: explicit group isomorphism `Multiplicative ℤ ≃* FundamentalGroup Circle 1` inverse to `Circle.fundamentalGroupMulEquiv 1`.
- `PaperLib.HSpace.hmulFunctor`: the H-multiplication bifunctor `FundamentalGroupoid Y × FundamentalGroupoid Y ⥤ FundamentalGroupoid Y`.
- `PaperLib.HSpace.leftUnitorNatIso`, `PaperLib.HSpace.rightUnitorNatIso`: explicit left and right unit natural isomorphisms on `FundamentalGroupoid Y` at `⟨HSpace.e⟩`.
- `PaperLib.HSpace.loopProduct`: the loop H-product on `FundamentalGroup Y HSpace.e`.
- `PaperLib.HSpace.fundamentalGroupCommGroup`, `PaperLib.HSpace.fundamentalGroupCommGroupOfJoined`, `PaperLib.HSpace.fundamentalGroupCommGroupOfPathConnected`: commutative group structures on `FundamentalGroup Y y` for an H-space `Y` (non-instance `def`s to avoid diamonds with `FundamentalGroup.instCommGroup`).

**Main results**

- `PaperLib.Circle.expWindingLoop_apply`, `PaperLib.Circle.expWindingLoop_apply_coe`, `PaperLib.Circle.expWindingLoop_zero`, `PaperLib.Circle.expWindingLoop_one`, `PaperLib.Circle.expWindingLoop_neg`, `PaperLib.Circle.degree_expWindingLoop`, `PaperLib.Circle.zpowersExpLoopEquiv_ofAdd`, `PaperLib.Circle.zpowersExpLoopEquiv_symm_apply`, `PaperLib.Circle.zpowersExpLoopEquiv_symm_fromPath`, `PaperLib.Circle.zpowersExpLoopEquiv_eq_symm`, `PaperLib.Circle.fromPath_expWindingLoop_eq_zpow`: evaluation, degree, and generator properties of `PaperLib.Circle.expWindingLoop` and `PaperLib.Circle.zpowersExpLoopEquiv`.
- `PaperLib.HSpace.hmulFunctor_obj`, `PaperLib.HSpace.hmulFunctor_map`, `PaperLib.HSpace.hmulFunctor_eq_prodToProdTop_comp_map`: object/morphism formulas and product comparison factorization for `PaperLib.HSpace.hmulFunctor`.
- `PaperLib.HSpace.leftUnitorNatIso_hom_app`, `PaperLib.HSpace.leftUnitorNatIso_inv_app`, `PaperLib.HSpace.leftUnitorNatIso_hom_app_e`, `PaperLib.HSpace.leftUnitorNatIso_inv_app_e`, `PaperLib.HSpace.rightUnitorNatIso_hom_app`, `PaperLib.HSpace.rightUnitorNatIso_inv_app`, `PaperLib.HSpace.rightUnitorNatIso_hom_app_e`, `PaperLib.HSpace.rightUnitorNatIso_inv_app_e`, `PaperLib.HSpace.leftUnitorNatIso_hom_app_e_eq_rightUnitorNatIso_hom_app_e`: component formulas and basepoint coherence for the unitors.
- `PaperLib.HSpace.loopHmul_asHom`, `PaperLib.HSpace.one_loopHmul`, `PaperLib.HSpace.loopHmul_one`, `PaperLib.HSpace.loopHmul_mul_mul`: unit laws and middle-four interchange for `PaperLib.HSpace.loopProduct`.
- `PaperLib.HSpace.loopHmul_eq_mul`, `PaperLib.HSpace.fundamentalGroup_mul_comm`, `PaperLib.HSpace.fundamentalGroup_mul_comm_of_joined`, `PaperLib.HSpace.fundamentalGroup_mul_comm_of_pathConnected`: Serre's Eckmann–Hilton theorem at `HSpace.e`, on its path component, and on path-connected H-spaces.
- `PaperLib.HSpace.nontrivial_sphere_complex_one`, `PaperLib.HSpace.nontrivial_fundamentalGroup_sphere_complex_one`: nontriviality of the complex unit circle `Metric.sphere (0 : ℂ) 1` and its fundamental group at `HSpace.e`.

**Sources**: [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*; Hatcher 2002, *Algebraic topology*


### First Singular Homology Quotients, Resolution Diagrams, and Finite-Quotient Combinations

`PaperLib.AlgebraicTopology.FundamentalGroup.HurewiczQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/HurewiczQuotient.lean) · 75 public theorems · 13 definitions · 1,094 lines

Reusable degree-one singular homology quotient machinery, commutative resolution / open-inclusion diagram chases in `AddCommGroup` and `TopCat.{0}`, exact GCD quotient identifications for finitely generated weighted subgroups of `ZMod b`, and nonzero integer linear combination generation in finite abelian quotients.

**Main declarations**

- `TauCeti.HurewiczOne.firstSingularHomology`, `firstSingularHomologyMap`, `firstSingularHomologyHomeo`: `H₁(X; ℤ)`, functorial induced maps, homeomorphism isomorphisms, and Hurewicz naturality
- `AddMonoidHom.quotientKerEquivOfCompEquiv`, `equivOfCompEquivKerMap`, `equivOfCompEquivKerEq`, image/index transport theorems for quotient resolution diagrams, and `AddMonoidHom.range_quotientMk'_comp_eq_closure_of_annihilates`
- `TauCeti.HurewiczOne.firstSingularHomologyEquivOfHomeoPair`, `firstSingularHomologyEquivOfResolution`, and `TopCat.{0}` specializations
- `ZMod.weightedNatSpan`, `weightedNatSpan_eq_zmultiples_gcd`, `quotientWeightedNatSpanEquiv`, `card_quotient_weightedNatSpan`, `index_weightedNatSpan`, `meridianCombination`
- `AddMonoidHom.nonzeroIntCombImage`, `intCombSubgroup`, `zero_mem_nonzeroIntCombImage`, `nonzeroIntCombImage_eq_intCombSubgroup`, and sharpness counterexamples

**Literature-linked results**

- *theorem, close match* — Commutativity of `firstSingularHomologyMap` with the degree-1 Hurewicz equivalence `π₁(X, x)^ab ≃+ H₁(X; ℤ)` and image/index transport across quotient resolutions. (30 declarations; Hatcher 2002; Massey 1980)
- *theorem, close match* — Subgroup image and index preservation under kernel-compatible homomorphisms and identification `(ZMod m) ⧸ weightedNatSpan ≃+ ZMod (Nat.gcd m d)`. (45 declarations; Lang 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Simple Connectedness of Complements of Pairwise Disjoint Hypographs

`PaperLib.AlgebraicTopology.FundamentalGroup.HypographComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/HypographComplement.lean) · 18 public theorems · 3 definitions · 409 lines

This module proves that in a finite-dimensional coordinate space `ι → ℝ`, removing any finite family of pairwise disjoint closed coordinate hypographs `{u | u q ≤ φ q u}` indexed by `Λ : Finset ι` leaves a nonempty, open, path-connected, and simply connected domain, provided each threshold function `φ q` (`q ∈ Λ`) is continuous and independent of the `q`-th coordinate `u q`.

**Main declarations**

- `TauCeti.coordHypograph`, `TauCeti.hypographUnion`, `TauCeti.hypographComplement`
- `TauCeti.isClosed_coordHypograph`, `TauCeti.isClosed_hypographUnion`, `TauCeti.isOpen_hypographComplement`
- `TauCeti.nonempty_hypographComplement`, `TauCeti.isPathConnected_hypographComplement`, `TauCeti.isSimplyConnected_hypographComplement`, `TauCeti.simplyConnectedSpace_hypographComplement`
- `TauCeti.isSimplyConnected_parabolicEpigraph`, `TauCeti.hypographComplement_diagonalPair_eq_empty`, `TauCeti.not_isSimplyConnected_diagonalPair`, `TauCeti.not_isSimplyConnected_slabComplement`

**Literature-linked results**

- *theorem, narrower than source* — Openness, path-connectedness, and simple connectedness of complements of finitely many continuous hypographs along a single coordinate axis, with two-axis counterexample witnesses. (18 declarations; Hatcher 2002; Munkres 2000)

**Sources**: Hatcher 2002, *Algebraic topology*; Munkres 2000, *Topology*


### Topological Mapping Cones and Fundamental-Group Presentations

`PaperLib.AlgebraicTopology.FundamentalGroup.MappingCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/MappingCone.lean) · 27 public theorems · 16 definitions · 748 lines

This module equips the topological mapping cone `TauCeti.MappingCone f` of a continuous map `f : C(X, Y)` with its canonical cone map `MappingCone.fromTopCone` and pushout universal property `MappingCone.pushoutEquiv` over `TopCone X`, and proves its fundamental-group presentation via the based Seifert--van Kampen theorem:

1. For every `f : C(X, Y)` and `x₀ : X`, the normal closure of `Set.range (FundamentalGroup.map f x₀)` lies in `(FundamentalGroup.map (mkBase f) (f x₀)).ker` (`MappingCone.normalClosure_range_le_ker`).
2. When `X` and `Y` are path-connected, `(mkBase f)_*` is surjective (`MappingCone.surjective_map_mkBase`) with kernel equal to that normal closure (`MappingCone.ker_map_mkBase`), giving `MappingCone.fundamentalGroupQuotientEquiv` and `MappingCone.simplyConnectedSpace_iff`.

**Main declarations**

- `TauCeti.MappingCone.instInhabited`, `TauCeti.MappingCone.instNontrivial`, `TauCeti.MappingCone.fromTopCone`, `TauCeti.MappingCone.fromTopCone_def`, `TauCeti.MappingCone.fromTopCone_apex`, `TauCeti.MappingCone.fromTopCone_mkCone`, `TauCeti.MappingCone.fromTopCone_incl`, `TauCeti.MappingCone.fromTopCone_comp_incl`
- `TauCeti.MappingCone.descPushout`, `TauCeti.MappingCone.descPushout_def`, `TauCeti.MappingCone.descPushout_apex`, `TauCeti.MappingCone.descPushout_mkCyl`, `TauCeti.MappingCone.descPushout_mkBase`, `TauCeti.MappingCone.descPushout_fromTopCone`, `TauCeti.MappingCone.descPushout_comp_mkBase`, `TauCeti.MappingCone.descPushout_comp_fromTopCone`, `TauCeti.MappingCone.descPushout_unique`, `TauCeti.MappingCone.pushoutEquiv`, `TauCeti.MappingCone.pushoutEquiv_def`, `TauCeti.MappingCone.pushoutEquiv_apply`, `TauCeti.MappingCone.pushoutEquiv_symm_apply_coe_fst`, `TauCeti.MappingCone.pushoutEquiv_symm_apply_coe_snd`
- `TauCeti.MappingCone.normalClosure_range_le_ker`, `TauCeti.MappingCone.instPathConnectedSpace`, `TauCeti.MappingCone.surjective_map_mkBase`, `TauCeti.MappingCone.ker_map_mkBase`, `TauCeti.MappingCone.fundamentalGroupQuotientEquiv`, `TauCeti.MappingCone.fundamentalGroupQuotientEquiv_def`, `TauCeti.MappingCone.fundamentalGroupQuotientEquiv_mk`, `TauCeti.MappingCone.fundamentalGroupQuotientEquiv_symm_map_mkBase`, `TauCeti.MappingCone.simplyConnectedSpace_iff`, `TauCeti.MappingCone.simplyConnectedSpace_of_surjective_map`, `TauCeti.MappingCone.simplyConnectedSpace_id_circle`, `TauCeti.MappingCone.not_simplyConnectedSpace_const_circle`

**Literature-linked results**

- *theorem, exact match* — Pushout universal property of the mapping cone and Seifert–van Kampen normal-closure presentation of `π₁(MappingCone f)` with simple-connectedness criteria. (30 declarations; Hatcher 2002; Whitehead 1978)

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### The Compact-Open Based Loop Space and the Quasitopological Fundamental Group

`PaperLib.AlgebraicTopology.FundamentalGroup.Quasitopological` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/Quasitopological.lean) · 164 public theorems · 35 definitions · 1,349 lines

This module constructs the compact-open based loop space and the quasitopological fundamental group of a pointed topological space `(X, x₀)`, develops the general axiom system of quasitopological groups, establishes unconditional continuity of inversion and homeomorphic left and right translations on the quasitopological fundamental group, proves covariant functoriality and basepoint-change topological-group isomorphisms along paths, proves Calcut--McCarthy discreteness on locally path-connected, semilocally simply connected spaces, and instantiates the discrete winding-degree topological-group isomorphism on `Circle` at `(1 : Circle)`:

1. **Quasitopological groups (`\label{def:tfg-qtop}`)**: `PaperLib.AlgebraicTopology.IsQuasitopologicalGroup G` records continuity of inversion together with separate continuity of left and right translations on a topological space `G` with a `Group` structure, implied by `IsTopologicalGroup G` (`PaperLib.AlgebraicTopology.IsQuasitopologicalGroup.of_isTopologicalGroup`) and upgrading to `IsTopologicalGroup G` if and only if multiplication is continuous at `(1, 1)` (`PaperLib.AlgebraicTopology.IsQuasitopologicalGroup.isTopologicalGroup_iff_continuousAt_one`).
2. **Compact-open based loop space (`\label{def:tfg-qtop}`)**: `PaperLib.AlgebraicTopology.BasedLoop x₀` is the subspace `{ γ : C(I, X) // γ 0 = x₀ ∧ γ 1 = x₀ }` of `C(I, X)` with the compact-open topology, homeomorphic to the endpoint fiber `{ γ : BasedPath x₀ // BasedPath.endpoint γ = x₀ }` (`PaperLib.AlgebraicTopology.BasedLoop.equivBasedPathFiber`), with involutive reversal homeomorphism `PaperLib.AlgebraicTopology.BasedLoop.symm`, jointly continuous concatenation `PaperLib.AlgebraicTopology.BasedLoop.trans` (`PaperLib.AlgebraicTopology.BasedLoop.continuous_trans`), covariant functoriality `PaperLib.AlgebraicTopology.BasedLoop.mapOfEq`, and continuous path conjugation `PaperLib.AlgebraicTopology.BasedLoop.conj`.
3. **Quasitopological fundamental group (`\label{def:tfg-qtop}`, `\label{thm:tfg-qtop-quasitopological}`)**: `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup X x₀` wraps `FundamentalGroup X x₀` with the quotient topology coinduced along `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.quotientMap x₀ : BasedLoop x₀ → _`, satisfying the universal quotient property (`isQuotientMap_quotientMap`, `continuous_iff_comp_quotientMap`), carrying an unconditional `IsQuasitopologicalGroup` structure (`instIsQuasitopologicalGroup`, `invHomeomorph`, `mulLeftHomeomorph`, `mulRightHomeomorph`, `isTopologicalGroup_iff_continuousAt_one`), covariant functoriality (`mapOfEq`, `continuous_mapOfEq`, `homeomorphOfHomeomorph`, `continuousMulEquivOfHomeomorph`), and basepoint-change isomorphisms (`basepointChangeMulEquiv`, `basepointChangeHomeomorph`, `basepointChangeContinuousMulEquiv`, `isTopologicalGroup_iff_of_path`, `discreteTopology_iff_of_path`, `indiscrete_iff_of_path`).
4. **Calcut--McCarthy discreteness and circle benchmark (`\label{thm:tfg-qtop-quasitopological}`)**: `LocallyPathConnectedSpace X` and `SemilocallySimplyConnectedSpace X` make `QuasitopologicalFundamentalGroup X x₀` discrete (`discreteTopology_of_semilocallySimplyConnectedSpace`, `instDiscreteTopology`, `instIsTopologicalGroup`), witnessed nontrivially on `Circle` at `(1 : Circle)` with discrete winding-degree isomorphism `circleOneContinuousMulEquivInt`.

**Main definitions**

- `PaperLib.AlgebraicTopology.IsQuasitopologicalGroup`, `PaperLib.AlgebraicTopology.BasedLoop`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.quotientMap`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.mapOfEq`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.basepointChangeContinuousMulEquiv`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.circleOneContinuousMulEquivInt`

**Main results**

- `PaperLib.AlgebraicTopology.IsQuasitopologicalGroup.of_isTopologicalGroup`, `PaperLib.AlgebraicTopology.IsQuasitopologicalGroup.isTopologicalGroup_iff_continuousAt_one`
- `PaperLib.AlgebraicTopology.BasedLoop.continuous_trans`, `PaperLib.AlgebraicTopology.BasedLoop.equivBasedPathFiber`
- `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.isQuotientMap_quotientMap`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.continuous_iff_comp_quotientMap`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.instIsQuasitopologicalGroup`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.isTopologicalGroup_iff_of_path`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.discreteTopology_iff_of_path`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.indiscrete_iff_of_path`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.\ discreteTopology_of_semilocallySimplyConnectedSpace`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.discreteTopology_circle_one`, `PaperLib.AlgebraicTopology.QuasitopologicalFundamentalGroup.isTopologicalGroup_circle_one`

**Literature-linked results**

- *theorem, exact match* — Compact-open based loop space, quasitopological group axioms, and quotient fundamental group pi_1^{qtop}(X, x_0). (5 declarations; Dugundji 1950; Brazas 2011)
- *theorem, exact match* — Unconditional quasitopological group axioms, basepoint-invariance criteria for topological-groupness/discreteness, and discreteness for semilocally simply connected spaces. (6 declarations; Brazas 2011; Calcut & McCarthy 2009)

**Sources**: [Dugundji 1950](https://doi.org/10.1073/pnas.36.2.141), *A Topologized Fundamental Group*; [Brazas 2011](https://doi.org/10.1016/j.topol.2011.01.022), *The topological fundamental group and free topological groups*; [Calcut & McCarthy 2009](https://arxiv.org/abs/0904.4739), *Discreteness and Homogeneity of the Topological Fundamental Group*


### Pointed Homotopies, Retractions, and H-Space Commutativity

`PaperLib.AlgebraicTopology.FundamentalGroup.Retract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/Retract.lean) · 40 public theorems · 5 definitions · 688 lines

This module develops pointed homotopy invariance, retraction splittings and obstructions, strong deformation retraction isomorphisms, and H-space Eckmann--Hilton commutativity on fundamental groups (`FundamentalGroup X x`):

1. **Pointed homotopy invariance (`prop:fg-pointed-homotopy-invariance`)**: continuous maps `f₀` and `f₁` homotopic relative to `{x}` agree at `x` (`ContinuousMap.HomotopicRel.fst_eq_snd` from `Mathlib.Topology.Homotopy.Basic`) and induce identical basepoint-adjusted homomorphisms (`FundamentalGroup.mapOfEq_congr_homotopicRel`, `FundamentalGroup.mapOfEq_eq_map_of_homotopicRel`). Mutual pointed homotopy inverses therefore assemble into an explicit group isomorphism `FundamentalGroup.pointedHomotopyMulEquiv` whose forward and inverse maps are `mapOfEq` without path-trace conjugation.
2. **Retractions, subgroup factorization, and obstructions (`thm:fg-retraction-splitting`)**: for `i : C(A, X)` and `r : C(X, A)` with `r.comp i = ContinuousMap.id A` (building alongside `TauCeti.isIncompressible_of_leftInverse` from `TauCeti.AlgebraicTopology.FundamentalGroup.Incompressible`), `r_* ∘ i_* = id`, `i_*` is injective (`ker = ⊥`), `r_*` is surjective (`range = ⊤`), `ker r_*` and `range i_*` are disjoint and generate `FundamentalGroup X (i a)`, and every element `g : FundamentalGroup X (i a)` factors uniquely as `k * map i a h` with `k ∈ ker r_*` and `h : FundamentalGroup A a`. Consequently, a space with nontrivial `π₁` admits no continuous retraction from a simply connected space (nor a categorical `CategoryTheory.Retract` in `TopCat` from a space with trivial `π₁` everywhere), witnessed negatively by `Circle → Metric.closedBall (0 : ℂ) 1` and positively by `Circle → Circle × ℝ`.
3. **Strong deformation retractions (`thm:fg-strong-deformation-retract`)**: when additionally `(i.comp r).HomotopicRel (.id X) (Set.range i)`, `FundamentalGroup.strongDeformationRetractMulEquiv` identifies `FundamentalGroup A a ≃* FundamentalGroup X (i a)` strictly via `map i a` and `mapOfEq r`, and `FundamentalGroup.map_retraction_bijective_of_strongDeformationRetract` proves that `FundamentalGroup.map r x` is bijective at every `x : X`.
4. **H-space Eckmann--Hilton commutativity (`thm:fg-hspace-abelian`)**: transporting `HSpace.pathHmul` along `HSpace.hmul_e_e` defines `HSpace.fundamentalGroupHmul` on `FundamentalGroup Y (HSpace.e : Y)`, which coincides with loop concatenation and makes `FundamentalGroup Y (HSpace.e : Y)` (and `FundamentalGroup Y y` at every `y` when `Y` is path-connected) abelian. Non-commuting elements in `π₁(X, x)` obstruct any `HSpace X` structure, witnessed positively on `Circle` and negatively on the figure-eight wedge sum `S¹ ∨ S¹`.

**Main declarations**

- `FundamentalGroup.mapOfEq_eq_map_of_homotopicRel`, `FundamentalGroup.mapOfEq_congr_homotopicRel`, `FundamentalGroup.leftInverse_mapOfEq_of_homotopicRel`, `FundamentalGroup.pointedHomotopyMulEquiv`: pointed homotopy invariance and explicit pointed homotopy equivalence isomorphism on `FundamentalGroup`.
- `FundamentalGroup.mapOfEq_comp_map_of_retraction`, `FundamentalGroup.mapOfEq_map_of_retraction`, `FundamentalGroup.leftInverse_mapOfEq_map_of_retraction`, `FundamentalGroup.map_injective_of_retraction`, `FundamentalGroup.ker_map_eq_bot_of_retraction`, `FundamentalGroup.mapOfEq_surjective_of_retraction`, `FundamentalGroup.map_surjective_of_retraction`, `FundamentalGroup.range_mapOfEq_eq_top_of_retraction`, `FundamentalGroup.disjoint_ker_range_of_retraction`, `FundamentalGroup.existsUnique_mul_mem_ker_of_retraction`, `FundamentalGroup.ker_sup_range_of_retraction`: splitting and unique subgroup factorization of `FundamentalGroup X (i a)` induced by a continuous retraction.
- `FundamentalGroup.not_exists_retraction_of_nontrivial_of_subsingleton`, `FundamentalGroup.not_exists_retraction_of_simplyConnectedSpace`, `FundamentalGroup.isEmpty_retract_topCat_of_nontrivial_fundamentalGroup`, `TauCeti.circleToClosedUnitDisk`, `TauCeti.not_exists_retraction_circleToClosedUnitDisk`, `TauCeti.isEmpty_retract_circle_closedUnitDisk`, `TauCeti.exists_retraction_circle_prod_real`: retraction obstructions and `[Nontrivial]` planar and product witnesses.
- `FundamentalGroup.strongDeformationRetractMulEquiv`, `FundamentalGroup.map_retraction_bijective_of_strongDeformationRetract`, `TauCeti.exists_strongDeformationRetract_circle_prod_real`: strict `MulEquiv` at subspace basepoints, global bijectivity of `map r x`, and `[Nontrivial]` witness on `Circle ↪ Circle × ℝ` for strong deformation retractions.
- `HSpace.fundamentalGroupHmul`, `HSpace.fundamentalGroupHmul_eq_mul`, `HSpace.mul_comm_fundamentalGroup_e`, `HSpace.commGroupFundamentalGroup`, `HSpace.mul_comm_fundamentalGroup`, `HSpace.isEmpty_of_not_commute_fundamentalGroup`, `Circle.nonempty_hSpace_and_nontrivial_fundamentalGroup`, `TauCeti.isEmpty_hSpace_wedgeSum_circle_fin_two`: Eckmann--Hilton commutativity and non-abelian obstruction for H-spaces, with positive `Circle` and negative `S¹ ∨ S¹` witnesses.

**Literature-linked results**

- *theorem, exact match* — Injectivity/surjectivity and semidirect kernel-range splitting of `π₁` under retractions, non-retraction obstruction `D² → S¹`, and bijectivity under strong deformation retractions. (34 declarations; Hatcher 2002; Munkres 2000)
- *theorem, exact match* — Eckmann–Hilton coincidence of H-space loop multiplication with path concatenation, commutativity of `π₁(X, e)` for H-spaces, and non-existence of H-space structures on `S¹ ∨ S¹`. (8 declarations; Whitehead 1978; Eckmann & Hilton 1962; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; Munkres 2000, *Topology*; [Eckmann & Hilton 1962](https://doi.org/10.1007/bf01451367), *Group-like structures in general categories I multiplications and comultiplications*


### Uniform Lebesgue Subdivision and Cover Generation of Fundamental Groupoids

`PaperLib.AlgebraicTopology.FundamentalGroup.Subdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/Subdivision.lean) · 19 public theorems · 2 definitions · 480 lines

Flags: 1 formalization caveat

Let `X` be a topological space and `U : ι → Set X` a neighbourhood cover (`∀ x, ∃ i, U i ∈ 𝓝 x`). Building on `TauCeti.Topology.UnitInterval`, `TauCeti.Topology.Homotopy.Path`, `TauCeti.Topology.MetricSpace.Lebesgue`, `TauCeti.AlgebraicTopology.FundamentalGroupoid.Basic`, and `TauCeti.AlgebraicTopology.FundamentalGroupoid.CoverGeneration`, this module exposes the uniform `N`-piece subdivision points of `unitInterval` and proves subpath-composition, uniform Lebesgue subdivision, and finite-chain cover-generation properties for `FundamentalGroupoid X`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Uniform subdivision points (`unitInterval.uniformPartitionPt`, `unitInterval.uniformPartition`)**: for `N, k : ℕ`, `uniformPartitionPt N k` is the `k`-th point of the uniform `N`-step subdivision of `[0, 1]` clipped at `1`, taking value `k / N` for `k ≤ N`, monotone in `k`, and assembling for `N ≠ 0` into `unitInterval.Partition N`.
2. **Subpath composition and uniform `N`-piece concatenation**: consecutive affine subpaths compose in `FundamentalGroupoid X` (and inside `FundamentalGroupoid V` whenever an interval containing `a, b, c` maps into `V`), and for every `N ≥ 1` the `N`-piece uniform concatenation and `Functor.OfSequence.map` composite both reconstruct `⟦γ⟧`.
3. **Uniform Lebesgue subdivision and cover generation**: every path and continuous square into `X` admits a uniform `1 / N` mesh subordinate to any neighbourhood cover `U`, and every morphism in `FundamentalGroupoid X` factors as a finite `N`-piece composite of morphisms lifted along the subspace inclusions `ContinuousMap.subtypeVal (U i)`.

**Main definitions**

- `unitInterval.uniformPartitionPt`: `k`-th point of the uniform `N`-step subdivision of `unitInterval`, clipped at `1` via `Set.Icc.addNSMul`.
- `unitInterval.uniformPartition`: uniform `N`-segment `unitInterval.Partition N` for `N ≠ 0`.

**Main results**

- `unitInterval.uniformPartitionPt_def`, `unitInterval.coe_uniformPartitionPt`, `unitInterval.uniformPartitionPt_zero`, `unitInterval.uniformPartitionPt_self`, `unitInterval.uniformPartitionPt_eq_one`, `unitInterval.monotone_uniformPartitionPt`, `unitInterval.abs_sub_uniformPartitionPt_le`, `unitInterval.uniformPartition_t`: evaluation, monotonicity, and `1 / N` mesh bounds for uniform subdivision points.
- `FundamentalGroupoid.mk_subpath_comp`, `FundamentalGroupoid.mk_subpath_codRestrict_comp`, `FundamentalGroupoid.mk_subpath_codRestrict_comp_of_mem_Icc_inf_sup`, `FundamentalGroupoid.mk_concat_subpath_uniformPartitionPt`, `FundamentalGroupoid.ofSequence_map_mk_subpath_uniformPartitionPt`, `FundamentalGroupoid.ofSequence_map_mk_subpath_uniformPartitionPt_eq_mk`: ambient and subspace subpath composition and `N`-piece uniform concatenation factorization in `FundamentalGroupoid`.
- `Path.exists_uniformPartition_mem_of_nhds`, `ContinuousMap.exists_uniformPartition_square_mem_of_nhds`: uniform Lebesgue subdivision for paths and continuous squares.
- `FundamentalGroupoid.mem_arrows_iSup_im_map_subtypeVal`, `FundamentalGroupoid.exists_uniformPartition_factorization_of_nhds`: subgroupoid cover generation and explicit finite-chain arrow factorization over a neighbourhood cover.
- `FundamentalGroupoid.exists_nontrivial_proper_uniformPartition_subdivision`: nontrivial two-open-set Lebesgue subdivision witness on `ℝ`.

**Literature-linked results**

- *theorem, close match* — Path concatenation identity across uniform subdivisions, Lebesgue-number subdivision of paths and squares `[0, 1]²`, and generation of `FundamentalGroupoid X` by arrows supported in an open cover. (19 declarations; Brown 2006; Hatcher 2002; Munkres 2000)

**Sources**: [Brown 2006](https://zbmath.org/?q=an:1093.55001), *Topology and groupoids*; Hatcher 2002, *Algebraic topology*; Munkres 2000, *Topology*


### Unreduced Suspensions and Fundamental-Group Connectivity

`PaperLib.AlgebraicTopology.FundamentalGroup.Suspension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/Suspension.lean) · 47 public theorems · 15 definitions · 620 lines

This module constructs the unreduced suspension `TauCeti.TopSuspension X` of an arbitrary topological space `X` with unconditional north and south poles, identifies `TopSuspension X` homeomorphically with `TauCeti.MappingCone (ContinuousMap.const X ())`, proves that `TopSuspension X` is path-connected for `[Nonempty X]` and simply connected for `[PathConnectedSpace X]`, and establishes the explicit boundary witness `TauCeti.topSuspensionBoolHomeomorphCircle : TopSuspension Bool ≃ₜ Circle` showing that path-connectedness of `X` cannot be weakened to nonemptiness.

**Main declarations**

- `TauCeti.TopSuspension`, `TauCeti.TopSuspension.north`, `TauCeti.TopSuspension.south`, `TauCeti.TopSuspension.meridian`, `TauCeti.TopSuspension.equator`, `TauCeti.TopSuspension.lift`, `TauCeti.TopSuspension.lift_equator`, `TauCeti.TopSuspension.hom_ext`, `TauCeti.TopSuspension.lift_unique`, `TauCeti.TopSuspension.map`, `TauCeti.TopSuspension.homeomorphMappingConeConst`
- `TauCeti.TopSuspension.instPathConnectedSpace`, `TauCeti.TopSuspension.instSimplyConnectedSpace`, `TauCeti.simplyConnectedSpace_topSuspension_circle`
- `TauCeti.topSuspensionBoolHomeomorphCircle`, `TauCeti.topSuspensionBoolFundamentalGroupMulEquiv`, `TauCeti.not_simplyConnectedSpace_topSuspension_bool`

**Literature-linked results**

- *theorem, exact match* — Universal property of `ΣX`, path-connectedness for nonempty `X`, simple connectedness of `ΣX` for path-connected `X`, and `π₁(Σ(Bool)) ≃* ℤ`. (52 declarations; Hatcher 2002; Whitehead 1978; Davis & Kirk 2001)

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*


### Fundamental Group of Two-Cell Attachments and Cyclic Two-Cell Complexes

`PaperLib.AlgebraicTopology.FundamentalGroup.TwoCellAttachment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/TwoCellAttachment.lean) · 35 public theorems · 22 definitions · 917 lines

Let `γ : ι → Path x x` be an indexed family of loops based at `x` in a topological space `X`. Attaching a `2`-cell along each loop `γ i` produces the quotient space `TauCeti.TwoCellAttachment γ` with canonical closed inclusion `TauCeti.TwoCellAttachment.incl γ : C(X, TwoCellAttachment γ)`. This module establishes compactness for finite `2`-cell attachments to compact spaces, the universal descent property and quotient presentation of `π₁(TwoCellAttachment γ, incl γ x)` when `X` is path-connected, the resulting simple-connectedness criterion, and the uniform topological and fundamental-group properties of the cyclic `2`-cell spaces `M_n = S¹ ∪_{ω_n} e²` for every `n : ℕ`.

**Main declarations**

- `TauCeti.TwoCellAttachment.instCompactSpace`: compactness of `TwoCellAttachment γ` for compact `X` and finite `ι`.
- `TauCeti.TwoCellAttachment.relations`, `TauCeti.TwoCellAttachment.relations_le_ker_iff`, `TauCeti.TwoCellAttachment.relations_le_ker_map_incl`: normal closure in `π₁(X, x)` of the attaching loop classes and its universal kernel characterization.
- `TauCeti.TwoCellAttachment.descFundamentalGroup`, `TauCeti.TwoCellAttachment.ker_map_incl`, `TauCeti.TwoCellAttachment.fundamentalGroupQuotientEquiv`: universal descent of homomorphisms killing every attaching loop, identification `ker (map (incl γ) x) = relations γ`, and the isomorphism `π₁(X, x) ⧸ relations γ ≃* π₁(TwoCellAttachment γ, incl γ x)`.
- `TauCeti.TwoCellAttachment.subsingleton_fundamentalGroup_iff`, `TauCeti.TwoCellAttachment.simplyConnectedSpace_iff`, `TauCeti.TwoCellAttachment.simplyConnectedSpace_of_simplyConnectedSpace`: simple-connectedness criteria in terms of `relations γ = ⊤` and preservation under `2`-cell attachments.
- `Circle.npowLoop`, `TauCeti.CyclicTwoCellSpace`, `TauCeti.CyclicTwoCellSpace.instCompactSpace`, `TauCeti.CyclicTwoCellSpace.circleToZModHom`, `TauCeti.CyclicTwoCellSpace.fundamentalGroupMulEquiv`, `TauCeti.CyclicTwoCellSpace.instFiniteFundamentalGroup`, `TauCeti.CyclicTwoCellSpace.finite_fundamentalGroup`, `TauCeti.CyclicTwoCellSpace.card_fundamentalGroup`, `TauCeti.CyclicTwoCellSpace.simplyConnectedSpace_iff`: the degree-`n` loop on `Circle`, the compact Hausdorff path-connected cyclic `2`-cell complex `S¹ ∪_{ω_n} e²`, the uniform isomorphism `π₁(CyclicTwoCellSpace n, basepoint n) ≃* Multiplicative (ZMod n)` for all `n : ℕ`, finiteness and exact order `n` for `n ≠ 0`, and simple-connectedness `n = 1` with `[Nontrivial]` witnesses `instNontrivialFundamentalGroupZero` and `instNontrivialFundamentalGroupTwo`.

**Literature-linked results**

- *theorem, exact match* — Seifert–van Kampen presentation of `π₁` after attaching a family of 2-cells and identification `π₁(CyclicTwoCellSpace n) ≃* Multiplicative (ZMod n)`. (43 declarations; Hatcher 2002; Whitehead 1978)

**Sources**: Hatcher 2002, *Algebraic topology*; [Massey 1991](https://doi.org/10.1007/978-1-4939-9063-4), *A Basic Course in Algebraic Topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*


### Spanier's Whisker Topology and the Whisker Fundamental Group

`PaperLib.AlgebraicTopology.FundamentalGroup.Whisker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/FundamentalGroup/Whisker.lean) · 114 public theorems · 24 definitions · 1,478 lines

This module constructs Spanier's whisker topology on the universal path space and on the fundamental group of a pointed topological space `(X, x₀)`, establishes the coset neighborhood basis of the whisker fundamental group, proves the Brodskiy--Dydak--Labuz--Mitra inversion criterion and the small-loop-transfer-loop characterization for when the whisker fundamental group is a topological group, proves discreteness at semilocally simply connected basepoints, and instantiates a nontrivial discrete witness on `Circle` at `(1 : Circle)`:

1. **Whisker universal path space (`\label{def:tfg-whisker}`)**: `PaperLib.AlgebraicTopology.WhiskerUniversalCover x₀` wraps `TauCeti.UniversalCover x₀` and carries the topology generated by Spanier's whisker basic sets `WhiskerUniversalCover.whiskerBasic U e`, which form a topological basis (`WhiskerUniversalCover.isTopologicalBasis_whiskerBasic`) making `WhiskerUniversalCover x₀` path-connected (`WhiskerUniversalCover.instPathConnectedSpace`) and the endpoint projection `WhiskerUniversalCover.proj` continuous and, on path-connected spaces, surjective.
2. **Whisker fiber and whisker fundamental group (`\label{def:tfg-whisker}`)**: `PaperLib.AlgebraicTopology.WhiskerCoverFiber x₀` is the subspace fiber over `x₀`, and `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup X x₀` wraps `FundamentalGroup X x₀` with the topology induced along the canonical fiber equivalence `WhiskerCoverFiber.fiberEquiv` (upgrading to both the multiplicative equivalence `WhiskerCoverFiber.fiberMulEquiv` and the homeomorphism `WhiskerCoverFiber.fiberHomeomorph`), with open neighborhood basis at `a` given by the right cosets `WhiskerFundamentalGroup.whiskerCoset U hx₀ a` and clopen subgroup neighborhoods at `1` (`WhiskerFundamentalGroup.isClopen_whiskerSubgroup`).
3. **Inversion criterion, loop transfer, and discreteness (`\label{thm:tfg-whisker-inversion}`)**: right translations `WhiskerFundamentalGroup.mulRightHomeomorph c` are unconditionally homeomorphisms; `WhiskerFundamentalGroup X x₀` (equivalently `WhiskerCoverFiber x₀`) is a topological group if and only if inversion is continuous (`WhiskerFundamentalGroup.isTopologicalGroup_iff_continuous_inv`), equivalently if and only if every left translation is continuous (`WhiskerFundamentalGroup.isTopologicalGroup_iff_forall_continuous_mulLeft`), equivalently if and only if every loop at `x₀` transfers small loops (`WhiskerFundamentalGroup.continuous_inv_whiskerFundamentalGroup_iff`); and `SemilocallySimplyConnectedAt x₀` implies `DiscreteTopology (WhiskerFundamentalGroup X x₀)`, witnessed nontrivially on `Circle` at `(1 : Circle)`.

**Main definitions**

- `PaperLib.AlgebraicTopology.WhiskerUniversalCover`, `PaperLib.AlgebraicTopology.WhiskerUniversalCover.proj`, `PaperLib.AlgebraicTopology.WhiskerUniversalCover.whiskerBasic`, `PaperLib.AlgebraicTopology.WhiskerUniversalCover.whiskerBasis`
- `PaperLib.AlgebraicTopology.WhiskerCoverFiber`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.whiskerSubgroup`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.whiskerCoset`, `PaperLib.AlgebraicTopology.WhiskerCoverFiber.fiberHomeomorph`

**Main results**

- `PaperLib.AlgebraicTopology.WhiskerUniversalCover.isTopologicalBasis_whiskerBasic`, `PaperLib.AlgebraicTopology.WhiskerUniversalCover.continuous_proj`, `PaperLib.AlgebraicTopology.WhiskerUniversalCover.instPathConnectedSpace`, `PaperLib.AlgebraicTopology.WhiskerUniversalCover.surjective_proj`
- `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.isOpen_whiskerCoset`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.isClopen_whiskerSubgroup`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.mem_nhds_whiskerFundamentalGroup_iff`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.mulRightHomeomorph`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.isTopologicalGroup_iff_continuous_inv`, `PaperLib.AlgebraicTopology.WhiskerCoverFiber.isTopologicalGroup_iff_continuous_inv`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.\ isTopologicalGroup_iff_forall_continuous_mulLeft`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.continuous_inv_whiskerFundamentalGroup_iff`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.isTopologicalGroup_iff_sltl`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.\ discreteTopology_of_semilocallySimplyConnectedAt`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.discreteTopology_circle_one`, `PaperLib.AlgebraicTopology.WhiskerFundamentalGroup.isTopologicalGroup_circle_one`

**Literature-linked results**

- *theorem, exact match* — Spanier's whisker topology on the universal path space and fundamental group via open-neighborhood subgroups pi_1(U, x_0). (5 declarations; Spanier 1981; Brodskiy, Dydak, Labuz & Mitra 2012)
- *theorem, exact match* — Basis properties of whisker neighborhoods and the Brodskiy-Dydak-Labuz-Mitra characterization via semilocally tail-loop (SLTL) neighborhoods. (6 declarations; Spanier 1981; Brodskiy, Dydak, Labuz & Mitra 2012)

**Sources**: [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Brodskiy, Dydak, Labuz & Mitra 2012](https://arxiv.org/abs/1206.0071), *Topological and uniform structures on universal covering spaces*


