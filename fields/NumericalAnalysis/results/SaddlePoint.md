# Saddle Point

Area `PaperLib.NumericalAnalysis.SaddlePoint` of DeepMind's PaperLib: 17 modules, 881 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AugmentedLagrangian` | 54 | Spectral Analysis of Ideal Augmented Lagrangian Saddle-Point Preconditioners |
| `BlockDiagonalPreconditioner` | 20 | Block-Diagonal Augmented Lagrangian Preconditioners for Saddle-Point Systems |
| `BlockMatrix` | 86 | Block Matrices, Full Row Rank, Inverse Square Roots, and Double Saddle-Point Systems |
| `ConstraintPreconditioner` | 15 | Constraint Preconditioners for Symmetric Saddle-Point Systems |
| `Eigenproblem` | 60 | Generalized Saddle-Point Eigenproblems, Shift-and-Invert Reduction, and Relaxed Picard Iteration |
| `HybridCondensation` | 61 | Constrained Static Condensation and Hybridized Saddle-Point Systems |
| `Inertia` | 68 | Sylvester Inertia, Reduced-Hessian Regularity, and Saddle-Point Regularization |
| `InertiaBounds` | 12 | Inertia and Silvester–Wathen Spectral Bounds for Symmetric Saddle-Point Systems |
| `InverseNormBound` | 23 | Smallest Row Singular Value and Saddle-Point KKT Inverse Norm Bounds |
| `Malkus` | 40 | Malkus Generalized Eigenvalue Characterization of the Algebraic Inf–Sup Constant |
| `PenalizedSaddlePoint` | 18 | Penalized Saddle-Point Problems and Uniform Braess Stability |
| `SchurProjection` | 41 | Symmetric Indefinite Saddle-Point Block Inverses, Haynsworth Inertia, and Schur-Projected Hessians |
| `SignedCholesky` | 53 | Signed Cholesky Factorizations, Equality-Constrained KKT Systems, and Rank-Revealing Reductions |
| `Spectral` | 39 | Saddle-Point Spectral Convergence, Polynomial GMRES Termination, and Complex Rayleigh Quotients |
| `Stabilized` | 60 | Stabilized Saddle-Point Systems, Variational Lagrangians, and Matrix Bandwidth |
| `Twofold` | 75 | Twofold Saddle-Point Inf–Sup Equivalence and Tensor-Product Couplings |
| `Vanka` | 156 | Kernel-Coercive Saddle-Point Systems, Coupled Block Preconditioners, and Vanka Patch Smoothers |

### Spectral Analysis of Ideal Augmented Lagrangian Saddle-Point Preconditioners

`PaperLib.NumericalAnalysis.SaddlePoint.AugmentedLagrangian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/AugmentedLagrangian.lean) · 54 public theorems · 6 definitions · 977 lines

Flags: 1 formalization caveat

Finite-dimensional spectral analysis of ideal block upper-triangular augmented Lagrangian (AL) preconditioners for symmetric saddle-point matrices:

1. **AL operators & Rayleigh quotients**: augmented `(1, 1)` block `Ahat + γ • (Cᵀ * W⁻¹ * C)`, augmented saddle-point matrix, ideal block upper-triangular preconditioner, generalized Rayleigh quotient and its infimum `alLowerBound` over `weightedOrthKer C Ahat`, and `stabQuotient`.
2. **Nonsingularity & Malkus inf–sup bridge**: `PosDef` of `alAugMatrix` for SPSD `Ahat` with `ker(Ahat) ∩ ker(C) = {0}`, invertibility of `alSaddleMatrix`, `alPrecond`, and `alPrecond⁻¹ * alSaddleMatrix`, and exact formulas for `alLowerBound` via `Malkus.algInfSup`.
3. **Ideal AL preconditioner spectrum**: `n`-dimensional `1`-eigenspace over `ℝ` and `ℂ`, algebraic multiplicity `Fintype.card n ≤ charpoly.rootMultiplicity 1`, real `[alLowerBound, 1]` enclosure (`{1}` when `IsEmpty m`), attainment in `spectrum ℂ`, and clustering as `γ → +∞`.
4. **Stabilized lower bounds & witnesses**: pointwise, infimum, and uniform lower bounds for `alLowerBound (A + (γ * c) • E) C W γ` via `weightedOrthProj C T` and `algInfSup C T W`, algebraic specialization (`E = 0`), and `Fin 2` / `Fin 1` `[Nontrivial]` witnesses.

**Main declarations**

- `Matrix.alAugMatrix`, `Matrix.alSaddleMatrix`, `Matrix.alPrecond`, `Matrix.alRayleighQuotient`, `Matrix.alLowerBound`, `Matrix.stabQuotient`, `Matrix.weightedOrthKer_alAugMatrix`.
- `Matrix.posDef_alAugMatrix`, `Matrix.isUnit_alSaddleMatrix`, `Matrix.isUnit_alPrecond`, `Matrix.isUnit_alPrecond_inv_mul_alSaddleMatrix`, `Matrix.alLowerBound_eq_mul_algInfSup_sq`, `Matrix.alLowerBound_eq_div_algInfSup_sq`, `Matrix.alLowerBound_pos`, `Matrix.alLowerBound_le_one`, `Matrix.alLowerBound_mem_rayleighSet`.
- `Matrix.alPrecond_inv_mul_alSaddleMatrix_mulVec_one`, `Matrix.alPrecond_inv_mul_alSaddleMatrix_map_ofReal_mulVec_one`, `Matrix.card_le_finrank_eigenspace_one`, `Matrix.card_le_finrank_eigenspace_one_complex`, `Matrix.card_le_rootMultiplicity_charpoly_one`, `Matrix.mem_spectrum_alPrecond_inv_mul_alSaddleMatrix`, `Matrix.mem_spectrum_alPrecond_inv_mul_alSaddleMatrix_Icc`, `Matrix.mem_spectrum_alPrecond_inv_mul_alSaddleMatrix_eq_one_of_isEmpty`, `Matrix.alLowerBound_mem_spectrum`, `Matrix.tendsto_alLowerBound_atTop`.
- `Matrix.le_alRayleighQuotient_of_mem_weightedOrthKer`, `Matrix.sInf_le_alLowerBound`, `Matrix.le_alLowerBound_of_stabQuotient_le`, `Matrix.le_alLowerBound_algebraic`.
- `Matrix.exists_alPrecond_fin_two_witness`, `Matrix.exists_posDef_alAugMatrix_not_posDef_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Ideal block upper-triangular augmented Lagrangian preconditioner for symmetric saddle-point matrices, generalized Rayleigh quotient lower bound via Malkus inf-sup, unit-eigenvalue multiplicity, and real spectral inclusion [alLowerBound, 1]. (54 declarations; Benzi & Olshanskii 2006; Benzi, Golub & Liesen 2005)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Benzi & Olshanskii 2006](https://doi.org/10.1137/050646421), *An Augmented Lagrangian‐Based Approach to the Oseen Problem*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*


### Block-Diagonal Augmented Lagrangian Preconditioners for Saddle-Point Systems

`PaperLib.NumericalAnalysis.SaddlePoint.BlockDiagonalPreconditioner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/BlockDiagonalPreconditioner.lean) · 20 public theorems · 1 definitions · 565 lines

Domain-agnostic algebraic and spectral theory for symmetric positive-definite block-diagonal augmented Lagrangian preconditioners (`Matrix.blockDiagALPrecond`, Rees--Greif 2007) on $2 \times 2$ symmetric saddle-point matrices under standard Lean axioms:

1. **Block structure, augmented linear system equivalence, and positive definiteness**: definition of `Matrix.blockDiagALPrecond G A W = fromBlocks (G + Aᵀ * W⁻¹ * A) 0 0 W`, exact linear-system equivalence between `fromBlocks G Aᵀ A 0` and the augmented system `fromBlocks (G + Aᵀ * W⁻¹ * A) Aᵀ A 0`, and positive definiteness under `G.PosSemidef`, `W.PosDef`, and `ker G ⊓ ker A = ⊥` (as well as unconditionally when `G.PosDef` and `W.PosDef`).
2. **Explicit eigenspaces and Rees--Greif spectral enclosure**: explicit `1`-eigenvectors giving geometric multiplicity at least `Fintype.card n`, explicit `(-1)`-eigenvectors on `ker G` giving geometric multiplicity at least `G.nullity`, and complete real and complex spectral enclosures in `{1, -1} ∪ (-1, 0)` (and `{1} ∪ (-1, 0)` when `G.PosDef`).
3. **Concrete `[Nontrivial]` witnesses**: `Fin 2` / `Fin 1` SPD and singular-PSD witnesses.

**Main declarations**

- `Matrix.blockDiagALPrecond`, `Matrix.blockDiagALPrecond_def`, `Matrix.blockDiagALPrecond_toBlocks₁₁`, `Matrix.blockDiagALPrecond_toBlocks₁₂`, `Matrix.blockDiagALPrecond_toBlocks₂₁`, `Matrix.blockDiagALPrecond_toBlocks₂₂`, `Matrix.blockDiagALPrecond_mulVec_sumElim`, `Matrix.isSymm_blockDiagALPrecond`, `Matrix.augmented_saddlePoint_mulVec_eq_iff`.
- `Matrix.posDef_blockDiagALPrecond`, `Matrix.posDef_blockDiagALPrecond_of_posDef`, `Matrix.blockDiagALPrecond_inv_mul_mulVec_one`, `Matrix.card_le_finrank_eigenspace_one_blockDiagALPrecond`, `Matrix.blockDiagALPrecond_inv_mul_mulVec_neg_one`, `Matrix.nullity_le_finrank_eigenspace_neg_one_blockDiagALPrecond`, `Matrix.eigenvalue_blockDiagALPrecond_mem`, `Matrix.eigenvalue_blockDiagALPrecond_mem_of_posDef`, `Matrix.complex_eigenvalue_blockDiagALPrecond_mem`, `Matrix.complex_eigenvalue_blockDiagALPrecond_mem_of_posDef`.
- `Matrix.exists_blockDiagALPrecond_posDef_witness`, `Matrix.exists_blockDiagALPrecond_singular_psd_witness`.

**Literature-linked results**

- *theorem, exact match* — Rees–Greif (2007) SPD block-diagonal augmented Lagrangian preconditioner diag(G + AᵀW⁻¹A, W), augmented-system equivalence, eigenvalue multiplicities at ±1, and real/complex spectral inclusions. (20 declarations; Rees & Greif 2007; Benzi, Golub & Liesen 2005; Pestana & Wathen 2015)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Rees & Greif 2007](https://doi.org/10.1137/060661673), *A Preconditioner for Linear Systems Arising From Interior Point Optimization Methods*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*; [Pestana & Wathen 2015](https://doi.org/10.1137/130934921), *Natural Preconditioning and Iterative Methods for Saddle Point Systems*


### Block Matrices, Full Row Rank, Inverse Square Roots, and Double Saddle-Point Systems

`PaperLib.NumericalAnalysis.SaddlePoint.BlockMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/BlockMatrix.lean) · 86 public theorems · 9 definitions · 854 lines

Reusable block-matrix and saddle-point infrastructure for numerical linear algebra:

1. **Full row rank (`Matrix.HasFullRowRank`)**: surjectivity of `B.mulVecLin`, equivalence with injectivity of `Bᵀ.mulVec` over `ℝ`, positive-definiteness of `B * A * Bᵀ`, `B * Bᵀ`, and `B * A⁻¹ * Bᵀ`, block-column and invertible-factor preservation, and `Fin 2` witnesses.
2. **3×3 block vectors and matrices (`Matrix.vec3`, `Matrix.fromBlocks3`)**: component evaluation, algebraic operations, matrix multiplication, block matrix-vector products, block-triangular and block-diagonal determinants, unit criteria, and explicit block-diagonal inverses.
3. **SPD inverse square roots and nested Schur complements (`Matrix.PosDef.invSqrt`, `Matrix.schurComplement1`, `Matrix.schurComplement2`)**: symmetry, invertibility, positive-definiteness, congruence preservation, nested Schur complement positive-definiteness, and row-orthonormalization of normalized coupling blocks.
4. **Generalized and double saddle-point matrices (`Matrix.generalizedSaddleMatrix`, `Matrix.doubleSaddleMatrix`, `Matrix.symmDoubleSaddleMatrix`)**: sign-diagonal symmetrization, explicit block LDU factorization, determinant formula, nonsingularity and unique solvability under SPD and full-row-rank hypotheses, and a concrete `Fin 2` / `Fin 1` / `Fin 1` witness.

**Main declarations**

- Full row rank: `Matrix.HasFullRowRank`, `Matrix.hasFullRowRank_def`, `Matrix.hasFullRowRank_iff_surjective_mulVec`, `Matrix.HasFullRowRank.surjective_mulVec`, `Matrix.HasFullRowRank.transpose_mulVec_injective`, `Matrix.HasFullRowRank.transpose_mulVec_eq_zero_iff`, `Matrix.hasFullRowRank_iff_transpose_mulVec_injective`, `Matrix.HasFullRowRank.posDef_mul_mul_transpose`, `Matrix.HasFullRowRank.posDef_mul_transpose`, `Matrix.HasFullRowRank.posDef_mul_inv_mul_transpose`, `Matrix.HasFullRowRank.fromCols_left`, `Matrix.HasFullRowRank.mul_left_of_isUnit`, `Matrix.HasFullRowRank.mul_right_of_isUnit`, `Matrix.exists_hasFullRowRank_fin_two`, `Matrix.exists_not_hasFullRowRank_fin_two`.
- 3×3 block vectors & matrices: `Matrix.vec3`, `Matrix.vec3_def`, `Matrix.vec3_add_vec3`, `Matrix.vec3_ext_iff`, `Matrix.vec3_eq_zero_iff`, `Matrix.vec3_map`, `Matrix.dotProduct_vec3`, `Matrix.vec3_surjective`, `Matrix.fromBlocks3`, `Matrix.fromBlocks3_def`, `Matrix.fromBlocks3_ext_iff`, `Matrix.fromBlocks3_add`, `Matrix.fromBlocks3_sub`, `Matrix.fromBlocks3_neg`, `Matrix.fromBlocks3_smul`, `Matrix.fromBlocks3_zero`, `Matrix.fromBlocks3_one`, `Matrix.fromBlocks3_transpose`, `Matrix.fromBlocks3_conjTranspose`, `Matrix.fromBlocks3_map`, `Matrix.fromBlocks3_mul`, `Matrix.fromBlocks3_mulVec_vec3`, `Matrix.det_fromBlocks3_lowerTriangular`, `Matrix.det_fromBlocks3_upperTriangular`, `Matrix.det_fromBlocks3_diagonal`, `Matrix.isUnit_fromBlocks3_lowerTriangular_iff`, `Matrix.isUnit_fromBlocks3_upperTriangular_iff`, `Matrix.isUnit_fromBlocks3_diagonal_iff`, `Matrix.fromBlocks3_diagonal_inv`.
- SPD inverse square roots & nested Schur complements: `Matrix.PosDef.invSqrt`, `Matrix.PosDef.invSqrt_def`, `Matrix.PosDef.isUnit_invSqrt`, `Matrix.PosDef.isSymm_invSqrt`, `Matrix.PosDef.posDef_invSqrt`, `Matrix.PosDef.invSqrt_mul_invSqrt`, `Matrix.PosDef.invSqrt_mul_self_mul_invSqrt`, `Matrix.PosDef.sqrt_mul_invSqrt`, `Matrix.PosDef.invSqrt_mul_sqrt`, `Matrix.PosDef.isSymm_invSqrt_mul_mul_invSqrt`, `Matrix.PosDef.posDef_invSqrt_mul_mul_invSqrt`, `Matrix.schurComplement1`, `Matrix.schurComplement2`, `Matrix.schurComplement1_def`, `Matrix.schurComplement2_def`, `Matrix.PosDef.posDef_schurComplement1`, `Matrix.PosDef.posDef_schurComplement2`, `Matrix.PosDef.isUnit_schurComplement1`, `Matrix.PosDef.isUnit_schurComplement2`, `Matrix.PosDef.normalizedBlock_mul_transpose`.
- Generalized & double saddle-point matrices: `Matrix.generalizedSaddleMatrix`, `Matrix.doubleSaddleMatrix`, `Matrix.symmDoubleSaddleMatrix`, `Matrix.generalizedSaddleMatrix_def`, `Matrix.doubleSaddleMatrix_def`, `Matrix.symmDoubleSaddleMatrix_def`, `Matrix.doubleSaddleMatrix_eq_fromBlocks3`, `Matrix.symmDoubleSaddleMatrix_eq_signDiag_mul_doubleSaddleMatrix`, `Matrix.isSymm_symmDoubleSaddleMatrix`, `Matrix.doubleSaddleMatrix_eq_ldu`, `Matrix.det_doubleSaddleMatrix`, `Matrix.isUnit_doubleSaddleMatrix_of_isUnit_schur`, `Matrix.isUnit_doubleSaddleMatrix_of_posDef`, `Matrix.existsUnique_doubleSaddleMatrix_mulVec_of_posDef`, `Matrix.exists_doubleSaddleMatrix_posDef_witness`.

**Literature-linked results**

- *theorem, exact match* — Generalized and 3×3 double saddle-point block matrices and successive Schur complements. (18 declarations; Beik & Benzi 2018; Benzi, Golub & Liesen 2005)
- *theorem, exact match* — Full row rank characterizations, 3×3 block vectors and matrices, and SPD inverse square root API. (68 declarations; Golub & Van Loan 2013; Horn & Johnson 1985)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Beik & Benzi 2018](https://doi.org/10.1137/17m1121226), *Iterative Methods for Double Saddle Point Systems*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*


### Constraint Preconditioners for Symmetric Saddle-Point Systems

`PaperLib.NumericalAnalysis.SaddlePoint.ConstraintPreconditioner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/ConstraintPreconditioner.lean) · 15 public theorems · 1 definitions · 533 lines

Domain-agnostic algebraic and spectral theory for classical constraint preconditioners (`Matrix.constraintPrecond`, Keller--Gould--Wathen 2000) on $2 \times 2$ block saddle-point matrices under standard Lean axioms:

1. **Block structure and factored inverse**: definition of `Matrix.constraintPrecond E A = fromBlocks E Aᵀ A 0`, symmetry, explicit block LDU-based inverse when `E` and `A * E⁻¹ * Aᵀ` are units, and unit-eigenvalue action on constraint vectors `(0; y)`.
2. **Exact characteristic polynomial factorization and nullspace eigenproblem**: over any field `K`, for invertible `constraintPrecond E A`, full-row-rank `A`, and any full-column-rank basis matrix `Z` for `ker A`, `(constraintPrecond E A)⁻¹ * fromBlocks G Aᵀ A 0` has characteristic polynomial $(X - 1)^{2 |m|} \chi((Z^{\top} E Z)^{-1}(Z^{\top} G Z))(X)$, algebraic multiplicity at `1` at least `2 * Fintype.card m`, and non-unit eigenvalues characterized by the reduced generalized eigenproblem `(Zᵀ * G * Z) *ᵥ w = μ • ((Zᵀ * E * Z) *ᵥ w)`.
3. **Concrete `[Nontrivial]` witnesses**: `Fin 2` / `Fin 1` witnesses exhibiting both exact multiplicity `2` (when `E ≠ H`) and full multiplicity `3` (when `E = H`).

**Main declarations**

- `Matrix.constraintPrecond`, `Matrix.constraintPrecond_def`, `Matrix.constraintPrecond_toBlocks₁₁`, `Matrix.constraintPrecond_toBlocks₁₂`, `Matrix.constraintPrecond_toBlocks₂₁`, `Matrix.constraintPrecond_toBlocks₂₂`, `Matrix.constraintPrecond_mulVec_sumElim`, `Matrix.isSymm_constraintPrecond`.
- `Matrix.constraintPrecond_inv_eq_factor`, `Matrix.constraintPrecond_inv_mul_mulVec_zero_left`, `Matrix.charpoly_constraintPrecond_inv_mul_eq`, `Matrix.two_mul_card_le_rootMultiplicity_charpoly_one_constraintPrecond`, `Matrix.constraintPrecond_inv_mul_mulVec_eq_smul_iff`, `Matrix.constraintPrecond_nonunit_eigenpair_iff_nullspace_genEigenpair`.
- `Matrix.exists_constraintPrecond_fin_two_witness`, `Matrix.exists_constraintPrecond_exact_hessian_witness`.

**Literature-linked results**

- *theorem, exact match* — Keller–Gould–Wathen (2000) constraint preconditioner [[E, Aᵀ], [A, 0]], block LDU factored inverse, unit-eigenvalue multiplicity ≥ 2m, characteristic polynomial factorization, and nullspace generalized eigenproblem equivalence. (15 declarations; Keller, Gould & Wathen 2000; Dollar, Gould, Schilders & Wathen 2006; Benzi, Golub & Liesen 2005)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Keller, Gould & Wathen 2000](https://doi.org/10.1137/s0895479899351805), *Constraint Preconditioning for Indefinite Linear Systems*; [Dollar, Gould, Schilders & Wathen 2006](https://doi.org/10.1137/05063427x), *Implicit-Factorization Preconditioning and Iterative Solvers for Regularized Saddle-Point Systems*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*


### Generalized Saddle-Point Eigenproblems, Shift-and-Invert Reduction, and Relaxed Picard Iteration

`PaperLib.NumericalAnalysis.SaddlePoint.Eigenproblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/Eigenproblem.lean) · 60 public theorems · 8 definitions · 1,044 lines

Reusable finite-dimensional theory for generalized saddle-point eigenvalue problems with degenerate block-diagonal mass matrices, discrete divergence-free (solenoidal) subspace reduction, spectral stability criteria, shift-and-invert spectral transformations, and relaxed Picard fixed-point iteration:

1. **Degenerate saddle-point mass matrix and generalized eigenpairs** (`Matrix.saddleMassMatrix`, `Matrix.IsSaddleGeneralizedEigenpair`): block evaluation and matrix-vector action of `diag(M, 0)`, singularity whenever the constraint space is nonempty over a nontrivial ring (`not_isUnit_saddleMassMatrix`), equivalence with the `2 × 2` block generalized eigenproblem `fromBlocks A Bᵀ B 0 *ᵥ Sum.elim u p = lam • (saddleMassMatrix M m *ᵥ Sum.elim u p)` for `u ≠ 0`, exact characterization of zero-velocity spurious modes via `ker(Bᵀ)` (and their absence under `B.HasFullRowRank`), discrete solenoidal reduction onto `ker(B)` where the multiplier `p` drops out, real-part Rayleigh quotient formula and viscous stability criterion, complex-conjugate symmetry of real saddle eigenpairs, and pressure uniqueness under `B.HasFullRowRank`.
2. **Shift-and-invert spectral transformation** (`Matrix.shiftInvertMatrix`): exact equivalence between `K *ᵥ z = lam • (M *ᵥ z)` and `((K - σ • M)⁻¹ * M) *ᵥ z = (lam - σ)⁻¹ • z` over any field when `K - σ • M` is invertible and `lam ≠ σ`, bridge to `Module.End.HasEigenvector` and `spectrum`, and specialization to the saddle-point block pencil showing that finite eigenvalues `lam ≠ σ` map to `(lam - σ)⁻¹ ≠ 0` while constraint-only vectors `(0, p)` lie in the `0`-eigenspace.
3. **Saddle-point spectrum and linear spectral stability** (`Matrix.saddleSpectrum`, `Matrix.IsSpectrallyStable`, `Matrix.IsSpectrallyUnstable`, `Matrix.IsNeutrallyStable`): membership and stability predicates, `Finset.sup'` dominant-real-part characterization `IsSpectrallyStable (S : Set ℂ) ↔ S.sup' hne Complex.re < 0`, complex-conjugate invariance of `saddleSpectrum`, and finiteness of `saddleSpectrum` for real `(A, M, B)` with `M.PosDef` and `B.HasFullRowRank` via reduction to the spectrum of a finite-dimensional endomorphism on `ker(B)`.
4. **Damped Picard / under-relaxation iteration** (`SaddlePoint.relaxedStep`): evaluation, endpoint identities (`ω = 0`, `ω = 1`), fixed-point equivalence for `ω ≠ 0`, preservation of convex sets (`ω ∈ [0, 1]`), affine subspaces, and linear subspaces, Banach contraction preservation with factor `(1 - ω) + ω * K < 1` and global convergence to the unique fixed point of `T`, and stabilization of expansive negative-scaling maps `T x = -α • x` (`α > 1`) for `0 < ω < 2 / (1 + α)`.
5. **Non-vacuity and sharpness witnesses**: concrete `Fin 2`/`Fin 1` stable saddle eigenproblem, `Fin 3`/`Fin 1` unstable Hopf complex-conjugate pair, spurious zero-velocity pressure mode when `¬ B.HasFullRowRank`, and relaxation stabilization of `x ↦ -2 • x` at `ω = 1 / 2`.

**Main declarations**

- Degenerate mass matrix & saddle eigenpairs: `Matrix.saddleMassMatrix`, `Matrix.saddleMassMatrix_def`, `Matrix.saddleMassMatrix_mulVec_sumElim`, `Matrix.not_isUnit_saddleMassMatrix`, `Matrix.IsSaddleGeneralizedEigenpair`, `Matrix.isSaddleGeneralizedEigenpair_def`, `Matrix.isSaddleGeneralizedEigenpair_iff`, `Matrix.IsSaddleGeneralizedEigenpair.ne_zero`, `Matrix.IsSaddleGeneralizedEigenpair.momentum_eq`, `Matrix.IsSaddleGeneralizedEigenpair.constraint_eq`, `Matrix.IsSaddleGeneralizedEigenpair.smul_of_isUnit`, `Matrix.IsSaddleGeneralizedEigenpair.smul`, `Matrix.isSaddleGeneralizedEigenpair_iff_block_mulVec`, `Matrix.block_mulVec_sumElim_zero_iff`, `Matrix.HasFullRowRank.eq_zero_of_block_mulVec_sumElim_zero`, `Matrix.IsSaddleGeneralizedEigenpair.mem_ker`, `Matrix.IsSaddleGeneralizedEigenpair.solenoidal_pairing`, `Matrix.IsSaddleGeneralizedEigenpair.star_solenoidal_pairing`, `Matrix.IsSaddleGeneralizedEigenpair.re_eq_div_complexQuadForm`, `Matrix.IsSaddleGeneralizedEigenpair.re_lt_zero_of_quadForm_neg_on_ker`, `Matrix.IsSaddleGeneralizedEigenpair.conj`, `Matrix.IsSaddleGeneralizedEigenpair.pressure_eq`, `Matrix.IsSaddleGeneralizedEigenpair.pressure_unique`.
- Shift-and-invert transformation: `Matrix.shiftInvertMatrix`, `Matrix.shiftInvertMatrix_def`, `Matrix.mulVec_eq_smul_iff_shiftInvert`, `Matrix.hasEigenvector_shiftInvert_iff`, `Matrix.mem_spectrum_shiftInvert_of_mulVec_eq_smul`, `Matrix.IsSaddleGeneralizedEigenpair.shiftInvert_mulVec`, `Matrix.shiftInvert_saddle_zero_velocity_mulVec`.
- Saddle spectrum & linear spectral stability: `Matrix.saddleSpectrum`, `Matrix.saddleSpectrum_def`, `Matrix.mem_saddleSpectrum_iff`, `Matrix.IsSpectrallyStable`, `Matrix.isSpectrallyStable_def`, `Matrix.isSpectrallyStable_iff`, `Matrix.IsSpectrallyUnstable`, `Matrix.isSpectrallyUnstable_def`, `Matrix.isSpectrallyUnstable_iff`, `Matrix.IsNeutrallyStable`, `Matrix.isNeutrallyStable_def`, `Matrix.isNeutrallyStable_iff`, `Matrix.isSpectrallyStable_finset_iff_sup'_re_lt_zero`, `Matrix.star_mem_saddleSpectrum_of_mem`, `Matrix.isSpectrallyStable_saddleSpectrum_of_quadForm_neg`, `Matrix.finite_saddleSpectrum`.
- Relaxed Picard iteration: `SaddlePoint.relaxedStep`, `SaddlePoint.relaxedStep_def`, `SaddlePoint.relaxedStep_apply`, `SaddlePoint.relaxedStep_zero`, `SaddlePoint.relaxedStep_one`, `SaddlePoint.relaxedStep_eq_self_iff`, `SaddlePoint.mapsTo_relaxedStep_of_convex`, `SaddlePoint.relaxedStep_mem_affineSubspace`, `SaddlePoint.relaxedStep_mem_submodule`, `SaddlePoint.contractingWith_relaxedStep`, `SaddlePoint.tendsto_iterate_relaxedStep`, `SaddlePoint.contractingWith_relaxedStep_neg_smul`.
- Witnesses: `Matrix.exists_stable_saddleEigenpair_fin_two`, `Matrix.exists_hopf_conjugate_pair_fin_three`, `Matrix.exists_spurious_pressure_mode_fin_two`, `SaddlePoint.exists_relaxedStep_stabilizes_neg_two`.

**Literature-linked results**

- *theorem, exact match* — Generalized saddle-point eigenproblems with degenerate block-diagonal mass matrix diag(M, 0), discrete solenoidal-subspace reduction, spectral stability predicates, shift-and-invert reduction, and relaxed Picard step. (60 declarations; Benzi, Golub & Liesen 2005; Golub & Van Loan 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Ortega & Rheinboldt 2000](https://doi.org/10.1137/1.9780898719468), *Iterative Solution of Nonlinear Equations in Several Variables*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*


### Constrained Static Condensation and Hybridized Saddle-Point Systems

`PaperLib.NumericalAnalysis.SaddlePoint.HybridCondensation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/HybridCondensation.lean) · 61 public theorems · 6 definitions · 1,062 lines

Finite-dimensional block-matrix, spectral, domain-decomposition, and assembly-equivalence theory for $3 \times 3$ hybridized saddle-point linear systems arising in hybridized mixed finite element and discontinuous Galerkin discretizations:

1. **Hybridized operators and recovery maps**: `Matrix.hybridSaddleMatrix`, `Matrix.constrainedLocalInv`, `Matrix.hybridMultiplierSchur`, `Matrix.hybridMultiplierRhs`, `Matrix.hybridPressureRecovery`, `Matrix.hybridVelocityRecovery`, symmetry, annihilation `E * C = 0`, generalized-inverse identity `C * M * C = C`, and $3 \times 3$ block LDU factorization.
2. **Real spectral & SPD characterizations**: positive semidefiniteness of `constrainedLocalInv` and `hybridMultiplierSchur`, `ker(constrainedLocalInv M E) = range(Eᵀ)`, and equivalence of `(hybridMultiplierSchur M E N).PosDef` with `(fromRows (-E) Nᵀ).HasFullRowRank`.
3. **Static condensation & unique solvability**: equivalence between the $3 \times 3$ hybridized system and skeletal Schur condensation with local recovery, plus invertibility and `∃!` solvability.
4. **Block-diagonal subdomain decoupling (`Matrix.blockDiagonal'`)**: preservation of full row rank, block-diagonal commutation for `schurComplement1` and `constrainedLocalInv`, parallel sum assembly of `hybridMultiplierSchur`, and subdomain-local recovery formulas.
5. **Unbroken-vs-hybridized assembly equivalence**: `(Rᵀ * M * R).PosDef`, Euclidean duality `ker(Nᵀ) = range(R) ⟹ ker(Rᵀ) = range(N)`, `(E * R).HasFullRowRank`, and exact solution identification with the unbroken $2 \times 2$ mixed system.
6. **Finite-dimensional witnesses**: paired `Fin 2` / `Fin 1` positive-definite and sharpness witnesses for `hybridMultiplierSchur`.

**Main declarations**

- Operators & recovery: `Matrix.hybridSaddleMatrix`, `Matrix.constrainedLocalInv`, `Matrix.hybridMultiplierSchur`, `Matrix.hybridMultiplierRhs`, `Matrix.hybridPressureRecovery`, `Matrix.hybridVelocityRecovery`, `Matrix.hybridVelocityRecovery_eq_of_hybridPressureRecovery`.
- Ring identities & block LDU: `Matrix.isSymm_hybridSaddleMatrix`, `Matrix.isSymm_constrainedLocalInv`, `Matrix.isSymm_hybridMultiplierSchur`, `Matrix.hybridSaddleMatrix_eq_ldu`, `Matrix.det_hybridSaddleMatrix`, `Matrix.isUnit_hybridSaddleMatrix_iff`.
- Real spectral & SPD criteria: `Matrix.mul_constrainedLocalInv_eq_zero`, `Matrix.constrainedLocalInv_mul_transpose_eq_zero`, `Matrix.constrainedLocalInv_mul_self`, `Matrix.posSemidef_constrainedLocalInv`, `Matrix.constrainedLocalInv_mulVec_eq_zero_iff`, `Matrix.posSemidef_hybridMultiplierSchur`, `Matrix.posDef_hybridMultiplierSchur_iff_forall`, `Matrix.posDef_hybridMultiplierSchur_iff_hasFullRowRank`, `Matrix.posDef_hybridMultiplierSchur_iff_fromRows_hasFullRowRank`, `Matrix.isUnit_hybridMultiplierSchur`.
- Condensation & solvability: `Matrix.mulVec_hybridVelocityRecovery_of_hybridPressureRecovery`, `Matrix.hybridSaddleMatrix_mulVec_eq_iff_staticCondensation`, `Matrix.isUnit_hybridSaddleMatrix_of_posDef`, `Matrix.existsUnique_hybridSaddleMatrix_mulVec_of_posDef`.
- Subdomain decoupling: `Matrix.hasFullRowRank_blockDiagonal'_iff`, `Matrix.hasFullRowRank_blockDiagonal'`, `Matrix.schurComplement1_blockDiagonal'`, `Matrix.constrainedLocalInv_blockDiagonal'`, `Matrix.hybridMultiplierSchur_blockDiagonal'`, `Matrix.hybridPressureRecovery_blockDiagonal'_apply`, `Matrix.hybridVelocityRecovery_blockDiagonal'_apply`.
- Unbroken assembly: `Matrix.PosDef.transpose_mul_mul_same`, `Matrix.transpose_mul_eq_zero_of_ker_eq_range`, `Matrix.exists_mulVec_eq_of_transpose_mulVec_eq_zero`, `Matrix.transpose_mulVec_eq_zero_iff_exists_mulVec_eq`, `Matrix.hasFullRowRank_mul_of_fromRows_hasFullRowRank`, `Matrix.exists_hybridSaddleMatrix_mulVec_of_unbroken`, `Matrix.eq_of_hybridSaddleMatrix_mulVec_of_unbroken`, `Matrix.exists_hybridSaddleMatrix_mulVec_zero_of_unbroken`, `Matrix.eq_of_hybridSaddleMatrix_mulVec_zero_of_unbroken`.
- Witnesses: `Matrix.exists_hybridMultiplierSchur_posDef_witness`, `Matrix.exists_hybridMultiplierSchur_posSemidef_not_posDef_witness`.

**Literature-linked results**

- *theorem, exact match* — Constrained static condensation for 3×3 hybridized saddle-point linear systems, local constrained inverses, multiplier Schur complement positive definiteness, subdomain recovery formulas, and block-diagonal assembly. (61 declarations; Cockburn, Gopalakrishnan & Lazarov 2009; Benzi, Golub & Liesen 2005; Brezzi 1974)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Cockburn, Gopalakrishnan & Lazarov 2009](https://doi.org/10.1137/070706616), *Unified Hybridization of Discontinuous Galerkin, Mixed, and Continuous Galerkin Methods for Second Order Elliptic Problems*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*


### Sylvester Inertia, Reduced-Hessian Regularity, and Saddle-Point Regularization

`PaperLib.NumericalAnalysis.SaddlePoint.Inertia` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/Inertia.lean) · 68 public theorems · 4 definitions · 1,168 lines

Spectral inertia theory, reduced-Hessian KKT regularity, primal-dual inertia correction, and singular-value full-row-rank bridges for symmetric saddle-point systems:

1. **Sylvester inertia of real symmetric matrices (`Matrix.posEigCount`, `Matrix.negEigCount`, `Matrix.zeroEigCount`, `Matrix.matrixInertia`)**: eigenvalue sign counts, partition of matrix dimension and rank, invertibility and definiteness characterizations, negation symmetry, Courant–Fischer / Sylvester subspace dimension bounds, Sylvester's law of inertia under invertible congruence `Pᵀ * K * P` and `P * K * Pᵀ`, block-diagonal additivity on `fromBlocks A 0 0 D`, and block LDU inertia formulas for `stabilizedSaddleMatrix A B S`.
2. **Gould / Nocedal–Wright KKT nonsingularity and inertia equivalence**: nonsingularity and unique solvability of `stabilizedSaddleMatrix H B 0` when `B` has full row rank and `H` (not necessarily symmetric) is strictly positive on `ker B \ {0}`, and for symmetric `H` the exact equivalence between `matrixInertia hK = (Fintype.card n, Fintype.card m, 0)` and full row rank of `B` together with reduced-Hessian positivity on `ker B \ {0}`.
3. **Wächter–Biegler Algorithm IC primal-dual inertia regularization**: existence of nonnegative primal shifts `δw ≥ 0` achieving exact inertia `(Fintype.card n, Fintype.card m, 0)` and nonsingularity for `stabilizedSaddleMatrix (H + δw • 1) B 0` when `B.HasFullRowRank`, and for `stabilizedSaddleMatrix (H + δw • 1) B (δc • 1)` (`δc > 0`) for arbitrary (possibly rank-deficient) constraint blocks `B`.
4. **Singular-value lower bound bridge for tall Jacobian transposes**: equivalence between uniform singular-value lower bounds `∀ k < Fintype.card m, σ₀ ≤ (toEuclideanLin A).singularValues k`, Euclidean norm expansion `∀ v, σ₀ * ‖v‖ ≤ ‖toEuclideanLin A v‖`, the smallest singular value `σ₀ ≤ (toEuclideanLin A).singularValues (Fintype.card m - 1)` when `0 < Fintype.card m`, and the resulting full-row-rank property `Aᵀ.HasFullRowRank` when `0 < σ₀`.
5. **Concrete `Fin 2` / `Fin 1` benchmark witnesses**: indefinite `H` positive on `ker B` with inertia `(2, 1, 0)`, rank-full `B` with `H` degenerate on `ker B` yielding a singular KKT matrix, Algorithm IC regularization of a rank-deficient indefinite KKT system, and a tall `Fin 2 × Fin 1` singular-value full-row-rank witness.

**Main declarations**

- Sylvester inertia: `Matrix.posEigCount`, `Matrix.negEigCount`, `Matrix.zeroEigCount`, `Matrix.matrixInertia`, `Matrix.posEigCount_def`, `Matrix.negEigCount_def`, `Matrix.zeroEigCount_def`, `Matrix.matrixInertia_def`, `Matrix.matrixInertia_fst`, `Matrix.matrixInertia_snd_fst`, `Matrix.matrixInertia_snd_snd`, `Matrix.matrixInertia_eq_iff`, `Matrix.posEigCount_congr`, `Matrix.negEigCount_congr`, `Matrix.zeroEigCount_congr`, `Matrix.matrixInertia_congr`, `Matrix.posEigCount_add_negEigCount_add_zeroEigCount`, `Matrix.posEigCount_le_card`, `Matrix.negEigCount_le_card`, `Matrix.zeroEigCount_le_card`, `Matrix.posEigCount_add_negEigCount_eq_rank`, `Matrix.zeroEigCount_eq_zero_iff_isUnit`, `Matrix.posEigCount_eq_card_iff_posDef`, `Matrix.matrixInertia_eq_card_iff_posDef`, `Matrix.negEigCount_eq_zero_iff_posSemidef`, `Matrix.posEigCount_zero`, `Matrix.negEigCount_zero`, `Matrix.zeroEigCount_zero`, `Matrix.matrixInertia_zero`, `Matrix.posEigCount_one`, `Matrix.negEigCount_one`, `Matrix.zeroEigCount_one`, `Matrix.matrixInertia_one`, `Matrix.posEigCount_neg`, `Matrix.negEigCount_neg`, `Matrix.zeroEigCount_neg`, `Matrix.matrixInertia_neg`, `Matrix.matrixInertia_eq_zero_card_iff_neg_posDef`, `Matrix.matrixInertia_eq_zero_card_of_neg_posDef`.
- Subspace bounds, congruence & block LDU inertia: `Matrix.finrank_le_posEigCount_of_dotProduct_pos`, `Matrix.finrank_le_negEigCount_of_dotProduct_neg`, `Matrix.finrank_add_posEigCount_le_card_of_dotProduct_nonpos`, `Matrix.finrank_add_negEigCount_le_card_of_dotProduct_nonneg`, `Matrix.posEigCount_transpose_mul_mul`, `Matrix.negEigCount_transpose_mul_mul`, `Matrix.zeroEigCount_transpose_mul_mul`, `Matrix.matrixInertia_transpose_mul_mul`, `Matrix.matrixInertia_mul_mul_transpose`, `Matrix.posEigCount_fromBlocks_zero`, `Matrix.negEigCount_fromBlocks_zero`, `Matrix.zeroEigCount_fromBlocks_zero`, `Matrix.matrixInertia_fromBlocks_zero`, `Matrix.matrixInertia_stabilizedSaddleMatrix_of_isUnit`, `Matrix.matrixInertia_stabilizedSaddleMatrix_of_posDef_stabilizedSchur`, `Matrix.matrixInertia_stabilizedSaddleMatrix_of_posDef`, `Matrix.matrixInertia_stabilizedSaddleMatrix_of_hasFullRowRank`.
- Gould KKT nonsingularity & inertia equivalence: `Matrix.isUnit_stabilizedSaddleMatrix_zero_of_pos_on_ker`, `Matrix.existsUnique_stabilizedSaddleMatrix_zero_mulVec_of_pos_on_ker`, `Matrix.matrixInertia_stabilizedSaddleMatrix_zero_iff`.
- IPOPT Algorithm IC inertia regularization: `Matrix.exists_threshold_shift_inertia_stabilizedSaddleMatrix_zero`, `Matrix.exists_nonneg_shift_inertia_stabilizedSaddleMatrix_zero`, `Matrix.exists_threshold_shift_inertia_stabilizedSaddleMatrix_pos`, `Matrix.exists_nonneg_shift_inertia_stabilizedSaddleMatrix_pos`.
- Singular-value lower bound bridge: `Matrix.forall_lt_card_le_singularValues_iff_norm_le`, `Matrix.forall_lt_card_le_singularValues_iff_le_last`, `Matrix.hasFullRowRank_transpose_of_forall_lt_card_le_singularValues`, `Matrix.hasFullRowRank_transpose_of_norm_le`, `Matrix.hasFullRowRank_transpose_of_le_singularValues_last`.
- Witnesses: `Matrix.exists_indefinite_pos_on_ker_inertia_fin_two`, `Matrix.exists_degenerate_on_ker_not_isUnit_fin_two`, `Matrix.exists_ic_regularization_rank_deficient_fin_two`, `Matrix.exists_singularValues_bridge_fin_two_one`.

**Literature-linked results**

- *theorem, exact match* — Sylvester inertia counts (posEigCount, negEigCount, zeroEigCount, matrixInertia), congruence invariance, reduced-Hessian KKT regularity, and primal-dual inertia correction. (68 declarations; Horn & Johnson 1985; Haynsworth 1968; Benzi, Golub & Liesen 2005)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Haynsworth 1968](https://doi.org/10.1016/0024-3795(68)90050-5), *Determination of the inertia of a partitioned Hermitian matrix*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*


### Inertia and Silvester–Wathen Spectral Bounds for Symmetric Saddle-Point Systems

`PaperLib.NumericalAnalysis.SaddlePoint.InertiaBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/InertiaBounds.lean) · 12 public theorems · 0 definitions · 661 lines

Textbook spectral foundations for symmetric 2 × 2 block saddle-point matrices `fromBlocks A Bᵀ B (-C)` over finite index spaces `n ⊕ m`:

1. **Symmetric PSD operator-square bound (`Matrix.IsSymm.dotProduct_mulVec_self_le_of_nonneg`)**: if `H` is symmetric and `0 ≤ u ⬝ᵥ (H *ᵥ u) ≤ c * (u ⬝ᵥ u)` for all `u`, then `(H *ᵥ x) ⬝ᵥ (H *ᵥ x) ≤ c * (x ⬝ᵥ (H *ᵥ x))`.
2. **Exact inertia of nonsingular symmetric saddle-point matrices (`Matrix.inertia_fromBlocks_saddle`)**: when `A` and `C` are positive semidefinite over `ℝ` and `fromBlocks A Bᵀ B (-C)` is invertible, Cauchy interlacing gives `Fintype.card n` strictly positive eigenvalues and `Fintype.card m` strictly negative eigenvalues.
3. **Silvester–Wathen (1994, Lemma 2.2) eigenvalue inclusion intervals (`Matrix.eigenvalues_fromBlocks_saddle_mem_Icc_union`, `Matrix.eigenvalues_fromBlocks_saddle_mem_of_posDef`)**: sharp two-interval enclosure for all eigenvalues of `fromBlocks A Bᵀ B (-C)` in terms of extremal Rayleigh bounds (and extremal eigenvalues / singular values via `Matrix.HasFullRowRank`) of `A`, `C`, and `B * Bᵀ`.
4. **Sharpness and endpoint attainment (`Matrix.exists_fromBlocks_saddle_inertia_bounds_fin_two`)**: concrete `Fin 2 × Fin 1` saddle-point system realizing both positive and negative inertia counts and eigenvalues `1` and `(1 ± √5) / 2`.

**Main declarations**

- `Matrix.IsSymm.dotProduct_mulVec_self_le_of_nonneg`
- `Matrix.isHermitian_fromBlocks_saddle`
- `Matrix.eigenvalues_fromBlocks_saddle_ne_zero`
- `Matrix.inertia_fromBlocks_saddle`
- `Matrix.card_pos_eigenvalues_fromBlocks_saddle`
- `Matrix.card_neg_eigenvalues_fromBlocks_saddle`
- `Matrix.eigenvalues_fromBlocks_saddle_mem_Icc_of_pos`
- `Matrix.eigenvalues_fromBlocks_saddle_mem_Icc_of_neg`
- `Matrix.eigenvalues_fromBlocks_saddle_mem_Icc_union`
- `Matrix.eigenvalues_fromBlocks_saddle_mem_Icc_union_of_mulVec`
- `Matrix.eigenvalues_fromBlocks_saddle_mem_of_posDef`
- `Matrix.exists_fromBlocks_saddle_inertia_bounds_fin_two`

**Literature-linked results**

- *theorem, exact match* — Exact inertia and Silvester–Wathen (1994) positive/negative eigenvalue inclusion intervals for symmetric 2×2 stabilized saddle-point matrices [[A, Bᵀ], [B, -C]]. (12 declarations; Silvester & Wathen 1994; Wathen & Silvester 1993; Benzi, Golub & Liesen 2005)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Silvester & Wathen 1994](https://doi.org/10.1137/0731070), *Fast Iterative Solution of Stabilised Stokes Systems Part II: Using General Block Preconditioners*; [Wathen & Silvester 1993](https://doi.org/10.1137/0730031), *Fast Iterative Solution of Stabilised Stokes Systems. Part I: Using Simple Diagonal Preconditioners*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*


### Smallest Row Singular Value and Saddle-Point KKT Inverse Norm Bounds

`PaperLib.NumericalAnalysis.SaddlePoint.InverseNormBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/InverseNormBound.lean) · 23 public theorems · 4 definitions · 966 lines

Quantitative Euclidean operator-norm bounds and nonsingularity criteria for $2 \times 2$ block saddle-point Karush--Kuhn--Tucker (KKT) matrices $$K = \begin{pmatrix} H & G^\top \\ G & 0 \end{pmatrix} \in \mathbb{R}^{(n \oplus m) \times (n \oplus m)},$$ formulated via the smallest row singular value $\sigma_{\min}(G) = \sqrt{\lambda_{\min}(G G^\top)}$ of the constraint Jacobian $G \in \mathbb{R}^{m \times n}$.

**Main declarations**

- **Smallest row singular value**: `Matrix.posSemidef_mul_transpose_self`, `Matrix.minRowSingularValue`, `Matrix.minRowSingularValue_def`, `Matrix.minRowSingularValue_nonneg`, `Matrix.minRowSingularValue_sq`, `Matrix.minRowSingularValue_sq_mul_norm_sq_le_inner_mul_transpose`, `Matrix.minRowSingularValue_mul_norm_le_norm_transpose_mulVec`, `Matrix.le_minRowSingularValue_of_forall`, `Matrix.minRowSingularValue_pos_of_forall`, `Matrix.minRowSingularValue_le_l2_opNorm`, `Matrix.minRowSingularValue_sq_mul_norm_sq_le_norm_mul_transpose_mulVec`, `Matrix.hasFullRowRank_of_minRowSingularValue_pos`, `Matrix.isUnit_mul_transpose_of_minRowSingularValue_pos`, `Matrix.l2_opNorm_inv_mul_transpose_le_inv_minRowSingularValue_sq`, `Matrix.hasGramBounds_of_minRowSingularValue_pos`.
- **Saddle-point KKT matrix bounds and invertibility**: `Matrix.isSymm_saddleKKT`, `Matrix.l2_opNorm_saddleKKT_le`, `Matrix.minRowSingularValue_le_l2_opNorm_saddleKKT`, `Matrix.isUnit_saddleKKT`, `Matrix.norm_solution_saddleKKT_le`, `Matrix.l2_opNorm_inv_saddleKKT_le`, `Matrix.saddleKKT_inv_bound_le_seven_twentieths_psi`.
- **Concrete witnesses**: `Matrix.exists_indefinite_saddleKKT_inverseNorm_witness_fin2_fin1`, `Matrix.exists_singular_saddleKKT_without_coercivity_fin2_fin1`.

**Literature-linked results**

- *theorem, exact match* — Smallest row singular value minRowSingularValue of constraint Jacobians and quantitative Euclidean inverse-norm bounds for 2×2 symmetric KKT saddle-point matrices. (23 declarations; Nocedal & Wright 2006; Benzi, Golub & Liesen 2005; Brezzi 1974)

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Trefethen & Bau 1997](https://doi.org/10.1137/1.9780898719574), *Numerical Linear Algebra*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*


### Malkus Generalized Eigenvalue Characterization of the Algebraic Inf–Sup Constant

`PaperLib.NumericalAnalysis.SaddlePoint.Malkus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/Malkus.lean) · 40 public theorems · 7 definitions · 987 lines

Flags: 1 formalization caveat

Finite-dimensional linear-algebraic and Hilbert-space Gram projection infrastructure underlying Malkus's generalized eigenvalue characterization of the discrete inf–sup constant:

1. **Weighted orthogonal complement (`Matrix.weightedOrthKer`)**: `T`-orthogonal complement of `ker(C)`, trivial intersection with `ker(C)` under `T ≥ 0` and `ker(T) ∩ ker(C) = {0}`, dimension `Fintype.card m`, direct-sum splitting, and nonzero existence.
2. **Explicit SPD `T`-orthogonal projections (`Matrix.weightedOrthProjMatrix`, `Matrix.weightedOrthProj`, `Matrix.weightedKerProj`)**: `P = T⁻¹ Cᵀ (C T⁻¹ Cᵀ)⁻¹ C` and `I - P`, constraint preservation, `T`-Pythagorean identity, idempotence, and non-vanishing on `weightedOrthKer C A`.
3. **Malkus spectral and Rayleigh characterizations (`Matrix.algInfSup`, `Matrix.genInfSupEigSet`, `Matrix.genInfSupRayleighSet`)**: positivity, `(algInfSup C T W) ^ 2 = λ_min(W^{-1/2} C T⁻¹ Cᵀ W^{-1/2})`, generalized eigenpair and `weightedOrthKer` Rayleigh infimum/attainment theorems, coercivity, lower-bound criterion, and dual-metric scaling.
4. **Finite-span Hilbert-space Gram projection identities**: inner product and family formulas for `Submodule.starProjection` onto `span(Ψ)` via `gramMass`, and additive fluctuation–projection Gram mass splitting.
5. **Domain-authentic `[Nontrivial]` witnesses**: `Fin 2` / `Fin 1` Malkus witness and `EuclideanSpace ℝ (Fin 2)` Gram projection witness.

**Main declarations**

- `Matrix.weightedOrthKer`, `Matrix.weightedOrthKer_def`, `Matrix.mem_weightedOrthKer_iff`, `Matrix.weightedOrthKer_inf_ker_eq_bot`, `Matrix.finrank_weightedOrthKer`, `Matrix.weightedOrthKer_sup_ker_eq_top`, `Matrix.exists_ne_zero_mem_weightedOrthKer`.
- `Matrix.weightedOrthProjMatrix`, `Matrix.weightedOrthProjMatrix_def`, `Matrix.weightedOrthProj`, `Matrix.weightedOrthProj_def`, `Matrix.weightedOrthProj_apply`, `Matrix.weightedKerProj`, `Matrix.weightedKerProj_def`, `Matrix.weightedKerProj_apply`, `Matrix.weightedOrthProj_add_weightedKerProj`, `Matrix.mulVec_weightedOrthProj_eq`, `Matrix.weightedKerProj_mem_ker`, `Matrix.weightedOrthProj_mem_weightedOrthKer`, `Matrix.dotProduct_mulVec_weightedOrthProj_add_weightedKerProj`, `Matrix.weightedOrthProj_idem`, `Matrix.weightedOrthProj_eq_self_of_mem_weightedOrthKer`, `Matrix.weightedOrthProj_ne_zero_of_mem_weightedOrthKer`.
- `Matrix.algInfSup`, `Matrix.algInfSup_def`, `Matrix.genInfSupEigSet`, `Matrix.genInfSupEigSet_def`, `Matrix.mem_genInfSupEigSet_iff`, `Matrix.genInfSupRayleighSet`, `Matrix.genInfSupRayleighSet_def`, `Matrix.mem_genInfSupRayleighSet_iff`, `Matrix.algInfSup_pos`, `Matrix.algInfSup_sq_eq_minEigenvalue`, `Matrix.algInfSup_sq_mem_genInfSupEigSet`, `Matrix.algInfSup_sq_le_of_mem_genInfSupEigSet`, `Matrix.sInf_genInfSupEigSet_eq_algInfSup_sq`, `Matrix.algInfSup_sq_mem_genInfSupRayleighSet`, `Matrix.algInfSup_sq_le_of_mem_genInfSupRayleighSet`, `Matrix.sInf_genInfSupRayleighSet_eq_algInfSup_sq`, `Matrix.algInfSup_sq_mul_le_of_mem_weightedOrthKer`, `Matrix.le_algInfSup_of_forall_exists`, `Matrix.algInfSup_smul_right`.
- `Matrix.inner_starProjection_eq_dotProduct_inv_gramMass`, `Matrix.inner_starProjection_family_eq_transpose_mul_inv_mul`, `Matrix.gramMass_eq_fluctuation_add_proj`.
- `Matrix.exists_malkus_fin_two_witness`, `Matrix.exists_gramMass_projection_witness`.

**Literature-linked results**

- *theorem, exact match* — Weighted orthogonal complement of ker(C), explicit SPD weighted projections, and Malkus generalized eigenvalue / Rayleigh quotient characterization of the discrete algebraic inf-sup constant algInfSup. (40 declarations; Brezzi 1974; Benzi, Golub & Liesen 2005; Silvester & Wathen 1994)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*; [Silvester & Wathen 1994](https://doi.org/10.1137/0731070), *Fast Iterative Solution of Stabilised Stokes Systems Part II: Using General Block Preconditioners*


### Penalized Saddle-Point Problems and Uniform Braess Stability

`PaperLib.NumericalAnalysis.SaddlePoint.PenalizedSaddlePoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/PenalizedSaddlePoint.lean) · 18 public theorems · 7 definitions · 844 lines

This module develops continuous well-posedness and parameter-uniform stability for penalized mixed saddle-point systems on real Hilbert spaces `X` and `M`: $$a(x, y) + b(y, \lambda) = F(y) \quad (\forall y \in X), \qquad b(x, \mu) - \varepsilon^2 \langle \lambda, \mu \rangle_M = G(\mu) \quad (\forall \mu \in M),$$ following Braess's stability framework for saddle-point problems with penalty terms:

1. **Combined penalized saddle-point bilinear form (`ContinuousLinearMap.penalizedSaddleForm`)**: construction on the `L²`-product Hilbert space `WithLp 2 (X × M)` and evaluation/symmetry API.
2. **Uniform inf–sup stability and Nečas–Babuška isomorphism**: explicit positive inf–sup constant `penalizedSaddleInfSupConst α β ‖a‖ εMax` independent of `ε ∈ [-εMax, εMax]` whenever `a` is symmetric, globally positive semidefinite, and `α`-coercive on `b.ker`, and `b.flip` satisfies the LBB inf–sup condition with constant `β > 0`.
3. **Existence, uniqueness, and uniform stability (`existsUnique_penalizedSaddlePoint`, `penalizedSaddleSolution`, `penalizedSaddlePrimal`, `penalizedSaddleMultiplier`)**: unique solvability and `ε`-uniform a priori estimates on `[-εMax, εMax]`, with specialization to unit-bounded penalties `|ε| ≤ 1`.
4. **Domain-authentic non-vacuity and sharpness witnesses**: concrete realization on `EuclideanSpace ℝ (Fin 2) × ℝ` where `a` is positive semidefinite without global coercivity and `ε` varies across `[-1, 1]`.

**Main declarations**

- `ContinuousLinearMap.penalizedSaddleForm`, `ContinuousLinearMap.penalizedSaddleForm_def`, `ContinuousLinearMap.penalizedSaddleForm_apply`, `ContinuousLinearMap.penalizedSaddleForm_symm`.
- `ContinuousLinearMap.penalizedSaddleInfSupConst`, `ContinuousLinearMap.penalizedSaddleInfSupConst_pos`, `ContinuousLinearMap.penalizedSaddleForm_satisfiesInfSupWith`, `ContinuousLinearMap.penalizedSaddleForm_isAdjointNondegenerate`.
- `ContinuousLinearMap.existsUnique_penalizedSaddlePoint`, `ContinuousLinearMap.penalizedSaddleSolution`, `ContinuousLinearMap.penalizedSaddlePrimal`, `ContinuousLinearMap.penalizedSaddleMultiplier`, `ContinuousLinearMap.penalizedSaddlePrimal_eq`, `ContinuousLinearMap.penalizedSaddleConstraint_eq`, `ContinuousLinearMap.eq_penalizedSaddleSolution`, `ContinuousLinearMap.norm_penalizedSaddleSolution_le`, `ContinuousLinearMap.norm_penalizedSaddlePrimal_le`, `ContinuousLinearMap.norm_penalizedSaddleMultiplier_le`, `ContinuousLinearMap.existsUnique_penalizedSaddlePoint_of_abs_le_one`.
- `ContinuousLinearMap.semidefSaddlePrimalWitness`, `ContinuousLinearMap.penalizedSaddleWitness_hypotheses`, `ContinuousLinearMap.penalizedSaddleWitness_existsUnique`.

**Literature-linked results**

- *theorem, exact match* — Braess (1996) parameter-uniform inf-sup stability and unique solvability for penalized mixed saddle-point problems on real Hilbert spaces. (18 declarations; Braess 1996; Brezzi 1974)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; Rudin 1991, *Functional Analysis*; [Braess 1996](https://doi.org/10.1051/m2an/1996300607311), *Stability of saddle point problems with penalty*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*


### Symmetric Indefinite Saddle-Point Block Inverses, Haynsworth Inertia, and Schur-Projected Hessians

`PaperLib.NumericalAnalysis.SaddlePoint.SchurProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/SchurProjection.lean) · 41 public theorems · 2 definitions · 529 lines

Domain-agnostic numerical linear algebra for $2 \times 2$ symmetric indefinite saddle-point matrices and Schur-projected Hessians under standard Lean axioms:

1. **Canonical symmetric indefinite $2 \times 2$ saddle-point matrix (`Matrix.saddlePointMatrix`)**: block LDU factorization, factored and explicit block inverse over any commutative ring, determinant and nonsingularity criteria, `HasFullRowRank.card_le`, and exact Haynsworth inertia (`posInertia = |m|`, `negInertia = |n|`, `nullity = 0`, `signature = |m| - |n|`).
2. **Schur-projected Hessian (`Matrix.schurProjHessian`)**: $H^{-1}$-idempotence of $\bar{H}_A = A^{\top}(A H^{-1} A^{\top})^{-1} A$ and $H - \bar{H}_A$, positive semidefiniteness of $\bar{H}_A$, $H - \bar{H}_A$, and $H^{-1}(H - \bar{H}_A)H^{-1}$, full-column-rank congruence rank preservation (`Matrix.rank_mul_mul_transpose_eq_of_injective`), kernel identity $\ker(H - \bar{H}_A) = \mathrm{range}(H^{-1} A^{\top})$, exact ranks $|m|$ and $|n| - |m|$, and exact boundary specializations ($\bar{H}_A = H$ when $|m| = |n|$ and $\bar{H}_A = 0$ when `IsEmpty m`).
3. **Concrete `[Nontrivial]` witnesses**: `Fin 2` / `Fin 1` positive witness and a singular counterexample when full row rank fails.

**Main declarations**

- Saddle-point matrix & inertia: `Matrix.saddlePointMatrix`, `Matrix.saddlePointMatrix_def`, `Matrix.saddlePointMatrix_toBlocks₁₁`, `Matrix.saddlePointMatrix_toBlocks₁₂`, `Matrix.saddlePointMatrix_toBlocks₂₁`, `Matrix.saddlePointMatrix_toBlocks₂₂`, `Matrix.saddlePointMatrix_mulVec_sumElim`, `Matrix.isSymm_saddlePointMatrix`, `Matrix.isHermitian_saddlePointMatrix`, `Matrix.fromBlocks_zero₂₂_eq_ldu`, `Matrix.fromBlocks_zero₂₂_inv_eq_factor`, `Matrix.saddlePointMatrix_eq_ldu`, `Matrix.saddlePointMatrix_inv_eq`, `Matrix.det_saddlePointMatrix`, `Matrix.isUnit_saddlePointMatrix_of_isUnit`, `Matrix.HasFullRowRank.card_le`, `Matrix.isUnit_saddlePointMatrix_of_posDef`, `Matrix.posInertia_saddlePointMatrix`, `Matrix.negInertia_saddlePointMatrix`, `Matrix.nullity_saddlePointMatrix`, `Matrix.signature_saddlePointMatrix`.
- Schur-projected Hessian & full-column-rank congruence: `Matrix.schurProjHessian`, `Matrix.schurProjHessian_def`, `Matrix.schurProjHessian_zero_right`, `Matrix.schurProjHessian_of_isEmpty`, `Matrix.isSymm_schurProjHessian`, `Matrix.posSemidef_schurProjHessian`, `Matrix.schurProjHessian_mul_inv_mul_transpose`, `Matrix.schurProjHessian_mul_inv_mul_self`, `Matrix.sub_schurProjHessian_mul_inv_mul_self`, `Matrix.posSemidef_sub_schurProjHessian`, `Matrix.inv_sub_inv_mul_schurProj_eq`, `Matrix.posSemidef_inv_mul_sub_schurProjHessian_mul_inv`, `Matrix.rank_mul_mul_transpose_eq_of_injective`, `Matrix.rank_schurProjHessian_le`, `Matrix.rank_schurProjHessian_eq`, `Matrix.ker_sub_schurProjHessian_eq_range_inv_mul_transpose`, `Matrix.finrank_ker_sub_schurProjHessian_eq`, `Matrix.rank_sub_schurProjHessian_eq`, `Matrix.rank_sub_schurProjHessian_le`, `Matrix.schurProjHessian_eq_self_of_card_eq`.
- Witnesses: `Matrix.exists_saddlePoint_schurProj_fin_two_witness`, `Matrix.exists_not_isUnit_saddlePointMatrix_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Canonical symmetric indefinite 2×2 saddle-point matrix LDU factorization, explicit block inverse, exact Haynsworth inertia, and rank/PSD properties of Schur-projected Hessians. (41 declarations; Haynsworth 1968; Benzi, Golub & Liesen 2005; Horn & Johnson 1985)

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Haynsworth 1968](https://doi.org/10.1016/0024-3795(68)90050-5), *Determination of the inertia of a partitioned Hermitian matrix*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*


### Signed Cholesky Factorizations, Equality-Constrained KKT Systems, and Rank-Revealing Reductions

`PaperLib.NumericalAnalysis.SaddlePoint.SignedCholesky` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/SignedCholesky.lean) · 53 public theorems · 7 definitions · 870 lines

Reusable numerical linear algebra and quadratic optimization infrastructure for indefinite KKT systems and rank-revealing factorizations over `ℝ`:

1. **Signed signature matrix (`Matrix.signedDiag`)**: `diag(I, -I)` symmetry, involutivity, invertibility, and signed dot-product action.
2. **Equality-constrained KKT matrix & Schur complement (`Matrix.kktMatrix`, `Matrix.kktTopLeftSchur`, `Matrix.kktProjectedInv`)**: symmetry, nonsingularity, block inverse, and PSD property of `Q⁻¹ - Q⁻¹ Eᵀ (E Q⁻¹ Eᵀ)⁻¹ E Q⁻¹` and `G * kktProjectedInv * Gᵀ`.
3. **Canonical signed Cholesky factorization (`Matrix.signedChol`)**: `TauCeti.PosDefMatrix` conversion, `signedChol hQ hE`, invertibility, lower triangularity and positive diagonal under `finSumFinEquiv`, and `Λ * signedDiag * Λᵀ = kktMatrix Q E`.
4. **Signed Gramians & equality-constrained QP optimality**: invertibility of signed factors, `G * kktProjectedInv Q E * Gᵀ = M_u * M_uᵀ - M_xi * M_xiᵀ`, KKT optimality, uniqueness, and dual optimal value identity.
5. **Rank-revealing reduction & witnesses**: `ker Fᵀ` basis extension (`J * F = fromRows Dbar 0` with `Dbar.HasFullRowRank`) and `Fin 2` + `Fin 1` / rank-1 witnesses.

**Main declarations**

- Signed signature matrix: `Matrix.signedDiag`, `Matrix.signedDiag_def`, `Matrix.signedDiag_apply₁₁`–`₂₂`, `Matrix.signedDiag_transpose`, `Matrix.isSymm_signedDiag`, `Matrix.signedDiag_mul_signedDiag`, `Matrix.isUnit_signedDiag`, `Matrix.signedDiag_inv`, `Matrix.signedDiag_mulVec_sumElim`, `Matrix.dotProduct_signedDiag_mulVec_sumElim`.
- KKT matrix & Schur complement: `Matrix.kktMatrix`, `Matrix.kktMatrix_def`, `Matrix.kktMatrix_apply₁₁`–`₂₂`, `Matrix.kktMatrix_transpose`, `Matrix.isSymm_kktMatrix`, `Matrix.kktMatrix_mulVec_sumElim`, `Matrix.kktTopLeftSchur`, `Matrix.kktTopLeftSchur_def`, `Matrix.kktProjectedInv`, `Matrix.kktProjectedInv_def`, `Matrix.kktMatrix_mul_inv_blocks`, `Matrix.isUnit_kktMatrix_of_posDef`, `Matrix.kktMatrix_inv_eq`, `Matrix.isSymm_kktProjectedInv`, `Matrix.posSemidef_kktProjectedInv`, `Matrix.posSemidef_mul_kktProjectedInv_mul_transpose`.
- Signed Cholesky: `Matrix.toPosDefMatrix`, `Matrix.coe_toPosDefMatrix`, `Matrix.choleskyFactorOfPosDef`, `Matrix.choleskyFactorOfPosDef_def`, `Matrix.isLowerTriangular_choleskyFactorOfPosDef`, `Matrix.choleskyFactorOfPosDef_diag_pos`, `Matrix.isUnit_choleskyFactorOfPosDef`, `Matrix.choleskyFactorOfPosDef_mul_transpose`, `Matrix.signedChol`, `Matrix.signedChol_def`, `Matrix.signedChol_apply₁₁`–`₂₂`, `Matrix.isUnit_signedChol`, `Matrix.isLowerTriangular_signedChol_reindex`, `Matrix.signedChol_reindex_diag_pos`, `Matrix.signedChol_mul_signedDiag_mul_transpose`, `Matrix.inv_kktMatrix_eq_of_factor`, `Matrix.inv_transpose_mul_signedDiag_mul_inv_signedChol`.
- Signed Gramians, QP optimality, reduction & witnesses: `Matrix.isUnit_of_mul_signedDiag_mul_transpose_eq_kktMatrix`, `Matrix.signed_gramian_eq_of_kktMatrix_factor`, `Matrix.eqConQP_isMin_iff_kktMatrix`, `Matrix.eqConQP_unique_of_kktMatrix`, `Matrix.eqConQP_min_val_eq`, `Matrix.exists_isUnit_mul_eq_fromRows_zero`, `Matrix.exists_signedChol_witness`, `Matrix.exists_rankRevealing_fin_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Signed signature matrix diag(I, -I), equality-constrained KKT matrix and projected inverse, SPD Cholesky factor, and signed Cholesky factorization L J Lᵀ. (53 declarations; Golub & Van Loan 2013; Nocedal & Wright 2006; Benzi, Golub & Liesen 2005)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*


### Saddle-Point Spectral Convergence, Polynomial GMRES Termination, and Complex Rayleigh Quotients

`PaperLib.NumericalAnalysis.SaddlePoint.Spectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/Spectral.lean) · 39 public theorems · 3 definitions · 664 lines

This module develops reusable spectral and Krylov convergence primitives for real saddle-point preconditioners and stationary iterations:

1. **Real-to-complex stationary splitting convergence bridge**: lifting `IsUnit`, matrix inverses, `Matrix.IsMatrixSplitting`, `Matrix.splittingIterMatrix`, and `Matrix.splittingStep` from `ℝ` to `ℂ` via `Complex.ofReal`, characterizing `spectralRadius ℂ T < 1` via complex eigenvalues, and establishing global convergence of real stationary splittings via the complexified spectral radius or generalized eigenvalues `N *ᵥ v = μ • (M *ᵥ v)`, together with `|1 - α⁻¹| < 1 ↔ 1 / 2 < α`.
2. **Polynomial-annihilation GMRES exact termination and unipotent minimal polynomials**: exact termination of `Matrix.gmresIterate` whenever a polynomial `p` with `p(0) ≠ 0` and `p.natDegree ≤ k` annihilates `A`, specialization to `minpoly`, sharp degree characterization `(minpoly K A).natDegree = 2` for non-identity unipotent matrices satisfying `(A - 1) ^ 2 = 0`, guaranteed `2`-step GMRES termination, and a `Fin 2` Jordan-block witness.
3. **Complex Hermitian quadratic forms and Rayleigh quotients for real symmetric matrices**: `Matrix.complexNormSq`, `Matrix.complexQuadForm`, and `Matrix.complexRayleighQuotient` with real/imaginary decompositions, `PosDef`/`PosSemidef` sign inheritance, two-sided spectral enclosures via `Matrix.IsSymm.minEigenvalue` and `Matrix.IsSymm.maxEigenvalue`, and a concrete `Fin 2` witness.

**Main declarations**

- `Matrix.isUnit_map_ofReal_iff`, `Matrix.inv_map_ofReal`, `Matrix.isMatrixSplitting_map_ofReal`, `Matrix.splittingIterMatrix_map_ofReal`, `Matrix.splittingStep_map_ofReal`, `Matrix.spectralRadius_lt_one_iff_forall_eigenvalue_norm_lt_one`, `Matrix.forall_tendsto_splittingStep_iterate_real_iff_spectralRadius_lt_one`, `Matrix.forall_tendsto_splittingStep_iterate_real_iff_forall_genEigenvalue_norm_lt_one`, `Matrix.abs_one_sub_inv_lt_one_iff`.
- `Matrix.sub_toEuclideanLin_gmresIterate_eq_zero_of_aeval_eq_zero`, `Matrix.gmresIterate_eq_inv_toEuclideanLin_of_aeval_eq_zero`, `Matrix.minpoly_eval_zero_ne_zero_of_isUnit`, `Matrix.gmresIterate_eq_inv_toEuclideanLin_of_minpoly_natDegree_le`, `Matrix.minpoly_natDegree_le_two_of_sub_one_sq_eq_zero`, `Matrix.minpoly_natDegree_eq_two_of_sub_one_sq_eq_zero_of_ne_one`, `Matrix.minpoly_natDegree_one`, `Matrix.gmresIterate_two_eq_inv_of_sub_one_sq_eq_zero`, `Matrix.exists_unipotent_gmres_two_step_fin_two`.
- `Matrix.complexNormSq`, `Matrix.complexQuadForm`, `Matrix.complexRayleighQuotient`, `Matrix.complexNormSq_nonneg`, `Matrix.complexNormSq_eq_zero_iff`, `Matrix.complexNormSq_pos_iff`, `Matrix.star_dotProduct_self_eq_ofReal_complexNormSq`, `Matrix.complexNormSq_eq_re_im_sum`, `Matrix.IsSymm.complexQuadForm_eq_re_im_sum`, `Matrix.IsSymm.star_dotProduct_map_ofReal_mulVec_eq_ofReal`, `Matrix.PosDef.complexQuadForm_pos`, `Matrix.PosSemidef.complexQuadForm_nonneg`, `Matrix.IsSymm.minEigenvalue_mul_complexNormSq_le_complexQuadForm`, `Matrix.IsSymm.complexQuadForm_le_maxEigenvalue_mul_complexNormSq`, `Matrix.IsSymm.complexRayleighQuotient_mem_Icc`, `Matrix.PosDef.complexRayleighQuotient_pos`, `Matrix.exists_complexRayleighQuotient_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Minimal-polynomial characterization of exact finite-step GMRES termination (including two-step termination for (T - I)² = 0). (9 declarations; Saad 2003; Greenbaum 1997)
- *theorem, exact match* — Real-to-complex lifting of stationary matrix splittings, spectral-radius convergence criteria, and complex quadratic forms / Rayleigh quotients. (30 declarations; Saad 2003; Horn & Johnson 1985; Benzi, Golub & Liesen 2005)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*


### Stabilized Saddle-Point Systems, Variational Lagrangians, and Matrix Bandwidth

`PaperLib.NumericalAnalysis.SaddlePoint.Stabilized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/Stabilized.lean) · 60 public theorems · 4 definitions · 896 lines

Reusable Layer 3 numerical linear algebra and variational infrastructure for stabilized $2 \times 2$ saddle-point problems, generalized inf–sup Rayleigh quotients, abstract modified Lagrangians, and banded matrices:

1. **Stabilized $2 \times 2$ saddle-point matrix and Schur complement (`Matrix.stabilizedSaddleMatrix`, `Matrix.stabilizedSchur`)**: block symmetry, matrix-vector evaluation, block LDU factorization over any commutative ring when `A` is invertible, determinant and unit equivalences, positive-semidefiniteness of the stabilized Schur complement `B * A⁻¹ * Bᵀ + S`, the exact positive-definiteness criterion `(stabilizedSchur A B S).PosDef ↔ ∀ q, Bᵀ *ᵥ q = 0 → S *ᵥ q = 0 → q = 0`, nonsingularity and unique solvability without requiring `B.HasFullRowRank`, and recovery of the unstabilized (`S = 0`) and full-row-rank regimes.
2. **Generalized inf–sup Rayleigh-quotient monotonicity**: monotonicity of quadratic-form inf–sup lower bounds under Loewner-ordered mass/stabilization matrices `M ≤ M + S`, generalized Rayleigh quotient identity for generalized eigenpairs `K *ᵥ q = μ • (M *ᵥ q)`, and eigenvalue lower bounds for stabilized Schur complements.
3. **Abstract variational stabilized Lagrangian (`SaddlePoint.stabilizedLagrangian`)**: exact algebraic variation identities in the primal and dual variables over real vector spaces, global saddle-point equivalence with the stabilized variational equations under symmetry and positive semidefiniteness, and uniqueness under primal positive definiteness and trivial joint kernel.
4. **Matrix bandwidth theory (`Matrix.HasBandwidth`)**: definitional and contrapositive characterizations, monotonicity in bandwidth, closure under `0`, `1`, `diagonal`, `+`, `-`, scalar multiplication, transpose, and finite sums, and local-support rank-1 outer product (`Matrix.vecMulVec`) bandwidth bounds for assembled stabilization matrices.
5. **Non-vacuity and sharpness witnesses**: concrete `Fin 2` stabilized nonsingular system where `¬ B.HasFullRowRank`, concrete `Fin 2` singular sharpness counterexample where `ker Bᵀ ∩ ker S ≠ {0}`, concrete `Fin 4` bandwidth `2` vs `1` sharpness witness, and concrete variational saddle-point witness.

**Main declarations**

- Stabilized $2 \times 2$ saddle-point systems: `Matrix.stabilizedSaddleMatrix`, `Matrix.stabilizedSaddleMatrix_def`, `Matrix.stabilizedSaddleMatrix_transpose`, `Matrix.isSymm_stabilizedSaddleMatrix`, `Matrix.stabilizedSaddleMatrix_mulVec_sumElim`, `Matrix.stabilizedSchur`, `Matrix.stabilizedSchur_def`, `Matrix.stabilizedSchur_zero_right`, `Matrix.isSymm_stabilizedSchur`, `Matrix.dotProduct_stabilizedSchur_mulVec`, `Matrix.stabilizedSaddleMatrix_eq_ldu`, `Matrix.det_stabilizedSaddleMatrix`, `Matrix.isUnit_stabilizedSaddleMatrix_iff`, `Matrix.PosDef.posSemidef_stabilizedSchur`, `Matrix.PosDef.posDef_stabilizedSchur_iff`, `Matrix.isUnit_stabilizedSaddleMatrix_of_posDef`, `Matrix.existsUnique_stabilizedSaddleMatrix_mulVec_of_posDef`, `Matrix.PosDef.posDef_stabilizedSchur_of_hasFullRowRank`, `Matrix.isUnit_stabilizedSaddleMatrix_of_hasFullRowRank`, `Matrix.PosDef.posDef_stabilizedSchur_zero_iff`, `Matrix.isUnit_stabilizedSaddleMatrix_zero_iff`.
- Generalized inf–sup Rayleigh-quotient monotonicity: `Matrix.sq_mul_dotProduct_le_of_quadForm_le`, `Matrix.PosSemidef.dotProduct_mulVec_le_add`, `Matrix.sq_mul_dotProduct_le_stabilizedSchur_of_strengthened`, `Matrix.generalizedEigenvalue_eq_rayleighQuotient`, `Matrix.sq_le_generalizedEigenvalue_of_infsup`, `Matrix.sq_le_generalizedEigenvalue_stabilizedSchur_of_strengthened`, `Matrix.sq_le_generalizedEigenvalue_strengthened_stabilizedSchur`.
- Abstract variational stabilized Lagrangian: `SaddlePoint.stabilizedLagrangian`, `SaddlePoint.stabilizedLagrangian_def`, `SaddlePoint.stabilizedLagrangian_add_smul_left`, `SaddlePoint.stabilizedLagrangian_add_smul_right`, `SaddlePoint.bilinForm_diag_eq_zero_iff_forall_eq_zero`, `SaddlePoint.isSaddlePoint_stabilizedLagrangian_iff`, `SaddlePoint.stabilizedVariational_unique`, `SaddlePoint.isSaddlePoint_stabilizedLagrangian_unique`.
- Matrix bandwidth theory: `Matrix.HasBandwidth`, `Matrix.hasBandwidth_def`, `Matrix.hasBandwidth_iff`, `Matrix.HasBandwidth.apply_eq_zero`, `Matrix.HasBandwidth.natAbs_sub_le_of_ne_zero`, `Matrix.HasBandwidth.mono`, `Matrix.hasBandwidth_zero`, `Matrix.hasBandwidth_diagonal`, `Matrix.hasBandwidth_one`, `Matrix.HasBandwidth.add`, `Matrix.HasBandwidth.neg`, `Matrix.HasBandwidth.sub`, `Matrix.HasBandwidth.smul`, `Matrix.HasBandwidth.transpose`, `Matrix.hasBandwidth_transpose_iff`, `Matrix.hasBandwidth_sum`, `Matrix.hasBandwidth_vecMulVec_of_support_Icc`, `Matrix.hasBandwidth_sum_smul_vecMulVec_of_support_Icc`, `Matrix.posSemidef_sum_smul_vecMulVec`.
- Witnesses: `Matrix.exists_posDef_stabilizedSchur_not_hasFullRowRank_fin_two`, `Matrix.exists_not_isUnit_stabilizedSaddleMatrix_fin_two`, `Matrix.exists_hasBandwidth_two_not_one_fin_four`, `SaddlePoint.exists_stabilizedLagrangian_saddle_witness`.

**Literature-linked results**

- *theorem, exact match* — Stabilized 2×2 saddle-point matrices and Schur complements, strengthened inf-sup generalized eigenvalue bounds, abstract stabilized Lagrangians, and matrix bandwidth API. (60 declarations; Benzi, Golub & Liesen 2005; Brezzi 1974; Silvester & Wathen 1994)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*; [Silvester & Wathen 1994](https://doi.org/10.1137/0731070), *Fast Iterative Solution of Stabilised Stokes Systems Part II: Using General Block Preconditioners*


### Twofold Saddle-Point Inf–Sup Equivalence and Tensor-Product Couplings

`PaperLib.NumericalAnalysis.SaddlePoint.Twofold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/Twofold.lean) · 75 public theorems · 10 definitions · 1,476 lines

Hilbert-space and matrix-algebraic theory for Type-1 twofold saddle-point problems and tensor-product constraint couplings:

1. **Howell–Walkington Hilbert-space twofold inf–sup equivalence** (`ContinuousLinearMap.twofoldConstraint`): joint constraint `(v, (q, μ)) ↦ b v q + c v μ` on `V × WithLp 2 (Q × L)`, kernel intersection, exact-constant kernel restriction, quantitative converse assembly, and three-way equivalences.
2. **Nonsymmetric Type-1 twofold saddle-point matrices and weighted algebraic inf–sup** (`Matrix.twofoldSaddleMatrix`, `Matrix.scaledTwofoldSaddleMatrix`, `Matrix.SatisfiesWeightedInfSupOn`, `Matrix.SatisfiesWeightedInfSup`): nonsingularity and unique solvability under joint-kernel coercivity without symmetry of `A`, bounded-above `sSup` ratio characterization, isometric bridge to `ContinuousLinearMap.SatisfiesInfSupWith`, equivalence with `Matrix.HasFullRowRank` and `Matrix.algInfSup`, and weighted matrix Howell–Walkington equivalences.
3. **Kronecker and stacked Kronecker inf–sup transfer** (`Matrix.stackedRows`, `Matrix.stackedKronecker`): product-constant transfer on `ker (C ⊗ₖ Ξᵀ)` and multi-block stacked Kronecker full-row-rank / quantitative inf–sup transfer.
4. **Witnesses and sharpness counterexamples** on `Fin 3` and `Fin 2`.

**Main declarations**

- `ContinuousLinearMap`: `twofoldConstraint`, `ker_twofoldConstraint`, `satisfiesInfSupWith_twofoldConstraint_comm`, `satisfiesInfSupWith_split_left_of_twofoldConstraint`, `satisfiesInfSupWith_split_right_of_twofoldConstraint`, `satisfiesInfSupWith_twofoldConstraint_of_split_left`, `satisfiesInfSupWith_twofoldConstraint_of_split_right`, `exists_satisfiesInfSupWith_twofoldConstraint_iff_left`, `exists_satisfiesInfSupWith_twofoldConstraint_iff_right`, `exists_satisfiesInfSupWith_split_left_iff_right`.
- `Matrix`: `twofoldSaddleMatrix`, `scaledTwofoldSaddleMatrix`, `scaledTwofoldSaddleMatrix_mulVec_eq_zero_iff`, `isUnit_scaledTwofoldSaddleMatrix`, `isUnit_twofoldSaddleMatrix`, `existsUnique_scaledTwofoldSaddleMatrix_mulVec`, `existsUnique_twofoldSaddleMatrix_mulVec`, `SatisfiesWeightedInfSupOn`, `SatisfiesWeightedInfSup`, `weightedInfSupRatioSet`, `bddAbove_weightedInfSupRatioSet`, `satisfiesWeightedInfSupOn_iff_sSup`, `weightedSpaceEquiv`, `weightedMatrixBilinear`, `satisfiesWeightedInfSupOn_iff_satisfiesInfSupWith`, `satisfiesWeightedInfSup_iff_satisfiesInfSupWith`, `satisfiesWeightedInfSup_algInfSup`, `exists_satisfiesWeightedInfSup_iff_hasFullRowRank`, `satisfiesWeightedInfSup_iff_le_algInfSup`, `posDef_fromBlocks_zero`, `satisfiesWeightedInfSup_split_left_of_fromRows`, `satisfiesWeightedInfSup_split_right_of_fromRows`, `exists_satisfiesWeightedInfSup_fromRows_iff_left`, `exists_satisfiesWeightedInfSup_fromRows_iff_right`, `fromRows_hasFullRowRank_iff_weightedInfSup_left`, `fromRows_hasFullRowRank_iff_weightedInfSup_right`, `weightedInfSup_split_left_iff_right`, `satisfiesWeightedInfSupOn_kronecker_ker`, `satisfiesWeightedInfSup_kronecker`, `HasFullRowRank.kronecker_transpose`, `stackedRows`, `stackedKronecker`, `HasFullRowRank.stackedKronecker`, `satisfiesWeightedInfSup_stackedKronecker`, `satisfiesWeightedInfSup_stackedKronecker_of_nonempty`, `exists_twofoldSaddleMatrix_nonsymm_witness_fin_three`, `exists_twofoldSaddleMatrix_kernel_sharpness_fin_two`, `exists_stackedKronecker_witness_and_counterexample_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Howell–Walkington (2011) Hilbert-space twofold inf-sup equivalences, Type-1 twofold saddle-point matrices, weighted algebraic inf-sup bounds, and stacked Kronecker constraint couplings. (75 declarations; Howell & Walkington 2011; Beik & Benzi 2018; Brezzi 1974)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Howell & Walkington 2011](https://doi.org/10.1007/s00211-011-0372-5), *Inf–sup conditions for twofold saddle point problems*; [Beik & Benzi 2018](https://doi.org/10.1137/17m1121226), *Iterative Methods for Double Saddle Point Systems*; [Brezzi 1974](https://doi.org/10.1051/m2an/197408r201291), *On the existence, uniqueness and approximation of saddle-point problems arising from Lagrangian multipliers*


### Kernel-Coercive Saddle-Point Systems, Coupled Block Preconditioners, and Vanka Patch Smoothers

`PaperLib.NumericalAnalysis.SaddlePoint.Vanka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/SaddlePoint/Vanka.lean) · 156 public theorems · 18 definitions · 1,400 lines

Algebraic and spectral theory of symmetric $2 \times 2$ saddle-point matrices with negated constraint blocks, zero-diagonal obstructions for classical point splittings, $2 \times 2$ coupled block preconditioners (exact and inexact), and multiplicative Vanka local-patch smoothers:

1. **Kernel-coercive $2 \times 2$ saddle-point matrices (`Matrix.negSaddleMatrix`)**: block, transpose, symmetry, and `mulVec` API for `[[A₂, -C₂ᵀ], [-C₂, 0]]`, injectivity, invertibility, and unique solvability under `C₂.HasFullRowRank` and positivity on `ker C₂ \ {0}`, quantitative coercivity equivalence, `PosSemidef` characterization, and singular-`A₂` compatibility.
2. **Zero-diagonal obstructions**: determinant and non-unit obstructions for `diagPart` and `sorM` (for all `ω`) at zero diagonal entries, specialized to `negSaddleMatrix A₂ C₂` (`[Nonempty m]`).
3. **Coupled $2 \times 2$ block preconditioners and approximations**: `coupledBlockMatrix`, `blockUpperPrecond`, `blockLowerPrecond`, and `blockDiagPrecond`; exact inverses and `(1 - A₁ ^ 2) * C₁ᵀ = 0` characterization refuting the uninverted upper-right formula; transpose-similarity characteristic-polynomial and spectral equivalence of `P₂⁻¹ * A` and `P₁⁻¹ * A`; `approxBlockUpperInv`, `approxBlockLowerInv`, `approxBlockDiagInv`; and $3 \times 3$ regrouping via `Equiv.sumAssoc`.
4. **Vanka coupled local-patch smoothers**: `vankaPrimalPatch`, `vankaPatch`, `vankaRestrict`, `vankaLocalMatrix`, sharp local-patch invertibility (`isUnit_vankaLocalMatrix`, `PosSemidef.isUnit_vankaLocalMatrix_iff`), `vankaLocalCorr`, `vankaStep`, `vankaStepError`, local residual annihilation and idempotence at `ω = 1`, `vankaSweep`, `vankaSweepError`, `vankaPrecondInv`, and transpose reversal `(vankaPrecondInv ...)ᵀ = vankaPrecondInv ... reverse`.
5. **Concrete witnesses**: singular-primal `Fin 2` / `Fin 1` Vanka witness and coupled `Fin 2` SPD spectral-equivalence and uninverted-formula counterexample witness.

**Main declarations**

- `Matrix.negSaddleMatrix`, `Matrix.transpose_negSaddleMatrix`, `Matrix.IsSymm.negSaddleMatrix`, `Matrix.negSaddleMatrix_mulVec_sumElim`, `Matrix.negSaddleMatrix_mulVec_injective`, `Matrix.isUnit_negSaddleMatrix_of_ker_pos`, `Matrix.existsUnique_negSaddleMatrix_mulVec_of_ker_pos`, `Matrix.exists_ker_coercive_iff_ker_pos`, `Matrix.isUnit_negSaddleMatrix_of_ker_coercive`, `Matrix.existsUnique_negSaddleMatrix_mulVec_of_ker_coercive`, `Matrix.PosSemidef.ker_pos_iff`, `Matrix.PosSemidef.isUnit_negSaddleMatrix_iff`, `Matrix.isUnit_negSaddleMatrix_of_posSemidef`, `Matrix.not_isUnit_and_not_posDef_of_exists_mulVec_eq_zero`, `Matrix.isUnit_negSaddleMatrix_and_not_isUnit_primal`.
- `Matrix.negSaddleMatrix_inr_inr`, `Matrix.det_diagPart_eq_zero_of_exists_diag_eq_zero`, `Matrix.not_isUnit_diagPart_of_exists_diag_eq_zero`, `Matrix.not_isMatrixSplitting_jacobi_of_exists_diag_eq_zero`, `Matrix.isLowerTriangular_sorM`, `Matrix.sorM_apply_self`, `Matrix.det_sorM`, `Matrix.det_sorM_eq_zero_of_exists_diag_eq_zero`, `Matrix.not_isUnit_sorM_of_exists_diag_eq_zero`, `Matrix.not_isMatrixSplitting_sor_of_exists_diag_eq_zero`, `Matrix.det_diagPart_negSaddleMatrix_eq_zero`, `Matrix.not_isUnit_diagPart_negSaddleMatrix`, `Matrix.not_isMatrixSplitting_jacobi_negSaddleMatrix`, `Matrix.det_sorM_reindex_negSaddleMatrix_eq_zero`, `Matrix.not_isUnit_sorM_reindex_negSaddleMatrix`, `Matrix.not_isMatrixSplitting_sor_reindex_negSaddleMatrix`, `Matrix.not_isMatrixSplitting_gaussSeidel_reindex_negSaddleMatrix`.
- `Matrix.coupledBlockMatrix`, `Matrix.blockUpperPrecond`, `Matrix.blockLowerPrecond`, `Matrix.blockDiagPrecond`, `Matrix.transpose_blockUpperPrecond`, `Matrix.transpose_blockLowerPrecond`, `Matrix.transpose_blockDiagPrecond`, `Matrix.isUnit_blockUpperPrecond_iff`, `Matrix.isUnit_blockLowerPrecond_iff`, `Matrix.isUnit_blockDiagPrecond_iff`, `Matrix.inv_blockUpperPrecond`, `Matrix.inv_blockLowerPrecond`, `Matrix.inv_blockDiagPrecond`, `Matrix.blockUpperPrecond_mul_uninvertedUpper`, `Matrix.uninvertedUpper_eq_inv_blockUpperPrecond_iff`, `Matrix.blockUpperPrecond_mul_uninvertedUpper_ne_one`, `Matrix.transpose_blockLowerPrecond_inv_mul_coupledBlockMatrix`, `Matrix.charpoly_blockLowerPrecond_inv_mul_coupledBlockMatrix`, `Matrix.spectrum_blockLowerPrecond_inv_mul_coupledBlockMatrix`, `Matrix.spectrum_map_blockLowerPrecond_inv_mul_coupledBlockMatrix`, `Matrix.approxBlockUpperInv`, `Matrix.approxBlockLowerInv`, `Matrix.approxBlockDiagInv`, `Matrix.isUnit_approxBlockUpperInv_iff`, `Matrix.isUnit_approxBlockLowerInv_iff`, `Matrix.isUnit_approxBlockDiagInv_iff`, `Matrix.approxBlockUpperInv_inv`, `Matrix.approxBlockLowerInv_inv`, `Matrix.approxBlockDiagInv_inv`, `Matrix.reindex_sumAssoc_fromBlocks3`, `Matrix.reindex_sumAssoc_fromBlocks3_eq_coupledBlockMatrix`.
- `Matrix.vankaPrimalPatch`, `Matrix.vankaPatch`, `Matrix.vankaRestrict`, `Matrix.vankaLocalMatrix`, `Matrix.vankaRestrict_mul_transpose`, `Matrix.vankaRestrict_mul_negSaddleMatrix_mul_transpose`, `Matrix.IsSymm.vankaLocalMatrix`, `Matrix.HasFullRowRank.exists_ne_zero_row`, `Matrix.isUnit_vankaLocalMatrix`, `Matrix.PosSemidef.isUnit_vankaLocalMatrix_iff`, `Matrix.isUnit_vankaLocalMatrix_of_posDef`, `Matrix.vankaLocalCorr`, `Matrix.vankaStep`, `Matrix.vankaStepError`, `Matrix.vankaStep_sub_of_mulVec_eq`, `Matrix.vankaRestrict_mul_negSaddleMatrix_mul_vankaStepError_one`, `Matrix.vankaStepError_one_mul_self`, `Matrix.vankaStep_one_eq_inv_mulVec_of_vankaPatch_eq_univ`, `Matrix.vankaSweep`, `Matrix.vankaSweepError`, `Matrix.vankaPrecondInv`, `Matrix.one_sub_vankaPrecondInv_mul_negSaddleMatrix`, `Matrix.vankaSweep_eq_add_vankaPrecondInv_mulVec_sub`, `Matrix.vankaSweep_zero`, `Matrix.transpose_vankaPrecondInv`, `Matrix.transpose_vankaPrecondInv_mulVec`, `Matrix.IsSymm.vankaPrecondInv_append_reverse`.
- `Matrix.exists_singular_primal_vanka_witness`, `Matrix.exists_coupled_blockPrecond_spectral_and_uninverted_witness`.

**Literature-linked results**

- *theorem, exact match* — Multiplicative Vanka (1986) coupled local-patch smoothers, local saddle-point restriction/correction operators, and full sweep error propagation. (55 declarations; Vanka 1986; Benzi, Golub & Liesen 2005)
- *theorem, exact match* — Kernel-coercive 2×2 saddle-point systems, zero-diagonal obstructions for point Jacobi/SOR/Gauss–Seidel splittings, and exact/inexact coupled block preconditioners. (101 declarations; Benzi, Golub & Liesen 2005; Saad 2003)

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Greenbaum 1997](https://doi.org/10.1137/1.9781611970937), *Iterative Methods for Solving Linear Systems*; [Vanka 1986](https://doi.org/10.1016/0021-9991(86)90008-2), *Block-implicit multigrid solution of Navier-Stokes equations in primitive variables*; [Benzi, Golub & Liesen 2005](https://doi.org/10.1017/s0962492904000212), *Numerical solution of saddle point problems*


