# Persistent Laplacian

Area `PaperLib.AlgebraicTopology.PersistentLaplacian` of DeepMind's PaperLib: 2 modules, 133 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `InfimumComplex` | 44 | Infimum Chain Complexes of Graded Submodule Families |
| `PersistentHodge` | 89 | Persistent Hodge Laplacians, Persistent Hodge Decompositions, and Harmonic Isomorphisms |

### Infimum Chain Complexes of Graded Submodule Families

`PaperLib.AlgebraicTopology.PersistentLaplacian.InfimumComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentLaplacian/InfimumComplex.lean) · 44 public theorems · 16 definitions · 965 lines

This module develops the general theory of the infimum chain complex associated to a graded family of submodules `F n ≤ X n` inside an ambient nonnegatively graded chain complex `(X, d)` over a ring `R`. The degree-`n` infimum submodule `infSubmodule F d n` is `F 0` in degree `0` and `F (n + 1) ⊓ (F n).comap (d n)` in degree `n + 1`; it is the largest graded subcomplex of `(X, d)` contained in `F`. We construct its categorical chain complex in `ChainComplex (ModuleCat R) ℕ`, its concrete cycle-over-boundary homology quotient together with the canonical `R`-linear isomorphism to categorical homology, functoriality under graded chain maps preserving `F`, subset-spanned `Finsupp` and `EuclideanSpace ℝ` specializations, and concrete non-vacuity and sharpness witnesses on `Fin 3`.

**Main declarations**

- `AlgebraicTopology.infSubmodule`, `AlgebraicTopology.infSubmodule_def`, `AlgebraicTopology.mem_infSubmodule_zero`, `AlgebraicTopology.mem_infSubmodule_succ`, `AlgebraicTopology.infSubmodule_le`, `AlgebraicTopology.d_mem_infSubmodule`, `AlgebraicTopology.le_infSubmodule_of_subcomplex`, `AlgebraicTopology.infSubmodule_mono`, `AlgebraicTopology.infSubmodule_eq_of_closed`.
- `AlgebraicTopology.infBoundary`, `AlgebraicTopology.infBoundary_def`, `AlgebraicTopology.coe_infBoundary`, `AlgebraicTopology.infBoundary_comp_infBoundary`, `AlgebraicTopology.infChainComplex`, `AlgebraicTopology.infChainComplex_def`, `AlgebraicTopology.infChainComplex_X`, `AlgebraicTopology.infChainComplex_d`.
- `AlgebraicTopology.InfPrevSubmodule`, `AlgebraicTopology.infOutBoundary`, `AlgebraicTopology.infOutBoundary_def`, `AlgebraicTopology.infOutBoundary_zero`, `AlgebraicTopology.infOutBoundary_succ`, `AlgebraicTopology.infOutBoundary_comp_infBoundary`, `AlgebraicTopology.InfHomology`, `AlgebraicTopology.infChainComplexHomologyEquiv`.
- `AlgebraicTopology.infMap`, `AlgebraicTopology.infMap_def`, `AlgebraicTopology.coe_infMap`, `AlgebraicTopology.infMap_id`, `AlgebraicTopology.infMap_comp`, `AlgebraicTopology.infBoundary_comp_infMap`, `AlgebraicTopology.infChainMap`, `AlgebraicTopology.infChainMap_def`, `AlgebraicTopology.infChainMap_f`, `AlgebraicTopology.infChainMap_id`, `AlgebraicTopology.infChainMap_comp`, `AlgebraicTopology.infCycleMap`, `AlgebraicTopology.infCycleMap_def`, `AlgebraicTopology.coe_infCycleMap`, `AlgebraicTopology.infHomologyMap`, `AlgebraicTopology.infHomologyMap_def`, `AlgebraicTopology.infHomologyMap_mk`, `AlgebraicTopology.infHomologyMap_id`, `AlgebraicTopology.infHomologyMap_comp`.
- `AlgebraicTopology.subsetSpan`, `AlgebraicTopology.subsetSpan_def`, `AlgebraicTopology.mem_subsetSpan_iff`, `AlgebraicTopology.subsetSpan_mono`, `AlgebraicTopology.finsuppEquivEuclideanSpace`, `AlgebraicTopology.finsuppEquivEuclideanSpace_def`, `AlgebraicTopology.finsuppEquivEuclideanSpace_apply`, `AlgebraicTopology.finsuppEquivEuclideanSpace_symm_apply`, `AlgebraicTopology.inner_finsuppEquivEuclideanSpace_single`.
- `AlgebraicTopology.finThreeBoundary`, `AlgebraicTopology.finThreeBoundary_comp_finThreeBoundary`, `AlgebraicTopology.exists_infSubmodule_lt_finThree`, `AlgebraicTopology.exists_infSubmodule_eq_finThree`.

**Literature-linked results**

- *theorem, exact match* — Proves that infSubmodule is closed under d and is the largest graded subcomplex contained in F, proves ∂² = 0, and establishes functorial composition on infimum homology. (4 declarations; Mémoli, Wan & Wang 2022)

**Sources**: [Mémoli, Wan & Wang 2022](https://doi.org/10.1137/21m1435471), *Persistent Laplacians: Properties, Algorithms and Implications*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Persistent Hodge Laplacians, Persistent Hodge Decompositions, and Harmonic Isomorphisms

`PaperLib.AlgebraicTopology.PersistentLaplacian.PersistentHodge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/PersistentLaplacian/PersistentHodge.lean) · 89 public theorems · 30 definitions · 1,068 lines

Finite-dimensional real Hilbert chain complexes, isometric chain homomorphisms, persistent Hodge Laplacians, orthogonal persistent Hodge decompositions, kernel-homology isomorphisms, spectral counts, orthonormal-basis matrices, persistent harmonic spaces, and a concrete nontrivial witness.

**Main declarations**

- `AlgebraicTopology.FiniteHilbertComplex`, `FiniteHilbertComplex.PrevChain`, `FiniteHilbertComplex.outBoundary`, `FiniteHilbertComplex.Homology`, `FiniteHilbertComplex.bettiNumber`, `FiniteHilbertComplex.ofSubmoduleFamily`.
- `AlgebraicTopology.IsometricChainHom`, `IsometricChainHom.id`, `IsometricChainHom.comp`, `IsometricChainHom.ofSubmoduleLE`, `IsometricChainHom.homologyMap`, `IsometricChainHom.persistentHomology`, `IsometricChainHom.persistentBetti`.
- `AlgebraicTopology.persistentDomain`, `AlgebraicTopology.persistentBoundary`, `AlgebraicTopology.persistentLaplacian`, `AlgebraicTopology.sup_persistentHodge_subspaces_eq_top`, `AlgebraicTopology.existsUnique_persistentHodge_decomposition`, `AlgebraicTopology.kerPersistentLaplacianHomologyEquiv`, `AlgebraicTopology.finrank_ker_persistentLaplacian_eq_persistentBetti`.
- `AlgebraicTopology.zeroEigenvalueCount`, `AlgebraicTopology.zeroEigenvalueCount_eq_finrank_ker`, `AlgebraicTopology.zeroEigenvalueCount_persistentLaplacian_eq_persistentBetti`, `AlgebraicTopology.ascEigenvalue`, `AlgebraicTopology.monotone_ascEigenvalue`, `AlgebraicTopology.ascEigenvalue_zero_eq_zero_of_ker_ne_bot`, `AlgebraicTopology.zero_lt_ascEigenvalue_one_iff_finrank_ker_le_one`, `AlgebraicTopology.leftBoundaryMatrix`, `AlgebraicTopology.toMatrix_persistentLaplacian`, `AlgebraicTopology.isHermitian_persistentLaplacianMatrix`, `AlgebraicTopology.posSemidef_persistentLaplacianMatrix`, `AlgebraicTopology.card_zero_eigenvalues₀_persistentLaplacianMatrix_eq_persistentBetti`.
- `AlgebraicTopology.FiniteHilbertComplex.hodgeLaplacian`, `FiniteHilbertComplex.harmonicSubspace`, `FiniteHilbertComplex.harmonicProjection`, `FiniteHilbertComplex.harmonicHomologyEquiv`, `AlgebraicTopology.persistentHarmonicSpace`, `AlgebraicTopology.persistentHarmonicSpaceEquiv`.
- `AlgebraicTopology.witnessEdgeComplex`, `AlgebraicTopology.witnessTriangleComplex`, `AlgebraicTopology.witnessInclusion`, `AlgebraicTopology.persistentBetti_witnessInclusion_zero`, `AlgebraicTopology.zeroEigenvalueCount_witnessInclusion_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves positive semidefiniteness and self-adjointness of persistentLaplacian, the orthogonal three-summand persistent Hodge decomposition, and equality of ker(Δ), zero-eigenvalue multiplicity, and persistent harmonic space dimension with the persistent Betti number. (8 declarations; Mémoli, Wan & Wang 2022)

**Sources**: [Mémoli, Wan & Wang 2022](https://doi.org/10.1137/21m1435471), *Persistent Laplacians: Properties, Algorithms and Implications*; [Wang, Nguyen & Wei 2020](https://doi.org/10.1002/cnm.3376), *Persistent spectral graph*; [Dey & Wang 2022](https://doi.org/10.1017/9781009099950), *Computational Topology for Data Analysis*


