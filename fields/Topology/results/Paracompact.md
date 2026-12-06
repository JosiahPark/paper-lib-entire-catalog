# Paracompact

Area `PaperLib.Topology.Paracompact` of DeepMind's PaperLib: 4 modules, 205 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CechSingularBicompInterop/OpenCoverSingularBicomplexMVBridge` | 54 | Čech–Singular Bicomplex Bridge to Mayer–Vietoris Sequences |
| `CompactSuppHomotopyInterop/CompactSupportCohomologyProperHomotopyBridge` | 31 | Proper Homotopy Invariance and Compact-Space Naturality for Compact-Support Cohomology |
| `ShrinkingMichael/ShrinkingPartition` | 69 | Paracompact Shrinking, Partitions of Unity, Convex Gluing, and Michael Star Refinements |
| `ZModTwoAugSubdivInterop/AugNormSubdivision` | 51 | Equivariant `ℤ/2ℤ` Augmented Norm Complexes and Barycentric Subdivision Bridge |

### Čech–Singular Bicomplex Bridge to Mayer–Vietoris Sequences

`PaperLib.Topology.Paracompact.CechSingularBicompInterop.OpenCoverSingularBicomplexMVBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Paracompact/CechSingularBicompInterop/OpenCoverSingularBicomplexMVBridge.lean) · 54 public theorems · 18 definitions · 1,397 lines

This module bridges the unnormalized Čech--singular bicomplex `TauCeti.TopCat.openCoverSingularBicomplex` and total complex `TauCeti.TopCat.openCoverSingularTotal` with the two-set Mayer--Vietoris sequence from `TauCeti.AlgebraicTopology.Singular.MayerVietoris.Basic`.

**Main declarations**

- `twoOpenCover`, `isOpenCover_twoOpenCover_iff`, `interior_union_eq_univ_of_isOpenCover_twoOpenCover`: two-set open cover packaging and criteria.
- `twoOpenCoverChainComplexZeroIso` and `twoOpenCover_singularBicomplex_mvIso`: chain-level and homology-level biproduct decompositions of the degree-`0` Čech column intertwining augmentation with `SSet.mayerVietorisFromBiprod`.
- `twoOpenCoverInterToNerveOne` and `twoOpenCoverInterChainToColumnZero`: off-diagonal inclusion of `U ∩ V` into the degree-`1` Čech nerve recovering `SSet.mayerVietorisToBiprod` via `d 1 0`.
- `twoOpenCover_singularAugmentation_exactAtSpace`, `exactAtColumnZero`, `exactAtInter`, and `epi_openCoverSingularAugmentation_homology_zero`: exactness against `TopCat.mayerVietorisδ` and degree-zero augmentation surjectivity.
- `openCoverSingularBicomplexMap_functorial`, `openCoverRefinementBicomplexMap`, `openCoverRefinementTotalMap`, and augmentation naturality.

**Literature-linked results**

- *theorem, close match* — Proves compatibility of the two-set Cech-singular bicomplex with the Mayer-Vietoris connecting morphism and exact sequence, degree-0 augmentation surjectivity, and functoriality under open-cover refinements. (7 declarations; Bott & Tu 1982; Hatcher 2002; Bredon 1997)

**Sources**: [Bott & Tu 1982](https://doi.org/10.1007/978-1-4757-3951-0), *Differential Forms in Algebraic Topology*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*


### Proper Homotopy Invariance and Compact-Space Naturality for Compact-Support Cohomology

`PaperLib.Topology.Paracompact.CompactSuppHomotopyInterop.CompactSupportCohomologyProperHomotopyBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Paracompact/CompactSuppHomotopyInterop/CompactSupportCohomologyProperHomotopyBridge.lean) · 31 public theorems · 6 definitions · 733 lines

This module bridges proper homotopy theory (`TauCeti.Topology.Homotopy.Proper`), the classical homotopy category of topological spaces (`TopCat.HomotopyCat`, `TopCat.homotopicRel`), and singular cohomology with compact supports (`TopCat.compactSupportCohomology`), working under the standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions and results**

- `IsProperHomotopy` and `ProperHomotopic`: proper homotopies `I × X → Y` and the proper homotopy relation on morphisms in `TopCat`, together with equivalence-relation and composition congruence lemmas (`properHomotopic_refl`, `properHomotopic_symm`, `properHomotopic_trans`, `properHomotopic_comp_left`, `properHomotopic_comp_right`) and the compact-Hausdorff equivalence `properHomotopic_iff_homotopicRel`.
- `compactSupportCohomology_properHomotopy_congr`: proper homotopic proper maps `f, g : X ⟶ Y` induce equal pullback morphisms on singular cohomology with compact supports in every degree.
- `complCompactsPair_properHomotopy_ι`, `compactSupportCohomologyMap_isIso_of_hasProperHomotopyInverse`, `compactSupportCohomologyIsoOfProperHomotopyEquiv`, and `compactSupportCohomologyDiagram_top_isTerminal`.
- `compactSupportCohomology_compactSpace_iso`: naturality of `TopCat.compactSupportCohomologyIsoOfCompactSpace` for continuous maps between compact spaces with Hausdorff codomain, together with `compactSupportCohomologyMap_eq_of_homotopicRel_of_compactSpace`.
- `unitInterval_compactSupportCohomology_isZero_pos` and `bool_compactSupportCohomologyMap_ne`: non-degenerate witnesses on `ULift unitInterval` and `PUnit ⟶ ULift Bool`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence-relation laws and compact-Hausdorff collapse of proper homotopy, proper homotopy invariance of singular cohomology with compact supports, and naturality of the compact-space isomorphism H_c^n(X) ~ H^n(X). (6 declarations; Iversen 1986; Hatcher 2002; Bredon 1997)

**Sources**: [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Bredon 1997](https://doi.org/10.1007/978-1-4612-0647-7), *Sheaf Theory*


### Paracompact Shrinking, Partitions of Unity, Convex Gluing, and Michael Star Refinements

`PaperLib.Topology.Paracompact.ShrinkingMichael.ShrinkingPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Paracompact/ShrinkingMichael/ShrinkingPartition.lean) · 69 public theorems · 9 definitions · 997 lines

This module develops foundational results in general topology connecting paracompactness, Urysohn bump separation, Lefschetz-type locally finite and double shrinking theorems, subordinate partitions of unity, gluing of local sections of convex-valued bundles over real semimodules, and Michael's barycentric and star refinement theorems.

**Main definitions**

- `PaperLib.Topology.Paracompact.glueLocalSections`: pointwise gluing $\sum_i \rho_i(x) s_i(x)$ of local sections into a real semimodule along a partition of unity.
- `PaperLib.Topology.Paracompact.starOfSet`, `PaperLib.Topology.Paracompact.starOfPoint`: set stars and point stars with respect to an indexed family of subsets, defined via `PaperLib.CoveringUniformity.coverSetStar` and `PaperLib.CoveringUniformity.coverPointStar`.
- `PaperLib.Topology.Paracompact.IsBarycentricRefinement`, `PaperLib.Topology.Paracompact.IsStarRefinement`: barycentric and star refinement predicates for indexed families of sets.
- `PaperLib.Topology.Paracompact.twoIntervalCover`, `PaperLib.Topology.Paracompact.threeIntervalCover`, `PaperLib.Topology.Paracompact.fourIntervalCover`, `PaperLib.Topology.Paracompact.unitIntervalLinearPOU`: explicit real-interval covers and the linear two-element partition of unity on `[0, 1]`.

**Main results**

- `PaperLib.Topology.Paracompact.exists_continuous_one_tsupport_subset_normal`, `PaperLib.Topology.Paracompact.exists_continuous_one_tsupport_subset_paracompact`: Urysohn `[0, 1]`-valued bump functions with closed support inside an open neighborhood in normal and paracompact Hausdorff spaces.
- `PaperLib.Topology.Paracompact.exists_locallyFinite_closedShrinking`, `PaperLib.Topology.Paracompact.exists_locallyFinite_isClosed_shrinking`, `PaperLib.Topology.Paracompact.exists_doubleShrinking_of_pointFinite`, `PaperLib.Topology.Paracompact.exists_locallyFinite_closedShrinking_paracompact`: locally finite, closed-set, double, and paracompact shrinking theorems.
- `PaperLib.Topology.Paracompact.exists_partitionOfUnity_of_locallyFinite_set`, `PaperLib.Topology.Paracompact.exists_partitionOfUnity_of_locallyFinite`, `PaperLib.Topology.Paracompact.exists_partitionOfUnity_of_paracompact`: subordinate `[0, 1]`-valued partitions of unity with locally finite closed supports.
- `PaperLib.Topology.Paracompact.continuous_glueLocalSections`, `PaperLib.Topology.Paracompact.glueLocalSections_mem_fiber`, `PaperLib.Topology.Paracompact.exists_globalSection_of_local_convex_of_locallyFinite`, `PaperLib.Topology.Paracompact.exists_globalSection_of_local_convex_of_cover`, `PaperLib.Topology.Paracompact.exists_globalSection_of_local_convex`: algebraic, continuity, convexity-preservation, and global continuous section theorems for convex-valued bundles.
- `PaperLib.Topology.Paracompact.IsStarRefinement.isBarycentricRefinement`, `PaperLib.Topology.Paracompact.IsBarycentricRefinement.comp_isStarRefinement`, `PaperLib.Topology.Paracompact.exists_barycentricRefinement_of_locallyFinite`, `PaperLib.Topology.Paracompact.exists_barycentricRefinement_of_paracompact`, `PaperLib.Topology.Paracompact.michael_barycentricStarRefinement`, `PaperLib.Topology.Paracompact.michael_barycentricStarRefinement_coveringUniformity`: indexed star/barycentric refinement calculus and Michael's barycentric and star refinement theorems.
- `PaperLib.Topology.Paracompact.isBarycentricRefinement_threeIntervalCover`, `PaperLib.Topology.Paracompact.not_isStarRefinement_threeIntervalCover`, `PaperLib.Topology.Paracompact.isStarRefinement_fourIntervalCover`, `PaperLib.Topology.Paracompact.michael_barycentricStarRefinement_empty`, `PaperLib.Topology.Paracompact.glueLocalSections_unitInterval_linear`: separating real-line witnesses, empty-space edge case, and linear gluing verification.

**Sources**: Engelking 1989, *General Topology*; Willard 2004, *General topology*


### Equivariant `ℤ/2ℤ` Augmented Norm Complexes and Barycentric Subdivision Bridge

`PaperLib.Topology.Paracompact.ZModTwoAugSubdivInterop.AugNormSubdivision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Paracompact/ZModTwoAugSubdivInterop/AugNormSubdivision.lean) · 51 public theorems · 23 definitions · 1,157 lines

This module bridges the involutive singular chain representation complex (`TauCeti.singularChainsRepresentation`, `TauCeti.singularChainsRep`) with the algebraic theory of augmented `ZMod 2`-chain complexes with involution (`AlgebraicTopology.ZModTwoAugComplex`, `AlgebraicTopology.ZModTwoAugComplex.normOp`) and iterated barycentric subdivision (`TauCeti.singularSubdivisionX`, `iteratedSingularSubdivisionX`, `iteratedSingularPrismX`).

**Main Definitions**

- `AlgebraicTopology.SubdivAugGroupHomInterop.zmodTwoAugComplex_normTransfer_subcomplex`: the Smith norm-transfer subcomplex `range (K.normOp ·)` of a `ZModTwoAugComplex` (with zero augmentation and trivial involution).
- `AlgebraicTopology.SubdivAugGroupHomInterop.zmodTwoAugComplexNormKernelSubcomplex`: the invariant subcomplex `ker (K.normOp ·)` of a `ZModTwoAugComplex`.
- `AlgebraicTopology.SubdivAugGroupHomInterop.zmodTwoAugComplexNormQuotientComplex`: the residual coinvariant quotient complex `C · ⧸ range (K.normOp ·)` with induced augmentation.
- `AlgebraicTopology.SubdivAugGroupHomInterop.repNormOp` and `AlgebraicTopology.SubdivAugGroupHomInterop.repResidualOp`: the Smith norm (`1 + τ`) and residual (`1 - τ`) operators on `TauCeti.singularChainsRep k E G` over any commutative ring `k`.
- `AlgebraicTopology.SubdivAugGroupHomInterop.singularChainsRep_zmodTwoInvolution_toAugComplex`: realizes the `ZMod 2`-singular chains of a topological `G`-space equipped with an involutive element `τ : G` (`τ * τ = 1`) as an `AlgebraicTopology.ZModTwoAugComplex`.
- `AlgebraicTopology.SubdivAugGroupHomInterop.singularChainsRepSubdivision`, `AlgebraicTopology.SubdivAugGroupHomInterop.singularChainsRepIteratedSubdivision`, and `AlgebraicTopology.SubdivAugGroupHomInterop.singularChainsRepIteratedSubdivisionHomotopy`: equivariant barycentric subdivision chain maps and telescopic equivariant chain homotopies in `ChainComplex (Rep k G) ℕ`.
- `AlgebraicTopology.SubdivAugGroupHomInterop.singularChainsRepSubdivisionAugHom` and `AlgebraicTopology.SubdivAugGroupHomInterop.singularChainsRepIteratedSubdivisionAugHom`: barycentric subdivision as an equivariant augmentation-preserving `ZModTwoAugComplexHom`.

**Main Theorems**

- `AlgebraicTopology.SubdivAugGroupHomInterop.singularChainsRep_subdiv_equivariant`: singular barycentric subdivision commutes with the `G`-action on singular chains.
- `AlgebraicTopology.SubdivAugGroupHomInterop.singularChainsRep_iteratedSubdiv_equivariant`: `m`-fold iterated singular barycentric subdivision commutes with the `G`-action.
- `AlgebraicTopology.SubdivAugGroupHomInterop.sphereCellular_normTransfer_witness`: concrete non-vacuity witness on `AlgebraicTopology.sphereCellularComplex`.

**Literature-linked results**

- *theorem, close match* — Proves exactness/surjectivity of the Smith norm transfer onto im(1 + tau), (1 + tau)(1 - tau) = 0 for involutions, and equivariance of barycentric subdivision and prism homotopies commuting with Smith norm and residual operators. (8 declarations; Smith 1938; Bredon 1972; Hatcher 2002)

**Sources**: [Bredon 1972](https://doi.org/10.1016/s0079-8169(08)x6007-6), *Introduction to Compact Transformation Groups*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Smith 1938](https://doi.org/10.2307/1968718), *Transformations of Finite Period*


