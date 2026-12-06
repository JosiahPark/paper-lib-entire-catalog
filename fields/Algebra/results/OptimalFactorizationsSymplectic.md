# Optimal Factorizations Symplectic

Area `PaperLib.Algebra.OptimalFactorizationsSymplectic` of DeepMind's PaperLib: 7 modules, 267 public theorems, 22 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `OptimalShear` | 21 | Optimal Universal Symplectic Shear Factorizations over Fields |
| `ShearObstruction` | 18 | Short Symplectic Shear Words and Obstructions at Lengths 2, 3, and 4 |
| `SymmetricProduct` | 30 | Symmetric Intertwiners and Factorization into Two Symmetric Matrices |
| `SymplecticShear` | 76 | Symplectic Shears and Alternating Normal Forms |
| `SymplecticStiefel` | 38 | Symplectic Stiefel Spaces, Symplectic Pseudo-Inverses, and Homogeneous Quotients |
| `TransvectionGeneration` | 28 | Universal Symplectic Transvection Generation and Rank-One Reflectors |
| `TransvectionLength` | 56 | Symplectic Transvections, Rank Lower Bounds, and the Isotropic-Defect Obstruction |

### Optimal Universal Symplectic Shear Factorizations over Fields

`PaperLib.Algebra.OptimalFactorizationsSymplectic.OptimalShear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/OptimalFactorizationsSymplectic/OptimalShear.lean) · 21 public theorems · 0 definitions · 536 lines

Over an arbitrary field `K` and a finite index type `l`, the short-word symplectic shear obstructions from `PaperLib.Algebra.OptimalFactorizationsSymplectic.ShearObstruction` are globally sharp:

- **Levi block-diagonal four-shear factorization**: every block-diagonal symplectic matrix `fromBlocks P 0 0 D ∈ symplecticGroup l K` admits both `lulu` and `ulul` four-shear decompositions obtained from a two-factor symmetric decomposition `D - 1 = S₁ * T₂`, and has exact shear word length `4` whenever `P ≠ 1`.
- **Upper-shear pivoting and the universal five-shear theorem**: left multiplication by a suitable upper symplectic shear `upperSymplecticShear X` renders the upper-left block invertible, yielding symplectic block Gaussian elimination and universal five-shear `ululu` and `lulul` factorizations for every `M ∈ symplecticGroup l K` (hence `symplecticShearLength M ≤ 5`).
- **Sharp optimal shear diameter across all dimensions and fields**: when `Unique l`, every `M ∈ symplecticGroup l K` has both `ulul` and `lulu` four-shear factorizations (`symplecticShearLength M ≤ 4`), and three shears suffice universally if and only if every unit `u : Kˣ` equals `1`; when `2 ≤ Fintype.card l`, there exists `M ∈ symplecticGroup l K` with `symplecticShearLength M = 5`; consequently, four shears suffice universally across `symplecticGroup l K` if and only if `Fintype.card l ≤ 1`.
- **Coordinate rank-one shear-to-transvection bridges**: symplectic transvections supported on one summand of `l ⊕ l` coincide with rank-one upper and lower symplectic shears.

**Main declarations**

- `Matrix.symplecticTransvection_inl_eq_upperSymplecticShear`, `Matrix.symplecticTransvection_inr_eq_lowerSymplecticShear`: coordinate rank-one symplectic transvections rewritten as `Matrix.upperSymplecticShear` and `Matrix.lowerSymplecticShear`.
- `SymplecticGroup.lulu_fromBlocks_diagonal`, `SymplecticGroup.exists_lulu_fromBlocks_diagonal`, `SymplecticGroup.exists_ulul_fromBlocks_diagonal`, `SymplecticGroup.hasSymplecticShearFactorization_four_fromBlocks_diagonal`, `SymplecticGroup.symplecticShearLength_fromBlocks_diagonal_eq_four`: constructive and existential four-shear decompositions and exact word length `4` of nontrivial Levi block-diagonal elements.
- `SymplecticGroup.exists_isSymm_isUnit_toBlocks₁₁_add_mul`, `SymplecticGroup.exists_five_shear_ululu`, `SymplecticGroup.exists_five_shear_lulul`, `SymplecticGroup.hasSymplecticShearFactorization_five`, `SymplecticGroup.symplecticShearLength_le_five`: upper-shear pivoting to an invertible leading block and universal five-shear factorizations in both alternating parities.
- `SymplecticGroup.fromBlocks_scalar_mem_symplecticGroup`, `SymplecticGroup.exists_four_shear_ulul_of_unique`, `SymplecticGroup.exists_four_shear_lulu_of_unique`, `SymplecticGroup.hasSymplecticShearFactorization_four_of_unique`, `SymplecticGroup.symplecticShearLength_le_four_of_unique`, `SymplecticGroup.symplecticShearLength_fromBlocks_scalar_eq_four_of_unique`, `SymplecticGroup.forall_hasSymplecticShearFactorization_three_iff_of_unique`, `SymplecticGroup.exists_mem_symplecticShearLength_eq_five`, `SymplecticGroup.forall_hasSymplecticShearFactorization_four_iff`: sharp uniform shear diameter across `Unique l`, `2 ≤ Fintype.card l`, and arbitrary finite index types `l`.

**Sources**: [Dopico & Johnson 2009](https://doi.org/10.1137/060678221), *Parametrization of the matrix symplectic group and applications*; [O'Meara 1978](https://doi.org/10.1090/surv/016), *Symplectic Groups*; [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*; [Taussky & Zassenhaus 1959](https://doi.org/10.2140/pjm.1959.9.893), *On the similarity transformation between a matrix and its transpose*


### Short Symplectic Shear Words and Obstructions at Lengths 2, 3, and 4

`PaperLib.Algebra.OptimalFactorizationsSymplectic.ShearObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/OptimalFactorizationsSymplectic/ShearObstruction.lean) · 18 public theorems · 0 definitions · 447 lines

Building on the symplectic shear API and alternating normal forms from `PaperLib.Algebra.OptimalFactorizationsSymplectic.SymplecticShear`, this module establishes exact characterizations, constructive formulas, and algebraic obstructions for short symplectic shear words of lengths $2$, $3$, and $4$ over an arbitrary commutative ring $R$ and finite index type $l$:

- **Length $2$**: a symplectic matrix $M \in \mathrm{symplecticGroup}\, l\, R$ factors as at most two symplectic shears if and only if $M_{11} = 1$ or $M_{22} = 1$. Consequently, the standard skew-symmetric matrix $J$ has exact symplectic shear length $3$ whenever $l$ is nonempty and $R$ is nontrivial.
- **Length $3$**: constructive `ulu` and `lul` factorizations when $M_{21}$ or $M_{12}$ is a symmetric unit, paired with the necessary symmetry and off-diagonal vanishing rigidity that obstructs every nontrivial Levi block-diagonal matrix $\mathrm{fromBlocks}\, A\, 0\, 0\, D$ with $A \ne 1$ from having shear length $\le 3$.
- **Length $4$**: any matrix of shear length $\le 4$ over a ring satisfies $(M_{21} - Y M_{11})^T = M_{21} - Y M_{11}$ for some symmetric $Y$ or $(M_{12} - X M_{22})^T = M_{12} - X M_{22}$ for some symmetric $X$. In particular, any anti-diagonal symplectic block matrix $\mathrm{fromBlocks}\, 0\, B\, C\, 0$ with $C$ non-symmetric cannot be written as a product of at most $4$ symplectic shears, realized whenever $|l| \ge 2$ and $R$ is nontrivial via elementary transvections.

**Main declarations**

- `SymplecticGroup.exists_upper_mul_lower_iff`, `SymplecticGroup.exists_lower_mul_upper_iff`, `SymplecticGroup.hasSymplecticShearFactorization_two_iff`, `SymplecticGroup.symplecticShearLength_J`: exact length-$2$ characterization and exact shear length $3$ of $J$.
- `SymplecticGroup.ulu_of_isSymm_toBlocks₂₁`, `SymplecticGroup.lul_of_isSymm_toBlocks₁₂`, `SymplecticGroup.exists_ulu_of_isSymm_of_isUnit_toBlocks₂₁`, `SymplecticGroup.exists_lul_of_isSymm_of_isUnit_toBlocks₁₂`, `Matrix.isSymm_or_isSymm_of_hasSymplecticShearFactorization_three`, `Matrix.not_hasSymplecticShearFactorization_three_fromBlocks_diagonal`, `SymplecticGroup.exists_mem_fromBlocks_diagonal_not_hasSymplecticShearFactorization_three`: constructive length-$3$ factorizations and block-diagonal Levi obstruction.
- `Matrix.exists_isSymm_sub_mul_of_hasSymplecticShearFactorization_four`, `SymplecticGroup.not_hasSymplecticShearFactorization_four_fromBlocks_antiDiag`, `SymplecticGroup.exists_mem_not_hasSymplecticShearFactorization_four_of_two_le_card`: length-$4$ symmetry obstruction and anti-diagonal transvection witness for $|l| \ge 2$.

**Sources**: [Dopico & Johnson 2009](https://doi.org/10.1137/060678221), *Parametrization of the matrix symplectic group and applications*; [O'Meara 1978](https://doi.org/10.1090/surv/016), *Symplectic Groups*


### Symmetric Intertwiners and Factorization into Two Symmetric Matrices

`PaperLib.Algebra.OptimalFactorizationsSymplectic.SymmetricProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/OptimalFactorizationsSymplectic/SymmetricProduct.lean) · 30 public theorems · 2 definitions · 500 lines

Over an arbitrary field `K` and a finite index type `l`, every square matrix `A : Matrix l l K` admits an invertible symmetric intertwiner `G : Matrix l l K` satisfying `Aᵀ * G = G * A` (equivalently `Aᵀ = G * A * G⁻¹`), and therefore factors as a product `A = S₁ * S₂` of two symmetric matrices in which either the left or the right factor may be chosen invertible (and both factors are invertible whenever `A` is invertible).

**Main declarations**

- `Polynomial.monicQuotTopCoeffForm`, `Polynomial.monicQuotTopCoeffForm_def`, `Polynomial.monicQuotTopCoeffForm_mk`, `Polynomial.isSymm_monicQuotTopCoeffForm`, `Polynomial.monicQuotTopCoeffForm_comm`, `Polynomial.monicQuotTopCoeffForm_mul_left`, `Polynomial.monicQuotTopCoeffForm_smul_left`, `Polynomial.monicQuotTopCoeffForm_mk_X_mul_left`, `Polynomial.monicQuotTopCoeffForm_mk_leadingCoeff_inv_mul_X_pow`, `Polynomial.nondegenerate_monicQuotTopCoeffForm`, `Polynomial.monicQuotTopCoeffForm_ne_zero_of_pos_natDegree`, `Polynomial.monicQuotTopCoeffForm_eq_zero_of_natDegree_eq_zero`: top-coefficient symmetric bilinear form on `R[X] ⧸ Ideal.span {f}` for monic `f`, shift self-adjointness, nondegeneracy over fields, and nontriviality/triviality witnesses.
- `LinearMap.BilinForm.directSum`, `LinearMap.BilinForm.directSum_def`, `LinearMap.BilinForm.directSum_apply`, `LinearMap.BilinForm.isSymm_directSum`, `LinearMap.BilinForm.directSum_lmap_left`, `LinearMap.BilinForm.directSum_map_left`, `LinearMap.BilinForm.nondegenerate_directSum`: orthogonal direct sum of bilinear forms on `DirectSum ι M`, preserving symmetry, componentwise self-adjointness, and nondegeneracy.
- `Matrix.exists_isSymm_isUnit_transpose_mul_eq`, `Matrix.exists_isSymm_isUnit_mul_transpose_eq`, `Matrix.exists_transpose_eq_conj_isSymm`, `Matrix.exists_eq_conj_transpose_isSymm`: existence of invertible symmetric intertwiners realizing similarity between `A` and `Aᵀ`.
- `Matrix.exists_isSymm_mul_isSymm_left_isUnit`, `Matrix.exists_isSymm_mul_isSymm_right_isUnit`, `Matrix.exists_isSymm_mul_isSymm`, `Matrix.IsUnit.exists_isSymm_mul_isSymm_isUnit`: two-factor symmetric decompositions of arbitrary and invertible matrices over fields.
- `Matrix.isSymm_of_subsingleton`, `Matrix.isUnit_one_add_single_of_ne`, `Matrix.not_isSymm_one_add_single_of_ne`, `Matrix.exists_isUnit_not_isSymm_of_two_le_card`, `Matrix.forall_isSymm_iff_card_le_one`: sharp dimension threshold `Fintype.card l ≤ 1` and optimality of two symmetric factors.

**Sources**: [Taussky & Zassenhaus 1959](https://doi.org/10.2140/pjm.1959.9.893), *On the similarity transformation between a matrix and its transpose*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Symplectic Shears and Alternating Normal Forms

`PaperLib.Algebra.OptimalFactorizationsSymplectic.SymplecticShear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/OptimalFactorizationsSymplectic/SymplecticShear.lean) · 76 public theorems · 7 definitions · 792 lines

Flags: 1 formalization caveat

Over a commutative ring $R$ and a finite index type $l$, the upper and lower symplectic shears $ u(B) = \begin{pmatrix} 1 & B \\ 0 & 1 \end{pmatrix}, \qquad l(C) = \begin{pmatrix} 1 & 0 \\ C & 1 \end{pmatrix} $ with symmetric blocks $B^T = B$ and $C^T = C$ form the two abelian unipotent radical subgroups associated with the standard Lagrangian splitting $R^l \oplus R^l$. Because $u(B_1) u(B_2) = u(B_1 + B_2)$ and $l(C_1) l(C_2) = l(C_1 + C_2)$, every word in symplectic shears collapses to an alternating product of upper and lower shears without increasing word length.

**Main declarations**

- `Matrix.upperSymplecticShear`, `Matrix.lowerSymplecticShear`: upper and lower block-unitriangular shear matrices $\mathrm{fromBlocks}\, 1\, B\, 0\, 1$ and $\mathrm{fromBlocks}\, 1\, 0\, C\, 1$, together with left/right block-multiplication formulas `Matrix.upperSymplecticShear_mul_eq_fromBlocks`, `Matrix.mul_upperSymplecticShear_eq_fromBlocks`, `Matrix.lowerSymplecticShear_mul_eq_fromBlocks`, and `Matrix.mul_lowerSymplecticShear_eq_fromBlocks`.
- `Matrix.IsSymplecticShear`: predicate characterizing upper and lower symplectic shears with symmetric off-diagonal block, with symplectic group membership, transpose/conjugation/inverse closure, and `[Nontrivial]` separation witnesses.
- `Matrix.HasSymplecticShearFactorization`, `Matrix.symplecticShearLength`: bounded-length shear factorizations and minimum shear word length in $\mathbb{N}$.
- `Matrix.alternatingUpperShearWord`, `Matrix.alternatingLowerShearWord`, `Matrix.hasSymplecticShearFactorization_iff_alternating`: alternating shear words and normal-form equivalence for $k \ge 1$, unpacked at $k = 2, 3, 4, 5$.

**Sources**: [Dopico & Johnson 2009](https://doi.org/10.1137/060678221), *Parametrization of the matrix symplectic group and applications*; [O'Meara 1978](https://doi.org/10.1090/surv/016), *Symplectic Groups*


### Symplectic Stiefel Spaces, Symplectic Pseudo-Inverses, and Homogeneous Quotients

`PaperLib.Algebra.OptimalFactorizationsSymplectic.SymplecticStiefel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/OptimalFactorizationsSymplectic/SymplecticStiefel.lean) · 38 public theorems · 9 definitions · 925 lines

Rectangular symplectic Stiefel spaces `Matrix.symplecticStiefelSet`, the one-sided symplectic pseudo-inverse `Matrix.symplecticPseudoInv`, sharp non-uniqueness of left inverses for `0 < k < n`, the dimension threshold `Fintype.card k ≤ Fintype.card l` over fields, transitive left action of `Matrix.symplecticGroup`, and the homogeneous quotient identification `Sp(2n, K) / Sp(2(n - k), K) ≃ SpSt(2k, 2n, K)` under standard Lean axioms.

**Main declarations**

- `Matrix.symplecticStiefelSet`, `Matrix.symplecticPseudoInv`, `Matrix.symplecticPseudoInv_mul_self_of_mem`, `Matrix.symplecticPseudoInv_mul_J_mul_transpose_of_mem`, `Matrix.mul_symplecticPseudoInv_of_mem_symplecticGroup`, `Matrix.mul_eq_one_iff_sub_symplecticPseudoInv_mul_eq_zero`: rectangular symplectic Stiefel space, symplectic pseudo-inverse, left-inverse and symplectic co-preservation laws, and characterization of arbitrary left inverses.
- `Matrix.mulVec_injective_of_mem_symplecticStiefelSet`, `Matrix.card_le_of_mem_symplecticStiefelSet`, `Matrix.symplecticStiefelSet_nonempty_iff`: injectivity of symplectic Stiefel embeddings and the sharp dimension threshold `Fintype.card k ≤ Fintype.card l` over fields.
- `Matrix.symplecticStiefelInclusion`, `Matrix.symplecticStiefelStabilizer`, `Matrix.exists_symplecticGroup_mul_symplecticStiefelInclusion_eq`, `Matrix.exists_ne_symplecticPseudoInv_mul_eq_one_iff`, `Matrix.symplecticStiefelQuotientEquiv`, `Matrix.symplecticStiefelStabilizerMulEquiv`: canonical coordinate symplectic Stiefel inclusion, left-inverse non-uniqueness when `0 < k < n`, transitive symplectic group action, orbit-stabilizer bijection onto `symplecticStiefelSet (Fin k) (Fin n) K`, and group isomorphism `symplecticStiefelStabilizer R hkn ≃* symplecticGroup (Fin (n - k)) R`.

**Sources**: [Gao, Son, Absil & Stykel 2021](https://doi.org/10.1137/20m1348522), *Riemannian optimization on the symplectic Stiefel manifold*; [O'Meara 1978](https://doi.org/10.1090/surv/016), *Symplectic Groups*; [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*


### Universal Symplectic Transvection Generation and Rank-One Reflectors

`PaperLib.Algebra.OptimalFactorizationsSymplectic.TransvectionGeneration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/OptimalFactorizationsSymplectic/TransvectionGeneration.lean) · 28 public theorems · 0 definitions · 503 lines

Characteristic-free universal `4n` symplectic transvection generation over arbitrary fields and sign-invariant rank-one symplectic reflectors under both `Matrix.J` and `-Matrix.J` conventions over arbitrary commutative rings.

**Main declarations**

- `SymplecticGroup.mem_iff_transpose_mul_neg_J_mul`, `SymplecticGroup.mem_iff_mul_neg_J_mul_transpose`, `Matrix.symplecticTransvection_eq_one_add_transpose_J_mulVec`, `Matrix.symplecticTransvection_eq_one_add_neg_J_mulVec`, `Matrix.one_add_smul_vecMulVec_transpose_J_mem_symplecticGroup`, `Matrix.one_add_smul_vecMulVec_neg_J_mem_symplecticGroup`, `Matrix.one_add_smul_vecMulVec_transpose_J_mul_one_sub`, `Matrix.one_add_smul_vecMulVec_neg_J_mul_one_sub`, `Matrix.transpose_one_add_smul_vecMulVec_neg_J_mul_neg_J_mul`: sign-invariance of the symplectic condition under `-Matrix.J l R`, rank-one symplectic reflector formulas, analytical two-sided inverses, and preservation of `-Matrix.J l R` over any commutative ring.
- `Matrix.exists_isSymplecticTransvection_mulVec_eq_of_dotProduct_ne_zero`, `Matrix.exists_hasSymplecticTransvectionFactorization_two_mulVec_eq`, `Matrix.exists_hasSymplecticTransvectionFactorization_four_mulVec_hyperbolic`, `SymplecticGroup.hasSymplecticTransvectionFactorization_four_mul`, `SymplecticGroup.symplecticTransvectionLength_le_four_mul`, `SymplecticGroup.hasSymplecticTransvectionFactorization_four_mul_card`, `SymplecticGroup.symplecticTransvectionLength_le_four_mul_card`, `SymplecticGroup.mem_symplecticGroup_iff_exists_hasSymplecticTransvectionFactorization`: characteristic-free two-transvection vector transitivity, four-transvection hyperbolic-pair transitivity, and universal `4 * card l` (and `4 * n` on `Fin n`) transvection factorizations over any field `K`.

**Sources**: [O'Meara 1978](https://doi.org/10.1090/surv/016), *Symplectic Groups*; [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*; [Callan 1976](https://doi.org/10.1016/0021-8693(76)90105-8), *The generation of Sp(F2) by transvections*


### Symplectic Transvections, Rank Lower Bounds, and the Isotropic-Defect Obstruction

`PaperLib.Algebra.OptimalFactorizationsSymplectic.TransvectionLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/OptimalFactorizationsSymplectic/TransvectionLength.lean) · 56 public theorems · 4 definitions · 791 lines

Flags: 1 formalization caveat

This module develops symplectic transvections on `l ⊕ l`, the transvection word-length filtration and length function on `Matrix (l ⊕ l) (l ⊕ l) R`, the subadditive rank lower bound `rank (M - 1) ≤ k`, the characteristic-free Dieudonné–Callan isotropic-defect obstruction forcing `rank (M - 1) + 1 ≤ k` whenever `M ≠ 1` satisfies `x ⬝ᵥ (J l K *ᵥ (M *ᵥ x)) = 0` for all `x`, and exact 3-transvection sharpness witnesses in both characteristic `≠ 2` and characteristic `2`.

**Main declarations**

- `Matrix.dotProduct_J_mulVec_self`, `Matrix.dotProduct_J_mulVec_comm`: alternating and skew-symmetric identities for the canonical symplectic form `x ⬝ᵥ (J l R *ᵥ y)`.
- `Matrix.symplecticTransvection`: the symplectic transvection `1 + c • vecMulVec v (v ᵥ* J l R)` built as `(J l R).unitaryTransvection (RingHom.id R) v c`, together with its action, one-parameter addition, inversion, rescaling, symplectic membership, determinant, conjugation, and coordinate block-shear laws.
- `Matrix.IsSymplecticTransvection`, `Matrix.HasSymplecticTransvectionFactorization`, `Matrix.symplecticTransvectionLength`: the transvection predicate, bounded-length factorization filtration, and minimal transvection word length, together with nontrivial positive and negative separation witnesses inside `Matrix.symplecticGroup l R`.
- `Matrix.rank_sub_one_le_of_hasSymplecticTransvectionFactorization`, `Matrix.rank_sub_one_le_symplecticTransvectionLength`, `Matrix.rank_sub_one_add_one_le_of_forall_dotProduct_J_mulVec_eq_zero`, `Matrix.rank_sub_one_add_one_le_symplecticTransvectionLength`: the rank lower bound and the characteristic-free Dieudonné–Callan isotropic-defect obstruction over any field.
- `Matrix.rank_neg_one_sub_one`, `Matrix.two_mul_card_add_one_le_of_hasSymplecticTransvectionFactorization_neg_one`, `Matrix.symplecticTransvection_mul_three_eq_neg_one`, `Matrix.symplecticTransvectionLength_neg_one_of_unique`: central involution rank, `2n + 1` transvection lower bound in characteristic `≠ 2`, and exact 3-transvection sharpness at `n = 1`.
- `Matrix.symplecticTransvection_sumElim_single_add_mul`, `Matrix.rank_fromBlocks_one_single_add_single_sub_one`, `Matrix.dotProduct_J_mulVec_fromBlocks_one_single_add_single_eq_zero`, `Matrix.symplecticTransvectionLength_fromBlocks_one_single_add_single`: off-diagonal block-shear 3-transvection identity and characteristic-2 isotropic-defect sharpness witness of length `3`.

**Sources**: [O'Meara 1978](https://doi.org/10.1090/surv/016), *Symplectic Groups*; [Dieudonné 1963](https://doi.org/10.1007/978-3-662-59144-4), *La Géométrie des Groupes Classiques*; [Callan 1976](https://doi.org/10.1016/0021-8693(76)90105-8), *The generation of Sp(F2) by transvections*


