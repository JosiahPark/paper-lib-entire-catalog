# Direct Sum

Area `PaperLib.LinearAlgebra.DirectSum` of DeepMind's PaperLib: 11 modules, 577 public theorems, 76 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basis` | 35 | Direct-Sum Bases, Homogeneous Linear Independence, and Rank Additivity |
| `Complement` | 33 | Homogeneous Submodule Complements, Degree-Preserving Projections, and Direct-Sum Duals |
| `Filtration` | 42 | Exhaustive Filtrations, Step Quotients, and Associated Graded Modules |
| `Finsupp` | 44 | Naturality, Braiding, and Associativity of Direct-Sum and Finitely Supported Tensor Products |
| `GradedCorrespondence/BaseChange` | 39 | Scalar Restriction, Flatness-Free Base Change, and Componentwise Product Correspondences |
| `GradedCorrespondence/Basic` | 114 | Admissible Truncations, Total Lift Kernels, Joint Injectivity, and Fiber-Product Composition |
| `GradedCorrespondence/Equiv` | 71 | Equivalences of Graded Correspondences and Bijective-Leg Graph Classification |
| `GradedCorrespondence/History` | 31 | Path Functoriality, Admissible Degree Histories, Path Transfers, and Regrading Support |
| `GradedCorrespondence/Multiplication` | 55 | Multiplicative, Unital, and Module-Action Graded Correspondences |
| `LinearPart` | 83 | Wirtinger Operator Calculus, Scalar-Restriction Traces, and Conjugate-Linear Determinants |
| `Orientation` | 30 | Block Involutions, Direct-Sum Orientations, and Module Reflections |

### Direct-Sum Bases, Homogeneous Linear Independence, and Rank Additivity

`PaperLib.LinearAlgebra.DirectSum.Basis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/DirectSum/Basis.lean) · 35 public theorems · 6 definitions · 749 lines

Extending `Mathlib.LinearAlgebra.DirectSum.Basis`, `TauCeti.LinearAlgebra.DirectSum.Basis`, and `PaperLib.Algebra.DirectSum.Quotient`, this module develops four foundational aspects of the linear algebra of external direct sums `⨁ i, M i` and internal direct-sum decompositions `ℳ : ι → Submodule R M` over semirings, rings, and division rings:

1. **Collected bases and homogeneous linear independence**: for a family of `R`-bases `b : ∀ i, Module.Basis (η i) R (M i)` over a semiring `R`, `DirectSum.basis b` is the collected `R`-basis of `⨁ i, M i` indexed by `Σ i, η i`, with coordinate evaluation `DirectSum.basis_repr_apply` and generator evaluation `DirectSum.basis_apply`. Componentwise criteria characterize linear independence of degree-indexed families in `⨁ i, M i` (`DirectSum.linearIndependent_lof_iff`), in an internally decomposed module over a semiring (`DirectSum.linearIndependent_of_mem_iff`), and in any supremum-independent family of submodules over a ring without assuming exhaustiveness (`iSupIndep.linearIndependent_iff`).
2. **Freeness, finiteness, projectivity, and stratified bases**: across an internal direct-sum decomposition `ℳ` over a semiring `R`, freeness (`DirectSum.free_of_decomposition`), finite generation over finite index sets (`DirectSum.finite_of_decomposition`), and projectivity (`DirectSum.projective_iff_of_decomposition`) transfer between `M` and the summands `ℳ i`; similarly, for a homogeneous submodule `U`, freeness and projectivity reduce to the degreewise intersections `U ⊓ ℳ i` (`Submodule.IsHomogeneous.free_of_inf`, `Submodule.IsHomogeneous.projective_iff_inf`). Over a division ring `K`, choosing bases on each `U ⊓ 𝒱 i` assembles into a degree-stratified `K`-basis `Submodule.IsHomogeneous.stratifiedBasis` of `U` (`Submodule.IsHomogeneous.exists_stratified_basis`).
3. **Sharpness and non-vacuity witnesses**: over `ZMod 4`, the singleton trivial internal decomposition `DirectSum.zmod4SingletonPiece` has a free summand and homogeneous ideal `Ideal.span {(2 : ZMod 4)}` that is neither projective nor free (`DirectSum.not_projective_span_two_zmod4`, `DirectSum.not_free_span_two_zmod4`), showing that ambient summand freeness does not force freeness of homogeneous submodules over general commutative rings. A positive witness on `ℤ × ℤ` (`DirectSum.nonvacuous_stratified_free_intProd`) exhibits a proper nonzero homogeneous submodule with free degreewise intersections and additive finite rank.
4. **Cardinal-rank and finite-rank additivity**: over a semiring `R` satisfying `StrongRankCondition R`, cardinal rank is additive across internal decompositions of free summands (`DirectSum.lift_rank_eq_sum_of_decomposition`, `DirectSum.rank_eq_sum_of_decomposition`), across supremum-independent free submodule families over a ring (`iSupIndep.lift_rank_iSup_eq_sum`, `iSupIndep.rank_iSup_eq_sum`), and across homogeneous submodules with free intersections (`Submodule.IsHomogeneous.lift_rank_eq_sum_inf`, `Submodule.IsHomogeneous.rank_eq_sum_inf`), refining to `Module.finrank` sums for homogeneous submodules and quotients (`Submodule.IsHomogeneous.finrank_eq_sum_inf`, `Submodule.IsHomogeneous.finrank_quotient_eq_sum`) and degree-by-degree dimension decompositions over division rings (`Submodule.finrank_piece_eq_finrank_inf_add_finrank_quotient`, `Submodule.IsHomogeneous.finrank_eq_finrank_add_finrank_quotient`, `Submodule.IsHomogeneous.finrank_eq_sum_inf_add_quotient`).

**Main declarations**

- `DirectSum.basis`, `DirectSum.basis_def`, `DirectSum.basis_repr_apply`, `DirectSum.basis_apply`, `DirectSum.basis_repr_lof_same`, `DirectSum.basis_repr_lof_of_ne`: collected `R`-basis on `⨁ i, M i` indexed by `Σ i, η i`.
- `DirectSum.linearIndependent_lof_iff`, `DirectSum.linearIndependent_of_mem_iff`, `iSupIndep.linearIndependent_iff`: componentwise criteria for homogeneous linear independence.
- `DirectSum.free_of_decomposition`, `DirectSum.finite_of_decomposition`, `DirectSum.projective_iff_of_decomposition`: freeness, finiteness, and projectivity of internally decomposed modules.
- `Submodule.IsHomogeneous.free_of_inf`, `Submodule.IsHomogeneous.projective_iff_inf`: freeness and projectivity of homogeneous submodules via `U ⊓ ℳ i`.
- `Submodule.IsHomogeneous.stratifiedBasis`, `Submodule.IsHomogeneous.exists_stratified_basis`: degree-stratified bases of homogeneous subspaces over division rings.
- `DirectSum.zmod4SingletonPiece`, `DirectSum.isHomogeneous_span_two_zmod4`, `DirectSum.not_projective_span_two_zmod4`, `DirectSum.not_free_span_two_zmod4`: sharpness counterexample over `ZMod 4`.
- `DirectSum.nonvacuous_stratified_free_intProd`: non-vacuous positive witness on `ℤ × ℤ`.
- `DirectSum.lift_rank_eq_sum_of_decomposition`, `DirectSum.rank_eq_sum_of_decomposition`, `iSupIndep.lift_rank_iSup_eq_sum`, `iSupIndep.rank_iSup_eq_sum`: cardinal-rank additivity for internal decompositions and supremum-independent free submodule families.
- `Submodule.IsHomogeneous.lift_rank_eq_sum_inf`, `Submodule.IsHomogeneous.rank_eq_sum_inf`, `Submodule.IsHomogeneous.finrank_eq_sum_inf`, `Submodule.IsHomogeneous.finrank_quotient_eq_sum`: cardinal-rank and finite-rank additivity for homogeneous submodules and quotients.
- `Submodule.finrank_piece_eq_finrank_inf_add_finrank_quotient`, `Submodule.IsHomogeneous.finrank_eq_finrank_add_finrank_quotient`, `Submodule.IsHomogeneous.finrank_eq_sum_inf_add_quotient`: degreewise and global finite-rank decompositions over division rings.

**Literature-linked results**

- *theorem, exact match* — Componentwise linear independence in independent submodule families, transfer of freeness and projectivity across direct-sum decompositions and homogeneous submodules, and rank additivity. (6 declarations; Bourbaki 1998; Lam 1999; Năstăsescu & Van Oystaeyen 2004)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*


### Homogeneous Submodule Complements, Degree-Preserving Projections, and Direct-Sum Duals

`PaperLib.LinearAlgebra.DirectSum.Complement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/DirectSum/Complement.lean) · 33 public theorems · 5 definitions · 677 lines

Let `R` be a semiring and `ι` an arbitrary index type with no additive or multiplicative structure assumed on `ι`. Given an internal direct-sum decomposition `ℳ : ι → Submodule R M` of a left `R`-module `M`, this module develops three foundational topics under standard Lean axioms:

1. **Degreewise lattice complementarity of homogeneous submodules**: for homogeneous submodules `U, W : Submodule R M`, disjointness (`Disjoint U W`), codisjointness (`Codisjoint U W`), and lattice complementarity (`IsCompl U W`) in `Submodule R M` are each equivalent to the corresponding condition on the pulled-back degree-`i` pieces `U.comap (ℳ i).subtype` and `W.comap (ℳ i).subtype` inside `Submodule R (ℳ i)` for every `i : ι` (with disjointness also characterized via ambient intersections `U ⊓ ℳ i` and `W ⊓ ℳ i`). A sharpness counterexample on `ℤ × ℤ` (`PaperLib.Submodule.exists_isCompl_not_codisjoint_comap_prod_int`) exhibits a homogeneous submodule and an inhomogeneous complement whose degree-`false` preimages are both `⊥` and fail `Codisjoint` and `IsCompl`.
2. **Degree preservation of complementary projections and homogeneous complements over division rings**: over a ring `R`, if `U` and `W` are complementary homogeneous submodules, the canonical projection `U.projectionOnto W hUW` sends each piece `ℳ i` into `ℳ i` and its ambient endomorphism `U.subtype ∘ₗ U.projectionOnto W hUW` commutes with every homogeneous component projection `TauCeti.homogeneousComponent ℳ i` in `Module.End R M`. Over a division ring `K`, every homogeneous subspace `U : Submodule K V` admits a homogeneous lattice complement `W` without any finiteness assumption on `V` or `ι`.
3. **Full product duals and restricted direct-sum duals**: over a commutative semiring `R` and an arbitrary index type `ι`, the algebraic dual `Module.Dual R (⨁ i, M i)` is `R`-linearly isomorphic to the full product `∀ i, Module.Dual R (M i)` (`PaperLib.DirectSum.dualLinearEquivPi`), and similarly `Module.Dual R N ≃ₗ[R] ∀ i, Module.Dual R (ℳ i)` for any internal decomposition (`PaperLib.DirectSum.decomposeDualLinearEquivPi`). The canonical restricted dual map `PaperLib.DirectSum.restrictedDualMap` is unconditionally injective, has range consisting precisely of functionals vanishing on all but finitely many summands, upgrades to an `R`-linear equivalence `PaperLib.DirectSum.restrictedDualEquiv` when `[Fintype ι]`, and fails to be surjective on `⨁ _ : ℕ, R` over every nontrivial commutative semiring `R` (witnessed by `PaperLib.DirectSum.sumDualNat`).

**Main definitions**

- `PaperLib.DirectSum.dualLinearEquivPi`, `PaperLib.DirectSum.decomposeDualLinearEquivPi`: full product dual `R`-linear equivalences for external and internal direct sums.
- `PaperLib.DirectSum.restrictedDualMap`, `PaperLib.DirectSum.restrictedDualEquiv`: the canonical restricted dual homomorphism `(⨁ i, Module.Dual R (M i)) →ₗ[R] Module.Dual R (⨁ i, M i)` and its finite-index `R`-linear equivalence.
- `PaperLib.DirectSum.sumDualNat`: summation functional `⨁ _ : ℕ, R →ₗ[R] R` sending each finitely supported sequence to the sum of its coordinates.

**Main results**

- `PaperLib.Submodule.IsHomogeneous.disjoint_iff_comap`, `PaperLib.Submodule.IsHomogeneous.disjoint_iff_inf`: degreewise characterizations of `Disjoint U W` for homogeneous submodules.
- `PaperLib.Submodule.IsHomogeneous.codisjoint_iff_comap`, `PaperLib.Submodule.IsHomogeneous.isCompl_iff_comap`: degreewise characterizations of `Codisjoint U W` and `IsCompl U W` for homogeneous submodules.
- `PaperLib.Submodule.exists_isCompl_not_codisjoint_comap_prod_int`: sharpness counterexample on `ℤ × ℤ` showing that homogeneity cannot be dropped in `codisjoint_iff_comap` or `isCompl_iff_comap`.
- `PaperLib.Submodule.IsHomogeneous.coe_projectionOnto_mem`, `PaperLib.Submodule.IsHomogeneous.mapsTo_subtype_comp_projectionOnto`, `PaperLib.Submodule.IsHomogeneous.commute_projectionOnto_homogeneousComponent`: degree preservation of complementary projections and commutation with `TauCeti.homogeneousComponent`.
- `PaperLib.Submodule.IsHomogeneous.exists_isCompl_isHomogeneous`: existence of homogeneous lattice complements over any division ring and arbitrary index type.
- `PaperLib.DirectSum.restrictedDualMap_injective`, `PaperLib.DirectSum.mem_range_restrictedDualMap_iff`: unconditional injectivity and finite-support range characterization of `PaperLib.DirectSum.restrictedDualMap`.
- `PaperLib.DirectSum.sumDualNat_notMem_range_restrictedDualMap`, `PaperLib.DirectSum.not_surjective_restrictedDualMap_nat`, `PaperLib.DirectSum.not_surjective_restrictedDualMap_nat_int`: infinite-index non-surjectivity witnesses for the restricted dual map.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Exhaustive Filtrations, Step Quotients, and Associated Graded Modules

`PaperLib.LinearAlgebra.DirectSum.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/DirectSum/Filtration.lean) · 42 public theorems · 9 definitions · 824 lines

Extending `TauCeti.LinearAlgebra.DirectSum.Filtration`, this module develops support-degree recovery, stagewise image characterizations, step quotients, associated graded homomorphisms, projective and division-ring splittings, and ascending-filtration reflection for $\mathbb{N}$-indexed submodule filtrations. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.DirectSum.filtrationLinearEquiv`: canonical $R$-linear isomorphism $(\bigoplus_j Q_j) \simeq_R M$ induced by stagewise compatible maps along an exhaustive filtration.
- `PaperLib.Submodule.filtrationStepQuotient`: the $j$-th step quotient $N_{j+1} / (N_j \cap_{N_{j+1}} M)$ of a sequence $N : \mathbb{N} \to \mathrm{Submodule}\;R\;M$.
- `PaperLib.DirectSum.filtrationSymbol`: the $j$-th filtration symbol map $Q_j \to_R \mathrm{filtrationStepQuotient}\;N\;j$.
- `PaperLib.Submodule.stepQuotientMap`, `PaperLib.DirectSum.associatedGradedMap`: functorial maps induced on step quotients and on $\bigoplus_j \mathrm{gr}_j(N)$ by a filtration-preserving linear map.
- `PaperLib.DirectSum.twoStepIntFiltration`: two-step exhaustive increasing $\mathbb{Z}$-filtration on $\mathbb{Z}$ with $2$-torsion in degree $1$.
- `PaperLib.DirectSum.finsuppPrefixIntFiltration`, `PaperLib.DirectSum.finsuppCoordInclusion`, `PaperLib.DirectSum.finsuppPrefixIntFiltrationLinearEquiv`: concrete $\mathbb{Z}$-linear isomorphism $(\bigoplus_{j : \mathbb{N}} \mathbb{Z}) \simeq_{\mathbb{Z}} (\mathbb{N} \to_0 \mathbb{Z})$.

**Main results**

- `PaperLib.DirectSum.toModule_mem_filtration_of_support_lt`, `PaperLib.DirectSum.toModule_mem_filtration_iff`, `PaperLib.DirectSum.toModule_mem_succ_and_notMem_of_ne_zero`, `PaperLib.DirectSum.mem_filtration_iff_exists_support_lt`: support-degree recovery, exact filtration order of nonzero elements, and stagewise image characterization.
- `PaperLib.DirectSum.bijective_toModule_of_filtration`, `PaperLib.DirectSum.filtrationLinearEquiv_apply`, `PaperLib.DirectSum.filtrationLinearEquiv_lof`, `PaperLib.DirectSum.filtrationLinearEquiv_symm_mem_iff`: bijectivity and coordinate evaluation for `PaperLib.DirectSum.filtrationLinearEquiv`.
- `PaperLib.DirectSum.injective_filtrationSymbol_iff`, `PaperLib.DirectSum.surjective_filtrationSymbol_iff`, `PaperLib.DirectSum.surjective_toModule_iff_iSup_eq_top_and_surjective_filtrationSymbol`, `PaperLib.DirectSum.bijective_toModule_iff_iSup_eq_top_and_surjective_filtrationSymbol`: symbol-map criteria for stagewise disjointness, congruence splitting, and global surjectivity/bijectivity.
- `PaperLib.DirectSum.exists_filtration_linearEquiv_of_projective`, `PaperLib.DirectSum.nonempty_stepQuotient_linearEquiv_of_projective`, `PaperLib.DirectSum.nonempty_stepQuotient_linearEquiv_of_divisionRing`: projective and division-ring splittings of exhaustive filtrations.
- `PaperLib.DirectSum.isEmpty_stepQuotient_linearEquiv_twoStepIntFiltration`: sharpness counterexample over $\mathbb{Z}$ showing that projectivity of step quotients cannot be omitted.
- `PaperLib.DirectSum.injective_of_associatedGradedMap_injective`, `PaperLib.DirectSum.surjective_of_associatedGradedMap_surjective`, `PaperLib.DirectSum.bijective_of_associatedGradedMap_bijective`: ascending-filtration reflection of injectivity, surjectivity, and bijectivity from `PaperLib.DirectSum.associatedGradedMap`.

**Literature-linked results**

- *theorem, exact match* — Splitting of exhaustive filtrations with projective step quotients (or over division rings) and reflection of injectivity, surjectivity, and bijectivity from the associated graded homomorphism gr(f). (5 declarations; Bourbaki 1998; Năstăsescu & Van Oystaeyen 2004)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Naturality, Braiding, and Associativity of Direct-Sum and Finitely Supported Tensor Products

`PaperLib.LinearAlgebra.DirectSum.Finsupp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/DirectSum/Finsupp.lean) · 44 public theorems · 0 definitions · 673 lines

Let `R` be a commutative semiring. Building on `Mathlib.LinearAlgebra.DirectSum.TensorProduct` and `Mathlib.LinearAlgebra.DirectSum.Finsupp`, this module establishes bifunctorial naturality, finite-support coordinate expansion, braiding symmetry coherence, index-pushforward equivariance, and monoidal pentagon associativity for tensor products of external direct sums and finitely supported function spaces:

1. **Direct-sum tensor functoriality and finite-support expansion**:
- `PaperLib.TensorProduct.directSum_tmul`, `PaperLib.TensorProduct.directSum_comp_map`, `PaperLib.TensorProduct.directSum_map_apply`: naturality of `TensorProduct.directSum` under componentwise `R`-linear maps `DirectSum.lmap f` and `DirectSum.lmap g`.
- `PaperLib.TensorProduct.directSumLeft_comp_map`, `PaperLib.TensorProduct.directSumLeft_comp_rTensor`, `PaperLib.TensorProduct.directSumLeft_comp_lTensor`, and their pointwise counterparts: naturality of `TensorProduct.directSumLeft`.
- `PaperLib.TensorProduct.directSumRight_comp_map`, `PaperLib.TensorProduct.directSumRight_comp_lTensor`, and their pointwise counterparts (complementing `TensorProduct.directSumRight_comp_rTensor`): naturality of `TensorProduct.directSumRight`.
- `PaperLib.TensorProduct.directSumRight_symm_of`, `PaperLib.TensorProduct.sum_rTensor_lof_directSumLeft`, `PaperLib.TensorProduct.sum_lTensor_lof_directSumRight`: finite-support reconstruction of arbitrary tensors in `(⨁ i, M₁ i) ⊗[R] N` and `N ⊗[R] (⨁ j, M₂ j)` from their direct-sum components.
2. **Direct-sum tensor braiding coherence**:
- `PaperLib.TensorProduct.directSumRight_comp_comm`, `PaperLib.TensorProduct.directSumRight_comm_apply`: intertwining of `TensorProduct.directSumLeft` and `TensorProduct.directSumRight` along `TensorProduct.comm`.
- `PaperLib.TensorProduct.directSum_comm_apply`: coordinatewise braiding coherence of `TensorProduct.directSum` under `TensorProduct.comm`.
3. **Finitely supported tensor naturality, right-scalar expansion, and index pushforwards**:
- `PaperLib.TensorProduct.finsuppLeft_comp_map`, `PaperLib.TensorProduct.finsuppRight_comp_map`, `PaperLib.TensorProduct.finsuppRight_comp_comm` (and pointwise versions): functoriality and braiding coherence of `TensorProduct.finsuppLeft` and `TensorProduct.finsuppRight`.
- `PaperLib.TensorProduct.finsuppScalarRight_comp_rTensor`, `PaperLib.TensorProduct.finsuppScalarRight_rTensor`, `PaperLib.TensorProduct.finsuppScalarRight_rTensor_apply`, `PaperLib.TensorProduct.finsuppScalarRight_comp_comm`, `PaperLib.TensorProduct.finsuppScalarRight_comm_apply`, `PaperLib.TensorProduct.sum_tmul_single_finsuppScalarRight`: right-scalar functoriality, symmetry with `TensorProduct.finsuppScalarLeft`, and finite-support basis expansion.
- `PaperLib.TensorProduct.finsuppScalarLeft_comp_rTensor_lmapDomain`, `PaperLib.TensorProduct.finsuppScalarRight_comp_lTensor_lmapDomain` (and pointwise versions): equivariance of scalar tensor equivalences under index pushforwards `Finsupp.lmapDomain`.
4. **Binary finitely supported tensor bifunctoriality and monoidal associativity**:
- `PaperLib.finsuppTensorFinsupp_comp_map`, `PaperLib.finsuppTensorFinsupp_map_apply`, `PaperLib.finsuppTensorFinsupp_comp_map_lmapDomain`, `PaperLib.finsuppTensorFinsupp_map_lmapDomain_apply`, `PaperLib.finsuppTensorFinsupp_mapDomain_tmul`: module bifunctoriality and index-pushforward naturality of `finsuppTensorFinsupp`.
- `PaperLib.finsuppTensorFinsupp_assoc_apply`, `PaperLib.finsuppTensorFinsupp_assoc_trans`, `PaperLib.finsuppTensorFinsupp_assoc_comp`: pentagon-type monoidal associativity coherence of `finsuppTensorFinsupp` with `TensorProduct.assoc` and `Equiv.prodAssoc`.

**Main results**

- `PaperLib.TensorProduct.directSum_tmul`, `PaperLib.TensorProduct.directSum_comp_map`, `PaperLib.TensorProduct.directSum_map_apply`.
- `PaperLib.TensorProduct.directSumLeft_comp_map`, `PaperLib.TensorProduct.directSumLeft_map_apply`, `PaperLib.TensorProduct.directSumLeft_comp_rTensor`, `PaperLib.TensorProduct.directSumLeft_rTensor_apply`, `PaperLib.TensorProduct.directSumLeft_comp_lTensor`, `PaperLib.TensorProduct.directSumLeft_lTensor_apply`.
- `PaperLib.TensorProduct.directSumRight_comp_map`, `PaperLib.TensorProduct.directSumRight_map_apply`, `PaperLib.TensorProduct.directSumRight_comp_lTensor`, `PaperLib.TensorProduct.directSumRight_lTensor_apply`, `PaperLib.TensorProduct.directSumRight_rTensor_apply`, `PaperLib.TensorProduct.directSumRight_symm_of`.
- `PaperLib.TensorProduct.sum_rTensor_lof_directSumLeft`, `PaperLib.TensorProduct.sum_lTensor_lof_directSumRight`.
- `PaperLib.TensorProduct.directSumRight_comp_comm`, `PaperLib.TensorProduct.directSumRight_comm_apply`, `PaperLib.TensorProduct.directSum_comm_apply`.
- `PaperLib.TensorProduct.finsuppLeft_comp_map`, `PaperLib.TensorProduct.finsuppLeft_map_apply`, `PaperLib.TensorProduct.finsuppRight_comp_map`, `PaperLib.TensorProduct.finsuppRight_map_apply`, `PaperLib.TensorProduct.finsuppRight_comp_comm`, `PaperLib.TensorProduct.finsuppRight_comm_apply`.
- `PaperLib.TensorProduct.finsuppScalarRight_comp_rTensor`, `PaperLib.TensorProduct.finsuppScalarRight_rTensor`, `PaperLib.TensorProduct.finsuppScalarRight_rTensor_apply`, `PaperLib.TensorProduct.finsuppScalarRight_comp_comm`, `PaperLib.TensorProduct.finsuppScalarRight_comm_apply`, `PaperLib.TensorProduct.sum_tmul_single_finsuppScalarRight`.
- `PaperLib.TensorProduct.finsuppScalarLeft_comp_rTensor_lmapDomain`, `PaperLib.TensorProduct.finsuppScalarLeft_rTensor_lmapDomain_apply`, `PaperLib.TensorProduct.finsuppScalarRight_comp_lTensor_lmapDomain`, `PaperLib.TensorProduct.finsuppScalarRight_lTensor_lmapDomain_apply`.
- `PaperLib.finsuppTensorFinsupp_comp_map`, `PaperLib.finsuppTensorFinsupp_map_apply`, `PaperLib.finsuppTensorFinsupp_comp_map_lmapDomain`, `PaperLib.finsuppTensorFinsupp_map_lmapDomain_apply`, `PaperLib.finsuppTensorFinsupp_mapDomain_tmul`.
- `PaperLib.finsuppTensorFinsupp_assoc_apply`, `PaperLib.finsuppTensorFinsupp_assoc_trans`, `PaperLib.finsuppTensorFinsupp_assoc_comp`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Scalar Restriction, Flatness-Free Base Change, and Componentwise Product Correspondences

`PaperLib.LinearAlgebra.DirectSum.GradedCorrespondence.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/DirectSum/GradedCorrespondence/BaseChange.lean) · 39 public theorems · 7 definitions · 662 lines

This module develops scalar functors and componentwise binary products for graded correspondences:

1. **Componentwise product decompositions (`PaperLib.DirectSum.Decomposition.prod`)**: internal direct-sum decomposition of `U₁ × U₂` into `(𝒰₁ i).prod (𝒰₂ i)` over an arbitrary index type `ι`.
2. **Scalar restriction of total lifts, total transfers, and correspondence morphisms**: compatibility of `TauCeti.GradedCorrespondence.restrictScalars` with `liftLeftTotal` and `totalTransfer`, together with functorial scalar restriction `PaperLib.GradedCorrespondence.Hom.restrictScalars` of correspondence morphisms.
3. **Flatness-free scalar extension (`PaperLib.GradedCorrespondence.baseChange`)**: over any commutative semiring `R` and arbitrary commutative `R`-algebra `S` (without flatness), extending total lifts along `S ⊗[R] -` defines a base-changed graded correspondence `baseChange C S` commuting with `liftLeftTotal`, `totalTransfer`, and pure-tensor piece transfers, with a canonical scalar-extension morphism `PaperLib.GradedCorrespondence.toBaseChangeHom` from `C` to `(baseChange C S).restrictScalars R`.
4. **Componentwise product correspondences (`PaperLib.GradedCorrespondence.prod`)**: binary products of graded correspondences over shared degree types and admissible sets, coordinate projection morphisms `fstHom` and `sndHom`, and componentwise formulas for `liftLeftTotal`, `totalTransfer`, and homogeneous piece transfers.

**Main definitions**

- `PaperLib.DirectSum.Decomposition.prod`: componentwise internal direct-sum decomposition of `U₁ × U₂` into `(𝒰₁ i).prod (𝒰₂ i)` over an arbitrary index type `ι`.
- `PaperLib.GradedCorrespondence.Hom.restrictScalars`: scalar restriction of correspondence morphisms along a compatible scalar tower.
- `PaperLib.GradedCorrespondence.baseChange`, `PaperLib.GradedCorrespondence.toBaseChangeHom`: flatness-free scalar extension `S ⊗[R] -` of a graded correspondence and the canonical scalar-extension morphism `C → (baseChange C S).restrictScalars R`.
- `PaperLib.GradedCorrespondence.prod`, `PaperLib.GradedCorrespondence.fstHom`, `PaperLib.GradedCorrespondence.sndHom`: componentwise product correspondences and coordinate projection morphisms.

**Main results**

- `PaperLib.DirectSum.coe_decompose_prod`, `PaperLib.DirectSum.decompose_prod_apply`: coordinate formulas for homogeneous projections in the componentwise product decomposition.
- `PaperLib.GradedCorrespondence.restrictScalars_liftLeftTotal`, `PaperLib.GradedCorrespondence.restrictScalars_totalTransfer`, `PaperLib.GradedCorrespondence.Hom.restrictScalars_id`, `PaperLib.GradedCorrespondence.Hom.restrictScalars_comp`: compatibility of scalar restriction with total lifts, total transfers, identity morphisms, and composition.
- `PaperLib.GradedCorrespondence.baseChange_liftLeftTotal`, `PaperLib.GradedCorrespondence.baseChange_totalTransfer`, `PaperLib.GradedCorrespondence.baseChange_transfer_toBaseChange_tmul`: compatibility of flatness-free base change with total lifts, total transfers, and pure-tensor piece transfers.
- `PaperLib.GradedCorrespondence.prod_liftLeftTotal`, `PaperLib.GradedCorrespondence.prod_totalTransfer`, `PaperLib.GradedCorrespondence.coe_prod_transfer_apply`, `PaperLib.GradedCorrespondence.prod_transfer_apply`: total lift, total transfer, and homogeneous piece transfer formulas for product correspondences.
- `PaperLib.GradedCorrespondence.exists_nontrivial_prod_decomposition_int`, `PaperLib.GradedCorrespondence.exists_nontrivial_prod_and_baseChange_totalTransfer_int`: nontrivial `ℤ`-module existence results exercising `Decomposition.prod`, `prod`, `baseChange`, and `restrictScalars`.

**Literature-linked results**

- *theorem, close match* — Compatibility of scalar restriction, flatness-free scalar extension, and binary products with symmetry, total lifts, and homogeneous piece/total transfers. (5 declarations; Bourbaki 1998; Năstăsescu & Van Oystaeyen 2004)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Admissible Truncations, Total Lift Kernels, Joint Injectivity, and Fiber-Product Composition

`PaperLib.LinearAlgebra.DirectSum.GradedCorrespondence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/DirectSum/GradedCorrespondence/Basic.lean) · 114 public theorems · 8 definitions · 1,140 lines

For a module `U` over a semiring `R` with submodule family `𝒰 : ι → Submodule R U` and admissible set `I : Set ι`, `PaperLib.DirectSum.admissibleSubmodule 𝒰 I = ⨆ i ∈ I, 𝒰 i` collects sums of admissible pieces. Under `DirectSum.Decomposition 𝒰`, extending `(𝒰 i).subtype` on `I` and `0` outside `I` defines the idempotent *admissible truncation projection* `PaperLib.DirectSum.admissibleProj 𝒰 I : U →ₗ[R] U` whose semiring-level range is `PaperLib.DirectSum.admissibleSubmodule 𝒰 I` and whose kernel is `PaperLib.DirectSum.admissibleSubmodule 𝒰 Iᶜ`.

**Main definitions**

- `PaperLib.DirectSum.admissibleSubmodule`, `PaperLib.DirectSum.admissibleProj`: the `I`-admissible submodule supremum and idempotent `R`-linear truncation projection on an internally decomposed module.
- `PaperLib.GradedCorrespondence.liftRightTotal`, `PaperLib.GradedCorrespondence.monoAdmissible`: total right lift extending admissible right sections by zero, and restriction of admissible sets.
- `PaperLib.GradedCorrespondence.IsJointlyInjective`, `PaperLib.GradedCorrespondence.totalTransferLinearEquiv`: joint injectivity of the paired span map `(C.left, C.right)` and bundled linear isomorphism for full-admissibility correspondences with injective legs.
- `PaperLib.GradedCorrespondence.pullbackMiddle`, `PaperLib.GradedCorrespondence.pullbackComp`: fiber-product middle submodule and composite correspondence along an internally decomposed intermediate module.

**Main results**

- `PaperLib.DirectSum.decompose_admissibleProj`, `PaperLib.DirectSum.admissibleProj_idem`, `PaperLib.DirectSum.range_admissibleProj`, `PaperLib.DirectSum.ker_admissibleProj`, `PaperLib.DirectSum.mem_admissibleSubmodule_iff`, `PaperLib.DirectSum.admissibleProj_eq_self_iff`: semiring-level component, idempotence, image, kernel, fixed-point, and support characterizations of `admissibleProj`.
- `PaperLib.GradedCorrespondence.left_comp_liftLeftTotal`, `PaperLib.GradedCorrespondence.ker_liftLeftTotal`, `PaperLib.GradedCorrespondence.injective_liftLeftTotal_iff`, `PaperLib.GradedCorrespondence.left_comp_liftLeftTotal_univ`, `PaperLib.GradedCorrespondence.right_comp_liftRightTotal_univ`: truncation, kernel, and exact injectivity criteria for total lifts.
- `PaperLib.GradedCorrespondence.isJointlyInjective_symm_iff`, `PaperLib.GradedCorrespondence.isJointlyInjective_iff_ker_inf_eq_bot`, `PaperLib.GradedCorrespondence.eq_liftLeft_of_injective_left`, `PaperLib.GradedCorrespondence.symm_totalTransfer_comp_totalTransfer`, `PaperLib.GradedCorrespondence.exists_isJointlyInjective_trivialGrading_int`, `PaperLib.GradedCorrespondence.exists_not_isJointlyInjective_trivialGrading_int`: symmetry, ring-level kernel-intersection criterion, section uniqueness, round-trip transfer identities, and nontrivial `ℤ`-module witnesses.
- `PaperLib.GradedCorrespondence.pullbackComp_totalTransfer`, `PaperLib.GradedCorrespondence.symm_pullbackComp_totalTransfer`, `PaperLib.GradedCorrespondence.pullbackComp_transfer_eq_sum`, `PaperLib.GradedCorrespondence.pullbackComp_transfer_apply`: functoriality of total transfers and Chapman–Kolmogorov transfer expansion under fiber-product composition.

**Literature-linked results**

- *theorem, close match* — Range and kernel of degree-subset truncation projections, kernel and joint-injectivity characterizations of total lifts, and total/Chapman–Kolmogorov piece transfer formulas for fiber-product correspondence composition. (6 declarations; Năstăsescu & Van Oystaeyen 2004; Bourbaki 1998)

**Sources**: [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Facchini 1998](https://doi.org/10.1007/978-3-0348-0303-8), *Module Theory: Endomorphism rings and direct sum decompositions in some classes of modules*


### Equivalences of Graded Correspondences and Bijective-Leg Graph Classification

`PaperLib.LinearAlgebra.DirectSum.GradedCorrespondence.Equiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/DirectSum/GradedCorrespondence/Equiv.lean) · 71 public theorems · 12 definitions · 926 lines

This module develops bundled equivalences of graded correspondences over bijections of degree types, proves automatic reflection of homogeneous membership on internally decomposed modules and automatic inverse lift compatibility, establishes groupoid and leg-reversal operations together with intertwining of total lifts, total transfers, and homogeneous piece transfers, and classifies graph correspondences up to chamber-identity equivalence by bijectivity of both span legs. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.GradedCorrespondence.Equiv`, `PaperLib.GradedCorrespondence.Equiv.ofDecomposition`: equivalences of graded correspondences over degree bijections `(σ, τ)` and their constructor on internally decomposed modules from one-way homogeneous piece preservation.
- `PaperLib.GradedCorrespondence.Equiv.toHom`, `PaperLib.GradedCorrespondence.Equiv.refl`, `PaperLib.GradedCorrespondence.Equiv.symm`, `PaperLib.GradedCorrespondence.Equiv.trans`, `PaperLib.GradedCorrespondence.Equiv.symmCorresp`: underlying morphism, groupoid operations with automatic inverse lift compatibility, and leg reversal.
- `PaperLib.GradedCorrespondence.Equiv.leftPieceEquiv`, `PaperLib.GradedCorrespondence.Equiv.rightPieceEquiv`: induced linear equivalences on individual left and right homogeneous pieces.
- `PaperLib.GradedCorrespondence.graphSymmEquiv`, `PaperLib.GradedCorrespondence.equivGraphOfBijective`: canonical equivalence between `(graph 𝒰 𝒱 ψ).symm` and `graph 𝒱 𝒰 ψ.symm`, and canonical graph equivalence for any full-admissibility correspondence with bijective legs.

**Main results**

- `PaperLib.DirectSum.mem_map_equiv_iff_of_decomposition`: automatic reflection of homogeneous membership under a linear equivalence mapping summands along a bijection of degree types.
- `PaperLib.GradedCorrespondence.Equiv.symm_toHom_comp_toHom`, `PaperLib.GradedCorrespondence.Equiv.toHom_comp_symm_toHom`, `PaperLib.GradedCorrespondence.Equiv.injective_prod_iff`: groupoid cancellation of underlying morphisms and invariance of joint injectivity.
- `PaperLib.GradedCorrespondence.Equiv.middle_comp_liftLeftTotal`, `PaperLib.GradedCorrespondence.Equiv.right_comp_totalTransfer`, `PaperLib.GradedCorrespondence.Equiv.rightPieceEquiv_comp_transfer`: intertwining of total lifts, total transfers, and homogeneous piece transfers.
- `PaperLib.GradedCorrespondence.graph_symm_liftLeftTotal`, `PaperLib.GradedCorrespondence.graph_symm_totalTransfer`, `PaperLib.GradedCorrespondence.exists_equiv_graph_iff_bijective`: total lift/transfer formulas for reversed graph correspondences and exact bijective-leg characterization of graph correspondences.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Path Functoriality, Admissible Degree Histories, Path Transfers, and Regrading Support

`PaperLib.LinearAlgebra.DirectSum.GradedCorrespondence.History` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/DirectSum/GradedCorrespondence/History.lean) · 31 public theorems · 8 definitions · 968 lines

This module develops the multi-step quiver calculus of graded correspondences, bridging vertexwise selected path functors (`TauCeti.GradedCorrespondence.transferFunctor`), zero-extended total transfer histories (`Quiver.Path.homogeneousHistory`), general piece-to-piece path transfers along arbitrary arrowwise admissible degree trajectories, and history-support invariance under regrading:

1. **Step recursion, concatenation, and coherence of `transferFunctor` and `transferNatTrans`**: explicit linear-map recursion on `Quiver.Path.nil`, `Quiver.Path.cons`, and `Quiver.Path.comp`, pointwise path naturality of `transferNatTrans`, and identity/composition coherence laws.
2. **Arrowwise admissible degree histories (`PaperLib.GradedCorrespondence.IsAdmissibleDegreeHistory`) and general piece-to-piece path transfers (`PaperLib.GradedCorrespondence.pathTransfer`)**: unlike `transferFunctor` (which fixes a single degree `s q` at every vertex `q` and therefore cannot assign distinct degrees at repeated visits to `q`), `pathTransfer` propagates homogeneous elements along any trajectory `d : p.Degrees ι` whose intermediate degree before each arrow `e` belongs to `I e`.
3. **Exact comparison with `homogeneousHistory`, concatenation factorization, and vanishing outside admissible trajectories**: `pathTransfer` embeds into `M b` as `p.homogeneousHistory T ℳ d` restricted to `ℳ a i₀`, composes along `Quiver.Path.degreesComp`, recovers `transferFunctor` on `p.degreesOfVertices s`, and forces `p.homogeneousHistory T ℳ d x = 0` whenever `d` violates arrowwise admissibility, so every `d ∈ p.historySupport T ℳ x` is arrowwise admissible.
4. **General regrading of arbitrary admissible histories and mixed-input support bijection**: correspondence morphisms with injective target degree maps intertwine `pathTransfer` and `homogeneousHistory` along all arrowwise admissible trajectories without requiring reflection of admissibility; when admissibility is also reflected, `historySupport` on mixed inputs maps into (and, under terminal injectivity, onto) the `Degrees.map` image, complemented by an explicit two-step branching and truncation witness on `⨁ _ : Bool, ℤ` over `Fin 3`.

**Main definitions**

- `PaperLib.GradedCorrespondence.IsAdmissibleDegreeHistory`, `PaperLib.GradedCorrespondence.pathTransfer`: arrowwise admissibility of path degree trajectories and general piece-to-piece path transfers.

**Main results**

- `PaperLib.GradedCorrespondence.transferFunctor_map_nil_hom`, `PaperLib.GradedCorrespondence.transferFunctor_map_cons_hom`, `PaperLib.GradedCorrespondence.transferFunctor_map_comp_hom`, `PaperLib.GradedCorrespondence.transferNatTrans_naturality_hom`, `PaperLib.GradedCorrespondence.transferNatTrans_id`, `PaperLib.GradedCorrespondence.transferNatTrans_comp`: step, concatenation, and functoriality laws for `transferFunctor` and `transferNatTrans`.
- `PaperLib.GradedCorrespondence.isAdmissibleDegreeHistory_comp_iff`, `PaperLib.GradedCorrespondence.pathTransfer_comp`, `PaperLib.GradedCorrespondence.subtype_comp_pathTransfer`, `PaperLib.GradedCorrespondence.pathTransfer_degreesOfVertices`, `PaperLib.GradedCorrespondence.homogeneousHistory_totalTransfer_eq_zero_of_not_admissible`, `PaperLib.GradedCorrespondence.isAdmissibleDegreeHistory_of_mem_historySupport`, `PaperLib.GradedCorrespondence.composeLinear_totalTransfer_eq_sum_pathTransfer`: concatenation equivalences, comparison with `homogeneousHistory`, vanishing outside admissible histories, and admissible path expansion.
- `PaperLib.GradedCorrespondence.IsAdmissibleDegreeHistory.map`, `PaperLib.GradedCorrespondence.restrict_comp_pathTransfer`, `PaperLib.GradedCorrespondence.map_homogeneousHistory_totalTransfer_of_isAdmissibleDegreeHistory`, `PaperLib.GradedCorrespondence.homogeneousHistory_totalTransfer_eq_zero_iff_of_isAdmissible`, `PaperLib.GradedCorrespondence.homogeneousHistory_totalTransfer_intertwine_of_reflects`, `PaperLib.GradedCorrespondence.historySupport_totalTransfer_reindex_subset`, `PaperLib.GradedCorrespondence.historySupport_totalTransfer_reindex_of_injective`, `PaperLib.GradedCorrespondence.exists_branching_truncation_historySupport_fin_three`: general regrading intertwining, mixed-input support invariance, and multi-step branching/truncation witnesses.

**Literature-linked results**

- *theorem, close match* — Path-concatenation functoriality of piece-to-piece transfers, vanishing outside arrowwise admissible degree trajectories, path-sum expansion of multi-step total transfers, and regrading invariance of history support. (4 declarations; Năstăsescu & Van Oystaeyen 2004; Bourbaki 1998)

**Sources**: [Năstăsescu & Van Oystaeyen 2004](https://doi.org/10.1007/b94904), *Methods of Graded Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Multiplicative, Unital, and Module-Action Graded Correspondences

`PaperLib.LinearAlgebra.DirectSum.GradedCorrespondence.Multiplication` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/DirectSum/GradedCorrespondence/Multiplication.lean) · 55 public theorems · 11 definitions · 958 lines

This module extends `TauCeti.LinearAlgebra.GradedCorrespondence.Multiplication` with compatibility predicates for multiplicative and unital correspondences, unit degree-zero concentration, Cauchy convolution of graded scalar actions across module correspondences, an exact necessary and sufficient criterion for `totalTransfer` to preserve multiplication on all mixed inputs, bundled ring and algebra homomorphisms in the subsemigroup-coideal regime, and a sharp counterexample on the integer Laurent group ring `AddMonoidAlgebra ℤ ℤ`:

1. **Multiplicative and unital compatibility**: `PaperLib.GradedCorrespondence.IsMulCompatible` and `PaperLib.GradedCorrespondence.IsOneCompatible` record that the right leg sends admissible left lifts of homogeneous products and of `1` to products and `1` in the target, together with middle-operation criteria, graph correspondence characterizations, and homogeneous product convolution (`PaperLib.GradedCorrespondence.IsMulCompatible.transfer_mul`).
2. **Unit degree concentration and total transfer unitality**: for a unitally compatible correspondence into a graded semiring, the homogeneous transfer of `1` equals `1` in degree `0` and `0` in all nonzero degrees (`PaperLib.GradedCorrespondence.transfer_one_apply`), while `totalTransfer 1 = 1` holds unconditionally under `IsOneCompatible` and characterizes `IsOneCompatible` when `1 ≠ 0` in the target (`PaperLib.GradedCorrespondence.totalTransfer_one_eq_one_iff`).
3. **Graded scalar-action Cauchy convolution**: for compatible algebra and module graded correspondences into internally decomposed scalar and module targets, the homogeneous transfer of `r • u` is the finite convolution of the algebra and module transfers over their actual output supports (`PaperLib.GradedCorrespondence.transfer_smul`).
4. **Exact multiplicativity criterion and bundled homomorphisms**: `PaperLib.GradedCorrespondence.map_mul_totalTransfer_iff` characterizes global multiplicativity of `totalTransfer` via admissible-pair compatibility and vanishing on mixed inadmissible-to-admissible degree sums; in the subsemigroup-coideal regime, `totalTransfer` bundles into `U →+* V` (`PaperLib.GradedCorrespondence.totalTransferRingHomOfCoideal`) and `U →ₐ[R] V` (`PaperLib.GradedCorrespondence.totalTransferAlgHomOfCoideal`), specializing to `Set.univ` and degree-zero augmentations (`{0}` under zero-sum triviality and `ℕ`-gradings).
5. **Laurent group-ring counterexample and `[Nontrivial]` witnesses**: `PaperLib.GradedCorrespondence.laurentZeroCorr` on `AddMonoidAlgebra ℤ ℤ` at admissible set `{0}` satisfies `0 ∈ {0}`, additive closure, `IsMulCompatible`, and `IsOneCompatible`, yet fails global multiplicativity of `totalTransfer` on `t * t⁻¹ = 1`; `TauCeti.GradedCorrespondence.Examples.doubleGraph` on `ℚ` provides `[Nontrivial]` negative witnesses for both `IsMulCompatible` and `IsOneCompatible`.

**Main definitions**

- `PaperLib.GradedCorrespondence.IsMulCompatible`, `PaperLib.GradedCorrespondence.IsOneCompatible`: multiplicative and unital compatibility predicates for graded correspondences.
- `PaperLib.GradedCorrespondence.totalTransferRingHomOfCoideal`, `PaperLib.GradedCorrespondence.totalTransferRingHomUniv`, `PaperLib.GradedCorrespondence.totalTransferAugmentationRingHom`, `PaperLib.GradedCorrespondence.totalTransferNatAugmentationRingHom`: bundled ring homomorphisms `U →+* V` in the subsemigroup-coideal, universal, and augmentation regimes.
- `PaperLib.GradedCorrespondence.totalTransferAlgHomOfCoideal`, `PaperLib.GradedCorrespondence.totalTransferAlgHomUniv`, `PaperLib.GradedCorrespondence.totalTransferAugmentationAlgHom`, `PaperLib.GradedCorrespondence.totalTransferNatAugmentationAlgHom`: bundled `R`-algebra homomorphisms `U →ₐ[R] V`.
- `PaperLib.GradedCorrespondence.laurentZeroCorr`: degree-zero correspondence on `AddMonoidAlgebra ℤ ℤ`.

**Main results**

- `PaperLib.GradedCorrespondence.isMulCompatible_of_middle_mul`, `PaperLib.GradedCorrespondence.isMulCompatible_graph_of_map_mul`, `PaperLib.GradedCorrespondence.IsMulCompatible.transfer_mul`: middle-multiplication criterion, graph characterization, and Cauchy convolution of homogeneous products.
- `PaperLib.GradedCorrespondence.isOneCompatible_of_middle_one`, `PaperLib.GradedCorrespondence.isOneCompatible_graph_of_map_one`, `PaperLib.GradedCorrespondence.transfer_one_apply`, `PaperLib.GradedCorrespondence.IsOneCompatible.totalTransfer_one`, `PaperLib.GradedCorrespondence.isOneCompatible_of_totalTransfer_one`, `PaperLib.GradedCorrespondence.totalTransfer_one_eq_one_iff`: unit degree concentration and total transfer unitality.
- `PaperLib.GradedCorrespondence.transfer_smul`: Cauchy convolution of graded scalar actions.
- `PaperLib.GradedCorrespondence.map_mul_totalTransfer_iff`, `PaperLib.GradedCorrespondence.IsMulCompatible.map_mul_totalTransfer_iff_vanish`, `PaperLib.GradedCorrespondence.totalTransfer_mul_of_coideal`: exact multiplicativity criteria for `totalTransfer` and sufficiency in the subsemigroup-coideal regime.
- `PaperLib.GradedCorrespondence.not_map_mul_totalTransfer_laurentZeroCorr`, `PaperLib.GradedCorrespondence.laurentZeroCorr_counterexample`, `PaperLib.GradedCorrespondence.not_isMulCompatible_doubleGraph`, `PaperLib.GradedCorrespondence.not_isOneCompatible_doubleGraph`, `PaperLib.GradedCorrespondence.exists_isMulCompatible_and_not_isMulCompatible`, `PaperLib.GradedCorrespondence.exists_isOneCompatible_and_not_isOneCompatible`: sharpness and nontriviality witnesses.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Wirtinger Operator Calculus, Scalar-Restriction Traces, and Conjugate-Linear Determinants

`PaperLib.LinearAlgebra.DirectSum.LinearPart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/DirectSum/LinearPart.lean) · 83 public theorems · 6 definitions · 994 lines

This module extends `TauCeti.LinearAlgebra.Complex.LinearPart` and `TauCeti.LinearAlgebra.Complex.Module` with the projector algebra and `ℤ/2ℤ`-graded composition calculus of real-linear Wirtinger operators, the bundled `ℂ`-linear Wirtinger equivalence on complex vector spaces carrying compatible real scalar actions, and exact scalar-restriction trace and real determinant formulas for complex-linear, conjugate-linear, and general real-linear endomorphisms.

**Main declarations**

- `PaperLib.LinearAlgebra.complexPartProdEquiv`, `PaperLib.LinearAlgebra.complexLinearPart_comp`, `PaperLib.LinearAlgebra.complexAntilinearPart_comp`: projector algebra, kernels/ranges, sign-reversal identities, direct-sum isomorphism, and graded composition calculus of Wirtinger operators.
- `PaperLib.LinearMap.toRealLinearMap`, `PaperLib.LinearMap.antilinearOfMapISmul`, `PaperLib.LinearMap.linearPartComplex`, `PaperLib.LinearMap.antilinearPartComplex`, `PaperLib.LinearMap.wirtingerEquiv`, `PaperLib.LinearMap.finrank_complex_conjLinearMap`, `PaperLib.LinearMap.finrank_real_conjLinearMap`: scalar restriction, conjugate-linear upgrade, Wirtinger equivalence, and conjugate-linear dimensions.
- `PaperLib.LinearMap.trace_restrictScalars_complex`, `PaperLib.LinearMap.trace_toRealLinearMap_eq_zero`, `PaperLib.LinearMap.trace_real_eq_two_mul_re_trace_linearPartComplex`, `PaperLib.LinearMap.det_toRealLinearMap_of_involutive`, `PaperLib.LinearMap.det_toRealLinearMap_of_sq_eq_neg`, `PaperLib.LinearMap.det_real_coe_complex_eq_normSq_mul_det_schur`, `PaperLib.LinearMap.im_det_schur_linearPartComplex_eq_zero`, `PaperLib.LinearMap.det_real_eq_normSq_mul_re_det_schur`: unconditional real traces and real determinants.

**Literature-linked results**

- *theorem, exact match* — Bundled ℂ-linear and conjugate-linear Wirtinger projections and the isomorphism Hom_ℝ(V, W) ≃ₗ[ℂ] Hom_ℂ(V, W) × Hom_{ℂ̄}(V, W). (6 declarations; Huybrechts 2005; Wells 2008; Bourbaki 1998)
- *theorem, exact match* — Orthogonal idempotency and ℤ/2ℤ-graded composition law of Wirtinger parts, vanishing of the real trace of any conjugate-linear endomorphism, tr_ℝ(f) = 2 Re tr_ℂ(f^{1,0}), and real determinant formulas for complex/antilinear endomorphisms. (11 declarations; Huybrechts 2005; Wells 2008; Bourbaki 1998)

**Sources**: [Huybrechts 2005](https://doi.org/10.1007/b137952), *Complex Geometry: An Introduction*; [Wells 2008](https://doi.org/10.1007/978-0-387-73892-5), *Differential Analysis on Complex Manifolds*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Block Involutions, Direct-Sum Orientations, and Module Reflections

`PaperLib.LinearAlgebra.DirectSum.Orientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/DirectSum/Orientation.lean) · 30 public theorems · 4 definitions · 531 lines

This module studies how internal direct-sum decompositions $M = P \oplus Q$, block linear involutions, and module hyperplane reflections act on orientations over strictly linearly ordered commutative rings. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Submodule.complInvolution`: block $R$-linear involution across $P$ along a complementary submodule $Q$, fixing $P$ and negating $Q$.
- `PaperLib.Orientation.ofIsCompl`: ambient direct-sum orientation on $M$ induced by orientations of complementary finite free submodules $P$ and $Q$.

**Main results**

- `PaperLib.Submodule.exact_subtype_projectionOnto`: exactness of the complementary-projection sequence of a submodule.
- `PaperLib.Submodule.det_complInvolution`: determinant $(-1)^{\mathrm{rank}_R(Q)}$ of `PaperLib.Submodule.complInvolution`.
- `PaperLib.Orientation.ofIsCompl_symm`: $(-1)^{mn}$ Koszul swap law for exchanging complementary summands.
- `PaperLib.Orientation.ofIsCompl_eq_ofExact_projectionOnto`, `PaperLib.Orientation.ofIsCompl_eq_ofExact_mkQ`: compatibility with `Orientation.ofExact` along projections and quotients.
- `PaperLib.Orientation.map_complInvolution`, `PaperLib.Orientation.map_complInvolution_eq_self_iff_even`, `PaperLib.Orientation.map_complInvolution_eq_neg_iff_odd`: block involution orientation parity.
- `PaperLib.Orientation.map_reflection`, `PaperLib.Orientation.map_list_prod_reflection`, `PaperLib.Orientation.map_list_prod_reflection_eq_self_iff_even`, `PaperLib.Orientation.map_list_prod_reflection_eq_neg_iff_odd`: orientation reversal by `Module.reflection` and parity of reflection products.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


