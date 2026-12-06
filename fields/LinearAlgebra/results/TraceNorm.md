# Trace Norm

Area `PaperLib.LinearAlgebra.TraceNorm` of DeepMind's PaperLib: 3 modules, 143 public theorems, 12 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DaySo` | 48 | Matrix Trace Norms, Positive-Semidefinite Trace Rigidity, and the Day–So Theorem |
| `PartialTraceInequalities` | 42 | Hilbert–Schmidt Norms, Schatten Equivalences, and Partial-Trace Inequalities |
| `RegularBlock` | 53 | Normal Constant-Row-Sum Matrices and Adiga–Rakshith Block Spectra |

### Matrix Trace Norms, Positive-Semidefinite Trace Rigidity, and the Day–So Theorem

`PaperLib.LinearAlgebra.TraceNorm.DaySo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TraceNorm/DaySo.lean) · 48 public theorems · 1 definitions · 807 lines

Theory of the matrix trace (nuclear) norm, zero-diagonal vanishing for positive-semidefinite matrices, variational trace rigidity, and the Day–So singular-value triangle equality theorem over `RCLike` scalar fields (`ℝ` and `ℂ`), extending `Mathlib.Analysis.Matrix.PosDef`, `TauCeti.Analysis.InnerProductSpace.KyFan`, and `TauCeti.Analysis.Matrix.SingularValues`.

**Main declarations**

- **Zero-diagonal positive-semidefinite vanishing**: `Matrix.PosSemidef.apply_eq_zero_of_diag_eq_zero`, `Matrix.PosSemidef.apply_eq_zero_of_diag_eq_zero_left`, and `Matrix.PosSemidef.apply_eq_zero_of_diag_eq_zero_right` over commutative star-ordered rings with proper star.
- **Matrix trace norm (`Matrix.traceNorm`)**: nuclear Ky Fan singular-value sum for rectangular matrices `Matrix ι κ 𝕜`, with API `Matrix.traceNorm_def`, `Matrix.traceNorm_eq_nuclear`, `Matrix.traceNorm_eq_sum_singularValues`, `Matrix.traceNorm_eq_sum_singularValues_fin`, `Matrix.traceNorm_zero`, `Matrix.traceNorm_neg`, `Matrix.traceNorm_smul`, `Matrix.traceNorm_nonneg`, `Matrix.traceNorm_eq_zero_iff`, `Matrix.traceNorm_pos_iff_ne_zero`, `Matrix.traceNorm_isEmpty`, `Matrix.traceNorm_isEmpty_right`, `Matrix.traceNorm_conjTranspose`, `Matrix.traceNorm_unitary_mul`, `Matrix.traceNorm_mul_unitary`, `Matrix.traceNorm_submatrix_equiv`, `Matrix.traceNorm_reindex`, `Matrix.traceNorm_diagonal`, `Matrix.traceNorm_one`, `Matrix.traceNorm_add_le`, `Matrix.sum_singularValues_add_le`, `Matrix.IsHermitian.traceNorm_eq_sum_abs_eigenvalues`, `Matrix.IsHermitian.traceNorm_eq_sum_abs_eigenvalues₀`, `Matrix.PosSemidef.traceNorm_eq_re_trace`, and `Matrix.PosSemidef.traceNorm_eq_trace_real`.
- **Variational trace inequality and positive-semidefinite equality characterization**: `Matrix.norm_trace_le_traceNorm`, `Matrix.re_trace_le_traceNorm`, `Matrix.trace_le_traceNorm`, `Matrix.re_trace_unitary_mul_le_traceNorm`, `Matrix.trace_orthogonal_mul_le_traceNorm`, `Matrix.posSemidef_iff_re_trace_eq_traceNorm`, and `Matrix.posSemidef_iff_trace_eq_traceNorm`.
- **Polar unitary positivization and Day–So singular-value triangle equality theorem**: `Matrix.exists_unitary_mul_posSemidef`, `Matrix.exists_orthogonal_mul_posSemidef`, `Matrix.IsHermitian.exists_isHermitian_unitary_mul_posSemidef`, `Matrix.IsSymm.exists_isSymm_orthogonal_mul_posSemidef`, `Matrix.traceNorm_add_eq_iff_exists_unitary_posSemidef`, `Matrix.sum_singularValues_add_eq_iff_exists_unitary_posSemidef`, `Matrix.traceNorm_add_eq_iff_exists_orthogonal_posSemidef`, `Matrix.sum_singularValues_add_eq_iff_exists_orthogonal_posSemidef`, `Matrix.IsHermitian.exists_isHermitian_unitary_posSemidef_of_traceNorm_add_eq`, and `Matrix.IsSymm.exists_isSymm_orthogonal_posSemidef_of_traceNorm_add_eq`.
- **Concrete `2 × 2` benchmarks and separation witnesses**: `Matrix.traceNorm_one_fin_two`, `Matrix.traceNorm_add_eq_indefinite_fin_two`, and `Matrix.traceNorm_add_lt_fin_two`.

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Fan 1951](https://doi.org/10.1073/pnas.37.11.760), *Maximum Properties and Inequalities for the Eigenvalues of Completely Continuous Operators*; [So 1994](https://doi.org/10.1080/03081089408818297), *Equality cases in matrix norm inequalities of Golden-Thompson type*


### Hilbert–Schmidt Norms, Schatten Equivalences, and Partial-Trace Inequalities

`PaperLib.LinearAlgebra.TraceNorm.PartialTraceInequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TraceNorm/PartialTraceInequalities.lean) · 42 public theorems · 3 definitions · 802 lines

Theory of the Hilbert–Schmidt (Frobenius) inner product and norm on rectangular matrices `Matrix m n 𝕜` over `[RCLike 𝕜]`, Schatten `p`-norm equivalences between the `ℓ²` operator norm, Hilbert–Schmidt norm, and trace (nuclear) norm, partial-trace duality and commutator identities, commutator and Kronecker trace-norm bounds, and trace-norm contractivity of partial traces.

**Main declarations**

- `Matrix.hsInnerProd`, `Matrix.hsNorm`: Hilbert–Schmidt inner product and norm with `@[simp]` entrywise expansions, sesquilinearity, unitary/adjoint invariance, and Cauchy–Schwarz bounds.
- `Matrix.l2OpNorm_le_hsNorm`, `Matrix.hsNorm_le_traceNorm`, `Matrix.traceNorm_le_sqrt_card_mul_hsNorm`, `Matrix.traceNorm_le_sqrt_card_mul_hsNorm_right`, `Matrix.traceNorm_le_card_mul_l2OpNorm`, `Matrix.norm_trace_mul_le_l2OpNorm_mul_traceNorm`, `Matrix.norm_hsInnerProd_le_l2OpNorm_mul_traceNorm`: Schatten norm equivalences and Hölder bounds.
- `Matrix.trace_mul_partialTraceRight`, `Matrix.trace_mul_partialTraceLeft`, `Matrix.partialTraceRight_kronecker_mul_kronecker`, `Matrix.partialTraceRight_mul_kronecker`, `Matrix.partialTraceRight_commutator_kronecker`: partial-trace duality and commutator identities.
- `Matrix.traceNorm_commutator_le`, `Matrix.traceNorm_pureVecOuter`, `Matrix.traceNorm_pureStateDensity`, `Matrix.traceNorm_kronecker`, `Matrix.l2OpNorm_partialTraceRight_one_kronecker_mul_le`, `Matrix.traceNorm_partialTraceRight_le`, `Matrix.traceNorm_partialTraceLeft_le`: commutator, rank-one, Kronecker, and partial-trace norm bounds.
- `Matrix.l2OpNorm_eq_hsNorm_pureVecDensity_fin_two`, `Matrix.l2OpNorm_lt_hsNorm_lt_traceNorm_one_fin_two`, `Matrix.traceNorm_partialTraceRight_lt_fin_two`: concrete `2 × 2` separation witnesses.

**Sources**: [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Bhatia 2007](https://doi.org/10.1515/9781400827787), *Positive Definite Matrices*; [Rastegin 2012](https://doi.org/10.1007/s10955-012-0569-8), *Relations for Certain Symmetric Norms and Anti-norms Before and After Partial Trace*


### Normal Constant-Row-Sum Matrices and Adiga–Rakshith Block Spectra

`PaperLib.LinearAlgebra.TraceNorm.RegularBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TraceNorm/RegularBlock.lean) · 53 public theorems · 8 definitions · 1,215 lines

This module develops the algebraic and spectral theory of constant-row-sum matrices, rectangular all-ones matrices, and `2 × 2` block matrices whose off-diagonal blocks are scalar multiples of all-ones matrices (C. Adiga and B. R. Rakshith, *Opuscula Math.* 38 (2018), 5–13):

1. **Constant-row-sum and all-ones rectangular matrices**: `Matrix.HasConstRowSum M r` asserts that every row of `M : Matrix ι κ R` sums to `r`, and `Matrix.allOnes ι κ R` is the rectangular matrix with every entry equal to `1`, equipped with closure under linear operations, additive maps, column equivalences, matrix products, and left identity Kronecker lifts `(1 ⊗ₖ M)`.
2. **Adjoint eigenvectors, constant column sums, and orthogonal splitting for normal matrices**: over any `RCLike` scalar field `𝕜`, any normal matrix `M : Matrix ι ι 𝕜` (`[IsStarNormal M]`) satisfies `‖toEuclideanLin (M - c • 1)ᴴ v‖ = ‖toEuclideanLin (M - c • 1) v‖` and `M *ᵥ v = c • v ↔ Mᴴ *ᵥ v = star c • v`; when `M` has constant row sum `r`, it also has constant column sum `r` (`M * allOnes ι κ R = r • allOnes ι κ R` and `allOnes κ ι 𝕜 * M = r • allOnes κ ι 𝕜`), and the `(card ι - 1)`-dimensional zero-sum hyperplane `Matrix.onesOrthogonal 𝕜 ι` is invariant under both `toEuclideanLin M` and `toEuclideanLin Mᴴ` with star-normal restriction.
3. **Adiga–Rakshith block characteristic polynomial and root multiset**: for normal complex matrices `M₁ : Matrix ι₁ ι₁ ℂ` and `M₂ : Matrix ι₂ ι₂ ℂ` on nonempty finite index types with constant row sums `r₁, r₂` and `Mᵢ.charpoly = (X - C rᵢ) * qᵢ`, the characteristic polynomial of `fromBlocks M₁ (a • allOnes ι₁ ι₂ ℂ) (b • allOnes ι₂ ι₁ ℂ) M₂` equals `((X - C r₁) * (X - C r₂) - C (a * b * card ι₁ * card ι₂)) * q₁ * q₂`, together with its root-multiset decomposition and real symmetric (`Matrix.IsSymm`) specializations.
4. **Concrete block-join and non-normal separation witnesses**: the `1 × 1` baseline on `Fin 1`, the `4 × 4` real symmetric block join with `charpoly = (X + 1) ^ 2 * (X - 3) ^ 2` and `traceNorm = 8`, the explicit real non-normal `Fin 2` separation matrix `[[2, -1], [0, 1]]`, and the `K_{2,2}` and `(I₂, J₂)` specializations.

**Main declarations**

- `Matrix.HasConstRowSum`, `Matrix.hasConstRowSum_def`, `Matrix.hasConstRowSum_iff`, `Matrix.hasConstRowSum_iff_mulVec_one`, `Matrix.HasConstRowSum.mulVec_one`, `Matrix.hasConstRowSum_zero`, `Matrix.hasConstRowSum_diagonal_const`, `Matrix.hasConstRowSum_one`, `Matrix.HasConstRowSum.smul`, `Matrix.HasConstRowSum.add`, `Matrix.HasConstRowSum.sub`, `Matrix.HasConstRowSum.neg`, `Matrix.HasConstRowSum.map`, `Matrix.HasConstRowSum.submatrix_equiv`, `Matrix.HasConstRowSum.mul`, `Matrix.HasConstRowSum.kronecker`, `Matrix.HasConstRowSum.kronecker_one_left`
- `Matrix.allOnes`, `Matrix.allOnes_def`, `Matrix.allOnes_apply`, `Matrix.allOnes_eq_vecMulVec`, `Matrix.transpose_allOnes`, `Matrix.conjTranspose_allOnes`, `Matrix.map_allOnes`, `Matrix.isSymm_allOnes`, `Matrix.hasConstRowSum_allOnes`
- `Matrix.IsStarNormal.norm_toEuclideanLin_sub_smul_conjTranspose`, `Matrix.IsStarNormal.mulVec_eq_smul_iff_conjTranspose_mulVec_eq_star_smul`, `Matrix.IsStarNormal.conjTranspose_mulVec_one_of_hasConstRowSum`, `Matrix.IsStarNormal.hasConstRowSum_conjTranspose`, `Matrix.IsStarNormal.hasConstColSum_of_hasConstRowSum`, `Matrix.HasConstRowSum.mul_allOnes`, `Matrix.IsStarNormal.allOnes_mul_of_hasConstRowSum`, `Matrix.onesOrthogonal`, `Matrix.onesOrthogonal_def`, `Matrix.mem_onesOrthogonal_iff`, `Matrix.finrank_onesOrthogonal`, `Matrix.IsStarNormal.mapsTo_onesOrthogonal_of_hasConstRowSum`, `Matrix.IsStarNormal.toEuclideanLin_mem_onesOrthogonal_of_hasConstRowSum`, `Matrix.IsStarNormal.toEuclideanLin_conjTranspose_mem_onesOrthogonal_of_hasConstRowSum`, `Matrix.IsStarNormal.isStarNormal_restrict_onesOrthogonal_of_hasConstRowSum`
- `Matrix.HasConstRowSum.eval_charpoly_eq_zero`, `Matrix.HasConstRowSum.X_sub_C_dvd_charpoly`, `Matrix.HasConstRowSum.exists_charpoly_eq_X_sub_mul`, `Matrix.IsStarNormal.charpoly_fromBlocks_smul_allOnes`, `Matrix.IsStarNormal.roots_charpoly_fromBlocks_smul_allOnes`, `Matrix.IsSymm.charpoly_fromBlocks_smul_allOnes`, `Matrix.IsSymm.roots_charpoly_fromBlocks_smul_allOnes_of_discrim_nonneg`, `Matrix.IsSymm.roots_charpoly_fromBlocks_allOnes`
- `Matrix.charpoly_fromBlocks_fin_one`, `Matrix.witnessBlockJoinSymm`, `Matrix.witnessBlockJoinSymm_charpoly_and_traceNorm`, `Matrix.witnessNonNormalConstRowSum`, `Matrix.witnessNonNormalConstRowSum_spec`, `Matrix.charpoly_fromBlocks_zero_allOnes_fin_two`, `Matrix.roots_charpoly_fromBlocks_zero_allOnes_fin_two`, `Matrix.charpoly_fromBlocks_one_allOnes_fin_two`, `Matrix.exists_hasConstRowSum_not_constColSum_fin_two`

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Adiga & Rakshith 2017](https://doi.org/10.7494/opmath.2018.38.1.5), *Upper bounds for the extended energy of graphs and some extended equienergetic graphs*


