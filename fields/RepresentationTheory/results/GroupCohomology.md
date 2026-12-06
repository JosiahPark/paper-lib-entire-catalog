# Group Cohomology

Area `PaperLib.RepresentationTheory.GroupCohomology` of DeepMind's PaperLib: 3 modules, 152 public theorems, 58 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CoveringGroupHomolInterop/CoveringHomologyBridge` | 32 | Quotient Covering Maps, Group Homology, and `ℤ/2ℤ` Norm Factorization Bridge |
| `H3SplittingCyclicInterop/SplittingCyclicBridge` | 50 | Splitting Modules, Degree-Three Cocycles, Cyclic Cohomology, and Herbrand Quotients |
| `TateHerbrand/TateCyclicHerbrand` | 70 | Tate Cohomology and Herbrand Quotients of Finite Cyclic Group Representations |

### Quotient Covering Maps, Group Homology, and `ℤ/2ℤ` Norm Factorization Bridge

`PaperLib.RepresentationTheory.GroupCohomology.CoveringGroupHomolInterop.CoveringHomologyBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GroupCohomology/CoveringGroupHomolInterop/CoveringHomologyBridge.lean) · 32 public theorems · 11 definitions · 1,268 lines

This module bridges quotient covering spaces (`IsQuotientCoveringMap`), singular coinvariant chains (`IsQuotientCoveringMap.singularChainsRepCoinvariantsTensorIso`), covering group homology (`IsQuotientCoveringMap.singularHomologyIsoGroupHomology`), finite-sheeted singular transfer (`IsCoveringMap.singularTransfer`), iterated barycentric subdivision (`iteratedSingularSubdivisionChainMap`, `singularChainsRepIteratedSubdivision`), and the `ZMod 2` norm/quotient complex (`zmodTwoAugComplexNormQuotientComplex`, `repNormOp`).

**Main Definitions**

- `AlgebraicTopology.SubdivAugGroupHomInterop.doubleCover_finite_fiber`: finiteness of fibers of any `2`-element quotient covering.
- `AlgebraicTopology.SubdivAugGroupHomInterop.doubleCoverBaseComplex`: the singular `ZMod 2`-chain complex of the base space as an augmented complex with trivial involution.
- `AlgebraicTopology.SubdivAugGroupHomInterop.doubleCoverPushforwardAugHom`: the covering projection push-forward as a `ZModTwoAugComplexHom`.
- `AlgebraicTopology.SubdivAugGroupHomInterop.doubleCoverTransferToNormKernel`: lift of the covering transfer into `zmodTwoAugComplexNormKernelSubcomplex`.
- `AlgebraicTopology.SubdivAugGroupHomInterop.doubleCoverNormQuotientEquivBase`: the canonical `ZMod 2`-linear isomorphism `C_n(E; 𝔽₂) / im(normOp) ≃ₗ[ZMod 2] C_n(B; 𝔽₂)`.
- `AlgebraicTopology.SubdivAugGroupHomInterop.doubleCoverCoinvariantsEquivNormQuotient`: the `ZMod 2`-linear isomorphism between tensor coinvariants and `C_n(E; 𝔽₂) / im(normOp)`.
- `AlgebraicTopology.SubdivAugGroupHomInterop.doubleCoverNormQuotientHom`: the bijective `ZModTwoAugComplexHom` factoring `p_*` through `zmodTwoAugComplexNormQuotientComplex`.
- `AlgebraicTopology.SubdivAugGroupHomInterop.antipodalCircleGroup`, `AlgebraicTopology.SubdivAugGroupHomInterop.antipodalCircleInvolution`: the `2`-element kernel subgroup `{1, -1}` of the squaring cover on `Circle`.

**Main Theorems**

- `singularChainsRepCoinvariantsTensorIso_intertwines_subdivision`: `singularChainsRepCoinvariantsTensorIso` intertwines `singularChainsRepIteratedSubdivision` on `E` with `iteratedSingularSubdivisionChainMap` on `B`.
- `AlgebraicTopology.SubdivAugGroupHomInterop.coveringHomology_groupHomology_natural_simp`: simp-normal-form naturality of `singularHomologyIsoGroupHomology` for equivariant maps of contractible quotient covers.
- `AlgebraicTopology.SubdivAugGroupHomInterop.doubleCover_chainComplexMap_comp_singularTransfer`: for a double quotient covering, `p_* ≫ transfer = repNormChainMap` (`1 + τ_*`).
- `AlgebraicTopology.SubdivAugGroupHomInterop.doubleCover_singularTransfer_comm_iteratedSubdiv`: double-cover transfer commutes with `m`-fold iterated barycentric subdivision.
- `AlgebraicTopology.SubdivAugGroupHomInterop.zmodTwoNormOp_coinvariants_factorization`: full factorization of `p_*` and `singularChainsRepCoinvariantsTensorIso` through `zmodTwoAugComplexNormQuotientComplex` over `ZMod 2`.
- `AlgebraicTopology.SubdivAugGroupHomInterop.zmodTwoAntipodal_subdivAug_witness`: concrete non-vacuity witness on the antipodal double covering `(· ^ 2) : Circle → Circle`.

**Sources**: [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; Hatcher 2002, *Algebraic topology*; [Smith 1938](https://doi.org/10.2307/1968718), *Transformations of Finite Period*


### Splitting Modules, Degree-Three Cocycles, Cyclic Cohomology, and Herbrand Quotients

`PaperLib.RepresentationTheory.GroupCohomology.H3SplittingCyclicInterop.SplittingCyclicBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GroupCohomology/H3SplittingCyclicInterop/SplittingCyclicBridge.lean) · 50 public theorems · 16 definitions · 907 lines

This module provides an interoperable bridge across four parts of group and Tate cohomology:

1. **Splitting-module bridge (`Rep.splittingModule`)**: action transport on `A(u)`, the cocycle relation connecting `Rep.splittingTwist_mul` and `Rep.splittingModuleCochain_coboundary`, annihilation of `u ∈ H²(G, A)` in `H²(G, A(u))` and under arbitrary restrictions, unconditional lifting of `u` along the connecting homomorphism `H¹(G, I_G) → H²(G, A)`, and the degree-`2` to degree-`3` dimension-shifting map `H²(G, I_G) ⟶ H³(G, A)`.
2. **Explicit degree-three inhomogeneous cochain API**: `shortComplexH3`, `isoShortComplexH3`, `isoCocycles₃`, `H3Iso`, `H3π`, the linear equivalence `H3EquivQuot` with `Z³(G, A) / B³(G, A)`, the cocycle and exactness identities (`d34_comp_cocycles3_subtype`, `exact_coboundaries3_inclusion_H3π`), and multiplicative `3`-cocycle normalization at the level of `H³(G, M)`.
3. **Finite cyclic groups in degree three**: explicit periodic-resolution identifications of `H³(G, A)` with the homology of `subCompNormHom A g`, with `ker(N) / im(ρ(g) - 𝟙)`, and with `H¹(G, A)`; compatibility with `AddEquiv.cyclicRep`, `Submodule.torsionBy`, and `AddMonoidHom.cyclicRepShortComplex`; and vanishing of `H³(G, A)` for trivial torsion-free representations, in particular `H³(Cₙ, ℤ) = 0`.
4. **Herbrand quotients and explicit examples**: identification of `Nat.card (Hⁱ(G, M))` with `Nat.card (tateCohomology M (-1))` for all odd `i`, the Herbrand quotient formula `#H²(G, M) / #H³(G, M)`, multiplicativity on `Rep.splittingModule A u`, and explicit computations over `C₂ = Multiplicative (ZMod 2)` with coefficients in `ZMod 2` and `ℤ`.

**Public declarations** (extracted from source; the module docstring lists none)

`splittingModuleShortExact`, `splittingModuleResShortExact`, `splittingModule_action_transport`, `splittingModule_action_transport_mk`, `splittingModule_action_transport_proj`, `splittingTwist_singleSub`, `splittingTwist_mul_cocycle`, `splittingModule_annihilates_secondCohomology`, `mem_range_connecting_splittingModuleSES`, `splittingModule_res_mem_range_connecting`, `mem_range_connecting_splittingModuleSES_raw`, `splittingModuleDimensionShiftH2H3`, `splittingModuleDimensionShiftH2H3_def`, `exact_splittingModule_h2_h3`, `isIso_splittingModuleDimensionShiftH2H3_of_isZero`, `mono_splittingModuleIncl_three_of_finite_of_isAddTorsionFree`, `shortComplexH3`, `shortComplexH3_def`, `shortComplexH3_X₁`, `shortComplexH3_X₂`, `shortComplexH3_X₃`, `shortComplexH3_f`, `shortComplexH3_g`, `isoShortComplexH3`, `isoShortComplexH3_hom_τ₂`, `isoShortComplexH3_inv_τ₂`, `isoCocycles₃`, `isoCocycles₃_hom_comp_subtype`, `isoCocycles₃_inv_comp_iCocycles`, `H3π`, `H3π_def`, `H3Iso`, `π_comp_H3Iso_hom`, `epi_H3π`, `H3π_surjective`, `H3π_eq_zero_iff`, `H3π_eq_iff`, `H3_induction_on`, `H3EquivQuot`, `H3EquivQuot_H3π` …

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*


### Tate Cohomology and Herbrand Quotients of Finite Cyclic Group Representations

`PaperLib.RepresentationTheory.GroupCohomology.TateHerbrand.TateCyclicHerbrand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GroupCohomology/TateHerbrand/TateCyclicHerbrand.lean) · 70 public theorems · 31 definitions · 1,190 lines

Flags: 1 formalization caveat

This module develops the theory of Tate cohomology for finite groups, dimension shifting via coinduced and induced modules, two-periodicity and the six-term exact hexagon for finite cyclic groups, and Herbrand quotients with concrete integral and modular examples.

**Main definitions**

- `RepresentationTheory.TateVermaBurnside.normMap`: the group norm linear endomorphism `N_G(a) = ∑ g : G, ρ g a`.
- `RepresentationTheory.TateVermaBurnside.tateZero` and `RepresentationTheory.TateVermaBurnside.tateNegOne`: degrees `0` and `-1` Tate cohomology `Ĥ⁰(G, M)` and `Ĥ⁻¹(G, M)` together with canonical identifications `tateZeroIsoNormQuotient` (`M^G / N_G(M)`) and `tateNegOneIsoKerQuotient` (`ker(N_G) / I_G M`).
- `RepresentationTheory.TateVermaBurnside.coindShift`, `RepresentationTheory.TateVermaBurnside.indShift`, and `RepresentationTheory.TateVermaBurnside.intShift`: coinduced and induced dimension-shifting representations across all `k : ℤ`.
- `RepresentationTheory.TateVermaBurnside.cyclicTateConnectingZero` and `RepresentationTheory.TateVermaBurnside.cyclicTateConnectingNegOne`: connecting homomorphisms of the cyclic six-term exact hexagon.
- `RepresentationTheory.TateVermaBurnside.herbrandQuotient`: the Herbrand quotient `h(G, M) = |Ĥ⁰(G, M)| / |Ĥ⁻¹(G, M)|` in `ℚ`.

**Main results**

- `RepresentationTheory.TateVermaBurnside.natCard_nsmul_tateCohomology_eq_zero`, `RepresentationTheory.TateVermaBurnside.subsingleton_tateCohomology_of_isUnit_natCard`, and `RepresentationTheory.TateVermaBurnside.isAddTorsion_tateCohomology`: annihilation by `|G|`, vanishing when `|G|` is a unit, and torsion of all Tate cohomology groups.
- `RepresentationTheory.TateVermaBurnside.isZero_tateCohomology_coindBot`, `RepresentationTheory.TateVermaBurnside.isZero_tateCohomology_indBot`, `RepresentationTheory.TateVermaBurnside.isZero_tateCohomology_leftRegular`, and `RepresentationTheory.TateVermaBurnside.tateCohomologyIntShiftIso`: vanishing on coinduced, induced, and left regular representations and all-degree dimension shifting across `ℤ`.
- `RepresentationTheory.TateVermaBurnside.cyclicTatePeriodicIso`, `RepresentationTheory.TateVermaBurnside.natCard_tateCohomology_eq_of_modEq_two`, and `RepresentationTheory.TateVermaBurnside.cyclicTate_sixTermExact`: two-periodicity and the six-term exact hexagon for finite cyclic groups.
- `RepresentationTheory.TateVermaBurnside.herbrandQuotient_shortExact_mul`, `RepresentationTheory.TateVermaBurnside.herbrandQuotient_finite_eq_one`, `RepresentationTheory.TateVermaBurnside.herbrandQuotient_trivial_int_eq_card`, `RepresentationTheory.TateVermaBurnside.herbrandQuotient_coind`, and `RepresentationTheory.TateVermaBurnside.herbrandQuotient_eq_of_finite_kernel_cokernel`: multiplicativity, triviality on finite modules, evaluation on `ℤ`, Shapiro invariance, and invariance under morphisms with finite kernel and cokernel.

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*


