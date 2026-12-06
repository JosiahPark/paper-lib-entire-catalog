# Exterior Algebra

Area `PaperLib.LinearAlgebra.ExteriorAlgebra` of DeepMind's PaperLib: 19 modules, 903 public theorems, 150 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Berezin` | 67 | Berezin Integration, Grassmann Cycle Identities, and Determinant Formulas |
| `EulerDerivation` | 45 | Graded Supercommutativity, Multivector Contraction, and the Intrinsic Exterior Euler Operator |
| `FilteredFreeness` | 28 | Filtered Freeness, Exact Sequences, and Graded Amplitude Bounds for Exterior Algebras |
| `GenericInitial` | 52 | Generic Initial Submodules of Graded Free Exterior Modules |
| `GradedFrobenius` | 75 | Frobenius Property, Socle, Graded Degree Bounds, and Koszul Hom-Actions for Exterior Algebras |
| `HodgeStar/Algebra` | 20 | Full-Algebra Hodge Star Automorphism and Rank-2 Lorentzian/Euclidean Witnesses |
| `HodgeStar/BilinearExtension` | 28 | Induced Bilinear Forms, Creation–Contraction Adjointness, and Lagrange–Pythagoras Identities |
| `HodgeStar/Discriminant` | 22 | Volume Discriminant and Exterior-Power Hodge Star Identities |
| `InitialSubmodule` | 53 | Graded Free Exterior Modules, Ideal-Direct-Sum Submodules, and Initial Submodules |
| `KoszulDuality` | 89 | The Koszul–de Rham Bicomplex, Characteristic-Free Homotopy, and BGG Duality |
| `KunnethIntegration` | 58 | Top-Degree Integration, Künneth Fiber Integration, and Lie-Algebra-Valued Exterior Brackets |
| `LeftInteriorProduct` | 57 | Crossing Signs, Exterior Basis Change by Transition Minors, and the Left Interior Product |
| `MonomialIdeal` | 88 | Exterior Monomial Ideals, Graded Two-Sidedness, and Exterior Face Rings |
| `Pfaffian/KoszulSign` | 67 | Canonical Koszul Signs on Finsets and Grades |
| `Pfaffian/MatrixPfaffian` | 38 | Matrix Pfaffians Over Arbitrary Commutative Rings |
| `PluckerQuadric/Basic` | 30 | `α`/`β`-Planes, the Rank-`4` Plücker Quadratic Form, and Klein Decomposability |
| `PluckerQuadric/SelfDual` | 55 | Rank-`4` Hodge Star, Self-Dual/Anti-Self-Dual Splitting, and Non-Decomposability Witnesses |
| `PluckerRecovery` | 22 | Span Wedge-Annihilation and Unconditional Plücker Subspace Recovery |
| `SymplecticLefschetz` | 9 | Characteristic-Free and Modular Hard Lefschetz on Graded Boolean Algebras |

### Berezin Integration, Grassmann Cycle Identities, and Determinant Formulas

`PaperLib.LinearAlgebra.ExteriorAlgebra.Berezin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/Berezin.lean) · 67 public theorems · 6 definitions · 1,470 lines

Flags: 1 formalization caveat

Given a commutative ring `R` and an `R`-module `V`, this module develops single-variable and paired Berezin integration on `ExteriorAlgebra R V`, Grassmann permutation and alternating-cycle sign identities, and the Berezin integral representation of matrix determinants:

1. **Single-variable Berezin integration**:
- `ExteriorAlgebra.berezinVarInt`: left interior contraction against `b.coord i` for a basis `b : Module.Basis κ R V`, together with `@[simp]` evaluation, square-zero, anticommutation, and graded Leibniz lemmas (`berezinVarInt_one`, `berezinVarInt_ι_self`, `berezinVarInt_ι_ne`, `berezinVarInt_sq`, `berezinVarInt_anticomm`, `berezinVarInt_ι_ne_mul`, `berezinVarInt_ι_mul_of_berezinVarInt_eq_zero`).
2. **Paired Grassmann generators and Berezin integration**:
- `ExteriorAlgebra.grassmannConjGen`, `ExteriorAlgebra.grassmannGen`, `ExteriorAlgebra.berezinPairStep`, `ExteriorAlgebra.commute_berezinPairStep`, and `ExteriorAlgebra.berezinPairInt`: paired Berezin integration over `κ ⊕ κ` via `Finset.univ.noncommProd (berezinPairStep b)` composed with the canonical augmentation `ExteriorAlgebra.algebraMapInv`, together with `@[simp]` evaluation lemmas on diagonal and off-diagonal Grassmann monomials.
3. **Grassmann permutation, chain, and alternating-cycle sign identities**:
- `ExteriorAlgebra.commute_grassmannGen_mul_grassmannConjGen`: centrality of degree-`2` Grassmann products in `ExteriorAlgebra R V`.
- `ExteriorAlgebra.prod_grassmannGen_mul_grassmannConjGen_perm`: sign transformation under permutations on lists and on `Finset.univ`.
- `ExteriorAlgebra.prod_blowupChain_grassmann`: Grassmann chain identity producing the sign factor `(-1) ^ (r - 1)` for `r ≥ 1`.
- `ExteriorAlgebra.prod_alternatingCycle_grassmann`: alternating-cycle identity producing the sign factor `(-1) ^ (m + 1)` for `m ≥ 1`.
4. **Berezin determinant identities**:
- `ExteriorAlgebra.berezinPairInt_prod_one_sub_eq_det`: evaluation of `berezinPairInt b (∏ i, ∏ j, (1 - A i j • (grassmannConjGen b i * grassmannGen b j)))` to `A.det` over any commutative ring `R`.
- `ExteriorAlgebra.nilpotentExp`, `ExteriorAlgebra.berezinPairInt_nilpotentExp_neg_sum_eq_det`, and `ExteriorAlgebra.berezinPairInt_exp_neg_sum_eq_det`: exponential Berezin determinant identities via truncated nilpotent exponentials over any `ℚ`-algebra `R` and via `NormedSpace.exp` over `ℂ`.

**Main declarations**

- `ExteriorAlgebra.berezinVarInt`
- `ExteriorAlgebra.grassmannConjGen`, `ExteriorAlgebra.grassmannGen`, `ExteriorAlgebra.berezinPairStep`, `ExteriorAlgebra.commute_berezinPairStep`, `ExteriorAlgebra.berezinPairInt`
- `ExteriorAlgebra.commute_grassmannGen_mul_grassmannConjGen`, `ExteriorAlgebra.prod_grassmannGen_mul_grassmannConjGen_perm`, `ExteriorAlgebra.prod_blowupChain_grassmann`, `ExteriorAlgebra.prod_alternatingCycle_grassmann`
- `ExteriorAlgebra.berezinPairInt_prod_one_sub_eq_det`, `ExteriorAlgebra.nilpotentExp`, `ExteriorAlgebra.berezinPairInt_nilpotentExp_neg_sum_eq_det`, `ExteriorAlgebra.berezinPairInt_exp_neg_sum_eq_det`

**Sources**: [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Graded Supercommutativity, Multivector Contraction, and the Intrinsic Exterior Euler Operator

`PaperLib.LinearAlgebra.ExteriorAlgebra.EulerDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/EulerDerivation.lean) · 45 public theorems · 2 definitions · 705 lines

Given a commutative ring `R` and an `R`-module `M`, this module develops the graded supercommutativity and central even-subalgebra structure of `ExteriorAlgebra R M`, the universal higher multivector interior contraction homomorphism from `ExteriorAlgebra R (Module.Dual R M)` into `Module.End R (ExteriorAlgebra R M)` together with its reversed determinant-pairing formula, and the intrinsic basis-free exterior Euler degree derivation `ExteriorAlgebra.eulerOperator` together with its creation/contraction commutator relations and finite-basis trace expansion:

1. **Strict graded supercommutativity and centrality of the even subalgebra**:
- `ExteriorAlgebra.mul_comm_of_mem_exteriorPower`: homogeneous elements `x ∈ ⋀[R]^p M` and `y ∈ ⋀[R]^q M` satisfy `x * y = (-1 : R) ^ (p * q) • (y * x)`.
- `ExteriorAlgebra.mul_self_eq_zero_of_mem_exteriorPower_odd`: over any commutative ring `R` (with no invertibility assumption on `2`), every homogeneous element `x ∈ ⋀[R]^p M` of odd degree `p` satisfies `x * x = 0`.
- `ExteriorAlgebra.commute_of_mem_exteriorPower_even`, `ExteriorAlgebra.commute_of_mem_evenOdd_zero`, `ExteriorAlgebra.even_le_center`, `ExteriorAlgebra.even_val_range_le_center`, and `ExteriorAlgebra.evenOdd_zero_le_center`: even-degree homogeneous elements and the entire even Clifford/exterior subalgebra lie in `Subalgebra.center R (ExteriorAlgebra R M)`.
2. **Higher multivector interior contraction and reversed determinant pairing**:
- `ExteriorAlgebra.contractLeftAlgHom`: the `R`-algebra homomorphism `ExteriorAlgebra R (Module.Dual R M) →ₐ[R] Module.End R (ExteriorAlgebra R M)` sending each dual generator `ι R φ` to `CliffordAlgebra.contractLeft φ`.
- `ExteriorAlgebra.contractLeftAlgHom_ιMulti_apply`, `ExteriorAlgebra.contractLeftAlgHom_mem_exteriorPower`, and `ExteriorAlgebra.contractLeftAlgHom_eq_zero_of_lt`: action of pure dual wedges by iterated interior contraction, homogeneous degree lowering from `⋀[R]^(a + b) M` into `⋀[R]^b M`, and sub-degree vanishing when `p < a`.
- `ExteriorAlgebra.contractLeftAlgHom_reverse_ιMulti_ιMulti`, `ExteriorAlgebra.contractLeftAlgHom_reverse_eq_algebraMap_pairingDual`, and `ExteriorAlgebra.algebraMapInv_contractLeftAlgHom_reverse`: contracting `ω : ⋀[R]^k M` by the reversal of `η : ⋀[R]^k (Module.Dual R M)` produces `exteriorPower.pairingDual R M k η ω • 1`, whose constant term under `ExteriorAlgebra.algebraMapInv` recovers the canonical determinant duality pairing.
3. **Intrinsic exterior Euler degree derivation and finite-basis trace expansion**:
- `ExteriorAlgebra.eulerOperator`: the basis-free `R`-linear endomorphism of `ExteriorAlgebra R M` multiplying each `q`-fold exterior product `ιMulti R q v` (and hence every homogeneous element of `⋀[R]^q M` and every exterior basis element `b.ExteriorAlgebra s`) by its degree.
- `ExteriorAlgebra.eulerOperator_ι_mul`, `ExteriorAlgebra.eulerOperator_mul`, `ExteriorAlgebra.map_eulerOperator`, `ExteriorAlgebra.involute_eulerOperator`, and `ExteriorAlgebra.reverse_eulerOperator`: the even Leibniz derivation law on `ExteriorAlgebra R M`, naturality along arbitrary `R`-linear maps, and commutation with `CliffordAlgebra.involute` and `CliffordAlgebra.reverse`.
- `ExteriorAlgebra.eulerOperator_comp_mulLeft_ι_sub`, `ExteriorAlgebra.lie_eulerOperator_mulLeft_ι`, `ExteriorAlgebra.eulerOperator_comp_contractLeft_sub`, and `ExteriorAlgebra.lie_eulerOperator_contractLeft`: commutator and Lie-bracket identities `[eulerOperator, ε(v)] = ε(v)` and `[eulerOperator, ι(φ)] = -ι(φ)` in `Module.End R (ExteriorAlgebra R M)`.
- `Module.Basis.sum_mulLeft_comp_contractLeft_coord`, `Module.Basis.sum_ι_mul_contractLeft_coord`, and `Module.Basis.sum_mulLeft_comp_contractLeft_coord_eq`: for any finite basis `b` of `M`, `∑ i, ε(b i) ∘ₗ ι(b.coord i) = ExteriorAlgebra.eulerOperator`, establishing basis independence of the creation-contraction trace.
- `ExteriorAlgebra.eulerOperator_ne_zero`, `ExteriorAlgebra.eulerOperator_ne_id`, and `ExteriorAlgebra.contractLeftAlgHom_toLinearMap_ne_zero`: concrete nontriviality witnesses on `Fin 2 → R` over any nontrivial commutative ring `R`.

**Main declarations**

- `ExteriorAlgebra.mul_comm_of_mem_exteriorPower`, `ExteriorAlgebra.mul_self_eq_zero_of_mem_exteriorPower_odd`, `ExteriorAlgebra.commute_of_mem_exteriorPower_even`, `ExteriorAlgebra.commute_of_mem_evenOdd_zero`, `ExteriorAlgebra.even_le_center`, `ExteriorAlgebra.even_val_range_le_center`, `ExteriorAlgebra.evenOdd_zero_le_center`
- `ExteriorAlgebra.contractLeftAlgHom`, `ExteriorAlgebra.contractLeftAlgHom_ιMulti_apply`, `ExteriorAlgebra.contractLeftAlgHom_mem_exteriorPower`, `ExteriorAlgebra.contractLeftAlgHom_eq_zero_of_lt`, `ExteriorAlgebra.contractLeftAlgHom_reverse_eq_algebraMap_pairingDual`, `ExteriorAlgebra.algebraMapInv_contractLeftAlgHom_reverse`
- `ExteriorAlgebra.eulerOperator`, `ExteriorAlgebra.eulerOperator_of_mem_exteriorPower`, `ExteriorAlgebra.eulerOperator_basis`, `ExteriorAlgebra.eulerOperator_ι_mul`, `ExteriorAlgebra.eulerOperator_mul`, `ExteriorAlgebra.map_eulerOperator`, `ExteriorAlgebra.involute_eulerOperator`, `ExteriorAlgebra.reverse_eulerOperator`, `ExteriorAlgebra.lie_eulerOperator_mulLeft_ι`, `ExteriorAlgebra.lie_eulerOperator_contractLeft`
- `Module.Basis.sum_mulLeft_comp_contractLeft_coord`, `Module.Basis.sum_ι_mul_contractLeft_coord`, `Module.Basis.sum_mulLeft_comp_contractLeft_coord_eq`
- `ExteriorAlgebra.eulerOperator_ne_zero`, `ExteriorAlgebra.eulerOperator_ne_id`, `ExteriorAlgebra.contractLeftAlgHom_toLinearMap_ne_zero`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*; [Eisenbud, Fløystad & Schreyer 2003](https://doi.org/10.1090/s0002-9947-03-03291-4), *Sheaf cohomology and free resolutions over exterior algebras*


### Filtered Freeness, Exact Sequences, and Graded Amplitude Bounds for Exterior Algebras

`PaperLib.LinearAlgebra.ExteriorAlgebra.FilteredFreeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/FilteredFreeness.lean) · 28 public theorems · 2 definitions · 824 lines

Projective-equals-free equivalence, direct-summand closure, 2-out-of-3 freeness in short exact sequences, finite and descending `ℤ`-filtration freeness, 3-layer filtration freeness, and basis-free graded amplitude lower bounds for nontrivial free `ExteriorAlgebra` modules. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.ExteriorAlgebra.occDegrees`: the set of occupied degrees of a `ℤ`-graded family.

**Main results**

- **Projective-injective-free equivalence and direct summands**: `PaperLib.ExteriorAlgebra.moduleFree_of_projective`, `PaperLib.ExteriorAlgebra.moduleFree_iff_projective`, `PaperLib.ExteriorAlgebra.moduleFree_iff_injective`, `PaperLib.ExteriorAlgebra.moduleFree_of_retract`, `PaperLib.ExteriorAlgebra.moduleFree_of_prod_left`, `PaperLib.ExteriorAlgebra.moduleFree_of_prod_right`, `PaperLib.ExteriorAlgebra.moduleFree_prod_iff`.
- **2-out-of-3 freeness in short exact sequences**: `PaperLib.ExteriorAlgebra.moduleFree_middle_of_exact`, `PaperLib.ExteriorAlgebra.moduleFree_left_of_exact`, `PaperLib.ExteriorAlgebra.moduleFree_right_of_exact`, `PaperLib.ExteriorAlgebra.moduleFree_of_submodule_of_quotient`, `PaperLib.ExteriorAlgebra.moduleFree_submodule_of_quotient`, `PaperLib.ExteriorAlgebra.moduleFree_quotient_of_submodule`.
- **Filtration freeness**: `PaperLib.ExteriorAlgebra.moduleFree_of_finiteFiltration`, `PaperLib.ExteriorAlgebra.moduleFree_of_intDescendingFiltration`, `PaperLib.ExteriorAlgebra.moduleFree_middle_quotient_of_threeLayerFiltration`, `PaperLib.ExteriorAlgebra.moduleFree_summand_of_threeLayerFiltration`.
- **Graded amplitude lower bounds**: `PaperLib.ExteriorAlgebra.IsNegOneGradedAction.smul_iotaMulti`, `PaperLib.ExteriorAlgebra.topBasis_smul_ne_zero_of_free`, `PaperLib.ExteriorAlgebra.exists_occ_and_sub_finrank_occ_of_free`, `PaperLib.ExteriorAlgebra.sub_ge_finrank_of_free`, `PaperLib.ExteriorAlgebra.finrank_le_max'_sub_min'_of_free`.
- **Sharpness counterexample**: `PaperLib.ExteriorAlgebra.exists_shortExact_free_not_free_int`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Herzog & Hibi 2011](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Eisenbud, Fløystad & Schreyer 2003](https://doi.org/10.1090/s0002-9947-03-03291-4), *Sheaf cohomology and free resolutions over exterior algebras*; [Aramova, Herzog & Hibi 1997](https://doi.org/10.1006/jabr.1996.6903), *Gotzmann Theorems for Exterior Algebras and Combinatorics*


### Generic Initial Submodules of Graded Free Exterior Modules

`PaperLib.LinearAlgebra.ExteriorAlgebra.GenericInitial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/GenericInitial.lean) · 52 public theorems · 15 definitions · 1,447 lines

This module develops linear changes of coordinates on exterior algebras and shifted `ℤ`-graded free exterior modules `ι → ExteriorAlgebra k V`, together with generic initial submodules `ExteriorAlgebra.genericInitialSubmodule` with respect to an exterior free-module monomial order.

**Main declarations**

- Functorial linear change of variables: `ExteriorAlgebra.linearSubst`, `ExteriorAlgebra.linearSubstEquiv`, `ExteriorAlgebra.freeLinearSubst`, `ExteriorAlgebra.freeLinearSubstEquiv`, `ExteriorAlgebra.freeLinearSubstSubmodule`, `ExteriorAlgebra.isHomogeneous_freeLinearSubstSubmodule`, `ExteriorAlgebra.finrank_submodule_piece_freeLinearSubstSubmodule`, `ExteriorAlgebra.finrank_quotientPiece_freeLinearSubstSubmodule`.
- Exterior minor formula and generic degree matrices: `ExteriorAlgebra.exteriorMinor`, `ExteriorAlgebra.repr_linearSubst_basis`, `ExteriorAlgebra.degreeMonomialIndices`, `ExteriorAlgebra.genericSubstMatrix`, `ExteriorAlgebra.genericDegreeMatrix`, `ExteriorAlgebra.greedyPivotCols`, `ExteriorAlgebra.genericPivotCols`, `ExteriorAlgebra.genericInitialSubmodule`, `ExteriorAlgebra.isMonomialSubmodule_genericInitialSubmodule`, `ExteriorAlgebra.isHomogeneous_genericInitialSubmodule`.
- Zariski-open constancy, uniqueness, and Hilbert-function invariance: `ExteriorAlgebra.exists_poly_initialSubmodule_freeLinearSubst_eq_genericInitialSubmodule`, `ExteriorAlgebra.exists_matrix_initialSubmodule_eq_genericInitialSubmodule`, `ExteriorAlgebra.genericInitialSubmodule_unique`, `ExteriorAlgebra.finrank_quotientPiece_genericInitialSubmodule_eq`, `ExteriorAlgebra.genericInitialSubmodule_witness_fin_two`.

**Sources**: [Herzog & Hibi 2011](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Aramova, Herzog & Hibi 1997](https://doi.org/10.1006/jabr.1996.6903), *Gotzmann Theorems for Exterior Algebras and Combinatorics*


### Frobenius Property, Socle, Graded Degree Bounds, and Koszul Hom-Actions for Exterior Algebras

`PaperLib.LinearAlgebra.ExteriorAlgebra.GradedFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/GradedFrobenius.lean) · 75 public theorems · 14 definitions · 1,492 lines

Frobenius structure, self-injectivity, augmentation-ideal nilpotency, socle characterization, sign-inversion automorphism, split-subalgebra freeness, degree-`-1` graded exterior module theory (socle existence, free-target degree bounds, graded-dual freeness), and the Koszul-signed `ExteriorAlgebra R B`-action on graded `ExteriorAlgebra R A`-linear homomorphisms.

**Main declarations**

- **Frobenius & self-injectivity**: `Module.Basis.isFrobeniusFunctional_topIntegral`, `ExteriorAlgebra.exists_isFrobeniusFunctional`, `ExteriorAlgebra.moduleInjective_self`, `ExteriorAlgebra.moduleInjective_of_projective`, `ExteriorAlgebra.moduleProjective_of_injective`, `ExteriorAlgebra.moduleProjective_iff_moduleInjective`.
- **Augmentation ideal, nilpotency, socle, sign-inversion & split freeness**: `ExteriorAlgebra.augIdeal`, `ExteriorAlgebra.augIdeal_eq_iSup_exteriorPower`, `ExteriorAlgebra.augIdeal_pow_eq_bot_of_card_lt`, `ExteriorAlgebra.list_prod_ι_eq_zero_of_finrank_lt`, `Module.Basis.forall_ι_mul_eq_zero_iff`, `Module.Basis.forall_augIdeal_mul_eq_zero_iff`, `ExteriorAlgebra.signAut`, `ExteriorAlgebra.signAut_of_mem_exteriorPower`, `ExteriorAlgebra.moduleFree_compHom_signAut_iff`, `ExteriorAlgebra.prodTensorLinearEquiv`, `ExteriorAlgebra.moduleFree_of_injective`.
- **Graded modules, duals, Koszul Hom-action & witnesses**: `ExteriorAlgebra.IsInDegree`, `ExteriorAlgebra.IsNegOneGradedAction`, `ExteriorAlgebra.IsHomogeneousDegreeShift`, `ExteriorAlgebra.exists_graded_socle_of_ne_zero`, `ExteriorAlgebra.degree_bound_of_nonzero_graded_hom`, `ExteriorAlgebra.gradedDualModule`, `ExteriorAlgebra.gradedDualBasis`, `ExteriorAlgebra.gradedDual_moduleFree`, `ExteriorAlgebra.gradedALinearHom`, `ExteriorAlgebra.koszulHomAction`, `ExteriorAlgebra.koszulGradedHomModule`, `ExteriorAlgebra.forall_smul_eq_iff_koszulHomAction_eq_zero`, `ExteriorAlgebra.exists_sharp_degree_bound_witness_rat_fin_two`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud, Fløystad & Schreyer 2003](https://doi.org/10.1090/s0002-9947-03-03291-4), *Sheaf cohomology and free resolutions over exterior algebras*


### Full-Algebra Hodge Star Automorphism and Rank-2 Lorentzian/Euclidean Witnesses

`PaperLib.LinearAlgebra.ExteriorAlgebra.HodgeStar.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/HodgeStar/Algebra.lean) · 20 public theorems · 4 definitions · 355 lines

This module assembles the degree-wise exterior-power Hodge star maps into the full-algebra linear automorphism `ExteriorAlgebra.hodgeStar` on `ExteriorAlgebra R M`, proves its discriminant-scaled and unit-discriminant isometry laws with respect to `B.exteriorAlgebra`, and constructs explicit Lorentzian (`Δ = -1`, `⋆² = +id`) and Euclidean (`Δ = 1`, `⋆² = -id`) witnesses on `Fin 2 → R`.

**Main declarations**

- `ExteriorAlgebra.hodgeStar`, `ExteriorAlgebra.hodgeStar_def`, `ExteriorAlgebra.hodgeStar_coe_of_le`, `ExteriorAlgebra.hodgeStar_coe_of_lt`, `ExteriorAlgebra.hodgeStar_coe`, `ExteriorAlgebra.volumeDiscriminant_mul_exteriorAlgebra_hodgeStar`, `ExteriorAlgebra.exteriorAlgebra_hodgeStar_of_volumeDiscriminant_eq_one`
- `LinearMap.BilinForm.lorentzBilinFinTwo`, `LinearMap.BilinForm.euclidBilinFinTwo`, `exteriorPower.stdVolFinTwo`, `exteriorPower.volumeDiscriminant_lorentzBilinFinTwo`, `exteriorPower.hodgeStar_hodgeStar_lorentzBilinFinTwo_one`, `exteriorPower.volumeDiscriminant_euclidBilinFinTwo`, `exteriorPower.hodgeStar_hodgeStar_euclidBilinFinTwo_one`, `exteriorPower.lorentz_ne_euclid_double_hodgeStar_int`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*


### Induced Bilinear Forms, Creation–Contraction Adjointness, and Lagrange–Pythagoras Identities

`PaperLib.LinearAlgebra.ExteriorAlgebra.HodgeStar.BilinearExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/HodgeStar/BilinearExtension.lean) · 28 public theorems · 1 definitions · 521 lines

For a commutative ring `R`, an `R`-module `M`, and `B : LinearMap.BilinForm R M`, this module constructs the orthogonal graded extension `B.exteriorAlgebra` on `ExteriorAlgebra R M`, establishes Gram determinant evaluation, flip/symmetry preservation, and finite-free bijectivity, and proves creation–contraction adjointness, the universal Lagrange decomposition, the Pythagorean quadratic identity, and the orthonormal factorial tuple-sum formula.

**Main declarations**

- `ExteriorAlgebra.ι_mul_contractLeft_add`
- `LinearMap.BilinForm.exteriorAlgebra`, `LinearMap.BilinForm.exteriorAlgebra_def`, `LinearMap.BilinForm.exteriorAlgebra_coe_same`, `LinearMap.BilinForm.exteriorAlgebra_of_mem_ne`, `LinearMap.BilinForm.exteriorPower_ιMulti_ιMulti`, `LinearMap.BilinForm.exteriorAlgebra_ιMulti_ιMulti`, `LinearMap.IsSymm.exteriorPower`, `LinearMap.IsSymm.exteriorAlgebra`, `LinearMap.BilinForm.bijective_exteriorAlgebra`
- `LinearMap.BilinForm.exteriorAlgebra_ι_mul_left`, `LinearMap.BilinForm.exteriorAlgebra_ι_mul_right`, `LinearMap.BilinForm.exteriorPower_wedgeLeft_left`, `LinearMap.BilinForm.exteriorPower_wedgeLeft_right`, `LinearMap.BilinForm.exteriorAlgebra_mul_self_eq_add_contractLeft`, `LinearMap.BilinForm.exteriorAlgebra_ιMulti_self_of_orthogonal`, `LinearMap.BilinForm.factorial_smul_exteriorPower_eq_sum_tuples`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*


### Volume Discriminant and Exterior-Power Hodge Star Identities

`PaperLib.LinearAlgebra.ExteriorAlgebra.HodgeStar.Discriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/HodgeStar/Discriminant.lean) · 22 public theorems · 1 definitions · 480 lines

For a finite free `R`-module `M` carrying a bijective bilinear form `B : LinearMap.BilinForm R M` and a top-degree volume isomorphism `vol : ⋀[R]^(Module.finrank R M) M ≃ₗ[R] R`, this module defines the volume discriminant `exteriorPower.volumeDiscriminant B vol`, proves its invertibility, and establishes characteristic-free discriminant Hodge star identities on exterior powers: contraction–Hodge intertwining, the double Hodge star law, scaled isometry, complementary wedge formulas, unit-discriminant specializations, and adjoint contraction via the Hodge star.

**Main declarations**

- `exteriorPower.volumeDiscriminant`, `exteriorPower.volumeDiscriminant_def`, `exteriorPower.exteriorAlgebra_vol_symm_one`
- `exteriorPower.exteriorPower_hodgeStar_apply`, `exteriorPower.volumeDiscriminant_mul_vol_hodgeStar_one`, `exteriorPower.isUnit_volumeDiscriminant`, `exteriorPower.volumeDiscriminant_smul_hodgeStar_one`, `exteriorPower.inv_unit_volumeDiscriminant_smul_vol_symm_one`, `exteriorPower.hodgeStar_top`
- `exteriorPower.koszulDifferential_hodgeStar`, `exteriorPower.contractLeft_hodgeStar`, `exteriorPower.contractLeft_hodgeStar_wedge`
- `exteriorPower.volumeDiscriminant_smul_hodgeStar_hodgeStar`, `exteriorPower.volumeDiscriminant_mul_exteriorPower_hodgeStar`, `exteriorPower.volumeDiscriminant_smul_coe_mul_hodgeStar`, `exteriorPower.volumeDiscriminant_smul_wedge_hodgeStar`
- `exteriorPower.hodgeStar_hodgeStar_of_volumeDiscriminant_eq_one`, `exteriorPower.exteriorPower_hodgeStar_of_volumeDiscriminant_eq_one`, `exteriorPower.coe_mul_hodgeStar_of_volumeDiscriminant_eq_one`
- `exteriorPower.koszulDifferential_eq_volumeDiscriminant_smul`, `exteriorPower.contractLeft_eq_volumeDiscriminant_smul`, `exteriorPower.inv_unit_volumeDiscriminant_smul_koszulDifferential_eq`, `exteriorPower.inv_unit_volumeDiscriminant_smul_contractLeft_eq`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Graded Free Exterior Modules, Ideal-Direct-Sum Submodules, and Initial Submodules

`PaperLib.LinearAlgebra.ExteriorAlgebra.InitialSubmodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/InitialSubmodule.lean) · 53 public theorems · 17 definitions · 1,481 lines

This module develops `ℤ`-graded free exterior modules `ι → ExteriorAlgebra R V` with shift tuple `d : ι → ℤ`, ideal-direct-sum submodules (`ids-modules`) and exterior monomial submodules, well-founded exterior free-module monomial orders (`pot`, `top`, and slot restriction), initial submodules `initialSubmodule`, Hilbert-function invariance, and componentwise splitting on `ids-modules`.

**Main declarations**

- `ExteriorAlgebra.freeGrading`, `ExteriorAlgebra.freeBasis`, `ExteriorAlgebra.finrank_freeGrading_piece`, `ExteriorAlgebra.finrank_quotient_piece_add_finrank_submodule_piece`
- `ExteriorAlgebra.directSumSubmodule`, `ExteriorAlgebra.slotIdeal`, `ExteriorAlgebra.IsIdealDirectSum`, `ExteriorAlgebra.IsMonomialSubmodule`, `ExteriorAlgebra.isIdealDirectSum_iff_forall_single_mem`, `ExteriorAlgebra.isMonomialSubmodule_iff_exists_span`, `ExteriorAlgebra.finrank_quotientPiece_directSumSubmodule`
- `ExteriorAlgebra.ExteriorFreeMonomialOrder`, `ExteriorAlgebra.ExteriorFreeMonomialOrder.pot`, `ExteriorAlgebra.ExteriorFreeMonomialOrder.top`, `ExteriorAlgebra.leadingMonomial`, `ExteriorAlgebra.initialSubmodule`, `ExteriorAlgebra.initialIdeal`, `ExteriorAlgebra.finrank_submodule_piece_initialSubmodule_eq`, `ExteriorAlgebra.finrank_quotientPiece_initialSubmodule_eq`, `ExteriorAlgebra.initialSubmodule_eq_directSumSubmodule_of_isIdealDirectSum`, `ExteriorAlgebra.finrank_quotientPiece_initialIdeal_eq`
- `ExteriorAlgebra.exists_isHomogeneous_not_isIdealDirectSum_initialSubmodule`, `ExteriorAlgebra.exists_isIdealDirectSum_not_isMonomialSubmodule_initialSubmodule`

**Sources**: [Herzog & Hibi 2011](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Aramova, Herzog & Hibi 1997](https://doi.org/10.1006/jabr.1996.6903), *Gotzmann Theorems for Exterior Algebras and Combinatorics*


### The Koszul–de Rham Bicomplex, Characteristic-Free Homotopy, and BGG Duality

`PaperLib.LinearAlgebra.ExteriorAlgebra.KoszulDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/KoszulDuality.lean) · 89 public theorems · 22 definitions · 1,327 lines

For a finite basis `b : Module.Basis κ R M` over a commutative ring `R`, this module develops the Koszul–de Rham bicomplex on `MvPolynomial κ R ⊗[R] ExteriorAlgebra R M`, the Cartan–Euler homotopy identity, a characteristic-free telescoping contracting homotopy for positive-degree Koszul acyclicity, and Bernstein–Gelfand–Gelfand (BGG) duality on `SymmetricAlgebra R V`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.MvPolynomial.eulerOperator`, `PaperLib.MvPolynomial.killVar`, `PaperLib.MvPolynomial.divVar`: polynomial Euler operator, coordinate killing endomorphism, and coordinate monomial division.
- `PaperLib.Module.Basis.koszulBoundary`, `PaperLib.Module.Basis.deRhamDifferential`, `PaperLib.Module.Basis.koszulTotalEuler`, `PaperLib.Module.Basis.koszulBidegreeSubmodule`, `PaperLib.Module.Basis.koszulTotalDegreeSubmodule`: differentials, total Euler operator, and bihomogeneous/total-degree submodules of the Koszul–de Rham bicomplex.
- `PaperLib.Module.Basis.exteriorCoordProj`, `PaperLib.Module.Basis.koszulCoordProj`, `PaperLib.Module.Basis.koszulStepHomotopy`, `PaperLib.Module.Basis.koszulListProj`, `PaperLib.Module.Basis.koszulListHomotopy`, `PaperLib.ExteriorAlgebra.koszulAugProj`, `PaperLib.Module.Basis.koszulHomotopy`: telescoping deformation retraction onto the augmentation component.
- `PaperLib.ExteriorAlgebra.koszulFinTwoCycle`: explicit nonzero degree-`2` Koszul cycle on `Fin 2 → R`.
- `PaperLib.Module.Basis.bggLeftDifferential`, `PaperLib.Module.Basis.bggRightDifferential`, `PaperLib.SymmetricAlgebra.tensorHomEquiv`, `PaperLib.Module.Basis.bggKoszulEquiv`: BGG differentials, tensor-Hom adjunction, and Koszul comparison isomorphism.

**Main results**

- `PaperLib.MvPolynomial.eulerOperator_of_mem_homogeneousSubmodule`: Euler's homogeneous polynomial identity.
- `PaperLib.Module.Basis.koszulBoundary_comp_koszulBoundary`, `PaperLib.Module.Basis.deRhamDifferential_comp_deRhamDifferential`, `PaperLib.Module.Basis.koszulBoundary_comp_deRhamDifferential_add`: square-zero laws and the Cartan–Euler homotopy identity.
- `PaperLib.Module.Basis.koszulBoundary_comp_koszulHomotopy_add`, `PaperLib.Module.Basis.koszulBoundary_koszulHomotopy_of_cycle`: characteristic-free contracting homotopy and positive-degree Koszul acyclicity.
- `PaperLib.Module.Basis.bggLeftDifferential_comp_self`, `PaperLib.Module.Basis.bggRightDifferential_comp_self`, `PaperLib.Module.Basis.tensorHomEquiv_comp_bggLeftDifferential`, `PaperLib.Module.Basis.bggKoszulEquiv_comp_bggLeftDifferential`: square-zero BGG differentials, adjunction intertwining, and Koszul comparison.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud, Fløystad & Schreyer 2003](https://doi.org/10.1090/s0002-9947-03-03291-4), *Sheaf cohomology and free resolutions over exterior algebras*; [Bernstein, Gelfand & Gelfand 1978](https://doi.org/10.1007/bf01681435), *Algebraic bundles over Pn and problems of linear algebra*


### Top-Degree Integration, Künneth Fiber Integration, and Lie-Algebra-Valued Exterior Brackets

`PaperLib.LinearAlgebra.ExteriorAlgebra.KunnethIntegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/KunnethIntegration.lean) · 58 public theorems · 10 definitions · 894 lines

Given a commutative ring `R`, `R`-modules `M` and `N`, and an `R`-Lie algebra `L`, this module develops degree-trace pairs and the alternating exterior Euler characteristic, top-degree volume integration along finite linearly ordered bases together with determinant scaling and Poincaré unimodularity, Künneth fiber integration across `ExteriorAlgebra.prodEquivTensor` together with push-pull projection and tuple translation/difference formulas, and the graded Lie superalgebra bracket on `ExteriorAlgebra R M ⊗[R] L`:

1. **Degree-trace pairs and alternating exterior Euler characteristic**:
- `LinearMap.IsDegreeTracePair`, `LinearMap.IsDegreeTracePair.nsmul_eq_zero_of_mem_ker`, `LinearMap.IsDegreeTracePair.ker_nsmul_eq_zero`, `LinearMap.IsDegreeTracePair.injective_of_nsmul_eq_zero`, `LinearMap.IsDegreeTracePair.comp`, `LinearMap.IsDegreeTracePair.comp_mul_comm`, `LinearMap.isDegreeTracePair_algebraMap_trace`, and `ExteriorAlgebra.alternating_sum_finrank_exteriorPower`.
2. **Top-degree integration, determinant scaling, and Poincaré unimodularity**:
- `Module.Basis.topIntegral`, `Module.Basis.topIntegral_basis_univ`, `Module.Basis.topIntegral_eq_zero_of_mem_exteriorPower_ne`, `Module.Basis.topIntegral_map`, `Module.Basis.topIntegral_basis_mul_compl_sq`, and `Module.Basis.topIntegral_basis_mul_eq_zero_of_ne_compl`.
3. **Künneth fiber integration and tuple translation/difference formulas**:
- `ExteriorAlgebra.gradedFiberIntegral`, `ExteriorAlgebra.prodFiberIntegral`, `ExteriorAlgebra.prodFiberIntegral_map_inl_mul_map_inr`, `ExteriorAlgebra.firstCoordIncl`, `ExteriorAlgebra.zeroSumDiffIncl`, `ExteriorAlgebra.sumTailEquiv`, `ExteriorAlgebra.prodFiberIntegral_map_sumTailEquiv_mul`, and `ExteriorAlgebra.prodFiberIntegral_topIntegral_map_sumTailEquiv_eq_zero_of_lt`.
4. **Lie-algebra-valued exterior forms and graded Lie superalgebra identities**:
- `ExteriorAlgebra.lieHomogeneousSubmodule`, `ExteriorAlgebra.lieBracket`, `ExteriorAlgebra.lieBracket_mem_lieHomogeneousSubmodule`, `ExteriorAlgebra.lieBracket_comm_of_mem_lieHomogeneousSubmodule`, `ExteriorAlgebra.two_nsmul_lieBracket_self_eq_zero_of_even`, `ExteriorAlgebra.lieBracket_self_eq_zero_of_even`, `ExteriorAlgebra.lieBracket_super_jacobi`, `ExteriorAlgebra.lieBracket_sum_ι_tmul_self`, `ExteriorAlgebra.lieBracket_eq_zero_of_isLieAbelian`, `ExteriorAlgebra.sl2MaurerCartanForm`, `ExteriorAlgebra.lieBracket_sl2MaurerCartanForm_self_ne_zero`, and `ExteriorAlgebra.lieBracket_sl2MaurerCartanForm_int_ne_zero`.

**Main declarations**

- `LinearMap.IsDegreeTracePair`, `LinearMap.IsDegreeTracePair.nsmul_eq_zero_of_mem_ker`, `LinearMap.IsDegreeTracePair.ker_nsmul_eq_zero`, `LinearMap.IsDegreeTracePair.injective_of_nsmul_eq_zero`, `LinearMap.IsDegreeTracePair.comp`, `LinearMap.isDegreeTracePair_algebraMap_trace`, `LinearMap.exists_isDegreeTracePair_fin_two`
- `ExteriorAlgebra.alternating_sum_finrank_exteriorPower`
- `Module.Basis.topIntegral`, `Module.Basis.topIntegral_basis_univ`, `Module.Basis.topIntegral_eq_zero_of_mem_exteriorPower_ne`, `Module.Basis.topIntegral_map`, `Module.Basis.topIntegral_basis_mul_compl_sq`, `Module.Basis.topIntegral_basis_mul_eq_zero_of_ne_compl`, `Module.Basis.topIntegral_basis_mul_ne_zero_iff`
- `ExteriorAlgebra.gradedFiberIntegral`, `ExteriorAlgebra.prodFiberIntegral`, `ExteriorAlgebra.prodFiberIntegral_map_inl_mul_map_inr`, `ExteriorAlgebra.firstCoordIncl`, `ExteriorAlgebra.zeroSumDiffIncl`, `ExteriorAlgebra.sumTailEquiv`, `ExteriorAlgebra.prodFiberIntegral_map_sumTailEquiv_mul`, `ExteriorAlgebra.prodFiberIntegral_topIntegral_map_sumTailEquiv_eq_zero_of_lt`
- `ExteriorAlgebra.lieHomogeneousSubmodule`, `ExteriorAlgebra.lieBracket`, `ExteriorAlgebra.lieBracket_mem_lieHomogeneousSubmodule`, `ExteriorAlgebra.lieBracket_comm_of_mem_lieHomogeneousSubmodule`, `ExteriorAlgebra.two_nsmul_lieBracket_self_eq_zero_of_even`, `ExteriorAlgebra.lieBracket_self_eq_zero_of_even`, `ExteriorAlgebra.lieBracket_super_jacobi`, `ExteriorAlgebra.lieBracket_sum_ι_tmul_self`, `ExteriorAlgebra.lieBracket_eq_zero_of_isLieAbelian`, `ExteriorAlgebra.sl2MaurerCartanForm`, `ExteriorAlgebra.lieBracket_sl2MaurerCartanForm_self_ne_zero`, `ExteriorAlgebra.lieBracket_sl2MaurerCartanForm_int_ne_zero`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Crossing Signs, Exterior Basis Change by Transition Minors, and the Left Interior Product

`PaperLib.LinearAlgebra.ExteriorAlgebra.LeftInteriorProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/LeftInteriorProduct.lean) · 57 public theorems · 4 definitions · 1,073 lines

For a linearly ordered index type `ι`, a commutative ring `R`, an `R`-module `M`, and a bilinear form `B : LinearMap.BilinForm R M`, this module develops, under standard Lean axioms, the combinatorial sign calculus of exterior basis wedges, basis-change expansion by transition minors, orthonormality permanence for the graded bilinear extension `B.exteriorAlgebra`, and the adjoint left interior product `B.leftInteriorProduct`:

1. **Disjoint-set crossing count and crossing sign**: counts inversions `(s, t) ∈ S ×ˢ T` with `t < s`, defines `Finset.crossSign S T = (-1) ^ Finset.crossCount S T` and the iterated list crossing sign `Finset.listCrossSign`, and proves empty, singleton, disjoint-union, swap, and shuffle-permutation sign identities.
2. **Wedge products of exterior basis elements and multilinear expansion**: computes `b.ExteriorAlgebra S * b.ExteriorAlgebra T` via `Finset.crossSign` and expands ordered wedge products of homogeneous sums over pairwise disjoint ground sets.
3. **Transition minors, Gram determinants, and orthonormality permanence**: expands `f.ExteriorAlgebra S` in another basis `e.ExteriorAlgebra T` by minor determinants, proves the Gram determinant pairing formula, orthonormality permanence from `M` to `ExteriorAlgebra R M`, coordinate extraction, and transition-minor pairings.
4. **Left interior product**: for finite free `M` with symmetric bijective `B`, constructs the unique bilinear map `B.leftInteriorProduct hB hBsymm` adjoint to right exterior multiplication, and proves orthonormal basis expansion, sub-degree vanishing, homogeneous degree lowering, left-action composition, unit law, same-basis and cross-basis contraction formulas, same-degree scalar contraction, and concrete rank-two witnesses on `Fin 2 → ℤ`.

**Main definitions**

- `Finset.crossCount`, `Finset.crossSign`, `Finset.listCrossSign`: inversion count, crossing sign, and iterated list crossing sign for finite subsets of a linearly ordered index type.
- `LinearMap.BilinForm.leftInteriorProduct`: the `R`-bilinear left interior product on `ExteriorAlgebra R M` adjoint to right wedge multiplication under `B.exteriorAlgebra`.

**Main results**

- `Finset.crossCount_add_swap`, `Finset.crossSign_swap`, `Finset.crossSign_eq_permOfDisjoint_sign`: complementary inversion count, swap law, and identification with Mathlib's shuffle sign.
- `Module.Basis.exteriorAlgebra_mul_exteriorAlgebra`, `Module.Basis.prod_map_exteriorAlgebra_of_pairwise_disjoint`, `Module.Basis.prod_ofFn_sum_exteriorAlgebra_powersetCard`: basis wedge product law and multilinear expansion over pairwise disjoint ground sets.
- `Module.Basis.exteriorAlgebra_eq_sum_det_submatrix_powersetCard`, `Module.Basis.exteriorAlgebra_eq_sum_det_submatrix`, `Module.Basis.exteriorAlgebra_eq_sum_det_submatrix_of_eq`: exterior basis change by transition minors.
- `LinearMap.BilinForm.exteriorAlgebra_basis_basis`, `LinearMap.BilinForm.exteriorAlgebra_basis_of_orthonormal`, `LinearMap.BilinForm.exteriorAlgebra_basis_repr_of_orthonormal`, `LinearMap.BilinForm.eq_sum_exteriorAlgebra_basis_of_orthonormal`, `LinearMap.BilinForm.exteriorAlgebra_basis_eq_det_submatrix`: Gram determinant pairing, orthonormality permanence, coordinate extraction, and transition-minor pairing.
- `LinearMap.BilinForm.exteriorAlgebra_leftInteriorProduct`, `LinearMap.BilinForm.existsUnique_leftInteriorProduct`, `LinearMap.BilinForm.leftInteriorProduct_eq_sum_of_orthonormal`, `LinearMap.BilinForm.leftInteriorProduct_eq_zero_of_lt`, `LinearMap.BilinForm.leftInteriorProduct_mem_exteriorPower`, `LinearMap.BilinForm.leftInteriorProduct_leftInteriorProduct`, `LinearMap.BilinForm.leftInteriorProduct_one`, `LinearMap.BilinForm.leftInteriorProduct_basis_basis`, `LinearMap.BilinForm.leftInteriorProduct_basis_basis_other`, `LinearMap.BilinForm.leftInteriorProduct_basis_eq_smul_one_of_card_eq`: characterization, degree-lowering, left-action, and basis contraction laws for the left interior product.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Exterior Monomial Ideals, Graded Two-Sidedness, and Exterior Face Rings

`PaperLib.LinearAlgebra.ExteriorAlgebra.MonomialIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/MonomialIdeal.lean) · 88 public theorems · 9 definitions · 1,222 lines

Homogeneous two-sidedness, monomial ideals, the Stanley--Reisner Galois correspondence, standard monomial bases, and Hilbert functions for `ExteriorAlgebra R V`.

**Main declarations**

- `ExteriorAlgebra.isTwoSided_of_isHomogeneous`, `ExteriorAlgebra.isHomogeneous_iff_integerGrading`, `ExteriorAlgebra.isTwoSided_of_isHomogeneous_integerGrading`, `ExteriorAlgebra.isHomogeneous_evenOdd_of_isHomogeneous`
- `ExteriorAlgebra.IsMonomialIdeal`, `ExteriorAlgebra.stanleyReisnerIdeal`, `ExteriorAlgebra.stanleyReisnerComplex`, `ExteriorAlgebra.stanleyReisnerOrderIso`
- `ExteriorAlgebra.faceSupportedSubmodule`, `ExteriorAlgebra.faceTruncate`, `ExteriorAlgebra.stanleyReisnerLinearEquiv`, `ExteriorAlgebra.stanleyReisnerMonomialBasis`, `ExteriorAlgebra.finrank_quotientPiece_stanleyReisnerIdeal`, `ExteriorAlgebra.finrank_quotientPiece_artinianStanleyReisner`, `ExteriorAlgebra.finrank_quotientPiece_eq_artinianStanleyReisner`
- `ExteriorAlgebra.exists_isMonomialIdeal`, `ExteriorAlgebra.not_isMonomialIdeal_span_add`, `ExteriorAlgebra.exists_isHomogeneous_not_isMonomialIdeal`, `ExteriorAlgebra.span_one_add_ι_eq_top`, `ExteriorAlgebra.not_isHomogeneous_submodule_span_one_add`, `ExteriorAlgebra.not_isHomogeneous_span_two_add_int`, `ExteriorAlgebra.exists_not_isHomogeneous`

**Sources**: [Herzog & Hibi 2011](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics, Volume 1*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Aramova, Herzog & Hibi 1997](https://doi.org/10.1006/jabr.1996.6903), *Gotzmann Theorems for Exterior Algebras and Combinatorics*


### Canonical Koszul Signs on Finsets and Grades

`PaperLib.LinearAlgebra.ExteriorAlgebra.Pfaffian.KoszulSign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/Pfaffian/KoszulSign.lean) · 67 public theorems · 4 definitions · 876 lines

This module develops the canonical inversion-count Koszul sign on finite subsets of any linearly ordered index type `α`, its graded-degree counterpart, its identification with the sign of Mathlib's disjoint-subset shuffle permutation `Set.powersetCard.permOfDisjoint`, and the exact multiplication law for canonical basis multivectors in `ExteriorAlgebra R M`.

**Main declarations**

- `LinearAlgebra.Pfaffian.finsetInversionCount`: the inversion count `|{(i, j) ∈ I × J | j < i}|` between finite subsets `I, J : Finset α` of a linear order `α`, together with additivity in disjoint unions, complementary swap sum `I.card * J.card`, order-embedding invariance, and associativity.
- `LinearAlgebra.Pfaffian.finsetKoszulSign`, `LinearAlgebra.Pfaffian.finsetKoszulSignUnits`: the integer sign `(-1 : ℤ) ^ finsetInversionCount I J` and its `ℤˣ`-valued companion, with multiplicativity in disjoint unions, the graded associativity cocycle `LinearAlgebra.Pfaffian.finsetKoszulSign_assoc`, and graded commutativity `LinearAlgebra.Pfaffian.finsetKoszulSign_mul_swap`.
- `LinearAlgebra.Pfaffian.gradedKoszulSign`: the degree-level Koszul sign `(-1 : ℤ) ^ (p * q)`.
- `LinearAlgebra.Pfaffian.permOfDisjoint_sign_eq_finsetKoszulSignUnits`, `LinearAlgebra.Pfaffian.permOfDisjoint_sign_eq_finsetKoszulSign`: exact identification of the sign of `Set.powersetCard.permOfDisjoint` with `finsetKoszulSign`.
- `LinearAlgebra.Pfaffian.exteriorWedge_finset_mul`, `LinearAlgebra.Pfaffian.exteriorWedge_finset_mul_of_not_disjoint`, `LinearAlgebra.Pfaffian.exteriorWedge_finset_mul_ite`, `LinearAlgebra.Pfaffian.exteriorWedge_finset_singleton_mul`, `LinearAlgebra.Pfaffian.exteriorWedge_finset_mul_singleton`, `LinearAlgebra.Pfaffian.exteriorWedge_finset_mul_comm`, `LinearAlgebra.Pfaffian.iotaMulti_family_mul_of_disjoint`: exact basis and family wedge-product identities in `ExteriorAlgebra R M` over arbitrary commutative rings.
- Concrete non-vacuity witnesses on `Fin 4` and `ExteriorAlgebra ℤ (Fin 3 → ℤ)`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Knuth 1995](https://doi.org/10.37236/1263), *Overlapping Pfaffians*


### Matrix Pfaffians Over Arbitrary Commutative Rings

`PaperLib.LinearAlgebra.ExteriorAlgebra.Pfaffian.MatrixPfaffian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/Pfaffian/MatrixPfaffian.lean) · 38 public theorems · 12 definitions · 1,419 lines

This module provides a unified, characteristic-free API for the Pfaffian `LinearAlgebra.Pfaffian.pfaffianEven` of `2n × 2n` matrices over any commutative ring `R`, bridging the exterior-power Pfaffian `Matrix.pfaffian` with:

- **Canonical exterior-algebra bivector characterization**: for the canonical bivector `ω = bivectorOfMatrix A = ∑_{i < j} A_{ij} e_i ∧ e_j` in `ExteriorAlgebra R (Fin (2 * n) → R)`, `ω ^ n = n! • pfaffianEven A • e_{Finset.univ}` over every commutative ring `R`.
- **Combinatorial perfect-matching formulas**: exact equality between `pfaffianEven A` and the signed sum over `canonicalMatchings n` (with no division by `2^n n!`), together with the full symmetric-group identity `(2^n n!) * pfaffianEven A = ∑ σ, sgn(σ) ∏_k A_{σ(2k), σ(2k+1)}` for alternating matrices.
- **Algebraic and block-matrix identities**: ring-homomorphism naturality, congruence covariance `pfaffianEven (Bᵀ * A * B) = B.det * pfaffianEven A`, Cayley's theorem `pfaffianEven A ^ 2 = A.det`, odd-order alternating determinant vanishing `A.det = 0`, transpose sign `(-1)^n`, block-diagonal multiplicativity, and the off-diagonal block formula `pfaffianEven [[0, M], [-Mᵀ, 0]] = (-1)^(n * (n - 1) / 2) * M.det`.
- **Laplace-type expansions**: arbitrary-row (`pfaffianEven_rowExpansion`) and arbitrary-column (`pfaffianEven_colExpansion`) recursive expansions for alternating matrices.

**Main declarations**

- `LinearAlgebra.Pfaffian.pfaffianEven`, `LinearAlgebra.Pfaffian.pfaffianEven_def`: the Pfaffian of a `2n × 2n` matrix over any commutative ring `R`.
- `LinearAlgebra.Pfaffian.pfaffianEven_map`, `LinearAlgebra.Pfaffian.pfaffianEven_congruence`, `LinearAlgebra.Pfaffian.pfaffianEven_sq_eq_det`, `LinearAlgebra.Pfaffian.det_eq_zero_of_alternating_odd`, `LinearAlgebra.Pfaffian.pfaffianEven_transpose`, `LinearAlgebra.Pfaffian.pfaffianEven_blockDiag`: core algebraic, covariance, and Cayley laws.
- `LinearAlgebra.Pfaffian.offDiagAlternatingBlock`, `LinearAlgebra.Pfaffian.pfaffianEven_offDiagAlternatingBlock`: the `2n × 2n` off-diagonal alternating block `[[0, M], [-Mᵀ, 0]]` and its Pfaffian formula `(-1)^(n(n-1)/2) det M`.
- `LinearAlgebra.Pfaffian.pfaffianEven_rowExpansion`, `LinearAlgebra.Pfaffian.pfaffianEven_colExpansion`: arbitrary-row and arbitrary-column Laplace-type Pfaffian expansions.
- `LinearAlgebra.Pfaffian.canonicalMatchings`, `LinearAlgebra.Pfaffian.pfaffianEven_eq_sum_canonicalMatchings`, `LinearAlgebra.Pfaffian.two_pow_mul_factorial_mul_pfaffianEven_eq_sum_perm`: perfect-matching and symmetric-group sum formulas.
- `LinearAlgebra.Pfaffian.bivectorOfMatrix`, `LinearAlgebra.Pfaffian.bivectorOfMatrix_pow_eq_factorial_smul_pfaffianEven`: exterior-algebra bivector representation and top exterior power identity `ω^n = n! · Pf(A) · e_0 ∧ … ∧ e_{2n-1}`.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Knuth 1995](https://doi.org/10.37236/1263), *Overlapping Pfaffians*; [Cayley 1849](https://doi.org/10.1515/crll.1849.38.93), *Sur les déterminants gauches. (Suite du Mémoire T. XXXII. p. 119).*


### `α`/`β`-Planes, the Rank-`4` Plücker Quadratic Form, and Klein Decomposability

`PaperLib.LinearAlgebra.ExteriorAlgebra.PluckerQuadric.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/PluckerQuadric/Basic.lean) · 30 public theorems · 6 definitions · 484 lines

Given a commutative ring `R`, an `R`-module `M`, and a `4`-element basis `b : Module.Basis (Fin 4) R M`, this module develops the `α`-planes and `β`-planes in `⋀[R]^2 M`, the rank-`4` Plücker–Klein quadratic form `b.pluckerQuadraticForm`, top-degree exterior-square formulas, universal Grassmann–Plücker vanishing, characteristic-free `β`-plane syzygies, and field-level Plücker–Klein and `β`-plane decomposability.

**Main declarations**

- `ExteriorAlgebra.alphaPlane`, `ExteriorAlgebra.betaPlane`
- `Module.Basis.bivector`, `Module.Basis.bivectorCoord`, `Module.Basis.pluckerQuadraticForm`
- `Module.Basis.exteriorPowerTopEquiv_wedge`, `Module.Basis.wedge_self_eq_two_mul_pluckerQuadraticForm_smul`, `Module.Basis.coe_mul_self_eq_two_mul_pluckerQuadraticForm_smul`
- `Module.Basis.pluckerQuadraticForm_ιMulti`, `Module.Basis.pluckerQuadraticForm_eq_zero_of_mem_alphaPlane`, `Module.Basis.pluckerQuadraticForm_mul_apply_eq_zero_of_mem_betaPlane`
- `Module.Basis.exists_ιMulti_eq_iff_pluckerQuadraticForm_eq_zero`, `Module.Basis.pluckerQuadraticForm_eq_zero_of_mem_betaPlane`, `Module.Basis.exists_ιMulti_eq_of_mem_betaPlane`

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Rank-`4` Hodge Star, Self-Dual/Anti-Self-Dual Splitting, and Non-Decomposability Witnesses

`PaperLib.LinearAlgebra.ExteriorAlgebra.PluckerQuadric.SelfDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/PluckerQuadric/SelfDual.lean) · 55 public theorems · 9 definitions · 684 lines

Given a commutative ring `R`, an `R`-module `M`, and a `4`-element basis `b : Module.Basis (Fin 4) R M`, this module develops the characteristic-free rank-`4` Hodge star `b.rankFourHodgeStar` (with its `[Nontrivial R]` bridge to `exteriorPower.hodgeStar`), the self-dual and anti-self-dual bivector submodules `b.selfDualBivectors` and `b.antiSelfDualBivectors` with their bundled `3`-element bases `b.selfDualBasis` and `b.antiSelfDualBasis`, their orthogonal direct-sum splitting and signature `(3, 3)` Plücker identity when `2 ∈ Rˣ`, and rank-`4` non-decomposability and separation witnesses.

**Main declarations**

- `Module.Basis.orthonormalBilinForm`, `Module.Basis.rankFourHodgeStar`, `Module.Basis.rankFourHodgeStar_eq_hodgeStar`, `Module.Basis.rankFourHodgeStar_rankFourHodgeStar`, `Module.Basis.rankFourHodgeStar_trans_self`
- `Module.Basis.selfDualBivectors`, `Module.Basis.antiSelfDualBivectors`, `Module.Basis.selfDualGen`, `Module.Basis.antiSelfDualGen`, `Module.Basis.selfDualBasis`, `Module.Basis.antiSelfDualBasis`
- `Module.Basis.orthonormalBilinForm_exteriorPower_eq_zero_of_selfDual`, `Module.Basis.orthogonalBilin_selfDualBivectors`, `Module.Basis.isCompl_selfDualBivectors_antiSelfDualBivectors`, `Module.Basis.orthonormalBilinForm_exteriorPower_eq_add_proj`, `Module.Basis.two_mul_pluckerQuadraticForm_eq_sub_selfDual_antiSelfDual`
- `Module.Basis.not_exists_ιMulti_eq_bivector_zero_one_add_two_three`, `Module.Basis.bivector_zero_one_notMem_selfDual_and_antiSelfDual`, `Module.Basis.alphaPlane_betaPlane_separation_witnesses`

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*; Bourbaki 2007, *Algèbre. Chapitre IX*


### Span Wedge-Annihilation and Unconditional Plücker Subspace Recovery

`PaperLib.LinearAlgebra.ExteriorAlgebra.PluckerRecovery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/PluckerRecovery.lean) · 22 public theorems · 1 definitions · 308 lines

Given a commutative ring `R` and an `R`-module `M`, this module develops characteristic-free span wedge-annihilation, perturbation invariance of exterior products, and unconditional Plücker subspace recovery in `ExteriorAlgebra R M` for submodules spanned by upper-triangularly dualized tuples with projective quotients:

1. **Span wedge-annihilation and perturbation invariance**:
- `ExteriorAlgebra.ιMulti_mul_ι_eq_zero_of_mem_span` and `ExteriorAlgebra.ι_mul_ιMulti_eq_zero_of_mem_span`: wedging `ιMulti R q v` on either side by `ι R z` vanishes for all `z ∈ Submodule.span R (Set.range v)`.
- `ExteriorAlgebra.ιMulti_mul_ιMulti_add_eq_of_mem_span`: perturbing `u : Fin d → M` by `z` in `Submodule.span R (Set.range v)` leaves `ιMulti R q v * ιMulti R d u` invariant.
2. **Upper-triangular dual systems and unconditional Plücker recovery**:
- `ExteriorAlgebra.IsUpperTriangularDual`: `(∀ i, ξ i (v i) = 1) ∧ ∀ ⦃i j⦄, i < j → ξ i (v j) = 0`.
- `ExteriorAlgebra.IsUpperTriangularDual.smul_ιMulti_eq_zero_iff`, `ExteriorAlgebra.IsUpperTriangularDual.apply_eq_zero_of_ιMulti_mul_ι_eq_zero`, `ExteriorAlgebra.IsUpperTriangularDual.mem_span_range_iff_of_projective`, and `ExteriorAlgebra.ker_eq_ker_of_wedge_annihilator_eq_of_projective`: scalar torsion-freeness, functional annihilation, unconditional Plücker recovery for projective quotients, and kernel uniqueness from matching wedge-annihilators, together with biorthogonal/basis instances and nontriviality witnesses on `Fin 2 → R`.

**Main declarations**

- `ExteriorAlgebra.ιMulti_mul_ι_eq_zero_of_mem_span`, `ExteriorAlgebra.ι_mul_ιMulti_eq_zero_of_mem_span`, `ExteriorAlgebra.ιMulti_mul_ιMulti_add_eq_of_mem_span`
- `ExteriorAlgebra.IsUpperTriangularDual`, `ExteriorAlgebra.IsUpperTriangularDual.smul_ιMulti_eq_zero_iff`, `ExteriorAlgebra.IsUpperTriangularDual.apply_eq_zero_of_ιMulti_mul_ι_eq_zero`, `ExteriorAlgebra.IsUpperTriangularDual.mem_span_range_iff_of_projective`, `ExteriorAlgebra.ker_eq_ker_of_wedge_annihilator_eq_of_projective`, `Module.Basis.isUpperTriangularDual_coord_comp`, `Module.Basis.exists_isUpperTriangularDual_of_injective`

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*


### Characteristic-Free and Modular Hard Lefschetz on Graded Boolean Algebras

`PaperLib.LinearAlgebra.ExteriorAlgebra.SymplecticLefschetz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorAlgebra/SymplecticLefschetz.lean) · 9 public theorems · 11 definitions · 1,242 lines

This module establishes the characteristic-free and modular Hard Lefschetz kernel theorems on the graded Boolean (squarefree) algebra `A_r = (K[x]/(x^2))^{\otimes r}`, modeled as functions `Finset (Fin r) → K`, via an inductive Clebsch–Gordan Jordan-chain decomposition.

**Main declarations**

- `LinearAlgebra.SymplecticLefschetz.BooleanAlg`, `LinearAlgebra.SymplecticLefschetz.degSubmodule`, `LinearAlgebra.SymplecticLefschetz.lefschetzOp`: the graded Boolean algebra on `r` generators and its degree-`+1` Lefschetz multiplication operator.
- `LinearAlgebra.SymplecticLefschetz.lefschetzOp_mem_degSubmodule`, `LinearAlgebra.SymplecticLefschetz.lefschetzOp_pow_mem_degSubmodule`, `LinearAlgebra.SymplecticLefschetz.lefschetzOp_pow_apply`, `LinearAlgebra.SymplecticLefschetz.lefschetzOp_pow_prime_eq_zero`: degree grading, explicit factorial expansion of powers of `lefschetzOp`, and prime-power vanishing in characteristic `p`.
- `LinearAlgebra.SymplecticLefschetz.lefschetzOp_injective_of_charZero`, `LinearAlgebra.SymplecticLefschetz.lefschetzOp_eq_zero_of_charP_of_lt`, `LinearAlgebra.SymplecticLefschetz.mem_range_lefschetzOp_pow_of_charP`: Hard Lefschetz injectivity in characteristic `0` and modular kernel characterization in characteristic `p`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics, Volume 1*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*


