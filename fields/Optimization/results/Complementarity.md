# Complementarity

Area `PaperLib.Optimization.Complementarity` of DeepMind's PaperLib: 31 modules, 1,347 public theorems, 237 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineMPEC` | 2 | CQ-Free Scholtes Relaxation Convergence for Affine MPECs |
| `Basic` | 23 | Nonlinear and Linear Complementarity Problems |
| `BasisExistence` | 12 | Minimal-Support Independence, Basis Extension, and Nonsingular Basic Solutions |
| `ColumnAdequate` | 34 | Column Sufficient Matrices, Column Adequate Matrices, and Ingleton's w-Uniqueness Theorem |
| `ColumnCompetent` | 79 | Column Competent Matrices, Structured Tensors, and Tensor Complementarity |
| `ColumnRepresentative` | 49 | Column Representative Matrices and Extended Horizontal Linear Complementarity |
| `ComplementaryBasis` | 64 | LCP Basis Matrices, Complementary Bases, and Basic Pairs |
| `Copositive` | 91 | Copositive, Monotone, P-Map, and d-Regular Nonlinear Complementarity Problems |
| `ErrorBound` | 37 | Mangasarian–Ren Global Error Bounds for `R₀` Linear Complementarity Problems |
| `ErrorBoundExt` | 25 | P-Matrix Coercivity Constants and Linear Complementarity Solution Norm Bounds |
| `ExtendedHLCPFiniteness` | 3 | Finiteness Characterization of EHLCP via the Column `ND`-`W` Property |
| `ExtendedHLCPSolvability` | 6 | Global Unique Solvability Characterization of Column `W` for EHLCP |
| `FischerBurmeister` | 61 | Cone Complementarity, Fischer–Burmeister Merit Functions, and Natural Residuals |
| `KuhnLowen` | 49 | Horizontal Linear Complementarity: Piecewise-Linear Maps, Kuhn–Löwen, and LH* |
| `LPNewton` | 27 | Local Quadratic Convergence of the LP-Newton Method |
| `MPEC` | 46 | Mathematical Programs with Equilibrium Constraints (MPEC) |
| `MatrixClasses` | 34 | Complementarity Matrix Classes: N₀, P*, and Almost Copositive Matrices |
| `MixedP` | 56 | Horizontal Linear Complementarity: W-Property, Mixed-P, and Mixed-P₀ Matrices |
| `MonotoneLCP` | 36 | Monotone Linear Complementarity Problems, Central Paths, and Principal Pivoting |
| `OrthantKKT` | 59 | Orthant-Constrained Fritz John / KKT Optimality and Self-Dual NCP Recovery |
| `ParetoEigenvalue` | 43 | Pareto Eigenvalue Complementarity and Supportwise Decomposition |
| `ParetoStability` | 32 | Pareto Eigenvalue Gauge Symmetries and Baillon–Seeger Supportwise Stability |
| `PositivelyBounded` | 25 | Positively Bounded Principal Minors, Gale–Nikaido, Cottle, and Berman–Plemmons |
| `Q0Matrix` | 43 | Solvable Cones, Q₀-Matrices, and Polyhedral Monotone Solution Sets |
| `QMatrix` | 67 | Q-Matrices, R₀-Matrices, and Complementary Cone Arrangements |
| `ScholtesRelaxation` | 68 | Positive-Linear Independence, MPECs, and Scholtes Global Relaxation |
| `ScholtesRelaxationExt` | 5 | Scholtes Global Relaxation Convergence under MPEC-MFCQ |
| `SmoothedFischerBurmeister` | 81 | Smoothed Fischer–Burmeister Complementarity Functions and Merit Functionals |
| `SufficientMatrix` | 38 | Sufficient Matrices, Matrix Hierarchy, and Convexity of LCP Solution Sets |
| `Tensor` | 123 | Tensor Complementarity Problems, Structured Tensors, and Global Error Bounds |
| `TensorSymmetrization` | 29 | Tensor-Matrix Contraction, Partial Symmetrization, and Jacobian Calculus |

### CQ-Free Scholtes Relaxation Convergence for Affine MPECs

`PaperLib.Optimization.Complementarity.AffineMPEC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/AffineMPEC.lean) · 2 public theorems · 2 definitions · 623 lines

Constraint-qualification-free convergence of the Scholtes global relaxation for affine mathematical programs with equilibrium constraints (MPECs) via finitely generated closed cones:

1. **Affine Scholtes KKT convergence (`Optimization.MPEC.isCStationary_of_scholtes_affine`)**: any convergent sequence of exact KKT points of `P.scholtesRelaxation (τ k)` (`τ k → 0+`) for an affine MPEC on a finite-dimensional real normed space converges to a feasible Clarke-stationary point without requiring `HasMPECMFCQ`.
2. **Concrete witness failing `HasMPECMFCQ`**: `exists_scholtes_affine_not_hasMPECMFCQ_fin2` exhibiting an affine MPEC on `EuclideanSpace ℝ (Fin 2)` that fails `HasMPECMFCQ` at the origin yet admits an exact Scholtes KKT sequence converging to Clarke stationarity.

**Public declarations** (extracted from source; the module docstring lists none)

`isCStationary_of_scholtes_affine`, `exists_scholtes_affine_not_hasMPECMFCQ_fin2`

**Literature-linked results**

- *theorem, close match* — Constraint-qualification-free convergence of exact KKT sequences of Scholtes's global relaxation on affine MPECs to Clarke-stationary points (`isCStationary_of_scholtes_affine`), plus a planar witness failing `HasMPECMFCQ`. (2 declarations; Scholtes 2001; Hoheisel, Kanzow & Schwartz 2013; Scheel & Scholtes 2000)

**Sources**: [Luo, Pang & Ralph 1996](https://doi.org/10.1017/cbo9780511983658), *Mathematical Programs with Equilibrium Constraints*; [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Scholtes 2001](https://doi.org/10.1137/s1052623499361233), *Convergence Properties of a Regularization Scheme for Mathematical Programs with Complementarity Constraints*; [Hoheisel, Kanzow & Schwartz 2013](https://doi.org/10.1007/s10107-011-0488-5), *Theoretical and numerical comparison of relaxation methods for mathematical programs with complementarity constraints*; [Scheel & Scholtes 2000](https://doi.org/10.1287/moor.25.1.1.15213), *Mathematical Programs with Complementarity Constraints: Stationarity, Optimality, and Sensitivity*


### Nonlinear and Linear Complementarity Problems

`PaperLib.Optimization.Complementarity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/Basic.lean) · 23 public theorems · 2 definitions · 519 lines

This module develops the theory of Nonlinear Complementarity Problems (`Complementarity.IsNCPSolution`) and Linear Complementarity Problems (`Complementarity.IsLCPSolution`) over finite-dimensional real vectors, uniting projected fixed-point reformulations, Stampacchia variational inequalities, diagonal scaling invariance, P-matrix uniqueness, and Banach contraction existence:

1. **Nonlinear and linear complementarity solutions**: `Complementarity.IsNCPSolution`, `Complementarity.isNCPSolution_def`, `Complementarity.isNCPSolution_iff`, dot-product characterization `Complementarity.isNCPSolution_iff_dotProduct_eq_zero`, and the affine specialization `Complementarity.IsLCPSolution`, `Complementarity.isLCPSolution_def`, `Complementarity.isLCPSolution_iff`, `Complementarity.isLCPSolution_iff_dotProduct_eq_zero`.
2. **Projected fixed-point, variational inequality, and diagonal scaling equivalences**: componentwise projection reformulations `Complementarity.isNCPSolution_iff_max_eq` (with positive coordinate steps `η : ι → ℝ`) and `Complementarity.isNCPSolution_iff_max_smul_eq`, equivalence with `GameTheory.IsVariationalInequalitySol` on the nonnegative orthant (`Complementarity.isNCPSolution_iff_isVariationalInequalitySol`), and positive left/right diagonal scaling invariances (`Complementarity.isLCPSolution_left_diag_scale_iff`, `Complementarity.isLCPSolution_right_diag_scale_iff`, `Complementarity.isLCPSolution_right_diag_inv_scale_iff`).
3. **P-matrix uniqueness and contraction existence theorems**: Samelson–Thrall–Wesler uniqueness of `LCP(M, q)` for P-matrices (`Complementarity.eq_of_isLCPSolution_of_isPMatrix` and `Complementarity.subsingleton_isLCPSolution_of_isPMatrix`), global Banach contraction unique solvability of `NCP(f)` under Lipschitz subtraction maps (`Complementarity.existsUnique_isNCPSolution_of_lipschitzWith_sub`) and Fréchet derivative bounds (`Complementarity.existsUnique_isNCPSolution_of_norm_sub_fderiv_le`), and Euclidean `ℓ₂` operator-norm unique solvability of `LCP(M, q)` when `‖1 - M‖ < 1` (`Complementarity.existsUnique_isLCPSolution_of_l2_opNorm_sub_lt_one`).
4. **Nontrivial witnesses**: an explicit `Fin 2` `IsLCPSolution` witness exhibiting both active and inactive coordinates, a negative positive-diagonal non-P-matrix witness `Matrix.of ![![1, 1], ![1, 1]]` with `q = ![-1, -1]` possessing distinct solutions `![1, 0]` and `![0, 1]`, and the swap matrix `Matrix.of ![![0, 1], ![1, 0]]` with `q = ![0, 0]` also admitting distinct solutions `![1, 0]` and `![0, 1]`.

**Main declarations**

- `Complementarity.IsNCPSolution`, `Complementarity.isNCPSolution_def`, `Complementarity.isNCPSolution_iff`, `Complementarity.IsNCPSolution.nonneg`, `Complementarity.IsNCPSolution.map_nonneg`, `Complementarity.IsNCPSolution.mul_eq_zero`, `Complementarity.isNCPSolution_iff_dotProduct_eq_zero`.
- `Complementarity.IsLCPSolution`, `Complementarity.isLCPSolution_def`, `Complementarity.isLCPSolution_iff`, `Complementarity.isLCPSolution_iff_dotProduct_eq_zero`.
- `Complementarity.isNCPSolution_iff_max_eq`, `Complementarity.isNCPSolution_iff_max_smul_eq`, `Complementarity.isNCPSolution_iff_isVariationalInequalitySol`, `Complementarity.isLCPSolution_left_diag_scale_iff`, `Complementarity.isLCPSolution_right_diag_scale_iff`, `Complementarity.isLCPSolution_right_diag_inv_scale_iff`.
- `Complementarity.eq_of_isLCPSolution_of_isPMatrix`, `Complementarity.subsingleton_isLCPSolution_of_isPMatrix`, `Complementarity.existsUnique_isNCPSolution_of_lipschitzWith_sub`, `Complementarity.existsUnique_isNCPSolution_of_norm_sub_fderiv_le`, `Complementarity.existsUnique_isLCPSolution_of_l2_opNorm_sub_lt_one`.
- `Complementarity.exists_isLCPSolution_active_inactive_fin_two`, `Complementarity.exists_ne_isLCPSolution_not_isPMatrix_fin_two`, `Complementarity.exists_ne_isLCPSolution_swap_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of `IsNCPSolution` with componentwise projection fixed points and orthant Stampacchia variational inequalities, positive left/right diagonal scaling invariance, Samelson–Thrall–Wesler `P`-matrix LCP uniqueness, and Banach contraction NCP existence/uniqueness. (23 declarations; Cottle, Pang & Stone 2009; Karamardian 1972; Berman & Plemmons 1994)

**Sources**: [Kinderlehrer & Stampacchia 2000](https://doi.org/10.1137/1.9780898719451), *An Introduction to Variational Inequalities and Their Applications*; [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Karamardian 1972](https://doi.org/10.1007/bf01584538), *The complementarity problem*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*


### Minimal-Support Independence, Basis Extension, and Nonsingular Basic Solutions

`PaperLib.Optimization.Complementarity.BasisExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/BasisExistence.lean) · 12 public theorems · 1 definitions · 868 lines

For a finite index type `ι`, this module proves existence of nonsingular complementary basic solutions for solvable column-sufficient LCPs and feasible row-sufficient or sufficient LCPs:

1. **Minimal-support linear independence**: the complementary positive-support subset `Complementarity.posSupportPair` and linear independence of the basis-matrix columns indexed by a minimal-support solution (`Complementarity.linearIndependent_cols_of_minimal_support`).
2. **Column-sufficiency basis extension and existence**: extending any complementary subset with linearly independent columns in `lcpBasisMatrix M` to a nonsingular complementary basis (`Complementarity.exists_nonsingular_complementaryBasis_of_linearIndependent`), existence of a nonsingular complementary basic solution for solvable column-sufficient LCPs (`Complementarity.exists_nonsingular_basic_isLCPSolution_of_isColSufficient`), solvability of feasible row-sufficient LCPs via quadratic attainment and KKT necessity (`Complementarity.exists_isLCPSolution_of_feasible_of_isRowSufficient`), and the sufficient corollary (`Complementarity.exists_nonsingular_basic_isLCPSolution_of_feasible_of_isSufficient`).
3. **Concrete `Fin 2` witnesses**: degenerate minimal-support reduction and basis extension for `![![1, 0], ![0, 0]]`, and a feasible yet unsolvable column-sufficient LCP on `![![1, 0], ![1, 0]]`.

**Main declarations**

- `Complementarity.posSupportPair`, `Complementarity.posSupportPair_def`, `Complementarity.mem_posSupportPair_iff`, `Complementarity.mem_posSupportPair_inl`, `Complementarity.mem_posSupportPair_inr`, `Complementarity.isComplementarySubset_posSupportPair_of_isLCPSolution`.
- `Complementarity.linearIndependent_cols_of_minimal_support`, `Complementarity.exists_nonsingular_complementaryBasis_of_linearIndependent`, `Complementarity.exists_nonsingular_basic_isLCPSolution_of_isColSufficient`, `Complementarity.exists_isLCPSolution_of_feasible_of_isRowSufficient`, `Complementarity.exists_nonsingular_basic_isLCPSolution_of_feasible_of_isSufficient`.
- `Complementarity.exists_degenerate_minimal_support_extension_witness_fin_two`, `Complementarity.exists_feasible_unsolvable_isColSufficient_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Linear independence of `lcpBasisMatrix` columns on minimal-support LCP solutions, nonsingular complementary-basis extension under column sufficiency, quadratic-KKT solvability of feasible row-sufficient LCPs, and nonsingular basic solution existence for sufficient LCPs. (12 declarations; Cottle, Pang & Stone 2009; Cottle, Pang & Venkateswaran 1989)

**Sources**: [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Cottle, Pang & Venkateswaran 1989](https://doi.org/10.1016/0024-3795(89)90463-1), *Sufficient matrices and the linear complementarity problem*


### Column Sufficient Matrices, Column Adequate Matrices, and Ingleton's w-Uniqueness Theorem

`PaperLib.Optimization.Complementarity.ColumnAdequate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ColumnAdequate.lean) · 34 public theorems · 6 definitions · 660 lines

This module develops the linear complementarity theory of column sufficient matrices (`Matrix.IsColSufficient`), column adequate matrices (`Matrix.IsColAdequate`), and `w`-uniqueness of linear complementarity solutions (`Complementarity.HasWUniqueLCPSolution`) over finite index types:

1. **Definitions and sign-reversal hierarchy**: `Matrix.IsColSufficient`, `Matrix.IsColAdequate`, the inclusions `Matrix.IsPMatrix.isColAdequate`, `Matrix.IsColAdequate.isColSufficient`, `Matrix.IsPMatrix.isColSufficient`, and the nonzero coordinate nonnegativity property `Matrix.IsColSufficient.exists_mul_mulVec_nonneg`.
2. **Closure properties and bordered zero-row block characterization**: invariance under injective principal submatrices (`Matrix.IsColSufficient.submatrix_injective`, `Matrix.IsColAdequate.submatrix_injective`) and simultaneous permutations (`Matrix.isColSufficient_submatrix_equiv_iff`, `Matrix.isColAdequate_submatrix_equiv_iff`), simultaneous diagonal scalings `diagonal p * M * diagonal q` with `0 < p i * q i` (`Matrix.isColAdequate_diagonal_mul_diagonal_iff`, `Matrix.isColSufficient_diagonal_mul_diagonal_iff`), and the bordered zero-row block characterization `(fromBlocks M B 0 0).IsColAdequate ↔ M.IsColAdequate ∧ B = 0` (`Matrix.isColAdequate_fromBlocks_zero_iff`).
3. **Unique zero solution for strictly positive data and Ingleton's theorem**: `w`-uniqueness of `LCP(M, q)` (`Complementarity.HasWUniqueLCPSolution`), unique solvability by `z = 0` when `M` is column sufficient and `0 < q i` (`Complementarity.eq_zero_of_isLCPSolution_of_isColSufficient_of_pos`, `Complementarity.existsUnique_isLCPSolution_of_isColSufficient_of_pos`), and Ingleton's (1966,
1970. characterization `M.IsColAdequate ↔ ∀ q, Complementarity.HasWUniqueLCPSolution M q` (`Matrix.isColAdequate_iff_forall_hasWUniqueLCPSolution`).
4. **Two-dimensional separation witnesses**: `Matrix.colAdequateNonPMatrix` (`![![1, -1], ![-1, 1]]`, symmetric positive semidefinite and column adequate yet not a P-matrix) and `Matrix.colSufficientNonAdequateMatrix` (`![![0, -1], ![1, 1]]`, column sufficient yet neither column adequate nor `w`-unique at `q = 0`).

**Main declarations**

- `Matrix.IsColSufficient`, `Matrix.isColSufficient_def`, `Matrix.isColSufficient_iff`, `Matrix.IsColAdequate`, `Matrix.isColAdequate_def`, `Matrix.isColAdequate_iff`.
- `Matrix.IsColAdequate.isColSufficient`, `Matrix.IsPMatrix.isColAdequate`, `Matrix.IsPMatrix.isColSufficient`, `Matrix.IsColSufficient.exists_mul_mulVec_nonneg`.
- `Matrix.IsColSufficient.submatrix_injective`, `Matrix.IsColAdequate.submatrix_injective`, `Matrix.IsColSufficient.submatrix_equiv`, `Matrix.IsColAdequate.submatrix_equiv`, `Matrix.isColSufficient_submatrix_equiv_iff`, `Matrix.isColAdequate_submatrix_equiv_iff`, `Matrix.isColAdequate_diagonal_mul_diagonal_iff`, `Matrix.isColSufficient_diagonal_mul_diagonal_iff`, `Matrix.isColAdequate_fromBlocks_zero_iff`.
- `Complementarity.HasWUniqueLCPSolution`, `Complementarity.hasWUniqueLCPSolution_def`, `Complementarity.hasWUniqueLCPSolution_iff`, `Complementarity.hasWUniqueLCPSolution_iff_mulVec_eq`, `Complementarity.eq_zero_of_isLCPSolution_of_isColSufficient_of_pos`, `Complementarity.existsUnique_isLCPSolution_of_isColSufficient_of_pos`.
- `Matrix.isColAdequate_iff_forall_hasWUniqueLCPSolution`.
- `Matrix.colAdequateNonPMatrix`, `Matrix.isSymm_colAdequateNonPMatrix`, `Matrix.posSemidef_colAdequateNonPMatrix`, `Matrix.isColAdequate_colAdequateNonPMatrix`, `Matrix.not_isPMatrix_colAdequateNonPMatrix`, `Matrix.colSufficientNonAdequateMatrix`, `Matrix.isColSufficient_colSufficientNonAdequateMatrix`, `Matrix.not_isColAdequate_colSufficientNonAdequateMatrix`, `Matrix.not_hasWUniqueLCPSolution_colSufficientNonAdequateMatrix_zero`.

**Literature-linked results**

- *theorem, exact match* — Hierarchy `IsPMatrix → IsColAdequate → IsColSufficient`, closure under principal submatrices, permutations, and congruent positive-product diagonal scalings, bordered zero-row block characterization, and Ingleton's theorem (`M.IsColAdequate ↔ ∀ q, HasWUniqueLCPSolution M q`). (34 declarations; Cottle, Pang & Stone 2009; Ingleton 1966; Cottle, Pang & Venkateswaran 1989)

**Sources**: [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Ingleton 1966](https://doi.org/10.1112/plms/s3-16.1.519), *A Problem in Linear Inequalities*; [Cottle, Pang & Venkateswaran 1989](https://doi.org/10.1016/0024-3795(89)90463-1), *Sufficient matrices and the linear complementarity problem*


### Column Competent Matrices, Structured Tensors, and Tensor Complementarity

`PaperLib.Optimization.Complementarity.ColumnCompetent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ColumnCompetent.lean) · 79 public theorems · 24 definitions · 1,420 lines

This module develops the theory of column competent matrices (`Matrix.IsColumnCompetent`), Xu's (1999) local `w`-uniqueness and finiteness characterization for linear complementarity problems, structured tensor classes for tensor complementarity problems (`CubicTensor.IsTCPSolution`, `CubicTensor.IsColumnCompetent`, `CubicTensor.IsColumnAdequate`, `CubicTensor.IsNondegenerate`, `CubicTensor.IsRTensor`, `CubicTensor.IsR0Tensor`, `CubicTensor.IsRowDiagonal`), Shao–You's (2016) row-diagonal factorization, and invariance, inheritance, and local `ω`-uniqueness theorems for column competent tensors.

**Main declarations**

- **Column competent matrices and Xu's theorem**: `Matrix.IsColumnCompetent`, `Complementarity.IsWSolution`, `Complementarity.wSolutionSet`, `Complementarity.IsLocallyWUnique`, `Matrix.IsColumnCompetent.submatrix`, `Matrix.isColumnCompetent_fromBlocks_zero_left`, `Matrix.IsColumnCompetent.finite_wSolutionSet`, `Complementarity.isLocallyWUnique_of_finite_wSolutionSet`, `Matrix.isColumnCompetent_of_forall_isLocallyWUnique`, `Matrix.isColumnCompetent_tfae`.
- **Tensor complementarity problems and structured tensor classes**: `CubicTensor.IsTCPSolution`, `CubicTensor.tcpFeasibleSet`, `CubicTensor.tcpSolutionSet`, `CubicTensor.IsOmegaSolution`, `CubicTensor.omegaSolutionSet`, `CubicTensor.IsLocallyOmegaUnique`, `CubicTensor.IsColumnCompetent`, `CubicTensor.IsColumnAdequate`, `CubicTensor.IsNondegenerate`, `CubicTensor.IsRTensor`, `CubicTensor.IsR0Tensor`, `CubicTensor.majorizationMatrix`, `CubicTensor.IsRowDiagonal`, `CubicTensor.leftMatrixMul`, `CubicTensor.rightMatrixMul`, `CubicTensor.isRowDiagonal_iff_eq_leftMatrixMul_identity`.
- **Structural and local `ω`-uniqueness properties of column competent tensors**: `CubicTensor.IsColumnCompetent.principalSubtensor`, `CubicTensor.IsColumnCompetent.isPrincipalSubtensor`, `CubicTensor.isColumnCompetent_leftMatrixMul_rightMatrixMul_diagonal_iff`, `CubicTensor.IsColumnCompetent.diagonal_conj`, `CubicTensor.isColumnCompetent_perm_iff`, `CubicTensor.IsColumnAdequate.isColumnCompetent`, `CubicTensor.IsColumnCompetent.isColumnAdequate_of_isPosSemidef`, `CubicTensor.isColumnCompetent_iff_kerHadamardContract_eq_kerVecContract`, `CubicTensor.IsNondegenerate.isR0Tensor`, `CubicTensor.IsNondegenerate.isColumnCompetent`, `CubicTensor.IsRowDiagonal.isColumnCompetent_iff_majorizationMatrix`, `CubicTensor.IsRowDiagonal.isColumnCompetent_of_majorizationMatrix`, `CubicTensor.IsRowDiagonal.even_tfae_omegaSolution`, `CubicTensor.IsRowDiagonal.isLocallyOmegaUnique_of_isColumnCompetent`.

**Literature-linked results**

- *theorem, close match* — Xu's equivalence between `Matrix.IsColumnCompetent`, finiteness of `w`-solution fibers, and universal local `w`-uniqueness, Shao–You row-diagonal matrix factorization `A = M · I`, and local `ω`-uniqueness / inheritance theorems for column-competent tensors. (79 declarations; Song & Qi 2015; Huang & Qi 2019; Bai, Huang & Wang 2016; Facchinei & Pang 2003)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Qi & Luo 2017](https://openalex.org/W2609276162), *Tensor Analysis: Spectral Theory and Special Tensors*; [Song & Qi 2015](https://doi.org/10.1007/s10957-014-0616-5), *Properties of Some Classes of Structured Tensors*; [Huang & Qi 2019](https://doi.org/10.1007/s10957-019-01566-z), *Tensor Complementarity Problems—Part I: Basic Theory*; [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Bai, Huang & Wang 2016](https://doi.org/10.1007/s10957-016-0903-4), *Global Uniqueness and Solvability for Tensor Complementarity Problems*


### Column Representative Matrices and Extended Horizontal Linear Complementarity

`PaperLib.Optimization.Complementarity.ColumnRepresentative` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ColumnRepresentative.lean) · 49 public theorems · 11 definitions · 969 lines

This module develops the inverse-nonnegativity characterization of nonsingular M-matrices, column-sufficient and nondegenerate matrices, coordinatewise minimum complementarity equivalences, horizontal and extended horizontal linear complementarity problems (`Complementarity.IsHorizontalLCPSolution` and `Complementarity.IsEHLCPSolution`), and the Sznajder–Gowda theory of column representative matrices (`Complementarity.columnRepresentative`, `Complementarity.IsColumnRepresentative`) and the column `W`, column `W₀`, and column `ND`-`W` properties:

1. **Nonsingular M-matrix inverse nonnegativity and P-matrix splitting** (`namespace Matrix`): `Matrix.isNonsingularMMatrix_iff_isZMatrix_and_inv_nonneg`, `Matrix.inv_mulVec_pos_of_inv_nonneg`, `Matrix.IsColumnSufficient`, `Matrix.IsNondegenerate`, `Matrix.isPMatrix_iff_isColumnSufficient_and_isNondegenerate`, and `Fin 2` separation witnesses.
2. **Minimum complementarity, HLCP, and X-column-sufficiency** (`namespace Complementarity`): `Complementarity.inf_eq_zero_tfae`, `Complementarity.inf_eq_zero_iff_nonneg_and_inner_eq_zero`, `Complementarity.IsHorizontalLCPSolution`, `Complementarity.IsXColumnSufficient`, and `Complementarity.isXColumnSufficient_one_left_iff`.
3. **Column representatives, multilinear determinant expansion, and `W`/`W₀`/`ND`-`W` criteria**: `Complementarity.isColumnRepresentative_iff_exists_diagonal_partition`, `Complementarity.det_sum_mul_diagonal_eq_sum_columnRepresentative`, `Complementarity.hasColumnNDW_iff_forall_det_ne_zero`, `Complementarity.hasColumnW_iff_forall_det_sum_mul_diagonal_ne_zero`, `Complementarity.hasColumnW_iff_isUnit_and_inv_mul`, `Complementarity.hasColumnW0_iff_forall_pos_det_sum_mul_diagonal_ne_zero`, and `Complementarity.hasColumnW_iff_hasColumnW0_and_hasColumnNDW`.
4. **Extended horizontal linear complementarity (`EHLCP`)**: `Complementarity.IsEHLCPSolution`, `Complementarity.ehlcpSolSet`, `m = 0` reductions to `HLCP` and `LCP`, and `Complementarity.IsEHLCPSolution.inf_eq_zero_forall`.

**Main declarations**

- `Matrix`: `isNonsingularMMatrix_iff_isZMatrix_and_inv_nonneg`, `inv_mulVec_pos_of_inv_nonneg`, `IsNonsingularMMatrix.inv_mulVec_pos`, `IsColumnSufficient`, `isColumnSufficient_def`, `isColumnSufficient_iff`, `IsNondegenerate`, `isNondegenerate_def`, `isNondegenerate_iff`, `isPMatrix_iff_isColumnSufficient_and_isNondegenerate`, `IsPMatrix.isColumnSufficient`, `IsPMatrix.isNondegenerate`, `exists_isColumnSufficient_not_isNondegenerate_fin_two`, `exists_isNondegenerate_not_isColumnSufficient_fin_two`.
- `Complementarity`: `inf_eq_zero_iff_nonneg_and_mul_eq_zero`, `inf_eq_zero_iff_nonneg_and_dotProduct_eq_zero`, `inf_eq_zero_tfae`, `inf_eq_zero_iff_nonneg_and_inner_eq_zero`, `IsHorizontalLCPSolution`, `isHorizontalLCPSolution_def`, `isHorizontalLCPSolution_iff`, `IsXColumnSufficient`, `isXColumnSufficient_def`, `isXColumnSufficient_iff`, `isXColumnSufficient_one_left_iff`, `columnRepresentative`, `columnRepresentative_def`, `columnRepresentative_apply`, `IsColumnRepresentative`, `isColumnRepresentative_def`, `isColumnRepresentative_iff`, `isColumnRepresentative_columnRepresentative`, `isColumnRepresentative_iff_exists_columnRepresentative`, `isColumnRepresentative_iff_exists_diagonal_partition`, `det_sum_mul_diagonal_eq_sum_columnRepresentative`, `HasColumnW`, `hasColumnW_def`, `hasColumnW_iff`, `HasColumnW0`, `hasColumnW0_def`, `hasColumnW0_iff`, `HasColumnNDW`, `hasColumnNDW_def`, `hasColumnNDW_iff`, `hasColumnNDW_iff_forall_det_ne_zero`, `hasColumnW_iff_forall_det_sum_mul_diagonal_ne_zero`, `hasColumnW_iff_isUnit_and_inv_mul`, `hasColumnW0_iff_forall_pos_det_sum_mul_diagonal_ne_zero`, `HasColumnW.hasColumnW0`, `HasColumnW.hasColumnNDW`, `hasColumnW_iff_hasColumnW0_and_hasColumnNDW`, `IsEHLCPSolution`, `isEHLCPSolution_def`, `isEHLCPSolution_iff`, `ehlcpSolSet`, `ehlcpSolSet_def`, `mem_ehlcpSolSet`, `isEHLCPSolution_zero_iff_isHorizontalLCPSolution`, `isEHLCPSolution_one_left_iff_isLCPSolution`, `IsEHLCPSolution.inf_eq_zero_forall`.

**Literature-linked results**

- *theorem, exact match* — Inverse-nonnegativity characterization of nonsingular `M`-matrices, splitting `IsPMatrix ↔ IsColumnSufficient ∧ IsNondegenerate`, multilinear determinant expansion over column representatives, and Sznajder–Gowda determinant characterizations of `W`, `W₀`, and `ND`-`W`. (49 declarations; Sznajder & Gowda 1995; Zhang 1994)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Sznajder & Gowda 1995](https://doi.org/10.1016/0024-3795(93)00184-2), *Generalizations of P0- and P-properties; extended vertical and horizontal linear complementarity problems*; [Zhang 1994](https://doi.org/10.1137/0804012), *On the Convergence of a Class of Infeasible Interior-Point Methods for the Horizontal Linear Complementarity Problem*


### LCP Basis Matrices, Complementary Bases, and Basic Pairs

`PaperLib.Optimization.Complementarity.ComplementaryBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ComplementaryBasis.lean) · 64 public theorems · 13 definitions · 773 lines

Flags: 3 formalization caveats

For a finite index type `ι`, this module develops the augmented basis-matrix framework for the linear complementarity problem `LCP(M, q)` over commutative rings and `ℝ`:

1. **LCP basis matrix and complementary bases**: the `ι × (ι ⊕ ι)` matrix `Complementarity.lcpBasisMatrix M = [1 | -M]`, complementary subsets (`Complementarity.IsComplementarySubset`), complementary bases (`Complementarity.IsComplementaryBasis`), active `z`-index sets (`Complementarity.zIndexSet`), canonical coordinate-aligned (`Complementarity.complementarySubmatrix`) and arbitrary-order (`Complementarity.orderedComplementarySubmatrix`) basis submatrices, and the exact determinant formulas `Complementarity.det_complementarySubmatrix` and `Complementarity.det_orderedComplementarySubmatrix` relating `det(G_{•B})` to `± (-1) ^ |J| * M.principalMinor J`.
2. **Basic pairs and ordered-basis compatibility**: the basic coordinate vector `Complementarity.basicSolVec`, the basic pair `(basicPairW, basicPairZ)`, automatic complementarity `Complementarity.basicPairW_mul_basicPairZ`, and inverse compatibility across arbitrary column orderings (`Complementarity.orderedComplementarySubmatrix_inv_mulVec`).

**Main declarations**

- `Complementarity.lcpBasisMatrix`, `Complementarity.lcpBasisMatrix_def`, `Complementarity.lcpBasisMatrix_apply_inl`, `Complementarity.lcpBasisMatrix_apply_inr`, `Complementarity.lcpBasisMatrix_map`.
- `Complementarity.IsComplementarySubset`, `Complementarity.isComplementarySubset_def`, `Complementarity.isComplementarySubset_iff`, `Complementarity.IsComplementarySubset.card_le`.
- `Complementarity.IsComplementaryBasis`, `Complementarity.isComplementaryBasis_def`, `Complementarity.isComplementaryBasis_iff`, `Complementarity.IsComplementaryBasis.isComplementarySubset`, `Complementarity.IsComplementaryBasis.card_eq`, `Complementarity.isComplementaryBasis_iff_isComplementarySubset_and_card`.
- `Complementarity.zIndexSet`, `Complementarity.complementaryCol`, `Complementarity.complementaryCol_injective`, `Complementarity.complementarySubmatrix`, `Complementarity.complementarySubmatrix_map`, `Complementarity.orderedComplementarySubmatrix`, `Complementarity.basisOrderPerm`, `Complementarity.complementaryBasisSign`, `Complementarity.det_complementarySubmatrix`, `Complementarity.det_orderedComplementarySubmatrix`, `Complementarity.complementaryBasisSign_mul_det_orderedComplementarySubmatrix`.
- `Complementarity.basicSolVec`, `Complementarity.basicPairZ`, `Complementarity.basicPairW`, `Complementarity.basicPairW_mul_basicPairZ`, `Complementarity.basicPairW_sub_mulVec_basicPairZ`, `Complementarity.isLCPSolution_basicPairZ_iff`, `Complementarity.orderedComplementarySubmatrix_inv_mulVec`, `Complementarity.basicPairZ_eq_ordered_inv_mulVec`, `Complementarity.basicPairW_eq_ordered_inv_mulVec`, `Complementarity.isLCPSolution_basicPairZ_iff_ordered`.

**Literature-linked results**

- *theorem, exact match* — Exact sign-and-Laplace determinant identities `det(G_{•B}) = ±(-1)^{|J|} M.principalMinor J`, automatic complementarity `basicPairW * basicPairZ = 0`, and invariance of basic pairs across column orderings. (64 declarations; Cottle, Pang & Stone 2009; Cottle 1990)

**Sources**: [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Cottle 1990](https://doi.org/10.1007/bf01582264), *The principal pivoting method revisited*


### Copositive, Monotone, P-Map, and d-Regular Nonlinear Complementarity Problems

`PaperLib.Optimization.Complementarity.Copositive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/Copositive.lean) · 91 public theorems · 16 definitions · 1,033 lines

Existence, compactness, and uniqueness criteria for finite-dimensional Nonlinear Complementarity Problems (`Complementarity.IsNCPSolution`) via copositivity, monotonicity, P-maps, positive homogeneity, `d`-regularity, and augmented variational inequalities (Moré 1974, Karamardian 1972).

**Main declarations**

- Orthants & supports: `nonnegOrthant`, `posOrthant`, `ncpSolutionSet`, `isClosed_nonnegOrthant`, `isClosed_ncpSolutionSet`, `shiftedMap`, `posSupport`, `zeroSupport`.
- Map classes & uniqueness: `IsPosHomogeneousOfDeg`, `IsPMapOn`, `IsPMapOn.eq_of_isNCPSolution`, `IsPMapOn.subsingleton_ncpSolutionSet`, `IsPMapOn.existsUnique_isNCPSolution_of_nonempty`, `IsCopositiveMapOn`, `IsStrictlyCopositiveMapOn`, `IsStronglyCopositiveWithMapOn`, `IsStronglyCopositiveMapOn`, `IsMonotoneMapOn`, `IsStrictlyMonotoneMapOn`.
- `d`-regularity & augmented NCP: `IsDRegular`, `isDRegular_iff_not_exists_isNCPSolution`, `augmentedNCPMap`, `isNCPSolution_of_augmentedNCP_of_dotProduct_lt`, `isDRegular_iff_not_exists_augmentedNCP`, `isDRegular_iff_forall_augmentedNCP`, `isDRegular_iff_augmentedNCP_of_isPosHomogeneousOfDeg`, `isDRegular_iff_exists_not_augmentedNCP_of_posHomog`, `exists_augmentedNCP_sol`, `isDRegular_of_isStrictlyCopositiveMapOn`.
- Existence & compactness: `nonempty_and_isCompact_ncpSolutionSet_of_strictlyCopositive_growth`, `nonempty_ncpSolutionSet_of_strictlyCopositive_growth`, `isCompact_ncpSolutionSet_of_strictlyCopositive_growth`, `nonempty_and_isCompact_ncpSolutionSet_of_strictlyCopositive_homog`, `nonempty_and_isCompact_ncpSolutionSet_of_isDRegular`, `nonempty_ncpSolutionSet_of_isDRegular`, `isCompact_ncpSolutionSet_of_isDRegular`.
- `Fin 2` witnesses: `witnesses_copositive_and_monotone_fin_two`, `witnesses_cubic_strict_not_strong_fin_two`, `witnesses_homog_and_dRegular_fin_two`, `witnesses_shear_dRegular_pMap_fin_two`, `exists_unique_isNCPSolution_cubic_shift_fin_two`.

**Literature-linked results**

- *theorem, exact match* — `P`-map NCP uniqueness, equivalence of `d`-regularity with non-solvability of homogeneous/augmented boundary systems, and Moré–Karamardian nonemptiness and compactness of `ncpSolutionSet` under strict copositivity growth or `d`-regularity. (91 declarations; Moré 1974; Karamardian 1972)

**Sources**: [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Moré 1974](https://doi.org/10.1007/bf01580248), *Classes of functions and feasibility conditions in nonlinear complementarity problems*; [Karamardian 1972](https://doi.org/10.1007/bf01584538), *The complementarity problem*


### Mangasarian–Ren Global Error Bounds for `R₀` Linear Complementarity Problems

`PaperLib.Optimization.Complementarity.ErrorBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ErrorBound.lean) · 37 public theorems · 4 definitions · 1,046 lines

This module proves **Mangasarian & Ren (1994)** global natural-residual error bounds for `R₀` linear complementarity problems `LCP(M, q)` over finite index types `ι` under standard Lean axioms:

1. **Solution set, polyhedral pieces, compactness, and closest-solution attainment**: `Complementarity.lcpSolutionSet`, complementary polyhedral pieces `Complementarity.lcpPolyhedralPiece` expressing `lcpSolutionSet M q` as a finite union of convex polyhedra (`Complementarity.iUnion_lcpPolyhedralPiece_eq_lcpSolutionSet`), closedness (`Complementarity.isClosed_lcpSolutionSet`), boundedness and compactness under `Matrix.IsR0Matrix` (`Complementarity.isBounded_lcpSolutionSet_of_isR0Matrix`, `Complementarity.isCompact_lcpSolutionSet_of_isR0Matrix`), and closest-solution attainment under any linear seminorm map (`Complementarity.exists_closest_lcpSolution_of_isR0Matrix`).
2. **Mangasarian–Ren global natural-residual error bound**:
- Local Hoffman bound on each nonempty complementary polyhedral piece along its active natural-residual selector region,
- Euclidean `ℓ₂` global distance bound `Complementarity.exists_lcpSolution_l2_sub_le_natResidualVec` via ray normalization at infinity and finite-piece pigeonhole + Hoffman's bound on bounded sequences,
- Arbitrary norm isomorphism closest-solution error bound `Complementarity.exists_mangasarian_ren_error_bound` and its Euclidean `ℓ₂` specialization `Complementarity.exists_mangasarian_ren_l2_error_bound`.
3. **Positive-diagonal weighted norms and nonnegative positive-diagonal matrices**: `Complementarity.diagWeightedNorm`, `Complementarity.exists_mangasarian_ren_diagWeighted_error_bound`, and unconditional solvability + global error bounds for entrywise nonnegative matrices with strictly positive diagonals (`Complementarity.exists_mangasarian_ren_diagWeighted_of_nonneg_of_diag_pos`, `Complementarity.exists_mangasarian_ren_error_bound_of_nonneg_of_diag_pos`).
4. **Domain-authentic witnesses and hypothesis-sharpness counterexamples**:
- Non-monotone, non-P-matrix multi-solution `Fin 2` witness `Matrix.of ![![1, 2], ![2, 1]]` with `q = ![-1, -1]` (three distinct solutions `![1, 0]`, `![0, 1]`, `![1 / 3, 1 / 3]` and non-convex solution set) satisfying the global Mangasarian–Ren error bound,
- Sharpness counterexample `M = 0`, `q = fun _ ↦ 1` on any `[Nonempty ι]` with unique solution `lcpSolutionSet 0 (fun _ ↦ 1) = {0}` refuting the global natural-residual error bound when `Matrix.IsR0Matrix` is omitted,
- Sharpness witness `M = -1`, `q = fun _ ↦ -1` on `Fin 1` showing `lcpSolutionSet M q = ∅` when nonemptiness is omitted.

**Main declarations**

- `Complementarity.lcpSolutionSet`, `Complementarity.lcpSolutionSet_def`, `Complementarity.mem_lcpSolutionSet_iff`, `Complementarity.lcpPolyhedralPiece`, `Complementarity.iUnion_lcpPolyhedralPiece_eq_lcpSolutionSet`, `Complementarity.isConvexPolyhedron_lcpPolyhedralPiece`.
- `Complementarity.isClosed_lcpSolutionSet`, `Complementarity.isBounded_lcpSolutionSet_of_isR0Matrix`, `Complementarity.isCompact_lcpSolutionSet_of_isR0Matrix`, `Complementarity.exists_closest_lcpSolution_of_isR0Matrix`.
- `Complementarity.exists_lcpSolution_l2_sub_le_natResidualVec`, `Complementarity.exists_mangasarian_ren_error_bound`, `Complementarity.exists_mangasarian_ren_l2_error_bound`.
- `Complementarity.diagWeightedNorm`, `Complementarity.diagWeightedNorm_def`, `Complementarity.diagWeightedNorm_nonneg`, `Complementarity.diagWeightedNorm_eq_zero_iff`, `Complementarity.exists_mangasarian_ren_diagWeighted_error_bound`, `Complementarity.exists_mangasarian_ren_diagWeighted_of_nonneg_of_diag_pos`, `Complementarity.exists_mangasarian_ren_error_bound_of_nonneg_of_diag_pos`.
- `Complementarity.exists_multi_solution_nonPMatrix_mangasarian_ren_fin_two`, `Complementarity.lcpSolutionSet_zero_const_one`, `Complementarity.not_exists_l2_error_bound_zero_const_one`, `Complementarity.not_exists_mangasarian_ren_l2_error_bound_zero_const_one`, `Complementarity.lcpSolutionSet_neg_one_const_neg_one_eq_empty`.

**Literature-linked results**

- *theorem, exact match* — Finite-polyhedral decomposition and `R₀`-matrix compactness of `lcpSolutionSet`, Mangasarian–Ren global natural-residual error bound for `R₀`-matrices across arbitrary norms, and unconditional solvability + error bounds for nonnegative positive-diagonal matrices. (37 declarations; Mangasarian & Ren 1994; Mathias & Pang 1990)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Mangasarian & Ren 1994](https://doi.org/10.1007/bf01581148), *New improved error bounds for the linear complementarity problem*; [Mathias & Pang 1990](https://doi.org/10.1016/0024-3795(90)90058-k), *Error bounds for the linear complementarity problem with a P-matrix*


### P-Matrix Coercivity Constants and Linear Complementarity Solution Norm Bounds

`PaperLib.Optimization.Complementarity.ErrorBoundExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ErrorBoundExt.lean) · 25 public theorems · 2 definitions · 737 lines

Flags: 1 formalization caveat

This module develops the coercivity constant `Matrix.pMatrixConstant` (`β(A)`) of a real square matrix with respect to the `ℓ∞` norm, establishes the Mathias–Pang two-sided norm bounds for solutions of P-matrix linear complementarity problems, and proves Ostrowski-type lower bounds on `β(A)` for H-matrices with positive diagonal entries:

1. **Induced `ℓ∞` operator norm extensions**: entrywise bound `Matrix.norm_apply_le_linftyOpNorm`, diagonal specialization `Matrix.linftyOpNorm_diagonal`, and matrix-vector bounds `Matrix.norm_mulVec_le_linftyOpNorm` and `Matrix.abs_mulVec_apply_le_linftyOpNorm` for `Matrix.linftyOpNorm`.
2. **Quadratic maximum functional and P-matrix constant**: `Matrix.quadMax` (`max_i z_i (A *ᵥ z)_i`) and `Matrix.pMatrixConstant` (`β(A) = inf_{‖z‖ = 1} quadMax A z`), compactness attainment (`Matrix.exists_isMinOn_sphere_quadMax`), scaling inequality `Matrix.pMatrixConstant_mul_norm_sq_le_quadMax`, strict positivity for P-matrices (`Matrix.pMatrixConstant_pos_of_isPMatrix`), closure of P-matrices under inversion (`Matrix.IsPMatrix.inv`), and exact formulas for positive diagonal matrices and their inverses (`Matrix.pMatrixConstant_diagonal`, `Matrix.pMatrixConstant_inv_diagonal`).
3. **Mathias–Pang LCP solution norm bounds**: two-sided bounds `Complementarity.IsLCPSolution.pMatrixConstant_inv_mul_le_norm` and `Complementarity.IsLCPSolution.norm_le_pMatrixConstant_inv_mul` relating `‖z‖` to `‖(-q)_+‖` via `β(A⁻¹)` and `β(A)⁻¹`.
4. **H-matrix lower bounds**: positive comparison-inverse action `Matrix.IsHMatrix.comparisonMatrix_inv_mulVec_pos`, the lower bound `Matrix.IsHMatrix.pMatrixConstant_ge_of_diag_pos`, and the resulting P-matrix criterion `Matrix.IsHMatrix.isPMatrix_of_diag_pos`.
5. **Sharpness and separation witnesses**: explicit witnesses demonstrating exact attainment for diagonal P-matrices and strict positivity of `β(A)` for non-diagonally-dominant H-matrices.

**Main declarations**

- `Matrix.norm_apply_le_linftyOpNorm`, `Matrix.linftyOpNorm_diagonal`, `Matrix.norm_mulVec_le_linftyOpNorm`, `Matrix.abs_mulVec_apply_le_linftyOpNorm`.
- `Matrix.quadMax`, `Matrix.quadMax_def`, `Matrix.quadMax_smul`, `Matrix.quadMax_pos_of_isPMatrix`, `Matrix.pMatrixConstant`, `Matrix.pMatrixConstant_def`, `Matrix.pMatrixConstant_mul_norm_sq_le_quadMax`, `Matrix.pMatrixConstant_pos_of_isPMatrix`, `Matrix.IsPMatrix.inv`, `Matrix.pMatrixConstant_diagonal`, `Matrix.pMatrixConstant_inv_diagonal`.
- `Complementarity.IsLCPSolution.norm_le_pMatrixConstant_inv_mul`, `Complementarity.IsLCPSolution.pMatrixConstant_inv_mul_le_norm`.
- `Matrix.IsHMatrix.comparisonMatrix_inv_mulVec_pos`, `Matrix.IsHMatrix.pMatrixConstant_ge_of_diag_pos`, `Matrix.IsHMatrix.isPMatrix_of_diag_pos`.
- `Matrix.exists_pMatrixConstant_diagonal_sharp`, `Matrix.exists_isHMatrix_not_diagDominant_pMatrixConstant_pos`.

**Literature-linked results**

- *theorem, exact match* — Unit-sphere attainment and strict positivity `0 < β(A)` for `P`-matrices, Mathias–Pang two-sided norm bounds relating `‖z‖_∞` to `‖(-q)_+‖_∞` via `β(A⁻¹)` and `β(A)⁻¹`, and Ostrowski-type comparison-matrix lower bounds on `β(A)` for positive-diagonal `H`-matrices. (25 declarations; Mathias & Pang 1990; Mangasarian & Ren 1994)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Mathias & Pang 1990](https://doi.org/10.1016/0024-3795(90)90058-k), *Error bounds for the linear complementarity problem with a P-matrix*; [Mangasarian & Ren 1994](https://doi.org/10.1007/bf01581148), *New improved error bounds for the linear complementarity problem*


### Finiteness Characterization of EHLCP via the Column `ND`-`W` Property

`PaperLib.Optimization.Complementarity.ExtendedHLCPFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ExtendedHLCPFiniteness.lean) · 3 public theorems · 1 definitions · 524 lines

This module proves the Sznajder–Gowda (1995) finiteness characterization for the extended horizontal linear complementarity problem (`EHLCP`): a matrix tuple `C : Fin (m + 2) → Matrix ι ι ℝ` has the column `ND`-`W` property (`Complementarity.HasColumnNDW C`) if and only if `Complementarity.ehlcpSolSet C d q` is finite for every positive threshold tuple `d > 0` and every right-hand side `q`.

**Main declarations**

- `Complementarity.HasColumnNDW.finite_ehlcpSolSet`: if `HasColumnNDW C` and `∀ j r, 0 < d j r`, then `(ehlcpSolSet C d q).Finite`.
- `Complementarity.hasColumnNDW_of_forall_finite_ehlcpSolSet`: conversely, uniform finiteness of `ehlcpSolSet C d q` across all `d > 0` and `q` implies `HasColumnNDW C`.
- `Complementarity.hasColumnNDW_iff_forall_finite_ehlcpSolSet`: logical equivalence combining both directions.

**Literature-linked results**

- *theorem, exact match* — Sznajder–Gowda finiteness theorem (`hasColumnNDW_iff_forall_finite_ehlcpSolSet`): a matrix tuple `C` has the column `ND`-`W` property iff `ehlcpSolSet C d q` is finite for all `d > 0` and all `q`. (3 declarations; Sznajder & Gowda 1995; Zhang 1994)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Sznajder & Gowda 1995](https://doi.org/10.1016/0024-3795(93)00184-2), *Generalizations of P0- and P-properties; extended vertical and horizontal linear complementarity problems*; [Zhang 1994](https://doi.org/10.1137/0804012), *On the Convergence of a Class of Infeasible Interior-Point Methods for the Horizontal Linear Complementarity Problem*


### Global Unique Solvability Characterization of Column `W` for EHLCP

`PaperLib.Optimization.Complementarity.ExtendedHLCPSolvability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ExtendedHLCPSolvability.lean) · 6 public theorems · 5 definitions · 1,435 lines

This module proves Sznajder and Gowda's (1995) global unique solvability characterization for the extended horizontal linear complementarity problem (`EHLCP`): a matrix tuple `C : Fin (m + 2) → Matrix ι ι ℝ` has the column `W`-property (`Complementarity.HasColumnW C`) if and only if `EHLCP(C, d, q)` has a unique solution for every right-hand side `q : ι → ℝ` and every positive threshold tuple `d > 0`, completing the four-way equivalence `Complementarity.hasColumnW_tfae`.

**Main declarations**

- `Complementarity.HasColumnW.eq_of_isEHLCPSolution`: uniqueness of EHLCP solutions under `HasColumnW`.
- `Complementarity.HasColumnW.subsingleton_ehlcpSolSet`: subsingleton solution set under `HasColumnW`.
- `Complementarity.HasColumnW.exists_isEHLCPSolution`: existence of an EHLCP solution under `HasColumnW` via piecewise-linear complementarity chain parameterization.
- `Complementarity.HasColumnW.existsUnique_isEHLCPSolution`: unique solvability under `HasColumnW`.
- `Complementarity.hasColumnW_iff_forall_existsUnique_isEHLCPSolution`: equivalence between `HasColumnW C` and global unique solvability of `EHLCP(C, d, q)`.
- `Complementarity.hasColumnW_tfae`: four-way `List.TFAE` equivalence characterizing `HasColumnW`.

**Literature-linked results**

- *theorem, exact match* — Sznajder–Gowda global unique solvability theorem (`hasColumnW_tfae`): equivalence between the column `W`-property of `C` and unique solvability of `EHLCP(C, d, q)` for every `d > 0` and every `q`. (6 declarations; Sznajder & Gowda 1995; Kuhn & Löwen 1987)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Sznajder & Gowda 1995](https://doi.org/10.1016/0024-3795(93)00184-2), *Generalizations of P0- and P-properties; extended vertical and horizontal linear complementarity problems*; [Kuhn & Löwen 1987](https://doi.org/10.1016/0024-3795(87)90339-9), *Piecewise affine bijections of Rn, and the equation Sx+−Tx−=y*


### Cone Complementarity, Fischer–Burmeister Merit Functions, and Natural Residuals

`PaperLib.Optimization.Complementarity.FischerBurmeister` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/FischerBurmeister.lean) · 61 public theorems · 7 definitions · 956 lines

This module develops positive dual cones (`Complementarity.dualCone`) and Karamardian's cone complementarity equivalence (`Complementarity.isVariationalInequalitySol_iff_dualCone`), mixed equality-orthant complementarity on `WithLp 2 (E₁ × EuclideanSpace ℝ ι)` (`Complementarity.mixedOrthantCone`), the Fischer–Burmeister NCP function (`Complementarity.fischerBurmeister`) and its globally Fréchet differentiable squared merit functional (`Complementarity.fischerBurmeisterMerit`), the natural $\min$-residual (`Complementarity.natResidualVec`, `Complementarity.natResidualSq`) and its global polyhedral attainment for affine maps via the Frank–Wolfe theorem, and concrete two-dimensional separation and sharpness witnesses.

**Main declarations**

- Dual cones and Karamardian's theorem: `Complementarity.dualCone`, `Complementarity.dualCone_def`, `Complementarity.mem_dualCone_iff`, `Complementarity.zero_mem_dualCone`, `Complementarity.add_mem_dualCone`, `Complementarity.smul_mem_dualCone`, `Complementarity.convex_dualCone`, `Complementarity.isClosed_dualCone`, `Complementarity.dualCone_anti`, `Complementarity.dualCone_univ`, `Complementarity.dualCone_singleton_zero`, `Complementarity.isVariationalInequalitySol_iff_dualCone`, `Complementarity.isVariationalInequalitySol_iff_dualCone_of_cone`.
- Mixed orthant complementarity: `Complementarity.mixedOrthantCone`, `Complementarity.mixedOrthantCone_def`, `Complementarity.mem_mixedOrthantCone_iff`, `Complementarity.zero_mem_mixedOrthantCone`, `Complementarity.add_mem_mixedOrthantCone`, `Complementarity.smul_mem_mixedOrthantCone`, `Complementarity.convex_mixedOrthantCone`, `Complementarity.isClosed_mixedOrthantCone`, `Complementarity.mem_dualCone_mixedOrthantCone_iff`, `Complementarity.isVariationalInequalitySol_mixedOrthantCone_iff_inner`, `Complementarity.isVariationalInequalitySol_mixedOrthantCone_iff`.
- Scalar and vector Fischer–Burmeister maps and merit functional: `Complementarity.fischerBurmeister`, `Complementarity.fischerBurmeister_def`, `Complementarity.fischerBurmeister_comm`, `Complementarity.fischerBurmeister_zero_left`, `Complementarity.fischerBurmeister_zero_right`, `Complementarity.fischerBurmeister_zero_zero`, `Complementarity.fischerBurmeister_nonpos_of_nonneg`, `Complementarity.fischerBurmeister_eq_zero_iff`, `Complementarity.continuous_fischerBurmeister`, `Complementarity.differentiableAt_fischerBurmeister_of_ne_zero`, `Complementarity.not_differentiableAt_fischerBurmeister_zero`, `Complementarity.differentiableAt_fischerBurmeister_iff`, `Complementarity.hasFDerivAt_sq_fischerBurmeister_zero`, `Complementarity.differentiable_sq_fischerBurmeister`, `Complementarity.fischerBurmeisterVec`, `Complementarity.fischerBurmeisterVec_def`, `Complementarity.fischerBurmeisterVec_apply`, `Complementarity.fischerBurmeisterVec_comm`, `Complementarity.fischerBurmeisterVec_eq_zero_iff`, `Complementarity.isNCPSolution_iff_fischerBurmeisterVec_eq_zero`, `Complementarity.isLCPSolution_iff_fischerBurmeisterVec_eq_zero`, `Complementarity.fischerBurmeisterMerit`, `Complementarity.fischerBurmeisterMerit_def`, `Complementarity.fischerBurmeisterMerit_nonneg`, `Complementarity.fischerBurmeisterMerit_eq_zero_iff_isNCPSolution`, `Complementarity.fischerBurmeisterMerit_affine_eq_zero_iff_isLCPSolution`, `Complementarity.differentiable_fischerBurmeisterMerit_euclidean`.
- Natural residual and polyhedral attainment: `Complementarity.natResidualVec`, `Complementarity.natResidualVec_def`, `Complementarity.natResidualVec_apply`, `Complementarity.natResidualVec_apply_eq_sub_max`, `Complementarity.natResidualVec_eq_zero_iff_isNCPSolution`, `Complementarity.natResidualSq`, `Complementarity.natResidualSq_def`, `Complementarity.natResidualSq_nonneg`, `Complementarity.natResidualSq_eq_zero_iff_isNCPSolution`, `Complementarity.natResidualSq_affine_eq_zero_iff_isLCPSolution`, `Complementarity.isConvexPolyhedron_nonnegOrthant`, `Complementarity.exists_isMinOn_natResidualSq_affine_of_isConvexPolyhedron`, `Complementarity.exists_isMinOn_natResidualSq_affine_nonnegOrthant`, `Complementarity.exists_isMinOn_natResidualSq_affine_euclidean_of_isConvexPolyhedron`.
- Separation witnesses: `Complementarity.exists_inconsistent_lcp_natResidualSq_fin_two`, `Complementarity.not_exists_isMinOn_natResidualSq_nonlinear_fin_two`, `Complementarity.exists_isVariationalInequalitySol_mixedOrthantCone_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Karamardian's cone complementarity equivalence for variational inequalities, root characterization and global `C^1` Fréchet differentiability of `fischerBurmeisterMerit`, and polyhedral Frank–Wolfe attainment of `natResidualSq` for affine maps. (61 declarations; Fischer 1992; Karamardian 1972; Chen, Chen & Kanzow 2000; Frank & Wolfe 1956)

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Fischer 1992](https://doi.org/10.1080/02331939208843795), *A special Newton-type optimization method*; [Karamardian 1972](https://doi.org/10.1007/bf01584538), *The complementarity problem*; [Chen, Chen & Kanzow 2000](https://doi.org/10.1007/pl00011375), *A penalized Fischer-Burmeister NCP-function*; [Frank & Wolfe 1956](https://doi.org/10.1002/nav.3800030109), *An algorithm for quadratic programming*


### Horizontal Linear Complementarity: Piecewise-Linear Maps, Kuhn–Löwen, and LH*

`PaperLib.Optimization.Complementarity.KuhnLowen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/KuhnLowen.lean) · 49 public theorems · 14 definitions · 1,445 lines

Piecewise-linear mappings associated with pairs of square real matrices, the Kuhn–Löwen characterization of global bi-Lipschitz homeomorphisms via the `W`-property, HLCP solutions, and the exact reduction of the MPEC primal–dual operator `LH*`:

1. **Conic piecewise-linear mapping (`Matrix.pwlMap`)**: `pwlMap W₀ W₁ v = W₀ *ᵥ v⁺ + W₁ *ᵥ v⁻` (`v⁺ j = max (v j) 0`, `v⁻ j = min (v j) 0`, so `v⁺ + v⁻ = v`), global Lipschitzness, continuity, `Matrix.pwlMap_sub_eq_convexComboCols`, and additivity iff `W₀ = W₁` (`Matrix.pwlMap_isAddHom_iff`).
2. **Kuhn–Löwen theorem (`Matrix.hasWProperty_tfae_pwlMap`)**: equivalence of `Matrix.HasWProperty W₀ W₁`, global bi-Lipschitz homeomorphism `Matrix.HasWProperty.pwlHomeomorph` (via compact inverse bounds over `[0, 1]^ι` and Brouwer invariance of domain from `TauCeti.AlgebraicTopology.Singular.InvarianceOfDomain`), and injectivity of `Matrix.pwlMap W₀ W₁`, plus the `ℓ₂` specialization on `EuclideanSpace ℝ ι`.
3. **HLCP solutions and `LH*` reduction**: `Complementarity.IsHLCPSolution`, `Complementarity.lhStarMap`, `Complementarity.lhStarW0`, `Complementarity.lhStarW1`, `Complementarity.lhStarLinResidual`, the factorization `Complementarity.lhStarMap_eq_pwlMap_add`, `Complementarity.lhStarMap_tfae_hasWProperty`, and pure-degenerate / strictly complementary corollaries.
4. **Witnesses**: the `Fin 1` identity/MPEC witness, `Fin 1` `|v|` non-injective witness, and non-symmetric `Fin 2` nonlinear bi-Lipschitz homeomorphism witness.

**Main declarations**

- `Matrix.pwlMap`, `Matrix.pwlMap_def`, `Matrix.pwlMap_apply`, `Matrix.pwlMap_self`, `Matrix.pwlMap_zero`, `Matrix.pwlMap_smul_nonneg`, `Matrix.pwlMap_eq_columnRep_mulVec`, `Matrix.lipschitzWith_pwlMap`, `Matrix.exists_pos_lipschitzWith_pwlMap`, `Matrix.continuous_pwlMap`, `Matrix.pwlMap_sub_eq_convexComboCols`, `Matrix.pwlMap_isAddHom_iff`.
- `Matrix.hasWProperty_submatrix_equiv_iff`, `Matrix.HasWProperty.exists_pos_norm_sub_le_pwlMap`, `Matrix.HasWProperty.exists_pos_antilipschitzWith_pwlMap`, `Matrix.HasWProperty.injective_pwlMap`, `Matrix.HasWProperty.surjective_pwlMap`, `Matrix.HasWProperty.bijective_pwlMap`, `Matrix.HasWProperty.pwlHomeomorph`, `Matrix.HasWProperty.pwlHomeomorph_apply`, `Matrix.HasWProperty.pwlMap_pwlHomeomorph_symm`, `Matrix.HasWProperty.pwlHomeomorph_symm_pwlMap`, `Matrix.HasWProperty.exists_pos_lipschitzWith_pwlHomeomorph_symm`, `Matrix.hasWProperty_of_injective_pwlMap`, `Matrix.hasWProperty_tfae_pwlMap`, `Matrix.hasWProperty_iff_injective_pwlMap`, `Matrix.hasWProperty_iff_bijective_pwlHomeomorph`, `Matrix.HasWProperty.pwlEuclideanHomeomorph`, `Matrix.HasWProperty.pwlEuclideanHomeomorph_apply`, `Matrix.hasWProperty_tfae_pwlMap_euclidean`.
- `Complementarity.IsHLCPSolution`, `Complementarity.isHLCPSolution_def`, `Complementarity.isHLCPSolution_iff`, `Complementarity.isHLCPSolution_iff_dotProduct_eq_zero`, `Complementarity.IsMixedP.pwlHomeomorph`, `Complementarity.lhStarMap`, `Complementarity.lhStarMap_def`, `Complementarity.lhStarMap_apply`, `Complementarity.lhStarW0`, `Complementarity.lhStarW0_def`, `Complementarity.lhStarW0_apply`, `Complementarity.lhStarW1`, `Complementarity.lhStarW1_def`, `Complementarity.lhStarW1_apply`, `Complementarity.lhStarLinResidual`, `Complementarity.lhStarLinResidual_def`, `Complementarity.lhStarLinResidual_apply`, `Complementarity.lhStarParam`, `Complementarity.lhStarComp`, `Complementarity.lhStarMap_eq_pwlMap_add`, `Complementarity.lhStarMap_tfae_hasWProperty`, `Complementarity.lhStarMap_pureDegenerate_hasWProperty_iff`, `Complementarity.lhStarW1_eq_lhStarW0_of_isEmpty`, `Complementarity.lhStarMap_strictComp_hasWProperty_iff`.
- `Complementarity.exists_pwlMap_eq_id_and_lhStar_fin_one`, `Matrix.exists_not_hasWProperty_not_injective_pwlMap_fin_one`, `Matrix.exists_nonlinear_pwlHomeomorph_fin_two`.

**Literature-linked results**

- *theorem, close match* — Kuhn–Löwen theorem equating `Matrix.HasWProperty W₀ W₁`, injectivity of `pwlMap W₀ W₁`, and global bi-Lipschitz homeomorphism via Brouwer invariance of domain, together with exact `pwlMap` factorization of the MPEC `LH*` operator. (49 declarations; Kuhn & Löwen 1987; Sznajder & Gowda 1995; Scholtes 2001)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Luo, Pang & Ralph 1996](https://doi.org/10.1017/cbo9780511983658), *Mathematical Programs with Equilibrium Constraints*; [Kuhn & Löwen 1987](https://doi.org/10.1016/0024-3795(87)90339-9), *Piecewise affine bijections of Rn, and the equation Sx+−Tx−=y*; [Sznajder & Gowda 1995](https://doi.org/10.1016/0024-3795(93)00184-2), *Generalizations of P0- and P-properties; extended vertical and horizontal linear complementarity problems*; [Scholtes 2001](https://doi.org/10.1137/s1052623499361233), *Convergence Properties of a Regularization Scheme for Mathematical Programs with Complementarity Constraints*


### Local Quadratic Convergence of the LP-Newton Method

`PaperLib.Optimization.Complementarity.LPNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/LPNewton.lean) · 27 public theorems · 9 definitions · 1,168 lines

Reusable local convergence theory for the LP-Newton method solving piecewise smooth equation systems `F : E → G` over constrained domains `Ω : Set E` represented as a finite selection `∀ z ∈ Ω, ∃ p : ι, F z = pieces p z`:

1. **Selection index sets, LP-Newton subproblems, and Armijo line search**: `Optimization.activeSelection`, `Optimization.LPNewtonSubproblemFeasible`, `Optimization.IsLPNewtonSubproblemSol`, `Optimization.lpNewtonDelta`, `Optimization.SatisfiesArmijoCondition`, `Optimization.IsMinArmijoStep`, and `Optimization.IsLPNewtonTrajectory`.
2. **Local Q-quadratic convergence and unit-step acceptance**: `Optimization.tendsto_lpNewton_quadratic_of_lipschitzFDeriv` (general real normed spaces under uniform Lipschitz Fréchet derivatives and uniformly bounded-below piece Jacobians at `zStar`), and `Optimization.tendsto_lpNewton_quadratic_of_contDiffAt` (finite-dimensional `ContDiffAt ℝ 2` and injective-Jacobian specialization).
3. **Positive and negative sharpness witnesses on `Fin 2 → ℝ`** (endowed with the `ℓ^∞` norm): a genuine 2-piece nonsmooth `IsLPNewtonTrajectory` converging Q-quadratically with unit steps `m k = 0` for all `k`, and a smooth `IsLPNewtonTrajectory` with singular Jacobian at the limit converging only Q-linearly (`a_{k+1} / a_k ≥ 1 / 2`) and failing Q-superlinear convergence.

**Public declarations** (extracted from source; the module docstring lists none)

`activeSelection`, `eventually_activeSelection_subset_of_continuousAt`, `LPNewtonSubproblemFeasible`, `LPNewtonSubproblemFeasible.nonneg_of_ne_zero`, `IsLPNewtonSubproblemSol`, `IsLPNewtonSubproblemSol.ne_zero_of_mem`, `IsLPNewtonSubproblemSol.nonneg_of_mem`, `IsLPNewtonSubproblemSol.le_of_feasible`, `lpNewtonDelta`, `SatisfiesArmijoCondition`, `IsMinArmijoStep`, `IsMinArmijoStep.eq_zero_of_zero`, `IsLPNewtonTrajectory`, `isLPNewtonTrajectory_of_convex`, `tendsto_lpNewton_quadratic_of_lipschitzFDeriv`, `tendsto_lpNewton_quadratic_of_contDiffAt`, `exists_lpNewton_quadratic_witness_fin2`, `exists_lpNewton_singular_not_superlinear_fin2`

**Literature-linked results**

- *theorem, exact match* — Facchinei–Fischer–Herrich local Q-quadratic convergence and eventual unit-step Armijo acceptance for LP-Newton trajectories on piecewise-smooth equations under Lipschitz Fréchet derivatives and bounded-below piece Jacobians, plus singular-Jacobian Q-linear sharpness. (27 declarations; Facchinei, Fischer & Herrich 2014; Fischer 1992)

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Facchinei, Fischer & Herrich 2014](https://doi.org/10.1007/s10107-013-0676-6), *An LP-Newton method: nonsmooth equations, KKT systems, and nonisolated solutions*; [Fischer 1992](https://doi.org/10.1080/02331939208843795), *A special Newton-type optimization method*


### Mathematical Programs with Equilibrium Constraints (MPEC)

`PaperLib.Optimization.Complementarity.MPEC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/MPEC.lean) · 46 public theorems · 15 definitions · 877 lines

Core reusable definitions and constraint qualification infrastructure for mathematical programs with equilibrium constraints (MPECs) on real normed spaces and complete inner product spaces:

1. **Positive linear independence (`Optimization.PositiveLinearIndependent`)**: conic-linear independence of a nonnegatively weighted family `vA` and an unrestricted family `vB`, finite-sum equivalence, linear independence of `vB`, linear-equivalence invariance, and quantitative coercive norm lower bounds on finite-dimensional cones.
2. **MPEC programs, active index partition, CQs, stationarity, and Scholtes relaxation**: `Optimization.MPEC`, `IsFeasible`, `feasibleSet`, active index sets (`igSet`, `iGSet`, `iHSet`, `iGHSet`), `HasMPECMFCQ`, `HasRelaxedMPECMFCQ`, `IsWStationary`, `IsCStationary`, and the global Scholtes NLP relaxation `scholtesRelaxation`.
3. **Nontrivial `EuclideanSpace ℝ (Fin 2)` witnesses**: positive MPEC-MFCQ/C-stationarity witness with nonempty biactive set, and a feasible W-stationary non-C-stationary witness failing MPEC-MFCQ.

**Public declarations** (extracted from source; the module docstring lists none)

`PositiveLinearIndependent`, `positiveLinearIndependent_def`, `positiveLinearIndependent_iff`, `positiveLinearIndependent_iff_fintype`, `PositiveLinearIndependent.linearIndependent_right`, `positiveLinearIndependent_isEmpty_iff`, `positiveLinearIndependent_empty_iff`, `positiveLinearIndependent_comp_linearEquiv`, `exists_pos_mul_le_norm_of_positiveLinearIndependent`, `MPEC`, `IsFeasible`, `isFeasible_def`, `isFeasible_iff`, `feasibleSet`, `feasibleSet_def`, `mem_feasibleSet_iff`, `igSet`, `igSet_def`, `mem_igSet_iff`, `iGSet`, `iGSet_def`, `mem_iGSet_iff`, `iHSet`, `iHSet_def`, `mem_iHSet_iff`, `iGHSet`, `iGHSet_def`, `mem_iGHSet_iff`, `IsFeasible.mem_iGSet_or_iHSet_or_iGHSet`, `IsFeasible.ineqCon_pos_of_not_mem_igSet`, `HasMPECMFCQ`, `hasMPECMFCQ_def`, `hasMPECMFCQ_iff`, `hasMPECMFCQ_iff_gradient`, `HasRelaxedMPECMFCQ`, `hasRelaxedMPECMFCQ_def`, `hasRelaxedMPECMFCQ_iff`, `HasMPECMFCQ.hasRelaxedMPECMFCQ`, `IsWStationary`, `isWStationary_def` …

**Literature-linked results**

- *theorem, exact match* — Quantitative coercive lower bounds from `PositiveLinearIndependent`, structural relationships among MPEC feasibility, W-/C-stationarity, and `HasMPECMFCQ`, and `Fin 2` biactive separation witnesses. (46 declarations; Luo, Pang & Ralph 1996; Scheel & Scholtes 2000; Scholtes 2001)

**Sources**: [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Luo, Pang & Ralph 1996](https://doi.org/10.1017/cbo9780511983658), *Mathematical Programs with Equilibrium Constraints*; [Scheel & Scholtes 2000](https://doi.org/10.1287/moor.25.1.1.15213), *Mathematical Programs with Complementarity Constraints: Stationarity, Optimality, and Sensitivity*; [Scholtes 2001](https://doi.org/10.1137/s1052623499361233), *Convergence Properties of a Regularization Scheme for Mathematical Programs with Complementarity Constraints*


### Complementarity Matrix Classes: N₀, P*, and Almost Copositive Matrices

`PaperLib.Optimization.Complementarity.MatrixClasses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/MatrixClasses.lean) · 34 public theorems · 4 definitions · 849 lines

This module develops fundamental matrix classes arising in the theory of Linear Complementarity Problems (`Complementarity.IsLCPSolution`), building on `Matrix.IsNMatrix` (`PaperLib.LinearAlgebra.Matrix.NMatrix`), `Matrix.IsCopositive` (`PaperLib.Optimization.Conic.StandardQuadratic.Basic` and `PaperLib.Optimization.Conic.CopositiveCone`), and `Matrix.IsQ0Matrix` (`PaperLib.Optimization.Complementarity.Q0Matrix`):

1. **N₀-matrices (`Matrix.IsN0Matrix`) and N₀-matrices of exact order `k` (`Matrix.IsN0MatrixOfExactOrder`)**: square matrices over partially ordered commutative rings whose nonempty finite principal minors are nonpositive, inclusion of N-matrices (`Matrix.IsNMatrix.isN0Matrix`), diagonal nonpositivity, determinant nonpositivity, transpose and injective principal submatrix closure, and `n × n` matrices (`1 ≤ k ≤ n`) whose principal submatrices of order `n - k` are N₀-matrices while all principal minors of order strictly greater than `n - k` are positive.
2. **P*-matrices (`Matrix.IsPStarMatrix`)**: finite real square matrices admitting a parameter `τ > 0` such that `(1 + τ) * ∑_{xᵢ(Ax)ᵢ > 0} xᵢ(Ax)ᵢ + ∑_{xᵢ(Ax)ᵢ ≤ 0} xᵢ(Ax)ᵢ ≥ 0` for all `x : ι → ℝ`, including inclusions of monotone matrices (`Complementarity.IsMonotoneMatrix`) and P-matrices (`Matrix.IsPMatrix`) via the Fiedler–Pták sign-reversal theorem and unit-sphere compactness.
3. **Copositive invariance and almost copositive (`Matrix.IsAlmostCopositive`) matrices**: invariance of `Matrix.IsCopositive` under transposition and injective principal submatrices, inclusion of monotone matrices, and non-copositive matrices whose proper principal submatrices are all copositive.
4. **Non-degenerate finite witnesses**: explicit `Fin 2` and `Fin 3` witnesses for `IsNMatrix`, `IsN0MatrixOfExactOrder`, `IsAlmostCopositive`, and `IsQ0Matrix` separating from `IsQMatrix`.

**Main declarations**

- `Matrix.IsN0Matrix`, `Matrix.isN0Matrix_def`, `Matrix.isN0Matrix_iff`, `Matrix.IsN0Matrix.principalMinor_nonpos`, `Matrix.IsNMatrix.isN0Matrix`, `Matrix.IsN0Matrix.diag_nonpos`, `Matrix.IsN0Matrix.det_nonpos`, `Matrix.IsN0Matrix.transpose`, `Matrix.isN0Matrix_transpose_iff`, `Matrix.IsN0Matrix.submatrix_injective`, `Matrix.IsN0Matrix.submatrix_equiv`.
- `Matrix.IsN0MatrixOfExactOrder`, `Matrix.isN0MatrixOfExactOrder_def`, `Matrix.isN0MatrixOfExactOrder_iff`, `Matrix.IsN0MatrixOfExactOrder.det_pos`, `Matrix.IsN0MatrixOfExactOrder.principalMinor_nonpos_of_card_le`.
- `Matrix.IsPStarMatrix`, `Matrix.isPStarMatrix_def`, `Matrix.isPStarMatrix_iff`, `Complementarity.IsMonotoneMatrix.isPStarMatrix`, `Matrix.IsPMatrix.isPStarMatrix`.
- `Complementarity.IsMonotoneMatrix.isCopositive`, `Matrix.IsCopositive.transpose`, `Matrix.isCopositive_transpose_iff`, `Matrix.IsCopositive.submatrix_injective`.
- `Matrix.IsAlmostCopositive`, `Matrix.isAlmostCopositive_def`, `Matrix.isAlmostCopositive_iff`, `Matrix.IsAlmostCopositive.not_isCopositive`, `Matrix.IsAlmostCopositive.diag_nonneg`.
- `Matrix.exists_isNMatrix_fin_two`, `Matrix.exists_isNMatrix_fin_three`, `Matrix.exists_isN0MatrixOfExactOrder_fin_two`, `Matrix.exists_isN0MatrixOfExactOrder_fin_three`, `Matrix.exists_isAlmostCopositive_fin_two`, `Matrix.exists_isAlmostCopositive_fin_three`, `Matrix.exists_isQ0Matrix_not_isQMatrix_fin_two`, `Matrix.exists_isQ0Matrix_not_isQMatrix_fin_three`.

**Literature-linked results**

- *theorem, close match* — Closure of `IsN0Matrix` under transposition and principal submatrices, inclusions of monotone and `P`-matrices inside `IsPStarMatrix` via Fiedler–Pták sign-reversal and unit-sphere compactness, copositive invariance, and `Fin 2`/`Fin 3` separating witnesses. (34 declarations; Cottle, Pang & Stone 2009; Kojima, Megiddo, Noma & Yoshise 1991)

**Sources**: [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Kojima, Megiddo, Noma & Yoshise 1991](https://doi.org/10.1007/3-540-54509-3), *A Unified Approach to Interior Point Algorithms for Linear Complementarity Problems*


### Horizontal Linear Complementarity: W-Property, Mixed-P, and Mixed-P₀ Matrices

`PaperLib.Optimization.Complementarity.MixedP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/MixedP.lean) · 56 public theorems · 7 definitions · 1,211 lines

Theory of column representatives, the `W`-property, and the mixed-`P` / mixed-`P₀` matrix classes for the Horizontal Linear Complementarity Problem (HLCP) `A x + B y + C z = q`, `x ≥ 0`, `y ≥ 0`, `x ⬝ᵥ y = 0` over finite real index types:

1. **Column representatives and the `W`-property (`Matrix.columnRep`, `Matrix.HasWProperty`)**: selection of columns from `W₀` on `s : Finset ι` and `W₁` off `s`, sign-consistency of all `2 ^ |ι|` column-representative determinants, symmetry (`Matrix.hasWProperty_symm`), single-matrix specialization (`Matrix.hasWProperty_self_iff`), and the pairwise-product characterization (`Matrix.hasWProperty_iff_forall_mul_pos`).
2. **Column convex combinations and multilinearity (`Matrix.convexComboCols`)**: indicator specialization (`Matrix.convexComboCols_indicator`), partition-of-unity weight sum (`Matrix.sum_prod_weight_eq_one`), multilinearity determinant expansion (`Matrix.det_convexComboCols`), and equivalence between `Matrix.HasWProperty` and determinant nonvanishing across the hypercube `[0, 1]^ι` (`Matrix.HasWProperty.det_convexComboCols_pos_or_neg`, `Matrix.HasWProperty.det_convexComboCols_ne_zero`, `Matrix.HasWProperty.isUnit_convexComboCols`, `Matrix.hasWProperty_iff_forall_det_convexComboCols_ne_zero`).
3. **Mixed-`P` and mixed-`P₀` triples (`Complementarity.IsMixedP`, `Complementarity.IsMixedP0`)**: kernel-sign-reversal definitions, inclusion `IsMixedP.isMixedP0`, column-representative injectivity, linear independence, and unit determinant (`Complementarity.IsMixedP.mulVec_injective_mixedColRep`, `Complementarity.IsMixedP.linearIndependent_cols_mixedColRep`, `Complementarity.IsMixedP.isUnit_det_mixedColRep`, `Complementarity.IsMixedP.isUnit_det_reindex_mixedColRep`).
4. **Interior-point Jacobian block and homotopy bridge**: exact equivalence between `Complementarity.IsMixedP0` and injectivity of the interior-point block matrix `Complementarity.interiorBlock` for all positive weight pairs `w, y > 0` (`Complementarity.isMixedP0_iff_forall_injective_interiorBlock`, `Complementarity.IsMixedP0.isUnit_det_interiorBlock`, `Complementarity.IsMixedP0.existsUnique_mulVec_interiorBlock`), together with the homotopy bridge from `Complementarity.IsMixedP A B C` to `Matrix.HasWProperty [A | C] [-B | C]` (`Complementarity.IsMixedP.hasWProperty`).
5. **Concrete witnesses and separations**: non-symmetric `Fin 2 × Fin 2` `HasWProperty` and non-`HasWProperty` pairs, `Fin 1`/`Fin 1` and `Fin 2`/`Fin 0` `IsMixedP` witnesses, a `Fin 1`/`Fin 0` `IsMixedP` triple whose column representative is not positive definite, and a separating `IsMixedP0` / `¬ IsMixedP` witness.

**Main declarations**

- `Matrix.columnRep`, `Matrix.columnRep_def`, `Matrix.columnRep_apply`, `Matrix.columnRep_apply_mem`, `Matrix.columnRep_apply_notMem`, `Matrix.columnRep_univ`, `Matrix.columnRep_empty`.
- `Matrix.HasWProperty`, `Matrix.hasWProperty_def`, `Matrix.hasWProperty_iff`, `Matrix.HasWProperty.det_ne_zero`, `Matrix.HasWProperty.isUnit`, `Matrix.hasWProperty_iff_forall_mul_pos`, `Matrix.hasWProperty_symm`, `Matrix.hasWProperty_self_iff`.
- `Matrix.convexComboCols`, `Matrix.convexComboCols_def`, `Matrix.convexComboCols_apply`, `Matrix.convexComboCols_indicator`, `Matrix.sum_prod_weight_eq_one`, `Matrix.det_convexComboCols`, `Matrix.HasWProperty.det_convexComboCols_pos_or_neg`, `Matrix.HasWProperty.det_convexComboCols_ne_zero`, `Matrix.HasWProperty.isUnit_convexComboCols`, `Matrix.hasWProperty_iff_forall_det_convexComboCols_ne_zero`.
- `Complementarity.IsMixedP`, `Complementarity.isMixedP_def`, `Complementarity.isMixedP_iff`, `Complementarity.IsMixedP.injective_C`, `Complementarity.IsMixedP.isMixedP0`, `Complementarity.IsMixedP0`, `Complementarity.isMixedP0_def`, `Complementarity.isMixedP0_iff`, `Complementarity.IsMixedP0.injective_C`.
- `Complementarity.mixedColRep`, `Complementarity.mixedColRep_def`, `Complementarity.mixedColRep_apply`, `Complementarity.IsMixedP.mulVec_injective_mixedColRep`, `Complementarity.IsMixedP.linearIndependent_cols_mixedColRep`, `Complementarity.IsMixedP.isUnit_det_mixedColRep`, `Complementarity.IsMixedP.isUnit_det_reindex_mixedColRep`.
- `Complementarity.interiorBlock`, `Complementarity.interiorBlock_def`, `Complementarity.isMixedP0_iff_forall_injective_interiorBlock`, `Complementarity.IsMixedP0.isUnit_det_reindex_interiorBlock`, `Complementarity.IsMixedP0.isUnit_det_interiorBlock`, `Complementarity.IsMixedP0.existsUnique_mulVec_interiorBlock`.
- `Complementarity.IsMixedP.hasWProperty`.
- `Matrix.exists_hasWProperty_not_isSymm_fin_two`, `Matrix.exists_not_hasWProperty_isUnit_fin_two`, `Complementarity.exists_isMixedP_fin_one_fin_one`, `Complementarity.exists_isMixedP_fin_two_fin_zero`, `Complementarity.exists_isMixedP_not_posDef_mixedColRep_fin_one`, `Complementarity.exists_isMixedP0_not_isMixedP`.

**Literature-linked results**

- *theorem, close match* — Multilinear determinant expansion `det(convexComboCols)` over `[0, 1]^ι` characterizing `HasWProperty`, column-representative nonsingularity under `IsMixedP`, and equivalence of `IsMixedP0` with interior-point HLCP Jacobian injectivity. (56 declarations; Sznajder & Gowda 1995; Zhang 1994; Kojima, Megiddo, Noma & Yoshise 1991)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Sznajder & Gowda 1995](https://doi.org/10.1016/0024-3795(93)00184-2), *Generalizations of P0- and P-properties; extended vertical and horizontal linear complementarity problems*; [Zhang 1994](https://doi.org/10.1137/0804012), *On the Convergence of a Class of Infeasible Interior-Point Methods for the Horizontal Linear Complementarity Problem*; [Kojima, Megiddo, Noma & Yoshise 1991](https://doi.org/10.1007/3-540-54509-3), *A Unified Approach to Interior Point Algorithms for Linear Complementarity Problems*


### Monotone Linear Complementarity Problems, Central Paths, and Principal Pivoting

`PaperLib.Optimization.Complementarity.MonotoneLCP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/MonotoneLCP.lean) · 36 public theorems · 11 definitions · 997 lines

Flags: 3 formalization caveats

Theory of non-symmetric monotone (positive semidefinite) Linear Complementarity Problems `LCP(M, q)` over finite index types `ι`:

1. **Monotone matrices (`IsMonotoneMatrix`)**: `∀ x, 0 ≤ x ⬝ᵥ (M *ᵥ x)`, equivalence with `IsMonotoneMapOn`, diagonal nonnegativity, and closure under transposition, addition, nonnegative scaling, and principal submatrices.
2. **Search-direction linear system and Hadamard bounds**: nonsingularity of `diagonal s + diagonal x * M`, unique solvability via `lcpSearchDirX`/`lcpSearchDirS`, and `E := ∑ i, a i ^ 2 / (x i * s i)` bounds on `dx ⬝ᵥ ds` and `dx * ds`.
3. **Weighted central path and solution set**: homotopy existence and uniqueness of `x i * (M *ᵥ x + q) i = c i` under strict feasibility, and solution-set compactness.
4. **Strict complementarity, principal pivoting, and resolvents**: nonsingularity of `M_{BB}`, `principalPivotTransform` action and monotonicity, and `ℓ₂` resolvent bounds for `‖A‖ * ν_D < 2`.
5. **Concrete `Fin 2` witnesses**: non-symmetric monotone `![![1, 2], ![-2, 0]]`, non-monotone `![![0, 1], ![1, 0]]`, and active central-path / principal-pivot witnesses.

**Main declarations**

- `IsMonotoneMatrix`, `isMonotoneMatrix_def`, `isMonotoneMatrix_iff`, `isMonotoneMatrix_iff_isMonotoneMapOn`, `IsMonotoneMatrix.dotProduct_sub_mulVec_sub_nonneg`, `IsMonotoneMatrix.diag_nonneg`, `IsMonotoneMatrix.transpose`, `isMonotoneMatrix_transpose_iff`, `IsMonotoneMatrix.add`, `IsMonotoneMatrix.smul`, `IsMonotoneMatrix.submatrix`.
- `isUnit_det_diagonal_add_diagonal_mul_of_isMonotoneMatrix`, `existsUnique_lcpSearchDir`, `lcpSearchDirX`, `lcpSearchDirX_def`, `lcpSearchDirX_apply`, `lcpSearchDirS`, `lcpSearchDirS_def`, `lcpSearchDirS_apply`, `lcpSearchDir_spec`, `lcpSearchDir_eq_of_spec`, `lcpSearchDir_dotProduct_nonneg`, `lcpSearchDir_dotProduct_le`, `lcpSearchDir_abs_mul_le`, `lcpSearchDir_sum_abs_mul_le`, `lcpSearchDir_sum_sq_mul_le`, `lcpSearchDir_l2_mul_le`, `lcpSearchDir_combined_le`.
- `existsUnique_weightedCentralPath`, `nonempty_and_isCompact_lcpSolutionSet_of_isMonotoneMatrix`.
- `isUnit_det_submatrix_posSupport_of_unique_strictComp`, `principalPivotTransform`, `principalPivotTransform_def`, `principalPivotTransform_one`, `principalPivotTransform_mulVec_eq`, `isMonotoneMatrix_principalPivotTransform`, `l2Norm_le_of_add_diagonal_mulVec_of_isMonotoneMatrix`, `l2Norm_le_of_add_diagonal_mulVec_of_isMonotoneMatrix_lt_one`.
- `witnesses_isMonotoneMatrix_fin_two`, `exists_weightedCentralPath_and_principalPivot_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Nonsingularity of `diagonal s + diagonal x * M` and Hadamard `dx · ds` bounds, homotopy existence and uniqueness of the weighted central path `x_i (M x + q)_i = c_i` under strict feasibility, and preservation of monotonicity under `principalPivotTransform`. (36 declarations; Cottle, Pang & Stone 2009; Kojima, Megiddo, Noma & Yoshise 1991; Cottle 1990)

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Kojima, Megiddo, Noma & Yoshise 1991](https://doi.org/10.1007/3-540-54509-3), *A Unified Approach to Interior Point Algorithms for Linear Complementarity Problems*; [Cottle 1990](https://doi.org/10.1007/bf01582264), *The principal pivoting method revisited*


### Orthant-Constrained Fritz John / KKT Optimality and Self-Dual NCP Recovery

`PaperLib.Optimization.Complementarity.OrthantKKT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/OrthantKKT.lean) · 59 public theorems · 9 definitions · 958 lines

First-order necessary optimality conditions (Fritz John and KKT multipliers) for smooth optimization on orthant-constrained sets `{x : ι → ℝ | (∀ i, 0 ≤ x i) ∧ (∀ j, 0 ≤ g x j)}` via an exact exterior quadratic penalty proof, together with Cottle's self-dual complementarity inequalities and unconditional recovery of `Complementarity.IsNCPSolution` at local minima of `x ↦ x ⬝ᵥ g x` when the Jacobian is a P-matrix (no constraint qualification required).

**Main declarations**

- **Feasible set & multipliers**: `orthantConstrainedSet`, `IsOrthantFritzJohnMultiplier`, `IsOrthantKKTMultiplier`, `SatisfiesOrthantMFCQ`, `toFritzJohn`, `toKKT_of_pos`, `isOrthantFritzJohnMultiplier_one_iff`, `lam_pos_of_mfcq`.
- **Penalty & derivatives**: `halfNegSq`, `hasDerivAt_halfNegSq`, `gradientVec`, `dotProduct_gradientVec`, `jacobianOfFDeriv`, `jacobianOfFDeriv_mulVec`, `dotProductCLM`.
- **Necessary optimality**: `exists_isOrthantFritzJohnMultiplier_of_isLocalMinOn` (`_contDiffAt`), `exists_isOrthantKKTMultiplier_of_isLocalMinOn_of_mfcq` (`_contDiffAt_of_mfcq`).
- **Self-dual recovery**: `hasFDerivAt_dotProduct_self`, `gradientVec_fderiv_dotProduct_self`, `selfDual_{left_mul,right_mul,componentwise,dotProduct}_nonpos` (Fritz John & KKT), `isNCPSolution_of_fritzJohn_of_isPMatrix`, `isNCPSolution_of_fritzJohn_of_posDef`, `isNCPSolution_of_kkt_of_isPMatrix`, `isNCPSolution_of_isLocalMinOn_dotProduct_of_isPMatrix` (`_contDiffAt_of_isPMatrix`), `isNCPSolution_of_isLocalMinOn_dotProduct_of_posDef` (`_contDiffAt_of_posDef`).
- **`Fin 2` witnesses**: `exists_mem_and_not_mem_orthantConstrainedSet_fin_two`, `exists_isOrthantKKTMultiplier_and_fritzJohn_fin_two`, `exists_not_isOrthantFritzJohnMultiplier_and_kkt_fin_two`, `exists_satisfiesOrthantMFCQ_active_fin_two`, `exists_fritzJohn_zero_not_mfcq_not_kkt_fin_two`.

**Literature-linked results**

- *theorem, close match* — Exterior-penalty proof of Fritz John and MFCQ-KKT necessary optimality on orthant-constrained sets, Cottle self-dual complementarity inequalities, and CQ-free recovery of `IsNCPSolution` at local minima of `x ⬝ᵥ g(x)` when `D g(x)` is a `P`-matrix. (59 declarations; Cottle, Pang & Stone 2009; Arrow, Hurwicz & Uzawa 1961; Karamardian 1972)

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Arrow, Hurwicz & Uzawa 1961](https://doi.org/10.1002/nav.3800080206), *Constraint qualifications in maximization problems*; [Karamardian 1972](https://doi.org/10.1007/bf01584538), *The complementarity problem*


### Pareto Eigenvalue Complementarity and Supportwise Decomposition

`PaperLib.Optimization.Complementarity.ParetoEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ParetoEigenvalue.lean) · 43 public theorems · 7 definitions · 666 lines

This module develops Pareto eigenvalues (`Matrix.IsParetoEigenvalue`, `Matrix.paretoSpectrum`) for real square matrices over finite index types, Seeger's supportwise production decomposition (`Matrix.ProducesPareto`, `Matrix.paretoSupportSpectrum`), characteristic-polynomial root bounds and finiteness, and Baillon–Seeger regular supportwise production (`Matrix.RegularlyProducesPareto`, `Matrix.IsRegularParetoEigenvalue`, `Matrix.regularParetoSpectrum`) under standard Lean axioms.

**Main declarations**

- `Matrix.IsParetoEigenvalue`, `Matrix.isParetoEigenvalue_iff_exists_isLCPSolution`, `Matrix.paretoSpectrum`, `Matrix.paretoSpectrum_isEmpty`, `Matrix.paretoSpectrum_zero`, `Matrix.paretoSpectrum_one`.
- `Matrix.ProducesPareto`, `Matrix.paretoSupportSpectrum`, `Matrix.producesPareto_singleton_iff`, `Matrix.producesPareto_univ_iff`, `Matrix.isParetoEigenvalue_iff_exists_producesPareto`, `Matrix.paretoSpectrum_eq_iUnion`, `Matrix.ProducesPareto.submatrix_embedding`, `Matrix.isRoot_charpoly_of_producesPareto`, `Matrix.mem_roots_charpoly_of_producesPareto`, `Matrix.finite_paretoSupportSpectrum`, `Matrix.ncard_paretoSupportSpectrum_le_card`, `Matrix.finite_paretoSpectrum`, `Matrix.instFiniteParetoSpectrum`.
- `Matrix.RegularlyProducesPareto`, `Matrix.regularlyProducesPareto_singleton_iff`, `Matrix.regularlyProducesPareto_univ_iff`, `Matrix.regularlyProducesPareto_iff_forall_pos_eigenvector`, `Matrix.IsRegularParetoEigenvalue`, `Matrix.regularParetoSpectrum`, `Matrix.regularParetoSpectrum_subset_paretoSpectrum`, `Matrix.finite_regularParetoSpectrum`, `Matrix.instFiniteRegularParetoSpectrum`.
- `Matrix.producesPareto_one_fin_two`, `Matrix.regularParetoSpectrum_one_fin_two`.

**Literature-linked results**

- *theorem, close match* — LCP reformulation of Pareto eigenvalues, supportwise decomposition `paretoSpectrum A = ⋃_J paretoSupportSpectrum A J` into principal-submatrix characteristic roots, cardinality bound `≤ |J|`, and finiteness of `paretoSpectrum A`. (43 declarations; Seeger 1999; Facchinei & Pang 2003)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Seeger 1999](https://doi.org/10.1016/s0024-3795(99)00004-x), *Eigenvalue analysis of equilibrium processes defined by linear complementarity conditions*; [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*


### Pareto Eigenvalue Gauge Symmetries and Baillon–Seeger Supportwise Stability

`PaperLib.Optimization.Complementarity.ParetoStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ParetoStability.lean) · 32 public theorems · 1 definitions · 891 lines

This module establishes gauge invariances of Pareto eigenvalues and supportwise Pareto production under index bijections, positive diagonal similarities, and positive affine transformations, proves Jacobi's characteristic-polynomial derivative trace identity and the adjugate column certificate for regular production, and derives Baillon–Seeger supportwise lower stability under small matrix perturbations under standard Lean axioms.

**Main declarations**

- Gauge invariances: `Matrix.isParetoEigenvalue_submatrix_equiv_iff`, `Matrix.paretoSpectrum_submatrix_equiv`, `Matrix.producesPareto_submatrix_equiv_iff`, `Matrix.regularlyProducesPareto_submatrix_equiv_iff`, `Matrix.paretoSupportSpectrum_submatrix_equiv`, `Matrix.isRegularParetoEigenvalue_submatrix_equiv_iff`, `Matrix.regularParetoSpectrum_submatrix_equiv`, `Matrix.producesPareto_inv_diagonal_mul_diagonal_iff`, `Matrix.regularlyProducesPareto_inv_diagonal_mul_diagonal_iff`, `Matrix.paretoSupportSpectrum_inv_diagonal_mul_diagonal`, `Matrix.isParetoEigenvalue_inv_diagonal_mul_diagonal_iff`, `Matrix.isRegularParetoEigenvalue_inv_diagonal_mul_diagonal_iff`, `Matrix.paretoSpectrum_inv_diagonal_mul_diagonal`, `Matrix.regularParetoSpectrum_inv_diagonal_mul_diagonal`, `Matrix.producesPareto_smul_add_smul_one_iff`, `Matrix.regularlyProducesPareto_smul_add_smul_one_iff`, `Matrix.paretoSupportSpectrum_smul_add_smul_one`, `Matrix.isParetoEigenvalue_smul_add_smul_one_iff`, `Matrix.isRegularParetoEigenvalue_smul_add_smul_one_iff`, `Matrix.paretoSpectrum_smul_add_smul_one`, `Matrix.regularParetoSpectrum_smul_add_smul_one`, `Matrix.producesPareto_smul_inv_diagonal_submatrix_add_iff`, `Matrix.regularlyProducesPareto_smul_inv_diagonal_submatrix_add_iff`, `Matrix.paretoSupportSpectrum_smul_inv_diagonal_submatrix_add`, `Matrix.regularParetoSpectrum_smul_inv_diagonal_submatrix_add`, `Matrix.paretoSpectrum_smul_inv_diagonal_submatrix_add`.
- Adjugate certificate and supportwise lower stability: `Matrix.regularlyProducesPareto_of_adjugate`, `Matrix.exists_open_nhds_regularlyProducesPareto`.
- Non-degenerate `2 × 2` benchmark: `Matrix.paretoSpectrum_of_zero_one_one_two`, `Matrix.regularParetoSpectrum_of_zero_one_one_two`, `Matrix.ncard_regularParetoSpectrum_of_zero_one_one_two`, `Matrix.ncard_paretoSpectrum_of_zero_one_one_two`.

**Literature-linked results**

- *theorem, close match* — Gauge invariance of Pareto and regular Pareto spectra under permutations, positive diagonal similarities, and positive affine shifts, Jacobi's characteristic-polynomial derivative trace identity, and Baillon–Seeger supportwise lower semicontinuity under small matrix perturbations. (32 declarations; Seeger 1999; Berman & Plemmons 1994)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Seeger 1999](https://doi.org/10.1016/s0024-3795(99)00004-x), *Eigenvalue analysis of equilibrium processes defined by linear complementarity conditions*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*


### Positively Bounded Principal Minors, Gale–Nikaido, Cottle, and Berman–Plemmons

`PaperLib.Optimization.Complementarity.PositivelyBounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/PositivelyBounded.lean) · 25 public theorems · 3 definitions · 947 lines

Positively bounded principal minors, coordinate Jacobian matrices, the Gale–Nikaido univalence theorem, Cottle's theorem (1966) for nonlinear complementarity problems, and the Berman–Plemmons linear complementarity characterization of P-matrices.

**Main declarations**

- `Matrix.HasPositivelyBoundedPrincipalMinors`, `Matrix.hasPositivelyBoundedPrincipalMinors_def`, `Matrix.hasPositivelyBoundedPrincipalMinors_iff`, `Matrix.HasPositivelyBoundedPrincipalMinors.isPMatrix`, `Matrix.HasPositivelyBoundedPrincipalMinors.submatrix_injective`, `Matrix.HasPositivelyBoundedPrincipalMinors.transpose`, `Matrix.IsPMatrix.exists_hasPositivelyBoundedPrincipalMinors`.
- `Matrix.IsSymm.posDef_of_isPMatrix`, `Matrix.IsSymm.isPMatrix_iff_posDef`, `Matrix.IsPMatrix.exists_pos_mulVec_pos`.
- `Complementarity.jacobianMatrix`, `Complementarity.jacobianMatrix_def`, `Complementarity.jacobianMatrix_apply`, `Complementarity.jacobianMatrix_mulVec`, `Complementarity.jacobianMatrix_of_hasFDerivAt`, `Complementarity.jacobianMatrix_affine`.
- `Complementarity.exists_mul_sub_pos_of_isPMatrix_jacobian`, `Complementarity.exists_mul_sub_pos_on_nonneg_of_isPMatrix_jacobian`, `Complementarity.eq_of_isNCPSolution_of_isPMatrix_jacobian`, `Complementarity.existsUnique_isNCPSolution_of_hasPositivelyBoundedPrincipalMinors`.
- `Matrix.IsPMatrix.existsUnique_isLCPSolution`, `Matrix.isPMatrix_of_forall_subsingleton_isLCPSolution`, `Matrix.isPMatrix_of_forall_existsUnique_isLCPSolution`, `Matrix.isPMatrix_iff_forall_existsUnique_isLCPSolution`, `Matrix.isPMatrix_tfae`.
- `Matrix.exists_hasPositivelyBoundedPrincipalMinors_not_isSymm_fin_two`, `Matrix.exists_not_hasPositivelyBoundedPrincipalMinors_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Gale–Nikaido sign-reversal univalence theorem on the nonnegative orthant, Cottle's global unique solvability of `NCP(f)` under `HasPositivelyBoundedPrincipalMinors (Df(x))`, and the Samelson–Thrall–Wesler / Berman–Plemmons equivalence `M.IsPMatrix ↔ ∀ q, ∃! z, IsLCPSolution M q z`. (25 declarations; Gale & Nikaido 1965; Cottle, Pang & Stone 2009; Berman & Plemmons 1994; Moré 1974)

**Sources**: [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Gale & Nikaido 1965](https://doi.org/10.1007/bf01360282), *The Jacobian matrix and global univalence of mappings*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Moré 1974](https://doi.org/10.1007/bf01580248), *Classes of functions and feasibility conditions in nonlinear complementarity problems*


### Solvable Cones, Q₀-Matrices, and Polyhedral Monotone Solution Sets

`PaperLib.Optimization.Complementarity.Q0Matrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/Q0Matrix.lean) · 43 public theorems · 4 definitions · 625 lines

Feasible and solvable cones for linear complementarity problems `LCP(M, q)`, the class of Q₀-matrices (`Matrix.IsQ0Matrix`) and its convex-cone characterization (Cottle, Pang, and Stone), and the symmetric-part kernel and polyhedral solution-set structure of non-symmetric monotone linear complementarity problems:

1. **Feasible and solvable cones (`IsLCPFeasible`, `lcpFeasibleCone`, `lcpSolvableCone`)**: feasibility `z ≥ 0 ∧ M *ᵥ z + q ≥ 0`, conical scaling and convexity of `lcpFeasibleCone M`, inclusion `lcpSolvableCone M ⊆ lcpFeasibleCone M`, and solvable generators `q ≥ 0` and `-(M *ᵥ z)` (`z ≥ 0`).
2. **Q₀-matrices (`Matrix.IsQ0Matrix`) and convex solvable cones**: equivalence with `lcpSolvableCone M = lcpFeasibleCone M`, inclusions from `IsQMatrix` and `IsPMatrix`, positive diagonal scaling and permutation invariances, `M.IsQ0Matrix ↔ Convex ℝ (lcpSolvableCone M)`, and `isQ0Matrix_zero`.
3. **Symmetric-part kernel and polyhedral monotone solution sets**: inclusion `Matrix.PosSemidef.isMonotoneMatrix`, kernel equivalence `x ⬝ᵥ (M *ᵥ x) = 0 ↔ (M + Mᵀ) *ᵥ x = 0` for monotone `M`, cross-complementarity and invariant differences across solutions, and the polyhedral characterization of `{z | IsLCPSolution M q z}`.
4. **Concrete `Fin 2` witnesses**: `0` separating `IsQ0Matrix` from `IsQMatrix`, `Matrix.of ![![0, 0], ![1, 0]]` refuting `IsQ0Matrix` via non-convexity of `lcpSolvableCone`, and `Matrix.of ![![1, 1], ![-1, 0]]` exhibiting a non-symmetric monotone polyhedral solution ray.

**Main declarations**

- `Complementarity.IsLCPFeasible`, `Complementarity.isLCPFeasible_def`, `Complementarity.isLCPFeasible_iff`, `Complementarity.IsLCPFeasible.nonneg`, `Complementarity.IsLCPFeasible.map_nonneg`, `Complementarity.IsLCPSolution.isLCPFeasible`.
- `Complementarity.lcpFeasibleCone`, `Complementarity.lcpFeasibleCone_def`, `Complementarity.mem_lcpFeasibleCone_iff`, `Complementarity.zero_mem_lcpFeasibleCone`, `Complementarity.smul_mem_lcpFeasibleCone`, `Complementarity.convex_lcpFeasibleCone`, `Complementarity.lcpSolvableCone`, `Complementarity.lcpSolvableCone_def`, `Complementarity.mem_lcpSolvableCone_iff`, `Complementarity.lcpSolvableCone_subset_lcpFeasibleCone`, `Complementarity.zero_mem_lcpSolvableCone`, `Complementarity.smul_mem_lcpSolvableCone`, `Complementarity.mem_lcpSolvableCone_of_nonneg`, `Complementarity.neg_mulVec_mem_lcpSolvableCone`.
- `Matrix.IsQ0Matrix`, `Matrix.isQ0Matrix_def`, `Matrix.isQ0Matrix_iff`, `Matrix.IsQ0Matrix.exists_isLCPSolution`, `Matrix.isQ0Matrix_iff_lcpSolvableCone_eq_lcpFeasibleCone`, `Matrix.IsQMatrix.isQ0Matrix`, `Matrix.IsPMatrix.isQ0Matrix`, `Matrix.isQ0Matrix_diagonal_mul_iff`, `Matrix.IsQ0Matrix.diagonal_mul`, `Matrix.isQ0Matrix_mul_diagonal_iff`, `Matrix.IsQ0Matrix.mul_diagonal`, `Matrix.isQ0Matrix_submatrix_equiv_iff`, `Matrix.IsQ0Matrix.submatrix_equiv`, `Matrix.isQ0Matrix_iff_convex_lcpSolvableCone`, `Matrix.isQ0Matrix_zero`, `Matrix.PosSemidef.isMonotoneMatrix`.
- `Complementarity.IsMonotoneMatrix.dotProduct_mulVec_eq_zero_iff`, `Complementarity.IsMonotoneMatrix.dotProduct_add_eq_zero_of_isLCPSolution`, `Complementarity.IsMonotoneMatrix.coord_add_eq_zero_of_isLCPSolution`, `Complementarity.IsMonotoneMatrix.add_transpose_mulVec_sub_eq_zero_of_isLCPSolution`, `Complementarity.IsMonotoneMatrix.dotProduct_sub_eq_zero_of_isLCPSolution`, `Complementarity.IsMonotoneMatrix.isLCPSolution_iff_polyhedral`, `Complementarity.IsMonotoneMatrix.lcpSolutionSet_eq_polyhedron`, `Complementarity.IsMonotoneMatrix.convex_lcpSolutionSet`.
- `Complementarity.exists_isQ0Matrix_not_isQMatrix_fin_two`, `Complementarity.exists_not_isQ0Matrix_not_convex_lcpSolvableCone_fin_two`, `Complementarity.exists_monotone_multi_solution_polyhedral_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Cottle–Pang–Stone equivalence `M.IsQ0Matrix ↔ lcpSolvableCone M = lcpFeasibleCone M ↔ Convex ℝ (lcpSolvableCone M)`, symmetric-part kernel identity `x ⬝ᵥ M x = 0 ↔ (M + Mᵀ) x = 0` for monotone `M`, and polyhedrality of monotone LCP solution sets. (43 declarations; Cottle, Pang & Stone 2009; Cottle 1990)

**Sources**: [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Cottle 1990](https://doi.org/10.1007/bf01582264), *The principal pivoting method revisited*


### Q-Matrices, R₀-Matrices, and Complementary Cone Arrangements

`PaperLib.Optimization.Complementarity.QMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/QMatrix.lean) · 67 public theorems · 8 definitions · 899 lines

This module develops Q-matrices (`Matrix.IsQMatrix`), R₀-matrices (`Matrix.IsR0Matrix`), positive diagonal scaling and permutation invariances, Murty's nonnegative Q-matrix theorem (1972), complementary cones (`Complementarity.complementaryCone`), generalized lines (`Complementarity.genLine`) and their Minkowski-sum identity, complementary-cone, ray, and unit-sphere covering characterizations of `LCP(M, q)` and `Matrix.IsQMatrix`, and the Ghorbal–Kozaily `3 × 3` matrix separating `IsQMatrix` from `IsR0Matrix`.

**Main declarations**

- `Matrix.IsQMatrix`, `Matrix.isQMatrix_def`, `Matrix.isQMatrix_iff`, `Matrix.isLCPSolution_zero_zero`, `Matrix.IsR0Matrix`, `Matrix.isR0Matrix_def`, `Matrix.isR0Matrix_iff`, `Matrix.isR0Matrix_iff_existsUnique_zero`.
- `Matrix.IsPMatrix.isQMatrix`, `Matrix.IsPMatrix.isR0Matrix`, `Matrix.isQMatrix_diagonal_mul_iff`, `Matrix.isQMatrix_mul_diagonal_iff`, `Matrix.isR0Matrix_diagonal_mul_iff`, `Matrix.isR0Matrix_mul_diagonal_iff`, `Matrix.isQMatrix_submatrix_equiv_iff`, `Matrix.isR0Matrix_submatrix_equiv_iff`, `Matrix.isR0Matrix_of_nonneg_of_diag_pos`, `Matrix.isQMatrix_iff_diag_pos_of_nonneg`.
- `Complementarity.compGenerator`, `Complementarity.complementaryCone`, `Complementarity.mem_complementaryCone_iff`, `Complementarity.IsNondegenerateCone`, `Complementarity.IsNondegeneratePair`, `Complementarity.lineal_complementaryCone_eq_bot_of_isNondegenerateCone`.
- `Complementarity.genLine`, `Complementarity.genLine_eq_union_rays`, `Complementarity.iUnion_complementaryCone_eq_setOf_sum_genLine`, `Complementarity.iUnion_complementaryCone_eq_sum_genLine`.
- `Complementarity.exists_isLCPSolution_iff_mem_iUnion_complementaryCone`, `Matrix.isQMatrix_iff_iUnion_complementaryCone_eq_univ`, `Complementarity.exists_isLCPSolution_iff_mem_iUnion_euclidean_complementaryCone`, `Matrix.isQMatrix_iff_iUnion_euclidean_complementaryCone_eq_univ`, `Matrix.isQMatrix_iff_sphere_subset_iUnion_euclidean_complementaryCone`.
- `Complementarity.complementaryCone_congr_sameRay`, `Complementarity.complementaryCone_smul_pos`, `Complementarity.norm_inv_smul_mem_sphere`, `Complementarity.complementaryCone_norm_inv_smul`, `Complementarity.iUnion_complementaryCone_eq_univ_iff_sphere_subset`, `Complementarity.iUnion_complementaryCone_eq_univ_iff_sphere_subset_norm_inv_smul`.
- `Matrix.isQMatrix_one`, `Matrix.not_isQMatrix_neg_one`, `Matrix.isR0Matrix_one`, `Matrix.isR0Matrix_neg_one`, `Matrix.not_isR0Matrix_zero`, `Matrix.not_isQMatrix_zero`, `Complementarity.isNondegeneratePair_single_neg_single`, `Complementarity.ghorbalKozailyMatrix`, `Complementarity.not_isR0Matrix_ghorbalKozailyMatrix`, `Complementarity.lineal_complementaryCone_ghorbalKozailyMatrix_ne_bot`, `Complementarity.isQMatrix_ghorbalKozailyMatrix`.

**Literature-linked results**

- *theorem, close match* — Scaling and permutation invariances of `Q`- and `R₀`-matrices, Murty's theorem (`M ≥ 0` is a `Q`-matrix iff `diag M > 0`), Minkowski-sum and complementary-cone covering characterizations `⋃_J pos(C_J) = ℝ^ι`, and a `3 × 3` matrix separating `IsQMatrix` from `IsR0Matrix`. (67 declarations; Cottle, Pang & Stone 2009; Karamardian 1972; Mangasarian & Ren 1994)

**Sources**: [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Karamardian 1972](https://doi.org/10.1007/bf01584538), *The complementarity problem*; [Mangasarian & Ren 1994](https://doi.org/10.1007/bf01581148), *New improved error bounds for the linear complementarity problem*


### Positive-Linear Independence, MPECs, and Scholtes Global Relaxation

`PaperLib.Optimization.Complementarity.ScholtesRelaxation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ScholtesRelaxation.lean) · 68 public theorems · 15 definitions · 1,328 lines

This module develops positive-linear independence, Mathematical Programs with Equilibrium Constraints (MPECs), C-stationarity, MPEC-MFCQ, and the Scholtes global relaxation scheme under standard Lean axioms:

1. **Positive-linear independence (`Complementarity.PositiveLinearIndependent`)**: Motzkin–Farkas primal-dual characterization `positiveLinearIndependent_iff_exists_pos_apply` on `StrongDual ℝ E` in arbitrary real seminormed spaces, Hilbert-space inner-product and gradient characterizations, and exact equivalence with `Optimization.NonlinearProgram.HasMFCQ` for inequality-only programs.
2. **MPECs, complementarity index sets, C-stationarity, and MPEC-MFCQ (`Complementarity.MPEC`)**: feasibility equivalences (minimum and dot-product formulations plus bridge to `Complementarity.IsNCPSolution`), the partition into `indexG`, `indexH`, and `indexGH`, Clarke stationarity (`MPEC.IsCStationary`), and MPEC-MFCQ (`MPEC.HasMPECMFCQ`) with gradient and positive-linear independence characterizations.
3. **Scholtes global relaxation (`MPEC.scholtesNLP`)**: embedding an MPEC as a family of inequality-constrained nonlinear programs parameterized by `t : ℝ`, with feasibility and product-constraint Fréchet derivative formulas.
4. **Affine MPEC convergence and local regularity (Scholtes; Hoheisel–Kanzow–Schwartz)**: closedness of finitely generated pointed cones (`isClosed_pointedCone_of_fg`), local persistence of `HasMFCQ` for `P.scholtesNLP t` under `P.HasMPECMFCQ` (`MPEC.exists_nhds_hasMFCQ_scholtesNLP_of_hasMPECMFCQ`), and C-stationarity of limit points of relaxed KKT sequences (`MPEC.isCStationary_of_tendsto_isKKTPoint_scholtesNLP`).
5. **Concrete `EuclideanSpace ℝ (Fin 2)` witnesses**: biactive affine MPEC satisfying MPEC-MFCQ, C-stationarity, and local relaxed MFCQ; failure of MPEC-MFCQ for opposing active constraints; and a feasible biactive point satisfying MPEC-MFCQ while failing C-stationarity.

**Public declarations** (extracted from source; the module docstring lists none)

`PositiveLinearIndependent`, `positiveLinearIndependent_def`, `positiveLinearIndependent_iff`, `not_positiveLinearIndependent_iff`, `PositiveLinearIndependent.comp`, `positiveLinearIndependent_of_exists_pos_apply`, `positiveLinearIndependent_iff_exists_pos_apply`, `positiveLinearIndependent_iff_exists_pos_inner`, `positiveLinearIndependent_iff_gradient`, `hasMFCQ_empty_iff_positiveLinearIndependent_subtype`, `hasMFCQ_empty_iff_positiveLinearIndependent`, `isClosed_pointedCone_of_fg`, `positiveLinearIndependent`, `MPEC`, `IsFeasible`, `isFeasible_def`, `isFeasible_iff`, `feasibleSet`, `feasibleSet_def`, `mem_feasibleSet_iff`, `isFeasible_iff_min_eq_zero`, `isFeasible_iff_dotProduct`, `isFeasible_iff_isNCPSolution`, `indexG`, `indexG_def`, `mem_indexG_iff`, `indexH`, `indexH_def`, `mem_indexH_iff`, `indexGH`, `indexGH_def`, `mem_indexGH_iff`, `disjoint_indexG_indexH`, `disjoint_indexG_indexGH`, `disjoint_indexH_indexGH`, `mem_index_trichotomy`, `indexG_union_indexH_union_indexGH`, `mem_indexG_union_indexGH_iff`, `mem_indexH_union_indexGH_iff`, `IsCStationary` …

**Literature-linked results**

- *theorem, exact match* — Motzkin–Farkas characterization of `PositiveLinearIndependent` and equivalence with NLP `HasMFCQ`, closedness of finitely generated pointed cones, neighborhood persistence of `HasMFCQ` for `scholtesNLP t` under `HasMPECMFCQ`, and C-stationarity of relaxed KKT limit points. (68 declarations; Scholtes 2001; Hoheisel, Kanzow & Schwartz 2013; Scheel & Scholtes 2000)

**Sources**: [Luo, Pang & Ralph 1996](https://doi.org/10.1017/cbo9780511983658), *Mathematical Programs with Equilibrium Constraints*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Scholtes 2001](https://doi.org/10.1137/s1052623499361233), *Convergence Properties of a Regularization Scheme for Mathematical Programs with Complementarity Constraints*; [Hoheisel, Kanzow & Schwartz 2013](https://doi.org/10.1007/s10107-011-0488-5), *Theoretical and numerical comparison of relaxation methods for mathematical programs with complementarity constraints*; [Scheel & Scholtes 2000](https://doi.org/10.1287/moor.25.1.1.15213), *Mathematical Programs with Complementarity Constraints: Stationarity, Optimality, and Sensitivity*


### Scholtes Global Relaxation Convergence under MPEC-MFCQ

`PaperLib.Optimization.Complementarity.ScholtesRelaxationExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/ScholtesRelaxationExt.lean) · 5 public theorems · 2 definitions · 983 lines

Convergence of Scholtes global relaxation iterates (`P.scholtesRelaxation (τ k)`) to Clarke stationarity under `HasMPECMFCQ`:

1. **General `ε_k`-inexact Scholtes KKT convergence**: any accumulation point of `ε_k`-inexact KKT points of `P.scholtesRelaxation (τ k)` with `τ k → 0+` and `ε = O(τ^2)` at which `HasMPECMFCQ` holds and the objective and constraint derivatives are continuous is MPEC-feasible and Clarke stationary (`isCStationary_of_scholtes_inexact_of_continuousAt_of_hasMPECMFCQ`), together with $C^1$ (`isCStationary_of_scholtes_inexact_of_hasMPECMFCQ`), explicit quadratic-bound (`isCStationary_of_scholtes_inexact_of_le_sq_of_hasMPECMFCQ`), and exact-KKT (`isCStationary_of_scholtes_kkt_of_hasMPECMFCQ`) specializations.
2. **Sharpness witness on `EuclideanSpace ℝ (Fin 2)`**: a smooth MPEC satisfying `HasRelaxedMPECMFCQ` (but not `HasMPECMFCQ`) whose exact Scholtes KKT sequence converges to a feasible point that is not even weakly stationary.

**Public declarations** (extracted from source; the module docstring lists none)

`isCStationary_of_scholtes_inexact_of_continuousAt_of_hasMPECMFCQ`, `isCStationary_of_scholtes_inexact_of_hasMPECMFCQ`, `isCStationary_of_scholtes_inexact_of_le_sq_of_hasMPECMFCQ`, `isCStationary_of_scholtes_kkt_of_hasMPECMFCQ`, `exists_hasRelaxedMPECMFCQ_scholtes_kkt_tendsto_not_isWStationary_fin2`

**Literature-linked results**

- *theorem, exact match* — Convergence of `ε_k`-inexact Scholtes KKT iterates (`τ_k → 0⁺`, `ε_k = O(τ_k^2)`) to MPEC-feasible Clarke-stationary points under `HasMPECMFCQ`, together with a planar sharpness counterexample under `HasRelaxedMPECMFCQ` alone. (5 declarations; Kanzow & Schwartz 2015; Scholtes 2001; Hoheisel, Kanzow & Schwartz 2013; Scholtes & Stöhr 1999)

**Sources**: [Luo, Pang & Ralph 1996](https://doi.org/10.1017/cbo9780511983658), *Mathematical Programs with Equilibrium Constraints*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Kanzow & Schwartz 2015](https://doi.org/10.1287/moor.2014.0667), *The Price of Inexactness: Convergence Properties of Relaxation Methods for Mathematical Programs with Complementarity Constraints Revisited*; [Scholtes 2001](https://doi.org/10.1137/s1052623499361233), *Convergence Properties of a Regularization Scheme for Mathematical Programs with Complementarity Constraints*; [Hoheisel, Kanzow & Schwartz 2013](https://doi.org/10.1007/s10107-011-0488-5), *Theoretical and numerical comparison of relaxation methods for mathematical programs with complementarity constraints*; [Scholtes & Stöhr 1999](https://doi.org/10.1137/s0363012996306121), *Exact Penalization of Mathematical Programs with Equilibrium Constraints*


### Smoothed Fischer–Burmeister Complementarity Functions and Merit Functionals

`PaperLib.Optimization.Complementarity.SmoothedFischerBurmeister` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/SmoothedFischerBurmeister.lean) · 81 public theorems · 3 definitions · 1,227 lines

This module develops the Kanzow (1996) / Chen–Chen–Kanzow (2000) smoothed Fischer–Burmeister complementarity function `Complementarity.smoothedFischerBurmeister`, together with its vector lift `Complementarity.smoothedFischerBurmeisterVec` and squared merit functional `Complementarity.smoothedFischerBurmeisterMerit`, extending the unsmoothed theory in `PaperLib/Optimization/Complementarity/FischerBurmeister.lean`:

1. **Scalar smoothed Fischer–Burmeister map**: definition `φ_μ(a, b) = √(a ^ 2 + b ^ 2 + 2 * μ) - (a + b)`, reduction to `fischerBurmeister` at `μ = 0`, symmetry, sign characterizations, exact positive-parameter root equivalence (`0 < a ∧ 0 < b ∧ a * b = μ`), uniform `√(2 * μ)` approximation to `fischerBurmeister`, and convergence as `μ → 0⁺`.
2. **Higher smoothness, exact derivatives, and global gradient Lipschitzness**: arbitrary-order `ContDiff ℝ n` regularity (including `C^ω` / `C^∞`) for `0 < μ`, exact Fréchet and partial derivative formulas (including the negated-argument complementarity form `(u, -g)`), strict derivative bounds in `(-2, 0)` (and `(0, 2)` for the negated second argument), global `(1 + √2)`-Lipschitz continuity of `φ_μ`, and global `(1 / √(2 * μ))`-Lipschitz continuity of `fderiv ℝ φ_μ` on `EuclideanSpace ℝ (Fin 2)`.
3. **Vector map and merit functional**: coordinatewise vector lift `smoothedFischerBurmeisterVec` with positive-parameter root characterization, explicit `ℓ²` error bound `√(Fintype.card ι * (2 * μ))`, and `Tendsto` convergence as `μ → 0⁺`; squared merit functional `smoothedFischerBurmeisterMerit` with nonnegativity, zero-merit equivalence, convergence as `μ → 0⁺`, and `ContDiff` / `HasFDerivAt` regularity on `EuclideanSpace ℝ ι` and `(ι → ℝ)`.
4. **Separation witnesses**: explicit `Fin 2` and scalar witnesses demonstrating positive-parameter interior roots (`(1, 1)` at `μ = 1`), exclusion of boundary roots (`(1, 0)` for `μ > 0`), and origin Fréchet differentiability contrast with `not_differentiableAt_fischerBurmeister_zero`.

**Main declarations**

- Scalar map & approximation: `Complementarity.smoothedFischerBurmeister`, `Complementarity.smoothedFischerBurmeister_def`, `Complementarity.smoothedFischerBurmeister_zero_param`, `Complementarity.smoothedFischerBurmeister_comm`, `Complementarity.smoothedFischerBurmeister_zero_left`, `Complementarity.smoothedFischerBurmeister_zero_right`, `Complementarity.smoothedFischerBurmeister_zero_zero`, `Complementarity.smoothedFischerBurmeister_nonpos_of_nonneg_of_nonpos`, `Complementarity.smoothedFischerBurmeister_nonpos_of_nonneg_of_le_mul`, `Complementarity.smoothedFischerBurmeister_le_zero_iff`, `Complementarity.smoothedFischerBurmeister_lt_zero_iff`, `Complementarity.smoothedFischerBurmeister_nonneg_of_mul_le`, `Complementarity.smoothedFischerBurmeister_pos_of_nonpos_left`, `Complementarity.smoothedFischerBurmeister_pos_of_nonpos_right`, `Complementarity.smoothedFischerBurmeister_pos_iff`, `Complementarity.smoothedFischerBurmeister_eq_zero_iff_of_nonneg`, `Complementarity.smoothedFischerBurmeister_eq_zero_iff`, `Complementarity.smoothedFischerBurmeister_mono_param`, `Complementarity.fischerBurmeister_le_smoothedFischerBurmeister`, `Complementarity.smoothedFischerBurmeister_sub_fischerBurmeister_nonneg`, `Complementarity.smoothedFischerBurmeister_sub_fischerBurmeister_le`, `Complementarity.abs_smoothedFischerBurmeister_sub_fischerBurmeister_le`, `Complementarity.continuous_smoothedFischerBurmeister_triple`, `Complementarity.continuous_smoothedFischerBurmeister`, `Complementarity.tendsto_smoothedFischerBurmeister_nhds_zero`, `Complementarity.tendsto_smoothedFischerBurmeister_nhdsGT_zero`.
- Smoothness, derivatives, and Lipschitz bounds: `Complementarity.contDiffAt_smoothedFischerBurmeister_comp`, `Complementarity.contDiff_smoothedFischerBurmeister_comp`, `Complementarity.contDiff_smoothedFischerBurmeister_prod`, `Complementarity.contDiffAt_smoothedFischerBurmeister_prod`, `Complementarity.contDiff_smoothedFischerBurmeister_euclidean`, `Complementarity.contDiffAt_smoothedFischerBurmeister_euclidean`, `Complementarity.differentiable_smoothedFischerBurmeister_euclidean`, `Complementarity.contDiffAt_smoothedFischerBurmeister_triple`, `Complementarity.hasFDerivAt_smoothedFischerBurmeister_comp`, `Complementarity.hasFDerivAt_smoothedFischerBurmeister_neg_right_comp`, `Complementarity.hasDerivAt_smoothedFischerBurmeister_left`, `Complementarity.hasDerivAt_smoothedFischerBurmeister_right`, `Complementarity.deriv_smoothedFischerBurmeister_left`, `Complementarity.deriv_smoothedFischerBurmeister_right`, `Complementarity.hasDerivAt_smoothedFischerBurmeister_neg_right_left`, `Complementarity.hasDerivAt_smoothedFischerBurmeister_neg_right_right`, `Complementarity.hasFDerivAt_smoothedFischerBurmeister_prod`, `Complementarity.hasFDerivAt_smoothedFischerBurmeister_euclidean`, `Complementarity.fderiv_smoothedFischerBurmeister_euclidean`, `Complementarity.fderiv_smoothedFischerBurmeister_euclidean_apply`, `Complementarity.abs_div_sqrt_add_sq_lt_one`, `Complementarity.partial_smoothedFischerBurmeister_mem_Ioo`, `Complementarity.partial_smoothedFischerBurmeister_nonpos`, `Complementarity.neg_two_le_partial_smoothedFischerBurmeister`, `Complementarity.partial_smoothedFischerBurmeister_neg_right_mem_Ioo`, `Complementarity.lipschitzWith_smoothedFischerBurmeister_euclidean`, `Complementarity.norm_fderiv_smoothedFischerBurmeister_euclidean_sub_le`, `Complementarity.lipschitzWith_fderiv_smoothedFischerBurmeister_euclidean`, `Complementarity.lipschitzWith_fderiv_smoothedFischerBurmeister_prod`.
- Vector map & merit functional: `Complementarity.smoothedFischerBurmeisterVec`, `Complementarity.smoothedFischerBurmeisterVec_def`, `Complementarity.smoothedFischerBurmeisterVec_apply`, `Complementarity.smoothedFischerBurmeisterVec_zero_param`, `Complementarity.smoothedFischerBurmeisterVec_comm`, `Complementarity.smoothedFischerBurmeisterVec_eq_zero_iff`, `Complementarity.smoothedFischerBurmeisterVec_eq_zero_iff_of_nonneg`, `Complementarity.norm_smoothedFischerBurmeisterVec_sub_fischerBurmeisterVec_le`, `Complementarity.norm_smoothedFischerBurmeisterVec_const_sub_fischerBurmeisterVec_le`, `Complementarity.tendsto_smoothedFischerBurmeisterVec_nhdsGT_zero`, `Complementarity.tendsto_smoothedFischerBurmeisterVec_euclidean_nhdsGT_zero`, `Complementarity.contDiffAt_smoothedFischerBurmeisterVec_euclidean`, `Complementarity.contDiff_smoothedFischerBurmeisterVec_euclidean`, `Complementarity.smoothedFischerBurmeisterMerit`, `Complementarity.smoothedFischerBurmeisterMerit_def`, `Complementarity.smoothedFischerBurmeisterMerit_zero_param`, `Complementarity.smoothedFischerBurmeisterMerit_nonneg`, `Complementarity.smoothedFischerBurmeisterMerit_eq_zero_iff`, `Complementarity.smoothedFischerBurmeisterMerit_eq_zero_iff_of_nonneg`, `Complementarity.tendsto_smoothedFischerBurmeisterMerit_nhdsGT_zero`, `Complementarity.contDiffAt_smoothedFischerBurmeisterMerit_euclidean`, `Complementarity.contDiff_smoothedFischerBurmeisterMerit_euclidean`, `Complementarity.contDiffAt_smoothedFischerBurmeisterMerit`, `Complementarity.contDiff_smoothedFischerBurmeisterMerit`, `Complementarity.hasFDerivAt_smoothedFischerBurmeisterMerit_euclidean`, `Complementarity.differentiable_smoothedFischerBurmeisterMerit_euclidean`.
- Separation witnesses: `Complementarity.smoothedFischerBurmeister_root_separation_witness`, `Complementarity.smoothedFischerBurmeister_differentiability_separation_zero`, `Complementarity.smoothedFischerBurmeisterMerit_fin_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Central-path root equivalence (`a > 0 ∧ b > 0 ∧ a b = μ` for `μ > 0`), uniform `√(2μ)` approximation to `fischerBurmeister`, `C^∞` smoothness, `(1 + √2)`-Lipschitzness, and `(1 / √(2μ))`-Lipschitz gradient bounds for `μ > 0`. (81 declarations; Kanzow 1996; Chen, Chen & Kanzow 2000; Fischer 1992)

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Kanzow 1996](https://doi.org/10.1137/s0895479894273134), *Some Noninterior Continuation Methods for Linear Complementarity Problems*; [Chen, Chen & Kanzow 2000](https://doi.org/10.1007/pl00011375), *A penalized Fischer-Burmeister NCP-function*; [Fischer 1992](https://doi.org/10.1080/02331939208843795), *A special Newton-type optimization method*


### Sufficient Matrices, Matrix Hierarchy, and Convexity of LCP Solution Sets

`PaperLib.Optimization.Complementarity.SufficientMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/SufficientMatrix.lean) · 38 public theorems · 2 definitions · 544 lines

Building on `Matrix.IsColSufficient` (`PaperLib.Optimization.Complementarity.ColumnAdequate`), `Matrix.IsP0Matrix` (`PaperLib.LinearAlgebra.Matrix.PZeroMatrix`), and `Complementarity.IsMonotoneMatrix` (`PaperLib.Optimization.Complementarity.MonotoneLCP`), this module develops row-sufficient and two-sided sufficient matrices (`Matrix.IsRowSufficient`, `Matrix.IsSufficient`), the Cottle–Pang–Venkateswaran matrix hierarchy, saddle-point KKT monotonicity, and convexity of the LCP solution set for column-sufficient matrices:

1. **Row-sufficient and sufficient matrices (`Matrix.IsRowSufficient`, `Matrix.IsSufficient`)**: definitions, `vecMul` characterization, transposition invariance, closure under injective principal submatrices, permutations, positive left/right diagonal scaling, and nonnegative diagonal additions.
2. **Matrix hierarchy and KKT matrices**: `P`-matrix sufficiency (`Matrix.IsPMatrix.isRowSufficient`, `Matrix.IsPMatrix.isSufficient`), positive-diagonal `P`-matrix perturbation `Matrix.IsColSufficient.add_pos_diagonal`, `P₀`-matrix inclusions (`Matrix.IsColSufficient.isP0Matrix`, `Matrix.IsRowSufficient.isP0Matrix`, `Matrix.IsSufficient.isP0Matrix`), monotone matrix inclusions (`Complementarity.IsMonotoneMatrix.isColSufficient`, `Complementarity.IsMonotoneMatrix.isRowSufficient`, `Complementarity.IsMonotoneMatrix.isSufficient`), and monotonicity/sufficiency of convex quadratic KKT block matrices `Matrix.fromBlocks Q Aᵀ (-A) 0` for `Q.PosSemidef`.
3. **Convexity of LCP solution sets and separating `Fin 2` witnesses**: convexity of `{x : ι → ℝ | IsLCPSolution M q x}` for column-sufficient matrices `M`, together with explicit `Fin 2` separating witnesses between monotone, `P`-, column-sufficient, row-sufficient, and `P₀`-matrices and a non-convex `P₀` LCP solution set witness.

**Main declarations**

- `Matrix.IsRowSufficient`, `Matrix.isRowSufficient_def`, `Matrix.isRowSufficient_iff`, `Matrix.isRowSufficient_iff_vecMul`, `Matrix.IsSufficient`, `Matrix.isSufficient_def`, `Matrix.isSufficient_iff`, `Matrix.IsSufficient.colSufficient`, `Matrix.IsSufficient.rowSufficient`, `Matrix.IsSufficient.transpose`, `Matrix.isSufficient_transpose_iff`.
- Submatrix, scaling, and diagonal-shift closure: `Matrix.IsRowSufficient.submatrix_injective`, `Matrix.isRowSufficient_submatrix_equiv_iff`, `Matrix.IsSufficient.submatrix_injective`, `Matrix.IsSufficient.submatrix_equiv`, `Matrix.isSufficient_submatrix_equiv_iff`, `Matrix.IsRowSufficient.diagonal_mul`, `Matrix.IsRowSufficient.mul_diagonal`, `Matrix.IsSufficient.diagonal_mul`, `Matrix.IsSufficient.mul_diagonal`, `Matrix.IsColSufficient.add_diagonal`, `Matrix.IsRowSufficient.add_diagonal`, `Matrix.IsSufficient.add_diagonal`.
- Hierarchy and KKT: `Matrix.IsPMatrix.isRowSufficient`, `Matrix.IsPMatrix.isSufficient`, `Matrix.IsColSufficient.add_pos_diagonal`, `Matrix.IsColSufficient.isP0Matrix`, `Matrix.IsRowSufficient.isP0Matrix`, `Matrix.IsSufficient.isP0Matrix`, `Complementarity.IsMonotoneMatrix.isColSufficient`, `Complementarity.IsMonotoneMatrix.isRowSufficient`, `Complementarity.IsMonotoneMatrix.isSufficient`, `Complementarity.isMonotoneMatrix_fromBlocks_kkt`, `Complementarity.isSufficient_fromBlocks_kkt`.
- Convexity and witnesses: `Complementarity.isLCPSolution_convex_combo_of_isColSufficient`, `Complementarity.convex_lcpSolutionSet_of_isColSufficient`, `Complementarity.exists_isPMatrix_isSufficient_not_isMonotoneMatrix_fin_two`, `Complementarity.exists_isMonotoneMatrix_isSufficient_not_isPMatrix_fin_two`, `Complementarity.exists_isColSufficient_not_isRowSufficient_fin_two`, `Complementarity.exists_isP0Matrix_not_isColSufficient_fin_two`.

**Literature-linked results**

- *theorem, exact match* — Closure under transposition, principal submatrices, permutations, positive diagonal scalings, and nonnegative diagonal perturbations, Cottle–Pang–Venkateswaran hierarchy (`P` and monotone `⊆` sufficient `⊆ P₀`), sufficiency of PSD KKT saddle blocks, and convexity of column-sufficient LCP solution sets. (38 declarations; Cottle, Pang & Venkateswaran 1989; Cottle, Pang & Stone 2009)

**Sources**: [Facchinei & Pang 2003](https://doi.org/10.1007/b97543), *Finite-Dimensional Variational Inequalities and Complementarity Problems, Volume I*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Cottle, Pang & Venkateswaran 1989](https://doi.org/10.1016/0024-3795(89)90463-1), *Sufficient matrices and the linear complementarity problem*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*


### Tensor Complementarity Problems, Structured Tensors, and Global Error Bounds

`PaperLib.Optimization.Complementarity.Tensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/Tensor.lean) · 123 public theorems · 23 definitions · 1,403 lines

Flags: 1 formalization caveat

Foundations for real Tensor Complementarity Problems `TCP(A, q)` over finite index types `ι`, structured tensor classes (`S`-, `P`-, and `R₀`-tensors), Song–Yu (2016) and Bai–Huang–Wang (2016) existence and compactness, level boundedness and error bounds, signed power maps, and Zheng–Zhang–Huang's (2019) global error bound for `P`-tensor complementarity problems.

**Main declarations**

- **Tensors, contractions, Shao product, and `m = 2` bridge**: `Complementarity.rowSubtensor`, `Complementarity.tensorMulVec`, `Complementarity.tensorForm`, `Complementarity.tensorOfMatrix`, `Complementarity.matrixOfTensor`, `Complementarity.shaoProd`, `Complementarity.shaoProd_vec_eq_tensorMulVec`.
- **TCP solutions, structured classes, Song–Yu (2016), Bai–Huang–Wang (2016)**: `Complementarity.IsTCPSolution`, `Complementarity.tcpFeasibleSet`, `Complementarity.tcpSolutionSet`, `Complementarity.IsSTensor`, `Complementarity.IsPTensor`, `Complementarity.IsR0Tensor`, `Complementarity.IsR0Tensor.isBounded_tcpSolutionSet`, `Complementarity.IsR0Tensor.isCompact_tcpSolutionSet`, `Complementarity.IsPTensor.nonempty_and_isCompact_tcpSolutionSet`.
- **Level boundedness, error bounds, signed powers, Zheng–Zhang–Huang (2019)**: `Complementarity.IsLevelBounded`, `Complementarity.isLevelBounded_iff_tendsto_cocompact`, `Complementarity.isLevelBounded_iff_forall_seq`, `Complementarity.HasErrorBound`, `Complementarity.HasLocalErrorBound`, `Complementarity.HasEpsErrorBound`, `Complementarity.hasEpsErrorBound_zero_iff`, `Complementarity.signedRpow`, `Complementarity.pTensorResidual`, `Complementarity.IsPTensor.exists_norm_sub_le_pTensorResidual`, `Complementarity.IsPTensor.exists_infDist_le_pTensorResidual`.
- **Concrete witnesses**: `Complementarity.idTensor`, `Complementarity.isSTensor_idTensor`, `Complementarity.isPTensor_idTensor`, `Complementarity.isR0Tensor_idTensor`, `Complementarity.not_isPTensor_fin_one_of_odd`, `Complementarity.swapTensor2`, `Complementarity.negIdTensor2`, `Complementarity.nonDiagPTensor4`, `Complementarity.isPTensor_nonDiagPTensor4`.

**Literature-linked results**

- *theorem, exact match* — Order-`2` matrix LCP recovery, `R₀`-tensor compactness and Song–Yu / Bai–Huang–Wang `P`-tensor nonemptiness and compactness of `tcpSolutionSet`, and Zheng–Zhang–Huang's global `pTensorResidual` error bound for `P`-tensors. (123 declarations; Song & Qi 2015; Bai, Huang & Wang 2016; Huang & Qi 2019; Zheng, Zhang & Huang 2019)

**Sources**: [Qi & Luo 2017](https://openalex.org/W2609276162), *Tensor Analysis: Spectral Theory and Special Tensors*; [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Song & Qi 2015](https://doi.org/10.1007/s10957-014-0616-5), *Properties of Some Classes of Structured Tensors*; [Bai, Huang & Wang 2016](https://doi.org/10.1007/s10957-016-0903-4), *Global Uniqueness and Solvability for Tensor Complementarity Problems*; [Huang & Qi 2019](https://doi.org/10.1007/s10957-019-01566-z), *Tensor Complementarity Problems—Part I: Basic Theory*; [Zheng, Zhang & Huang 2019](https://doi.org/10.3934/jimo.2018078), *Global error bounds for the tensor complementarity problem with a P-tensor*


### Tensor-Matrix Contraction, Partial Symmetrization, and Jacobian Calculus

`PaperLib.Optimization.Complementarity.TensorSymmetrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Complementarity/TensorSymmetrization.lean) · 29 public theorems · 6 definitions · 850 lines

Flags: 1 formalization caveat

Reusable foundations for higher-order tensor-matrix contractions `A x^{m - 2}`, partial symmetrization over the trailing `m - 1` modes, contraction-invariance identities, and the exact Fréchet derivative `D(A x^{m - 1})(x) = (m - 1) \hat{A} x^{m - 2}` of homogeneous tensor-vector maps (Qi–Luo 2017, *Tensor Analysis: Spectral Theory and Special Tensors*; Han 2017, *Applied Mathematics Letters* 69:49–54).

**Main declarations**

- **Tensor-matrix contraction**: `Complementarity.tensorMulMat`, `Complementarity.tensorMulMat_def`, `Complementarity.tensorMulMat_apply`, `Complementarity.tensorMulMat_lt_two`, `Complementarity.tensorMulMat_two`, `Complementarity.tensorMulMat_add_left`, `Complementarity.tensorMulMat_smul_left`, `Complementarity.tensorMulMat_smul`, `Complementarity.tensorMulMat_zero_right`, `Complementarity.tensorMulMat_mulVec_eq_tensorMulVec`, `Complementarity.continuous_tensorMulMat`, `Complementarity.continuous_tensorMulMat_right`, `Complementarity.contDiff_tensorMulMat_apply`, `Complementarity.contDiff_tensorMulMat`.
- **Partial symmetrization**: `Complementarity.partialSymmetrize`, `Complementarity.partialSymmetrize_def`, `Complementarity.partialSymmetrize_apply`, `Complementarity.partialSymmetrize_zero_order`, `Complementarity.partialSymmetrize_one_order`, `Complementarity.partialSymmetrize_perm_tail`, `Complementarity.partialSymmetrize_idempotent`, `Complementarity.partialSymmetrize_of_perm_invariant`, `Complementarity.tensorMulVec_partialSymmetrize`, `Complementarity.tensorForm_partialSymmetrize`, `Complementarity.tensorMulMat_partialSymmetrize_mulVec`, `Complementarity.isSymm_tensorMulMat_partialSymmetrize`, `Complementarity.transpose_tensorMulMat_partialSymmetrize_mulVec`.
- **Fréchet derivative and smoothness of tensor-vector contractions**: `Complementarity.hasFDerivAt_tensorMulVec`, `Complementarity.fderiv_tensorMulVec`, `Complementarity.fderiv_tensorMulVec_apply`, `Complementarity.contDiff_tensorMulVec`.

**Literature-linked results**

- *theorem, close match* — Idempotence and contraction invariance `(partialSymmetrize A) x^{m-1} = A x^{m-1}`, symmetry of trailing-mode contractions, and the exact Fréchet derivative `D(x ↦ A x^{m-1})(x) = (m - 1) (partialSymmetrize A) x^{m-2}`. (29 declarations; Qi & Luo 2017; Song & Qi 2015; Huang & Qi 2019)

**Sources**: [Cottle, Pang & Stone 2009](https://doi.org/10.1137/1.9780898719000), *The Linear Complementarity Problem*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Qi & Luo 2017](https://openalex.org/W2609276162), *Tensor Analysis: Spectral Theory and Special Tensors*; [Song & Qi 2015](https://doi.org/10.1007/s10957-014-0616-5), *Properties of Some Classes of Structured Tensors*; [Huang & Qi 2019](https://doi.org/10.1007/s10957-019-01566-z), *Tensor Complementarity Problems—Part I: Basic Theory*


