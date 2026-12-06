# Quaternion

Area `PaperLib.LinearAlgebra.Quaternion` of DeepMind's PaperLib: 33 modules, 1,590 public theorems, 221 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrennerSchur` | 14 | Brenner Unitary Triangularization and Polymorphic Jordan Blocks |
| `ChenDeterminant` | 31 | Chen's Normal-Form Cycle Determinant over Non-Commutative Rings |
| `Companion` | 52 | Companion Matrices over Division Rings and Quaternions |
| `ComplexAdjoint` | 92 | The Symplectic Complex Adjoint Representation and Compact Symplectic Intersection |
| `DoubleDeterminant` | 28 | Chen's Double Determinant, Cofactors, and Inverse Formula over $\mathbb{H}$ |
| `DrazinInverse` | 48 | Similarity Equivariance, Block Drazin Formulas, and Quaternionic Core–Nilpotent Decomposition |
| `DualComplexAdjoint` | 162 | Dual Unitary Similarity, Symplectic Reality, and the Dual Complex Adjoint Representation |
| `DualSVD` | 36 | Dual Quaternionic Hermitian Spectral Theorem and Singular Value Decomposition |
| `DualSpectral` | 58 | Dual-Number Total Order, Dual-Quaternion Modulus, and Dual Spectral Theorems |
| `EckartYoung` | 26 | Quaternionic Matrix Rank, Frobenius Eckart–Young, and Spectral-Gap Uniqueness |
| `Eigensteps` | 10 | Quaternionic Eigensteps and Connectedness of Schur–Horn Fibers |
| `HermitianChenDet` | 10 | Chen's Determinant for Hermitian Quaternionic Matrices |
| `Interlacing` | 26 | Quaternionic Hermitian Eigenvalues, Cauchy Interlacing, and Arrow Polynomials |
| `JordanChain` | 4 | Conjugate-Linear Halmos Jordan-Chain Decomposition |
| `JordanForm` | 26 | Wiegmann's Quaternionic Jordan Normal Form and Matrix $S$-Spectrum |
| `LeftEigenvalue` | 31 | Quaternionic Left and Right Eigenvalues |
| `LeftSpectrumExistence` | 2 | Wood's Theorem on Existence of Quaternionic Left Eigenvalues |
| `MatrixNorms` | 103 | Quaternionic Matrix Norms, Frobenius Inner Product, and Smallest Singular Value |
| `MoorePenrose` | 31 | Quaternionic Matrix Moore–Penrose Pseudoinverse and Full-Rank Factorization |
| `Polynomial` | 100 | Noncommutative Polynomial Evaluation, Reversal, and Quaternionic Symmetrization |
| `PosSemidef` | 34 | Star-Ordered Structure and Positive Semidefinite Quaternionic Matrices |
| `Pseudoinverse` | 49 | Star-Semiring Moore–Penrose Uniqueness and the Quaternionic Pseudoinverse |
| `QuaternionicMap` | 82 | Conjugate-Linear Quaternionic Structures, Symplectic Pairings, and Even Complex Dimension |
| `QuaternionicStructure` | 49 | Semilinear Quaternionic Structures, Commutants, Left Quaternionic Modules, and Kramers Degeneracy |
| `RealEmbedding` | 95 | The Real Block Embedding of Quaternionic Matrices |
| `RightSpectrum` | 74 | Quaternionic Right Spectrum, Similarity Orbits, and Gershgorin Bounds |
| `SVD` | 24 | Quaternionic Hermitian Spectral Theorem and Singular Value Decomposition |
| `SchurHorn` | 38 | Path-Connectedness of `Sp(n)`, the Quaternionic Schur–Horn Theorem, and Orbit Recentering |
| `SingularValue` | 10 | Quaternionic Hermitian Spectral Theorem and Singular Value Decomposition |
| `SkewHermitian` | 18 | Skew-Hermitian Quaternionic Spectral Diagonalization and Cartesian Normal Form |
| `SplitRepresentation` | 157 | Real and Complex Representations, Pseudoinverses, CUR, and Ben-Israel for Split Quaternions |
| `StudyDeterminant` | 63 | The Study and Dieudonné Determinants of Quaternionic Matrices |
| `SymplecticFibration` | 7 | Quaternionic Gram--Schmidt Retraction and Symplectic Sphere Bundles |

### Brenner Unitary Triangularization and Polymorphic Jordan Blocks

`PaperLib.LinearAlgebra.Quaternion.BrennerSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/BrennerSchur.lean) · 14 public theorems · 3 definitions · 367 lines

This module establishes Brenner's unitary upper-triangularization theorem (Schur's lemma over $\mathbb{H}$) and defines polymorphic upper Jordan blocks `Matrix.ringJordanBlock` and block-diagonal Jordan matrices `Matrix.ringJordanMatrix`.

**Main declarations**

- `Matrix.exists_quatUnitary_upperTriangular`, `Matrix.exists_quatUnitary_reindex_upperTriangular`: Brenner's quaternionic unitary upper-triangularization theorem.
- `Matrix.ringJordanBlock`, `Matrix.ringJordanBlock_def`, `Matrix.ringJordanBlock_apply`, `Matrix.ringJordanBlock_apply_diag`, `Matrix.ringJordanBlock_apply_superdiag`, `Matrix.ringJordanBlock_apply_of_ne`, `Matrix.ringJordanBlock_isUpperTriangular`: polymorphic upper Jordan blocks.
- `Matrix.ringJordanMatrix`, `Matrix.ringJordanMatrix_def`, `Matrix.ringJordanMatrix_apply`, `Matrix.ringJordanMatrix_apply_equiv`, `Matrix.ringJordanMatrix_apply_equiv_of_ne`, `Matrix.map_ringJordanMatrix`: block-diagonal Jordan matrices.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brenner 1951](https://doi.org/10.2140/pjm.1951.1.329), *Matrices of quaternions*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Chen's Normal-Form Cycle Determinant over Non-Commutative Rings

`PaperLib.LinearAlgebra.Quaternion.ChenDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/ChenDeterminant.lean) · 31 public theorems · 8 definitions · 779 lines

Following L. Chen (*Acta Math. Sinica (N.S.)* 7 (1991), 171–180; *Sci. China Ser. A* 34 (1991), 528–540), each permutation $\sigma$ on a finite linearly ordered type $\alpha$ admits a unique *normal-form* disjoint cycle decomposition (`Equiv.Perm.normalCycles`): each cycle starts at its maximum element $m$, traverses $(m, \sigma(m), \dots, \sigma^{s-1}(m))$, and cycles are ordered by strictly decreasing maxima. Chen's determinant (`Matrix.chenDet`) sums the signed ordered cycle products over $\mathrm{Perm}(\alpha)$, agrees with `Matrix.det` when entries commute, is invariant under order-isomorphic reindexing, expands along the cycle of the maximum index $m$, is left $R$-linear in row $m$, and satisfies block reduction along row $m$.

**Main declarations**

- `Equiv.Perm.normalCycles`, `Equiv.Perm.mem_normalCycles_head_max`, `Equiv.Perm.pairwise_normalCycles_head`, `Equiv.Perm.nodup_flatten_normalCycles`, `Equiv.Perm.mem_flatten_normalCycles`, and `Equiv.Perm.sign_eq_neg_one_pow_card_sub_normalCycles_length`.
- `Matrix.chenDet`, `Matrix.chenDet_def`, `Matrix.chenDet_eq_sum_sign`, `Matrix.chenDet_eq_sum_flatten`, `Matrix.chenDet_submatrix_orderIso`, `Matrix.map_chenDet`, `Matrix.chenDet_eq_of_commute`, `Matrix.chenDet_eq_det_of_commRing`, `Matrix.chenDet_eq_max_expansion`, `Matrix.chenDet_updateRow_max_add`, `Matrix.chenDet_updateRow_max_smul`, `Matrix.chenDet_of_row_max_eq_zero_of_ne`, and `Matrix.exists_quat_chenDet_not_mul_and_transpose`.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Chen 1991](https://doi.org/10.1007/bf02633946), *Definition of determinant and Cramer solutions over the quaternion field*; [Aslaksen 1996](https://doi.org/10.1007/bf03024312), *Quaternionic determinants*


### Companion Matrices over Division Rings and Quaternions

`PaperLib.LinearAlgebra.Quaternion.Companion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/Companion.lean) · 52 public theorems · 3 definitions · 1,413 lines

This module develops the left and right spectral theory of Frobenius companion matrices `Matrix.companion n p` ($C_{f_r}$) and `(Matrix.companion n p)ᵀ` ($C_{f_l}$) over noncommutative rings, division rings, and the Hamilton quaternions `ℍ[ℝ]`, together with diagonal similarity scaling and exact spectral-norm formulas for subdiagonal, single-column, single-entry, and $2 \times 2$ antidiagonal quaternionic matrices:

1. **Left and right spectra of companion matrices**: Over a division ring `D`, for $p \in D[X]$ with `p.coeff (d + 1) = 1` and `p.degree ≤ d + 1`, the left eigenvalues of `(Matrix.companion (d + 1) p)ᵀ` coincide with the roots of `p` under `Polynomial.eval` (`Matrix.leftEigenvalues_transpose_companion`), while the left eigenvalues of `Matrix.companion (d + 1) p` coincide with the roots of `p` under `Polynomial.rightCoeffEval` (`Matrix.leftEigenvalues_companion`). Over `ℍ[ℝ]`, real similarity conjugation $W^{-1} C_{f_l} W$ preserves left eigenvalues (`Matrix.leftEigenvalues_inv_conj_real_transpose_companion`, `Matrix.leftEigenvalues_inv_conj_diagonal_transpose_companion`). While every `Polynomial.eval` root of `p` is a right eigenvalue of `(Matrix.companion (d + 1) p)ᵀ` (`Matrix.mem_rightEigenvalues_transpose_companion_of_eval_eq_zero`), the converse fails (`Matrix.exists_mem_rightEigenvalues_transpose_companion_eval_ne_zero`).
2. **Complex-adjoint characteristic polynomial and spectral-radius root bounds**: For every $n \in \mathbb{N}$ and $p \in \mathbb{H}[X]$ with `p.coeff n = 1` and `p.degree ≤ n`, both `(Matrix.companion n p).quatToComplex.charpoly` and `((Matrix.companion n p)ᵀ).quatToComplex.charpoly` equal `p.quatNormPoly.map (algebraMap ℝ ℂ)` (`Matrix.charpoly_quatToComplex_companion`, `Matrix.charpoly_quatToComplex_transpose_companion`). Hence every `Polynomial.eval` or `Polynomial.rightCoeffEval` root $z \in \mathbb{H}$ of $p$ yields the embedded upper-half-plane right eigenvalue `(Quaternion.stdUpperHalfRep z : ℍ[ℝ])`, lies in `rightEigenvalues` of both `Matrix.companion n p` and `(Matrix.companion n p)ᵀ`, and is bounded in norm by their quaternionic right spectral radii.
3. **Diagonal scaling and block spectral-norm identities**: Explicit unit/inverse identities for nonzero diagonal matrices, entrywise conjugation formulas `Matrix.diagInv_mul_companion_mul_diag` and `Matrix.diagInv_mul_transpose_companion_mul_diag`, and exact `Matrix.quatSpectralNorm` identities for subdiagonal matrices (`Matrix.quatSpectralNorm_subdiag`), single-column matrices (`Matrix.quatSpectralNorm_of_only_col`), single-entry matrices (`Matrix.quatSpectralNorm_of_only_entry`), and $2 \times 2$ antidiagonal matrices (`Matrix.quatSpectralNorm_antidiag_fin_two`).

**Main declarations**

- `Matrix.mem_leftEigenvalues_transpose_companion_of_eval_eq_zero`, `Matrix.mem_leftEigenvalues_transpose_companion_iff`, `Matrix.leftEigenvalues_transpose_companion`, `Matrix.leftEigenvalues_transpose_companion_of_monic`, `Matrix.leftEigenvalues_inv_conj_real_transpose_companion`, `Matrix.leftEigenvalues_inv_conj_real_transpose_companion_of_monic`, `Matrix.leftEigenvalues_inv_conj_diagonal_transpose_companion`, `Matrix.leftEigenvalues_inv_conj_diagonal_transpose_companion_of_monic`, `Matrix.leftEigenvalues_diagInv_mul_transpose_companion_mul_diag`: left spectrum of $C_{f_l} = (\mathrm{companion}\;(d + 1)\;p)^{\mathsf{T}}$ and invariance under real and positive-diagonal similarity conjugation.
- `Matrix.mem_rightEigenvalues_transpose_companion_of_eval_eq_zero`, `Matrix.mem_rightEigenvalues_transpose_companion_of_monic`, `Matrix.exists_mem_rightEigenvalues_transpose_companion_eval_ne_zero`: inclusion of `Polynomial.eval` roots in right eigenvalues of $C_{f_l}$ and counterexample to the converse.
- `Matrix.mem_leftEigenvalues_companion_of_rightCoeffEval_eq_zero`, `Matrix.mem_leftEigenvalues_companion_iff`, `Matrix.leftEigenvalues_companion`, `Matrix.leftEigenvalues_companion_of_monic`, `Matrix.leftEigenvalues_diagInv_mul_companion_mul_diag`: left spectrum of $C_{f_r} = \mathrm{companion}\;(d + 1)\;p$.
- `Matrix.charpoly_quatToComplex_companion`, `Matrix.charpoly_quatToComplex_transpose_companion`, `Matrix.charpoly_quatToComplex_companion_of_monic`, `Matrix.charpoly_quatToComplex_transpose_companion_of_monic`, `Matrix.coeComplex_stdUpperHalfRep_mem_rightEigenvalues_companion_of_eval_eq_zero`, `Matrix.coeComplex_stdUpperHalfRep_mem_rightEigenvalues_companion_of_rightCoeffEval_eq_zero`, `Matrix.mem_rightEigenvalues_companion_of_eval_eq_zero`, `Matrix.mem_rightEigenvalues_companion_of_rightCoeffEval_eq_zero`, `Matrix.mem_rightEigenvalues_transpose_companion_of_rightCoeffEval_eq_zero`, `Matrix.norm_le_quatRightSpectralRadius_companion_of_eval_eq_zero`, `Matrix.norm_le_quatRightSpectralRadius_companion_of_rightCoeffEval_eq_zero`, `Matrix.norm_le_quatRightSpectralRadius_companion_of_monic_of_eval`, `Matrix.norm_le_quatRightSpectralRadius_companion_of_monic_of_rightCoeffEval`, `Matrix.norm_le_quatRightSpectralRadius_transpose_companion_of_eval_eq_zero`, `Matrix.norm_le_quatRightSpectralRadius_transpose_companion_of_rightCoeffEval_eq_zero`: complex-adjoint characteristic polynomial and spectral-radius root bounds.
- `Matrix.diagonal_mul_diagonal_inv_of_ne_zero`, `Matrix.diagonal_inv_mul_diagonal_of_ne_zero`, `Matrix.isUnit_diagonal_of_forall_ne_zero`, `Matrix.inv_diagonal_map_coe`, `Matrix.diagInv_mul_companion_mul_diag`, `Matrix.diagInv_mul_companion_mul_diag_castSucc`, `Matrix.diagInv_mul_companion_mul_diag_last`, `Matrix.diagInv_mul_transpose_companion_mul_diag`, `Matrix.diagInv_mul_transpose_companion_mul_diag_castSucc`, `Matrix.diagInv_mul_transpose_companion_mul_diag_last`, `Matrix.rightEigenvalues_diagInv_mul_companion_mul_diag`, `Matrix.quatRightSpectralRadius_diagInv_mul_companion_mul_diag`, `Matrix.quatSpectralNorm_subdiag`, `Matrix.quatSpectralNorm_subdiag_eq_sup`, `Matrix.quatSpectralNorm_subdiag_zero`, `Matrix.quatSpectralNorm_subdiag_eq_sup'`, `Matrix.quatSpectralNorm_of_only_col`, `Matrix.quatSpectralNorm_of_only_col_eq_sqrt`, `Matrix.quatSpectralNorm_of_only_entry`, `Matrix.quatSpectralNorm_antidiag_fin_two`: diagonal similarity formulas and exact quaternionic block spectral norms.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Zhang 2006](https://doi.org/10.1016/j.laa.2006.08.004), *Geršgorin type theorems for quaternionic matrices*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### The Symplectic Complex Adjoint Representation and Compact Symplectic Intersection

`PaperLib.LinearAlgebra.Quaternion.ComplexAdjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/ComplexAdjoint.lean) · 92 public theorems · 8 definitions · 932 lines

Writing each real quaternion uniquely in right complex coordinates as $q = \iota_{\mathbb{C}}(c_1(q)) + \iota_{\mathbb{C}}(c_2(q))\mathbf{j}$ with $c_1(q), c_2(q) \in \mathbb{C}$ embeds rectangular quaternionic matrices $M_{m \times n}(\mathbb{H})$ $\mathbb{R}$-linearly into $(m \sqcup m) \times (n \sqcup n)$ block complex matrices via the **complex adjoint representation** \[ \chi_{m,n}(Q) = \begin{pmatrix} Q^{(1)} & Q^{(2)} \\ -\overline{Q^{(2)}} & \overline{Q^{(1)}} \end{pmatrix}. \] On coordinate columns $\Phi_n(x) = (c_1 \circ x,\; -\overline{c_2 \circ x}) \in \mathbb{C}^{n \sqcup n}$, $\chi_{m,n}$ intertwines left matrix-vector multiplication with right complex scalar multiplication, intertwines right multiplication by $\mathbf{j}$ with $-J_n \overline{(-)}$, and decomposes the quaternionic Hermitian inner product $\langle x, y \rangle_{\mathbb{H}} = \sum_{r \in n} \overline{x_r}\,y_r$ into its complex Hermitian part ($c_1$) and complex symplectic part ($c_2$).

**Main declarations**

- `Quaternion.cFst`, `Quaternion.cSnd`: first and second right complex components $c_1(q) = a + b i$ and $c_2(q) = c + d i$ of $q = a + b\mathbf{i} + c\mathbf{j} + d\mathbf{k} \in \mathbb{H}$, with `Quaternion.ofComplex_cFst_add_ofComplex_cSnd_mul_j`, `Quaternion.ext_cFst_cSnd`, and `Quaternion.normSq_eq_normSq_cFst_add_normSq_cSnd`.
- `Quaternion.vecToComplex`: $\mathbb{R}$-linear column coordinate equivalence `(n → ℍ[ℝ]) ≃ₗ[ℝ] (n ⊕ n → ℂ)` sending `x` to `Sum.elim (cFst ∘ x) (-star ∘ cSnd ∘ x)`, with right $\mathbb{C}$-action, right $\mathbf{j}$-action, and symplectic-Hermitian pairing formulas (`Quaternion.cFst_star_dotProduct`, `Quaternion.cSnd_star_dotProduct`, `Quaternion.re_star_dotProduct`).
- `Matrix.quatToComplex`, `Matrix.quatToComplexLinearMap`, `Matrix.quatToComplexStarAlgHom`: the complex adjoint matrix map on rectangular matrices, its $\mathbb{R}$-linear bundling, and its square $\mathbb{R}$-star-algebra homomorphism bundling, together with entry, block-commutation (`Matrix.reindex_sumSumSumComm_quatToComplex_fromBlocks`), trace, Hermitian, and `Fin 1` bridge/determinant formulas (`Matrix.reindex_finSumFinEquiv_quatToComplex`, `Matrix.det_quatToComplex_fin_one`).
- `Matrix.quatToComplex_mul_J`, `Matrix.mem_range_quatToComplex_iff`: symplectic reality characterization $M \in \mathrm{Im}(\chi_{m,n}) \iff M J_n = J_m \overline{M}$.
- `Matrix.quatToComplex_mem_unitaryGroup`, `Matrix.quatToComplex_mem_symplecticGroup`, `Matrix.mem_unitary_and_symplectic_iff_exists_quatUnitary`, `Matrix.quatUnitaryEquivUnitaryInfSymplectic`: Chevalley's compact symplectic intersection characterization and explicit multiplicative group equivalence `unitary (Matrix n n ℍ[ℝ]) ≃* ↥(Matrix.unitaryGroup (n ⊕ n) ℂ ⊓ Matrix.symplecticGroup n ℂ)`, accompanied by separation and non-vacuity witnesses (`Matrix.exists_mem_unitaryGroup_not_mem_range_quatToComplex`, `Matrix.exists_mem_symplecticGroup_not_mem_unitaryGroup`, `Matrix.exists_ne_one_mem_unitary_quaternion`, `Matrix.exists_ne_one_mem_range_quatToComplex`).

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; Bourbaki 2007, *Algèbre. Chapitre 9*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Brenner 1951](https://doi.org/10.2140/pjm.1951.1.329), *Matrices of quaternions*


### Chen's Double Determinant, Cofactors, and Inverse Formula over $\mathbb{H}$

`PaperLib.LinearAlgebra.Quaternion.DoubleDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/DoubleDeterminant.lean) · 28 public theorems · 3 definitions · 712 lines

Following L. Chen (*Sci. China Ser. A* 34 (1991), 528–540), the *double determinant* of a square quaternionic matrix $A \in M_\alpha(\mathbb{H})$ is defined by $\mathrm{ddet}\,A \coloneqq \mathrm{det}_p(A^* A)$. Since $A^* A$ is Hermitian, $\mathrm{ddet}\,A$ is self-adjoint, real, central in $\mathbb{H}$, and invariant under arbitrary bijective simultaneous reindexing and right column permutations.

**Main definitions**

- `PaperLib.Matrix.quatDdet`: Chen's double determinant `(Aᴴ * A).chenDet`.
- `PaperLib.Matrix.chenCofactor`: Chen's row-replaced cofactor on `Fin n`.
- `PaperLib.Matrix.chenAdj`: Chen's quaternionic adjugate matrix on `Fin n`.

**Main results**

- `PaperLib.Matrix.star_quatDdet`, `PaperLib.Matrix.quatDdet_eq_re`, `PaperLib.Matrix.commute_quatDdet`, `PaperLib.Matrix.quatDdet_ne_zero_iff_re_ne_zero`, `PaperLib.Matrix.quatDdet_submatrix_equiv`, `PaperLib.Matrix.quatDdet_submatrix_id_equiv`, `PaperLib.Matrix.quatDdet_isEmpty`, `PaperLib.Matrix.quatDdet_fin_zero`, `PaperLib.Matrix.quatDdet_unique`, `PaperLib.Matrix.quatDdet_fin_one`, `PaperLib.Matrix.quatDdet_one`, `PaperLib.Matrix.quatDdet_fin_two`: reality, centrality, reindexing/column-permutation invariance, and small-dimension formulas.
- `PaperLib.Matrix.IsHermitian.re_chenDet_pos`, `PaperLib.Matrix.re_quatDdet_pos_of_isUnit`: Schur-complement positivity on positive-definite Hermitian matrices and invertible matrices.
- `PaperLib.Matrix.chenCofactor_succ_eq_updateRow`, `PaperLib.Matrix.sum_star_mul_chenCofactor`, `PaperLib.Matrix.chenAdj_mul_self`: column-cofactor orthogonality and Chen's adjugate identity.
- `PaperLib.Matrix.isUnit_iff_quatDdet_ne_zero`, `PaperLib.Matrix.isUnit_iff_re_quatDdet_pos`, `PaperLib.Matrix.re_quatDdet_nonneg`, `PaperLib.Matrix.linearIndependent_col_iff_quatDdet_ne_zero`, `PaperLib.Matrix.ringInverse_eq_chenAdj`, `PaperLib.Matrix.ringInverse_apply_eq_chenCofactor`, `PaperLib.Matrix.star_ringInverse_apply_eq_chenCofactor`: invertibility criteria, right column linear independence, and Chen's inverse formula.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Chen 1991](https://doi.org/10.1007/bf02633946), *Definition of determinant and Cramer solutions over the quaternion field*; [Aslaksen 1996](https://doi.org/10.1007/bf03024312), *Quaternionic determinants*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Similarity Equivariance, Block Drazin Formulas, and Quaternionic Core–Nilpotent Decomposition

`PaperLib.LinearAlgebra.Quaternion.DrazinInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/DrazinInverse.lean) · 48 public theorems · 10 definitions · 1,235 lines

This module develops inverse-unit-conjugation and core–nilpotent similarity equivariance, closed-form Drazin inverses for Jordan blocks and block-diagonal matrices over semirings and division rings, universal Drazin invertibility and rank-stabilization index characterizations for square quaternion matrices `Matrix n n ℍ[ℝ]` via symplectic intertwining of `Matrix.quatToComplex`, and the quaternionic core–nilpotent decomposition together with the Fitting core–nilpotent block diagonalization. All declarations are proved under standard Lean axioms.

**Main declarations**

- `Matrix.drazinInverse_inv_units_conj`, `Matrix.drazinIndex_inv_units_conj`, `Matrix.IsSimilar.drazinIndex_eq`, `Matrix.IsSimilar.isDrazinInvertible_iff`, `Matrix.corePart_units_conj`, `Matrix.corePart_inv_units_conj`, `Matrix.nilpotentPart_units_conj`, `Matrix.nilpotentPart_inv_units_conj`: inverse unit-conjugation and similarity equivariance of Drazin data, core parts, and nilpotent parts (building on `Matrix.Drazin`).
- `Matrix.upperJordanBlock_zero_pow_self`, `Matrix.drazinInverse_upperJordanBlock_zero`, `Matrix.isUnit_upperJordanBlock_of_ne_zero`, `Matrix.drazinInverse_upperJordanBlock_of_ne_zero`, `Matrix.isDrazinInvertible_sigmaBlockDiag`, `Matrix.drazinInverse_sigmaBlockDiag`, `Matrix.drazinIndex_sigmaBlockDiag`, `Matrix.drazinInverse_jordanNormalMatrix`, `Matrix.isDrazinInvertible_fromBlocks_isUnit_nilpotent`, `Matrix.drazinInverse_fromBlocks_isUnit_nilpotent`: Jordan-block, block-diagonal, and `2 × 2` core–nilpotent block Drazin formulas.
- `Matrix.drazinInverse_quatToComplex_mem_range`, `Matrix.isDrazinInvertible_quaternion`, `Matrix.isDrazinInverseOf_drazinInverse_quaternion`, `Matrix.quatToComplex_drazinInverse`, `Matrix.drazinIndex_quatToComplex`, `Matrix.drazinIndex_quaternion_le_iff_divRingRank_pow_eq`, `Matrix.drazinIndex_quaternion_le_iff_quatRank_pow_eq`, `Matrix.isLeast_drazinIndex_divRingRank_pow_eq`, `Matrix.isLeast_drazinIndex_quatRank_pow_eq`, `Matrix.drazinIndex_quaternion_le_card`, `Matrix.isGroupInvertible_quaternion_iff_drazinIndex_le_one`, `Matrix.drazinIndex_quaternion_eq_zero_iff_isUnit`: universal quaternionic Drazin invertibility and rank-stabilization index theory.
- `Matrix.quatToComplex_corePart`, `Matrix.quatToComplex_nilpotentPart`, `Matrix.corePart_add_nilpotentPart_quaternion`, `Matrix.corePart_mul_nilpotentPart_quaternion`, `Matrix.nilpotentPart_mul_corePart_quaternion`, `Matrix.isGroupInvertible_corePart_quaternion`, `Matrix.drazinInverse_corePart_quaternion`, `Matrix.nilpotentPart_pow_drazinIndex_quaternion`, `Matrix.isNilpotent_nilpotentPart_quaternion`, `Matrix.exists_quatCoreNilpotentBlockDecomp`, `Matrix.exists_quatCoreNilpotent_fin_three_index_two_witness`: quaternionic core–nilpotent splitting, Fitting block diagonalization, and a noncommutative `3 × 3` index-`2` witness.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Meyer & Rose 1977](https://doi.org/10.1137/0133001), *The Index and the Drazin Inverse of Block Triangular Matrices*; [Wang & Liu 2015](https://doi.org/10.1016/j.laa.2015.09.046), *Partial orders based on core-nilpotent decomposition*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Dual Unitary Similarity, Symplectic Reality, and the Dual Complex Adjoint Representation

`PaperLib.LinearAlgebra.Quaternion.DualComplexAdjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/DualComplexAdjoint.lean) · 162 public theorems · 13 definitions · 1,102 lines

This module develops unitary similarity over star-rings and dual star-rings, the symplectic reality involution on complex and dual-complex block matrices, the dual complex adjoint representation of dual-quaternion matrices, and the dual quaternionic trace.

**Main declarations**

- `Matrix.IsUnitarySimilar`, `Matrix.IsSimUnitarySimilar`, `Matrix.quatDualFst`, `Matrix.quatDualSnd`, `Matrix.quatDualMk`
- `Matrix.mem_unitary_dualNumber_iff`, `Matrix.isSimUnitarySimilar_dualNumber_iff`, `Matrix.isUnitarySimilar_dualNumber_iff`, `Matrix.mem_unitary_quatDual_iff`, `Matrix.isSimUnitarySimilar_quatDual_iff`, `Matrix.isUnitarySimilar_quatDual_iff`
- `Matrix.symplecticConj`, `Matrix.dualSymplecticConj`, `Matrix.dualQuatToComplex`, `Matrix.quatTrace`, `Matrix.dualQuatTrace`

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Chen, Qi & Yan 2023](https://doi.org/10.1080/01630563.2023.2254090), *Minimax Principle for Eigenvalues of Dual Quaternion Hermitian Matrices and Generalized Inverses of Dual Quaternion Matrices*


### Dual Quaternionic Hermitian Spectral Theorem and Singular Value Decomposition

`PaperLib.LinearAlgebra.Quaternion.DualSVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/DualSVD.lean) · 36 public theorems · 2 definitions · 1,495 lines

This module develops the spectral theory of Hermitian dual-quaternion matrices and the singular value decomposition (DQSVD) and Moore–Penrose generalized invertibility criterion for rectangular dual-quaternion matrices over `ℍ[ℝ[ε]]`, following Qi and Luo, *Eigenvalues and singular values of dual quaternion matrices*, Pacific J. Optim. 19 (2023), 257–272.

**Main declarations**

- `Matrix.isHermitian_quatDual_iff`, `Matrix.quatDualFst_diagonal`, `Matrix.quatDualSnd_diagonal`, `Matrix.isHermitian_diagonal_quatDual`, `Matrix.quatDualFst_rectDiagonal`, `Matrix.quatDualSnd_rectDiagonal`, `Matrix.rectDiagonal_quatDual_conjTranspose`, `Matrix.conjTranspose_rectDiagonal_quatDual_mul_self`, `Matrix.exists_quatDualUnitary_ext_orthonormal`.
- `Matrix.eq_of_unitary_diagonal_quaternion`, `Matrix.IsHermitian.exists_unitary_mul_diagonal_mul_conjTranspose_quatDual`, `Matrix.IsHermitian.exists_unitary_conjTranspose_mul_mul_eq_diagonal_quatDual`, `Matrix.eq_of_unitary_diagonal_quatDual`, `Matrix.IsHermitian.dualQuatEigenvalues`.
- `Matrix.exists_ordered_svd_quatDual`, `Matrix.eq_of_ordered_svd_quatDual`, `Matrix.dualQuatSingularValue`, `Matrix.fst_dualQuatSingularValue_eq_quatSingularValue`, `Matrix.exists_isMoorePenroseInverse_quatDual_iff`.
- `Matrix.exists_nondiag_hermitian_quatDual_fin_two`, `Matrix.exists_infinitesimal_singularValue_not_moorePenrose_fin_two`.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Qi & Luo 2021](https://doi.org/10.48550/arxiv.2111.12211), *Eigenvalues and Singular Values of Dual Quaternion Matrices*; [Chen, Qi & Yan 2023](https://doi.org/10.1080/01630563.2023.2254090), *Minimax Principle for Eigenvalues of Dual Quaternion Hermitian Matrices and Generalized Inverses of Dual Quaternion Matrices*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Dual-Number Total Order, Dual-Quaternion Modulus, and Dual Spectral Theorems

`PaperLib.LinearAlgebra.Quaternion.DualSpectral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/DualSpectral.lean) · 58 public theorems · 13 definitions · 1,440 lines

Flags: 2 formalization caveats

This module develops the lexicographic total order on the real dual numbers $\mathbb{R}[\varepsilon]$, the dual-number-valued modulus and invertibility criteria on Hamilton's dual quaternions $\mathbb{H}[\mathbb{R}[\varepsilon]]$, right eigenpairs of dual-quaternion matrices, monotone contiguous block partitions and ordered quaternionic spectral decompositions, the dual-complex and dual-quaternion Hermitian spectral theorems via block diagonalization and Sylvester elimination, and the complex subfield $\mathbb{C}_{\mathbf{I}_\varphi} \subseteq \mathbb{H}$ generated by a quaternion with nonzero imaginary part.

**Main declarations**

- `DualNumber.leLex`, `DualNumber.ltLex`, `DualNumber.toLexProd`, and scoped `LinearOrder ℝ[ε]` in `DualNumber.LexOrder`: lexicographic total order on dual numbers.
- `Quaternion.dualNorm`, `Quaternion.dualNorm_nonneg`, `Quaternion.dualNorm_eq_one_iff`, `Quaternion.inv_eq_star_of_mem_unitary`, `Quaternion.dualNumberEquiv_inv_eq`: dual-quaternion modulus, Study's unit characterization, and dual-number inversion formulas.
- `Matrix.IsDualQuatRightEigenpair`, `Matrix.IsDualQuatRightEigenpair.of_conj_unitary`, `Matrix.IsDualQuatRightEigenpair.col_conjTranspose_of_unitary_mul_mul_eq_diagonal`: appreciable right eigenpairs of dual-quaternion matrices.
- `Fin.exists_monotone_blockPartition`, `Matrix.IsHermitian.exists_quatUnitary_conjTranspose_mul_mul_eq_diagonal_monotone`, `Matrix.exists_quatUnitary_mul_mul_conjTranspose_eq_diagImI_monotone`: contiguous constant block partitions and ordered quaternionic Hermitian and skew-Hermitian spectral decompositions.
- `Matrix.IsHermitian.exists_unitary_conjTranspose_mul_mul_eq_diagonal_dualComplex`, `Matrix.IsHermitian.exists_unitary_conjTranspose_mul_mul_eq_diagonal_dualQuat`: dual-complex and dual-quaternion Hermitian spectral theorems with monotonically ordered dual-real eigenvalues.
- `Quaternion.unitImagDir`, `Quaternion.complexSubfieldHom`, `Quaternion.complexSubfieldHom_injective`, `Quaternion.mem_range_complexSubfieldHom_iff_commute`, `Quaternion.range_complexSubfieldHom_star`, `Quaternion.range_complexSubfieldHom_sq`: complex subfields $\mathbb{C}_{\mathbf{I}_\varphi} \subseteq \mathbb{H}$ and their centralizer and symmetry properties.
- `Matrix.exists_isHermitian_nondiag_dualQuat_fin_two`, `Matrix.exists_not_isHermitian_dualQuat_fin_two`: non-vacuity and sharpness witnesses on `Fin 2`.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Qi & Luo 2021](https://doi.org/10.48550/arxiv.2111.12211), *Eigenvalues and Singular Values of Dual Quaternion Matrices*; [Chen, Qi & Yan 2023](https://doi.org/10.1080/01630563.2023.2254090), *Minimax Principle for Eigenvalues of Dual Quaternion Hermitian Matrices and Generalized Inverses of Dual Quaternion Matrices*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Quaternionic Matrix Rank, Frobenius Eckart–Young, and Spectral-Gap Uniqueness

`PaperLib.LinearAlgebra.Quaternion.EckartYoung` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/EckartYoung.lean) · 26 public theorems · 2 definitions · 754 lines

Rank-`k` SVD truncation, Frobenius-norm Eckart–Young theorem and spectral-gap uniqueness over `ℝ`, `ℂ`, and `ℍ[ℝ]`, quaternionic matrix rank (`Matrix.quatRank`) with `2 * A.quatRank = A.quatToComplex.rank`, Frobenius norm doubling under `Matrix.quatToComplex`, and `Fin 2` positive/negative witnesses.

**Main declarations**

- `Matrix.mul_rectDiagonal_apply`, `Matrix.rectDiagonal_mul_conjTranspose_rectDiagonal`, `Matrix.rectDiagonal_sub`, `Matrix.exists_ordered_svd_rclike`.
- `Matrix.svdTrunc`, `Matrix.svdTrunc_def`, `Matrix.svdTrunc_zero`, `Matrix.frobenius_norm_sq_rectDiagonal`, `Matrix.rank_svdTrunc_le`, `Matrix.frobenius_norm_sq_sub_le_of_rank_le`, `Matrix.frobenius_norm_sq_sub_svdTrunc_eq`, `Matrix.svdTrunc_eq_of_singularValue_gap`, `Matrix.svdTrunc_fromBlocks_eq`.
- `Matrix.quatRank`, `Matrix.quatRank_le_of_eq_mul`, `Matrix.exists_mul_eq_of_quatRank`, `Matrix.quatRank_zero`, `Matrix.quatRank_svdTrunc_le`, `Matrix.two_mul_quatRank_eq_rank_quatToComplex`, `Matrix.quatRank_eq_card_pos_quatSingularValue`, `Matrix.quatRank_eq_zero_iff`, `Matrix.frobenius_norm_sq_quatToComplex`, `Matrix.frobenius_norm_sq_sub_le_of_quatRank_le`, `Matrix.frobenius_norm_sq_sub_quatSvdTrunc_eq`, `Matrix.quatSvdTrunc_eq_of_singularValue_gap`.
- `Matrix.exists_fin_two_quatRank_eq_one`, `Matrix.exists_fin_two_quatRank_eq_two`, `Matrix.exists_fin_two_isHermitian_not_posSemidef_quatToComplex`.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Eckart & Young 1936](https://doi.org/10.1007/bf02288367), *The Approximation of One Matrix by Another of Lower Rank*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Golub & Reinsch 1970](https://doi.org/10.1007/bf02163027), *Singular value decomposition and least squares solutions*


### Quaternionic Eigensteps and Connectedness of Schur–Horn Fibers

`PaperLib.LinearAlgebra.Quaternion.Eigensteps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/Eigensteps.lean) · 10 public theorems · 2 definitions · 552 lines

Building on `PaperLib.LinearAlgebra.Quaternion.Interlacing` and `PaperLib.LinearAlgebra.Quaternion.SchurHorn`, this module defines the quaternionic Schur–Horn fiber `Matrix.quatHermitianFiber` and the eigenstep polytope `Matrix.quatEigenstepPolytope`, establishes Hermiticity, compactness, permutation invariance, convexity of the eigenstep polytope, and block-sphere connectedness of the extension fibers, and proves by induction on matrix size under standard Lean axioms that every nonempty quaternionic Schur–Horn fiber is connected (`Matrix.isConnected_quatHermitianFiber`). A nontrivial `2 × 2` non-diagonal quaternionic witness is also included (`Matrix.exists_isConnected_quatHermitianFiber_fin_two`).

**Main definitions**

- `Matrix.quatHermitianFiber`: quaternionic Schur–Horn fiber of Hermitian matrices with prescribed spectrum and real diagonal.
- `Matrix.quatEigenstepPolytope`: convex eigenstep polytope of interlacing submatrix spectra.

**Main results**

- `Matrix.isHermitian_of_mem_quatHermitianFiber`, `Matrix.isCompact_quatHermitianFiber`, `Matrix.quatHermitianFiber_comp_perm`: Hermiticity, compactness, and eigenvalue-permutation invariance of quaternionic Schur–Horn fibers.
- `Matrix.convex_quatEigenstepPolytope`: convexity of the eigenstep polytope.
- `Matrix.isConnected_quatHermitianFiber`: connectedness of every nonempty quaternionic Schur–Horn fiber.
- `Matrix.exists_isConnected_quatHermitianFiber_fin_two`: concrete non-vacuity witness on a nontrivial `2 × 2` non-diagonal quaternionic Hermitian fiber.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Fickus, Mixon, Poteet & Strawn 2013](https://doi.org/10.1007/s10444-013-9298-z), *Constructing all self-adjoint matrices with prescribed spectrum and diagonal*; [Horn 1954](https://doi.org/10.2307/2372705), *Doubly Stochastic Matrices and the Diagonal of a Rotation Matrix*


### Chen's Determinant for Hermitian Quaternionic Matrices

`PaperLib.LinearAlgebra.Quaternion.HermitianChenDet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/HermitianChenDet.lean) · 10 public theorems · 6 definitions · 1,173 lines

Following L. Chen (*Acta Math. Sinica (N.S.)* 7 (1991), 171–180; *Sci. China Ser. A* 34 (1991), 528–540), for any Hermitian quaternionic matrix `H : Matrix α α ℍ[ℝ]`, Chen's normal-form cycle determinant `H.chenDet` is self-adjoint, hence real and central in `ℍ[ℝ]` (coinciding on Hermitian matrices with E. H. Moore's determinant). Its real part admits a signed product expansion over real parts of normal-cycle products, making `H.chenDet` invariant under arbitrary bijective simultaneous reindexing `H.submatrix e e`. Moreover, whenever the principal submatrix away from the maximum index `m` is Hermitian and row `m` duplicates another row `r ≠ m` (column `m` remaining arbitrary), `X.chenDet = 0`, whence `H.chenDet = 0` for any Hermitian matrix with duplicate rows or columns.

**Main declarations**

- `Matrix.IsHermitian.star_chenDet`, `Matrix.IsHermitian.chenDet_eq_re`, `Matrix.IsHermitian.commute_chenDet`.
- `Matrix.IsHermitian.re_chenDet_eq_sum`, `Matrix.IsHermitian.chenDet_submatrix_equiv`, `Matrix.IsHermitian.chenDet_submatrix_perm`.
- `Matrix.chenDet_eq_zero_of_row_max_eq_of_isHermitian`, `Matrix.chenDet_eq_zero_of_row_last_eq_of_isHermitian`, `Matrix.IsHermitian.chenDet_eq_zero_of_row_eq`, `Matrix.IsHermitian.chenDet_eq_zero_of_col_eq`.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Chen 1991](https://doi.org/10.1007/bf02633946), *Definition of determinant and Cramer solutions over the quaternion field*; [Aslaksen 1996](https://doi.org/10.1007/bf03024312), *Quaternionic determinants*


### Quaternionic Hermitian Eigenvalues, Cauchy Interlacing, and Arrow Polynomials

`PaperLib.LinearAlgebra.Quaternion.Interlacing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/Interlacing.lean) · 26 public theorems · 6 definitions · 1,163 lines

This module develops the canonical decreasingly ordered spectrum of a quaternionic Hermitian matrix `Matrix.quatHermitianEigenvalues` via the symplectic complex adjoint representation `Matrix.quatToComplex`, proves its continuity and unitary-orbit characterization via characteristic polynomials, establishes the **quaternionic Cauchy interlacing theorem** and trace identity for leading principal submatrices, computes the characteristic polynomial of the complex adjoint of a quaternionic arrow matrix, and determines the nonnegative interlacing residue weights.

**Main declarations**

- `Matrix.exists_unitary_mul_diagonal_comp_perm`: unitary permutation conjugation of real diagonal quaternionic matrices.
- `Matrix.quatHermitianEigenvalues`, `Matrix.quatHermitianEigenvalues_def`, `Matrix.quatHermitianEigenvalues_antitone`, `Matrix.quatHermitianEigenvalues_eq_of_eq_unitary_mul_diagonal`, `Matrix.exists_unitary_mul_diagonal_quatHermitianEigenvalues`, `Matrix.continuous_quatHermitianEigenvalues`, `Matrix.mem_quatOrbit_iff_charpoly_quatToComplex`: canonical antitone eigenvalues of a quaternionic Hermitian matrix via the complex adjoint embedding, Weyl continuity, and unitary orbit characterization via `Matrix.charpoly`.
- `Matrix.quatHermitianEigenvalues_interlace_submatrix`, `Matrix.sum_quatHermitianEigenvalues_eq_sum_re_diag`, `Matrix.sum_quatHermitianEigenvalues_submatrix_add_re_last`: **quaternionic Cauchy interlacing** for the leading `n × n` principal submatrix and the associated trace identity.
- `Matrix.quatHermitianExtend`, `Matrix.quatHermitianExtend_def`, `Matrix.quatArrow`, `Matrix.quatArrow_def`, `Matrix.charpoly_quatToComplex_arrow`, `Matrix.charpoly_quatToComplex_extend_eq_arrow`: principal-block extension and quaternionic arrow matrices, and the exact squared characteristic polynomial formula for `(quatArrow α w dn).quatToComplex`.
- `Matrix.exists_nonneg_weights_charpoly_quatArrow_eq_iff`: unique nonnegative residue weights for an interlacing eigenstep and characterization of the spectral fiber in terms of block norms.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gowda & Tao 2010](https://doi.org/10.1080/03081080903346425), *The Cauchy interlacing theorem in simple Euclidean Jordan algebras and some consequences*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Conjugate-Linear Halmos Jordan-Chain Decomposition

`PaperLib.LinearAlgebra.Quaternion.JordanChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/JordanChain.lean) · 4 public theorems · 2 definitions · 1,219 lines

This module constructs the $\Psi$-equivariant Jordan-chain decomposition on invariant complex subspaces of $\mathbb{C}^{n \sqcup n} \cong \mathbb{H}^n$ under the conjugate-linear quaternionic structure map $\Psi(w) = \Phi_n(\Phi_n^{-1}(w)\,\mathbf{j})$, providing the core algebraic engine for Wiegmann's quaternionic Jordan normal form in `PaperLib.LinearAlgebra.Quaternion.JordanForm`.

**Main declarations**

- `Matrix.quatVecJ`, `Matrix.quatVecJ_apply`, `Matrix.quatToComplex_comm_quatVecJ`, `Matrix.vecToComplex_mul_quat`: conjugate-linear involution $\Psi$, commutation with complex adjoints, and right quaternion scalar decomposition.
- `Matrix.QuatJordanDecomp`: structure bundling a $\Psi$-doubled Jordan-chain basis of an invariant subspace $Z \le \mathbb{C}^{n \sqcup n}$.
- `Matrix.exists_quatJordanDecomp_invariant`: strong-induction construction of a `Matrix.QuatJordanDecomp` for any $(f, \Psi)$-invariant complex subspace $Z$.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Wiegmann 1955](https://doi.org/10.4153/cjm-1955-024-x), *Some Theorems on Matrices with Real Quaternion Elements*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Wiegmann's Quaternionic Jordan Normal Form and Matrix $S$-Spectrum

`PaperLib.LinearAlgebra.Quaternion.JordanForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/JordanForm.lean) · 26 public theorems · 1 definitions · 1,262 lines

This module establishes Wiegmann's quaternionic Jordan normal form theorem, the coincidence of the matrix $S$-point spectrum and Colombo--Sabadini--Struppa algebraic $S$-spectrum with the right spectrum, spectral mapping theorems for real polynomials and integer powers, and concrete $2 \times 2$ non-vacuity and sharpness witnesses, while re-exporting Brenner's unitary upper-triangularization and polymorphic Jordan blocks from `PaperLib.LinearAlgebra.Quaternion.BrennerSchur` and `PaperLib.LinearAlgebra.Quaternion.JordanChain`.

**Main declarations**

- `Matrix.exists_isUnit_quat_conj_jordanForm`, `Matrix.exists_isUnit_quat_conj_jordanForm_inv`, `Matrix.exists_isUnit_quat_conj_jordanForm_of_fintype`: Wiegmann's quaternionic Jordan normal form theorem (`P * A * P⁻¹ = ...` and `P⁻¹ * A * P = ...` forms).
- `Matrix.sPointSpectrum`, `Matrix.sPointSpectrum_def`, `Matrix.mem_sPointSpectrum_iff`, `Matrix.sPointSpectrum_eq_sSpectrum`, `Matrix.sSpectrum_conj_of_mul_eq_one`, `Matrix.sSpectrum_conj`, `Matrix.sPointSpectrum_conj_of_mul_eq_one`, `Matrix.sPointSpectrum_conj`, `Matrix.sSpectrum_reindex`, `Matrix.sPointSpectrum_reindex`: matrix $S$-point spectrum, equality with algebraic $S$-spectrum, and similarity/reindexing invariance.
- `Quaternion.mem_sAxialSphere_iff_isQuatSimilar`, `Matrix.sSpectrum_eq_rightEigenvalues`, `Matrix.sPointSpectrum_eq_rightEigenvalues`: axial-sphere similarity characterization and exact coincidence $\sigma_{S,\mathrm{p}}(A) = \sigma_S(A) = \sigma_{\mathrm{R}}(A)$.
- `Matrix.rightEigenvalues_aeval_real`, `Matrix.sSpectrum_aeval_real`, `Matrix.rightEigenvalues_pow`, `Matrix.sSpectrum_pow`, `Matrix.ne_zero_of_mem_rightEigenvalues_units`, `Matrix.rightEigenvalues_units_inv`, `Matrix.rightEigenvalues_units_zpow`, `Matrix.sSpectrum_units_zpow`: real-polynomial, natural-power, and unit integer-power spectral mapping theorems.
- `Matrix.exists_quat_fin_two_jordanBlock_not_diagonalizable`, `Matrix.exists_quat_fin_two_jordan_not_unitary_similar`, `Matrix.exists_quat_fin_two_sSpectrum_sq_collapse`: concrete $2 \times 2$ non-vacuity and sharpness witnesses.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Colombo, Sabadini & Struppa 2011](https://doi.org/10.1007/978-3-0348-0110-2), *Noncommutative Functional Calculus: Theory and Applications of Slice Hyperholomorphic Functions*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Wiegmann 1955](https://doi.org/10.4153/cjm-1955-024-x), *Some Theorems on Matrices with Real Quaternion Elements*; [Gentili & Struppa 2007](https://doi.org/10.1016/j.aim.2007.05.010), *A new theory of regular functions of a quaternionic variable*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Quaternionic Left and Right Eigenvalues

`PaperLib.LinearAlgebra.Quaternion.LeftEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/LeftEigenvalue.lean) · 31 public theorems · 4 definitions · 491 lines

Because quaternion multiplication in $\mathbb{H}[R]$ is noncommutative, left and right scalar multiplications on column vectors $x \in \mathbb{H}[R]^n$ yield two distinct eigenvalue problems: a **left eigenpair** $(\mu, x)$ satisfies $x \neq 0$ and $A x = \mu x$, whereas a **right eigenpair** $(\mu, y)$ satisfies $y \neq 0$ and $A y = y \mu$ (`MulOpposite.op μ • y`). Left eigenvectors admit nonzero right quaternion scaling at a fixed left eigenvalue, and left spectra are preserved under real similarity $S \in \mathrm{GL}_n(\mathbb{R})$ while changing under general quaternionic similarity $S \in \mathrm{GL}_n(\mathbb{H})$.

**Main declarations**

- `Matrix.IsQuatLeftEigenpair`, `Matrix.quatLeftSpectrum`, `Matrix.IsQuatRightEigenpair`, `Matrix.quatRightSpectrum`: left and right eigenpairs and spectra over $\mathbb{H}[R]$.
- `Matrix.IsQuatLeftEigenpair.op_smul`, `Matrix.IsQuatLeftEigenpair.eq_of_vec`, `Matrix.IsQuatRightEigenpair.op_smul_conj`: right-scaling laws and eigenvalue uniqueness.
- `Matrix.quatLeftSpectrum_reindex`, `Matrix.quatLeftSpectrum_add_real_smul_one`, `Matrix.quatLeftSpectrum_real_smul`, `Matrix.quatLeftSpectrum_conj_real_units`, `Matrix.quatLeftSpectrum_diagonal`, `Matrix.quatLeftSpectrum_subset_range_diag_of_upperTriangular`, `Matrix.quatLeftSpectrum_eq_range_diag_of_upperTriangular`, `Matrix.quatLeftSpectrum_subset_range_diag_of_lowerTriangular`, `Matrix.quatLeftSpectrum_eq_range_diag_of_lowerTriangular`: structural, real-similarity, diagonal, and triangular evaluations.
- `Matrix.mem_quatLeftSpectrum_iff_not_isUnit`, `Matrix.mem_quatLeftSpectrum_iff_det_quatToReal_eq_zero`, `Matrix.zero_mem_quatLeftSpectrum_iff`, `Matrix.zero_mem_quatRightSpectrum_iff`: non-unit and real-block-determinant characterizations.
- `Matrix.norm_le_quatSpectralNorm_of_mem_quatLeftSpectrum`, `Matrix.isClosed_quatLeftSpectrum`, `Matrix.isCompact_quatLeftSpectrum`: spectral-norm bound and compactness.
- `Matrix.exists_quatLeftSpectrum_conj_units_ne`, `Matrix.quatLeftSpectrum_empty_of_isEmpty`, `Matrix.quatRightSpectrum_empty_of_isEmpty`: sharpness witnesses.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Wood 1985](https://doi.org/10.1112/blms/17.2.137), *Quaternionic Eigenvalues*; [Baker 1999](https://doi.org/10.1016/s0024-3795(98)10181-7), *Right eigenvalues for quaternionic matrices: A topological approach*


### Wood's Theorem on Existence of Quaternionic Left Eigenvalues

`PaperLib.LinearAlgebra.Quaternion.LeftSpectrumExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/LeftSpectrumExistence.lean) · 2 public theorems · 13 definitions · 688 lines

This module proves **Wood's theorem (1985)** over the real division algebra $\mathbb{H} = \mathbb{H}[\mathbb{R}]$ under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): every square quaternionic matrix $A \in M_n(\mathbb{H})$ on a nonempty finite index type $n$ possesses a nonempty left spectrum `A.quatLeftSpectrum` (`PaperLib.Matrix.nonempty_quatLeftSpectrum`, `PaperLib.Matrix.exists_isQuatLeftEigenpair`).

**Main results**

- `PaperLib.Matrix.nonempty_quatLeftSpectrum`: Wood's theorem that `A.quatLeftSpectrum` is nonempty for every $A \in M_n(\mathbb{H})$ on a nonempty finite index type $n$.
- `PaperLib.Matrix.exists_isQuatLeftEigenpair`: eigenpair existence form of Wood's theorem.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Wood 1985](https://doi.org/10.1112/blms/17.2.137), *Quaternionic Eigenvalues*; [Baker 1999](https://doi.org/10.1016/s0024-3795(98)10181-7), *Right eigenvalues for quaternionic matrices: A topological approach*


### Quaternionic Matrix Norms, Frobenius Inner Product, and Smallest Singular Value

`PaperLib.LinearAlgebra.Quaternion.MatrixNorms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/MatrixNorms.lean) · 103 public theorems · 6 definitions · 1,217 lines

Flags: 1 formalization caveat

For rectangular quaternionic matrices $A \in M_{m \times n}(\mathbb{H})$, this module develops the quaternionic Frobenius inner product $\langle A, B \rangle_{\mathrm{F}} = \sum_{i,j} \overline{A_{ij}}\,B_{ij} \in \mathbb{H}$, the collision-free real-valued Frobenius norm $\|A\|_{\mathrm{F}} = \sqrt{\sum_{i,j} \|A_{ij}\|^2}$, the intrinsic quaternionic Euclidean spectral norm $\|A\|_2 = \sup_{\|x\|_2 \le 1} \|A x\|_2$, and, for square matrices $W \in M_{k \times k}(\mathbb{H})$, the smallest singular value $\sigma_{\min}(W)$ together with its variational characterization and the inverse-norm identity $\|W^{-1}\|_2 = \sigma_{\min}(W)^{-1}$.

**Main declarations**

- `Quaternion.norm_sq_eq_norm_sq_cFst_add_norm_sq_cSnd`, `Quaternion.norm_vecToComplex_eq`, `Quaternion.norm_vecToComplex_symm_eq`: exact $\ell^2$ isometry of `Quaternion.vecToComplex`.
- `Matrix.quatFrobInner`: quaternionic Frobenius inner product with linearity, conjugate symmetry, trace representation `Matrix.quatFrobInner_eq_trace_conjTranspose_mul`, and bridge to Mathlib's `Matrix.Norms.Frobenius`.
- `Matrix.quatFrobNorm`: collision-free Frobenius norm on `Matrix m n ℍ[ℝ]`, bridged to `Matrix.Norms.Frobenius` (`Matrix.quatFrobNorm_eq_frobenius_norm`) and `Matrix.quatToComplex` (`Matrix.frobenius_norm_quatToComplex_sq`, `Matrix.frobenius_norm_quatToComplex`), with left/right quaternion scaling, permutation invariance, block-sum identities, and vector/diagonal/scalar specializations.
- `Matrix.quatSpectralNorm`: intrinsic quaternionic spectral norm with operator-norm bound `Matrix.norm_mulVec_le_quatSpectralNorm`, unit-sphere characterization `Matrix.quatSpectralNorm_eq_sSup`, least-upper-bound characterization `Matrix.quatSpectralNorm_le_iff`, exact bridge `Matrix.quatSpectralNorm_eq_l2OpNorm_quatToComplex`, algebra and block-zero identities, `Matrix.quatSpectralNorm_le_quatFrobNorm`, and mixed Frobenius–spectral submultiplicativity (`Matrix.quatFrobNorm_mul_le_quatSpectralNorm_mul_quatFrobNorm`, `Matrix.quatFrobNorm_mul_le_quatFrobNorm_mul_quatSpectralNorm`, `Matrix.quatFrobNorm_mul_mul_le`, `Matrix.quatFrobNorm_mul_mul_le_left`, `Matrix.quatFrobNorm_mul_le`).
- `Matrix.isUnit_quatToComplex_iff`, `Matrix.quatMinSingularValue`, `Matrix.quatMinSingularValue_eq_sInf`, `Matrix.quatMinSingularValue_pos_iff_isUnit`, `Matrix.quatMinSingularValue_eq_zero_iff_not_isUnit`, `Matrix.quatSpectralNorm_inv_eq_inv_quatMinSingularValue_of_mul_eq_one`, `Matrix.quatSpectralNorm_inv_eq_inv_quatMinSingularValue`: smallest singular value, variational infimum, invertibility characterization, and $\|W^{-1}\|_2 = \sigma_{\min}(W)^{-1}$.
- `Matrix.quatDiagTwoWitness`, `Matrix.quatDiagSingularWitness`: nontrivial `Fin 2 × Fin 2` non-real quaternionic witnesses for invertible and singular behavior.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Golub & Reinsch 1970](https://doi.org/10.1007/bf02163027), *Singular value decomposition and least squares solutions*


### Quaternionic Matrix Moore–Penrose Pseudoinverse and Full-Rank Factorization

`PaperLib.LinearAlgebra.Quaternion.MoorePenrose` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/MoorePenrose.lean) · 31 public theorems · 2 definitions · 686 lines

This module develops the star-ring algebraic calculus and affine parameterizations of Penrose generalized inverses, extends `Matrix.quatPinv` (from `PaperLib.LinearAlgebra.Quaternion.Pseudoinverse`) with Gram/normal-equation identities, unitary congruence, and rectangular diagonal formulas, bridges `Matrix.quatRank` with the division-ring column/row rank `Matrix.divRingRank`, establishes full-rank quaternion factorizations and one-sided inverse criteria, and exhibits a `2 × 3` quaternion matrix whose ordinary transpose violates `(Aᵀ)⁺ = (A⁺)ᵀ`.

**Main declarations**

- `Matrix.IsMoorePenroseInverse.unique_of_starRing`: algebraic Penrose uniqueness of the Moore–Penrose `{1,2,3,4}`-inverse over any star-semiring.
- `Matrix.IsMoorePenroseInverse.mul_unitary_conj`, `Matrix.IsMoorePenroseInverse.mul_unitary`: isometric and unitary congruence invariance of Moore–Penrose inverses over star-semirings.
- `Matrix.exists_mul_eq_iff_of_isInnerInverse`, `Matrix.mul_eq_iff_exists_of_isInnerInverse`: consistency criterion and affine solution parameterization for bilateral matrix equations `A * X * B = C`.
- `Matrix.isLeastSquaresInverse_iff_mul_eq`, `Matrix.isMinNormInverse_iff_mul_eq`, `Matrix.isInnerInverse_iff_exists_add_sub`, `Matrix.isLeastSquaresInverse_iff_exists_add_one_sub_mul`, `Matrix.isMinNormInverse_iff_exists_add_mul_one_sub`: projector characterizations and affine parameterizations of `{1}`-, `{1,3}`-, and `{1,4}`-inverses.
- `Matrix.quatPinv_conjTranspose_mul_self`, `Matrix.quatPinv_mul_conjTranspose_self`, `Matrix.quatPinv_eq_quatPinv_conjTranspose_mul_self`, `Matrix.quatPinv_eq_conjTranspose_mul_quatPinv_mul_conjTranspose`, `Matrix.quatPinv_unitary_mul_conjTranspose`, `Matrix.quatPinv_rectDiagonal`: Gram/normal equations, unitary congruence, and rectangular diagonal inversion for `Matrix.quatPinv`.
- `Matrix.quatRank_eq_divRingRank`, `Matrix.two_mul_divRingRank_eq_rank_quatToComplex`, `Matrix.quatRank_quatPinv`, `Matrix.quatPinv_mul_self_eq_one_of_divRingRank_eq`, `Matrix.mul_quatPinv_eq_one_of_divRingRank_eq`, `Matrix.exists_full_divRingRank_mul`, `Matrix.exists_full_quatRank_mul`, `Matrix.quatPinv_mul_of_divRingRank_eq`: rank bridge, one-sided inverse criteria, full-rank quaternion factorizations, and MacDuffee reverse-order law.
- `Matrix.exists_fin_two_three_quatPinv_transpose_ne`: existence of a rank-`2` `2 × 3` quaternion matrix with `(Aᵀ).quatPinv ≠ (A.quatPinv)ᵀ`.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Penrose 1955](https://doi.org/10.1017/s0305004100030401), *A generalized inverse for matrices*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Noncommutative Polynomial Evaluation, Reversal, and Quaternionic Symmetrization

`PaperLib.LinearAlgebra.Quaternion.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/Polynomial.lean) · 100 public theorems · 6 definitions · 997 lines

Flags: 2 formalization caveats

This module develops the theory of univariate polynomials over noncommutative rings, division rings, and the Hamilton quaternions `ℍ[ℝ]`:

1. **Right-coefficient polynomial evaluation (`Polynomial.rightCoeffEval`)**: over any semiring `R`, `p.rightCoeffEval a = p.sum fun e c ↦ a ^ e * c` evaluates `∑ i, X ^ i * C (p.coeff i)` at `a : R` on the left of the coefficients (dual to `Polynomial.eval`, which places powers on the right). Transport along `Polynomial.opRingEquiv` (`rightCoeffEval_opRingEquiv`) transfers the entire `@[simp, grind =]` API and yields the left linear factor theorem `Polynomial.exists_X_sub_C_mul_iff_rightCoeffEval_eq_zero`.
2. **Noncommutative Cauchy product zero laws (Gentili–Struppa product rules)**: over a semiring `R` and division ring `D`, evaluation of products `p * q` under both `Polynomial.eval` and `Polynomial.rightCoeffEval` via conjugate-point substitution, characterizing product zeros (`Polynomial.eval_mul_eq_zero_iff`, `Polynomial.rightCoeffEval_mul_eq_zero_iff`).
3. **Monic reversal polynomials over division rings**: `Polynomial.leftMonicReversal` and `Polynomial.rightMonicReversal` built on `Polynomial.reverse`, with degree, monicity, and reciprocal-root equivalences (`Polynomial.eval_leftMonicReversal_inv_iff`, `Polynomial.rightCoeffEval_rightMonicReversal_inv_iff`) guarded by `p.coeff 0 ≠ 0`.
4. **Quaternion conjugate polynomial and real symmetrization**: `Polynomial.quatConj` (reversing multiplication order) and `Polynomial.quatNormPoly : ℍ[ℝ][X] → ℝ[X]` satisfying `(quatNormPoly p).map (algebraMap ℝ ℍ[ℝ]) = p * p.quatConj = p.quatConj * p`, real-evaluation nonnegativity `Polynomial.eval_quatNormPoly_coe_real`, monicity, degree doubling, and the real quadratic divisibility and complex-root theorems for both `Polynomial.eval` and `Polynomial.rightCoeffEval`.
5. **Non-vacuity and noncommutativity witnesses on `ℍ[ℝ]`**: infinitely many roots of `X ^ 2 + 1` and explicit non-real product root conjugacy witnesses for `rightCoeffEval` and `eval`.

**Main declarations**

- `Polynomial.rightCoeffEval`, `Polynomial.rightCoeffEval_def`, `Polynomial.rightCoeffEval_eq_sum`, `Polynomial.rightCoeffEval_eq_sum_range`, `Polynomial.rightCoeffEval_opRingEquiv`, `Polynomial.rightCoeffEval_X_sub_C_mul`, `Polynomial.exists_X_sub_C_mul_iff_rightCoeffEval_eq_zero`.
- `Polynomial.eval_mul_eq_zero_of_eval_eq_zero`, `Polynomial.eval_mul_eq_of_ne_zero`, `Polynomial.eval_mul_eq_zero_iff`, `Polynomial.eval_mul_eq_zero_iff_imp`.
- `Polynomial.rightCoeffEval_mul_eq_zero_of_eq_zero`, `Polynomial.rightCoeffEval_mul_eq_of_ne_zero`, `Polynomial.rightCoeffEval_mul_eq_zero_iff`, `Polynomial.rightCoeffEval_mul_eq_zero_iff_imp`.
- `Polynomial.leftMonicReversal`, `Polynomial.rightMonicReversal`, `Polynomial.monic_leftMonicReversal`, `Polynomial.monic_rightMonicReversal`, `Polynomial.natDegree_leftMonicReversal`, `Polynomial.natDegree_rightMonicReversal`, `Polynomial.ne_zero_of_eval_eq_zero`, `Polynomial.ne_zero_of_rightCoeffEval_eq_zero`, `Polynomial.eval_reverse_inv_mul_pow`, `Polynomial.eval_leftMonicReversal_inv_iff`, `Polynomial.pow_mul_rightCoeffEval_reverse_inv`, `Polynomial.rightCoeffEval_rightMonicReversal_inv_iff`.
- `Polynomial.quatConj`, `Polynomial.quatNormPoly`, `Polynomial.quatNormPoly_mul_quatConj_comm`, `Polynomial.map_coe_quatNormPoly`, `Polynomial.eval_quatNormPoly_coe_real`, `Polynomial.monic_quatNormPoly`, `Polynomial.natDegree_quatNormPoly`, `Polynomial.quadratic_dvd_quatNormPoly_of_eval_eq_zero`, `Polynomial.quadratic_dvd_quatNormPoly_of_rightCoeffEval_eq_zero`, `Polynomial.isRoot_quatNormPoly_of_eval_eq_zero`, `Polynomial.isRoot_quatNormPoly_star_of_eval_eq_zero`, `Polynomial.isRoot_quatNormPoly_of_rightCoeffEval_eq_zero`, `Polynomial.isRoot_quatNormPoly_star_of_rightCoeffEval_eq_zero`.
- `Polynomial.eval_X_sq_add_one_i`, `Polynomial.eval_X_sq_add_one_j`, `Polynomial.rightCoeffEval_X_sq_add_one_i`, `Polynomial.rightCoeffEval_X_sq_add_one_j`, `Polynomial.infinite_isRoot_X_sq_add_one`, `Polynomial.infinite_rightCoeffEval_X_sq_add_one`, `Polynomial.rightCoeffEval_noncomm_product_witness`, `Polynomial.eval_noncomm_product_witness`.

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Colombo, Sabadini & Struppa 2011](https://doi.org/10.1007/978-3-0348-0110-2), *Noncommutative Functional Calculus: Theory and Applications of Slice Hyperholomorphic Functions*; [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Gentili & Struppa 2007](https://doi.org/10.1016/j.aim.2007.05.010), *A new theory of regular functions of a quaternionic variable*


### Star-Ordered Structure and Positive Semidefinite Quaternionic Matrices

`PaperLib.LinearAlgebra.Quaternion.PosSemidef` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/PosSemidef.lean) · 34 public theorems · 1 definitions · 646 lines

Equipping Hamilton's division ring $\mathbb{H} = \mathbb{H}[\mathbb{R}]$ with the partial order in which $q \le r$ holds if and only if $r - q$ is a nonnegative real quaternion ($\mathrm{Re}(q) \le \mathrm{Re}(r)$ and $\mathrm{Im}(q) = \mathrm{Im}(r)$) turns $\mathbb{H}$ into both a strictly ordered ring and a star-ordered ring whose nonnegative cone consists of the real nonnegative scalars, equivalently elements of the form $\overline{s}\,s = |s|^2$. Following `ComplexOrder`, these instances are scoped to `QuaternionOrder` so that `open scoped QuaternionOrder` activates Mathlib's native `Matrix.PosSemidef` and `Matrix.PosDef` API directly on `Matrix n n ℍ[ℝ]`.

**Main declarations**

- `Quaternion.partialOrder`, `Quaternion.starOrderedRing`, `Quaternion.isStrictOrderedRing`, `Quaternion.isStrictOrderedModule`: scoped `PartialOrder ℍ[ℝ]`, `StarOrderedRing ℍ[ℝ]`, `IsStrictOrderedRing ℍ[ℝ]`, and `IsStrictOrderedModule ℝ ℍ[ℝ]` instances in `QuaternionOrder`, with `Quaternion.le_def`, `Quaternion.lt_def`, `Quaternion.nonneg_iff`, `Quaternion.nonneg_iff_im_eq_zero`, `Quaternion.nonneg_iff_exists_coe`, `Quaternion.pos_iff`, `Quaternion.real_le_real`, `Quaternion.real_lt_real`, `Quaternion.zero_le_real`, `Quaternion.zero_lt_real`, `Quaternion.eq_re_of_nonneg`, and `Quaternion.re_nonneg_of_nonneg`.
- `Matrix.IsHermitian.posSemidef_iff_re_dotProduct_mulVec_nonneg`, `Matrix.isHermitian_of_forall_im_dotProduct_mulVec_eq_zero`, `Matrix.posSemidef_iff_forall_dotProduct_mulVec_nonneg`: real-part quadratic criterion for Hermitian matrices, automatic Hermiticity when $\mathrm{Im}(x^* A x) = 0$ for all $x$, and unconditional quadratic-form characterization of `Matrix.PosSemidef` over `ℍ[ℝ]`.
- `Quaternion.re_star_dotProduct_eq_vecToReal`, `Matrix.re_star_dotProduct_mulVec_eq_vecToReal`, `Matrix.IsHermitian.star_dotProduct_mulVec_eq_vecToReal`, `Matrix.IsHermitian.re_star_dotProduct_mulVec_eq_vecToReal`, `Matrix.posSemidef_quatToReal_iff`: real coordinate inner-product identity and exact equivalence `H.quatToReal.PosSemidef ↔ H.PosSemidef`.
- `Matrix.posSemidef_quatToComplex_iff`, `Matrix.posSemidef_iff_exists_unitary_diagonal_nonneg`, `Matrix.PosSemidef.exists_isHermitian_mul_self`, `Matrix.posSemidef_iff_exists_conjTranspose_mul`, `Matrix.star_dotProduct_vecMulVec_star_mulVec`, `Matrix.posSemidef_vecMulVec_star`: complex-adjoint PSD equivalence, spectral/square-root/Gram factorizations, and positive semidefiniteness of rank-one outer products $v v^*$.
- `Matrix.posSemidef_and_quatRank_eq_one_iff`, `Matrix.exists_vecMulVec_apply_eq_one_of_posSemidef_quatRank_eq_one`: rank-one PSD outer-product characterization and unit-entry gauge normalization.
- `Matrix.exists_posSemidef_quatRank_eq_one_im_ne_zero_fin_two`, `Matrix.exists_isHermitian_not_posSemidef_fin_two`, `Matrix.exists_real_quadForm_nonneg_not_posSemidef_fin_two`: concrete intended-domain and sharpness witnesses on `Fin 2`.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; Bourbaki 2007, *Algèbre. Chapitre 9*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Star-Semiring Moore–Penrose Uniqueness and the Quaternionic Pseudoinverse

`PaperLib.LinearAlgebra.Quaternion.Pseudoinverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/Pseudoinverse.lean) · 49 public theorems · 3 definitions · 783 lines

This module establishes Penrose's universal algebraic uniqueness theorem for the `{1,2,3,4}` Moore–Penrose generalized inverse over an arbitrary involutive semiring (`[Semiring R]` `[StarRing R]`, requiring neither commutativity, subtraction, division, nor `StarOrderedRing` positivity, and therefore applying directly to both `ℍ[ℝ]` and dual quaternions `ℍ[ℝ[ε]]`), extends generalized inverse rank calculus to `Matrix.divRingRank` over arbitrary division rings, and constructs the canonical quaternionic Moore–Penrose pseudoinverse `Matrix.quatPinv` over `ℍ[ℝ]` via the quaternionic singular value decomposition (`Matrix.exists_ordered_svd_quaternion`).

**Main declarations**

- `Matrix.IsMoorePenroseInverse.mul_left_eq_of_starRing`, `Matrix.IsMoorePenroseInverse.mul_right_eq_of_starRing`, `Matrix.IsMoorePenroseInverse.eq_of_starRing`: universal uniqueness of the range projector, row-space projector, and Moore–Penrose `{1,2,3,4}`-inverse over any star-semiring.
- `Matrix.IsMoorePenroseInverse.reindex`, `Matrix.isMoorePenroseInverse_reindex_iff`, `Matrix.IsMoorePenroseInverse.unitary_mul_mul_conjTranspose`, `Matrix.IsUnit.isMoorePenroseInverse_ringInverse`: reindexing, unitary conjugation, and `Ring.inverse` compatibility of `Matrix.IsMoorePenroseInverse`.
- `Matrix.IsInnerInverse.divRingRank_mul_left`, `Matrix.IsInnerInverse.divRingRank_mul_right`, `Matrix.IsInnerInverse.divRingRank_le`, `Matrix.IsOuterInverse.divRingRank_le`, `Matrix.IsReflexiveInverse.divRingRank_eq`, `Matrix.IsInnerInverse.eq_one_of_divRingRank_eq_card_cols`, `Matrix.IsInnerInverse.eq_one_of_divRingRank_eq_card_rows`: division-ring rank identities and one-sided inverse criteria for Penrose generalized inverses over any division ring.
- `Matrix.isMoorePenroseInverse_of_quatSVD`, `Matrix.exists_isMoorePenroseInverse_quaternion`, `Matrix.existsUnique_isMoorePenroseInverse_quaternion`, `Matrix.quatPinv`, `Matrix.quatPinv_def`: existence, uniqueness, and definition of the quaternionic Moore–Penrose pseudoinverse.
- `Matrix.isMoorePenroseInverse_quatPinv`, `Matrix.eq_quatPinv_iff_isMoorePenroseInverse`, `Matrix.quatPinv_eq_iff_isMoorePenroseInverse`, `Matrix.mul_quatPinv_mul`, `Matrix.quatPinv_mul_self_mul`, `Matrix.isHermitian_mul_quatPinv`, `Matrix.isHermitian_quatPinv_mul`, `Matrix.quatPinv_zero`, `Matrix.quatPinv_one`, `Matrix.quatPinv_quatPinv`, `Matrix.quatPinv_conjTranspose`, `Matrix.IsUnit.quatPinv_eq_ringInverse`, `Matrix.quatToComplex_quatPinv`, `Matrix.quatPinv_eq_of_quatSVD`, `Matrix.divRingRank_quatPinv`, `Matrix.quatPinv_mul_self_of_divRingRank_eq`, `Matrix.mul_quatPinv_self_of_divRingRank_eq`: algebraic, complex-adjoint, spectral, and division-ring rank API for `Matrix.quatPinv`.
- `Matrix.quatPinvRectWitnessA`, `Matrix.quatPinvRectWitnessG`, `Matrix.quatPinv_quatPinvRectWitnessA`, `Matrix.exists_fin_two_three_quatPinv_noncomm_witness`: concrete `2 × 3` noncommutative quaternionic witness with full row rank `A * A.quatPinv = 1` and `A.quatPinv * A ≠ 1`.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Penrose 1955](https://doi.org/10.1017/s0305004100030401), *A generalized inverse for matrices*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Conjugate-Linear Quaternionic Structures, Symplectic Pairings, and Even Complex Dimension

`PaperLib.LinearAlgebra.Quaternion.QuaternionicMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/QuaternionicMap.lean) · 82 public theorems · 13 definitions · 1,006 lines

Whereas a conjugation on a complex vector space `V` is a conjugate-linear involution `K : V →ₛₗ[starRingEnd ℂ] V` (`K (K v) = v`) cutting out a real form, its sign-flipped counterpart `j (j v) = -v` cuts out no nonzero fixed vectors and endows `V` with a quaternionic (symplectic and Kramers-doublet) pairing geometry:

1. **Star-ring foundations**: `PaperLib.LinearMap.IsQuaternionicMap j` (`j (j v) = -v`) bundles `j` into `hj.toLinearEquiv` with inverse `-j` and restricts to `j`-invariant submodules (`hj.restrict`); `PaperLib.LinearMap.IsConjugateCompatible H j` expresses `H (j v) (j w) = starRingEnd R (H v w)` (built via `LinearMap.balance H j`), and `PaperLib.LinearMap.twistedBilinForm H j := H.comp j` sets `Ω(v, w) = H(j(v), w)`.
2. **Kramers planes and symplectic forms over `ℂ`**: `j v = c • v ↔ v = 0`, `![v, j v]` is `ℂ`-linearly independent for `v ≠ 0` (`PaperLib.LinearMap.kramersPlane j v` has dimension `2`), and no complex line is `j`-invariant; Hermitian `j`-compatible `H` makes `PaperLib.LinearMap.twistedBilinForm H j` alternating and (when diagonally anisotropic) nondegenerate, with finite-dimensional positive definite existence.
3. **Even dimension and spectral symmetry**: `Module.finrank ℂ V` is even, `4 ∣ Module.finrank ℝ V`, `LinearMap.det (hj.toLinearEquiv.restrictScalarsₛₗ ℝ : V →ₗ[ℝ] V) = 1`, and any `j`-commuting `f : V →ₗ[ℂ] V` has `j`-paired (generalized) eigenspaces, real characteristic polynomial and trace, and `0 ≤ f.det.re` (`0 < f.det.re` when `IsUnit f.det` or `Function.Bijective f`).

**Main declarations**

- `PaperLib.LinearMap.IsQuaternionicMap`, `PaperLib.LinearMap.IsQuaternionicMap.toLinearEquiv`, `PaperLib.LinearMap.IsQuaternionicMap.restrict`, `PaperLib.LinearMap.IsConjugateCompatible`, `PaperLib.LinearMap.IsQuaternionicMap.isConjugateCompatible_balance`, `PaperLib.LinearMap.twistedBilinForm`.
- `PaperLib.LinearMap.kramersPlane`, `PaperLib.LinearMap.IsQuaternionicMap.linearIndependent_pair`, `PaperLib.LinearMap.IsQuaternionicMap.finrank_kramersPlane`, `PaperLib.LinearMap.IsQuaternionicMap.finrank_ne_one_of_invariant`, `PaperLib.LinearMap.IsConjugateCompatible.isAlt_twistedBilinForm`, `PaperLib.LinearMap.IsConjugateCompatible.nondegenerate_twistedBilinForm`, `PaperLib.LinearMap.IsQuaternionicMap.orthogonalBilin_eq_orthogonal_twistedBilinForm`, `PaperLib.LinearMap.IsQuaternionicMap.exists_isConjugateCompatible_posDef`, `PaperLib.LinearMap.IsQuaternionicMap.exists_isAlt_nondegenerate`.
- `PaperLib.LinearMap.IsQuaternionicMap.even_finrank`, `PaperLib.LinearMap.IsQuaternionicMap.even_finrank_of_invariant`, `PaperLib.LinearMap.IsQuaternionicMap.four_dvd_finrank_real`, `PaperLib.LinearMap.IsQuaternionicMap.det_toRealLinearEquiv`, `PaperLib.LinearMap.IsQuaternionicMap.eigenspaceEquiv`, `PaperLib.LinearMap.IsQuaternionicMap.maxGenEigenspaceEquiv`, `PaperLib.LinearMap.IsQuaternionicMap.map_conj_charpoly`, `PaperLib.LinearMap.IsQuaternionicMap.trace_im_eq_zero`, `PaperLib.LinearMap.IsQuaternionicMap.det_im_eq_zero`, `PaperLib.LinearMap.IsQuaternionicMap.det_re_nonneg`, `PaperLib.LinearMap.IsQuaternionicMap.det_re_pos_of_bijective`, `PaperLib.LinearMap.stdQuaternionicMap`, `PaperLib.LinearMap.stdConjInvolution`, `PaperLib.LinearMap.stdQuaternionicEnd`.

**Literature-linked results**

- *theorem, exact match* — Quaternionic conjugate-linear anti-involution predicate j(j(v)) = -v, j-compatible Hermitian forms, twisted alternating symplectic form Ω(v, w) = H(jv, w), Kramers 2-planes, and conjugate-paired eigenspace equivalences. (8 declarations; Zhang 1997; Huybrechts 2005; Bourbaki 1998)
- *theorem, exact match* — Kramers doublet linear independence of (v, jv), nondegenerate symplectic pairing from j-compatible Hermitian forms, evenness of dim_ℂ V (4 ∣ dim_ℝ V), conjugate symmetry of characteristic polynomials, and study/nonnegativity det_ℂ(f) ≥ 0 for j-commuting endomorphisms. (12 declarations; Zhang 1997; Huybrechts 2005; Bourbaki 1998)

**Sources**: [Huybrechts 2005](https://doi.org/10.1007/b137952), *Complex Geometry: An Introduction*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Semilinear Quaternionic Structures, Commutants, Left Quaternionic Modules, and Kramers Degeneracy

`PaperLib.LinearAlgebra.Quaternion.QuaternionicStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/QuaternionicStructure.lean) · 49 public theorems · 7 definitions · 714 lines

Let `k` be a commutative ring equipped with an involutive ring automorphism `starRingEnd k`, and let `V` be an additive commutative group with a left `k`-module structure. Building directly on `PaperLib.LinearMap.IsQuaternionicMap` from `PaperLib.LinearAlgebra.Quaternion.QuaternionicMap` (`∀ v, J (J v) = -v`), this module develops the general-ring theory, quaternionic commutant, left `ℍ[ℝ]`-module dictionary, and Kramers degeneracy extensions under standard Lean axioms:

1. **General-ring extensions and bridges**: composition identity `comp_self`, inverse map `toLinearMap_toLinearEquiv_symm`, equivalence-conjugation invariance `isQuaternionicMap_conjLinearEquiv_iff`, fixed-point triviality `apply_eq_self_iff_of_isTorsionFree` over cancellative rings with `2 ≠ 0`, a characteristic-two counterexample on `ZMod 2 × ZMod 2`, and bridges to `TauCeti.stdQuaternionicStructure` and `Representation.IsQuaternionicStructure`.
2. **Quaternionic commutant**: the `ℝ`-subalgebra `LinearMap.quaternionicCommutant J` of `J`-commuting `ℂ`-linear endomorphisms in `Module.End ℂ V`, inverse closure for automorphisms, and the complex homothety criterion `smul_id_mem_quaternionicCommutant_iff`.
3. **Dictionary with left `ℍ[ℝ]`-modules**: the unique `ℝ`-algebra homomorphism `LinearMap.IsQuaternionicMap.quatAlgHom : ℍ[ℝ] →ₐ[ℝ] Module.End ℝ V` extending `(Complex.I • ·, J)`, its injectivity on nontrivial spaces, its commutant characterization, and the converse passage (`Quaternion.complexModule`, `LinearMap.quatLeftJ`, `LinearMap.isLinearMap_quaternion_iff`, `Quaternion.finrank_complex_eq_two_mul_finrank`, `Quaternion.finrank_real_eq_four_mul_finrank`).
4. **Kramers degeneracy extensions**: self-reproduction `map_kramersPlane` of Kramers planes, conjugate eigenvalue symmetry `hasEigenvalue_star_iff`, self-conjugate eigenspace evenness `even_finrank_eigenspace_of_star_eq`, and multiplicity-at-least-two Kramers degeneracy `two_le_finrank_eigenspace_of_hasEigenvalue`.

**Main definitions**

- `LinearMap.quaternionicCommutant`: the `ℝ`-subalgebra of `Module.End ℂ V` consisting of `ℂ`-linear endomorphisms commuting with `J`.
- `LinearMap.IsQuaternionicMap.quatAlgHom`: the canonical `ℝ`-algebra homomorphism `ℍ[ℝ] →ₐ[ℝ] Module.End ℝ V` induced by a complex quaternionic map `J`.
- `Quaternion.complexModule`: the complex vector space structure on a left `ℍ[ℝ]`-module obtained by restricting scalars along `Quaternion.ofComplex`.
- `LinearMap.quatLeftJ`: left scalar multiplication by `j = ⟨0, 0, 1, 0⟩ ∈ ℍ[ℝ]` as a conjugate-linear endomorphism `W →ₗ⋆[ℂ] W`.
- `LinearMap.toQuatLinearMap`: promotion of a `ℂ`-linear endomorphism in `(quatLeftJ hcompat).quaternionicCommutant` to an `ℍ[ℝ]`-linear endomorphism `W →ₗ[ℍ[ℝ]] W`.

**Main results**

- `LinearMap.IsQuaternionicMap.comp_self`, `LinearMap.IsQuaternionicMap.toLinearMap_toLinearEquiv_symm`, `LinearMap.isQuaternionicMap_conjLinearEquiv_iff`, `LinearMap.IsQuaternionicMap.apply_eq_self_iff_of_isTorsionFree`, `LinearMap.IsQuaternionicMap.apply_ne_self_of_isTorsionFree`, `LinearMap.exists_isQuaternionicMap_fixed_point_zmodTwo`, `TauCeti.stdQuaternionicStructure_isQuaternionicMap`, `Representation.isQuaternionicStructure_iff`.
- `LinearMap.symm_mem_quaternionicCommutant`, `LinearMap.smul_id_mem_quaternionicCommutant_iff`, `LinearMap.IsQuaternionicMap.smul_id_mem_quaternionicCommutant_iff`.
- `LinearMap.IsQuaternionicMap.existsUnique_quatAlgHom`, `LinearMap.IsQuaternionicMap.quatAlgHom_injective`, `LinearMap.IsQuaternionicMap.forall_commute_quatAlgHom_iff`, `LinearMap.IsQuaternionicMap.mem_quaternionicCommutant_iff_forall_commute_quatAlgHom`, `LinearMap.quatLeftJ_isQuaternionicMap`, `LinearMap.quatAlgHom_quatLeftJ_apply`, `LinearMap.isLinearMap_quaternion_iff`, `LinearMap.forall_quat_smul_map_iff_mem_quaternionicCommutant`, `Quaternion.finite_complex_of_quat`, `Quaternion.finrank_complex_eq_two_mul_finrank`, `Quaternion.finrank_real_eq_four_mul_finrank`.
- `LinearMap.IsQuaternionicMap.map_kramersPlane`, `LinearMap.IsQuaternionicMap.hasEigenvalue_star_iff`, `LinearMap.IsQuaternionicMap.even_finrank_eigenspace_of_star_eq`, `LinearMap.IsQuaternionicMap.two_le_finrank_eigenspace_of_hasEigenvalue`, `LinearMap.IsQuaternionicMap.two_le_finrank_eigenspace_real_of_hasEigenvalue`.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; Bourbaki 2007, *Algèbre. Chapitre 9*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### The Real Block Embedding of Quaternionic Matrices

`PaperLib.LinearAlgebra.Quaternion.RealEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/RealEmbedding.lean) · 95 public theorems · 9 definitions · 995 lines

For any commutative ring $R$, expanding each quaternion $q = a + b\mathbf{i} + c\mathbf{j} + d\mathbf{k} \in \mathbb{H}[R]$ in the standard $R$-basis $(1, \mathbf{i}, \mathbf{j}, \mathbf{k})$ embeds rectangular quaternionic matrices $Q \in M_{m \times n}(\mathbb{H}[R])$ into $4 \times 4$ block matrices $\Phi_{\mathbb{R}}(Q) \in M_{(\mathrm{Fin}\,4 \times m) \times (\mathrm{Fin}\,4 \times n)}(R)$ whose $(p, q)$ block agrees entrywise with the left-multiplication matrix `Algebra.leftMulMatrix (QuaternionAlgebra.basisOneIJK (-1 : R) 0 (-1)) (Q i j)`: \[ \Phi_{\mathbb{R}}(Q) = \begin{pmatrix} Q_1 & -Q_2 & -Q_3 & -Q_4 \\ Q_2 & Q_1 & -Q_4 & Q_3 \\ Q_3 & Q_4 & Q_1 & -Q_2 \\ Q_4 & -Q_3 & Q_2 & Q_1 \end{pmatrix}. \]

**Main declarations**

- `Quaternion.vecToReal`, `Quaternion.vecToRealLinearEquiv`: coordinate expansion of quaternionic column vectors `(n → ℍ[R]) ≃ₗ[R] (Fin 4 × n → R)`, with Euclidean norm preservation `Quaternion.sum_sq_vecToReal` and `Quaternion.norm_toLp_vecToReal`.
- `Matrix.quatToReal`, `Matrix.quatToRealLinearMap`, `Matrix.quatToRealAlgHom`, `Matrix.quatToRealStarAlgHom`: the $4 \times 4$ block real embedding and its algebraic bundlings, with `Matrix.quatToReal_apply_eq_leftMulMatrix`, `Matrix.vecToReal_mulVec`, `Matrix.quatToReal_mul`, `Matrix.quatToReal_conjTranspose`, `Matrix.quatToReal_injective`, `Matrix.isSymm_quatToReal_iff`, `Matrix.trace_quatToReal`, `Matrix.det_quatToReal_fin_one`, and `Matrix.isUnit_quatToReal_iff`.
- `Matrix.realToQuatProj`, `Matrix.realToQuatProjLinearMap`, `Matrix.IsQuatRealBlock`: the first-block-column projection $\mathcal{P}_{\mathbb{H}}$ and the twelve-equation image characterization `Matrix.mem_range_quatToReal_iff`, `Matrix.exists_quatToReal_eq_iff`, `Matrix.quatToReal_realToQuatProj_of_isQuatRealBlock`, `Matrix.isQuatRealBlock_iff_quatToReal_realToQuatProj`, `Matrix.realToQuatProj_mul_of_isQuatRealBlock`, together with separation and non-commutation witnesses `Matrix.exists_isQuatRealBlock_ne_zero`, `Matrix.exists_not_isQuatRealBlock`, `Matrix.exists_realToQuatProj_mul_transpose_ne`, and `Matrix.exists_realToQuatProj_mul_ne`.
- `Matrix.frobenius_norm_quatToReal_sq`, `Matrix.frobenius_norm_quatToReal`: Frobenius norm equivalence $\|\Phi_{\mathbb{R}}(Q)\|_F = 2\|Q\|_F$ over $\mathbb{R}$.
- `Matrix.rank_quatToReal`, `Matrix.four_dvd_rank_quatToReal`: rank preservation $\mathrm{rank}_{\mathbb{R}}(\Phi_{\mathbb{R}}(Q)) = 4 \cdot \mathrm{finrank}_{\mathbb{H}^{\mathrm{op}}}(\mathrm{span}_{\mathbb{H}^{\mathrm{op}}} (\mathrm{range}\,Q.\mathrm{col}))$.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Zhang 2006](https://doi.org/10.1016/j.laa.2006.08.004), *Geršgorin type theorems for quaternionic matrices*; [Aslaksen 1996](https://doi.org/10.1007/bf03024312), *Quaternionic determinants*


### Quaternionic Right Spectrum, Similarity Orbits, and Gershgorin Bounds

`PaperLib.LinearAlgebra.Quaternion.RightSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/RightSpectrum.lean) · 74 public theorems · 13 definitions · 1,144 lines

Over Hamilton's division ring $\mathbb{H}$ of real quaternions, left and right eigenvalues diverge sharply: left eigenvalues fail to be similarity invariant, whereas the **right spectrum** $\sigma_{\mathrm{R}}(A) = \{\lambda \in \mathbb{H} \mid \exists v \neq 0,\; A v = v \lambda\}$ is invariant under general quaternionic matrix similarity $P A P^{-1}$ and closed under quaternion conjugacy $u^{-1} \lambda u$. Every quaternion similarity orbit is a $2$-sphere determined by $(\mathrm{Re}(q), |q|^2)$ and admits a unique upper-half-plane complex representative $\lambda_{\mathrm{std}}(q) \in \mathbb{C}$ with $\mathrm{Im}(\lambda_{\mathrm{std}}(q)) \ge 0$.

**Main declarations**

- `Quaternion.IsQuatSimilar`, `Quaternion.isQuatSimilar_iff_re_eq_and_normSq_eq`, `Quaternion.stdUpperHalfRep`, `Quaternion.isQuatSimilar_coeComplex_stdUpperHalfRep`, `Quaternion.eq_stdUpperHalfRep_of_isQuatSimilar`: quaternion conjugacy equivalence relation and canonical upper-half-plane complex representative.
- `Matrix.IsLeftEigenpair`, `Matrix.IsRightEigenpair`, `Matrix.leftEigenvalues`, `Matrix.rightEigenvalues`, `Matrix.IsRightEigenpair.smul_right`: left and right eigenpairs and spectra over arbitrary rings and division rings.
- `Matrix.mem_leftEigenvalues_conj_of_map`, `Matrix.leftEigenvalues_conj_real`, `Matrix.leftEigenvalues_inv_conj_real`, `Matrix.rightEigenvalues_conj_of_mul_eq_one`, `Matrix.rightEigenvalues_conj`, `Matrix.rightEigenvalues_reindex`, `Matrix.rightEigenvalues_conjTranspose`, `Matrix.exists_leftEigenvalues_conj_ne`: similarity, reindexing, and conjugate-transpose invariance of right eigenvalues, real-matrix similarity invariance of left eigenvalues, and a $2 \times 2$ non-invariance witness for left eigenvalues.
- `Matrix.isRightEigenpair_coeComplex_iff_quatToComplex`, `Matrix.mem_rightEigenvalues_coeComplex_iff_hasEigenvalue_quatToComplex`, `Matrix.mem_rightEigenvalues_coeComplex_iff_isRoot_charpoly`, `Matrix.exists_coeComplex_mem_rightEigenvalues`, `Matrix.nonempty_rightEigenvalues`: Lee's complex-adjoint eigenvalue correspondence and the Brenner--Lee existence theorem.
- `Matrix.quatRightSpectralRadius`, `Matrix.norm_le_quatSpectralNorm_of_mem_rightEigenvalues`, `Matrix.quatRightSpectralRadius_le_quatSpectralNorm`, `Matrix.quatRightSpectralRadius_conj_of_mul_eq_one`, `Matrix.quatRightSpectralRadius_conj_real`, `Matrix.quatRightSpectralRadius_conjTranspose`, `Matrix.quatRightSpectralRadius_reindex`: quaternionic right spectral radius and invariance properties.
- `Matrix.deletedRowSum`, `Matrix.deletedColSum`, `Matrix.absRowSum`, `Matrix.absColSum`, `Matrix.mem_leftEigenvalues_rowGershgorin`, `Matrix.mem_leftEigenvalues_colGershgorin`: row and column Gershgorin disk theorems for left eigenvalues over any `NormedDivisionRing`.
- `Matrix.blockTwoByTwo`, `Matrix.nonnegTwoByTwoSpectralRadius`, `Matrix.quatRightSpectralRadius_blockTwoByTwo_of_nonneg`, `Matrix.quatSpectralNorm_fromBlocks_le`, `Matrix.quatRightSpectralRadius_fromBlocks_le`, `Matrix.quatRightSpectralRadius_fromBlocks_le_blockTwoByTwo`: $2 \times 2$ nonnegative matrix spectral radius and block matrix spectral-norm and right-spectral-radius bounds.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brenner 1951](https://doi.org/10.2140/pjm.1951.1.329), *Matrices of quaternions*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Zhang 2006](https://doi.org/10.1016/j.laa.2006.08.004), *Geršgorin type theorems for quaternionic matrices*; [Baker 1999](https://doi.org/10.1016/s0024-3795(98)10181-7), *Right eigenvalues for quaternionic matrices: A topological approach*


### Quaternionic Hermitian Spectral Theorem and Singular Value Decomposition

`PaperLib.LinearAlgebra.Quaternion.SVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/SVD.lean) · 24 public theorems · 4 definitions · 885 lines

Hermitian spectral theorem, positive semidefinite characterizations, singular value decomposition (QSVD), canonical singular values with Kramers multiplicity `2`, and rectangular diagonal helpers over `ℝ`, `ℂ`, and `ℍ[ℝ]`. Frobenius-norm Eckart–Young, quaternionic matrix rank, and spectral-gap uniqueness are built on top of this module in `PaperLib.LinearAlgebra.Quaternion.EckartYoung`.

**Main declarations**

- `Matrix.rectDiagonal_conjTranspose`, `Matrix.rectDiagonal_mul_apply`, `Matrix.conjTranspose_rectDiagonal_mul_rectDiagonal`, `Matrix.singularValues_toEuclideanLin_of_ordered_svd`.
- `Matrix.IsHermitian.exists_unitary_mul_diagonal_mul_conjTranspose_quaternion`, `Matrix.posSemidef_quatToComplex_iff_exists_unitary_diagonal_nonneg`, `Matrix.exists_isHermitian_mul_self_of_posSemidef_quatToComplex`, `Matrix.posSemidef_quatToComplex_iff_exists_conjTranspose_mul`.
- `Matrix.exists_ordered_svd_quaternion`, `Matrix.quatSingularValue`, `Matrix.quatSingularValue_def`, `Matrix.quatSingularValue_antitone`, `Matrix.quatSingularValue_nonneg`, `Matrix.singularValues_quatToComplex_two_mul`, `Matrix.singularValues_quatToComplex_two_mul_add_one`, `Matrix.singularValues_quatToComplex_of_le`, `Matrix.quatSingularValue_eq_of_ordered_svd`, `Matrix.quatSingularValue_of_ge`, `Matrix.singularValues_quatToComplex_odd_eq_even`.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Golub & Reinsch 1970](https://doi.org/10.1007/bf02163027), *Singular value decomposition and least squares solutions*


### Path-Connectedness of `Sp(n)`, the Quaternionic Schur–Horn Theorem, and Orbit Recentering

`PaperLib.LinearAlgebra.Quaternion.SchurHorn` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/SchurHorn.lean) · 38 public theorems · 9 definitions · 884 lines

Topological and convex-geometric foundations for quaternionic isospectral Hermitian orbits under $\mathrm{Sp}(n) = \mathrm{U}_n(\mathbb{H})$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Path-connectedness of $\mathrm{Sp}(n)$**: Every `U ∈ unitary (Matrix (Fin n) (Fin n) ℍ[ℝ])` joins to `1` by induction on `n` (rotating `(0, 0)` into $\mathbb{R}_{\ge 0}$ along `S³`, rotating column `0` onto $e_0$ in a $2$-plane, and reducing to `Fin n`), transported to any `[Fintype ι] [DecidableEq ι]` via `Fintype.equivFin`.
2. **Quaternionic Schur–Horn theorem**: For `Matrix.reDiag H i = (H i i).re` and `Matrix.quatHermitianOrbit μ = {U * diag(μ) * Uᴴ | U ∈ Sp(n)}`, `(‖U k i‖ ^ 2)` is doubly stochastic, giving `reDiag H ∈ convexHull ℝ (Set.range (μ ∘ ·))`; lifting real orthogonal matrices gives `reDiag '' quatHermitianOrbit μ = convexHull ℝ (Set.range (μ ∘ ·))`, alongside `(A * B).trace.re = (B * A).trace.re`, compactness, and path-connectedness.
3. **Recentering equivariant homeomorphism**: `Matrix.quatShift c B = B - (c : ℍ[ℝ]) • 1` is smooth (`ContDiff`) for the Frobenius norm, $\mathrm{Sp}(n)$-equivariant, intertwines `reDiag` with `-c`-translation, and induces `Matrix.quatHermitianOrbitRecenterHomeomorph c μ`.

**Main definitions**

- `Matrix.reDiag`: real diagonal extraction `fun i ↦ (H i i).re` on square quaternionic matrices.
- `Matrix.quatHermitianOrbit`: the $\mathrm{Sp}(\iota)$-orbit of `diagonal (fun i ↦ (μ i : ℍ[ℝ]))`.
- `Matrix.quatShift`: scalar shift `B - (c : ℍ[ℝ]) • 1` on square quaternionic matrices.
- `Matrix.quatHermitianOrbitRecenterHomeomorph`: the $\mathrm{Sp}(\iota)$-equivariant homeomorphism `↥(quatHermitianOrbit μ) ≃ₜ ↥(quatHermitianOrbit (fun i ↦ μ i - c))`.

**Main results**

- `Matrix.pathConnectedSpace_unitary_quaternion_fin`, `Matrix.pathConnectedSpace_unitary_quaternion`, `Matrix.instPathConnectedSpaceUnitaryQuaternion`: path-connectedness of `unitary (Matrix ι ι ℍ[ℝ])`.
- `Matrix.isHermitian_of_mem_quatHermitianOrbit`, `Matrix.quatHermitianOrbit_comp_perm`, `Matrix.isCompact_quatHermitianOrbit`, `Matrix.isPathConnected_quatHermitianOrbit`, `Matrix.conj_unitary_mem_quatHermitianOrbit`: basic topological and symmetry properties of quaternionic Hermitian orbits.
- `Matrix.of_norm_sq_mem_doublyStochastic_quaternion`, `Matrix.reDiag_mem_convexHull_of_mem_quatHermitianOrbit`, `Matrix.exists_mem_quatHermitianOrbit_reDiag_eq_of_mem_convexHull`, `Matrix.image_reDiag_quatHermitianOrbit`: the quaternionic Schur–Horn theorem.
- `Matrix.re_trace_mul_comm_quaternion`, `Matrix.re_trace_mul_conjTranspose_eq_sum_norm_sq`, `Matrix.sum_reDiag_eq_sum_of_mem_quatHermitianOrbit`: real-part trace identities.
- `Matrix.quatShift_conj_unitary`, `Matrix.reDiag_quatShift`, `Matrix.mem_quatHermitianOrbit_quatShift_iff`, `Matrix.contDiff_quatShift`, `Matrix.quatHermitianOrbitRecenterHomeomorph_conj_unitary`, `Matrix.reDiag_quatHermitianOrbitRecenterHomeomorph`: recentering equivariance and smoothness.
- `Matrix.exists_nondiag_mem_quatHermitianOrbit_fin_two`: concrete non-diagonal `2 × 2` witness.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Horn 1954](https://doi.org/10.2307/2372705), *Doubly Stochastic Matrices and the Diagonal of a Rotation Matrix*; [Fickus, Mixon, Poteet & Strawn 2013](https://doi.org/10.1007/s10444-013-9298-z), *Constructing all self-adjoint matrices with prescribed spectrum and diagonal*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Quaternionic Hermitian Spectral Theorem and Singular Value Decomposition

`PaperLib.LinearAlgebra.Quaternion.SingularValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/SingularValue.lean) · 10 public theorems · 1 definitions · 666 lines

Over Hamilton's division ring $\mathbb{H}$ of real quaternions, every Hermitian matrix $H \in M_n(\mathbb{H})$ ($H^* = H$) corresponds under the symplectic complex adjoint representation $\chi_n : M_n(\mathbb{H}) \hookrightarrow M_{n \sqcup n}(\mathbb{C})$ to a complex Hermitian matrix. Pulling back a complex unit eigenvector of $\chi_n(H)$ along the column coordinate equivalence $\Phi_n : \mathbb{H}^n \xrightarrow{\sim} \mathbb{C}^{n \sqcup n}$ produces a unit right eigenvector of $H$ with a real eigenvalue. Combined with the transitivity of the compact symplectic group $\mathrm{U}_n(\mathbb{H}) = \mathrm{Sp}(n)$ on the unit sphere of $\mathbb{H}^n$, induction on dimension yields full $\mathrm{Sp}(n)$ unitary diagonalization of every finite-dimensional quaternionic Hermitian matrix.

**Main declarations**

- `Matrix.IsHermitian.exists_real_eigenpair_quaternion`: every quaternionic Hermitian matrix on a nonempty finite index set admits a real eigenvalue $\mu \in \mathbb{R}$ and a unit eigenvector $v \in \mathbb{H}^n$ with $v^* v = 1$ and $H v = \mu v$.
- `Matrix.IsHermitian.exists_quatUnitary_conjTranspose_mul_mul_eq_diagonal`, `Matrix.IsHermitian.exists_quatUnitary_mul_diagonal_mul_conjTranspose`: the **quaternionic Hermitian spectral theorem** — every quaternionic Hermitian matrix $H$ is unitarily diagonalizable as $U^* H U = \mathrm{diag}(d)$ (equivalently $H = U\,\mathrm{diag}(d)\,U^*$) with $U \in \mathrm{U}_n(\mathbb{H})$ and $d : n \to \mathbb{R}$.
- `Matrix.diag_nonneg_of_conjTranspose_mul_self_quat`, `Matrix.exists_quatUnitary_conjTranspose_mul_self_eq_diagonal`: every diagonalization of a quaternionic Gram matrix $A^* A$ has nonnegative real diagonal entries, and every rectangular quaternionic matrix $A$ admits a nonnegative real unitary diagonalization of $A^* A$.
- `Matrix.exists_quatUnitary_ext_orthonormal`: every $\mathbb{H}$-orthonormal $r$-tuple in $\mathbb{H}^n$ ($r \le n$) extends to the first $r$ columns of a quaternionic unitary matrix $U \in \mathrm{U}_n(\mathbb{H})$.
- `Matrix.exists_quatSVD`: the **quaternionic singular value decomposition (QSVD)** — every rectangular matrix $A \in M_{n_1 \times n_2}(\mathbb{H})$ factors as $A = U \Sigma V^*$ with $U \in \mathrm{U}_{n_1}(\mathbb{H})$, $V \in \mathrm{U}_{n_2}(\mathbb{H})$, and nonnegative real rectangular diagonal $\Sigma \in M_{n_1 \times n_2}(\mathbb{R})$.
- `Matrix.exists_isHermitian_nondiag_quat_fin_two`, `Matrix.exists_not_isHermitian_quat_fin_two`, `Matrix.exists_nonzero_quatSVD_rect`: explicit non-vacuity and sharpness witnesses on `Fin 2` and `Fin 2 × Fin 3`.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Brenner 1951](https://doi.org/10.2140/pjm.1951.1.329), *Matrices of quaternions*; [Golub & Reinsch 1970](https://doi.org/10.1007/bf02163027), *Singular value decomposition and least squares solutions*


### Skew-Hermitian Quaternionic Spectral Diagonalization and Cartesian Normal Form

`PaperLib.LinearAlgebra.Quaternion.SkewHermitian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/SkewHermitian.lean) · 18 public theorems · 2 definitions · 569 lines

Over Hamilton's division ring $\mathbb{H}$ of real quaternions, a square matrix $S \in M_n(\mathbb{H})$ is skew-Hermitian if $S^* = -S$. Under the symplectic complex adjoint representation $\chi_n : M_n(\mathbb{H}) \hookrightarrow M_{n \sqcup n}(\mathbb{C})$, skew-Hermiticity transfers to $\chi_n(S)^* = -\chi_n(S)$, so $M = -i\,\chi_n(S)$ is complex Hermitian. Pulling back a complex unit eigenvector of $M$ along the column coordinate equivalence $\Phi_n : \mathbb{H}^n \xrightarrow{\sim} \mathbb{C}^{n \sqcup n}$ yields a unit right eigenvector $v \in \mathbb{H}^n$ of $S$ with purely imaginary right eigenvalue $\mu\mathbf{i}$ ($\mu \in \mathbb{R}$); right-multiplying $v$ by $\mathbf{j}$ when $\mu < 0$ conjugates $\mu\mathbf{i}$ to $(-\mu)\mathbf{i}$ while preserving $v^* v = 1$.

**Main declarations**

- `Matrix.diagImI`: canonical diagonal pure-imaginary quaternionic matrix $\mathrm{diag}(s_k \mathbf{i})$, with `Matrix.diagImI_def`, `Matrix.diagImI_apply`, `Matrix.conjTranspose_diagImI`, `Matrix.diagImI_zero`, `Matrix.diagImI_add`, `Matrix.diagImI_smul`, and `Matrix.diagImI_eq_diagonal_mul_imI`.
- `Matrix.IsHermitian.im_star_dotProduct_mulVec_eq_zero`, `Matrix.IsHermitian.star_dotProduct_mulVec_eq_coe_re`: quaternionic Hermitian quadratic forms $x^* H x$ have vanishing imaginary part and equal their real part.
- `Matrix.re_star_dotProduct_mulVec_eq_zero_of_conjTranspose_eq_neg`, `Matrix.im_star_dotProduct_mulVec_eq_self_of_conjTranspose_eq_neg`, `Matrix.conjTranspose_mul_mul_eq_neg_of_conjTranspose_eq_neg`: quaternionic skew-Hermitian quadratic forms $x^* S x$ are purely imaginary, and skew-Hermiticity is preserved by congruence $U^* S U$.
- `Matrix.exists_nonneg_imI_eigenpair_of_conjTranspose_eq_neg`: every skew-Hermitian matrix $S \in M_n(\mathbb{H})$ on a nonempty finite index set admits a real scalar $s \ge 0$ and a unit vector $v \in \mathbb{H}^n$ with $v^* v = 1$ and $S v = v (s \mathbf{i})$.
- `Matrix.exists_quatUnitary_conjTranspose_mul_mul_eq_diagImI`, `Matrix.exists_quatUnitary_mul_diagImI_mul_conjTranspose`: Zhang's skew-Hermitian spectral theorem in conjugation form $U^* S U = \mathrm{diag}(s \mathbf{i})$ and factorization form $S = U\,\mathrm{diag}(s \mathbf{i})\,U^*$ with $U \in \mathrm{U}_n(\mathbb{H})$ and $s \ge 0$.
- `Matrix.exists_quatUnitary_hermitian_add_diagImI`: Cartesian unitary normal form $U^* A U = H + \mathrm{diag}(s \mathbf{i})$ with $H$ Hermitian and $s \ge 0$ for every square quaternionic matrix $A \in M_n(\mathbb{H})$.
- `Matrix.exists_skewHermitian_nondiag_quat_fin_two`, `Matrix.exists_not_skewHermitian_quat_fin_two`: concrete non-vacuity and sharpness witnesses on `Fin 2`.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*; [Wiegmann 1955](https://doi.org/10.4153/cjm-1955-024-x), *Some Theorems on Matrices with Real Quaternion Elements*


### Real and Complex Representations, Pseudoinverses, CUR, and Ben-Israel for Split Quaternions

`PaperLib.LinearAlgebra.Quaternion.SplitRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/SplitRepresentation.lean) · 157 public theorems · 21 definitions · 1,460 lines

This module develops matrix linear algebra over Cockle's split quaternion algebra `SplitQuaternion R = ℍ[R, -1, 0, 1]` inside `namespace SplitQuaternion` and `namespace Matrix`:

1. **`i`-conjugate transpose and Euclidean Frobenius norm** (`Matrix.conjITranspose`, `Matrix.splitQuatFrobNormSq`, `Matrix.splitQuatFrobNorm`): the anti-multiplicative involution `A.conjITranspose = A.transpose.map SplitQuaternion.conjI` and the positive-definite Euclidean Frobenius norm over `ℝ`, linked via `splitQuatFrobNormSq A = ((A * A.conjITranspose).trace).re`.
2. **Block `4m × 4n` real representation** (`Matrix.splitQuatToReal`, `Matrix.realToSplitQuat`, `Matrix.splitQuatToRealLinearMap`, `Matrix.splitQuatToRealAlgHom`): faithful `R`-linear and multiplicative embedding of `Matrix m n (SplitQuaternion R)` into `Matrix (Fin 4 × m) (Fin 4 × n) R` extending `SplitQuaternion.toRealMatrix4`, intertwining `conjITranspose` with `ᵀ`, intertwining quaternion conjugate transpose `ᴴ` with signature conjugation via `Matrix.splitSignatureMatrix`, characterized by commutation with the orthogonal right-multiplication symmetry matrices `Matrix.splitRightMulI` and `Matrix.splitRightMulJ`, with trace, `Fin 1` determinant, submatrix, and Frobenius scaling identities.
3. **Block `2m × 2n` complex representation** (`SplitQuaternion.cFst`, `SplitQuaternion.cSnd`, `Matrix.splitQuatToComplex`, `Matrix.complexToSplitQuat`, `Matrix.splitQuatToComplexLinearMap`, `Matrix.splitQuatToComplexAlgHom`): faithful `ℝ`-linear and multiplicative embedding into `Matrix (m ⊕ m) (n ⊕ n) ℂ` intertwining `conjITranspose` with `ᴴ`, with explicit left inverse, range characterization, trace, and `Fin 1` determinant formulas.
4. **Split-quaternion `i`-Moore–Penrose pseudoinverse, CUR approximation, and Ben-Israel–Cohen iteration** (`Matrix.IsSplitQuatMoorePenrose`, `Matrix.splitQuatPinv`, `Matrix.splitQuatCurApprox`, `Matrix.splitQuatCurCore`, `Matrix.splitQuatBenIsraelIter`): existence and uniqueness of the `i`-Moore–Penrose pseudoinverse over `ℝ` via orthogonal-symmetry invariance of `Matrix.pinv`, exact rank-preserving CUR recovery for both `splitQuatCurApprox` and `splitQuatCurCore`, quadratic convergence of `splitQuatBenIsraelIter` under `0 < α` and `α * ‖splitQuatToReal A‖ ^ 2 < 2`, and concrete positive and negative witnesses.

**Main declarations**

- `Matrix.conjITranspose`, `Matrix.splitQuatFrobNormSq`, `Matrix.splitQuatFrobNorm`, `Matrix.splitQuatFrobNormSq_eq_trace_re`.
- `Matrix.splitQuatToReal`, `Matrix.realToSplitQuat`, `Matrix.splitQuatToRealLinearMap`, `Matrix.splitQuatToRealAlgHom`, `Matrix.splitSignatureMatrix`, `Matrix.splitRightMulI`, `Matrix.splitRightMulJ`, `Matrix.splitQuatToReal_conjITranspose`, `Matrix.splitQuatToReal_conjTranspose`, `Matrix.mem_range_splitQuatToReal_iff`, `Matrix.trace_splitQuatToReal`, `Matrix.det_splitQuatToReal_fin_one`, `Matrix.sum_sq_splitQuatToReal`.
- `SplitQuaternion.cFst`, `SplitQuaternion.cSnd`, `Matrix.splitQuatToComplex`, `Matrix.complexToSplitQuat`, `Matrix.splitQuatToComplexLinearMap`, `Matrix.splitQuatToComplexAlgHom`, `Matrix.splitQuatToComplex_conjITranspose`, `Matrix.mem_range_splitQuatToComplex_iff`, `Matrix.trace_splitQuatToComplex`, `Matrix.det_splitQuatToComplex_fin_one`.
- `Matrix.IsSplitQuatMoorePenrose`, `Matrix.isSplitQuatMoorePenrose_iff_real`, `Matrix.splitQuatPinv`, `Matrix.splitQuatToReal_splitQuatPinv`, `Matrix.isSplitQuatMoorePenrose_splitQuatPinv`, `Matrix.eq_splitQuatPinv_iff`, `Matrix.IsUnit.splitQuatPinv_eq_inv`.
- `Matrix.splitQuatCurApprox`, `Matrix.splitQuatCurCore`, `Matrix.splitQuatToReal_splitQuatCurApprox`, `Matrix.splitQuatCurApprox_eq_self_of_rank_eq`, `Matrix.splitQuatCurCore_mul_eq_self_of_rank_eq`.
- `Matrix.splitQuatBenIsraelIter`, `Matrix.splitQuatToReal_splitQuatBenIsraelIter`, `Matrix.tendsto_splitQuatBenIsraelIter_pinv`, `Matrix.tendsto_splitQuatFrobNorm_splitQuatBenIsraelIter_sub_pinv`.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Alagöz, Oral & Yüce 2012](https://doi.org/10.18514/mmn.2012.364), *Split quaternion matrices*; [Erdoğdu & Özdemir 2013](https://doi.org/10.1007/s00006-013-0391-7), *On Eigenvalues of Split Quaternion Matrices*; [Penrose 1955](https://doi.org/10.1017/s0305004100030401), *A generalized inverse for matrices*


### The Study and Dieudonné Determinants of Quaternionic Matrices

`PaperLib.LinearAlgebra.Quaternion.StudyDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/StudyDeterminant.lean) · 63 public theorems · 9 definitions · 1,005 lines

For any finite index type `n` and square quaternionic matrix `Q : Matrix n n ℍ[ℝ]`, the **Study determinant** is `Q.studyDet := (Q.quatToComplex.det).re` and the **quaternionic Dieudonné determinant** is `Q.quatDieudonneDet := Real.sqrt Q.studyDet`. Symplectic reality `Q.quatToComplex * Matrix.J n ℂ = Matrix.J n ℂ * Q.quatToComplex.map star` forces `Q.quatToComplex.det` to be purely real, yielding multiplicativity, conjugate-transpose invariance, reindexing invariance, block-triangular factorization, Aitken's Schur-complement formula, and **Study's nonnegativity theorem** `0 ≤ Q.studyDet` by inductive `2 × 2` block elimination without Pfaffians, all unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Matrix.studyDet`: the Study determinant `(Q.quatToComplex.det).re` of a square quaternionic matrix `Q : Matrix n n ℍ[ℝ]`.
- `Matrix.quatDieudonneDet`: the quaternionic Dieudonné determinant `Real.sqrt Q.studyDet`.
- `Matrix.quatColLeftMulLinearMap`, `Matrix.quatRowRightMulLinearMap`: the `ℝ`-linear left column-multiplication and right row-multiplication endomorphisms of `n → ℍ[ℝ]`.
- `Matrix.crossSkew3`, `Matrix.diagPlusSkew4`: the `3 × 3` skew-symmetric cross-product matrix and the `4 × 4` diagonal-plus-skew block matrix over any commutative ring `R`.

**Main results**

- `Matrix.im_det_quatToComplex_eq_zero`, `Matrix.det_quatToComplex_eq_studyDet`: exact reality of `Q.quatToComplex.det`.
- `Matrix.studyDet_one`, `Matrix.studyDet_zero`, `Matrix.studyDet_mul`, `Matrix.studyDet_conjTranspose`, `Matrix.studyDet_reindex`, `Matrix.studyDet_submatrix_equiv`, `Matrix.studyDet_fromBlocks_zero₂₁`, `Matrix.studyDet_fromBlocks_zero₁₂`, `Matrix.studyDet_fromBlocks_of_invertible₁₁`, `Matrix.studyDet_fromBlocks_of_isUnit₁₁`, `Matrix.studyDet_diagonal`, `Matrix.studyDet_smul_one`, `Matrix.studyDet_nonneg`: algebraic, block-triangular, Aitken Schur-complement, and diagonal formulas together with Study's nonnegativity theorem `0 ≤ Q.studyDet`.
- `Matrix.quatDieudonneDet_nonneg`, `Matrix.sq_quatDieudonneDet`, `Matrix.quatDieudonneDet_mul`, `Matrix.quatDieudonneDet_conjTranspose`, `Matrix.quatDieudonneDet_diagonal`: algebraic laws for the quaternionic Dieudonné determinant.
- `Matrix.isUnit_iff_studyDet_ne_zero`, `Matrix.isUnit_iff_studyDet_pos`, `Matrix.isUnit_iff_quatDieudonneDet_pos`, `Matrix.exists_mul_eq_one_iff_isUnit_quaternion`, `Matrix.exists_eq_one_mul_iff_isUnit_quaternion`, `Matrix.mul_eq_one_comm_quaternion`, `Matrix.studyDet_eq_one_of_mem_unitary`, `Matrix.quatDieudonneDet_eq_one_of_mem_unitary`, `Matrix.quatToComplex_mem_specialUnitaryGroup`: invertibility, Dedekind finiteness, and unimodularity of quaternionic unitary matrices.
- `Matrix.det_quatToReal_eq_sq_studyDet`, `Matrix.det_quatColLeftMulLinearMap`, `Matrix.det_quatRowRightMulLinearMap`, `Matrix.exists_studyDet_transpose_ne`: Aslaksen's real determinant identities and `2 × 2` transpose non-invariance.
- `Matrix.transpose_crossSkew3`, `Matrix.crossSkew3_mulVec`, `Matrix.det_diagPlusSkew4`: basic cross-product matrix identities and the `4 × 4` diagonal-plus-skew Pfaffian determinant formula.

**Sources**: [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Aslaksen 1996](https://doi.org/10.1007/bf03024312), *Quaternionic determinants*; [Dieudonné 1943](https://doi.org/10.24033/bsmf.1345), *Les déterminants sur un corps non commutatif*; [Zhang 1997](https://doi.org/10.1016/0024-3795(95)00543-9), *Quaternions and matrices of quaternions*


### Quaternionic Gram--Schmidt Retraction and Symplectic Sphere Bundles

`PaperLib.LinearAlgebra.Quaternion.SymplecticFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quaternion/SymplecticFibration.lean) · 7 public theorems · 16 definitions · 668 lines

This module establishes two topological building blocks for the compact symplectic groups $\mathrm{Sp}(d) = \{U \in M_d(\mathbb{H}) \mid U^* U = I_d = U U^*\}$ over the real division algebra $\mathbb{H} = \mathbb{H}[\mathbb{R}]$ under standard Lean axioms:

1. **Continuous right Gram--Schmidt retraction**: orthonormalizing the columns of an invertible quaternionic matrix $G \in M_d(\mathbb{H})^{\times}$ with respect to the right-linear Hermitian inner product $\langle u, v \rangle = u^* v$ defines a continuous retraction `Matrix.quatGramSchmidtRetract` onto `unitary (Matrix (Fin d) (Fin d) ℍ[ℝ])`.
2. **Symplectic sphere evaluation fibration**: for every $k \ge 1$, evaluating $G \in \mathrm{Sp}(k + 1)$ at the first standard basis vector $e_0 \in S^{4k + 3} \subseteq \mathbb{H}^{k + 1}$ yields a locally trivial fiber bundle (hence a Serre fibration) with fiber isomorphic to $\mathrm{Sp}(k)$ via the corner block stabilization homomorphism `Matrix.quatUnitaryBlockSuccHom`. Because $\pi_4(S^{4k + 3}) = 0$ for $k \ge 1$, the induced homomorphism on $\pi_3$ is injective.

**Main declarations**

- `Matrix.quatGramSchmidtRetract`: continuous right Gram--Schmidt retraction from invertible $d \times d$ quaternionic matrices onto `unitary (Matrix (Fin d) (Fin d) ℍ[ℝ])`, with `Matrix.continuous_quatGramSchmidtRetract`, `Matrix.quatGramSchmidtRetract_of_mem_unitary`, and `Matrix.quatGramSchmidtRetract_one`.
- `Matrix.quatUnitaryBlockSuccHom`: corner block stabilization homomorphism $\mathrm{Sp}(k) \to \mathrm{Sp}(k + 1)$, $B \mapsto \mathrm{diag}(1, B)$, with `Matrix.continuous_quatUnitaryBlockSuccHom` and `Matrix.injective_homotopyGroupMap_quatUnitaryBlockSuccHom`.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Rodman 2014](https://doi.org/10.23943/princeton/9780691161853.001.0001), *Topics in Quaternion Linear Algebra*; [Wood 1985](https://doi.org/10.1112/blms/17.2.137), *Quaternionic Eigenvalues*; [Baker 1999](https://doi.org/10.1016/s0024-3795(98)10181-7), *Right eigenvalues for quaternionic matrices: A topological approach*


