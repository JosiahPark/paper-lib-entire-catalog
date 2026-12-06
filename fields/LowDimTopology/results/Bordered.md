# Bordered

Area `PaperLib.LowDimTopology.Bordered` of DeepMind's PaperLib: 8 modules, 356 public theorems, 74 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Grading` | 22 | Balanced-Product Graded Box-Tensor Homology |
| `MappingCone` | 10 | Boundedness and Box-Tensor Exactness of Type `D` Mapping Cones |
| `PointedMatchedCircle` | 85 | Genus, Chord Interleaving, Symmetries, and Reversal Duality of Pointed Matched Circles |
| `RefinedGrading` | 33 | Occupancy Summands and Refined Gradings of Matched Strands Algebras |
| `Torus` | 72 | The Unital Torus Algebra, Quiver Multiplication, and Chord Radical Nilpotency |
| `TypeA/Basic` | 25 | Strictly Unital Type `A` Modules and Restricted `A∞` Box-Tensor Differentials |
| `TypeA/Homotopy` | 43 | Functoriality, Homotopy Invariance, and Massey Witness for Type `A` Box Tensor Products |
| `TypeD` | 66 | Homotopy Category and Box-Tensor Homology Equivalences of Type `D` Structures |

### Balanced-Product Graded Box-Tensor Homology

`PaperLib.LowDimTopology.Bordered.Grading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Bordered/Grading.lean) · 22 public theorems · 7 definitions · 479 lines

This module bridges `TauCeti.LowDimTopology.Bordered.Grading.Basic` and `PaperLib.LowDimTopology.Bordered.TypeD` to construct the homology of restricted box tensor products `M ⊠ N` graded over the balanced product `S ×_G T` of a right `G`-set `S` and a left `G`-set `T`, establishing induced maps and graded chain-homotopy invariance under homogeneous type `D` morphisms of central degree together with the forgetful map to ungraded homology. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.TypeDStructure.boxTensorGradedPart`: homogeneous degree-`u` piece of `N.boxTensor M`.
- `PaperLib.TypeDStructure.boxTensorGradedCycles`, `PaperLib.TypeDStructure.boxTensorGradedBoundaries`: graded cycles and boundaries of `N.boxDifferential dM` inside `boxTensorGradedPart`.
- `PaperLib.TypeDStructure.boxTensorGradedHomology`, `PaperLib.TypeDStructure.boxTensorGradedHomologyπ`, `PaperLib.TypeDStructure.boxTensorGradedHomologyToHomology`, `PaperLib.TypeDStructure.boxTensorGradedHomologyMap`: balanced-product graded box-tensor homology, quotient projection, forgetful map to ungraded homology, and induced maps under homogeneous type `D` homomorphisms.

**Main results**

- `PaperLib.TypeDStructure.boxTensorMap_mem_boxTensorGradedPart`, `PaperLib.TypeDStructure.boxTensorDifferential_mem_boxTensorGradedPart`: preservation and degree shifting of `boxTensorGradedPart` under homogeneous morphisms and differentials.
- `PaperLib.TypeDStructure.boxTensorGradedBoundaries_le_cycles`: boundary-in-cycle inclusion in characteristic two.
- `PaperLib.TypeDStructure.boxTensorGradedHomologyπ_eq_zero_iff`, `PaperLib.TypeDStructure.boxTensorGradedHomologyToHomology_mk`: quotient-vanishing criterion and action of the forgetful map on cycle classes.
- `PaperLib.TypeDStructure.continuationMap_mem_boxTensorGradedCycles`, `PaperLib.TypeDStructure.boxTensorGradedHomologyMap_mk`, `PaperLib.TypeDStructure.boxTensorGradedHomologyMap_eq_of_homotopy`: cycle preservation, action on cycle classes, and graded chain-homotopy invariance under homogeneous type `D` homomorphisms of central degree.

**Sources**: [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*


### Boundedness and Box-Tensor Exactness of Type `D` Mapping Cones

`PaperLib.LowDimTopology.Bordered.MappingCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Bordered/MappingCone.lean) · 10 public theorems · 3 definitions · 316 lines

This module develops the mapping-cone theory for finite-generator bordered type `D` structures on top of `TauCeti.LowDimTopology.Bordered.TypeD`, `TauCeti.Algebra.Homology.SquareZero`, and `PaperLib.LowDimTopology.Bordered.TypeD`. It establishes block formulas for the iterated structure coefficients of a mapping cone `cone N N' F hF hF'`, proves that mapping cones preserve boundedness, constructs the canonical `R`-linear splitting of `(cone N N' F hF hF').boxTensor M` into `N.boxTensor M × N'.boxTensor M` intertwining `boxTensorDifferential` with `LinearMap.mappingCone` in characteristic two, and characterizes quasi-isomorphisms on box-tensor homology by exactness of the mapping cone. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.TypeDStructure.coneBoxTensorEquiv`: canonical `R`-linear splitting `(cone N N' F hF hF').boxTensor M ≃ₗ[R] N.boxTensor M × N'.boxTensor M`.

**Main results**

- `PaperLib.TypeDStructure.cone_iteratedCoeff_inr_inl`, `PaperLib.TypeDStructure.cone_iteratedCoeff_inr_inr`, `PaperLib.TypeDStructure.cone_iteratedCoeff_inl_inl`: block formulas for the iterated structure coefficients of `cone N N' F hF hF'`.
- `PaperLib.TypeDStructure.IsBounded.cone`: boundedness of mapping cones of bounded type `D` structures.
- `PaperLib.TypeDStructure.coneBoxTensorEquiv_comp_boxTensorDifferential`: characteristic-two intertwining of the cone box-tensor differential with `LinearMap.mappingCone`.
- `PaperLib.TypeDStructure.ker_le_range_cone_boxTensorDifferential_iff`: exactness criterion characterizing bijectivity of `boxTensorHomologyMap`.

**Literature-linked results**

- *theorem, narrower than source* — Mapping-cone exactness criterion for quasi-isomorphisms, specialized to the box-tensor chain map induced by a type D homomorphism in characteristic two. (1 declaration; Weibel 1994)

**Sources**: [Lipshitz, Ozsváth & Thurston 2018](https://doi.org/10.1090/memo/1216), *Bordered Heegaard Floer homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Genus, Chord Interleaving, Symmetries, and Reversal Duality of Pointed Matched Circles

`PaperLib.LowDimTopology.Bordered.PointedMatchedCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Bordered/PointedMatchedCircle.lean) · 85 public theorems · 9 definitions · 999 lines

This module develops the combinatorial topology and strands-algebraic duality of pointed matched circles (`TauCeti.PointedMatchedCircle`), bridging `TauCeti.LowDimTopology.Bordered` with the one-vertex chord diagram theory of `TauCeti.Combinatorics.ChordDiagram` and the matched and occupancy strands algebras of `TauCeti.LowDimTopology.Bordered.StrandsAlgebra`.

**Main definitions**

- `PaperLib.PointedMatchedCircle.genus`: the surface genus `n / 4` of `Z : PointedMatchedCircle n`.
- `PaperLib.PointedMatchedCircle.congr`: relabelling equivalence `PointedMatchedCircle m ≃ PointedMatchedCircle n` across `m = n`.
- `PaperLib.PointedMatchedCircle.pairs`: the `Finset (Sym2 (Fin n))` of matched pairs of `Z`.
- `PaperLib.StrandsAlgebra.matchedKernelAlgEquiv` and `PaperLib.StrandsAlgebra.matchedSummandKernelAlgEquiv`: kernel-invariance algebra isomorphisms of matched subalgebras and occupancy summands.
- `PaperLib.StrandsAlgebra.matchedSummandRevAlgEquiv`: half-turn reversal isomorphism on `k`-strand matched occupancy summands over `Fin n`.
- `PaperLib.PointedMatchedCircle.matchedAlgEquivReverse` and `PaperLib.PointedMatchedCircle.matchedSummandAlgEquivReverse`: canonical differential-compatible isomorphisms `A(Z) ≃ₐ[R] A(-Z)ᵐᵒᵖ` and `A(Z, k) ≃ₐ[R] A(-Z, k)ᵐᵒᵖ`.

**Main results**

- `PaperLib.PointedMatchedCircle.four_mul_genus`, `PaperLib.PointedMatchedCircle.card_pairs`, `PaperLib.PointedMatchedCircle.eulerChar_closedSurface_eq`: exactness of genus division, pair counting `#(pairs Z) = 2 * genus Z`, and the ribbon Euler characteristic identity.
- `PaperLib.PointedMatchedCircle.isNoncrossingMatching_iff` and `PaperLib.PointedMatchedCircle.exists_interleaved_of_genus_pos`: noncrossing obstruction and strict chord interleaving for positive genus.
- `PaperLib.PointedMatchedCircle.connectedSum_reverse`, `antipodal_reverse`, `split_reverse`, `split_eq_antipodal_iff`, and `nontrivial_four_mul`: orientation-reversal symmetries and higher-genus separation.
- `PaperLib.StrandsAlgebra.matchedSubalgebra_eq_of_ker_eq`, `PaperLib.StrandsAlgebra.matchedKernelAlgEquiv_matchedDifferential`, `PaperLib.PointedMatchedCircle.unop_matchedAlgEquivReverse_matchedDifferential`, and `PaperLib.PointedMatchedCircle.unop_matchedSummandAlgEquivReverse_matchedSummandDifferential`: kernel invariance and differential-compatible opposite-algebra reversal duality.

**Sources**: [Lipshitz, Ozsváth & Thurston 2018](https://doi.org/10.1090/memo/1216), *Bordered Heegaard Floer homology*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Occupancy Summands and Refined Gradings of Matched Strands Algebras

`PaperLib.LowDimTopology.Bordered.RefinedGrading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Bordered/RefinedGrading.lean) · 33 public theorems · 6 definitions · 526 lines

This module bridges the unital occupancy summand algebras `TauCeti.StrandsAlgebra.strandSummand` and `TauCeti.StrandsAlgebra.matchedSummand`, the submodule strand-count filtration `TauCeti.StrandsAlgebra.strandCountPart` and its zero- and one-strand bases, and the refined grading `TauCeti.MatchedGradingRefinement` valued in Lipshitz, Ozsváth and Thurston's group $G(\mathcal{Z})$.

**Main declarations**

- `TauCeti.StrandsAlgebra.strandSummand_toSubmodule_eq_strandCountPart`, `TauCeti.StrandsAlgebra.matchedSummand_toSubmodule_eq`: identification of the unital occupancy summands with the strand-count submodules.
- `TauCeti.StrandsAlgebra.matchedSummandOneStrandBasis`, `TauCeti.StrandsAlgebra.finrank_matchedSummand_one`: explicit pair-and-chord basis and rank of the unital one-strand matched summand `matchedSummand R M 1`.
- `TauCeti.StrandsAlgebra.matchedSummandZeroAlgEquiv`, `TauCeti.StrandsAlgebra.matchedSummandZeroBasis`, `TauCeti.StrandsAlgebra.finrank_matchedSummand_zero`: algebra isomorphism `matchedSummand R M 0 ≃ₐ[R] R` and singleton basis of the zero-strand matched summand.
- `TauCeti.StrandsAlgebra.matchedSummandDifferential_eq_zero_of_le_one`, `TauCeti.StrandsAlgebra.matchedSummand_eq_bot_of_card_image_lt`: vanishing of the restricted differential for `k ≤ 1` strands and vanishing of `matchedSummand R M k` above the number of matched pairs.
- `TauCeti.StrandGradingGroup.matchedGradingGroup`, `TauCeti.StrandGradingGroup.matchedLambda`, `TauCeti.StrandGradingGroup.matchedLambda_mem_center`: the refined grading group `gPrime ⊓ matchedSubgroup M` and its distinguished central Maslov element.
- `TauCeti.MatchedGradingRefinement.matchedSummandGradedPart`, `TauCeti.MatchedGradingRefinement.mul_mem_matchedSummandGradedPart`, `TauCeti.MatchedGradingRefinement.one_mem_matchedSummandGradedPart`, `TauCeti.MatchedGradingRefinement.matchedSummandDifferential_mem_matchedSummandGradedPart`, `TauCeti.MatchedGradingRefinement.iSup_matchedSummandGradedPart`, `TauCeti.MatchedGradingRefinement.iSupIndep_matchedSummandGradedPart`, `TauCeti.MatchedGradingRefinement.isInternal_matchedSummandGradedPart`: internal direct-sum grading of `matchedSummand R M #s₀` over `matchedGradingGroup M` with degree-`λ⁻¹` differential.

**Sources**: [Lipshitz, Ozsváth & Thurston 2018](https://doi.org/10.1090/memo/1216), *Bordered Heegaard Floer homology*


### The Unital Torus Algebra, Quiver Multiplication, and Chord Radical Nilpotency

`PaperLib.LowDimTopology.Bordered.Torus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Bordered/Torus.lean) · 72 public theorems · 12 definitions · 754 lines

This module develops the explicit quiver presentation and radical nilpotency of Lipshitz, Ozsváth and Thurston's unital torus algebra `TauCeti.StrandsAlgebra.TorusAlgebra R` (the one-strand occupancy summand of the genus-one pointed matched circle), together with general single-chord generator and idempotent-absorption lemmas in `matchedSummand R M 1`.

**Main declarations**

- `TauCeti.StrandsAlgebra.of_single_mem_matchedSummand`, `TauCeti.StrandsAlgebra.matchedIdem_mul_of_single`, `TauCeti.StrandsAlgebra.of_single_mul_matchedIdem`: single-chord generators and matched idempotent absorption in `matchedSummand R M 1`.
- `TauCeti.StrandsAlgebra.TorusAlgebra`, `TauCeti.StrandsAlgebra.finrank_torusAlgebra`: the eight-dimensional unital torus algebra `matchedSummand R genusOne.pair 1`.
- `TauCeti.StrandsAlgebra.torusIdem₀`, `TauCeti.StrandsAlgebra.torusIdem₁`, `TauCeti.StrandsAlgebra.torusRho₁`, `TauCeti.StrandsAlgebra.torusRho₂`, `TauCeti.StrandsAlgebra.torusRho₃`, `TauCeti.StrandsAlgebra.torusRho₁₂`, `TauCeti.StrandsAlgebra.torusRho₂₃`, `TauCeti.StrandsAlgebra.torusRho₁₂₃`: primitive idempotents and Reeb chord basis elements, with complete `@[simp]` quiver multiplication rules and noncommutativity witness `torusRho₁_mul_torusRho₂_ne_comm`.
- `TauCeti.StrandsAlgebra.torusChordSubmodule`, `TauCeti.StrandsAlgebra.mul_mem_torusChordSubmodule_left`, `TauCeti.StrandsAlgebra.mul_mem_torusChordSubmodule_right`, `TauCeti.StrandsAlgebra.mul_four_mem_torusChordSubmodule_eq_zero`, `TauCeti.StrandsAlgebra.torusIdem₀_notMem_torusChordSubmodule`, `TauCeti.StrandsAlgebra.exists_mul_three_mem_torusChordSubmodule_ne_zero`, `TauCeti.StrandsAlgebra.torusChordIdeal`, `TauCeti.StrandsAlgebra.mem_torusChordIdeal_iff`, `TauCeti.StrandsAlgebra.torusChordIdeal_ne_top`, `TauCeti.StrandsAlgebra.mul_four_mem_torusChordIdeal_eq_zero`, `TauCeti.StrandsAlgebra.exists_mul_three_mem_torusChordIdeal_ne_zero`: proper two-sided chord ideal (both as a `[CommSemiring R]` submodule and as a canonical Mathlib `TwoSidedIdeal` over `[CommRing R]`) of sharp nilpotency index `4`.

**Sources**: [Lipshitz, Ozsváth & Thurston 2018](https://doi.org/10.1090/memo/1216), *Bordered Heegaard Floer homology*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras, Volume 1: Techniques of Representation Theory*


### Strictly Unital Type `A` Modules and Restricted `A∞` Box-Tensor Differentials

`PaperLib.LowDimTopology.Bordered.TypeA.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Bordered/TypeA/Basic.lean) · 25 public theorems · 8 definitions · 419 lines

This module establishes the foundations for restricted Type `A`–Type `D` box tensor products: `LinearMap.homologyCongr` for equal square-zero endomorphisms, strictly unital ungraded right `A∞` modules over idempotent families (`IsIdempotentUnital`) with their Stasheff right-idempotent equivariance identities (`act_zero_smul_idem`, `smul_idem_act_succ`), block-matrix height bounds for upper-triangular cones (`exists_lt_fromBlocks`, `matrixAct_fromBlocks_eq_zero_of_lt`), preservation of `N.boxTensor M` by `N.typeABoxDifferential Mm` under operational boundedness, `N.IsBounded`, or strict height functions, the resulting restricted square-zero differentials and box-tensor homology modules, and the identity-morphism unit laws on `N.boxTensor M`.

**Main declarations**

- `LinearMap.homologyCongr`, `LinearMap.homologyCongr_def`, `LinearMap.homologyCongr_mk`, `LinearMap.homologyCongr_symm_mk`: canonical linear equivalence between homologies of equal square-zero endomorphisms.
- `TauCeti.UngradedAInfinityRightModule.IsIdempotentUnital`, `TauCeti.UngradedAInfinityRightModule.isIdempotentUnital_iff`, `TauCeti.UngradedAInfinityRightModule.isIdempotentUnital_def`, `TauCeti.UngradedAInfinityRightModule.IsIdempotentUnital.act_one_apply`, `TauCeti.UngradedAInfinityRightModule.act_zero_smul_idem`, `TauCeti.UngradedAInfinityRightModule.smul_idem_act_succ`, `TauCeti.IsUngradedDGRightModule.isIdempotentUnital_toUngradedAInfinityRightModule`: strict unitality over idempotent families and Stasheff right-idempotent equivariance.
- `TauCeti.TypeDStructure.exists_lt_fromBlocks`, `TauCeti.TypeDStructure.matrixAct_fromBlocks_eq_zero_of_lt`: strict height functions and vanishing of `matrixAct` on upper-triangular block matrices.
- `TauCeti.TypeDStructure.typeABoxDifferential_mem_boxTensor_of_act_eq_zero`, `TauCeti.TypeDStructure.typeABoxDifferential_mem_boxTensor_of_isBounded`, `TauCeti.TypeDStructure.typeABoxDifferential_mem_boxTensor_of_lt`, `TauCeti.TypeDStructure.typeABoxTensorDifferentialOfActEqZero`, `TauCeti.TypeDStructure.typeABoxTensorHomologyOfActEqZero`, `TauCeti.TypeDStructure.typeABoxTensorDifferentialOfIsBounded`, `TauCeti.TypeDStructure.typeABoxTensorDifferentialOfLt`, `TauCeti.TypeDStructure.typeABoxTensorHomologyOfLt`, `TauCeti.TypeDStructure.typeABoxMap_idMorphism_of_mem_boxTensor_of_act_eq_zero`, `TauCeti.TypeDStructure.typeABoxMap_idMorphism_of_mem_boxTensor_of_lt`: restricted `A∞` box-tensor differentials, homology modules, and identity-morphism unit laws.

**Sources**: [Lipshitz, Ozsváth & Thurston 2018](https://doi.org/10.1090/memo/1216), *Bordered Heegaard Floer homology*; [Keller 2001](https://doi.org/10.4310/hha.2001.v3.n1.a1), *Introduction to A-infinity algebras and modules*


### Functoriality, Homotopy Invariance, and Massey Witness for Type `A` Box Tensor Products

`PaperLib.LowDimTopology.Bordered.TypeA.Homotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Bordered/TypeA/Homotopy.lean) · 43 public theorems · 14 definitions · 969 lines

This module builds on `PaperLib.LowDimTopology.Bordered.TypeA.Basic` to establish functoriality and homotopy invariance of restricted Type `A`–Type `D` box tensor products:

- Subcomplex preservation of `typeABoxMap` and `typeABoxCompHomotopy` on `N.boxTensor M` under operational boundedness (`typeABoxTensorMapOfActEqZero`, `typeABoxTensorCompHomotopyOfActEqZero`) and strict height functions (`typeABoxTensorMapOfLt`, `typeABoxTensorCompHomotopyOfLt`), together with chain-map, identity, and composition-homotopy identities.
- Induced `R`-linear maps on box-tensor homology (`typeABoxTensorHomologyMapOfActEqZero`, `typeABoxTensorHomologyMapOfLt`), chain-homotopy invariance, functoriality under composition, and induced `R`-linear homology equivalences for `TypeDHomotopyEquiv` (`TypeDHomotopyEquiv.typeABoxTensorHomologyEquivOfActEqZero`, `TypeDHomotopyEquiv.typeABoxTensorHomologyEquivOfLt`).
- Compatibility with ungraded differential right modules from `PaperLib.LowDimTopology.Bordered.TypeD` via `LinearMap.homologyCongr`.
- The non-formal strictly unital `A∞` module witness `dualNumberMasseyModule` over `DualNumber (ZMod 2)` with nontrivial ternary Massey product `m₃((1, 0), ε, ε) = (0, 1)` and positive/negative `IsIdempotentUnital` separation witnesses.

**Main definitions**

- `TypeDStructure.typeABoxTensorMapOfActEqZero`, `TypeDStructure.typeABoxTensorCompHomotopyOfActEqZero`, `TypeDStructure.typeABoxTensorHomologyMapOfActEqZero`: restricted box-tensor maps, composition homotopies, and induced homology maps under operational boundedness.
- `TypeDStructure.typeABoxTensorMapOfLt`, `TypeDStructure.typeABoxTensorCompHomotopyOfLt`, `TypeDStructure.typeABoxTensorHomologyMapOfLt`: restricted box-tensor maps, composition homotopies, and induced homology maps under strict height functions.
- `TypeDHomotopyEquiv.typeABoxTensorHomologyEquivOfActEqZero`, `TypeDHomotopyEquiv.typeABoxTensorHomologyEquivOfLt`: `R`-linear box-tensor homology equivalences induced by `TypeDHomotopyEquiv`.
- `dualNumberMasseyModule`: operationally bounded (`K = 3`) strictly unital right `A∞` module over `(DualNumber (ZMod 2), 0)` with nonzero ternary operation `m₃`.

**Main results**

- `TypeDStructure.typeABoxMap_mem_boxTensor_of_act_eq_zero`, `TypeDStructure.typeABoxCompHomotopy_mem_boxTensor_of_act_eq_zero`, `TypeDStructure.typeABoxTensorMapOfActEqZero_comp_differential`, `TypeDStructure.typeABoxTensorMapOfActEqZero_comp_add_mul`, `TypeDStructure.typeABoxTensorHomologyMapOfActEqZero_eq_of_areHomotopic`, `TypeDStructure.typeABoxTensorHomologyMapOfActEqZero_idMorphism`, `TypeDStructure.typeABoxTensorHomologyMapOfActEqZero_mul`: subcomplex preservation, chain-map laws, homotopy invariance, and functoriality in the operationally bounded regime.
- `TypeDStructure.typeABoxMap_mem_boxTensor_of_lt`, `TypeDStructure.typeABoxCompHomotopy_mem_boxTensor_of_lt`, `TypeDStructure.typeABoxTensorMapOfLt_comp_differential`, `TypeDStructure.typeABoxTensorMapOfLt_comp_add_mul`, `TypeDStructure.typeABoxTensorHomologyMapOfLt_eq_of_areHomotopic`, `TypeDStructure.typeABoxTensorHomologyMapOfLt_idMorphism`, `TypeDStructure.typeABoxTensorHomologyMapOfLt_mul`: subcomplex preservation, chain-map laws, homotopy invariance, and functoriality in the strict-height regime.
- `TypeDStructure.typeABoxTensorDifferentialOfActEqZero_toUngradedAInfinityRightModule`, `TypeDStructure.typeABoxTensorMapOfActEqZero_toUngradedAInfinityRightModule`, `TypeDStructure.typeABoxTensorHomologyMap_toUngradedAInfinityRightModule`, `TypeDHomotopyEquiv.typeABoxTensorHomologyEquiv_toDGModule`: compatibility of restricted `A∞` box-tensor differentials, maps, and homology equivalences with differential right `A`-modules.
- `dualNumberMasseyModule_act_zero`, `dualNumberMasseyModule_act_two`, `dualNumberMasseyModule_act_eq_zero_of_three_le`, `isIdempotentUnital_dualNumberMasseyModule`, `dualNumberMasseyModule_act_two_eps`, `dualNumberMasseyModule_act_two_ne_zero`, `exists_isIdempotentUnital_and_not_isIdempotentUnital`: verification of operational boundedness, strict unitality, non-formality, and `IsIdempotentUnital` separation on `ZMod 2 × ZMod 2`.

**Sources**: [Lipshitz, Ozsváth & Thurston 2018](https://doi.org/10.1090/memo/1216), *Bordered Heegaard Floer homology*; [Cartan & Eilenberg 1956](https://zbmath.org/?q=an%3A0075.24305), *Homological algebra*


### Homotopy Category and Box-Tensor Homology Equivalences of Type `D` Structures

`PaperLib.LowDimTopology.Bordered.TypeD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Bordered/TypeD.lean) · 66 public theorems · 15 definitions · 988 lines

This module bridges `TauCeti.LowDimTopology.Bordered.TypeD` and `TauCeti.Algebra.Homology.SquareZero` to develop chain-homotopy invariance for square-zero endomorphisms, the morphism homotopy category and bundled `TypeDHomotopyEquiv` of bordered type `D` structures, functoriality and homotopy invariance on restricted box tensor products `M ⊠ N`, and Gaussian-elimination versus zero-differential witnesses over `ZMod 2`.

**Main declarations**

- `LinearMap.homologyMap_eq_of_sub_eq_add`, `LinearMap.homologyMap_eq_of_add_eq_add`: chain homotopy invariance of `LinearMap.homologyMap` in general and in characteristic two.
- `LinearMap.homologyEquivOfChainHomotopy`, `LinearMap.homologyEquivOfChainHomotopyCharTwo`: `S`-linear homology equivalences induced by chain homotopy equivalences.
- `TauCeti.TypeDStructure.IsHomomorphism`, `TauCeti.TypeDStructure.AreHomotopic`, `TauCeti.TypeDHomotopyEquiv`: homomorphisms, chain homotopies, and bundled homotopy equivalences of type `D` structures, with `refl`, `symm`, and `trans`.
- `TauCeti.TypeDStructure.boxTensorMap`, `TauCeti.TypeDStructure.boxTensorHomologyMap`, `TauCeti.TypeDHomotopyEquiv.boxTensorHomologyEquiv`: restricted box-tensor maps, functorial homology maps, and induced homology equivalences.
- `TauCeti.TypeDStructure.emptyZModTwo`, `TauCeti.TypeDStructure.acyclicFinTwoZModTwo`, `TauCeti.TypeDStructure.zeroDiffFinTwoZModTwo`, `TauCeti.TypeDStructure.acyclicFinTwoZModTwoHomotopyEquivEmpty`, `TauCeti.TypeDStructure.not_nonempty_typeDHomotopyEquiv_zeroDiffFinTwoZModTwo_empty`, `TauCeti.TypeDStructure.not_nonempty_typeDHomotopyEquiv_acyclic_zeroDiffFinTwoZModTwo`, `TauCeti.TypeDStructure.exists_isHomomorphism_and_not_isHomomorphism_finTwo`, `TauCeti.TypeDStructure.exists_areHomotopic_and_not_areHomotopic_finTwo`: Gaussian-elimination and non-vacuity witnesses on `Fin 2` over `ZMod 2`.

**Literature-linked results**

- *theorem, close match* — Chain homotopic maps induce equal maps on homology, and a chain homotopy equivalence induces an isomorphism on homology; stated here for modules with a square-zero endomorphism. (4 declarations; Weibel 1994)

**Sources**: [Lipshitz, Ozsváth & Thurston 2018](https://doi.org/10.1090/memo/1216), *Bordered Heegaard Floer homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


