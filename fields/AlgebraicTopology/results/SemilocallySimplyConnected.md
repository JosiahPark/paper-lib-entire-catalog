# Semilocally Simply Connected

Area `PaperLib.AlgebraicTopology.SemilocallySimplyConnected` of DeepMind's PaperLib: 7 modules, 315 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CWComplex` | 42 | Semilocal Simple Connectivity and Point Cofibrations for Arbitrary CW Complexes |
| `CellAttachment` | 18 | Semilocal Simple Connectivity of Cell Attachments and Finite-Dimensional CW Complexes |
| `CountableFundamentalGroup` | 40 | Countability of Fundamental Groups, Metrizability of Universal Covers, and van Kampen Vanishing |
| `HawaiianEarring` | 60 | The Hawaiian Earring: Point-Set Geometry, Pinch Retractions, and Local Connectivity |
| `HawaiianWinding` | 43 | Infinite-Product Winding, Uncountability of $\pi_1(\mathbb{H}, 0)$, and Universal-Cover Failure |
| `LocallySimplyConnected` | 72 | Locally Simply Connected Spaces and the Local Connectivity Hierarchy |
| `Permanence` | 40 | Subspace, Categorical, and Infinite-Product Permanence of Semilocal Simple Connectivity |

### Semilocal Simple Connectivity and Point Cofibrations for Arbitrary CW Complexes

`PaperLib.AlgebraicTopology.SemilocallySimplyConnected.CWComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SemilocallySimplyConnected/CWComplex.lean) · 42 public theorems · 11 definitions · 1,205 lines

This module removes the finite-dimensionality restriction from the algebraic-topological bridge between classical CW complexes and covering-space theory:

1. **Collar-tower neighborhoods and unconditional semilocal simple connectivity**: For an arbitrary Hausdorff relative CW complex $(C, D)$ and any open cell $e^{k_0}_{j_0}$, an inductive open collar tower `Topology.CWComplex.collarTower` starts at $e^{k_0}_{j_0}$ and thickens stage $d$ at stage $d + 1$ inside `TauCeti.skeletonOpenCollar` by preimage under the radial push endpoint `TauCeti.skeletonNeighborhoodEndpoint`. Its union `Topology.CWComplex.collarUnion` is an open neighborhood of $e^{k_0}_{j_0}$ in $C$ (`Topology.CWComplex.isOpen_preimage_val_collarUnion`) disjoint from all skeleta of dimension strictly below $n \le k_0$ (`Topology.CWComplex.disjoint_collarUnion_skeletonLT`). Every compact loop inside `Topology.CWComplex.collarUnion` lands in some finite stage and is retracted step by step via `TauCeti.skeletonNeighborhoodHomotopy` into the contractible open cell $e^{k_0}_{j_0}$ (`Topology.CWComplex.semilocallySimplyConnectedAt_of_mem_openCell`). Consequently every Hausdorff CW complex of arbitrary dimension is semilocally simply connected (`Topology.CWComplex.SemilocallySimplyConnectedSpace.of_cwComplex`, with priority-`50` instances `Topology.CWComplex.instSemilocallySimplyConnectedSpaceCWComplexAnyDim` and `Topology.CWComplex.instSemilocallySimplyConnectedSpaceOfCWComplexUnivAnyDim`), as is every space of CW type (`Topology.CWComplex.SemilocallySimplyConnectedSpace.of_cwType`). Every path-connected Hausdorff CW complex therefore admits its universal cover as a quotient covering map for $\pi_1$, carrying a lifted CW structure (`Topology.CWComplex.isQuotientCoveringMap_universalCover_of_cwComplex`, `Topology.CWComplex.cwComplexPreimageUniversalCover`).
2. **Universal point homotopy extension property**: In any real normed vector space $E$ and for any interior point $y_0 \in B(0, 1)$, the pair $(\overline{B}(0, 1), \{y_0\} \cup \partial B(0, 1))$ admits explicit NDR data (`Topology.CWComplex.NDRPair.singletonUnionSphereClosedBall`). Extending across a single open cell and then upward across skeleta shows that every point outside the base of a Hausdorff relative CW complex—and hence every point of any Hausdorff CW complex—has the homotopy extension property (`Topology.CWComplex.hasHomotopyExtensionProperty_singleton_cwComplex`, `Topology.CWComplex.nonempty_ndrPair_singleton_cwComplex`).
3. **Infinite-dimensional CW and non-CW benchmark witnesses**: The countable disjoint union of spheres `Topology.CWComplex.infSphereUnion` and the path-connected infinite wedge of spheres `Topology.CWComplex.infSphereWedge` provide genuine infinite-dimensional CW complexes satisfying semilocal simple connectivity, universal-cover quotient covering, and universal point HEP, while `TauCeti.HawaiianEarring` provides a compact metrizable locally path-connected non-CW contrast failing semilocal simple connectivity, singleton HEP at $0$, and CW type (`Topology.CWComplex.HawaiianEarring.non_cw_contrast`).

**Main declarations**

- `Topology.CWComplex.radialPush_one_of_le_norm`, `Topology.CWComplex.lt_norm_radialPush`, `Topology.CWComplex.half_lt_norm_radialPush`: radial push estimates on outer shells of closed balls.
- `Topology.CWComplex.collarTower`, `Topology.CWComplex.isOpen_collarTower`, `Topology.CWComplex.collarUnion`, `Topology.CWComplex.isOpen_preimage_val_collarUnion`, `Topology.CWComplex.disjoint_collarUnion_skeletonLT`, `Topology.CWComplex.semilocallySimplyConnectedAt_of_mem_openCell`: inductive open collar neighborhoods around open cells.
- `Topology.CWComplex.SemilocallySimplyConnectedSpace.of_cwComplex`, `Topology.CWComplex.instSemilocallySimplyConnectedSpaceCWComplexAnyDim`, `Topology.CWComplex.instSemilocallySimplyConnectedSpaceOfCWComplexUnivAnyDim`, `Topology.CWComplex.SemilocallySimplyConnectedSpace.of_cwType`, `Topology.CWComplex.isQuotientCoveringMap_universalCover_of_cwComplex`, `Topology.CWComplex.cwComplexPreimageUniversalCover`: unconditional semilocal simple connectivity and universal-cover bridge for arbitrary CW complexes.
- `Topology.CWComplex.NDRPair.singletonUnionSphereClosedBall`, `Topology.CWComplex.hasHomotopyExtensionProperty_singleton_union_sphere_closedBall`, `Topology.CWComplex.hasHomotopyExtensionProperty_singleton_of_mem_openCell`, `Topology.CWComplex.hasHomotopyExtensionProperty_singleton_cwComplex`, `Topology.CWComplex.hasHomotopyExtensionProperty_singleton_of_cwComplex_univ`, `Topology.CWComplex.nonempty_ndrPair_singleton_cwComplex`: universal point homotopy extension property.
- `Topology.CWComplex.infSphereUnion`, `Topology.CWComplex.infSphereUnion_witness`, `Topology.CWComplex.infSphereWedge`, `Topology.CWComplex.infSphereWedge_witness`, `Topology.CWComplex.HawaiianEarring.not_hasHomotopyExtensionProperty_singleton_zero`, `Topology.CWComplex.HawaiianEarring.not_cwType`, `Topology.CWComplex.HawaiianEarring.non_cw_contrast`: positive infinite-dimensional CW witnesses and negative Hawaiian earring non-CW contrast.

**Literature-linked results**

- *theorem, close match* — Unconditional semilocal simple connectivity and point-cofibration HEP for arbitrary CW complexes, contrasted with Hawaiian earring. (5 declarations; Hatcher 2002; Milnor 1959)

**Sources**: Hatcher 2002, *Algebraic topology*; [Milnor 1959](https://doi.org/10.2307/1993204), *On Spaces Having the Homotopy Type of a CW-Complex*; [Fischer, Repovs, Virk & Zastrow 2010](https://doi.org/10.1016/j.topol.2010.11.017), *On semilocally simply connected spaces*


### Semilocal Simple Connectivity of Cell Attachments and Finite-Dimensional CW Complexes

`PaperLib.AlgebraicTopology.SemilocallySimplyConnected.CellAttachment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SemilocallySimplyConnected/CellAttachment.lean) · 18 public theorems · 3 definitions · 572 lines

This module proves that attaching a family of `n`-cells preserves semilocal simple connectivity and derives semilocal simple connectivity, local path-connectedness, and universal-cover quotient covering maps for finite-dimensional CW complexes, spaces of finite CW type, two-cell attachments, and presentation complexes of group presentations:

1. **Skeletal step & finite-dimensional CW complexes**:
- In any Hausdorff relative CW complex `(C, D)`, the open collar `skeletonOpenCollar C n := skeletonLT C (n + 1) \ ⋃ j, map n j '' closedBall 0 2⁻¹` is an open subset of `skeletonLT C (n + 1)` which strongly deformation retracts onto `skeletonLT C n` via `TauCeti.skeletonNeighborhoodHomotopy` (`TauCeti.skeletonOpenCollarHomotopyEquiv`).
- Together with the open `n`-cells `openCell n j ≃ₜ ball (0 : Fin n → ℝ) 1` (each contractible, hence semilocally simply connected), this yields an open cover of `skeletonLT C (n + 1)` by semilocally simply connected subspaces whenever `skeletonLT C n` is semilocally simply connected (`TauCeti.SemilocallySimplyConnectedSpace.skeletonLT_succ`).
- By induction on `n`, every finite skeleton `skeletonLT C n` of a relative CW complex over a semilocally simply connected base `D` is semilocally simply connected (`TauCeti.SemilocallySimplyConnectedSpace.skeletonLT_of_base`), and therefore every finite-dimensional relative CW complex over a semilocally simply connected base (`TauCeti.SemilocallySimplyConnectedSpace.of_relCWComplex_finiteDimensional`), every finite-dimensional classical CW complex (`TauCeti.instSemilocallySimplyConnectedSpaceCWComplex`, `TauCeti.instSemilocallySimplyConnectedSpaceOfCWComplexUniv`), and every space of finite CW type (`TauCeti.instSemilocallySimplyConnectedSpaceFiniteCWType`) is semilocally simply connected.
2. **Cell attachments & presentation complexes**:
- Applying the skeletal step to `(cellAttachmentAttachCells φ).toRelativeCWComplex.toRelCWComplex` shows that attaching any family of `n`-cells along `φ : ι → (TopCat.diskBoundary n ⟶ X)` to a Hausdorff semilocally simply connected space `X` yields a semilocally simply connected space (`TauCeti.instSemilocallySimplyConnectedSpaceCellAttachment`), and similarly preserves `LocallyPathConnectedSpace` (`TauCeti.instLocallyPathConnectedSpaceCellAttachment`).
- Transporting across `TauCeti.TwoCellAttachment.isoCellAttachment` gives `TauCeti.TwoCellAttachment.instSemilocallySimplyConnectedSpace` (and `TauCeti.TwoCellAttachment.instLocallyPathConnectedSpace`), and specializing to `PresentationComplex R` gives `TauCeti.PresentationComplex.instFiniteDimensional`, `TauCeti.PresentationComplex.instSemilocallySimplyConnectedSpace`, and `TauCeti.PresentationComplex.instLocallyPathConnectedSpace`.
3. **Universal cover and lifted CW structure bridge**:
- Every path-connected finite-dimensional Hausdorff CW complex has a universal cover whose endpoint projection is a `IsQuotientCoveringMap` for `FundamentalGroup` (`TauCeti.isQuotientCoveringMap_universalCover_of_cwComplex_finiteDimensional`) and carries a lifted finite-dimensional CW structure (`TauCeti.cwComplexPreimage_universalCover_finiteDimensional`).
- Every `PresentationComplex R` is path-connected, locally path-connected, and semilocally simply connected, so `PresentedGroup R` acts on `UniversalCover (PresentationComplex.basepoint R)` with `IsQuotientCoveringMap` endpoint projection (`TauCeti.PresentationComplex.isQuotientCoveringMap_universalCover`) and lifted 2-dimensional CW structure (`TauCeti.PresentationComplex.cwComplexUniversalCover`).
4. **Concrete `[Nontrivial]` witnesses**:
- The presentation complex `PresentationComplex ({FreeGroup.of () ^ 2} : Set (FreeGroup Unit))` of `ℤ / 2ℤ` is nontrivial, path-connected, locally path-connected, semilocally simply connected, and admits a nontrivial `PresentedGroup`-quotient universal covering map (`TauCeti.PresentationComplex.nontrivial_zmod2_witness`).

**Main declarations**

- `TauCeti.skeletonOpenCollar`, `TauCeti.skeletonOpenCollar_def`, `TauCeti.mem_skeletonOpenCollar_iff`, `TauCeti.isOpen_skeletonOpenCollar`, `TauCeti.skeletonOpenCollarHomotopyEquiv`, `TauCeti.coe_skeletonOpenCollarHomotopyEquiv_apply`, `TauCeti.coe_skeletonOpenCollarHomotopyEquiv_symm_apply`: the open collar of `skeletonLT C n` inside `skeletonLT C (n + 1)` and its deformation retraction onto `skeletonLT C n`.
- `TauCeti.SemilocallySimplyConnectedSpace.skeletonLT_succ`: skeletal induction step for semilocal simple connectivity.
- `TauCeti.SemilocallySimplyConnectedSpace.skeletonLT_of_base`: every finite skeleton of a relative CW complex over a semilocally simply connected base is semilocally simply connected.
- `TauCeti.SemilocallySimplyConnectedSpace.of_relCWComplex_finiteDimensional`: finite-dimensional relative CW complexes over a semilocally simply connected base are semilocally simply connected.
- `TauCeti.instSemilocallySimplyConnectedSpaceCWComplex`, `TauCeti.instSemilocallySimplyConnectedSpaceOfCWComplexUniv`, `TauCeti.instSemilocallySimplyConnectedSpaceFiniteCWType`: typeclass instances for finite-dimensional CW complexes and spaces of finite CW type.
- `TauCeti.instSemilocallySimplyConnectedSpaceCellAttachment`, `TauCeti.instLocallyPathConnectedSpaceCellAttachment`: permanence of semilocal simple connectivity and local path-connectedness under `TauCeti.cellAttachment`.
- `TauCeti.TwoCellAttachment.instSemilocallySimplyConnectedSpace`, `TauCeti.TwoCellAttachment.instLocallyPathConnectedSpace`: permanence under `TauCeti.TwoCellAttachment`.
- `TauCeti.PresentationComplex.instFiniteDimensional`, `TauCeti.PresentationComplex.instSemilocallySimplyConnectedSpace`, `TauCeti.PresentationComplex.instLocallyPathConnectedSpace`, `TauCeti.PresentationComplex.instMulActionPresentedGroupUniversalCover`, `TauCeti.PresentationComplex.isQuotientCoveringMap_universalCover`, `TauCeti.PresentationComplex.cwComplexUniversalCover`: presentation-complex instances and universal-cover bridge.
- `TauCeti.isQuotientCoveringMap_universalCover_of_cwComplex_finiteDimensional`, `TauCeti.cwComplexPreimage_universalCover_finiteDimensional`: universal-cover bridge for path-connected finite-dimensional CW complexes.
- `TauCeti.PresentationComplex.nontrivial_zmod2_witness`: concrete `[Nontrivial]` witness.

**Literature-linked results**

- *theorem, close match* — Preservation of semilocal simple connectivity under cell attachments and existence of universal covering maps on finite-dimensional CW and presentation complexes. (4 declarations; Hatcher 2002; Munkres 2000)

**Sources**: Hatcher 2002, *Algebraic topology*; Munkres 2000, *Topology*; [Fischer, Repovs, Virk & Zastrow 2010](https://doi.org/10.1016/j.topol.2010.11.017), *On semilocally simply connected spaces*


### Countability of Fundamental Groups, Metrizability of Universal Covers, and van Kampen Vanishing

`PaperLib.AlgebraicTopology.SemilocallySimplyConnected.CountableFundamentalGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SemilocallySimplyConnected/CountableFundamentalGroup.lean) · 40 public theorems · 5 definitions · 934 lines

Point-set countability, Urysohn metrizability, finite-index subgroup counting, and Seifert--van Kampen vanishing on locally path-connected, semilocally simply connected spaces:

1. **Path-homotopy and fundamental-group countability**: second-countability of `Path x y` and countability of `Path.Homotopic.Quotient x y`, `FundamentalGroup X x`, and its abelianization over second-countable and separable metrizable spaces.
2. **Universal and subgroup covers**: fibre countability, two-way second-countability, and Urysohn separability/metrizability of `TauCeti.UniversalCover x₀` and `TauCeti.UniversalCover.SubgroupQuotient x₀ H` (including the finite-index converse).
3. **Finite-index subgroups and degree-`n` coverings**: Marshall Hall finiteness of index-`n` subgroups (`n ≠ 0`), countability of finite-index subgroups, `[Nontrivial]` and `n ≠ 0` witnesses, `TauCeti.ConnectedPointedCoverClass.recoveredSubgroupEquiv`, and finiteness of `TauCeti.ConnectedPointedCoverClass` and `TauCeti.ConnectedCoverClass`.
4. **Seifert--van Kampen vanishing**: triviality of `FundamentalGroup X x`, `PathConnectedSpace X`, and `SimplyConnectedSpace X` from ambient-null-homotopic covers with path-connected pairwise intersections, plus `[Nontrivial]` witnesses on `Set.Icc (0 : ℝ) 1` and `Circle`.

**Main declarations**

- Path-homotopy and `π₁` countability: `Path.instSecondCountableTopology`, `Path.Homotopic.Quotient.countable_of_semilocallySimplyConnectedOn`, `Path.Homotopic.Quotient.instCountable`, `FundamentalGroup.instCountable`, `FundamentalGroup.instCountableAbelianization`, `Path.Homotopic.Quotient.countable_of_separableSpace_of_semilocallySimplyConnectedOn`, `Path.Homotopic.Quotient.countable_of_separableSpace`, `FundamentalGroup.countable_of_separableSpace`, `FundamentalGroup.countable_abelianization_of_separableSpace`.
- Universal and subgroup covers: `TauCeti.UniversalCover.countable_fiber_proj`, `TauCeti.UniversalCover.countable_fiber_subgroupQuotientProj`, `TauCeti.UniversalCover.instSecondCountableTopology`, `TauCeti.UniversalCover.instSecondCountableTopologySubgroupQuotient`, `TauCeti.UniversalCover.secondCountableTopology_iff`, `TauCeti.UniversalCover.secondCountableTopology_subgroupQuotient_iff`, `TauCeti.UniversalCover.separableSpace_and_metrizableSpace_of_t3Space`, `TauCeti.UniversalCover.separableSpace_and_metrizableSpace_subgroupQuotient_of_t3Space`, `TauCeti.UniversalCover.separableSpace_and_metrizableSpace_of_separableSpace`, `TauCeti.UniversalCover.separableSpace_and_metrizableSpace_subgroupQuotient_of_separableSpace`, `TauCeti.UniversalCover.finite_fiber_subgroupQuotientProj_of_finiteIndex`, `TauCeti.UniversalCover.separableSpace_and_metrizableSpace_subgroupQuotient_iff`.
- Finite-index subgroups and covers: `Subgroup.finite_setOf_index_eq`, `Subgroup.finite_subtype_index_eq`, `Subgroup.countable_setOf_index_ne_zero`, `Subgroup.instCountableSubtypeFiniteIndex`, `Subgroup.nonempty_and_finite_setOf_index_eq_two_multiplicative_int`, `Subgroup.fg_and_infinite_setOf_index_eq_zero_multiplicative_int_prod`, `TauCeti.ConnectedPointedCover.recoveredSubgroup`, `TauCeti.ConnectedPointedCoverClass.recoveredSubgroup`, `TauCeti.ConnectedPointedCoverClass.recoveredSubgroup_injective`, `TauCeti.ConnectedPointedCoverClass.recoveredSubgroup_bijective`, `TauCeti.ConnectedPointedCoverClass.recoveredSubgroupEquiv`, `TauCeti.ConnectedPointedCoverClass.finite`, `TauCeti.ConnectedCoverClass.finite`.
- Van Kampen vanishing: `TauCeti.FundamentalGroup.subsingleton_and_homotopic_refl_of_cover`, `TauCeti.FundamentalGroup.subsingleton_and_homotopic_refl_of_cover_range_eq_bot`, `TauCeti.FundamentalGroup.subsingleton_and_homotopic_refl_of_cover_isPathHomotopyTrivial`, `TauCeti.pathConnectedSpace_and_simplyConnectedSpace_of_cover`, `TauCeti.simplyConnectedSpace_of_cover_range_eq_bot`, `TauCeti.simplyConnectedSpace_of_cover_isPathHomotopyTrivial`, `TauCeti.simplyConnectedSpace_of_binary_cover`, `TauCeti.exists_nontrivial_simplyConnected_binary_cover_icc`, `TauCeti.circle_punctured_arcs_not_simplyConnected`.

**Literature-linked results**

- *theorem, close match* — Countability of pi_1 on separable locally path-connected SLSC spaces, second-countability/metrizability of universal covers, and binary-cover van Kampen vanishing. (4 declarations; Munkres 2000; Sormani & Wei 2001)

**Sources**: Munkres 2000, *Topology*; Hatcher 2002, *Algebraic topology*; [Sormani & Wei 2001](https://doi.org/10.1090/s0002-9947-01-02802-1), *Hausdorff convergence and universal covers*


### The Hawaiian Earring: Point-Set Geometry, Pinch Retractions, and Local Connectivity

`PaperLib.AlgebraicTopology.SemilocallySimplyConnected.HawaiianEarring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SemilocallySimplyConnected/HawaiianEarring.lean) · 60 public theorems · 11 definitions · 660 lines

This module constructs the Hawaiian earring $\mathbb{H} = \bigcup_{n \in \mathbb{N}} C_n \subseteq \mathbb{C}$ formed by circles $C_n$ of center $\frac{1}{n + 1}$ and radius $\frac{1}{n + 1}$ tangent to the imaginary axis at $0 \in \mathbb{C}$, develops its point-set compactness and pairwise-tangency geometry, constructs its petal homeomorphisms, fundamental petal loops, and continuous pinch retractions onto $S^1$, and establishes path-connectedness, local path-connectedness, and local/semilocal simple connectivity on $\mathbb{H} \setminus \{0\}$.

**Main declarations**

- `TauCeti.hawaiianPetalSet`, `TauCeti.hawaiianEarringSet`, `TauCeti.HawaiianEarring`: the $n$-th petal circle $C_n \subseteq \mathbb{C}$, the union $\mathbb{H} = \bigcup_{n \in \mathbb{N}} C_n$, and the subspace type `HawaiianEarring` pointed at `0 : HawaiianEarring`.
- `TauCeti.HawaiianEarring.petalHomeomorph`, `TauCeti.HawaiianEarring.petalIncl`, `TauCeti.HawaiianEarring.petalLoop`, `TauCeti.HawaiianEarring.pinchRetract`, `TauCeti.HawaiianEarring.petalSelfRetract`: petal homeomorphisms $\psi_n \colon S^1 \simeq_{\mathrm{top}} C_n$, inclusions $\iota_n$, fundamental petal loops $\ell_n$, pinch retractions $\rho_n \colon C(\mathbb{H}, S^1)$, and self-retractions $p_n = \iota_n \circ \rho_n$.
- `TauCeti.isClosed_biUnion_hawaiianPetalSet`, `TauCeti.isCompact_hawaiianEarringSet`, `TauCeti.HawaiianEarring.puncturedPetalHomeomorph`, `TauCeti.HawaiianEarring.locallySimplyConnectedOn_compl_zero`, `TauCeti.HawaiianEarring.semilocallySimplyConnectedOn_compl_zero`, `TauCeti.HawaiianEarring.instPathConnectedSpace`, `TauCeti.HawaiianEarring.instLocallyPathConnectedSpace`: compactness, path and local path-connectedness, and local/semilocal simple connectivity away from $0$.

**Literature-linked results**

- *theorem, exact match* — Compactness of the Hawaiian earring, orthogonal petal-pinch retraction laws, and SLSC away from 0. (4 declarations; Cannon & Conner 2000; DE SMIT 1992)

**Sources**: [Cannon & Conner 2000](https://doi.org/10.1016/s0166-8641(99)00103-0), *The combinatorial structure of the Hawaiian earring group*; [Eda & Kawamura 2000](https://doi.org/10.1112/s0024610700001071), *The Singular Homology of the Hawaiian Earring*; [DE SMIT 1992](https://doi.org/10.1142/s0218196792000049), *THE FUNDAMENTAL GROUP OF THE HAWAIIAN EARRING IS NOT FREE*


### Infinite-Product Winding, Uncountability of $\pi_1(\mathbb{H}, 0)$, and Universal-Cover Failure

`PaperLib.AlgebraicTopology.SemilocallySimplyConnected.HawaiianWinding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SemilocallySimplyConnected/HawaiianWinding.lean) · 43 public theorems · 10 definitions · 635 lines

This module establishes the algebraic-topological invariants and universal-cover obstructions of the Hawaiian earring `TauCeti.HawaiianEarring` ($\mathbb{H} \subseteq \mathbb{C}$): surjective petal winding homomorphisms $w_n \colon \pi_1(\mathbb{H}, 0) \to \mathbb{Z}$, failure of semilocal simple connectivity at $0 \in \mathbb{H}$ and non-existence of any simply connected covering space, the infinite-product winding homomorphism $\Phi \colon \pi_1(\mathbb{H}, 0) \to \prod_{n \in \mathbb{N}} \mathbb{Z}$ and its abelianization factorization, infinite-concatenation dyadic subset loops $\ell_S$ ($S \subseteq \mathbb{N}$), uncountability of $\pi_1(\mathbb{H}, 0)$ and $\pi_1(\mathbb{H}, 0)^{\mathrm{ab}}$, and the closed topological embedding of $\mathbb{H}$ into its contractible semilocally simply connected cone $C\mathbb{H}$.

**Main declarations**

- `TauCeti.HawaiianEarring.petalWindingHom`, `TauCeti.HawaiianEarring.petalWinding`, `TauCeti.HawaiianEarring.productWindingHom`, `TauCeti.HawaiianEarring.abelianizationWindingHom`, `TauCeti.HawaiianEarring.subsetLoop`: petal and infinite-product winding homomorphisms and infinite-concatenation subset loops $\ell_S$ ($S \subseteq \mathbb{N}$).
- `TauCeti.HawaiianEarring.not_semilocallySimplyConnectedAt_zero`, `TauCeti.HawaiianEarring.not_semilocallySimplyConnectedSpace`, `TauCeti.HawaiianEarring.not_exists_isCoveringMap_and_simplyConnectedSpace`, `TauCeti.HawaiianEarring.not_countable_fundamentalGroup`, `TauCeti.HawaiianEarring.not_countable_abelianization_fundamentalGroup`: failure of semilocal simple connectivity, non-existence of a universal cover, and uncountability of $\pi_1$ and $\pi_1^{\mathrm{ab}}$.
- `TauCeti.TopCone.isClosedEmbedding_incl`, `TauCeti.HawaiianEarring.isClosedEmbedding_topCone_incl`, `TauCeti.HawaiianEarring.topCone_contractible_semilocallySimplyConnected_contrast`: closed base embedding into the contractible semilocally simply connected cone.

**Literature-linked results**

- *theorem, exact match* — Failure of semilocal simple connectivity at 0, non-existence of a simply connected cover, uncountability of pi_1(H), and cone-vs-base SLSC contrast. (5 declarations; Cannon & Conner 2000; DE SMIT 1992)

**Sources**: [Cannon & Conner 2000](https://doi.org/10.1016/s0166-8641(99)00103-0), *The combinatorial structure of the Hawaiian earring group*; [DE SMIT 1992](https://doi.org/10.1142/s0218196792000049), *THE FUNDAMENTAL GROUP OF THE HAWAIIAN EARRING IS NOT FREE*; [Eda & Kawamura 2000](https://doi.org/10.1112/s0024610700001071), *The Singular Homology of the Hawaiian Earring*; Hatcher 2002, *Algebraic topology*


### Locally Simply Connected Spaces and the Local Connectivity Hierarchy

`PaperLib.AlgebraicTopology.SemilocallySimplyConnected.LocallySimplyConnected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SemilocallySimplyConnected/LocallySimplyConnected.lean) · 72 public theorems · 12 definitions · 974 lines

This file develops the theory of locally simply connected topological spaces and their position in the local connectivity hierarchy between strongly locally contractible spaces and semilocally simply connected / locally path-connected spaces.

**Main declarations**

- `LocallySimplyConnectedAt`: pointwise local simple connectivity at $x \in X$, defined as a filter basis of simply connected neighbourhoods of $x$.
- `locallySimplyConnectedAt_def`, `locallySimplyConnectedAt_iff`, `locallySimplyConnectedAt_iff_simplyConnectedSpace`, `LocallySimplyConnectedAt.simplyConnected_subset_basis`: characterizations and restricted basis API for `LocallySimplyConnectedAt`.
- `LocallySimplyConnectedOn`: subset-restricted local simple connectivity on $s \subseteq X$, together with `locallySimplyConnectedOn_def`, `LocallySimplyConnectedOn.at`, `LocallySimplyConnectedOn.mono`, `locallySimplyConnectedOn_iff`, `locallySimplyConnectedOn_empty`, `locallySimplyConnectedOn_singleton`, `locallySimplyConnectedOn_union`, `locallySimplyConnectedOn_iUnion`, `locallySimplyConnectedOn_univ_iff`, and `LocallySimplyConnectedOn.of_locallySimplyConnectedSpace`.
- `TauCeti.LocallySimplyConnectedSpace`: global typeclass for locally simply connected spaces, with `TauCeti.locallySimplyConnectedSpace_iff`.
- `LocallySimplyConnectedAt.of_hasBasis`, `TauCeti.LocallySimplyConnectedSpace.of_bases`, `TopologicalSpace.IsTopologicalBasis.locallySimplyConnectedSpace`: basis criteria for local simple connectivity.
- `StronglyLocallyContractibleSpace.locallySimplyConnectedAt` and the global instance `StronglyLocallyContractibleSpace X → TauCeti.LocallySimplyConnectedSpace X`, plus concrete results for discrete spaces, real topological vector spaces, topological manifolds with boundary or corners modeled on real normed spaces, and `Circle`.
- `LocallySimplyConnectedAt.semilocallySimplyConnectedAt`, `LocallySimplyConnectedOn.semilocallySimplyConnectedOn`, `LocallySimplyConnectedAt.hasBasis_isPathConnected`, and the global hierarchy instances `TauCeti.LocallySimplyConnectedSpace X → LocallyPathConnectedSpace X` and `TauCeti.LocallySimplyConnectedSpace X → TauCeti.SemilocallySimplyConnectedSpace X`.
- `Topology.IsOpenEmbedding.locallySimplyConnectedAt_iff`, `IsOpen.locallySimplyConnectedAt_subtype_iff`, `Topology.IsOpenEmbedding.locallySimplyConnectedSpace`, `IsOpen.locallySimplyConnectedSpace`, `IsOpen.locallySimplyConnectedOn`, and `TauCeti.LocallySimplyConnectedSpace.of_iUnion_isOpen`: permanence under open embeddings, open subsets, and open covers.
- `IsLocalHomeomorph.locallySimplyConnectedAt_iff`, `IsCoveringMap.locallySimplyConnectedAt_iff`, `IsLocalHomeomorph.locallySimplyConnectedSpace`, `IsLocalHomeomorph.locallySimplyConnectedSpace_of_surjective`, `IsLocalHomeomorph.locallySimplyConnectedSpace_iff_of_surjective`, and their `IsCoveringMap` counterparts.
- `LocallySimplyConnectedAt.prod`, `LocallySimplyConnectedAt.pi`, `locallySimplyConnectedAt_inl_iff`, `locallySimplyConnectedAt_inr_iff`, `locallySimplyConnectedAt_sigmaMk_iff`, `TauCeti.locallySimplyConnectedSpace_sum_iff`, `TauCeti.locallySimplyConnectedSpace_sigma_iff`, and product/coproduct instances.
- `TauCeti.semilocallySimplyConnectedSpace_and_not_locallySimplyConnectedSpace`, `TauCeti.planarCombSet`, `TauCeti.PlanarCombSpace`: the planar comb space $\mathcal{C} \subseteq \mathbb{R}^2$ as a compact, nonempty, nontrivial, Hausdorff, contractible (hence simply connected and semilocally simply connected) space that has no path-connected neighbourhood of $(0, 1)$ inside $\{(x, y) \in \mathcal{C} \mid y > 1/2\}$ and is therefore neither locally path-connected nor locally simply connected.

**Literature-linked results**

- *theorem, exact match* — Local connectivity hierarchy (strongly locally contractible => locally simply connected => SLSC) with strict separation via the planar comb space. (4 declarations; Hatcher 2002; Fischer, Repovs, Virk & Zastrow 2010)

**Sources**: Munkres 2000, *Topology*; Hatcher 2002, *Algebraic topology*; [Fischer, Repovs, Virk & Zastrow 2010](https://doi.org/10.1016/j.topol.2010.11.017), *On semilocally simply connected spaces*


### Subspace, Categorical, and Infinite-Product Permanence of Semilocal Simple Connectivity

`PaperLib.AlgebraicTopology.SemilocallySimplyConnected.Permanence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SemilocallySimplyConnected/Permanence.lean) · 40 public theorems · 0 definitions · 752 lines

This module develops subspace, categorical, coproduct, open-cover, and arbitrary Cartesian product permanence theorems for pointwise (`SemilocallySimplyConnectedAt`), set-level (`SemilocallySimplyConnectedOn`), and global (`TauCeti.SemilocallySimplyConnectedSpace`) semilocal simple connectivity:

1. **Retracts, homeomorphisms, clopen embeddings, and disjoint unions**:
- Continuous retractions (`Function.LeftInverse r i`) pull semilocal simple connectivity back at individual points (`SemilocallySimplyConnectedAt.of_leftInverse`), along subsets (`SemilocallySimplyConnectedOn.of_leftInverse`), globally (`TauCeti.SemilocallySimplyConnectedSpace.of_leftInverse`), and across categorical retracts in `TopCat` (`CategoryTheory.Retract.semilocallySimplyConnectedSpace`).
- Homeomorphisms (`X ≃ₜ Y`) preserve semilocal simple connectivity pointwise (`Homeomorph.semilocallySimplyConnectedAt_iff`, `Homeomorph.semilocallySimplyConnectedAt_apply`), on images and preimages (`Homeomorph.semilocallySimplyConnectedOn_image`, `Homeomorph.semilocallySimplyConnectedOn_preimage`), and globally (`Homeomorph.semilocallySimplyConnectedSpace`, `Homeomorph.semilocallySimplyConnectedSpace_iff`).
- Clopen topological embeddings reflect and push forward semilocal simple connectivity pointwise and on subsets (`Topology.IsEmbedding.semilocallySimplyConnectedAt_iff_of_isClopen`, `Topology.IsEmbedding.semilocallySimplyConnectedOn_iff_of_isClopen`, `IsClopen.semilocallySimplyConnectedSpace`), yielding exact pointwise and global characterizations and typeclass instances for binary disjoint unions `X ⊕ Y` (`semilocallySimplyConnectedAt_inl_iff`, `semilocallySimplyConnectedAt_inr_iff`, `TauCeti.semilocallySimplyConnectedSpace_sum_iff`, `TauCeti.instSemilocallySimplyConnectedSpaceSum`) and arbitrary indexed disjoint unions `Σ i, X i` (`semilocallySimplyConnectedAt_sigmaMk_iff`, `TauCeti.semilocallySimplyConnectedSpace_sigma_iff`, `TauCeti.instSemilocallySimplyConnectedSpaceSigma`).
2. **Open embeddings, open covers, and `π₁`-injective open subsets**:
- Open embeddings push semilocal simple connectivity forward unconditionally (`Topology.IsOpenEmbedding.semilocallySimplyConnectedAt`, `Topology.IsOpenEmbedding.semilocallySimplyConnectedOn_image`), so open covers by semilocally simply connected subspaces glue to a semilocally simply connected ambient space (`TauCeti.SemilocallySimplyConnectedSpace.of_isOpen_cover`, `TauCeti.SemilocallySimplyConnectedSpace.of_iUnion_eq_univ`).
- Pullback along an open embedding is characterized exactly by ambient semilocal simple connectivity at the image together with local reflection of ambiently null-homotopic loops (`Topology.IsOpenEmbedding.semilocallySimplyConnectedAt_iff`), specializing to an unconditional equivalence at basepoints of `π₁`-injective open subsets (`IsOpen.semilocallySimplyConnectedAt_subtype_iff`).
3. **Arbitrary indexed Cartesian products and infinite tori**:
- On `∀ i : ι, X i`, `SemilocallySimplyConnectedAt x` holds if and only if every coordinate `X i` is semilocally simply connected at `x i` and all loops at `x i` are null-homotopic (equivalently, `FundamentalGroup (X i) (x i)` is trivial) for cofinitely many indices `i : ι` (`semilocallySimplyConnectedAt_pi_iff_loops`, `semilocallySimplyConnectedAt_pi_iff`), with pointwise and global specializations to binary and finite products (`semilocallySimplyConnectedAt_prod_iff`, `TauCeti.semilocallySimplyConnectedSpace_prod_iff`, `semilocallySimplyConnectedAt_pi_iff_of_finite`, `TauCeti.instSemilocallySimplyConnectedSpacePi`) and global cofinite criteria and converses (`TauCeti.SemilocallySimplyConnectedSpace.of_finite_nontrivial_fundamentalGroup`, `TauCeti.SemilocallySimplyConnectedSpace.of_finite_not_simplyConnectedSpace`, `TauCeti.SemilocallySimplyConnectedSpace.of_cofinite_simplyConnectedSpace`, `TauCeti.semilocallySimplyConnectedSpace_pi_imp`, `TauCeti.semilocallySimplyConnectedSpace_pi_iff_of_pathConnectedSpace`).
- For any infinite index type `ι`, every factor of the compact infinite torus `ι → Circle` is compact, connected, locally path-connected, and strongly locally contractible, yet `ι → Circle` fails to be semilocally simply connected at every point (`not_semilocallySimplyConnectedAt_pi_circle`, `TauCeti.not_semilocallySimplyConnectedSpace_pi_circle`, `TauCeti.infinite_torus_not_semilocallySimplyConnected`, `TauCeti.nat_pi_circle_not_semilocallySimplyConnectedSpace`), contrasted with the contractible countable product `ℕ → ℝ` (`TauCeti.nat_pi_real_semilocallySimplyConnectedSpace`).

**Main declarations**

- `SemilocallySimplyConnectedAt.of_leftInverse`, `SemilocallySimplyConnectedOn.of_leftInverse`, `TauCeti.SemilocallySimplyConnectedSpace.of_leftInverse`, `CategoryTheory.Retract.semilocallySimplyConnectedSpace`: retract permanence.
- `Homeomorph.semilocallySimplyConnectedAt_iff`, `Homeomorph.semilocallySimplyConnectedAt_apply`, `Homeomorph.semilocallySimplyConnectedOn_image`, `Homeomorph.semilocallySimplyConnectedOn_preimage`, `Homeomorph.semilocallySimplyConnectedSpace`, `Homeomorph.semilocallySimplyConnectedSpace_iff`: homeomorphism invariance.
- `Topology.IsEmbedding.semilocallySimplyConnectedAt_iff_of_isClopen`, `Topology.IsEmbedding.semilocallySimplyConnectedOn_iff_of_isClopen`, `IsClopen.semilocallySimplyConnectedSpace`, `semilocallySimplyConnectedAt_inl_iff`, `semilocallySimplyConnectedAt_inr_iff`, `TauCeti.semilocallySimplyConnectedSpace_sum_iff`, `TauCeti.instSemilocallySimplyConnectedSpaceSum`, `semilocallySimplyConnectedAt_sigmaMk_iff`, `TauCeti.semilocallySimplyConnectedSpace_sigma_iff`, `TauCeti.instSemilocallySimplyConnectedSpaceSigma`: clopen embeddings and binary/indexed disjoint unions.
- `Topology.IsOpenEmbedding.semilocallySimplyConnectedAt`, `Topology.IsOpenEmbedding.semilocallySimplyConnectedOn_image`, `TauCeti.SemilocallySimplyConnectedSpace.of_isOpen_cover`, `TauCeti.SemilocallySimplyConnectedSpace.of_iUnion_eq_univ`, `Topology.IsOpenEmbedding.semilocallySimplyConnectedAt_iff`, `IsOpen.semilocallySimplyConnectedAt_subtype_iff`: open embeddings, open covers, and local loop reflection.
- `semilocallySimplyConnectedAt_pi_iff_loops`, `semilocallySimplyConnectedAt_pi_iff`, `semilocallySimplyConnectedAt_prod_iff`, `TauCeti.semilocallySimplyConnectedSpace_prod_iff`, `semilocallySimplyConnectedAt_pi_iff_of_finite`, `TauCeti.instSemilocallySimplyConnectedSpacePi`, `TauCeti.SemilocallySimplyConnectedSpace.of_finite_nontrivial_fundamentalGroup`, `TauCeti.SemilocallySimplyConnectedSpace.of_finite_not_simplyConnectedSpace`, `TauCeti.SemilocallySimplyConnectedSpace.of_cofinite_simplyConnectedSpace`, `TauCeti.semilocallySimplyConnectedSpace_pi_imp`, `TauCeti.semilocallySimplyConnectedSpace_pi_iff_of_pathConnectedSpace`: finite and arbitrary Cartesian products.
- `not_semilocallySimplyConnectedAt_pi_circle`, `TauCeti.not_semilocallySimplyConnectedSpace_pi_circle`, `TauCeti.infinite_torus_not_semilocallySimplyConnected`, `TauCeti.nat_pi_circle_not_semilocallySimplyConnectedSpace`, `TauCeti.nat_pi_real_semilocallySimplyConnectedSpace`: infinite-torus failure and countable real product contrast witnesses.

**Literature-linked results**

- *theorem, exact match* — Retract, open-cover, and product permanence of SLSC, plus cofinite simple-connectivity criterion separating T^N from R^N. (6 declarations; Munkres 2000; Hatcher 2002; Fischer, Repovs, Virk & Zastrow 2010)

**Sources**: Munkres 2000, *Topology*; Hatcher 2002, *Algebraic topology*; [Fischer, Repovs, Virk & Zastrow 2010](https://doi.org/10.1016/j.topol.2010.11.017), *On semilocally simply connected spaces*


