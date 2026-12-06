# Exterior Power

Area `PaperLib.LinearAlgebra.ExteriorPower` of DeepMind's PaperLib: 18 modules, 502 public theorems, 88 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Coproduct` | 23 | Characteristic-free unshuffle comultiplication and multi-row Laplace determinant duality |
| `Hyperpfaffian` | 42 | Hyperpfaffians on Exterior Powers |
| `HyperpfaffianEquivariance` | 15 | Hyperpfaffian Equivariance, Pfaffian Agreement, and Vanishing Laws |
| `HyperpfaffianProjection` | 11 | Block-Split Complementary Projection and Multinomial Expansion for Hyperpfaffians |
| `JacobiDuality` | 24 | Coordinate Hodge Duality, Jacobi Complementary Minors, and Exterior-Power Isometries |
| `L1Norm` | 14 | The $\ell^1$ Norm on Exterior Powers of Finite Coordinate Spaces |
| `LineFiltration` | 33 | Invertible-Submodule Filtrations on Exterior Powers |
| `Pfaffian/Adjugate` | 34 | Pfaffian Adjugate, Arbitrary-Row Cofactor Expansion, and Jacobi Differential Formula |
| `Pfaffian/Basic` | 21 | Characteristic-Free Pfaffians: Divided-Power Functionals and Matrix Forms |
| `Pfaffian/Cayley` | 18 | Characteristic-Free Pfaffians: Symplectic Normal Forms, Cayley's Identity, and Char-2 Sharpness |
| `Pfaffian/Congruence` | 18 | Characteristic-Free Pfaffians: Low-Degree Formulas, Row Expansion, Congruence, and Block Sums |
| `Pfaffian/JacobiComplementary` | 19 | Jacobi's Complementary Minor Identity for Pfaffians |
| `Pfaffian/Principal` | 89 | Principal Sub-Pfaffians, Generic Partial Derivatives, Block-Diagonal Pfaffians, and Borderings |
| `Pfaffian/Radical` | 45 | Kodiyalam–Lam–Swan Radical Theorem for Alternating Matrices |
| `PureWedgeAvoidance` | 36 | Pure 2-Wedges, the Plücker Plane Bijection, and Projective Pure-Wedge Avoidance |
| `RightExact` | 31 | Right-Exact Presentations and Quotient Isomorphisms of Exterior Powers |
| `SylvesterFranke` | 14 | Infinitesimal Traces, the Sylvester–Franke Theorem, and Kernels of Exterior Maps |
| `WeitzenbockDecomposability` | 15 | Weitzenböck–Gautheron decomposability and trivector Plücker criteria on exterior powers |

### Characteristic-free unshuffle comultiplication and multi-row Laplace determinant duality

`PaperLib.LinearAlgebra.ExteriorPower.Coproduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/Coproduct.lean) · 23 public theorems · 6 definitions · 812 lines

For a module `M` over an arbitrary commutative ring `R` and nonnegative integers `p, q : ℕ`, this module constructs the characteristic-free `(p, q)`-unshuffle coproduct `exteriorPower.coprod R M p q : ⋀[R]^(p + q) M →ₗ[R] ⋀[R]^p M ⊗[R] ⋀[R]^q M` by descending the paired wedge product of `exteriorPower.ιMulti R p` and `exteriorPower.ιMulti R q` along `TensorProduct.mk R (⋀[R]^p M) (⋀[R]^q M)` via `exteriorPower.alternatingMapLinearEquiv`, requiring no factorial invertibility in `R`.

**Main declarations**

- `exteriorPower.coprod`, `exteriorPower.coprod_def`, `exteriorPower.coprod_comp_ιMulti`, `exteriorPower.coprod_ιMulti`: characteristic-free `(p, q)`-unshuffle comultiplication on exterior powers and its explicit subset-unshuffle formula on pure wedges.
- `exteriorPower.map_tensor_coprod`, `exteriorPower.map_tensor_coprod_apply`: functoriality of `exteriorPower.coprod` along `R`-linear maps.
- `exteriorPower.lid_map_zeroEquiv_coprod`, `exteriorPower.lid_map_zeroEquiv_coprod_apply`, `exteriorPower.rid_map_zeroEquiv_coprod`, `exteriorPower.rid_map_zeroEquiv_coprod_apply`: left and right counitality under `exteriorPower.zeroEquiv`.
- `exteriorPower.comm_coprod`, `exteriorPower.comm_coprod_apply`: Koszul graded cocommutativity with sign `(-1 : ℤ) ^ (p * q)`.
- `exteriorPower.assoc_coprod`, `exteriorPower.assoc_coprod_apply`: coassociativity of iterated unshuffle comultiplications.
- `exteriorPower.lift_wedge_coprod`, `exteriorPower.lift_wedge_coprod_apply`: binomial wedge-coproduct composition `TensorProduct.lift (wedge R M p q) ∘ₗ coprod R M p q = (p + q).choose p • LinearMap.id`.
- `exteriorPower.coprod_int_prod_ne_zero`, `exteriorPower.comm_coprod_int_prod_ne`: non-vacuity and non-cocommutativity witnesses on `ℤ × ℤ`.
- `exteriorPower.pairingDualTensor`, `exteriorPower.pairingDualTensor_def`, `exteriorPower.pairingDualTensor_tmul_tmul`, `exteriorPower.pairingDual_wedge_eq_pairingDualTensor_coprod`: tensor-product determinant pairing and wedge–coproduct adjointness.
- `Matrix.det_eq_sum_powersetCard_columns`, `Matrix.det_eq_sum_powersetCard_rows`: general `(p, q)`-block column and row Laplace determinant expansions over arbitrary commutative rings.
- `exteriorPower.contract_eq_coprod`: realization of `exteriorPower.contract` on reflexive modules via `exteriorPower.coprod R M p 1`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*


### Hyperpfaffians on Exterior Powers

`PaperLib.LinearAlgebra.ExteriorPower.Hyperpfaffian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/Hyperpfaffian.lean) · 42 public theorems · 10 definitions · 994 lines

Given a commutative ring `R`, an `R`-module `M`, natural numbers `L m : ℕ`, and an ordered basis `b : Module.Basis (Fin (L * m)) R M`, this module develops the characteristic-free core theory of the **hyperpfaffian** `exteriorPower.hyperpfaffian L m b ω : R` of an `L`-vector `ω : ⋀[R]^L M`.

**Main declarations**

- `Module.Basis.topIntegral_coe_topVector`, `Module.Basis.topIntegral_coe_eq_repr_univ`, `Module.Basis.topIntegral_one_of_isEmpty`, `Module.Basis.topIntegral_coe_ιMulti`, `Module.Basis.topIntegral_coe_eq_exteriorPowerTopEquiv`: bridges for `Module.Basis.topIntegral`.
- `exteriorPower.commute_coe_of_even`, `exteriorPower.coe_mem_center_of_even`: centrality of even-degree exterior powers inside `ExteriorAlgebra R M`.
- `exteriorPower.mapOrderEmb`, `exteriorPower.complOrderEmb`, `exteriorPower.blockSubset`, `exteriorPower.blockBasis`, `exteriorPower.prefixFinset`, `exteriorPower.suffixOrderEmb`, `exteriorPower.revSubsetEquiv`, `exteriorPower.sign_of_mem_iff_lt`: subset combinatorics for blocks, complements, prefixes, and reversal.
- `exteriorPower.hyperpfaffianCoeff`, `RingHom.map_hyperpfaffianCoeff`, `exteriorPower.hyperpfaffian`, `exteriorPower.topIntegral_basis_mul_pow_of_compl`, `exteriorPower.factorial_mul_hyperpfaffian`, `exteriorPower.hyperpfaffian_eq_inv_factorial_mul_topIntegral`, `exteriorPower.hyperpfaffian_eq_rat_inv_factorial_mul_topIntegral`: integral hyperpfaffian, complementary top-integral projection, and factorial top-integral comparison.
- `exteriorPower.odd_one_vector_sq_eq_zero`, `exteriorPower.zero_degree_topIntegral_sq_not_even`: parity and positivity sharpness witnesses.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*; [Barvinok 1995](https://doi.org/10.1007/bf01585571), *New algorithms for linear k-matroid intersection and matroid k-parity problems*; [Luque & Thibon 2002](https://doi.org/10.1016/s0196-8858(02)00036-2), *Pfaffian and Hafnian identities in shuffle algebras*


### Hyperpfaffian Equivariance, Pfaffian Agreement, and Vanishing Laws

`PaperLib.LinearAlgebra.ExteriorPower.HyperpfaffianEquivariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/HyperpfaffianEquivariance.lean) · 15 public theorems · 2 definitions · 856 lines

Building on `PaperLib.LinearAlgebra.ExteriorPower.Hyperpfaffian`, this module establishes the classical specialization, functorial equivariance, symmetry, and vanishing properties of the characteristic-free hyperpfaffian `exteriorPower.hyperpfaffian L m b ω : R` over an arbitrary commutative ring `R`:

1. **Matrix Pfaffian agreement (`L = 2`), diagonal blocks, and upper-ones:** For degree `L = 2`, the hyperpfaffian of the bivector `exteriorPower.bivectorOfMatrix b A` equals `A.pfaffian`; on contiguous block sums `∑ r, c r • blockBasis L m b r` it evaluates to `∏ r, c r`; and on the sum of all `2`-element basis wedges it equals `1`.
2. **Determinant equivariance and basis change:** Via universal polynomial descent over `ℤ` from the factorial top-integral identity, `hyperpfaffian L m b (exteriorPower.map L f ω)` equals `LinearMap.det f * hyperpfaffian L m b ω` for every even degree `L` over any commutative ring `R`, yielding the change-of-basis law `hyperpfaffian L m b₁ ω = b₁.det b₂ * hyperpfaffian L m b₂ ω`.
3. **Index-reversal invariance and vanishing:** Reversing all basis-subset indices via `Fin.revPerm` preserves `hyperpfaffianCoeff` and `hyperpfaffian` for even `L`; square-zero `L`-vectors have zero hyperpfaffian for `m ≥ 2` over additively torsion-free rings; and decomposable `L`-blades `exteriorPower.ιMulti R L v` have zero hyperpfaffian for `m ≥ 2` over arbitrary commutative rings (including characteristic `2`).

**Main declarations**

- `exteriorPower.bivectorOfMatrix`, `exteriorPower.repr_bivectorOfMatrix`, `exteriorPower.bivectorOfMatrix_eq_sum_Ioi`, `exteriorPower.hyperpfaffian_two_bivectorOfMatrix`, `exteriorPower.hyperpfaffian_two_eq_pfaffian`: matrix bivector construction and degree-`2` Pfaffian agreement.
- `exteriorPower.hyperpfaffian_diagonal`, `exteriorPower.hyperpfaffian_upperOnes_two`: diagonal block evaluation and upper-ones bivector identity.
- `exteriorPower.hyperpfaffian_map`, `exteriorPower.hyperpfaffian_change_basis`: determinant equivariance and change-of-basis scaling.
- `exteriorPower.hyperpfaffianCoeff_rev`, `exteriorPower.hyperpfaffian_rev`: invariance under `Fin.revPerm` index reversal.
- `exteriorPower.hyperpfaffian_eq_zero_of_mul_self_eq_zero`, `exteriorPower.hyperpfaffian_ιMulti_eq_zero`: square-zero and decomposable-blade vanishing.
- `exteriorPower.hyperpfaffian_four_two_witness`, `exteriorPower.exists_mul_self_eq_zero_and_hyperpfaffian_ne_zero`: concrete degree-`4` witness and characteristic-`2` torsion sharpness counterexample.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*; [Barvinok 1995](https://doi.org/10.1007/bf01585571), *New algorithms for linear k-matroid intersection and matroid k-parity problems*; [Luque & Thibon 2002](https://doi.org/10.1016/s0196-8858(02)00036-2), *Pfaffian and Hafnian identities in shuffle algebras*


### Block-Split Complementary Projection and Multinomial Expansion for Hyperpfaffians

`PaperLib.LinearAlgebra.ExteriorPower.HyperpfaffianProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/HyperpfaffianProjection.lean) · 11 public theorems · 0 definitions · 393 lines

Building on `PaperLib.LinearAlgebra.ExteriorPower.Hyperpfaffian`, this module develops two projection and expansion principles relating top-degree exterior integration `Module.Basis.topIntegral` to `exteriorPower.hyperpfaffian` over any commutative ring `R`:

1. **Complementary block-split projection:** Partitioning an ordered basis of size `L * (m₁ + m₂)` into a prefix block of size `L * m₁` and a suffix block of size `L * m₂`, top-degree integration of `(c • b.ExteriorAlgebra (prefixFinset L m₁ m₂)) * γ ^ m₂` evaluates to `c * (m₂.factorial : R) * hyperpfaffian L m₂ b₂ (exteriorPower.map L π₂ γ)`, annihilating all terms of `γ` involving prefix basis elements and projecting onto the suffix quotient `M₂`. Both general-module and standard `Pi.basisFun` multiplicative/additive index specializations are provided, together with divided-power forms over characteristic-zero fields and `ℚ`-algebras.
2. **Even-degree permutation invariance and multinomial expansion:** Because even-degree exterior elements lie in the center of `ExteriorAlgebra R M`, ordered products of even-degree factors are invariant under `Equiv.Perm (Fin m)`, and `m! * hyperpfaffian L m b (∑ i ∈ S, ω i)` expands as the sum over all ordered tuples `f : Fin m → S` of `b.topIntegral` on the corresponding exterior product.

**Main declarations**

- `exteriorPower.topIntegral_prefix_mul_pow`, `exteriorPower.hyperpfaffian_map_eq_inv_factorial_mul_topIntegral_prefix`, `exteriorPower.hyperpfaffian_map_eq_rat_inv_factorial_mul_topIntegral_prefix`: general complementary block-split projection and divided-power specializations.
- `exteriorPower.topIntegral_prefix_mul_pow_pi`, `exteriorPower.topIntegral_prefix_mul_pow_pi_add`: standard `Pi.basisFun` specializations on `Fin (L * (m₁ + m₂)) → R` and `Fin (L * m₁ + L * m₂) → R`.
- `exteriorPower.list_prod_even_comp_perm`, `exteriorPower.topIntegral_sum_pow`, `exteriorPower.factorial_mul_hyperpfaffian_sum`, `exteriorPower.hyperpfaffian_sum_eq_inv_factorial_mul_sum`: permutation invariance of even products and multinomial hyperpfaffian expansion.
- `exteriorPower.topIntegral_prefix_mul_pow_four_witness`, `exteriorPower.factorial_mul_hyperpfaffian_sum_four_two_witness`: concrete non-degenerate degree-`4` projection and multinomial witnesses.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Berezin 1987](https://doi.org/10.1007/978-94-017-1963-6), *Introduction to Superanalysis*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*; [Barvinok 1995](https://doi.org/10.1007/bf01585571), *New algorithms for linear k-matroid intersection and matroid k-parity problems*; [Luque & Thibon 2002](https://doi.org/10.1016/s0196-8858(02)00036-2), *Pfaffian and Hafnian identities in shuffle algebras*


### Coordinate Hodge Duality, Jacobi Complementary Minors, and Exterior-Power Isometries

`PaperLib.LinearAlgebra.ExteriorPower.JacobiDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/JacobiDuality.lean) · 24 public theorems · 3 definitions · 983 lines

For a commutative ring `R`, a rank `d : ℕ`, and a degree `i ≤ d`, this module constructs the coordinate Hodge dual linear equivalence `PaperLib.exteriorPower.hodgeDual R hi : ⋀[R]^i (Fin d → R) ≃ₗ[R] ⋀[R]^(d - i) (Fin d → R)` and develops its algebraic, group-equivariant, geometric, and nonarchimedean metric properties:

1. **One-based shuffle-sign formula** (`PaperLib.Set.powersetCard.sign_eq_neg_one_pow_oneBased_sum`): relates `Set.powersetCard.sign s` for `s : Set.powersetCard (Fin d) i` to the textbook `1`-based exponent formula `(-1 : ℤˣ) ^ (i * (i + 1) / 2 + ∑ a ∈ s.val, ((a : ℕ) + 1))`.
2. **Coordinate Hodge dual operator** (`PaperLib.exteriorPower.hodgeDual`): sends the `s`-th exterior power basis vector `(Pi.basisFun R (Fin d)).exteriorPower i s` to `Set.powersetCard.sign s • (Pi.basisFun R (Fin d)).exteriorPower (d - i) sᶜ`, satisfies the signed involution law `hodgeDual R (Nat.sub_le d i) (hodgeDual R hi v) = (-1 : ℤ) ^ (i * (d - i)) • transport v`, and mediates the complementary-degree wedge product against the top exterior basis vector (`PaperLib.exteriorPower.wedge_hodgeDual_eq`).
3. **Jacobi complementary minor identity** (`PaperLib.Matrix.SpecialLinearGroup.det_submatrix_eq_sign_smul`): over any commutative ring `R`, relates every `i × i` minor of `A ∈ SL(d, R)` to the complementary `(d - i) × (d - i)` minor of `(A⁻¹)ᵀ`, weighted by `(Set.powersetCard.sign I * Set.powersetCard.sign J : ℤ)`.
4. **`SL_d(R)`-equivariance** (`PaperLib.exteriorPower.hodgeDual_map_specialLinearGroup`): shows that `hodgeDual R hi` intertwines the exterior-power representation `⋀^i g` of `g ∈ SL(d, R)` with the contragredient exterior-power representation `⋀^(d - i) (g⁻¹)ᵀ`.
5. **Decomposability preservation over a field** (`PaperLib.exteriorPower.hodgeDual_mem_range_ιMulti`): over any field `K`, proves that for `i < d`, `hodgeDual K (Nat.le_of_lt hi)` maps every decomposable `i`-vector in `Set.range (exteriorPower.ιMulti K i)` to a decomposable `(d - i)`-vector in `Set.range (exteriorPower.ιMulti K (d - i))`, and for arbitrary `i ≤ d` maps every decomposable `i`-vector to a scalar multiple of a pure `(d - i)`-wedge (`PaperLib.exteriorPower.hodgeDual_exists_smul_ιMulti`).
6. **Coordinate sup-norm and ultrametric Hodge isometry** (`PaperLib.exteriorPower.coordSupNorm`): defines the exterior-power coordinate supremum seminorm on `⋀[R]^i (Fin d → R)` for any `SeminormedCommRing R`, establishes nonnegativity, triangle and ultrametric inequalities, scalar submultiplicativity and homogeneity, exact isometry of `hodgeDual` (`PaperLib.exteriorPower.hodgeDual_coordSupNorm`), and submultiplicativity of the exterior wedge product under `[IsUltrametricDist R]` (`PaperLib.exteriorPower.coordSupNorm_wedge_le`).
7. **Concrete evaluations and sharpness**: verifies explicit evaluations on `⋀^2 (Fin 4 → ℤ)` (the signed involution and basis evaluation) and proves that `hodgeDual` is not directly `SL₂(ℤ)`-equivariant (without passing to `(g⁻¹)ᵀ`) via the unipotent shear `![![1, 1], ![0, 1]]`.

**Main declarations**

- `PaperLib.Set.powersetCard.sign_eq_neg_one_pow_oneBased_sum`
- `PaperLib.exteriorPower.hodgeDual`, `PaperLib.exteriorPower.hodgeDual_def`, `PaperLib.exteriorPower.hodgeDual_apply_basis`, `PaperLib.exteriorPower.hodgeDual_basis_repr`, `PaperLib.exteriorPower.hodgeDual_symm_apply_basis`, `PaperLib.exteriorPower.hodgeDual_hodgeDual`, `PaperLib.exteriorPower.wedge_hodgeDual_eq`
- `PaperLib.Matrix.SpecialLinearGroup.det_submatrix_eq_sign_smul`
- `PaperLib.exteriorPower.hodgeDual_map_specialLinearGroup`
- `PaperLib.exteriorPower.hodgeDual_exists_smul_ιMulti`, `PaperLib.exteriorPower.hodgeDual_mem_range_ιMulti`
- `PaperLib.exteriorPower.coordSupNorm`, `PaperLib.exteriorPower.coordSupNorm_def`, `PaperLib.exteriorPower.coordSupNorm_nonneg`, `PaperLib.exteriorPower.coordSupNorm_zero`, `PaperLib.exteriorPower.coordSupNorm_neg`, `PaperLib.exteriorPower.coordSupNorm_add_le`, `PaperLib.exteriorPower.coordSupNorm_add_le_max`, `PaperLib.exteriorPower.coordSupNorm_smul_le`, `PaperLib.exteriorPower.coordSupNorm_smul`, `PaperLib.exteriorPower.hodgeDual_coordSupNorm`, `PaperLib.exteriorPower.coordSupNorm_wedge_le`
- `PaperLib.exteriorPower.sl2Shear`, `PaperLib.exteriorPower.sl2Shear_def`, `PaperLib.exteriorPower.sl2Shear_apply`, `PaperLib.exteriorPower.hodgeDual_sl2Shear_ne_direct_map`

**Sources**: [Greub 1978](https://doi.org/10.1007/978-1-4613-9425-9), *Multilinear Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brualdi & Schneider 1983](https://doi.org/10.1016/0024-3795(83)80049-4), *Determinantal Identities: Gauss, Schur, Cauchy, Sylvester, Kronecker, Jacobi, Binet, Laplace, Muir, and Cayley*


### The $\ell^1$ Norm on Exterior Powers of Finite Coordinate Spaces

`PaperLib.LinearAlgebra.ExteriorPower.L1Norm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/L1Norm.lean) · 14 public theorems · 1 definitions · 312 lines

For a finite index type `ι` and degree `L : ℕ`, this module defines the canonical $\ell^1$ norm `exteriorPower.l1Norm L ω` on the $L$-th exterior power `⋀[ℝ]^L (ι → ℝ)` of the real coordinate space `ι → ℝ` with respect to the standard exterior basis indexed by $L$-element subsets `Set.powersetCard ι L`.

**Main declarations**

- `exteriorPower.l1Norm`, `exteriorPower.l1Norm_def`, `exteriorPower.l1Norm_eq_sum_powersetCard`: order-independent $\ell^1$ norm on `⋀[ℝ]^L (ι → ℝ)` and its coordinate-sum formula in any linear order on `ι`.
- `exteriorPower.l1Norm_nonneg`, `exteriorPower.l1Norm_zero`, `exteriorPower.l1Norm_neg`, `exteriorPower.l1Norm_smul`, `exteriorPower.l1Norm_add_le`, `exteriorPower.l1Norm_sum_le`: nonnegativity, zero, negation invariance, absolute homogeneity, and triangle inequalities.
- `exteriorPower.l1Norm_iotaMulti_eq_sum_abs_det`, `exteriorPower.l1Norm_iotaMulti_eq_sum_abs_det_cols`: sum-of-minors formulas on pure wedges.
- `exteriorPower.l1Norm_iotaMulti_perm`, `exteriorPower.l1Norm_iotaMulti_equiv`: invariance under factor permutations and coordinate-index bijections.
- `exteriorPower.l1Norm_iotaMulti_fin_self`, `exteriorPower.l1Norm_iotaMulti_fin_one`: specializations to $L = N$ on `Fin N → ℝ` (absolute determinant) and $L = 1$ (coordinate $\ell^1$ norm).

**Sources**: [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Invertible-Submodule Filtrations on Exterior Powers

`PaperLib.LinearAlgebra.ExteriorPower.LineFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/LineFiltration.lean) · 33 public theorems · 7 definitions · 774 lines

Given a commutative ring `R` and an exact sequence `0 → L →[f] E →[g] Q → 0` of `R`-modules in which `L` is an invertible `R`-module (`Module.Invertible R L`), this module develops the canonical exterior-power filtration sequence `0 → L ⊗[R] ⋀[R]^k Q →[lineWedgeMap] ⋀[R]^(k + 1) E →[map (k + 1) g] ⋀[R]^(k + 1) Q → 0`:

1. **Local vanishing of `L ⊗ kerMapSpan f k` under `consWedgeTensor`**:
- Over a commutative ring `R`, if `L` is invertible (`[Module.Invertible R L]`), then the left-insertion map `exteriorPower.consWedgeTensor f k : L ⊗[R] ⋀[R]^k E →ₗ[R] ⋀[R]^(k + 1) E` annihilates `LinearMap.range ((kerMapSpan f k).subtype.lTensor L)` (`exteriorPower.consWedgeTensor_comp_lTensor_kerMapSpan_eq_zero`, `exteriorPower.range_lTensor_kerMapSpan_le_ker_consWedgeTensor`), with a corollary for finite projective modules of constant stalk rank `1` (`exteriorPower.consWedgeTensor_comp_lTensor_kerMapSpan_eq_zero_of_rankAtStalk_eq_one`). The proof localizes at every maximal ideal `P`, where `R_P ⊗[R] L ≃ₗ[R_P] R_P` is free of rank `1`, so any two factors in `LinearMap.range (f.baseChange R_P)` are scalar multiples and their exterior product vanishes.
2. **Canonical induced filtration homomorphism `exteriorPower.lineWedgeMap`**:
- Combining the vanishing on `L ⊗ kerMapSpan f k`, Bourbaki's quotient equivalence `exteriorPower.quotientKerMapEquiv hfg hg k`, and right-exactness of tensor products (`LinearMap.lTensor_exact`), we obtain the canonical `R`-linear map `exteriorPower.lineWedgeMap hfg hg k : L ⊗[R] ⋀[R]^k Q →ₗ[R] ⋀[R]^(k + 1) E` (requiring no flatness, finiteness, or injectivity hypotheses on `Q` or `f`) characterized by `lineWedgeMap_tmul_map` and `lineWedgeMap_tmul_ιMulti_comp`.
- Its image equals `LinearMap.ker (exteriorPower.map (k + 1) g)` (`exteriorPower.range_lineWedgeMap_eq_ker_map`), giving exactness `exteriorPower.exact_lineWedgeMap_map` and composition vanishing `exteriorPower.map_comp_lineWedgeMap_eq_zero`, together with base-change naturality `exteriorPower.equivBaseChange_lineWedgeMap` and the rank-`1` finite projective wrapper `exteriorPower.exact_lineWedgeMap_map_of_rankAtStalk_eq_one`.
3. **Left-exactness (injectivity of `lineWedgeMap`)**:
- When the short exact sequence `0 → L →[f] E →[g] Q → 0` splits (`g ∘ₗ s = LinearMap.id`), identifying `E ≃ₗ[R] L × Q` and projecting via `ExteriorAlgebra.prodEquivTensor` yields an explicit left inverse to `lineWedgeMap`, proving `exteriorPower.lineWedgeMap_injective_of_split` via the general product-wedge embedding.
- When `Q` is projective (`[Module.Projective R Q]`), `Module.projective_lifting_property` yields a global splitting and hence `exteriorPower.lineWedgeMap_injective_of_projective`.
- When `Q` is finite flat (`[Module.Finite R Q] [Module.Flat R Q]`), localizing at every maximal ideal `P` makes `R_P ⊗[R] Q` free (`Module.free_of_flat_of_isLocalRing`) and locally split, proving `exteriorPower.lineWedgeMap_injective_of_finite_flat` via `injective_of_isLocalized_maximal`.
4. **Non-vacuity and sharpness witnesses**:
- Positive witness on the split exact sequence `0 → ℤ → ℤ × ℤ → ℤ → 0` in degrees `k = 0` and `k = 1`, verifying non-vanishing, exactness, and injectivity of `lineWedgeMap`.
- Negative rank-`2` witness `0 → ℤ × ℤ →[id] ℤ × ℤ → 0 → 0`, showing `consWedgeTensor` fails to annihilate `(ℤ × ℤ) ⊗ kerMapSpan id 1` when the rank-`1` hypothesis on `L` is dropped.
- Negative torsion-quotient witness `0 → ℤ →[· 2] ℤ → ZMod 2 → 0`, showing `lineWedgeMap` fails injectivity at `k = 1` when `Q` is not flat.

**Main declarations**

- `exteriorPower.consWedgeTensor_comp_lTensor_kerMapSpan_eq_zero`, `exteriorPower.range_lTensor_kerMapSpan_le_ker_consWedgeTensor`, `exteriorPower.consWedgeTensor_comp_lTensor_kerMapSpan_eq_zero_of_rankAtStalk_eq_one`: vanishing of `consWedgeTensor f k` on `L ⊗ kerMapSpan f k` for invertible `L`.
- `exteriorPower.lineWedgeMap`, `exteriorPower.lineWedgeMap_def`, `exteriorPower.lineWedgeMap_comp_lTensor_map`, `exteriorPower.lineWedgeMap_tmul_map`, `exteriorPower.lineWedgeMap_tmul_ιMulti_comp`, `exteriorPower.lineWedgeMap_unique`, `exteriorPower.range_lineWedgeMap_eq_ker_map`, `exteriorPower.exact_lineWedgeMap_map`, `exteriorPower.map_comp_lineWedgeMap_eq_zero`, `exteriorPower.equivBaseChange_lineWedgeMap`, `exteriorPower.exact_lineWedgeMap_map_of_rankAtStalk_eq_one`: canonical filtration map `L ⊗[R] ⋀[R]^k Q →ₗ[R] ⋀[R]^(k + 1) E` and right-exactness.
- `exteriorPower.lineWedgeMap_injective_of_split`, `exteriorPower.lineWedgeMap_injective_of_projective`, `exteriorPower.lineWedgeMap_injective_of_finite_flat`: injectivity (short exactness) under splitting, projectivity of `Q`, or finiteness and flatness of `Q`.
- `exteriorPower.intSplitInl`, `exteriorPower.intSplitSnd`, `exteriorPower.lineWedgeMap_intSplit_zero_ne_zero`, `exteriorPower.lineWedgeMap_intSplit_one_ne_zero`, `exteriorPower.lineWedgeMap_intSplit_injective`, `exteriorPower.consWedgeTensor_id_int_prod_comp_lTensor_kerMapSpan_ne_zero`, `exteriorPower.intMulTwoHom`, `exteriorPower.intToZModTwoHom`, `exteriorPower.not_injective_lineWedgeMap_int_zmod_two`: positive and negative sharpness witnesses.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Pfaffian Adjugate, Arbitrary-Row Cofactor Expansion, and Jacobi Differential Formula

`PaperLib.LinearAlgebra.ExteriorPower.Pfaffian.Adjugate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/Pfaffian/Adjugate.lean) · 34 public theorems · 5 definitions · 845 lines

Building on `PaperLib.LinearAlgebra.ExteriorPower.Pfaffian.Principal`, this module develops the characteristic-free Pfaffian adjugate and the Fréchet differential calculus of `Matrix.pfaffian`:

- **Pfaffian adjugate (`Matrix.pfaffianAdjugate`)**: for any commutative ring `R` and any `2m × 2m` matrix `A`, `pfaffianAdjugate A` is the alternating `2m × 2m` matrix whose lower-triangular entry `(j, i)` (`i < j`) is the signed complementary principal sub-Pfaffian `(-1) ^ (j - i - 1) * A.principalSubPfaffian (univ \ {i, j})`, matching the evaluated formal partial derivative of the generic Pfaffian polynomial with respect to `X_{i, j}`.
- **Arbitrary-row expansion, repeated-row vanishing, and adjugate identities**: over every commutative ring `R`, any alternating matrix `A` expands along every row `i` as `A.pfaffian = ∑ k, pfaffianAdjugate A i k * A k i`, vanishes whenever two distinct rows coincide, and satisfies the left and right adjugate identities `pfaffianAdjugate A * A = A.pfaffian • 1` and `A * pfaffianAdjugate A = A.pfaffian • 1` (yielding `pfaffianAdjugate A = A.pfaffian • A⁻¹` whenever `IsUnit A.det`).
- **Jacobi differential formula for the Pfaffian**: over any nontrivially normed field `𝕜` (with `Matrix.Norms.Operator`), `Matrix.pfaffian` is everywhere Fréchet differentiable with derivative `H ↦ ∑ i, ∑ j, if i < j then pfaffianAdjugate A j i * H i j else 0`. For every alternating direction `H`, `2 • (pfaffianDerivLinearMap A H) = (pfaffianAdjugate A * H).trace` holds characteristic-freely over any commutative ring, yielding the classical trace formula `D Pf(A)(H) = (1 / 2) * trace (pfaffianAdjugate A * H)` (and along differentiable alternating maps and curves) whenever `[NeZero (2 : 𝕜)]`.

**Main declarations**

- `Matrix.EvenFinset.univ`, `Matrix.EvenFinset.val_univ`, `Matrix.EvenFinset.erasePair_comm`, `Matrix.principalSubPfaffian_univ`: full even index set and identification with `Matrix.pfaffian`.
- `Matrix.pfaffianAdjugate`, `Matrix.pfaffianAdjugate_def`, `Matrix.isAlternating_pfaffianAdjugate`, `Matrix.pfaffianAdjugate_apply_diag`, `Matrix.pfaffianAdjugate_apply_of_lt`, `Matrix.pfaffianAdjugate_apply_of_gt`, `Matrix.eval_pderiv_genericPrincipalSubPfaffian_univ`, `Matrix.pfaffianAdjugate_fin_two`, `Matrix.pfaffianAdjugate_smul`, `RingHom.map_pfaffianAdjugate`: characteristic-free Pfaffian adjugate and basic API.
- `Matrix.pfaffian_eq_sum_pfaffianAdjugate`, `Matrix.pfaffian_eq_zero_of_row_eq`, `Matrix.pfaffianAdjugate_mul`, `Matrix.mul_pfaffianAdjugate`, `Matrix.pfaffianAdjugate_eq_pfaffian_smul_inv`: arbitrary-row expansion, repeated-row vanishing, left/right adjugate identities, and inverse formula.
- `Matrix.pfaffianDerivLinearMap`, `Matrix.pfaffianDerivLinearMap_def`, `Matrix.pfaffianDerivLinearMap_apply`, `Matrix.two_nsmul_pfaffianDeriv_eq_trace`: algebraic Pfaffian derivative and characteristic-free doubled trace identity on alternating directions.
- `Matrix.pfaffianDerivCLM`, `Matrix.pfaffianDerivCLM_def`, `Matrix.pfaffianDerivCLM_apply`, `Matrix.hasFDerivAt_pfaffian`, `Matrix.differentiable_pfaffian`, `Matrix.fderiv_pfaffian_apply`, `Matrix.fderiv_pfaffian_apply_of_isAlternating`, `Matrix.fderiv_pfaffian_apply_inv_of_isAlternating`, `Matrix.isAlternating_fderiv_of_forall_isAlternating`, `Matrix.hasFDerivAt_pfaffian_of_isAlternating`, `Matrix.fderiv_pfaffian_comp_apply_of_isAlternating`, `Matrix.hasDerivAt_pfaffian_of_isAlternating`: Fréchet and 1-parameter Jacobi formulas for `Matrix.pfaffian`.
- `Matrix.exists_isAlternating_four_pfaffianAdjugate_mul_and_pfaffian_ne_zero`, `Matrix.exists_not_isAlternating_two_pfaffianAdjugate_mul_ne`: `[Nontrivial]` positive and hypothesis-sharpness witnesses.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Knuth 1995](https://doi.org/10.37236/1263), *Overlapping Pfaffians*


### Characteristic-Free Pfaffians: Divided-Power Functionals and Matrix Forms

`PaperLib.LinearAlgebra.ExteriorPower.Pfaffian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/Pfaffian/Basic.lean) · 21 public theorems · 4 definitions · 368 lines

For a commutative ring `R`, an `R`-module `M`, and a natural number `m`, every alternating `R`-bilinear form `ω : LinearMap.BilinForm R M` (`LinearMap.IsAlt ω`, i.e. `∀ x, ω x x = 0`) determines an alternating `2`-form `hω.toAlternatingMap : M [⋀^Fin 2]→ₗ[R] R` whose `m`-th divided exterior power `AlternatingMap.dividedPow hω.toAlternatingMap m : M [⋀^Fin (2 * m)]→ₗ[R] R` is defined over arbitrary commutative rings without dividing by `2` or `m!`. Descending along the universal alternating map `exteriorPower.ιMulti R (2 * m)` yields a canonical linear functional `exteriorPower.dividedPowDual hω : Module.Dual R (⋀[R]^(2 * m) M)`, and evaluating this functional on the top exterior generator of an ordered basis `b : Module.Basis (Fin (2 * m)) R M` defines the characteristic-free Pfaffian `LinearMap.IsAlt.pfaffian hω b : R`.

**Main declarations**

- `LinearMap.IsAlt.comp`: pullback preservation of `LinearMap.IsAlt` along a linear map.
- `exteriorPower.dividedPowDual`, `exteriorPower.dividedPowDual_def`, `exteriorPower.dividedPowDual_ιMulti`, `exteriorPower.dividedPowDual_comp`: canonical top-exterior linear functional induced by the `m`-th divided exterior power of an alternating bilinear form and its pullback naturality.
- `LinearMap.IsAlt.pfaffian`, `LinearMap.IsAlt.pfaffian_def`, `LinearMap.IsAlt.pfaffian_eq_dividedPow_apply`, `LinearMap.IsAlt.pfaffian_congr`, `LinearMap.IsAlt.dividedPow_apply_eq_pfaffian_mul_det`, `LinearMap.IsAlt.pfaffian_comp`, `LinearMap.IsAlt.pfaffian_change_basis`: characteristic-free Pfaffian of an alternating bilinear form with respect to a `Fin (2 * m)` basis, top-exterior determinant factorization, endomorphism pullback equivariance, and change-of-basis law.
- `Matrix.upperAltBilinForm`, `Matrix.upperAltBilinForm_def`, `Matrix.upperAltBilinForm_apply`, `Matrix.isAlt_upperAltBilinForm`, `Matrix.upperAltBilinForm_single_single`, `Matrix.upperAltBilinForm_zero`, `Matrix.upperAltBilinForm_smul`, `Matrix.upperAltBilinForm_eq_toBilin'_of_isAlt`, `Matrix.isAlt_toBilin'_of_isAlt`: strictly upper-triangular alternating bilinear form of a square matrix and agreement with `Matrix.toBilin'` on alternating matrices.
- `Matrix.pfaffian`, `Matrix.pfaffian_def`, `Matrix.pfaffian_eq_dividedPow_apply`, `Matrix.pfaffian_eq_of_isAlt`: characteristic-free matrix Pfaffian and agreement with the Pfaffian of `Matrix.toBilin' A` on alternating matrices.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Characteristic-Free Pfaffians: Symplectic Normal Forms, Cayley's Identity, and Char-2 Sharpness

`PaperLib.LinearAlgebra.ExteriorPower.Pfaffian.Cayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/Pfaffian/Cayley.lean) · 18 public theorems · 2 definitions · 543 lines

Building on `PaperLib.LinearAlgebra.ExteriorPower.Pfaffian.Congruence`, this module evaluates the Pfaffian on standard symplectic matrices and proves Cayley's determinant-square identity and odd-dimension alternating determinant vanishing over every commutative ring:

- **Standard symplectic matrices**: the block-sum symplectic matrix `Matrix.altSymplectic R m` with `Pf = 1` and `det = 1`, the split-block symplectic matrix `Matrix.splitSymplectic R m` with `Pf = (-1) ^ m.choose 2` and `det = 1`, and Mathlib's reindexed `Matrix.J (Fin m) R` with `Pf = (-1) ^ (m + m.choose 2)` (`Matrix.pfaffian_J_reindex`).
- **Cayley's determinant-square identity and odd-size vanishing**: over every commutative ring `R`, every alternating `2m × 2m` matrix `A` (`Aᵀ = -A` and `∀ i, A i i = 0`) satisfies `A.pfaffian ^ 2 = A.det` (`Matrix.pfaffian_sq_eq_det`), proved via the universal alternating matrix over `ℤ[X_{i<j}]` and symplectic normal form over its fraction field; every alternating `(2m + 1) × (2m + 1)` matrix satisfies `A.det = 0` (`Matrix.det_eq_zero_of_isAlt_odd`).
- **Characteristic-`2` separation and sharpness**: explicit witnesses over `ZMod 2` separating `Matrix.pfaffian` from raw exterior powers `AlternatingMap.wedgePow` and showing that the zero-diagonal hypothesis `∀ i, A i i = 0` cannot be omitted in `Matrix.pfaffian_sq_eq_det`.

**Main declarations**

- `Matrix.altSymplectic`, `Matrix.altSymplectic_def`, `Matrix.altSymplectic_zero`, `Matrix.transpose_altSymplectic`, `Matrix.altSymplectic_apply_self`, `Matrix.pfaffian_altSymplectic`, `Matrix.det_altSymplectic`: block-sum standard symplectic matrix `J_{2m}^{alt}` with `Pf = 1` and `det = 1`.
- `Matrix.splitSymplectic`, `Matrix.splitSymplectic_def`, `Matrix.transpose_splitSymplectic`, `Matrix.splitSymplectic_apply_self`, `Matrix.det_splitSymplectic`, `Matrix.pfaffian_splitSymplectic`, `Matrix.pfaffian_J_reindex`: split-block symplectic matrices `J_m` and reindexed `Matrix.J` with their Pfaffian sign formulas.
- `Matrix.pfaffian_sq_eq_det`, `Matrix.det_eq_zero_of_isAlt_odd`: Cayley's identity `A.pfaffian ^ 2 = A.det` for alternating `2m × 2m` matrices and odd-dimension alternating determinant vanishing over every commutative ring.
- `Matrix.pfaffian_splitSymplectic_two_zmod_two`, `Matrix.wedgePow_two_splitSymplectic_two_zmod_two`, `Matrix.exists_zmod_two_pfaffian_ne_zero_and_wedgePow_eq_zero`, `Matrix.exists_zmod_two_transpose_eq_neg_pfaffian_sq_ne_det`: characteristic-`2` separation and zero-diagonal sharpness witnesses.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Cayley 1849](https://doi.org/10.1515/crll.1849.38.93), *Sur les déterminants gauches. (Suite du Mémoire T. XXXII. p. 119).*


### Characteristic-Free Pfaffians: Low-Degree Formulas, Row Expansion, Congruence, and Block Sums

`PaperLib.LinearAlgebra.ExteriorPower.Pfaffian.Congruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/Pfaffian/Congruence.lean) · 18 public theorems · 1 definitions · 495 lines

Building on `PaperLib.LinearAlgebra.ExteriorPower.Pfaffian.Basic`, this module establishes the structural algebraic identities for `Matrix.pfaffian` over arbitrary commutative rings `R`:

- Explicit low-degree evaluations (`m = 0, 1, 2`), vanishing on positive-size zero matrices, scalar homogeneity `Pf(c • A) = c ^ m * Pf(A)`, the first-row Laplace-type expansion recurrence `Matrix.pfaffian_succ`, and ring-homomorphism base-change naturality `RingHom.map_pfaffian`.
- Congruence equivariance `Pf(Bᵀ * A * B) = det B * Pf(A)` for alternating matrices `A` (`Aᵀ = -A` and `∀ i, A i i = 0`) and its permutation-reindexing specialization `Matrix.pfaffian_submatrix_perm_of_isAlt`.
- Order-preserving block-diagonal direct sums `Matrix.blockDiagFin A₁ A₂` on `Fin (n₁ + n₂)`, determinant multiplicativity `Matrix.det_blockDiagFin`, and characteristic-free Pfaffian multiplicativity `Matrix.pfaffian_blockDiagFin`.

**Main declarations**

- `Matrix.pfaffian_zero_dim`, `Matrix.pfaffian_fin_two`, `Matrix.pfaffian_fin_four`, `Matrix.pfaffian_zero_succ`, `Matrix.pfaffian_smul`, `Matrix.pfaffian_succ`, `RingHom.map_pfaffian`: low-degree formulas, zero-matrix vanishing, scalar homogeneity, first-row expansion recurrence, and ring-homomorphism base change.
- `Matrix.transpose_transpose_mul_mul_of_isAlt`, `Matrix.diag_transpose_mul_mul_of_isAlt`, `Matrix.pfaffian_transpose_mul_mul`, `Matrix.pfaffian_submatrix_perm_of_isAlt`: congruence preservation of the alternating condition and congruence/permutation equivariance of the matrix Pfaffian.
- `Matrix.blockDiagFin`, `Matrix.blockDiagFin_def`, `Matrix.blockDiagFin_castAdd_castAdd`, `Matrix.blockDiagFin_natAdd_natAdd`, `Matrix.blockDiagFin_castAdd_natAdd`, `Matrix.blockDiagFin_natAdd_castAdd`, `Matrix.det_blockDiagFin`, `Matrix.pfaffian_blockDiagFin`: block-diagonal direct sums on `Fin` and multiplicativity of `det` and `pfaffian`.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Knuth 1995](https://doi.org/10.37236/1263), *Overlapping Pfaffians*


### Jacobi's Complementary Minor Identity for Pfaffians

`PaperLib.LinearAlgebra.ExteriorPower.Pfaffian.JacobiComplementary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/Pfaffian/JacobiComplementary.lean) · 19 public theorems · 1 definitions · 742 lines

Let `R` be a commutative ring and let `G` be a `2(k + m) × 2(k + m)` alternating matrix (`Gᵀ = -G` and `∀ i, G i i = 0`). This module establishes the characteristic-free Pfaffian analogue of Jacobi's complementary minor identity together with its congruence and jet-projection forms:

- **Inversion preserves the alternating property**: for any alternating `2m × 2m` matrix `G` with `IsUnit G.det`, `G.pfaffian` is a unit (`Matrix.isUnit_pfaffian_of_isUnit_det`), `(G⁻¹)ᵀ = -G⁻¹` (`Matrix.transpose_inv_of_isAlt`), and `∀ i, G⁻¹ i i = 0` (`Matrix.diag_inv_of_isAlt`, proved characteristic-freely via `Matrix.pfaffianAdjugate`).
- **Universal adjugate and inverse Jacobi identities**: partitioning `Fin (2 * (k + m))` into its initial block `e₁ : Fin (2 * k) → Fin (2 * (k + m))` and trailing block `e₂ : Fin (2 * m) → Fin (2 * (k + m))`, every alternating matrix `G` over any commutative ring satisfies `(-(pfaffianAdjugate G).submatrix e₂ e₂).pfaffian * G.pfaffian = G.pfaffian ^ m * (G.submatrix e₁ e₁).pfaffian` (`Matrix.pfaffian_neg_submatrix_pfaffianAdjugate_mul`), and whenever `IsUnit G.det`, `(-(G⁻¹.submatrix e₂ e₂)).pfaffian * G.pfaffian = (G.submatrix e₁ e₁).pfaffian` (`Matrix.pfaffian_neg_submatrix_inv_mul_pfaffian`), with field division forms `Matrix.pfaffian_submatrix_div_pfaffian_eq_pfaffian_neg_inv` and `Matrix.pfaffian_submatrix_div_pfaffian_eq_pfaffian_neg_inv_of_pfaffian_ne_zero`, plus the permutation-indexed complementary subset form `Matrix.pfaffian_neg_submatrix_inv_perm_mul_pfaffian`.
- **General congruence and complementary jet form**: if `G' = Pᵀ * G * P` with `IsUnit P.det` and `J : Matrix (Fin (2 * m)) (Fin (2 * (k + m))) R` satisfies `J * P = [0 | H]`, then `P.det * (-(J * G⁻¹ * Jᵀ)).pfaffian * G.pfaffian = H.det * (G'.submatrix e₁ e₁).pfaffian` (`Matrix.pfaffian_neg_mul_inv_mul_transpose_of_congr`), yielding `H.det * (G'.submatrix e₁ e₁).pfaffian / G.pfaffian = P.det * (-(J * G⁻¹ * Jᵀ)).pfaffian` over any field (`Matrix.det_mul_pfaffian_submatrix_congr_div_pfaffian`, and its unimodular specialization `Matrix.det_mul_pfaffian_submatrix_congr_div_pfaffian_of_det_eq_one`).
- **Non-vacuity and sign-sharpness witnesses**: an explicit non-block-diagonal `4 × 4` alternating matrix `Matrix.jacobiWitnessFour` over `ℚ` verifying that both sides of the identity equal `-1 / 3 ≠ 0`, and proving that omitting the minus sign on `-(G⁻¹.submatrix e₂ e₂)` fails for odd `m = 1`.

**Main declarations**

- `Matrix.isUnit_pfaffian_of_isUnit_det`, `Matrix.pfaffian_ne_zero_iff_det_ne_zero`, `Matrix.transpose_inv_of_isAlt`, `Matrix.diag_inv_of_isAlt`, `Matrix.isAlternating_inv`
- `Matrix.pfaffian_neg_submatrix_pfaffianAdjugate_mul`, `Matrix.pfaffian_neg_submatrix_inv_mul_pfaffian`, `Matrix.pfaffian_submatrix_div_pfaffian_eq_pfaffian_neg_inv`, `Matrix.pfaffian_submatrix_div_pfaffian_eq_pfaffian_neg_inv_of_pfaffian_ne_zero`, `Matrix.pfaffian_neg_submatrix_inv_perm_mul_pfaffian`
- `Matrix.pfaffian_neg_mul_inv_mul_transpose_of_congr`, `Matrix.det_mul_pfaffian_submatrix_congr_div_pfaffian`, `Matrix.det_mul_pfaffian_submatrix_congr_div_pfaffian_of_det_eq_one`
- `Matrix.jacobiWitnessFour`, `Matrix.jacobiWitnessFour_def`, `Matrix.transpose_jacobiWitnessFour`, `Matrix.diag_jacobiWitnessFour`, `Matrix.pfaffian_jacobiWitnessFour`, `Matrix.pfaffian_submatrix_div_pfaffian_jacobiWitnessFour`, `Matrix.pfaffian_submatrix_div_pfaffian_ne_pfaffian_inv_jacobiWitnessFour`

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Knuth 1995](https://doi.org/10.37236/1263), *Overlapping Pfaffians*


### Principal Sub-Pfaffians, Generic Partial Derivatives, Block-Diagonal Pfaffians, and Borderings

`PaperLib.LinearAlgebra.ExteriorPower.Pfaffian.Principal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/Pfaffian/Principal.lean) · 89 public theorems · 21 definitions · 1,438 lines

Building on `Matrix.pfaffian` (`PaperLib.LinearAlgebra.ExteriorPower.Pfaffian.Congruence`), `Matrix.IsAlternating` (`PaperLib.LinearAlgebra.Determinant.Pfaffian`), and `Matrix.ofStrictUpper` (`TauCeti.LinearAlgebra.Matrix.Alternating`), this module develops the characteristic-free calculus of principal sub-Pfaffians over arbitrary commutative rings `R`:

- **Even-cardinality index subsets (`Matrix.EvenFinset`)**: subsets of `Fin h` of even cardinality, exact cardinality `if h = 0 then 1 else 2 ^ (h - 1)`, constructors (`empty`, `pair`, `quad`, `mapCastSucc`, `erasePair`), and canonical order embeddings `EvenFinset.orderEmb`.
- **Strictly upper-triangular coordinates (`Matrix.StrictUpperIdx`)**: strict-upper index pairs of cardinality `h * (h - 1) / 2`, extraction `Matrix.strictUpperOfMatrix`, the characteristic-free submodule `Matrix.alternatingSubmodule`, its coordinate isomorphism `Matrix.strictUpperLinearEquivAlternating`, and dimension `h * (h - 1) / 2`.
- **Principal sub-Pfaffians (`Matrix.principalSubPfaffian`)**: low-degree evaluations (`empty`, `pair`, `quad`), zero-matrix evaluation, base change `RingHom.map_principalSubPfaffian`, `Fin.castSucc` restriction, and vanishing on alternating matrices with a zero row.
- **Generic skew-symmetric polynomial matrices and exact partial derivatives**: `Matrix.genericSkewMatrix`, `Matrix.genericPrincipalSubPfaffian`, evaluation specialization, and the exact signed closed-form partial derivative identity for all `i < j`.
- **Weighted `2 × 2` block-diagonal alternating matrices and symplectic symmetric-product space**: `Matrix.blockDiagSkew2` (specializing to `Matrix.symplecticBlockDiag`), principal sub-Pfaffian factorization on pair-closed subsets `Matrix.pairClosedOfBlockSet` and vanishing off them, `J * J = -1`, and the linear isomorphism from `Matrix.symplecticSymmSubmodule` to `Matrix.symmMatrixSubmodule` of dimension `m * (2 * m + 1)`.
- **Bordered skew-symmetric matrices (`Matrix.borderSkewMatrix`)**: preservation of `Matrix.IsAlternating`, vanishing at `y = 0` on subsets containing `Fin.last s`, and exact first-order border-derivative evaluations on size-`2` and size-`4` subsets.

**Main declarations**

- `Matrix.EvenFinset`, `Matrix.EvenFinset.empty`, `Matrix.EvenFinset.pair`, `Matrix.EvenFinset.quad`, `Matrix.EvenFinset.mapCastSucc`, `Matrix.EvenFinset.erasePair`, `Matrix.EvenFinset.orderEmb`, `Matrix.card_evenFinset`, `Matrix.card_evenFinset_of_pos`.
- `Matrix.StrictUpperIdx`, `Matrix.card_strictUpperIdx`, `Matrix.strictUpperOfMatrix`, `Matrix.ofStrictUpper_smul`, `Matrix.alternatingSubmodule`, `Matrix.strictUpperLinearEquivAlternating`, `Matrix.finrank_alternatingSubmodule`.
- `Matrix.principalSubPfaffian`, `Matrix.principalSubPfaffian_def`, `Matrix.principalSubPfaffian_empty`, `Matrix.principalSubPfaffian_pair`, `Matrix.principalSubPfaffian_quad`, `Matrix.principalSubPfaffian_zero`, `RingHom.map_principalSubPfaffian`, `Matrix.principalSubPfaffian_submatrix_castSucc`, `Matrix.pfaffian_eq_zero_of_row_zero`.
- `Matrix.genericSkewMatrix`, `Matrix.genericPrincipalSubPfaffian`, `Matrix.eval_genericPrincipalSubPfaffian`, `Matrix.pderiv_genericPrincipalSubPfaffian_of_notMem`, `Matrix.pderiv_genericPrincipalSubPfaffian_of_mem`, `Matrix.eval_pderiv_genericPrincipalSubPfaffian_of_mem`, `Matrix.pderiv_genericPrincipalSubPfaffian_empty`, `Matrix.pderiv_genericPrincipalSubPfaffian_pair`, `Matrix.pderiv_genericPrincipalSubPfaffian_quad`.
- `Matrix.blockDiagSkew2`, `Matrix.isAlternating_blockDiagSkew2`, `Matrix.blockDiagSkew2_ones_eq_symplecticBlockDiag`, `Matrix.symplecticBlockDiag_mul_symplecticBlockDiag`, `Matrix.isUnit_det_symplecticBlockDiag`, `Matrix.pfaffian_blockDiagSkew2`, `Matrix.pairClosedOfBlockSet`, `Matrix.principalSubPfaffian_blockDiagSkew2_pairClosed`, `Matrix.principalSubPfaffian_blockDiagSkew2_of_not_pairClosed`, `Matrix.symmMatrixSubmodule`, `Matrix.upperTriLinearEquivSymm`, `Matrix.finrank_symmMatrixSubmodule`, `Matrix.symplecticSymmSubmodule`, `Matrix.symplecticSymmLinearEquiv`, `Matrix.finrank_symplecticSymmSubmodule`.
- `Matrix.borderSkewMatrix`, `Matrix.isAlternating_borderSkewMatrix`, `Matrix.principalSubPfaffian_borderSkewMatrix_mapCastSucc`, `Matrix.principalSubPfaffian_borderSkewMatrix_zero_of_last_mem`, `Matrix.eval_pderiv_borderSkewMatrix_pair_last`, `Matrix.eval_pderiv_borderSkewMatrix_quad_last`, `Matrix.eval_pderiv_borderSkewMatrix_zero_castSucc_of_last_mem`.
- `Matrix.exists_principalSubPfaffian_ne_zero_and_eq_zero`, `Matrix.exists_mem_symplecticSymmSubmodule_ne_zero`, `Matrix.exists_notMem_symplecticSymmSubmodule`.

**Sources**: Bourbaki 2007, *Algèbre. Chapitre IX*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Knuth 1995](https://doi.org/10.37236/1263), *Overlapping Pfaffians*; [Herzog & Trung 1992](https://doi.org/10.1016/0001-8708(92)90050-u), *Gröbner bases and multiplicity of determinantal and pfaffian ideals*


### Kodiyalam–Lam–Swan Radical Theorem for Alternating Matrices

`PaperLib.LinearAlgebra.ExteriorPower.Pfaffian.Radical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/Pfaffian/Radical.lean) · 45 public theorems · 11 definitions · 1,465 lines

Over an arbitrary commutative ring `R` (with no assumption on `2` being invertible or regular), this module develops the characteristic-free theory of principal determinantal ideals, principal Pfaffian ideals, minor monotonicity, congruence Schur-complement reduction over fields, and the Kodiyalam–Lam–Swan (KLS) radical equalities for alternating matrices (`Matrix.IsAlternating`):

1. **Principal minors and principal Pfaffian ideals**: `Matrix.principalMinors`, `Matrix.principalDeterminantalIdeal`, `Matrix.principalPfaffians`, `Matrix.principalPfaffianIdeal`, and Cayley's equality `(A.principalDeterminantalIdeal (2 * l)).radical = (A.principalPfaffianIdeal l).radical` for every alternating matrix `A`.
2. **Minor monotonicity and matrix operations**: `Matrix.determinantalIdeal_succ_le` (`A.determinantalIdeal (t + 1) ≤ A.determinantalIdeal t` via row-`0` Laplace expansion), transpose/reindexing invariance, and left/right multiplication containment `(X * A).determinantalIdeal t ≤ A.determinantalIdeal t`.
3. **Congruence Schur-complement reduction over a field**: if `A : Matrix (Fin m) (Fin m) K` is alternating over a field `K` and `A i₀ j₀ ≠ 0` with `i₀ < j₀`, then `A` is congruent via a matrix `P` with `P.det = 1` to `[[0, A i₀ j₀], [-A i₀ j₀, 0]] ⊕ A_tilde`, where `A_tilde` is `(m - 2) × (m - 2)` alternating, principal minors containing `{i₀, j₀}` scale by `(A i₀ j₀) ^ 2`, and any nonzero `(2 * l - 1)`-minor of `A` (`2 ≤ l`) yields a nonzero `(2 * l - 3)`-minor of `A_tilde`.
4. **Field minor-to-principal-minor theorem and KLS radical equalities**: over any field `K`, an alternating matrix with a nonzero `(2 * l - 1)`-minor (`1 ≤ l`) has a nonzero principal `(2 * l)`-minor and principal `(2 * l)`-Pfaffian. Dualizing via prime ideals and `FractionRing (R ⧸ P)` proves over every commutative ring `R` that
- `(A.determinantalIdeal (2 * l)).radical = (A.principalDeterminantalIdeal (2 * l)).radical`,
- `(A.determinantalIdeal (2 * l)).radical = (A.principalPfaffianIdeal l).radical`, and
- `(A.determinantalIdeal (2 * l)).radical = (A.determinantalIdeal (2 * l - 1)).radical` (for `1 ≤ l`).
5. **Domain-authentic and characteristic-`2` witnesses**: `[Nontrivial]` witnesses over arbitrary commutative rings and explicit characteristic-`2` witnesses over `ZMod 2` demonstrating both non-vacuity and sharpness of `Matrix.IsAlternating`.

**Main declarations**

- `Matrix.principalMinors`, `Matrix.principalMinors_def`, `Matrix.mem_principalMinors_iff`, `Matrix.det_submatrix_mem_principalMinors`, `Matrix.principalMinors_subset_tMinors`, `Matrix.principalDeterminantalIdeal`, `Matrix.principalDeterminantalIdeal_def`, `Matrix.det_submatrix_mem_principalDeterminantalIdeal`, `Matrix.principalDeterminantalIdeal_le_iff`, `Matrix.principalDeterminantalIdeal_zero`, `Matrix.principalDeterminantalIdeal_le_determinantalIdeal`.
- `Matrix.principalPfaffians`, `Matrix.principalPfaffians_def`, `Matrix.mem_principalPfaffians_iff`, `Matrix.principalSubPfaffian_mem_principalPfaffians`, `Matrix.principalPfaffianIdeal`, `Matrix.principalPfaffianIdeal_def`, `Matrix.principalSubPfaffian_mem_principalPfaffianIdeal`, `Matrix.principalPfaffianIdeal_le_iff`, `Matrix.principalPfaffianIdeal_zero`, `Matrix.principalDeterminantalIdeal_two_mul_radical_eq_pfaffian`.
- `Matrix.determinantalIdeal_succ_le`, `Matrix.determinantalIdeal_antitone`, `Matrix.determinantalIdeal_transpose`, `Matrix.determinantalIdeal_reindex`, `Matrix.determinantalIdeal_mul_left_le`, `Matrix.determinantalIdeal_mul_right_le`.
- `Matrix.erasePairOrderEmb`, `Matrix.exists_congr_schurComplement_of_isAlternating`, `Matrix.exists_principalMinor_two_mul_ne_zero_of_isAlternating`, `Matrix.exists_principalPfaffian_ne_zero_of_isAlternating`.
- `Matrix.determinantalIdeal_two_mul_radical_eq_principal`, `Matrix.determinantalIdeal_two_mul_radical_eq_pfaffian`, `Matrix.determinantalIdeal_two_mul_radical_eq_sub_one`.
- `Matrix.exists_isAlternating_radical_witness`, `Matrix.exists_zmod_two_isAlternating_radical_witness`, `Matrix.exists_zmod_two_not_isAlternating_radical_ne`.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Bourbaki 2007, *Algèbre. Chapitre IX*; [Kodiyalam, Lam & Swan 2008](https://doi.org/10.1090/conm/456/08883), *Determinantal ideals, Pfaffian ideals, and the principal minor theorem*; [Herzog & Trung 1992](https://doi.org/10.1016/0001-8708(92)90050-u), *Gröbner bases and multiplicity of determinantal and pfaffian ideals*; [Abeasis & Del Fra 1980](https://doi.org/10.1016/0001-8708(80)90046-8), *Young diagrams and ideals of Pfaffians*


### Pure 2-Wedges, the Plücker Plane Bijection, and Projective Pure-Wedge Avoidance

`PaperLib.LinearAlgebra.ExteriorPower.PureWedgeAvoidance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/PureWedgeAvoidance.lean) · 36 public theorems · 3 definitions · 862 lines

Over any field `F` and `F`-vector space `A`, this module studies the projective pure-wedge locus `exteriorPower.pureWedgeSet F A ⊆ ℙ F (⋀[F]^2 A)` (the Plücker image of the Grassmannian $\mathrm{Gr}(2, A)$) and proves projective subspace and surjective linear-map avoidance of `pureWedgeSet F A` over arbitrary finite fields when `4 ≤ Module.finrank F A`.

**Main declarations**

- `exteriorPower.ιMulti_two_ne_zero_iff_linearIndependent`, `exteriorPower.ιMulti_two_eq_zero_iff`, `exteriorPower.mem_span_pair_iff_ιMulti_three_eq_zero`, `exteriorPower.exists_units_smul_ιMulti_eq_iff_span_eq`, `exteriorPower.exists_units_smul_ιMulti_two_eq_iff_span_eq`, `exteriorPower.mk_ιMulti_eq_mk_ιMulti_iff_span_eq`: linear independence, `2`-plane recovery, and projective proportionality characterizations of pure wedges.
- `exteriorPower.pureWedgeSet`, `exteriorPower.pureWedgeSet_def`, `exteriorPower.mem_pureWedgeSet_iff`, `exteriorPower.mem_pureWedgeSet_iff_pair`, `exteriorPower.mk_ιMulti_mem_pureWedgeSet`, `exteriorPower.mk_mem_pureWedgeSet_iff`: projective locus of nonzero pure `2`-wedges and its membership API.
- `exteriorPower.planeEquivPureWedgeSet`, `exteriorPower.coe_planeEquivPureWedgeSet_apply_span`, `exteriorPower.coe_planeEquivPureWedgeSet_symm_mk`, `exteriorPower.coe_planeEquivPureWedgeSet_symm_mk_pair`: canonical Plücker bijection between `2`-dimensional subspaces of `A` and `pureWedgeSet F A`.
- `exteriorPower.natCard_pureWedgeSet`, `exteriorPower.mul_natCard_pureWedgeSet`, `exteriorPower.natCard_pureWedgeSet_eq_div`, `exteriorPower.natCard_pureWedgeSet_lt`: finite-field cardinality formulas and strict projective-space upper bound for `pureWedgeSet F A`.
- `exteriorPower.forall_apply_ιMulti_two_ne_zero_iff_eq_zero_iff`, `exteriorPower.forall_apply_ιMulti_two_ne_zero_iff_not_linearIndependent`, `exteriorPower.exists_subspace_disjoint_pureWedgeSet`, `exteriorPower.exists_submodule_avoiding_pureWedge`, `exteriorPower.exists_surjective_linearMap_avoiding_pureWedge`, `exteriorPower.exists_surjective_linearMap_avoiding_pureWedge_fin`, `exteriorPower.exists_alternatingMap_avoiding_linearIndependent`, `exteriorPower.exists_surjective_linearMap_avoiding_pureWedge_zmod`: projective, submodule, surjective linear-map, coordinate-space, alternating-map, and prime-field pure-wedge avoidance theorems.
- `exteriorPower.exists_ιMulti_two_eq_of_finrank_le_three`, `exteriorPower.pureWedgeSet_eq_univ_of_finrank_le_three`, `exteriorPower.pureWedgeSet_ne_univ_of_four_le_finrank`, `exteriorPower.pureWedgeSet_eq_univ_iff`, `exteriorPower.not_disjoint_pureWedgeSet_of_finrank_le_three`, `exteriorPower.exists_ιMulti_two_ne_zero_ker_of_not_injective_of_finrank_le_three`, `exteriorPower.exists_ιMulti_two_ne_zero_ker_of_finrank_lt_of_finrank_eq_three`: dimension sharpness at `Module.finrank F A ≤ 3` and Plücker properness for `4 ≤ Module.finrank F A`.
- `exteriorPower.natCard_pureWedgeSet_fin_four_zmod_three`, `exteriorPower.exists_mem_and_notMem_pureWedgeSet_fin_four_zmod_three`, `exteriorPower.exists_surjective_linearMap_avoiding_pureWedge_fin_four_zmod_three`: concrete examples on `Fin 4 → ZMod 3`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*; [Lidl & Niederreiter 1994](https://doi.org/10.1017/cbo9781139172769), *Introduction to Finite Fields and their Applications*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics, Volume 1*


### Right-Exact Presentations and Quotient Isomorphisms of Exterior Powers

`PaperLib.LinearAlgebra.ExteriorPower.RightExact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/RightExact.lean) · 31 public theorems · 8 definitions · 496 lines

Given a commutative ring `R` and `R`-modules `U`, `M`, and `P`, this module develops Bourbaki's characteristic-free right-exact quotient presentation of exterior powers `⋀[R]^n M`, building on `Mathlib.LinearAlgebra.ExteriorPower.Basic` and `TauCeti.LinearAlgebra.ExteriorPower.Basic`:

1. **Kernel-span submodule and left-insertion exterior tensor homomorphism**:
- `exteriorPower.kerMapSpan f n : Submodule R (⋀[R]^n M)`: the `R`-submodule generated by pure `n`-fold wedges `ιMulti R n m` containing at least one entry in `LinearMap.range f`.
- `exteriorPower.wedgeLeftLinear R M k` and `exteriorPower.consWedgeTensor f k`: the bundled `R`-bilinear left-wedge operator and the induced `R`-linear tensor homomorphism `U ⊗[R] ⋀[R]^k M →ₗ[R] ⋀[R]^(k + 1) M` sending `u ⊗ₜ ω ↦ f u ∧ ω`, whose range equals `exteriorPower.kerMapSpan f (k + 1)` (`exteriorPower.range_consWedgeTensor_eq_kerMapSpan`).
2. **Vanishing under composable maps and Bourbaki's right-exact presentation**:
- `exteriorPower.kerMapSpan_le_ker_map_of_comp_eq_zero` and `exteriorPower.map_comp_consWedgeTensor_eq_zero`: vanishing of `kerMapSpan f n` and `consWedgeTensor f k` along composable maps satisfying `g ∘ₗ f = 0`.
- `exteriorPower.ker_map_eq_kerMapSpan_of_exact`, `exteriorPower.quotientKerMapEquiv`, and `exteriorPower.exact_consWedgeTensor_map`: for any exact sequence `U →[f] M →[g] P → 0`, `LinearMap.ker (exteriorPower.map n g) = kerMapSpan f n`, `⋀[R]^n g` descends to a canonical `R`-linear equivalence `(⋀[R]^n M ⧸ kerMapSpan f n) ≃ₗ[R] ⋀[R]^n P`, and `U ⊗[R] ⋀[R]^k M →[consWedgeTensor f k] ⋀[R]^(k + 1) M →[map (k + 1) g] ⋀[R]^(k + 1) P` is exact (with submodule-quotient specializations `exteriorPower.ker_map_mkQ`, `exteriorPower.quotientKerMapMkQEquiv`, and `exteriorPower.exact_consWedgeTensor_mkQ`).
3. **Failure of left-exactness for non-split injective maps**:
- `exteriorPower.doubleFirstHom : (ℤ × ZMod 2) →ₗ[ℤ] (ℤ × ZMod 2)` sending `(a, x) ↦ (2 * a, x)` is injective (`exteriorPower.doubleFirstHom_injective`), yet `(1, 0) ∧ (0, 1) ≠ 0` in `⋀[ℤ]^2 (ℤ × ZMod 2)` (`exteriorPower.ιMulti_two_int_prod_zmod_two_ne_zero`) maps to `0` under `exteriorPower.map 2 doubleFirstHom` (`exteriorPower.map_two_doubleFirstHom_apply_eq_zero`), proving `¬ Function.Injective (exteriorPower.map 2 doubleFirstHom)`.

**Main declarations**

- `exteriorPower.kerMapSpan`: `R`-submodule of `⋀[R]^n M` spanned by pure wedges with at least one slot in the range of `f`.
- `exteriorPower.wedgeLeftLinear`, `exteriorPower.consWedgeTensor`, `exteriorPower.range_consWedgeTensor_eq_kerMapSpan`: bundled `R`-bilinear left-wedge operator and left-insertion tensor map `U ⊗[R] ⋀[R]^k M →ₗ[R] ⋀[R]^(k + 1) M` spanning `kerMapSpan f (k + 1)`.
- `exteriorPower.kerMapSpan_le_ker_map_of_comp_eq_zero`, `exteriorPower.map_comp_consWedgeTensor_eq_zero`: kernel-span containment and composition vanishing when `g ∘ₗ f = 0`.
- `exteriorPower.ker_map_eq_kerMapSpan_of_exact`, `exteriorPower.quotientKerMapEquiv`, `exteriorPower.exact_consWedgeTensor_map`, `exteriorPower.ker_map_mkQ`, `exteriorPower.quotientKerMapMkQEquiv`, `exteriorPower.exact_consWedgeTensor_mkQ`: Bourbaki's right-exact presentation and canonical quotient isomorphisms of exterior powers.
- `exteriorPower.doubleFirstHom`, `exteriorPower.doubleFirstHom_injective`, `exteriorPower.ιMulti_two_int_prod_zmod_two_ne_zero`, `exteriorPower.map_two_doubleFirstHom_apply_eq_zero`, `exteriorPower.not_injective_map_two_doubleFirstHom`, `exteriorPower.exists_injective_not_injective_exteriorPower_map_two`: explicit non-split injective `ℤ`-linear endomorphism on `ℤ × ZMod 2` whose exterior square fails to be injective.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Infinitesimal Traces, the Sylvester–Franke Theorem, and Kernels of Exterior Maps

`PaperLib.LinearAlgebra.ExteriorPower.SylvesterFranke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/SylvesterFranke.lean) · 14 public theorems · 1 definitions · 569 lines

Let `R` be a commutative ring and `M` an `R`-module. An endomorphism `f : M →ₗ[R] M` acts on the `d`-th exterior power `⋀[R]^d M` in two complementary ways: infinitesimally as the Lie derivation representation `exteriorPower.lieMap d f`, and multiplicatively as the functorial exterior map `exteriorPower.map d f` (represented in standard coordinates by the compound matrix `Matrix.compound d A`).

**Main declarations**

- `exteriorPower.lieMap_zero`, `exteriorPower.trace_lieMap_zero`: vanishing of the degree-zero infinitesimal exterior derivation action and its trace.
- `Module.Basis.trace_exteriorPower_lieMap_succ`, `Module.Basis.trace_exteriorPower_lieMap`, `Module.Basis.trace_exteriorPower_lieMap_of_lt`: trace of `exteriorPower.lieMap` on a module with a finite basis `b` and above-rank vanishing when `Fintype.card I < d`.
- `Matrix.det_compound_eq_det_exteriorPower_map`: equality between `(Matrix.compound k A).det` and `LinearMap.det (exteriorPower.map k A.toLin')`.
- `exteriorPower.det_map_zero`, `Matrix.det_compound_of_lt`, `Module.Basis.det_exteriorPower_map_of_lt`: boundary determinant formulas at `k = 0` and above the basis cardinality (`n < k`), complementing `Matrix.map_compound`, `Matrix.det_compound_zero`, `Matrix.det_compound`, and `Module.Basis.det_exteriorPower_map` from `PaperLib.LinearAlgebra.Determinant.Compound`.
- `Module.Basis.exteriorPower_map_linearMap_eq_id_iff_of_lt`, `Module.Basis.exteriorPower_map_eq_id_iff_of_lt`: characterization of the kernel of `exteriorPower.map k` for arbitrary `k ≥ 1` when `(k + 1 : ℕ) ≤ ENat.card ι`.
- `Module.Basis.exteriorPower_map_top_eq_id_of_det_eq_one`, `exteriorPower.exists_map_two_eq_id_not_smul_id_fin_two`, `exteriorPower.exists_map_three_eq_id_ne_id_ne_neg_id_zmod_seven`: rank-bound sharpness and nontrivial root-of-unity witnesses.

**Sources**: [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Tornheim 1952](https://doi.org/10.2307/2306811), *The Sylvester-Franke Theorem*


### Weitzenböck–Gautheron decomposability and trivector Plücker criteria on exterior powers

`PaperLib.LinearAlgebra.ExteriorPower.WeitzenbockDecomposability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/ExteriorPower/WeitzenbockDecomposability.lean) · 15 public theorems · 2 definitions · 1,390 lines

For a module `V` over a commutative ring `R`, this module defines the dual interior product `exteriorPower.interiorDual R r : Module.Dual R V →ₗ[R] ⋀[R]^(r + 1) V →ₗ[R] ⋀[R]^r V` via `CliffordAlgebra.contractLeft` for the zero quadratic form and develops the classical quadratic decomposability criteria for multivectors.

**Main declarations**

- `exteriorPower.interiorDual`, `exteriorPower.coe_interiorDual`, `exteriorPower.interiorDual_ιMulti`, `exteriorPower.pairingDual_ιMulti_interiorDual`, `exteriorPower.interiorDual_self`, `exteriorPower.interiorDual_comm`, `exteriorPower.interiorDual_wedge_one`: dual interior contraction `V* → ⋀^(r + 1) V → ⋀^r V`, its alternating deletion formula, determinant-pairing adjointness, square-zero and anticommutativity laws, and graded derivation identity on `1`-vector wedges.
- `exteriorPower.contract_wedge_interiorDual_add_eq_zero_one`: sharpness of `2 ≤ r` showing that every bivector satisfies the `r = 1` Weitzenböck quadratic identity.
- `exteriorPower.contract_wedge_interiorDual_add_eq_zero_of_mem_range_ιMulti`, `exteriorPower.eq_ιMulti_of_contract_wedge_interiorDual_add_eq_zero`, `exteriorPower.mem_range_ιMulti_of_contract_wedge_interiorDual_add_eq_zero`, `exteriorPower.mem_range_ιMulti_iff_contract_wedge_interiorDual_add_eq_zero`: normalized Weitzenböck reconstruction and the Weitzenböck–Gautheron decomposability equivalence.
- `exteriorPower.mem_range_ιMulti_three_iff_forall_wedge_interiorDual_eq_zero`: trivector Plücker decomposability equivalence on `⋀[K]^3 V`.
- `exteriorPower.not_mem_range_ιMulti_two_of_wedge_self_ne_zero`, `exteriorPower.bivector_three_term_not_mem_range_ιMulti`, `exteriorPower.common_prefix_two_plane_sum_not_mem_range_ιMulti`: non-decomposability criteria for sums of pure wedges.

**Sources**: [Marcus 1973](https://openalex.org/W1543073047), *Finite Dimensional Multilinear Algebra, Part I*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*


