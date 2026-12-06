# Matrix — TotallyRegularRigidity – ZeroRowSum

Area `PaperLib.LinearAlgebra.Matrix` of DeepMind's PaperLib: 661 modules, 26,403 public theorems, 3,543 definitions. This file is part 9 of 9 (40 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TotallyRegularRigidity` | 18 | Rigidity of Totally Nonsingular and Cauchy Matrices via Kővári–Sós–Turán |
| `TournamentMatrix` | 47 | Tournament Matrices, Moon's 3-Cycle Bounds, and Shader's Determinant Inequality |
| `TraceCongruence` | 25 | Arnold–Zarelua Matrix Trace Congruences, $p$-adic Trace Limits, and Teichmüller Sums |
| `TraceInverse` | 25 | Trace-Inverse Inequalities, Operator Convexity, and Spectral Minimization |
| `TranscendentalRank` | 2 | Transcendental Linear Perturbation Rank Bounds |
| `Treeangle` | 36 | Treediagonal Matrices, the Treeangle Property, and Klein's Inversion Formulas |
| `TriangularGroup` | 29 | Lower-Triangular Matrix Groups and Vaserstein–Wheland Decomposition |
| `TriangularJordan` | 40 | Jordan Types of Strictly Upper-Triangular Matrices and Borodin's Recursion |
| `TriangularPowers` | 23 | Powers of Triangular Matrices: Binomial Domination and Polynomial-Exponential Representation |
| `TriangularSubring` | 54 | Upper-Triangular, Constant-Diagonal, and Upper-Toeplitz Matrix Subrings |
| `TridiagonalCirculant` | 67 | DFT Diagonalization of Periodic Tridiagonal Circulant and 2D Block-Circulant Matrices |
| `TridiagonalMatchings` | 61 | Tridiagonal Matrix Recurrences and Disjoint Adjacent-Transposition Matchings |
| `TridiagonalSpectrum` | 74 | Strict Root Interlacing and Symmetrizable Tridiagonal Matrices |
| `TridiagonalToeplitz` | 41 | Symmetric `(0,1)`-Tridiagonal Toeplitz Matrices and Chebyshev-II Diagonalization |
| `TwistedCirculant` | 95 | Twisted Circulant Matrices, Radial DFT Diagonalization, and Diagonal Dominance |
| `UnipotentCount` | 19 | Nilpotent and Unipotent Element Bounds in $\mathrm{GL}(n, F)$ and $\mathrm{Sp}(2m, F)$ |
| `UnitShiftInvertible` | 5 | Unit-Shift-Invertible Matrices and `GL_n(𝔽₂)` Classification |
| `UnitaryBilinearExtremum` | 12 | Extremal Values of Complex Bilinear Forms over Unitary Matrix Subgroups |
| `UnitaryBlockEmbedding` | 27 | Unitary Block-Diagonal Subgroup Embedding |
| `UnitarySymmetric` | 18 | Complex Symmetric Unitary Matrices and Autonne–Takagi Square Roots |
| `UnitarySymmetric/Basic` | 74 | Complex Unitary Symmetric Matrices and Block-Partition Contraction Identities |
| `UnitarySymmetric/Completion` | 10 | Complex Unitary Symmetric Vector Alignment and Basis Extension |
| `UnitarySymmetric/Takagi` | 27 | The Autonne–Takagi Factorization and Symmetrized Outer-Product Alignment |
| `UnitarySymmetric/TakagiExt` | 4 | Simultaneous Orthogonal Diagonalization and Unitary Takagi Factorization |
| `UnreducedJacobi` | 48 | Unreduced Jacobi Matrices, Rank-Nullity Bounds, and Staggered Bidiagonal Gram Spectra |
| `UpperUnitriangular` | 5 | Coordinate Bijection, Cardinality, and Pro-$p$ Structure of Upper-Unitriangular Matrix Groups |
| `VandermondeKhatriRao` | 6 | Column Vandermonde and Khatri–Rao Vandermonde Rank Theory |
| `VanishingPrincipalMinor` | 17 | Diagonal-Perturbation Expansion and Vanishing Principal Minors |
| `VargaIrreducibility` | 27 | Varga's Irreducibility Theorem and Bipartite Saddle-Point Connectivity |
| `VolterraLyapunov` | 47 | Volterra–Lyapunov Stability, D-Stability, Moylan's Theorem, and Metzler Equivalence |
| `WalshHadamard` | 60 | Walsh-Hadamard Matrices and Qubit Kronecker Products |
| `WeightedGaussElimination` | 46 | Weighted Gaussian Elimination and Asymptotic Block Positive Definiteness |
| `WeightedLeastSquares` | 53 | Weighted Matrix Least Squares without Rank Assumptions |
| `Wielandt` | 53 | Wielandt's Theorem, Entrywise Domination, Ellingham–Zha Bounds, and PSD Spectral Inequalities |
| `Woodbury` | 78 | Sherman–Morrison–Woodbury Matrix Inversion and Positive-Definite Capacitance Theory |
| `WoodburyIdentity` | 15 | Woodbury Matrix Inversion Identity and Positive-Definite Tikhonov Minimization |
| `WoodburyPinv` | 79 | Woodbury Updates for Moore–Penrose Pseudoinverses |
| `ZeliskoGroup` | 18 | Zelisko Groups, Stable-Range-1.5 Decompositions, and Bordered Completions |
| `ZeroDiagonalSimilarity` | 16 | Fillmore's Zero-Diagonal Orthogonal Similarity Theorem |
| `ZeroRowSum` | 22 | Quadratic Inequalities for Zero-Row-Sum Matrices |

### Rigidity of Totally Nonsingular and Cauchy Matrices via Kővári–Sós–Turán

`PaperLib.LinearAlgebra.Matrix.TotallyRegularRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TotallyRegularRigidity.lean) · 18 public theorems · 1 definitions · 706 lines

This module establishes the Shokrollahi–Spielman–Stemann (1997) matrix rigidity lower bound for totally nonsingular (equivalently, totally regular) matrices over arbitrary fields and instantiates it for Cauchy matrices over arbitrary fields as well as explicit Cauchy matrices over any finite field `F` of cardinality `q = Fintype.card F ≥ 2 n`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Matrix.cauchyDisjoint`: explicit `n × n` Cauchy matrix `(a_i - b_j)⁻¹` over any finite field `F` with `hq : 2 * n ≤ Fintype.card F` (`n` implicit), built from disjoint index halves under `Fintype.equivFin F`.

**Main results**

- `PaperLib.Matrix.rigidity_transpose`: transpose invariance `Aᵀ.rigidity r = A.rigidity r`.
- `PaperLib.Matrix.isTotallyNonsingular_iff_isTotallyRegular`: equivalence between `PaperLib.Matrix.IsTotallyNonsingular` and `_root_.Matrix.IsTotallyRegular` over fields.
- `PaperLib.Matrix.cauchy_neg_eq_sub`: `PaperLib.Matrix.cauchy a (-b) = _root_.Matrix.cauchy a b`.
- `PaperLib.Matrix.exists_disjoint_product_of_card_lt_logb`: base-`b` (`2 ≤ b`) untouched `(r + 1) × (r + 1)` rectangle lemma via `Cslib.kovari_sos_turan`.
- `PaperLib.Matrix.IsTotallyNonsingular.rigidity_zero`: rank-`0` rigidity of a totally nonsingular matrix equals `Fintype.card m * Fintype.card n`.
- `PaperLib.Matrix.IsTotallyNonsingular.le_rigidity_logb`, `PaperLib.Matrix.IsTotallyNonsingular.le_rigidity_of_sq_logb_le`, `PaperLib.Matrix.IsTotallyNonsingular.le_rigidity_sub_of_sq_logb_le`: Shokrollahi–Spielman–Stemann rigidity lower bounds for totally nonsingular matrices (with `le_rigidity_of_sq_logb_le` as the canonical square `n ^ 2 / r` bound).
- `PaperLib.Matrix.isTotallyNonsingular_cauchy_sub`, `PaperLib.Matrix.le_rigidity_cauchy_of_sq_logb_le`, `PaperLib.Matrix.le_rigidity_cauchy_of_sq_log2_le`, `PaperLib.Matrix.le_rigidity_cauchy_sub_of_sq_logb_le`: total nonsingularity and rigidity lower bounds for difference-kernel Cauchy matrices over arbitrary fields (and the base-`q` corollary).
- `PaperLib.Matrix.cauchyDisjoint_apply`, `PaperLib.Matrix.isTotallyNonsingular_cauchyDisjoint`, `PaperLib.Matrix.le_rigidity_cauchyDisjoint_of_sq_logb_le`, `PaperLib.Matrix.le_rigidity_cauchyDisjoint_of_sq_log2_le`, `PaperLib.Matrix.le_rigidity_cauchyDisjoint_logb_card`, `PaperLib.Matrix.le_rigidity_cauchyDisjoint`: explicit Cauchy matrix instantiations over finite fields with `2 * n ≤ Fintype.card F` (general base `b ≥ 2`, base `2`, and base `q = |F|`).

**Literature-linked results**

- *theorem, close match* — Base-b untouched-rectangle lemma via Kovari-Sos-Turan and resulting Shokrollahi-Spielman-Stemann rigidity lower bounds for totally nonsingular matrices, together with transpose invariance and total-regularity bridges. (7 declarations; Kővári, Sós & Turán 1954; Bollobás 1998)
- *theorem, close match* — Total nonsingularity and finite-field rigidity lower bounds for Cauchy matrices and the explicit cauchyDisjoint family over finite fields with 2n &lt;= |F|. (5 declarations; Roth & Lempel 1989; Kővári, Sós & Turán 1954)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zhao 2023](https://doi.org/10.1017/9781009310956), *Graph Theory and Additive Combinatorics*; [Kővári, Sós & Turán 1954](https://doi.org/10.4064/cm-3-1-50-57), *On a problem of K. Zarankiewicz*; [Roth & Lempel 1989](https://doi.org/10.1109/18.45291), *On MDS codes via Cauchy matrices*


### Tournament Matrices, Moon's 3-Cycle Bounds, and Shader's Determinant Inequality

`PaperLib.LinearAlgebra.Matrix.TournamentMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TournamentMatrix.lean) · 47 public theorems · 2 definitions · 775 lines

This module develops tournament matrices (`Matrix.IsTournamentMatrix`), their correspondence with `Digraph.IsTournament` via `Matrix.toDigraph` and `Digraph.adjMatrix`, Moon's sharp upper bounds and equality characterizations for `Digraph.cyclicTriangleCount`, and Shader's determinant inequality together with singularity and nonsingularity criteria for transitive, regular, and almost regular tournaments. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTournamentMatrix`, `isTournamentMatrix_def`, `isTournamentMatrix_iff`, `toDigraph`, `toDigraph_def`, `toDigraph_adj`, `IsTournamentMatrix.entry_eq_zero_or_one`, `IsTournamentMatrix.diag_eq_zero`, `IsTournamentMatrix.add_symm_eq_one`, `IsTournamentMatrix.isTournament_toDigraph`, `IsTournamentMatrix.adjMatrix_toDigraph`, `toDigraph_adjMatrix`, `IsTournament.isTournamentMatrix_adjMatrix`, `det_adjMatrix_map_eq_zero_iff`, `isTournamentMatrix_iff_exists_isTournament`, `IsTournamentMatrix.map_ringHom`, `IsTournamentMatrix.submatrix_equiv`, `IsTournamentMatrix.submatrix_inj`, `IsTournamentMatrix.outDegree_toDigraph_eq`, `IsTournamentMatrix.cyclicTriangleCount_eq_mulVec_one`, `isRegularTournament_rotationalTournament`, `exists_isRegularTournament_odd`, `exists_isRegularTournament_of_odd`, `IsRegularTournament.induce_ne_isAlmostRegularTournament`, `exists_isAlmostRegularTournament_even`, `exists_isAlmostRegularTournament_of_even`, `IsTournament.four_mul_cyclicTriangleCount_le_of_odd`, `IsTournament.cyclicTriangleCount_le_rat_of_odd`, `IsTournament.four_mul_cyclicTriangleCount_eq_iff_isRegularTournament`, `IsTournament.cyclicTriangleCount_eq_rat_iff_isRegularTournament`, `IsTournament.cyclicTriangleCount_le_of_even`, `IsTournament.cyclicTriangleCount_eq_iff_isAlmostRegularTournament`, `IsTournament.four_mul_cyclicTriangleCount_le_choose_add_one`, `IsTournamentMatrix.four_mul_cyclicTriangleCount_le_of_odd`, `IsTournamentMatrix.cyclicTriangleCount_le_rat_of_odd`, `IsTournamentMatrix.cyclicTriangleCount_le_of_even`, `IsTournament.four_mul_cyclicTriangleCount_le_of_det_eq_zero`, `IsTournament.cyclicTriangleCount_le_rat_of_det_eq_zero`, `IsTournament.det_adjMatrix_ne_zero_of_cyclicTriangleCount_gt`, `IsTournament.det_adjMatrix_eq_zero_of_isTrans` …

**Literature-linked results**

- *theorem, exact match* — 0-1 tournament matrix predicate (A + Aᵀ = J - I) and associated directed graph. (2 declarations; Moon 1968; Shader 1992; Brualdi & Ryser 1991)
- *theorem, exact match* — Shader's cyclic-triangle bound for singular tournament matrices, singularity of transitive tournaments, and nonsingularity of regular and almost-regular tournament matrices. (6 declarations; Moon 1968; Shader 1992)

**Sources**: [Moon 1968](https://openalex.org/W356477583), *Topics on tournaments*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Shader 1992](https://doi.org/10.1016/0024-3795(92)90384-m), *On tournament matrices*


### Arnold–Zarelua Matrix Trace Congruences, $p$-adic Trace Limits, and Teichmüller Sums

`PaperLib.LinearAlgebra.Matrix.TraceCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TraceCongruence.lean) · 25 public theorems · 10 definitions · 953 lines

This module formalizes the arithmetic congruences satisfied by traces of powers of integer matrices, their $p$-adic limits, and Zarelua's Teichmüller-lift formula over nonarchimedean local fields under standard Lean axioms:

1. **Arnold–Zarelua and Gauss–Dold congruences**: cyclic shift orbits on closed walks yield $\mathrm{tr}(A^{p^{j+1}}) \equiv \mathrm{tr}(A^{p^j}) \pmod{p^{j+1}}$ (`Matrix.trace_pow_prime_pow_succ_modEq`), $\mathrm{tr}(A^n) \equiv \mathrm{tr}(A^{n/p}) \pmod{p^{v_p(n)}}$ (`Matrix.trace_pow_div_prime_modEq`), and $n \mid \sum_{d \mid n} \mu(n/d)\,\mathrm{tr}(A^d)$ (`Matrix.isDoldCongruent_traceSeq`).
2. **$p$-adic trace limits**: $j \mapsto \mathrm{tr}(A^{p^j})$ converges in $\mathbb{Z}_p$ to `Matrix.padicTraceLimit p A` (`Matrix.tendsto_trace_pow_prime_pow_padicTraceLimit`) with $p^{j+1} \mid (\mathrm{padicTraceLimit}_p(A) - \mathrm{tr}(A^{p^j}))$ (`Matrix.padicTraceLimit_sub_trace_pow_dvd`).
3. **Zarelua's Teichmüller-lift identity**: in any compatible local field extension $K / \mathbb{Q}_p$ over which $\chi_A$ splits, the image of `Matrix.padicTraceLimit p A` lies in $\mathcal{O}_K$ and equals $\sum_{\bar\lambda} \omega_K(\bar\lambda)$ over the roots of the reduced characteristic polynomial in $\kappa_K$ (`Matrix.padicTraceLimit_integer_eq_sum_teichmullerLift`, `Matrix.algebraMap_padicTraceLimit_eq_sum_teichmullerLift`, `Matrix.exists_localField_padicTraceLimit_eq_sum_teichmullerLift`).
4. **Concrete $2 \times 2$ witnesses**: sharpness and the ramified $5$-adic identity $(\mathrm{padicTraceLimit}_5(F))^2 = -4$ on $F = \begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}$.

**Public declarations** (extracted from source; the module docstring lists none)

`trace_pow_prime_pow_succ_modEq`, `trace_pow_div_prime_modEq`, `traceSeq`, `traceSeq_def`, `traceSeq_apply`, `traceSeq_zero`, `traceSeq_of_ne_zero`, `traceSeq_one`, `isDoldCongruent_traceSeq`, `padicTraceLimit`, `toZModPow_padicTraceLimit`, `toZModPow_succ_padicTraceLimit`, `padicTraceLimit_sub_trace_pow_dvd`, `padicTraceLimit_sub_trace_pow_dvd_pow`, `tendsto_trace_pow_prime_pow_padicTraceLimit`, `eq_padicTraceLimit_of_tendsto`, `padicTraceLimit_zero`, `padicTraceLimit_one`, `algebraMap_padicTraceLimit_mem_integer`, `trace_pow_prime_pow_sModEq_sum_teichmullerLift`, `padicTraceLimit_integer_eq_sum_teichmullerLift`, `algebraMap_padicTraceLimit_eq_sum_teichmullerLift`, `exists_localField_padicTraceLimit_eq_sum_teichmullerLift`, `trace_pow_four_modEq_twoByTwo_witness`, `not_trace_pow_two_modEq_four_twoByTwo_witness`, `isDoldCongruent_twoByTwo_witness`, `padicTraceLimit_five_sq_twoByTwo_witness`

**Literature-linked results**

- *theorem, exact match* — Matrix power-trace sequence n ↦ tr(Aⁿ) and p-adic trace limit lim_{k→∞} tr(A^{p^k}) in ℤ_p. (2 declarations; Zarelua 2008; Dold 1983)
- *theorem, exact match* — Arnold-Zarelua congruences tr(A^{p^{j+1}}) ≡ tr(A^{p^j}) (mod p^{j+1}), Gauss-Dold congruence of tr(Aⁿ), p-adic convergence, and Zarelua's Teichmüller-lift identity. (7 declarations; Zarelua 2008; Dold 1983)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Zarelua 2008](https://doi.org/10.1134/s008154380804007x), *On congruences for the traces of powers of some matrices*; [Dold 1983](https://doi.org/10.1007/bf01394243), *Fixed point indices of iterated maps*


### Trace-Inverse Inequalities, Operator Convexity, and Spectral Minimization

`PaperLib.LinearAlgebra.Matrix.TraceInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TraceInverse.lean) · 25 public theorems · 2 definitions · 1,194 lines

Flags: 1 formalization caveat

This module develops the Schur-complement, Loewner-order, and spectral theory of matrix inverses and their traces for positive-definite matrices over an `RCLike` field `𝕜` (`ℝ` or `ℂ`):

1. **Schur-complement diagonal reciprocal and trace-inverse inequality**: For a positive-definite matrix `B : Matrix n n 𝕜`, the reciprocal `(B⁻¹ i i)⁻¹` of each diagonal entry of `B⁻¹` equals the scalar Schur complement of the complementary principal submatrix (`Matrix.PosDef.inv_inv_apply_self_eq_sub'`, generalizing `TauCeti`'s real-valued `Matrix.PosDef.inv_inv_apply_self_eq_sub` to `[RCLike 𝕜]`). Positive definiteness of the complementary principal submatrix yields `(RCLike.re (B i i))⁻¹ ≤ RCLike.re (B⁻¹ i i)` (`Matrix.PosDef.inv_diag_ge_inv`) with equality if and only if column `i` vanishes off the diagonal (`Matrix.PosDef.inv_diag_eq_inv_iff`). Summing over `i : n` gives `∑ i, (RCLike.re (B i i))⁻¹ ≤ RCLike.re (B⁻¹).trace` (`Matrix.PosDef.sum_inv_diag_le_trace_inv`) with equality if and only if `B.IsDiag` (`Matrix.PosDef.sum_inv_diag_eq_trace_inv_iff`).
2. **Isotropic trace-inverse bound and equality rigidity**: For any positive-definite matrix `B : Matrix n n 𝕜`, `(Fintype.card n : ℝ) ^ 2 ≤ RCLike.re B.trace * RCLike.re (B⁻¹).trace` (`Matrix.PosDef.card_sq_le_trace_mul_trace_inv`), with equality for `[Nonempty n]` if and only if `B` is a positive scalar multiple of the identity (`Matrix.PosDef.card_sq_eq_trace_mul_trace_inv_iff`).
3. **Block-Schur operator convexity and strict convexity of `B ↦ RCLike.re (B⁻¹).trace`**: Using the positive semidefiniteness of the block matrix `fromBlocks B 1 1 B⁻¹` (`Matrix.PosDef.posSemidef_fromBlocks_one_inv`), matrix inversion is operator-convex on the positive-definite cone (`Matrix.PosDef.inv_convex_comb_sub_posSemidef`), and the functional `B ↦ RCLike.re (B⁻¹).trace` is convex (`Matrix.PosDef.trace_inv_convex_comb_le`) and strictly convex (`Matrix.PosDef.trace_inv_strict_convex_comb_lt`).
4. **Spectral trace-inverse minimizer**: For a Hermitian matrix `A : Matrix n n 𝕜`, `Matrix.IsHermitian.invSqrt` defines the spectral inverse square root `A^{-1/2}` (`Matrix.IsHermitian.invSqrt_def`, `Matrix.IsHermitian.isHermitian_invSqrt`), which is positive definite when `A` is positive definite (`Matrix.PosDef.invSqrt_posDef`). For positive-definite `A, S : Matrix n n 𝕜` and `lam > 0`, the variational objective `RCLike.re (A * S).trace + lam * RCLike.re (S⁻¹).trace` is bounded below by `2 * Real.sqrt lam * ∑ i, Real.sqrt (hA.1.eigenvalues i)` (`Matrix.PosDef.spectralTraceInv_le`) with unique minimizer `S = Real.sqrt lam • hA.1.invSqrt` (`Matrix.PosDef.spectralTraceInv_eq_iff`). Uniqueness of positive-definite square roots (`Matrix.PosDef.eq_of_sq_eq`, `Matrix.PosDef.invSqrt_eq_of_sq_eq_inv`) characterizes `A^{-1/2}` in any unitary eigenbasis (`Matrix.PosDef.invSqrt_eq_unitary_conj_diagonal`).
5. **Non-vacuity and sharpness witnesses on `Fin 2`**: Explicit complex Hermitian and real diagonal `2 × 2` witnesses separating diagonal and non-diagonal inverses, isotropic and non-isotropic traces, strict convexity, and spectral minimization.

**Main declarations**

- `Matrix.PosDef.inv_inv_apply_self_eq_sub'`, `Matrix.PosDef.inv_diag_ge_inv`, `Matrix.PosDef.inv_diag_eq_inv_iff`, `Matrix.PosDef.sum_inv_diag_le_trace_inv`, `Matrix.PosDef.sum_inv_diag_eq_trace_inv_iff`.
- `Matrix.PosDef.card_sq_le_trace_mul_trace_inv`, `Matrix.PosDef.card_sq_eq_trace_mul_trace_inv_iff`.
- `Matrix.PosDef.posSemidef_fromBlocks_one_inv`, `Matrix.PosDef.inv_convex_comb_sub_posSemidef`, `Matrix.PosDef.trace_inv_convex_comb_le`, `Matrix.PosDef.trace_inv_strict_convex_comb_lt`.
- `Matrix.IsHermitian.invSqrt`, `Matrix.IsHermitian.invSqrt_def`, `Matrix.IsHermitian.isHermitian_invSqrt`, `Matrix.PosDef.invSqrt_posDef`, `Matrix.PosDef.invSqrt_sq_eq_inv`, `Matrix.PosDef.invSqrt_conj_self`, `Matrix.PosDef.eq_of_sq_eq`, `Matrix.PosDef.invSqrt_eq_of_sq_eq_inv`, `Matrix.PosDef.invSqrt_eq_unitary_conj_diagonal`, `Matrix.PosDef.spectralTraceInv_le`, `Matrix.PosDef.spectralTraceInv_eq_iff`.
- `Matrix.exists_posDef_sum_inv_diag_lt_trace_inv_fin2`, `Matrix.exists_posDef_isDiag_sum_inv_diag_eq_trace_inv_fin2`, `Matrix.exists_posDef_isotropic_trace_mul_trace_inv_eq_fin2`, `Matrix.exists_spectralTraceInv_minimizer_fin2`.

**Literature-linked results**

- *theorem, exact match* — Spectral inverse square root A^{-1/2} of a Hermitian matrix via unitary eigendecomposition. (1 declaration; Horn & Johnson 2013; Bhatia 1997)
- *theorem, exact match* — Diagonal reciprocal and trace-inverse bounds with diagonal equality criteria, Schur-complement operator convexity of matrix inversion, and inverse square root spectral minimization. (9 declarations; Horn & Johnson 2013; Bhatia 1997; Zhang 2005)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Zhang 2005](https://doi.org/10.1007/b105056), *The Schur Complement and Its Applications*


### Transcendental Linear Perturbation Rank Bounds

`PaperLib.LinearAlgebra.Matrix.TranscendentalRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TranscendentalRank.lean) · 2 public theorems · 0 definitions · 229 lines

This module establishes the leading determinant coefficient identity for linear matrix pencils `X • B + C` over a polynomial ring `R[X]`, together with a rank lower bound for matrices of the form `α • B + C` over a field extension `G / F` when `α` is algebraically independent over `F` from the entries of `B` and `C`.

**Main results**

- `PaperLib.Matrix.coeff_det_X_smul_add`: the degree-`r` coefficient of `det (X • B + C)` over `R[X]` equals `det B`.
- `PaperLib.Matrix.rank_add_smul_ge_of_algebraicIndependent`: over a field extension `G / F` with an algebraically independent family `A' : ι → G`, adding a matrix whose entries depend only on variables other than `v` does not reduce the rank below that of the `A' v`-coefficient matrix.

**Sources**: [Raz 2006](https://doi.org/10.4086/toc.2006.v002a006), *Separation of multilinear circuit and formula size*


### Treediagonal Matrices, the Treeangle Property, and Klein's Inversion Formulas

`PaperLib.LinearAlgebra.Matrix.Treeangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/Treeangle.lean) · 36 public theorems · 6 definitions · 1,190 lines

This module develops the general theory of $\Gamma$-treediagonal matrices, the $\Gamma$-treeangle property on a finite tree $\Gamma$, the path-specialized triangle property and pentadiagonal matrices, Barrett's singularity criterion, Klein's direct and converse inversion theorems for treeangle and treediagonal matrices, and block-diagonal and permutation equivariance for the Moore–Penrose pseudoinverse `Matrix.pinv`.

**Main declarations**

- `Matrix.IsWeaklyTreediagonal`, `Matrix.IsTreediagonal`, `Matrix.IsWeaklyTreediagonal.diagonal_mul_mul_diagonal`, `Matrix.IsTreediagonal.diagonal_mul_mul_diagonal`: off-edge sparsity and edge nonvanishing relative to a simple graph `Γ`, invariance under transposition, and diagonal scaling.
- `Matrix.HasTreeangle`, `Matrix.hasTreeangle_iff_uniquePath`, `Matrix.hasTreeangle_iff_dist`, `Matrix.hasTreeangle_transpose_iff`, `Matrix.HasTreeangle.induce`: the `Γ`-treeangle property `A i j * A k k = A i k * A k j` along simple paths.
- `Matrix.HasTriangleProperty`, `Matrix.HasTriangleProperty.hasTreeangle_pathGraph`, `Matrix.HasTreeangle.hasTriangleProperty_of_pathGraph`, `Matrix.HasTriangleProperty.submatrix_strictMono`, `Matrix.HasTriangleProperty.det_eq_zero_of_minor_eq_zero`, `Matrix.HasTriangleProperty.not_isUnit_of_minor_eq_zero`: the triangle property on `Fin n`, principal-submatrix inheritance, and Barrett's singularity criterion.
- `Matrix.IsPentadiagonal`, `Matrix.IsTridiagonal.isPentadiagonal`, `Matrix.isPentadiagonal_transpose_iff`: pentadiagonal matrices on `Fin n`.
- `Matrix.HasTreeangle.pairMinor_ne_zero_of_adj_of_isUnit`, `Matrix.HasTreeangle.inv_apply_of_not_adj`, `Matrix.HasTreeangle.inv_apply_of_adj`, `Matrix.HasTreeangle.inv_apply_self_of_degree_eq_one`, `Matrix.HasTreeangle.inv_apply_self_of_two_le_degree`, `Matrix.HasTreeangle.isWeaklyTreediagonal_inv`, `Matrix.HasTreeangle.isTreediagonal_inv`: Klein's direct inversion theorem for nonsingular treeangle matrices.
- `Matrix.IsWeaklyTreediagonal.hasTreeangle_inv`, `Matrix.IsTreediagonal.hasTreeangle_inv`: Klein's converse theorem for nonsingular treediagonal matrices.
- `Matrix.pinv_fromBlocks_diag`, `Matrix.pinv_submatrix_bijective`: block-diagonal and permutation equivariance of `Matrix.pinv`.

**Literature-linked results**

- *theorem, exact match* — (Weakly) Γ-treediagonal matrices, the treeangle factorization property along tree paths, the 1D triangle property, and pentadiagonal matrices. (5 declarations; Brualdi & Ryser 1991; Horn & Johnson 2013)
- *theorem, exact match* — Barrett/Klein 2×2 edge-minor nonsingularity, explicit inverse entries, equivalence between treediagonal and treeangle inverses, and block-diagonal pseudoinverse identity. (8 declarations; Brualdi & Ryser 1991; Horn & Johnson 2013; Ben-Israel & Greville 2003)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*


### Lower-Triangular Matrix Groups and Vaserstein–Wheland Decomposition

`PaperLib.LinearAlgebra.Matrix.TriangularGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TriangularGroup.lean) · 29 public theorems · 9 definitions · 864 lines

This module develops lower-triangular and lower-unitriangular subgroups of $\mathrm{GL}_m(R)$ and the constructive Vaserstein–Wheland three-factor decompositions over commutative rings of Bass stable range one (`Ring.HasStableRangeOne R`), inside `namespace Matrix`:

1. **Lower-triangular and lower-unitriangular matrix groups**: `Matrix.IsLowerUnitriangular`, `Matrix.lowerTriangularGroup`, `Matrix.lowerUnitriangularGroup`, order-reversing reindexing equivalence with `Matrix.IsUpperUnitriangular`, inverse-transpose identifications with `TauCeti.upperTriangularGroup` and `TauCeti.upperUnitriangularGroup`, and surjectivity of entrywise base change along arbitrary surjective commutative ring homomorphisms.
2. **Vaserstein–Wheland three-factor decompositions**: constructive inductive proof of $\mathrm{GL}_n(R) = \mathrm{UT}_n(R)\,\mathrm{U}_n^{\mathrm{lw}}(R)\,\mathrm{U}_n^{\mathrm{up}}(R)$ and its inverse-transpose dual $\mathrm{GL}_n(R) = \mathrm{LT}_n(R)\,\mathrm{U}_n^{\mathrm{up}}(R)\,\mathrm{U}_n^{\mathrm{lw}}(R)$ over any commutative ring of Bass stable range one (`Ring.HasStableRangeOne R`).

**Main declarations**

- `Matrix.IsLowerUnitriangular`, `Matrix.isLowerUnitriangular_def`, `Matrix.IsLowerUnitriangular.toGL`, `Matrix.lowerTriangularGroup`, `Matrix.lowerUnitriangularGroup`, `Matrix.LowerTriangularGroup.mem_iff`, `Matrix.LowerUnitriangularGroup.mem_iff`, `Matrix.LowerUnitriangularGroup.ext`, `Matrix.lowerTriangularGroupEquivUpper`, `Matrix.lowerUnitriangularGroupEquivUpper`, `Matrix.upperUnitriangularGroup_map_surjective`, `Matrix.LowerUnitriangularGroup.map_surjective`.
- `Matrix.exists_upperTri_mul_lowerUnitri_mul_upperUnitri_of_hasStableRangeOne`, `Matrix.exists_lowerTri_mul_upperUnitri_mul_lowerUnitri_of_hasStableRangeOne`.

**Literature-linked results**

- *theorem, exact match* — Lower-unitriangular predicate, lower-(uni)triangular subgroups of GL_m(R), and inverse-transpose group equivalences with upper-(uni)triangular subgroups. (5 declarations; Lam 1999; Lang 2002)
- *theorem, exact match* — Vaserstein-Wheland three-factor triangular decompositions U L U' and L U L' in GL_m(R) over commutative rings of Bass stable range one. (2 declarations; Vaserstein & Wheland 1990)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Vaserstein & Wheland 1990](https://doi.org/10.1016/0024-3795(90)90270-m), *Commutators and companion matrices over rings of stable rank 1*


### Jordan Types of Strictly Upper-Triangular Matrices and Borodin's Recursion

`PaperLib.LinearAlgebra.Matrix.TriangularJordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TriangularJordan.lean) · 40 public theorems · 7 definitions · 1,142 lines

This module develops Jordan partitions of nilpotent matrices over a field, the upper-left bordering decomposition of strictly upper-triangular matrices, the ascending extension subspace chain governing Young-diagram column transitions, and Borodin's corner recursion for counting strictly upper-triangular matrices of prescribed Jordan type over a finite field.

**Main definitions**

- `Matrix.jordanPartition`: Jordan partition of a nilpotent square matrix `A` over `F`.
- `Matrix.strictUpperEquivProd`: bordering bijection for `(n + 1) × (n + 1)` strictly upper-triangular matrices as `(B, v)`.
- `Matrix.jordanExtendSubspace`: ascending chain `{v | (B ^ k) *ᵥ v ∈ range (B ^ (k + 1)).mulVecLin}`.
- `Matrix.strictUpperJordanPartitionEquiv`: corner-erasure decomposition of strictly upper-triangular `(n + 1) × (n + 1)` matrices with Jordan partition `lam`.
- `Matrix.borodinWeight`, `Matrix.strictUpperJordanPoly`: Borodin corner weights and polynomials `P_lam ∈ ℤ[X]`.

**Main results**

- `Matrix.jordanPartition_zero`, `Matrix.jordanPartition_conjAct`, `Matrix.card_filter_jordanPartition_parts`, `Matrix.colLen_ofPartition_jordanPartition`, `Matrix.count_jordanPartition_parts_succ`: rank-difference and invariance formulas.
- `Matrix.card_strictUpperTriangular`: `|R| ^ (n.choose 2)` count of strictly upper-triangular matrices.
- `Matrix.monotone_jordanExtendSubspace`, `Matrix.finrank_jordanExtendSubspace`, `Matrix.rank_strictUpperEquivProd_symm_pow_succ`, `Matrix.jordanPartition_strictUpperEquivProd_symm_eq_iff`: extension subspace and corner rules.
- `Matrix.card_strictUpperTriangular_jordanPartition_eq_eval`, `Matrix.sum_strictUpperJordanPoly_eq`: Borodin counting formula over finite fields and `∑ lam, P_lam = X ^ (n.choose 2)`.

**Literature-linked results**

- *theorem, exact match* — Jordan partition of a nilpotent matrix, bordering equivalence, extension subspace chain, Borodin corner weight, and counting polynomial over 𝔽_q. (6 declarations; Borodin 1995; Lang 2002)
- *theorem, exact match* — Kernel-dimension characterization of Jordan partition parts, unique Young-diagram corner transition under bordering, and Borodin's polynomial formula counting strictly upper-triangular matrices of prescribed Jordan type over 𝔽_q. (5 declarations; Borodin 1995)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Borodin 1995](https://doi.org/10.1007/bf01077476), *Limit Jordan normal form of large triangular matrices over a finite field*


### Powers of Triangular Matrices: Binomial Domination and Polynomial-Exponential Representation

`PaperLib.LinearAlgebra.Matrix.TriangularPowers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TriangularPowers.lean) · 23 public theorems · 4 definitions · 1,426 lines

This module develops two complementary structural theorems for powers `M ^ n` of finite square triangular and DAG-supported matrices, placed in canonical Mathlib `namespace Matrix`:

1. **Truncated binomial-power majorants and DAG / upper-triangular row-sum domination**: Defines `Matrix.triangularBinomBound R h n ρ μ` as the truncated binomial sum `∑ m ∈ range (h + 1), (n.choose m : R) * μ ^ m * ρ ^ (n - m)` over an arbitrary semiring `R`, establishes its boundary values, height-step splitting, full binomial stabilization, Pascal recurrence, nonnegativity, and height monotonicity, and proves the general strict-descent row-sum bound over any ordered commutative ring (`Matrix.sum_pow_apply_le_triangularBinomBound`) together with its specializations to `Matrix.IsUpperTriangular` on finite linearly ordered types and `Fin m`.
2. **Exact polynomial-exponential representation of upper-triangular matrix powers**: Over any field `K` of characteristic zero and any upper-triangular matrix `M : Matrix (Fin m) (Fin m) K` (as well as on any finite linearly ordered index type `ι`), proves that for every `(i, j)` there exists a finite family of polynomials `p : K → K[X]` of degree `< m` supported on `M.diagSet \ {0}` and a finite initial correction `c : Fin m → K` such that `(M ^ n) i j = (∑ λ ∈ M.diagSet \ {0}, (p λ).eval (n : K) * λ ^ n) +` `if h : n < m then c ⟨n, h⟩ else 0` for **all** `n : ℕ`, yielding the pure polynomial-exponential formula `(M ^ n) i j = ∑ λ ∈ M.diagSet, (p λ).eval (n : K) * λ ^ n` for all `m ≤ n`, together with bounded integer-diagonal specializations over `ℚ` (`Finset.range (D + 1)`).
3. **Concrete `[Nontrivial]` witnesses**: Includes a `3 × 3` upper-triangular integer matrix with non-uniform diagonal entries witnessing binomial domination, and the explicit `3 × 3` Jordan-zero-tail matrix `[[0, 1, 0], [0, 0, 1], [0, 0, 2]]` over `ℚ` witnessing exact polynomial-exponential representation for `3 ≤ n` and sharpness of the threshold `m ≤ n` at `n = 1`.

**Main declarations**

- `Matrix.triangularBinomBound`, `Matrix.triangularBinomBound_def`, `Matrix.triangularBinomBound_zero_left`, `Matrix.triangularBinomBound_zero_right`, `Matrix.triangularBinomBound_zero_mu`, `Matrix.triangularBinomBound_succ_height`, `Matrix.triangularBinomBound_eq_add_pow_of_le`, `Matrix.triangularBinomBound_pascal`, `Matrix.triangularBinomBound_nonneg`, `Matrix.triangularBinomBound_mono_height`
- `Matrix.pow_apply_eq_zero_of_not_mem`, `Matrix.sum_pow_apply_le_triangularBinomBound`, `Matrix.sum_pow_apply_le_triangularBinomBound_of_le`, `Matrix.sum_pow_apply_le_triangularBinomBound_of_isUpperTriangular`, `Matrix.univ_sum_pow_apply_le_triangularBinomBound_of_isUpperTriangular`, `Matrix.fin_sum_pow_apply_le_triangularBinomBound_of_isUpperTriangular`
- `Matrix.diagSet`, `Matrix.diagSet_def`, `Matrix.mem_diagSet`
- `Matrix.exists_poly_exp_pow_apply_all`, `Matrix.exists_poly_exp_pow_apply_of_le`, `Matrix.exists_poly_exp_pow_apply_of_linearOrder`, `Matrix.exists_poly_exp_int_pow_apply_range`
- `Matrix.triNonUnifInt3`, `Matrix.triNonUnifInt3_witness`, `Matrix.jordanZeroTailRat3`, `Matrix.jordanZeroTailRat3_witness`

**Literature-linked results**

- *theorem, exact match* — Truncated binomial-power bound ∑_{m &lt; h} C(n, m) ρ^{n-m} μ^m and set of distinct diagonal entries. (2 declarations; Horn & Johnson 2013; Varga 2000)
- *theorem, exact match* — Row-sum domination of powers of DAG and upper-triangular matrices by truncated binomial bounds and polynomial-exponential representations of (Mⁿ)_{ij}. (6 declarations; Horn & Johnson 2013; Varga 2000; Brualdi & Ryser 1991)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*


### Upper-Triangular, Constant-Diagonal, and Upper-Toeplitz Matrix Subrings

`PaperLib.LinearAlgebra.Matrix.TriangularSubring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TriangularSubring.lean) · 54 public theorems · 23 definitions · 922 lines

This module constructs the canonical chain of matrix subrings `V_n(R) ≤ D_n(R) ≤ T_n(R)` and the diagonal subring `Diag_n(R) ≤ T_n(R)` over arbitrary (possibly noncommutative) unital rings `R`, establishes the explicit ring isomorphism `V_n(R) ≃+* R[X] ⧸ (X ^ n)` for `n ≠ 0`, and classifies all nonzero proper two-sided ideals of `T_2(F)` over a division ring `F` together with their explicit quotient ring equivalences over arbitrary rings `R`.

**Main declarations**

- `Matrix.upperTriangularSubring`, `Matrix.upperTriangularSubring_def`, `Matrix.mem_upperTriangularSubring`, `Matrix.toSubsemiring_upperTriangularSubring`, `Matrix.single_mem_upperTriangularSubring`: the subring `T_n(R)` of upper-triangular matrices on a finite linearly ordered index type `n`, extending `Matrix.blockTriangularSubsemiring`.
- `Matrix.diagonalSubring`, `Matrix.diagonalSubring_def`, `Matrix.mem_diagonalSubring`, `Matrix.diagonal_mem_diagonalSubring`, `Matrix.diagonalSubring_le_upperTriangularSubring`: the subring of diagonal matrices and its inclusion into `T_n(R)`.
- `Matrix.constDiagUpperTriangularSubring`, `Matrix.constDiagUpperTriangularSubring_def`, `Matrix.mem_constDiagUpperTriangularSubring`, `Matrix.constDiagUpperTriangularSubring_le_upperTriangularSubring`, `Matrix.single_mem_constDiagUpperTriangularSubring`, `Matrix.diagonal_const_mem_constDiagUpperTriangularSubring`: the constant-diagonal upper-triangular subring `D_n(R)` on `Fin n`.
- `Matrix.upperToeplitzSubring`, `Matrix.upperToeplitzSubring_def`, `Matrix.mem_upperToeplitzSubring`, `Matrix.upperToeplitzSubring_le_constDiagUpperTriangularSubring`, `Matrix.jordanShift_mem_upperToeplitzSubring`, `Matrix.single_zero_last_mem_upperToeplitzSubring`: the upper-Toeplitz subring `V_n(R)` on `Fin n`.
- `Matrix.polyToUpperToeplitzRingHom`, `Matrix.polyToUpperToeplitzRingHom_def`, `Matrix.polyToUpperToeplitzRingHom_apply`, `Matrix.coe_polyToUpperToeplitzRingHom_X`, `Matrix.ker_polyToUpperToeplitzRingHom`, `Matrix.polyToUpperToeplitzRingHom_surjective`, `Matrix.upperToeplitzQuotientEquiv`, `Matrix.upperToeplitzQuotientEquiv_def`, `Matrix.upperToeplitzQuotientEquiv_apply`, `Matrix.upperToeplitzQuotientEquiv_symm_apply_mk`, `Polynomial.subsingleton_quotient_span_X_pow_zero`: the canonical surjective ring homomorphism `R[X] →+* V_n(R)` with two-sided kernel `(X ^ n)`, the explicit ring isomorphism `V_n(R) ≃+* R[X] ⧸ (X ^ n)` for `[NeZero n]`, and subsingleton collapse at `n = 0`.
- `Matrix.strictUpperIdeal2`, `Matrix.firstRowIdeal2`, `Matrix.secondColIdeal2`, `Matrix.eq_strictUpperIdeal2_or_firstRowIdeal2_or_secondColIdeal2`, `Matrix.upperTriangular2QuotStrictUpperEquiv`, `Matrix.upperTriangular2QuotFirstRowEquiv`, `Matrix.upperTriangular2QuotSecondColEquiv`: the three canonical two-sided ideals of `T_2(R)`, complete classification of nonzero proper two-sided ideals of `T_2(F)` over any division ring `F`, and explicit quotient ring equivalences `T_2(R) ⧸ I_0 ≃+* R × R` and `T_2(R) ⧸ I_1 ≃+* R ≃+* T_2(R) ⧸ I_2`.
- `Matrix.upperToeplitzSubring_three_int_lt_constDiagUpperTriangularSubring`, `Matrix.constDiagUpperTriangularSubring_three_int_lt_upperTriangularSubring`, `Matrix.diagonalSubring_two_int_lt_upperTriangularSubring`, `Matrix.upperTriangularSubring_two_int_lt_top`, `Matrix.strictUpperIdeal2_rat_witness`: concrete nontrivial witnesses over `ℤ` and `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Upper-triangular, diagonal, constant-diagonal, and upper-Toeplitz matrix subrings, truncated polynomial quotient isomorphism, and the three proper nonzero two-sided ideals of T_2(F) with quotient isomorphisms. (12 declarations; Lam 1999; Chase 1961)
- *theorem, exact match* — Identification of V_n(R) with R[X]/(Xⁿ) and complete classification of nonzero proper two-sided ideals of T_2(F) over a division ring. (5 declarations; Lam 1999; Chase 1961)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Chase 1961](https://doi.org/10.1017/s0027763000002208), *A Generalization of the Ring of Triangular Matrices*


### DFT Diagonalization of Periodic Tridiagonal Circulant and 2D Block-Circulant Matrices

`PaperLib.LinearAlgebra.Matrix.TridiagonalCirculant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TridiagonalCirculant.lean) · 67 public theorems · 6 definitions · 1,178 lines

Flags: 1 formalization caveat

Unitary discrete Fourier transform (DFT) diagonalization of general row-circulant matrices over `ℂ`, exact determinant and characteristic polynomial formulas, 1D periodic tridiagonal circulant matrices `Matrix.tridiagCirculant` (including symmetric cosine and antisymmetric sine spectra), 2D periodic block-circulant lattice matrices `Matrix.lattice2DMatrix` diagonalized by `posDFTMatrix N ⊗ₖ posDFTMatrix M`, and low-dimensional concrete witnesses.

**Main declarations**

- **Unitary DFT diagonalization of row-circulant matrices**:
- `Matrix.dftRoot`, `Matrix.dftRoot_pow_self`, `Matrix.isPrimitiveRoot_dftRoot`.
- `Matrix.rowCirculantEigenvalues`, `Matrix.rowCirculantEigenvalues_apply`, `Matrix.rowCirculant_mul_posDFTMatrix`, `Matrix.posDFTMatrix_conjTranspose_mul_rowCirculant_mul_posDFTMatrix`, `Matrix.rowCirculant_eq_posDFTMatrix_mul_diagonal_mul_conjTranspose`, `Matrix.det_scalar_sub_rowCirculant`, `Matrix.charpoly_rowCirculant_eq_prod`, `Matrix.charpoly_map_ofReal_rowCirculant`, `Matrix.map_charpoly_rowCirculant`.
- **1D periodic tridiagonal circulant matrices and spectra**:
- `Matrix.tridiagCirculantRow`, `Matrix.tridiagCirculant`, `Matrix.map_tridiagCirculant`, `Matrix.isSymm_tridiagCirculant_of_eq`, `Matrix.isHermitian_tridiagCirculant_of_eq`, `Matrix.isHermitian_tridiagCirculant_ofReal_of_eq`.
- Explicit entry formulas for `N = 1`, `N = 2`, and `3 ≤ N`.
- `Matrix.tridiagCirculantEigenvalue`, `Matrix.rowCirculantEigenvalues_tridiagCirculantRow`, `Matrix.posDFTMatrix_conjTranspose_mul_tridiagCirculant_mul_posDFTMatrix`, `Matrix.det_scalar_sub_tridiagCirculant`, `Matrix.charpoly_tridiagCirculant`, `Matrix.charpoly_map_ofReal_tridiagCirculant`.
- Symmetric and antisymmetric specializations: `Matrix.tridiagCirculantEigenvalue_symm`, `Matrix.tridiagCirculantEigenvalue_symm_neg`, `Matrix.tridiagCirculantEigenvalue_antisymm`, `Matrix.star_tridiagCirculantEigenvalue_ofReal`, `Matrix.star_tridiagCirculantEigenvalue_antisymm`, `Matrix.tridiagCirculantEigenvalue_antisymm_four_mul`.
- **2D periodic block-circulant lattice matrices**:
- `Matrix.lattice2DMatrix`, `Matrix.map_lattice2DMatrix`, `Matrix.isSymm_lattice2DMatrix`, `Matrix.isHermitian_lattice2DMatrix`, `Matrix.isHermitian_lattice2DMatrix_ofReal`, explicit 5-point stencil formulas for `3 ≤ N`, `3 ≤ M`.
- `Matrix.posDFTMatrix_kronecker_mem_unitaryGroup`, `Matrix.posDFTMatrix_kronecker_conjTranspose_mul_lattice2DMatrix`, `Matrix.lattice2DMatrix_eq_posDFTMatrix_kronecker_mul_diagonal_mul_conjTranspose`, `Matrix.det_scalar_sub_lattice2DMatrix`, `Matrix.charpoly_lattice2DMatrix`, `Matrix.charpoly_map_ofReal_lattice2DMatrix`.
- **Concrete witnesses**:
- `Matrix.tridiagCirculant_fin_one_witness`, `Matrix.tridiagCirculant_fin_two_witness`, `Matrix.tridiagCirculant_fin_three_symm_witness`, `Matrix.tridiagCirculant_fin_three_antisymm_witness`, `Matrix.tridiagCirculant_fin_four_antisymm_witness`, `Matrix.lattice2DMatrix_fin_two_fin_three_witness`.

**Literature-linked results**

- *theorem, exact match* — Primitive N-th root of unity e^{2πi/N}, circulant DFT eigenvalues, 1D periodic tridiagonal circulant matrix and spectrum, and 2D periodic block-circulant lattice operator. (6 declarations; Horn & Johnson 2013; Bini, Latouche & Meini 2005)
- *theorem, exact match* — Unitary DFT diagonalization and characteristic polynomial factorizations for general circulants, 1D tridiagonal circulants, and 2D Kronecker block-circulant lattice matrices. (9 declarations; Horn & Johnson 2013; Bini, Latouche & Meini 2005; Golub & Van Loan 2013)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bini, Latouche & Meini 2005](https://doi.org/10.1093/acprof:oso/9780198527688.001.0001), *Numerical Methods for Structured Markov Chains*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Tridiagonal Matrix Recurrences and Disjoint Adjacent-Transposition Matchings

`PaperLib.LinearAlgebra.Matrix.TridiagonalMatchings` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TridiagonalMatchings.lean) · 61 public theorems · 5 definitions · 1,375 lines

This module develops general `n × n` tridiagonal matrices (`Matrix.tridiagBands`) and unit-skew tridiagonal matrices (`Matrix.unitSkewTridiag`) over arbitrary commutative rings and fields, together with their three-term determinant recurrences and Leibniz matching expansions:

1. **General and unit-skew tridiagonal matrices**: `Matrix.tridiagBands` (subdiagonal `a`, diagonal `b`, superdiagonal `c`) and `Matrix.unitSkewTridiag` (subdiagonal `1`, diagonal `β`, superdiagonal `-1`), with definitional equations, `@[simp, grind =]` entry formulas, transposition, and entrywise map functoriality.
2. **Three-term determinant recurrences**: low-order evaluations (`n = 0, 1, 2`), top-left Laplace expansion recurrences (`Matrix.det_tridiagBands_succ_succ`, `Matrix.det_unitSkewTridiag_succ_succ`), transposition and order-reversal (`Fin.revPerm`) symmetry, and bottom-right prefix recurrences (`Matrix.det_tridiagBands_castSucc`, `Matrix.det_unitSkewTridiag_castSucc`).
3. **Adjacent-transposition matchings and Leibniz expansions**: `Matrix.adjacentTransposition`, `Matrix.IsAdjacentMatching` (`∀ i, Nat.dist (σ i).1 i.1 ≤ 1`), involution and pairwise-disjoint adjacent-transposition list characterizations (`Matrix.isAdjacentMatching_involution`, `Matrix.isAdjacentMatching_iff_exists_disjoint_list`), exact sign formula (`Matrix.sign_of_isAdjacentMatching`), `Matrix.adjacentMatchingFinset`, the Leibniz matching formula `Matrix.det_unitSkewTridiag_eq_sum_adjacentMatching`, the cleared-denominator field matching formula `Matrix.prod_mul_det_unitSkewTridiag_eq_sum_adjacentMatching`, Fibonacci cardinality recurrence, and concrete `Fin 4` five-term witnesses (`Matrix.unitSkewTridiag_fin_four_witness`).

**Main declarations**

- `Matrix.tridiagBands`, `Matrix.tridiagBands_def`, `Matrix.tridiagBands_apply_self`, `Matrix.tridiagBands_apply_succ_left`, `Matrix.tridiagBands_apply_succ_right`, `Matrix.tridiagBands_apply_eq_zero`, `Matrix.tridiagBands_transpose`, `Matrix.tridiagBands_map`
- `Matrix.unitSkewTridiag`, `Matrix.unitSkewTridiag_def`, `Matrix.unitSkewTridiag_apply_self`, `Matrix.unitSkewTridiag_apply_succ_left`, `Matrix.unitSkewTridiag_apply_succ_right`, `Matrix.unitSkewTridiag_apply_eq_zero`
- `Matrix.det_tridiagBands_zero`, `Matrix.det_tridiagBands_one`, `Matrix.det_tridiagBands_two`, `Matrix.det_unitSkewTridiag_zero`, `Matrix.det_unitSkewTridiag_one`, `Matrix.det_unitSkewTridiag_two`
- `Matrix.det_tridiagBands_succ_succ`, `Matrix.det_tridiagBands_add_three`, `Matrix.det_tridiagBands_castSucc`, `Matrix.det_tridiagBands_castSucc_add_three`, `Matrix.det_unitSkewTridiag_succ_succ`, `Matrix.det_unitSkewTridiag_castSucc`
- `Matrix.adjacentTransposition`, `Matrix.IsAdjacentMatching`, `Matrix.isAdjacentMatching_involution`, `Matrix.isAdjacentMatching_iff_exists_disjoint_list`, `Matrix.sign_of_isAdjacentMatching`, `Matrix.adjacentMatchingFinset`, `Matrix.mem_adjacentMatchingFinset`, `Matrix.adjacentMatchingFinset_zero`, `Matrix.adjacentMatchingFinset_one`, `Matrix.adjacentMatchingFinset_two`, `Matrix.card_adjacentMatchingFinset_four`
- `Matrix.det_unitSkewTridiag_eq_sum_adjacentMatching`, `Matrix.prod_mul_det_unitSkewTridiag_eq_sum_adjacentMatching`, `Matrix.unitSkewTridiag_fin_four_witness`

**Literature-linked results**

- *theorem, exact match* — General three-band tridiagonal matrix, unit-skew tridiagonal matrix, adjacent transpositions, and disjoint adjacent-transposition matchings. (5 declarations; Brualdi & Ryser 1991; Horn & Johnson 2013)
- *theorem, exact match* — Three-term continuant determinant recurrences, characterization of adjacent matchings, combinatorial Leibniz matching expansion of det(unitSkewTridiag), and Fibonacci recurrence for matching counts. (6 declarations; Brualdi & Ryser 1991; Horn & Johnson 2013)

**Sources**: [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Strict Root Interlacing and Symmetrizable Tridiagonal Matrices

`PaperLib.LinearAlgebra.Matrix.TridiagonalSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TridiagonalSpectrum.lean) · 74 public theorems · 6 definitions · 1,120 lines

Flags: 2 formalization caveats

This module develops strict root interlacing for finite real sets and separable real-rooted polynomials together with the spectral theory of symmetrizable and zero-diagonal tridiagonal matrices. All definitions and results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Finset.StrictlyInterlaces`: strict interlacing of two finite subsets of `ℝ`.
- `Polynomial.HasStrictlyInterlacingRoots`: strict root interlacing for nonzero splitting separable polynomials in `ℝ[X]`.
- `Matrix.tridiagonalSymmScale`, `Matrix.tridiagonalSymmDiag`, `Matrix.tridiagonalSymmOffDiag`: positive diagonal scaling, invertible diagonal matrix, and symmetrized off-diagonal sequence for `Matrix.tridiagonalMatrix`.
- `Matrix.alternatingSignDiag`: alternating-sign invertible diagonal matrix `diag(1, -1, 1, …, (-1)^(n - 1))` over a commutative ring.

**Main results**

- `Finset.strictlyInterlaces_iff_sort_ge`, `Finset.StrictlyInterlaces.disjoint`, `Finset.strictlyInterlaces_image_neg_iff`: descending-order equivalence, disjointness, and negation symmetry of `Finset.StrictlyInterlaces`.
- `Finset.strictlyInterlaces_filter_roots_of_sign_alternation`, `Finset.strictlyInterlaces_filter_roots_of_sign_alternation_neg`: Intermediate Value Theorem sign-alternation criteria for filtered polynomial root sets.
- `Polynomial.hasStrictlyInterlacingRoots_iff_separable`, `Polynomial.hasStrictlyInterlacingRoots_iff_hasInterlacingRoots_and_isCoprime`: separability and coprime weak-interlacing characterizations of `Polynomial.HasStrictlyInterlacingRoots`.
- `Polynomial.sign_eval_derivative_sortedRootsDesc`, `Polynomial.HasStrictlyInterlacingRoots.sign_eval_sortedRootsDesc`: derivative and evaluation `Real.sign` alternation along descending roots.
- `Matrix.tridiagonalSymmDiag_conj_tridiagonalMatrix`, `Matrix.splits_charpoly_tridiagonalMatrix`, `Matrix.nodup_roots_charpoly_tridiagonalMatrix`, `Matrix.separable_charpoly_tridiagonalMatrix`: positive diagonal symmetrization, real-rootedness, and eigenvalue simplicity under `0 < a i * c i`.
- `Matrix.hasStrictlyInterlacingRoots_charpoly_tridiagonalMatrix_leading`, `Matrix.hasStrictlyInterlacingRoots_charpoly_tridiagonalMatrix_trailing`: strict interlacing of leading and trailing `n × n` principal submatrices inside `(n + 1) × (n + 1)` tridiagonal matrices.
- `Matrix.charpoly_tridiagonalMatrix_zero_diag_comp_neg_X`, `Matrix.neg_mem_roots_charpoly_tridiagonalMatrix_zero_diag_iff`, `Matrix.zero_mem_roots_charpoly_tridiagonalMatrix_zero_diag_iff_odd`: zero-diagonal characteristic polynomial parity and root symmetry about `0`.

**Literature-linked results**

- *theorem, exact match* — Strict interlacing predicates for finite real sets and polynomials, positive-diagonal symmetrization scaling for Jacobi matrices, and alternating-sign similarity matrix. (6 declarations; Horn & Johnson 2013; Golub & Van Loan 2013)
- *theorem, exact match* — Diagonal symmetrization of sign-consistent tridiagonal matrices, simplicity and real-rootedness of the spectrum, strict Sturm interlacing of principal submatrix spectra, and ±λ reflection symmetry for zero-diagonal tridiagonal matrices. (9 declarations; Horn & Johnson 2013; Golub & Van Loan 2013; Bhatia 1997)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*


### Symmetric `(0,1)`-Tridiagonal Toeplitz Matrices and Chebyshev-II Diagonalization

`PaperLib.LinearAlgebra.Matrix.TridiagonalToeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TridiagonalToeplitz.lean) · 41 public theorems · 5 definitions · 944 lines

Algebraic determinant theory over arbitrary commutative rings and complete real spectral diagonalization and integer power formulas for the `n × n` symmetric `(0,1)`-tridiagonal Toeplitz matrix `Matrix.tridiagUnit R n` (the adjacency matrix of the path graph `P_n`).

**Main declarations**

- `Matrix.tridiagUnit`, `Matrix.tridiagUnit_def`, `Matrix.tridiagUnit_apply`, `Matrix.tridiagUnit_transpose`, `Matrix.isSymm_tridiagUnit`, `Matrix.map_tridiagUnit`: the `n × n` symmetric `(0,1)`-tridiagonal Toeplitz matrix and basic symmetries.
- `Matrix.det_smul_one_add_tridiagUnit_succ_succ`, `Matrix.det_smul_one_add_tridiagUnit`, `Matrix.det_smul_one_sub_tridiagUnit_eq_add`, `Matrix.det_smul_one_sub_tridiagUnit`, `Matrix.charpoly_tridiagUnit`, `Matrix.det_smul_one_add_tridiagUnit_eq_chebyshevU`: three-term determinant recurrence, identification with the rescaled Chebyshev polynomials `Polynomial.Chebyshev.S`, sign-similarity invariance, and `Polynomial.Chebyshev.U` characterization when `2` is invertible.
- `Matrix.tridiagUnit_mulVec_chebyshevS`: Chebyshev-II eigenvector identity over any commutative ring at roots of `Polynomial.Chebyshev.S R m`.
- `Matrix.tridiagEigenvalue`, `Matrix.tridiagEigenWeight`, `Matrix.tridiagEigenMatrix`, `Matrix.tridiagEigenMatrixInv`, `Matrix.sum_sin_tridiagAngle_mul_sin`, `Matrix.det_smul_one_sub_tridiagUnit_eq_zero_iff`, `Matrix.chebyshevU_rev_eval_tridiagEigenvalue`, `Matrix.tridiagUnit_mul_tridiagEigenMatrix`, `Matrix.tridiagEigenMatrixInv_mul_tridiagEigenMatrix`, `Matrix.tridiagEigenMatrix_mul_tridiagEigenMatrixInv`, `Matrix.tridiagUnit_pow_eq`, `Matrix.tridiagUnit_pow_apply`: real eigenvalues, discrete sine orthogonality, explicit Chebyshev-II eigenvector diagonalization, inverse, and integer powers.
- `Matrix.tridiagUnit_finTwo_witness`, `Matrix.tridiagUnit_finThree_eigen_witness`, `Matrix.tridiagUnit_finTwo_nonEigen_sharpness`: concrete low-dimensional witnesses and sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Path-graph (0, 1)-tridiagonal Toeplitz matrix, exact eigenvalues 2 cos((k+1)π/(m+1)), normalization weights, and Chebyshev-II / discrete-sine eigenvector matrices. (5 declarations; Noschese, Pasquini & Reichel 2012; Yueh & Cheng 2008; Chung 1996)
- *theorem, exact match* — Chebyshev-II determinant and characteristic polynomial formulas, exact spectral diagonalization of symmetric (0, 1)-tridiagonal Toeplitz matrices, and closed-form power expansion. (6 declarations; Noschese, Pasquini & Reichel 2012; Yueh & Cheng 2008; Horn & Johnson 2013; Chung 1996)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Chung 1996](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Noschese, Pasquini & Reichel 2012](https://doi.org/10.1002/nla.1811), *Tridiagonal Toeplitz matrices: properties and novel applications*; [Yueh & Cheng 2008](https://doi.org/10.1017/s1446181108000102), *EXPLICIT EIGENVALUES AND INVERSES OF TRIDIAGONAL TOEPLITZ MATRICES WITH FOUR PERTURBED CORNERS*


### Twisted Circulant Matrices, Radial DFT Diagonalization, and Diagonal Dominance

`PaperLib.LinearAlgebra.Matrix.TwistedCirculant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/TwistedCirculant.lean) · 95 public theorems · 9 definitions · 1,025 lines

Flags: 3 formalization caveats

Algebraic and analytic theory of subdiagonal nilpotent shifts, `ε`-twisted cyclic shifts (`α`-circulants in the Bini–Latouche–Meini sense), lower-triangular Toeplitz and twisted circulant polynomials, radial diagonal scalings, positive-phase unitary DFT, block-diagonal Kronecker pencils, and the diagonal-dominance bridge for twisted eigenvalues.

**Main declarations**

- `subdiagShift`, `twistedShift`, `lowerToeplitzPoly`, `twistedCirculantPoly`, `posDFTMatrix`, `twistedScaleDiagReal`, `twistedScaleDiag`, `twistedEigenvalues`, `blockDiagLeft`.
- `twistedShift_pow_apply_of_lt`, `twistedShift_pow_self`, `twistedCirculantPoly_sub_lowerToeplitzPoly_eq_smul_sum`, `l2_opNorm_twistedCirculantPoly_sub_lowerToeplitzPoly_le`, `continuous_twistedCirculantPoly`, `l2CondNumber_twistedScaleDiagReal`, `tendsto_l2CondNumber_twistedScaleDiagReal_atTop`.
- `twistedShift_diagonalization`, `twistedCirculantPoly_diagonalization`, `twistedEigenvalues_eq_sqrt_mul_posDFTMatrix_mulVec`, `twistedCirculantPoly_kronecker_pencil_diagonalization`, `l2CondNumber_posDFTMatrix_mul_twistedScaleDiag_kronecker_one`.
- `isRowDiagDominant_lowerToeplitzPoly_iff`, `isColDiagDominant_lowerToeplitzPoly_iff`, `re_twistedEigenvalues_ge_of_mem_Icc`, `re_twistedEigenvalues_ge_of_mem_Ioc`, `re_twistedEigenvalues_nonneg_of_isRowDiagDominant`.

**Literature-linked results**

- *theorem, exact match* — Subdiagonal shift, α-circulant twisted shift, lower-Toeplitz and twisted circulant matrix polynomials, positive-phase unitary DFT, radial diagonal scaling D_ε, twisted DFT eigenvalues, and left-indexed block-diagonal matrices. (9 declarations; Bini, Latouche & Meini 2005; Horn & Johnson 2013)
- *theorem, exact match* — Spectral-norm approximation error of α-circulant approximations, condition number of radial scaling, exact DFT similarity diagonalization of α-circulants and Kronecker pencils, and Geršgorin/diagonal-dominance real-part bounds. (7 declarations; Bini, Latouche & Meini 2005; Varga 1976; Horn & Johnson 2013)

**Sources**: [Bini, Latouche & Meini 2005](https://doi.org/10.1093/acprof:oso/9780198527688.001.0001), *Numerical Methods for Structured Markov Chains*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Varga 1976](https://doi.org/10.1016/0024-3795(76)90037-9), *On recurring theorems on diagonal dominance*


### Nilpotent and Unipotent Element Bounds in $\mathrm{GL}(n, F)$ and $\mathrm{Sp}(2m, F)$

`PaperLib.LinearAlgebra.Matrix.UnipotentCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/UnipotentCount.lean) · 19 public theorems · 5 definitions · 1,297 lines

This module establishes the Cayley transform bijection between unipotent and nilpotent elements in odd characteristic, together with elementary sharp-order upper bounds on the number of nilpotent and unipotent matrices in $\mathrm{GL}(n, F)$ and $\mathrm{Sp}(2m, F)$ over any finite field $F$.

**Main definitions**

- `PaperLib.Matrix.cayleyOfUnipotent`: the Cayley transform $(u - 1)(u + 1)^{-1}$ of a unipotent element in a ring where $2$ is a unit.
- `PaperLib.Matrix.unipotentOfNilpotent`: the inverse Cayley transform $(1 + n)(1 - n)^{-1}$ of a nilpotent element.
- `PaperLib.Matrix.symplecticUnipotentEquivNilpotent`: the Cayley-transform bijection between unipotent matrices in $\mathrm{Sp}(2m, F)$ and nilpotent matrices in $\mathfrak{sp}(2m, F)$ when $(2 : F) \ne 0$.

**Main results**

- `PaperLib.Matrix.finite_projectivization` and `PaperLib.Matrix.card_sub_one_mul_natCard_projectivization`: finiteness and exact cardinality $(|F| - 1) \cdot \#\mathbb{P}_F(V) = |F|^{\dim_F V} - 1$.
- `PaperLib.Matrix.card_sub_one_pow_mul_natCard_isNilpotent_le_GL`: $(|F| - 1)^n \cdot \#\{N \in M_n(F) \mid N\text{ nilpotent}\} \le \#\mathrm{GL}(n, F)$.
- `PaperLib.Matrix.card_sub_one_pow_mul_natCard_isNilpotent_end_le`: coordinate-free linear-endomorphism version on any finite-dimensional $F$-vector space $V$.
- `PaperLib.Matrix.card_sub_one_pow_mul_natCard_symplectic_nilpotent_le`: $(|F| - 1)^m \cdot \#\{N \in \mathfrak{sp}(2m, F) \mid N\text{ nilpotent}\} \le \#\mathrm{Sp}(2m, F)$.
- `PaperLib.Matrix.card_sub_one_pow_mul_natCard_symplectic_unipotent_le`: in odd characteristic, $(|F| - 1)^m \cdot \#\{U \in \mathrm{Sp}(2m, F) \mid U - I\text{ nilpotent}\} \le \#\mathrm{Sp}(2m, F)$.

**Sources**: [Fine & Herstein 1958](https://doi.org/10.1215/ijm/1255454112), *The probability that a matrix be nilpotent*; [Steinberg 1968](https://doi.org/10.1090/memo/0080), *Endomorphisms of linear algebraic groups*


### Unit-Shift-Invertible Matrices and `GL_n(𝔽₂)` Classification

`PaperLib.LinearAlgebra.Matrix.UnitShiftInvertible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/UnitShiftInvertible.lean) · 5 public theorems · 7 definitions · 612 lines

Theory of square matrices `A : Matrix n n R` such that both `A` and `A - 1` are invertible (`Matrix.IsUnitShiftInvertible`), with structural closure properties, universal existence for all `n ≠ 1` over arbitrary rings, and exact classification and cardinalities over `ZMod 2`.

**Main declarations**

- General API (`Matrix`): `IsUnitShiftInvertible`, `isUnitShiftInvertible_def`, `isUnitShiftInvertible_iff`, `isUnitShiftInvertible_one_sub_iff`, `isUnitShiftInvertible_conj_iff`, `isUnitShiftInvertible_reindex_iff`, `isUnitShiftInvertible_fromBlocks_iff`, `isUnitShiftInvertible_fromBlocks`, `isUnitShiftInvertible_of_isEmpty`, `isUnitShiftInvertible_fin_zero`, `not_isUnitShiftInvertible_zero`, `not_isUnitShiftInvertible_one`, `glUnitShiftEquiv`, `card_gl_isUnit_sub_one`.
- Ring/field characterizations (`Matrix`): `isUnitShiftInvertible_iff_det`, `isUnitShiftInvertible_transpose_iff`, `isUnitShiftInvertible_iff_det_ne_zero`, `isUnitShiftInvertible_iff_no_fixed_point`.
- Witnesses & existence (`Matrix`): `unitShiftWitnessTwo`, `unitShiftWitnessThree`, `isUnitShiftInvertible_unitShiftWitnessTwo`, `isUnitShiftInvertible_unitShiftWitnessThree`, `exists_isUnitShiftInvertible`, `exists_gl_isUnit_sub_one`.
- `ZMod 2` classification & counts (`Matrix`): `not_isUnitShiftInvertible_zmodTwo_fin_one`, `exists_isUnitShiftInvertible_zmodTwo_iff`, `exists_gl_isUnit_sub_one_zmodTwo_iff`, `card_GL_zmodTwo`, `card_GL_zmodTwo_zero`, `card_GL_zmodTwo_one`, `card_GL_zmodTwo_two`, `card_GL_zmodTwo_three`, `isUnitShiftInvertible_fin_two_zmodTwo_iff`, `card_gl_isUnit_sub_one_zmodTwo_zero`, `card_gl_isUnit_sub_one_zmodTwo_one`, `card_gl_isUnit_sub_one_zmodTwo_two`, `card_gl_isUnit_sub_one_zmodTwo_three`.

**Literature-linked results**

- *theorem, exact match* — Unit-shift-invertible predicate (IsUnit A ∧ IsUnit (A - 1)), involution A ↦ 1 - A, and universal 2×2 / 3×3 witnesses. (4 declarations; Henriksen 1974; Lam 1999)
- *theorem, exact match* — Derangement (no nonzero fixed point) characterization, universal existence for all n ≠ 1 over any unital ring, exact cardinality of GL_n(𝔽₂), and counts of fixed-point-free elements for n ≤ 3. (6 declarations; Henriksen 1974; Lang 2002)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Henriksen 1974](https://doi.org/10.1016/0021-8693(74)90013-1), *Two classes of rings generated by their units*


### Extremal Values of Complex Bilinear Forms over Unitary Matrix Subgroups

`PaperLib.LinearAlgebra.Matrix.UnitaryBilinearExtremum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/UnitaryBilinearExtremum.lean) · 12 public theorems · 3 definitions · 556 lines

This module establishes tight upper bounds and attainability results for the squared modulus $\lvert u \cdot (U v) \rvert^2$ of complex bilinear forms over three nested classes of unitary matrices on any finite index type $\iota$, under standard Lean axioms:

1. **Diagonal unitary matrices**: $\lvert u \cdot (U v) \rvert^2 \le \left(\sum_i \lvert u_i v_i \rvert\right)^2$, attained by componentwise phase alignment (`Matrix.norm_sq_dotProduct_mulVec_le_of_isDiag_unitary`, `Matrix.exists_isDiag_unitary_dotProduct_mulVec_eq`).
2. **Full unitary group $\mathrm{U}(\iota)$**: $\lvert u \cdot (U v) \rvert^2 \le \left(\sum_i \lvert u_i \rvert^2\right) \left(\sum_i \lvert v_i \rvert^2\right)$, attained via diagonal phase alignment composed with a real Householder reflection (`Matrix.norm_sq_dotProduct_mulVec_le_of_mem_unitaryGroup`, `Matrix.exists_mem_unitaryGroup_dotProduct_mulVec_eq`).
3. **Block-diagonal unitary matrices**: for a finite partition $P$ of $\iota$, $\lvert u \cdot (U v) \rvert^2 \le \left(\sum_{S \in P} \sqrt{\sum_{i \in S} \lvert u_i \rvert^2} \sqrt{\sum_{i \in S} \lvert v_i \rvert^2}\right)^2$, attained by applying the full unitary construction independently on each block $S \in P$ (`Matrix.IsBlockUnitary`, `Matrix.norm_sq_dotProduct_mulVec_le_of_isBlockUnitary`, `Matrix.exists_isBlockUnitary_norm_sq_dotProduct_mulVec_eq`).

**Public declarations** (extracted from source; the module docstring lists none)

`diagonal_mem_unitaryGroup`, `norm_diag_eq_one_of_isDiag_mem_unitaryGroup`, `norm_sq_dotProduct_mulVec_le_of_isDiag_unitary`, `exists_isDiag_unitary_dotProduct_mulVec_eq`, `exists_isDiag_unitary_norm_sq_dotProduct_mulVec_eq`, `norm_sq_dotProduct_mulVec_le_of_mem_unitaryGroup`, `exists_mem_unitaryGroup_dotProduct_mulVec_eq`, `exists_mem_unitaryGroup_norm_sq_dotProduct_mulVec_eq`, `IsBlockUnitary`, `isBlockUnitary_def`, `isBlockUnitary_iff`, `norm_sq_dotProduct_mulVec_le_of_isBlockUnitary`, `exists_isBlockUnitary_norm_sq_dotProduct_mulVec_eq`

**Literature-linked results**

- *theorem, exact match* — Block-diagonal unitary matrix predicate relative to a partition of the index set. (1 declaration; Horn & Johnson 2013)
- *theorem, exact match* — Sharp Cauchy-Schwarz / triangle-inequality maxima of |u ⋅ (U v)|² and explicit achievability over diagonal, full, and block unitary matrices. (6 declarations; Horn & Johnson 2013; Bhatia 1997)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*


### Unitary Block-Diagonal Subgroup Embedding

`PaperLib.LinearAlgebra.Matrix.UnitaryBlockEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/UnitaryBlockEmbedding.lean) · 27 public theorems · 5 definitions · 389 lines

This module develops the block-diagonal embedding of `N × N` matrices into `M × M` matrices for `N ≤ M` obtained by padding with an `(M - N) × (M - N)` identity block in the lower-right corner, and establishes the induced injective group homomorphism and multiplicative equivalence from the unitary group `U(N)` onto the nested subgroup of `U(M)`.

**Main definitions**

- `Matrix.padBlockEquiv`: the index equivalence `Fin N ⊕ Fin (M - N) ≃ Fin M` for `N ≤ M`.
- `Matrix.unitaryPadBlock`: block-diagonal padding `A ↦ diag(A, I_{M - N})`.
- `Matrix.unitaryEmbedHom`: the injective group homomorphism `Matrix.unitaryGroup (Fin N) ℂ →* Matrix.unitaryGroup (Fin M) ℂ`.
- `Matrix.nestedUnitarySubgroup`: the image subgroup of `Matrix.unitaryEmbedHom` in `Matrix.unitaryGroup (Fin M) ℂ`.
- `Matrix.unitarySubgroupMulEquiv`: the multiplicative equivalence `Matrix.unitaryGroup (Fin N) ℂ ≃* Matrix.nestedUnitarySubgroup N M hNM`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Index decomposition Fin N ⊕ Fin (M - N) ≃ Fin M, identity-padded block matrix A ⊕ I, injective homomorphism U(N) →* U(M), nested subgroup, and group isomorphism. (5 declarations; Lee 2012; Gallier 2011)
- *theorem, exact match* — Characterization of unitarity of padded blocks, injectivity of U(N) ↪ U(M), and membership criterion for the nested subgroup. (3 declarations; Lee 2012; Gallier 2011)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Gallier 2011](https://doi.org/10.1007/978-1-4419-9961-0), *Geometric Methods and Applications for Computer Science and Engineering*


### Complex Symmetric Unitary Matrices and Autonne–Takagi Square Roots

`PaperLib.LinearAlgebra.Matrix.UnitarySymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/UnitarySymmetric.lean) · 18 public theorems · 0 definitions · 665 lines

This module develops the structure theory of complex symmetric unitary matrices (`M ∈ unitaryGroup ι ℂ` with `M.IsSymm`), their equivalence with unitary conjugate-involutions `M * M.map star = 1`, simultaneous real orthogonal diagonalization of commuting real symmetric matrices, explicit unimodular complex square roots, the Autonne–Takagi symmetric unitary square-root factorization `M = U * U` with `Uᴴ * M * U.map star = 1`, the orthonormal fixed-basis normal form for anti-unitary involutions, and explicit low-dimensional witnesses.

**Main declarations**

- **Unitary symmetric vs conjugate-involution characterization and real/imaginary parts**: `Matrix.isSymm_iff_mul_map_star_eq_one`, `Matrix.isSymm_of_mem_unitaryGroup_of_mul_map_star_eq_one`, `Matrix.mul_map_star_eq_one_of_isSymm`, `Matrix.isHermitian_map_re_of_isSymm`, `Matrix.isHermitian_map_im_of_isSymm`, `Matrix.realPart_add_I_smul_imagPart`, `Matrix.commute_map_re_map_im_of_isSymm`, `Matrix.map_re_sq_add_map_im_sq_eq_one`.
- **Simultaneous real orthogonal diagonalization**: `Matrix.exists_orthogonal_diagonal_of_commute`, `Matrix.IsSymm.exists_realOrthogonal_diagonal`.
- **Unimodular square roots and Autonne–Takagi square-root factorization**: `Matrix.exists_sq_eq_of_mem_unitary`, `Matrix.IsSymm.exists_symm_unitary_sq_eq`, `Matrix.UnitaryGroup.exists_isSymm_sq_eq`.
- **Anti-unitary involution normal form**: `Matrix.exists_orthonormalBasis_mulVec_conj_eq_self`.
- **Benchmarks and witnesses**: `Matrix.neg_one_mem_unitaryGroup`, `Matrix.neg_one_isSymm`, `Matrix.fin_two_neg_one_takagi_witness`, `Matrix.exists_nonDiagonal_unitarySymmetric_fin_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Simultaneous real orthogonal diagonalization of commuting real symmetric matrices, real orthogonal diagonalization of symmetric unitaries, Autonne-Takagi symmetric unitary square-root theorem M = S² = S Sᵀ, and real invariant orthonormal bases. (7 declarations; Takagi 1990; Bunse-Gerstner & Gragg 1988; Craven 1969; Horn & Johnson 2013)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Takagi 1990](https://doi.org/10.1007/978-4-431-54995-6_19), *On an algebraic problem related to an analytic theorem of Carathéodory and Fejér and on an allied theorem of Landau*; [Bunse-Gerstner & Gragg 1988](https://doi.org/10.1016/0377-0427(88)90386-x), *Singular value decompositions of complex symmetric matrices*; [Craven 1969](https://doi.org/10.1017/s1446788700007588), *Complex symmetric matrices*


### Complex Unitary Symmetric Matrices and Block-Partition Contraction Identities

`PaperLib.LinearAlgebra.Matrix.UnitarySymmetric.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/UnitarySymmetric/Basic.lean) · 74 public theorems · 8 definitions · 738 lines

Reusable linear-algebraic and Euclidean-space infrastructure for complex unitary symmetric matrices `S : Matrix ι ι ℂ` (`S ∈ Matrix.unitaryGroup ι ℂ` and `Sᵀ = S`), their `Unit ⊕ ι` and `Fin (N + 1)` block decompositions, isometric vector augmentation, Schur/unit-ball contraction bounds on the off-diagonal column and principal submatrix, and concrete non-vacuity and sharpness witnesses on `Fin 2` and `Fin 3`.

**Main definitions**

- `PaperLib.Matrix.IsUnitarySymm`: predicate for complex unitary symmetric matrices (`S ∈ unitaryGroup ι ℂ ∧ Sᵀ = S`).
- `PaperLib.Matrix.colBlock`, `PaperLib.Matrix.rowBlock`, `PaperLib.Matrix.subBlock`: `Unit ⊕ ι` block-partition projections.
- `PaperLib.Matrix.headEntry`, `PaperLib.Matrix.tailCol`, `PaperLib.Matrix.tailBlock`, `PaperLib.Matrix.augVec`: `Fin (N + 1)` partition helpers and isometric augmentation.

**Main results**

- `PaperLib.Matrix.isUnitarySymm_iff`, `PaperLib.Matrix.isUnitarySymm_iff_mul_conjTranspose`, `PaperLib.Matrix.isUnitarySymm_iff_mul_map_star`, `PaperLib.Matrix.IsUnitarySymm.mem_unitaryGroup`, `PaperLib.Matrix.IsUnitarySymm.transpose_eq`, `PaperLib.Matrix.IsUnitarySymm.isSymm`, `PaperLib.Matrix.IsUnitarySymm.conjTranspose_eq_map_star`, `PaperLib.Matrix.IsUnitarySymm.mul_map_star`, `PaperLib.Matrix.IsUnitarySymm.map_star_mul`, `PaperLib.Matrix.isUnitarySymm_one`, `PaperLib.Matrix.IsUnitarySymm.transpose`, `PaperLib.Matrix.IsUnitarySymm.map_star`, `PaperLib.Matrix.IsUnitarySymm.conjTranspose`, `PaperLib.Matrix.IsUnitarySymm.inv`, `PaperLib.Matrix.IsUnitarySymm.submatrix_equiv`, `PaperLib.Matrix.isUnitarySymm_mul_transpose_self`, `PaperLib.Matrix.IsUnitarySymm.norm_toEuclideanLin`: algebraic and isometric API for complex unitary symmetric matrices.
- `PaperLib.Matrix.rowBlock_eq_colBlock`, `PaperLib.Matrix.eq_fromBlocks`, `PaperLib.Matrix.IsUnitarySymm.norm_sq_add_sum_norm_sq_colBlock`, `PaperLib.Matrix.IsUnitarySymm.norm_colBlock_le_one`, `PaperLib.Matrix.IsUnitarySymm.norm_dotProduct_colBlock_sq_add_norm_subBlock_mulVec_sq`, `PaperLib.Matrix.IsUnitarySymm.norm_subBlock_mulVec_le`, `PaperLib.Matrix.IsUnitarySymm.norm_dotProduct_colBlock_le`: `Unit ⊕ ι` block partition and contraction identities.
- `PaperLib.Matrix.norm_augVec`, `PaperLib.Matrix.inner_augVec_augVec`, `PaperLib.Matrix.dotProduct_augVec_augVec`, `PaperLib.Matrix.IsUnitarySymm.norm_sq_headEntry_add_norm_sq_tailCol`, `PaperLib.Matrix.IsUnitarySymm.norm_tailCol_le_one`, `PaperLib.Matrix.IsUnitarySymm.norm_dotProduct_tailCol_sq_add_norm_tailBlock_mulVec_sq`, `PaperLib.Matrix.IsUnitarySymm.norm_tailBlock_mulVec_le`, `PaperLib.Matrix.IsUnitarySymm.norm_dotProduct_tailCol_le`: `Fin (N + 1)` partition identities and contraction bounds.
- `PaperLib.Matrix.exists_symm_not_unitary_fin_two`, `PaperLib.Matrix.exists_unitary_not_symm_fin_two`: sharpness counterexamples on `Fin 2`.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


### Complex Unitary Symmetric Vector Alignment and Basis Extension

`PaperLib.LinearAlgebra.Matrix.UnitarySymmetric.Completion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/UnitarySymmetric/Completion.lean) · 10 public theorems · 1 definitions · 627 lines

Basis-extension constructions for mapping unit vectors and pairs of unit vectors with equal inner product by unitary matrices, constructive proof that any two unit vectors in `EuclideanSpace ℂ ι` are linked by a complex unitary symmetric matrix (`S ∈ Matrix.unitaryGroup ι ℂ` with `Sᵀ = S`), specializations to `Fin (N + 1)` and `Unit ⊕ ι` (including prescribed first-column realizations), the bilinear reciprocity law for unitary symmetric matrices, and a `Fin 3` sharpness witness separating `U(3)` from unitary symmetric maps on orthonormal pairs.

**Main results**

- `PaperLib.Matrix.exists_unitaryGroup_mulVec_eq`: every pair of unit vectors in `EuclideanSpace ℂ ι` is mapped to one another by a unitary matrix.
- `PaperLib.Matrix.exists_unitaryGroup_mulVec_pair_eq`: every pair of orthonormal pairs in `EuclideanSpace ℂ ι` is mapped simultaneously by a unitary matrix.
- `PaperLib.Matrix.exists_unitaryGroup_mulVec_eq_of_inner_eq`: every pair of linearly independent unit-vector pairs with equal inner product is mapped simultaneously by a unitary matrix.
- `PaperLib.Matrix.exists_isUnitarySymm_mulVec_eq`: every pair of unit vectors in `EuclideanSpace ℂ ι` is mapped to one another by a complex unitary symmetric matrix.
- `PaperLib.Matrix.exists_isUnitarySymm_mulVec_fin_succ`, `PaperLib.Matrix.exists_isUnitarySymm_mulVec_unit_sum`, `PaperLib.Matrix.exists_isUnitarySymm_headEntry_tailCol_eq`, `PaperLib.Matrix.exists_isUnitarySymm_colBlock_eq`: `Fin (N + 1)` and `Unit ⊕ ι` vector-alignment specializations and prescribed first-column unitary symmetric completions.
- `PaperLib.Matrix.IsUnitarySymm.dotProduct_mulVec_eq`: bilinear reciprocity law `x.ofLp ⬝ᵥ (S *ᵥ y.ofLp) = (S *ᵥ x.ofLp) ⬝ᵥ y.ofLp`.
- `PaperLib.Matrix.exists_orthonormal_pair_unitary_not_isUnitarySymm_fin_three`: `Fin 3` sharpness witness showing an orthonormal pair mapped by a unitary matrix that cannot be mapped by any unitary symmetric matrix.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


### The Autonne–Takagi Factorization and Symmetrized Outer-Product Alignment

`PaperLib.LinearAlgebra.Matrix.UnitarySymmetric.Takagi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/UnitarySymmetric/Takagi.lean) · 27 public theorems · 2 definitions · 1,203 lines

Constructive proof of the Autonne–Takagi factorization `A = Q * diagonal (fun i ↦ (σ i : ℂ)) * Qᵀ` for any complex symmetric matrix `A : Matrix ι ι ℂ` (`A.IsSymm`), identification of the sorted Takagi diagonal entries on `Fin n` with the operator singular values `(toEuclideanLin A).singularValues`, factorization characterizations of complex unitary symmetric matrices `IsUnitarySymm S` as `S = Q * Qᵀ` (`Q ∈ unitaryGroup ι ℂ`) and as `S = V.map Complex.ofReal * diagonal d * (V.map Complex.ofReal)ᵀ` (`V ∈ orthogonalGroup ι ℝ`, `∀ i, ‖d i‖ = 1`), and the symmetrized rank-2 outer-product Takagi alignment theorem for `symmOuterAdd u v = u v^* + (u v^*)ᵀ`.

**Main definitions**

- `PaperLib.Matrix.symmOuterAdd`: symmetrized rank-2 outer-product matrix `vecMulVec u (star v) + (vecMulVec u (star v))ᵀ`.

**Main results**

- `PaperLib.Matrix.IsSymm.inner_toLp_mulVec_star_eq`: fundamental antilinear symmetry identity `⟪WithLp.toLp 2 (A *ᵥ star u.ofLp), v⟫_ℂ = ⟪WithLp.toLp 2 (A *ᵥ star v.ofLp), u⟫_ℂ` for a complex symmetric matrix `A`.
- `PaperLib.Matrix.IsSymm.exists_unit_takagi_vec_fin_succ`: single-step Takagi unit vector lemma on `Fin (N + 1)` producing `q : EuclideanSpace ℂ (Fin (N + 1))` and `σ ≥ 0` with `‖q‖ = 1` and `A *ᵥ star q.ofLp = (σ : ℂ) • q.ofLp`.
- `PaperLib.Matrix.IsSymm.exists_unitary_mul_diagonal_mul_transpose_fin`, `PaperLib.Matrix.IsSymm.exists_unitary_mul_diagonal_singularValues_mul_transpose_fin`, `PaperLib.Matrix.IsSymm.exists_unitary_mul_diagonal_mul_transpose`: the Autonne–Takagi factorization on `Fin n` (with nonincreasing diagonal identified with `(toEuclideanLin A).singularValues`) and on an arbitrary finite index type `ι`.
- `PaperLib.Matrix.IsUnitarySymm.exists_unitaryGroup_mul_transpose_self`, `PaperLib.Matrix.isUnitarySymm_iff_exists_unitaryGroup_mul_transpose_self`: characterization `IsUnitarySymm S ↔ ∃ Q ∈ unitaryGroup ι ℂ, S = Q * Qᵀ`.
- `PaperLib.Matrix.isUnitarySymm_of_orthogonalGroup_mul_diagonal_mul_transpose`, `PaperLib.Matrix.exists_unitaryGroup_mul_transpose_self_of_orthogonalGroup_mul_diagonal`, `PaperLib.Matrix.IsUnitarySymm.exists_orthogonalGroup_mul_diagonal_mul_transpose`, `PaperLib.Matrix.isUnitarySymm_iff_exists_orthogonalGroup_mul_diagonal_mul_transpose`: real-orthogonal and unit-modulus diagonal factorization characterization of `PaperLib.Matrix.IsUnitarySymm`.
- `PaperLib.Matrix.symmOuterAdd_apply`, `PaperLib.Matrix.transpose_symmOuterAdd`, `PaperLib.Matrix.isSymm_symmOuterAdd`, `PaperLib.Matrix.conjTranspose_mul_symmOuterAdd_mul_map_star`, `PaperLib.Matrix.symmOuterAdd_takagi_transformed_eq_diagonal`, `PaperLib.Matrix.symmOuterAdd_takagi_norm_eq`, `PaperLib.Matrix.symmOuterAdd_takagi_sigma_eq`, `PaperLib.Matrix.symmOuterAdd_takagi_mul_star_eq`, `PaperLib.Matrix.symmOuterAdd_takagi_sum_sigma`, `PaperLib.Matrix.symmOuterAdd_takagi_trace_diagonal`, `PaperLib.Matrix.symmOuterAdd_takagi_inner_eq_one`, `PaperLib.Matrix.symmOuterAdd_takagi_transformed_vec_eq`, `PaperLib.Matrix.symmOuterAdd_takagi_mulVec_eq`, `PaperLib.Matrix.symmOuterAdd_takagi_inner_mul_transpose_self_eq_one`, `PaperLib.Matrix.symmOuterAdd_takagi_dotProduct_mul_transpose_self_eq_one`, `PaperLib.Matrix.exists_unitaryGroup_symmOuterAdd_alignment`: symmetrized rank-2 outer-product Takagi alignment API.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Takagi 1924](https://doi.org/10.4099/jjm1924.1.0_83), *On an Algebraic Problem Related to an Analytic Theorem of Carathéodory and Fejér and on an Allied Theorem of Landau*


### Simultaneous Orthogonal Diagonalization and Unitary Takagi Factorization

`PaperLib.LinearAlgebra.Matrix.UnitarySymmetric.TakagiExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/UnitarySymmetric/TakagiExt.lean) · 4 public theorems · 2 definitions · 542 lines

Reusable matrix-analytic factorizations for commuting real symmetric matrices and complex unitary symmetric matrices over an arbitrary finite index type `ι`:

1. **Simultaneous real orthogonal diagonalization**: two real symmetric matrices `A, B : Matrix ι ι ℝ` commute if and only if there exist a real orthogonal matrix `O ∈ Matrix.orthogonalGroup ι ℝ` and real diagonal profiles `dA, dB : ι → ℝ` such that `A = O * Matrix.diagonal dA * Oᵀ` and `B = O * Matrix.diagonal dB * Oᵀ`.
2. **Unitary Takagi factorization**: a complex square matrix `S : Matrix ι ι ℂ` is unitary symmetric (`PaperLib.Matrix.IsUnitarySymm S`) if and only if `S = Q * Qᵀ` (equivalently, `S = Qᵀ * Q`) for some unitary matrix `Q ∈ Matrix.unitaryGroup ι ℂ`.
3. **Small-dimension non-vacuity and sharpness witnesses**: concrete `2 × 2` matrices showing nontrivial non-diagonal unitary Takagi factorization, failure of `U = Q * Qᵀ` for non-symmetric unitary matrices, and failure of simultaneous orthogonal diagonalization for non-commuting real symmetric matrices.

**Main results**

- `PaperLib.Matrix.IsSymm.exists_orthogonalGroup_conj_diagonal_of_commute`, `PaperLib.Matrix.IsSymm.commute_iff_exists_orthogonalGroup_conj_diagonal`: simultaneous real orthogonal diagonalization of commuting real symmetric matrices and its commutativity equivalence.
- `PaperLib.Matrix.IsUnitarySymm.exists_unitaryGroup_transpose_mul_self`, `PaperLib.Matrix.isUnitarySymm_iff_exists_unitaryGroup_transpose_mul_self`: transposed unitary Takagi factorization `S = Qᵀ * Q` for complex unitary symmetric matrices.

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


### Unreduced Jacobi Matrices, Rank-Nullity Bounds, and Staggered Bidiagonal Gram Spectra

`PaperLib.LinearAlgebra.Matrix.UnreducedJacobi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/UnreducedJacobi.lean) · 48 public theorems · 5 definitions · 983 lines

This module develops finite-dimensional tridiagonal algebraic rules and unreduced Jacobi matrix spectral theory over semirings, commutative rings, and fields, building on `Matrix.tridiagonalMatrix` and `Matrix.IsTridiagonal`, together with parity-block reductions for staggered bidiagonal Gram matrices:

1. **Algebraic API for `Matrix.tridiagonalMatrix`**: case-specific entry evaluation rules (`Matrix.tridiagonalMatrix_apply_diag`, `Matrix.tridiagonalMatrix_apply_superdiag`, `Matrix.tridiagonalMatrix_apply_subdiag`, `Matrix.tridiagonalMatrix_apply_of_two_le_dist`), addition, scalar multiplication, scalar shift `M - μ • 1`, entrywise zero-preserving map laws, and `Matrix.isTridiagonal_sub_smul_one`.
2. **Unreduced Jacobi matrices and rank-nullity bound (`Matrix.IsUnreducedJacobi`)**: typeclass `Matrix.IsUnreducedJacobi` extending `Matrix.IsTridiagonal` with unit superdiagonal and subdiagonal entries, constructors from `Matrix.tridiagonalMatrix` and nonzero off-diagonals over fields, and the Jacobi rank-nullity bound `Matrix.finrank_ker_sub_smul_one_le_one` proved via injectivity of coordinate-`0` evaluation along the superdiagonal.
3. **Diagonalizability vs. squarefree characteristic polynomials**: non-diagonalizability of unreduced Jacobi matrices at eigenvalues of root multiplicity `≥ 2` (`Matrix.not_isDiagonalizable_of_two_le_rootMultiplicity`), diagonalizability of arbitrary matrices whose characteristic polynomial is squarefree and splits (`Matrix.isDiagonalizable_of_squarefree_of_splits`), and the exact equivalence `M.IsDiagonalizable ↔ Squarefree M.charpoly` for unreduced Jacobi matrices over algebraically closed fields (`Matrix.isDiagonalizable_iff_squarefree_charpoly`).
4. **Staggered bidiagonal matrices and parity blocks**: `Matrix.staggeredBidiag`, `Matrix.staggeredEvenBlock`, and `Matrix.staggeredOddBlock`, explicit permutation similarity of `(staggeredBidiag (2 * M) u v)ᵀ * staggeredBidiag (2 * M) u v` to `Matrix.fromBlocks (staggeredEvenBlock M u v) 0 0 (staggeredOddBlock M u v)` via `Fin M ⊕ Fin M ≃ Fin (2 * M)`, reversal similarity of `staggeredOddBlock M u v` to `staggeredEvenBlock M v u` via `Fin.rev`, the resulting squarefree-charpoly diagonalizability characterization `Matrix.isDiagonalizable_staggeredBidiag_transpose_mul_iff`, and concrete `Fin 2`, `Fin 3`, and `Fin 4` witnesses over `ℚ` and `ℂ`.

**Main declarations**

- `Matrix.tridiagonalMatrix_apply_diag`, `Matrix.tridiagonalMatrix_apply_superdiag`, `Matrix.tridiagonalMatrix_apply_subdiag`, `Matrix.tridiagonalMatrix_apply_of_two_le_dist`, `Matrix.tridiagonalMatrix_add`, `Matrix.tridiagonalMatrix_smul`, `Matrix.tridiagonalMatrix_sub_smul_one`, `Matrix.tridiagonalMatrix_map`, `Matrix.isTridiagonal_sub_smul_one`: algebraic and entrywise API for `Matrix.tridiagonalMatrix` and `Matrix.IsTridiagonal`.
- `Matrix.IsUnreducedJacobi`, `Matrix.isUnreducedJacobi_tridiagonalMatrix`, `Matrix.isUnreducedJacobi_of_ne_zero`, `Matrix.finrank_ker_sub_smul_one_le_one`: unreduced Jacobi class and eigenspace dimension bound.
- `Matrix.not_isDiagonalizable_of_two_le_rootMultiplicity`, `Matrix.isDiagonalizable_of_squarefree_of_splits`, `Matrix.isDiagonalizable_iff_squarefree_charpoly`: diagonalizability and squarefree characteristic polynomial theorems.
- `Matrix.staggeredBidiag`, `Matrix.staggeredEvenBlock`, `Matrix.staggeredOddBlock`, `Matrix.staggeredParityEquiv`, `Matrix.submatrix_staggeredBidiag_transpose_mul`, `Matrix.submatrix_staggeredOddBlock_rev`, `Matrix.isDiagonalizable_staggeredBidiag_transpose_mul_iff`: staggered bidiagonal matrices, parity-block reductions, and diagonalizability criterion.

**Literature-linked results**

- *theorem, exact match* — Unreduced tridiagonal (Jacobi) predicate, staggered bidiagonal matrix, even/odd parity tridiagonal blocks, and parity reindexing equivalence. (5 declarations; Horn & Johnson 2013; Golub & Van Loan 2013)
- *theorem, exact match* — Non-derogatory diagonalizability criterion (geometric multiplicity ≤ 1 so diagonalizable iff squarefree charpoly) and Golub-Kahan-style parity-block decoupling of Bᵀ B. (6 declarations; Horn & Johnson 2013; Golub & Van Loan 2013)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Coordinate Bijection, Cardinality, and Pro-$p$ Structure of Upper-Unitriangular Matrix Groups

`PaperLib.LinearAlgebra.Matrix.UpperUnitriangular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/UpperUnitriangular.lean) · 5 public theorems · 1 definitions · 124 lines

For a finite linearly ordered index type `ι` and a ring `R`, every upper-unitriangular matrix in `TauCeti.upperUnitriangularGroup ι R` is uniquely determined by its entries strictly above the diagonal. This module records the resulting coordinate bijection, cardinality formula, finite `p`-group property over `ZMod p`, and pro-`p` structure. All results in this module are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.UpperUnitriangularGroup.upperUnitriangularGroupEquivFun`: bijection between `TauCeti.upperUnitriangularGroup ι R` and strictly upper-triangular coordinate functions `{ ij : ι × ι // ij.1 < ij.2 } → R`.

**Main results**

- `PaperLib.UpperUnitriangularGroup.natCard_upperUnitriangularGroup`: cardinality identity `Nat.card (upperUnitriangularGroup ι R) = (Nat.card R) ^ Nat.card { ij : ι × ι // ij.1 < ij.2 }`.
- `PaperLib.UpperUnitriangularGroup.isPGroup_upperUnitriangularGroup_zmod`: `TauCeti.upperUnitriangularGroup ι (ZMod p)` is a finite `p`-group for prime `p`.
- `PaperLib.UpperUnitriangularGroup.isProP_upperUnitriangularGroup_zmod`: `TauCeti.upperUnitriangularGroup ι (ZMod p)` is a pro-`p` group for any topological space structure on it when `Fact p.Prime` holds.

**Literature-linked results**

- *theorem, close match* — Proves evaluation identities, cardinality formula, finite p-group property, and pro-p structure for upper-unitriangular matrix groups over ZMod p. (5 declarations; Hahn & O'Meara 1989; Ribes & Zalesskii 2010)

**Sources**: [Hahn & O'Meara 1989](https://doi.org/10.1007/978-3-662-13152-7), *The Classical Groups and K-Theory*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*


### Column Vandermonde and Khatri–Rao Vandermonde Rank Theory

`PaperLib.LinearAlgebra.Matrix.VandermondeKhatriRao` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/VandermondeKhatriRao.lean) · 6 public theorems · 1 definitions · 283 lines

This module defines the `M × P` column Vandermonde matrix `PaperLib.Matrix.colVandermonde M z` as the transpose `(Matrix.rectVandermonde z 1 M)ᵀ` of Mathlib's rectangular Vandermonde matrix `Matrix.rectVandermonde`, and establishes full column rank over arbitrary fields for both `PaperLib.Matrix.colVandermonde M z` and its column-wise Khatri–Rao product `PaperLib.Matrix.colVandermonde m a ⊙ₖᵣ PaperLib.Matrix.colVandermonde n b` (using `Matrix.khatriRao` from `PaperLib.LinearAlgebra.Matrix.CrossApproximation` and notation from `PaperLib.LinearAlgebra.Matrix.KhatriRao`).

**Main definitions**

- `PaperLib.Matrix.colVandermonde`: `M × P` column Vandermonde matrix `(Matrix.rectVandermonde z 1 M)ᵀ` with `(i, p)` entry `z p ^ (i : ℕ)`.

**Main results**

- `PaperLib.Matrix.mulVec_colVandermonde_injective`: injectivity of `(colVandermonde M z).mulVec` when `P ≤ M` and `z` is injective over a field.
- `PaperLib.Matrix.rank_colVandermonde_of_injective`: full column rank `(colVandermonde M z).rank = P` when `P ≤ M` and `z` is injective over a field.
- `PaperLib.Matrix.mulVec_khatriRao_colVandermonde_injective`: injectivity of `(colVandermonde m a ⊙ₖᵣ colVandermonde n b).mulVec` when `P ≤ m`, `P ≤ n`, and `p ↦ (a p, b p)` is injective over a field.
- `PaperLib.Matrix.rank_khatriRao_colVandermonde_of_injective`: full column rank `(colVandermonde m a ⊙ₖᵣ colVandermonde n b).rank = P` when `P ≤ m`, `P ≤ n`, and `p ↦ (a p, b p)` is injective over a field.

**Literature-linked results**

- *theorem, exact match* — M × P column Vandermonde matrix with entries z_j^i. (1 declaration; Horn & Johnson 1991; Horn & Johnson 2013)
- *theorem, exact match* — Full column rank of column Vandermonde matrices for distinct generators and of Khatri-Rao products of two column Vandermonde matrices for distinct generator pairs. (4 declarations; Horn & Johnson 1991; Horn & Johnson 2013; Lang 2002)

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Diagonal-Perturbation Expansion and Vanishing Principal Minors

`PaperLib.LinearAlgebra.Matrix.VanishingPrincipalMinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/VanishingPrincipalMinor.lean) · 17 public theorems · 1 definitions · 737 lines

For a finite square matrix `A : Matrix ι ι R` over a commutative ring `R`, this module establishes the multilinear diagonal-perturbation determinant expansion, multilinear parameter-vanishing decoupling, permutation-supported and cyclic-shift determinants, the shortest-cycle zero-row theorem and strict lower triangularization for matrices with vanishing principal minors, and the contrast between single-parameter and multi-parameter vanishing:

1. **Diagonal-perturbation determinant expansion**: `(diagonal r + A).det = ∑ s : Finset ι, (∏ i ∈ s, r i) * A.principalMinor sᶜ` over any commutative ring `R` (reusing `Matrix.det_add_diagonal` from `PaperLib.LinearAlgebra.Matrix.MMatrix`), together with the scalar specialization `(t • 1 + A).det = ∑ k ≤ |ι|, t ^ (|ι| - k) * A.principalMinorSum k`.
2. **Multilinear parameter-vanishing decoupling**: if `b i - a i` is regular for every `i`, vanishing of a multilinear sum over `{a i, b i}` forces every coefficient to vanish; consequently `(diagonal r + A).det = ∏ i, r i` on `{a i, b i}` holds if and only if every nonempty principal minor of `A` vanishes (with corollaries for all `r`, all nonzero `r` over a domain with two distinct nonzero elements, and all unit `r`).
3. **Permutation-supported and cyclic-shift determinants**: exact determinant formulas when all entries outside the graph of a permutation `σ` (in particular `finRotate k` for `k ≥ 1`) vanish.
4. **Zero-row existence and strict lower triangularization**: over a commutative ring with no zero divisors, a matrix whose nonempty principal minors all vanish has a zero row (and a zero column), proved by taking a shortest directed cycle in the support digraph; induction yields a simultaneous permutation strictly lower-triangularizing `A` (van den Essen, Corollary 6.3.9).
5. **Single-parameter vs multi-parameter vanishing and `2 × 2` integral witnesses**: over an infinite integral domain, `(t • 1 + A).det = t ^ |ι|` for all `t` is equivalent only to vanishing of the principal minor sums `A.principalMinorSum k` (`1 ≤ k ≤ |ι|`), strictly weaker than vanishing of all individual principal minors, as witnessed on `Fin 2` over `ℤ`.

**Main declarations**

- `Matrix.det_diagonal_add`, `Matrix.det_diagonal_const_add`, `Matrix.det_scalar_mul_one_add`
- `Matrix.forall_coeff_eq_zero_of_sum_prod_eq_zero`, `Matrix.det_diagonal_add_eq_prod_iff_forall_principalMinor_eq_zero`, `Matrix.forall_det_diagonal_add_eq_prod_iff_forall_principalMinor_eq_zero`, `Matrix.forall_ne_zero_det_diagonal_add_eq_prod_iff_forall_principalMinor_eq_zero`, `Matrix.forall_isUnit_det_diagonal_add_eq_prod_iff_forall_principalMinor_eq_zero`
- `Matrix.det_of_forall_ne_eq_zero`, `Matrix.det_cyclicShift`
- `Matrix.exists_row_eq_zero_of_forall_principalMinor_eq_zero`, `Matrix.exists_col_eq_zero_of_forall_principalMinor_eq_zero`, `Matrix.forall_principalMinor_eq_zero_iff_exists_strictLowerTriangular`, `Matrix.forall_principalMinor_eq_zero_iff_exists_perm_strictLowerTriangular`
- `Matrix.forall_det_scalar_add_eq_pow_iff_forall_principalMinorSum_eq_zero`
- `Matrix.vanishing_principalMinor_fin_two_int_witness`, `Matrix.single_vs_multi_param_vanishing_fin_two_int_witness`

**Literature-linked results**

- *theorem, exact match* — Multilinear diagonal-perturbation determinant expansion, characterization of det(D + A) = det(D) via vanishing principal minors, shortest-cycle zero-row theorem, and equivalence with permutation similarity to a strictly lower-triangular matrix. (6 declarations; Horn & Johnson 2013; Brualdi & Ryser 1991)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Varga's Irreducibility Theorem and Bipartite Saddle-Point Connectivity

`PaperLib.LinearAlgebra.Matrix.VargaIrreducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/VargaIrreducibility.lean) · 27 public theorems · 0 definitions · 556 lines

This module proves Varga's characterization of cogredient irreducibility via positive-length directed paths (`Relation.TransGen`) in all dimensions and develops connectivity-to-irreducibility equivalences for symmetric saddle-point block matrices `fromBlocks D₁ Bᵀ B D₂` via `TauCeti`'s bipartite `Matrix.supportGraph`:

1. **Varga's strong-connectivity theorem**:
- `Matrix.forall_transGen_nonzeroSupportDigraph_iff_isStronglyConnected`: on any nontrivial index type, universal positive-length reachability in `M.nonzeroSupportDigraph` coincides with `Digraph.IsStronglyConnected`.
- `Matrix.isCogredientIrreducible_iff_forall_transGen` and `Matrix.isCogredientReducible_iff_not_forall_transGen`: for every finite matrix `M` over any zeroed type `[Zero R]` (handling empty, `1 × 1`, and `2 ≤ card ι` uniformly), `M` is cogredient irreducible iff `Relation.TransGen M.nonzeroSupportDigraph.Adj i j` holds for all `i, j`.
- `Matrix.isCogredientIrreducible_iff_isStronglyConnected_of_two_le`: bridges the all-dimension `TransGen` theorem with `BlockReducibility.lean`'s `2 ≤ Fintype.card ι` characterization `isCogredientIrreducible_iff_isStronglyConnected_nonzeroSupportDigraph`.
2. **Bipartite support-graph connectivity and saddle-point irreducibility**:
- `Matrix.forall_transGen_nonzeroSupportDigraph_fromBlocks_of_supportGraph_connected`, `Matrix.isCogredientIrreducible_fromBlocks_of_supportGraph_connected`, and `Matrix.isTwoSidedIrreducible_fromBlocks_of_supportGraph_connected`: whenever `B.supportGraph` is connected and diagonal blocks `D₁`, `D₂` have nonzero diagonal entries, `fromBlocks D₁ Bᵀ B D₂` is both cogredient and two-sided irreducible.
- Diagonal-block equivalences and `D₁ = 1, D₂ = 1` specializations: `Matrix.isStronglyConnected_nonzeroSupportDigraph_fromBlocks_iff_preconnected_of_diag`, `Matrix.isStronglyConnected_fromBlocks_one_of_supportGraph_connected`, `Matrix.isCogredientIrreducible_fromBlocks_one_of_supportGraph_connected`, `Matrix.isTwoSidedIrreducible_fromBlocks_one_of_supportGraph_connected`, `Matrix.isCogredientIrreducible_fromBlocks_one_iff_connected`, `Matrix.isTwoSidedIrreducible_fromBlocks_one_iff_connected`, and converses for disconnected or multi-component bipartite support graphs (`Matrix.isCogredientReducible_fromBlocks_one_of_not_preconnected`, `Matrix.isTwoSidedReducible_fromBlocks_one_of_not_preconnected`, `Matrix.isCogredientReducible_fromBlocks_one_of_nontrivial_connectedComponent`, `Matrix.isTwoSidedReducible_fromBlocks_one_of_nontrivial_connectedComponent`).
3. **Concrete `ℚ` witnesses**:
- Connected `2 × 2` matrix `B = of [[1, 1], [1, 0]]` giving both cogredient and two-sided irreducibility of `fromBlocks 1 Bᵀ B 1` (`Matrix.fromBlocks_one_fin_two_connected_witness`).
- Disconnected `2 × 2` identity `B = 1` giving reducibility of `fromBlocks 1 Bᵀ B 1` (`Matrix.fromBlocks_one_fin_two_disconnected_witness`).
- `2 × 2` swap matrix satisfying universal `TransGen` and cogredient irreducibility yet failing two-sided irreducibility (`Matrix.swap_fin_two_transGen_not_isTwoSidedIrreducible_witness`), plus a `1 × 1` nonzero `TransGen` witness (`Matrix.card_one_nonzero_transGen_witness`).

**Main declarations**

- **Varga's Theorem**: `Matrix.forall_transGen_nonzeroSupportDigraph_iff_isStronglyConnected`, `Matrix.isCogredientIrreducible_iff_forall_transGen`, `Matrix.isCogredientReducible_iff_not_forall_transGen`, `Matrix.isCogredientIrreducible_iff_isStronglyConnected_of_two_le`.
- **Bipartite saddle-point irreducibility**: `Matrix.forall_transGen_nonzeroSupportDigraph_fromBlocks_of_supportGraph_connected`, `Matrix.isCogredientIrreducible_fromBlocks_of_supportGraph_connected`, `Matrix.isTwoSidedIrreducible_fromBlocks_of_supportGraph_connected`, `Matrix.isStronglyConnected_nonzeroSupportDigraph_fromBlocks_iff_preconnected_of_diag`, `Matrix.isCogredientIrreducible_fromBlocks_iff_connected_of_diag`, `Matrix.isTwoSidedIrreducible_fromBlocks_iff_connected_of_diag`, `Matrix.isStronglyConnected_fromBlocks_one_of_supportGraph_connected`, `Matrix.isStronglyConnected_fromBlocks_one_iff_preconnected`, `Matrix.isStronglyConnected_fromBlocks_one_iff_connected`, `Matrix.isCogredientIrreducible_fromBlocks_one_of_supportGraph_connected`, `Matrix.isTwoSidedIrreducible_fromBlocks_one_of_supportGraph_connected`, `Matrix.isCogredientIrreducible_fromBlocks_one_iff_connected`, `Matrix.isCogredientReducible_fromBlocks_one_iff_not_connected`, `Matrix.isTwoSidedIrreducible_fromBlocks_one_iff_connected`, `Matrix.isTwoSidedReducible_fromBlocks_one_iff_not_connected`, `Matrix.isCogredientReducible_fromBlocks_one_of_not_preconnected`, `Matrix.isTwoSidedReducible_fromBlocks_one_of_not_preconnected`, `Matrix.isCogredientReducible_fromBlocks_one_of_nontrivial_connectedComponent`, `Matrix.isTwoSidedReducible_fromBlocks_one_of_nontrivial_connectedComponent`.
- **Concrete witnesses**: `Matrix.card_one_nonzero_transGen_witness`, `Matrix.fromBlocks_one_fin_two_connected_witness`, `Matrix.fromBlocks_one_fin_two_disconnected_witness`, `Matrix.swap_fin_two_transGen_not_isTwoSidedIrreducible_witness`.

**Literature-linked results**

- *theorem, exact match* — Varga's theorem equating cogredient irreducibility with strong connectivity of the directed support graph, and bipartite-graph connectivity characterizations for block saddle-point matrices. (7 declarations; Varga 2000; Berman & Plemmons 1994; Brualdi & Ryser 1991)

**Sources**: [Varga 2000](https://doi.org/10.1007/978-3-642-05156-2), *Matrix Iterative Analysis*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*


### Volterra–Lyapunov Stability, D-Stability, Moylan's Theorem, and Metzler Equivalence

`PaperLib.LinearAlgebra.Matrix.VolterraLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/VolterraLyapunov.lean) · 47 public theorems · 3 definitions · 973 lines

This module develops the real finite-dimensional theory of D-stable matrices (`Matrix.IsDStable`), Volterra–Lyapunov (diagonally Lyapunov) stable matrices (`Matrix.IsVolterraLyapunovStable`), and row negative diagonally quasidominant matrices (`Matrix.IsRowNegDiagQuasidominant`):

1. **D-stability**: `Matrix.IsDStable`, Hurwitz stability specialization, invariance under left and right positive diagonal scaling, transposition, and simultaneous index permutations.
2. **Volterra–Lyapunov stability**: `Matrix.IsVolterraLyapunovStable`, Hurwitz stability via complex-eigenvector splitting of the weighted Lyapunov quadratic form (yielding nonsingularity, unit invertibility, and `Matrix.mulVec` bijectivity), Takeuchi's Lemma (`IsDStable` via `m i = h i / d i`), invariance under positive left/right diagonal scaling, transposition, injective principal submatrices, and permutations, symmetric characterization, P-matrix and unique LCP solvability for `-A`, and topological openness in `Matrix ι ι ℝ`.
3. **Row negative diagonal quasidominance and Moylan's theorem**: `Matrix.IsRowNegDiagQuasidominant`, diagonal negativity, hereditary principal submatrices, equivalence with negative diagonal plus `(-A).IsHMatrix`, and Moylan's theorem proving `IsVolterraLyapunovStable` (including the strictly row diagonally dominant specialization).
4. **Cooperative / Metzler equivalence (Cross's theorem)**: on `A.IsMetzler`, equivalence of `A.IsVolterraLyapunovStable`, `A.IsDStable`, `A.IsHurwitzStable`, and `(-A).IsNonsingularMMatrix`.
5. **Non-vacuity and strict separation witnesses**: low-dimensional real matrices separating Hurwitz stability from D-stability (`2 × 2`), D-stability from Volterra–Lyapunov stability (Johnson's `3 × 3` matrix), Volterra–Lyapunov stability from row negative diagonal quasidominance (`2 × 2`), and exhibiting a coupled non-symmetric Metzler stable witness.

**Main declarations**

- `Matrix.IsDStable`, `Matrix.isDStable_def`, `Matrix.isDStable_iff`, `Matrix.IsDStable.isHurwitzStable`, `Matrix.IsDStable.diagonal_mul`, `Matrix.isDStable_diagonal_mul_iff`, `Matrix.IsDStable.mul_diagonal`, `Matrix.isDStable_mul_diagonal_iff`, `Matrix.IsDStable.transpose`, `Matrix.isDStable_transpose_iff`, `Matrix.IsDStable.submatrix_equiv`, `Matrix.isDStable_submatrix_equiv_iff`.
- `Matrix.IsVolterraLyapunovStable`, `Matrix.isVolterraLyapunovStable_def`, `Matrix.isVolterraLyapunovStable_iff`, `Matrix.IsVolterraLyapunovStable.isHurwitzStable`, `Matrix.IsVolterraLyapunovStable.det_ne_zero`, `Matrix.IsVolterraLyapunovStable.isUnit`, `Matrix.IsVolterraLyapunovStable.mulVec_bijective`, `Matrix.IsVolterraLyapunovStable.isDStable`, `Matrix.IsVolterraLyapunovStable.diagonal_mul`, `Matrix.isVolterraLyapunovStable_diagonal_mul_iff`, `Matrix.IsVolterraLyapunovStable.mul_diagonal`, `Matrix.isVolterraLyapunovStable_mul_diagonal_iff`, `Matrix.IsVolterraLyapunovStable.transpose`, `Matrix.isVolterraLyapunovStable_transpose_iff`, `Matrix.IsVolterraLyapunovStable.submatrix_injective`, `Matrix.IsVolterraLyapunovStable.submatrix_equiv`, `Matrix.isVolterraLyapunovStable_submatrix_equiv_iff`, `Matrix.IsVolterraLyapunovStable.neg_isPMatrix`, `Matrix.IsVolterraLyapunovStable.existsUnique_isLCPSolution_neg`, `Matrix.isVolterraLyapunovStable_of_isSymm_of_neg_posDef`, `Matrix.IsSymm.isVolterraLyapunovStable_iff_neg_posDef`, `Matrix.isOpen_setOf_isVolterraLyapunovStable`.
- `Matrix.IsRowNegDiagQuasidominant`, `Matrix.isRowNegDiagQuasidominant_def`, `Matrix.isRowNegDiagQuasidominant_iff`, `Matrix.IsRowNegDiagQuasidominant.diag_neg`, `Matrix.IsRowNegDiagQuasidominant.submatrix_injective`, `Matrix.isRowNegDiagQuasidominant_iff_diag_neg_and_neg_isHMatrix`, `Matrix.IsRowNegDiagQuasidominant.isVolterraLyapunovStable`, `Matrix.isVolterraLyapunovStable_of_isStrictlyRowDiagDominant_of_diag_neg`.
- `Matrix.isNonsingularMMatrix_neg_iff_isHurwitzStable_of_isMetzler`, `Matrix.isVolterraLyapunovStable_tfae_of_isMetzler`, `Matrix.isVolterraLyapunovStable_iff_isHurwitzStable_of_isMetzler`, `Matrix.isVolterraLyapunovStable_iff_isDStable_of_isMetzler`.
- `Matrix.exists_isHurwitzStable_not_isDStable_twoByTwo`, `Matrix.exists_isDStable_not_isVolterraLyapunovStable_threeByThree`, `Matrix.exists_isVolterraLyapunovStable_not_isRowNegDiagQuasidominant_twoByTwo`, `Matrix.exists_isMetzler_isVolterraLyapunovStable_twoByTwo`.

**Literature-linked results**

- *theorem, exact match* — D-stability (DA Hurwitz for all positive diagonal D), Volterra-Lyapunov stability (DA + AᵀD &lt; 0 for some positive diagonal D), and row negative diagonal quasidominance. (3 declarations; Moylan 1977; Barker, Berman & Plemmons 1978; Berman & Plemmons 1994)
- *theorem, exact match* — Hierarchy implications, Moylan's theorem (-A is a P-matrix with unique LCP solutions), H-matrix quasidominance sufficiency, TFAE equivalence for Metzler matrices, and strict separation counterexamples. (8 declarations; Moylan 1977; Barker, Berman & Plemmons 1978; Berman & Plemmons 1994; Farina & Rinaldi 2000)

**Sources**: [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Farina & Rinaldi 2000](https://doi.org/10.1002/9781118033029), *Positive Linear Systems: Theory and Applications*; [Moylan 1977](https://doi.org/10.1016/0024-3795(77)90040-4), *Matrices with positive principal minors*; [Barker, Berman & Plemmons 1978](https://doi.org/10.1080/03081087808817203), *Positive diagonal solutions to the Lyapunov equations*


### Walsh-Hadamard Matrices and Qubit Kronecker Products

`PaperLib.LinearAlgebra.Matrix.WalshHadamard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/WalshHadamard.lean) · 60 public theorems · 8 definitions · 555 lines

This module develops finite-dimensional Kronecker products indexed by `Fin`, iterated qubit tensor products `Matrix.qubitTensor` over `Fin (2 ^ n)`, binary bit-tuple indexing `Matrix.bitsEquiv` / `Matrix.bitIndex`, and the real Sylvester-Hadamard matrices `Matrix.sylvesterHadamard`. All results are proved using standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`qubitSplitEquiv`, `qubitSplitEquiv_def`, `qubitSplitEquiv_val`, `bitIndex`, `bitIndex_def`, `bitIndex_zero`, `bitIndex_succ`, `bitsEquiv`, `bitsEquiv_zero`, `bitsEquiv_succ`, `bitsEquiv_symm_qubitSplitEquiv`, `bitsEquiv_val_eq_bitIndex`, `bitIndex_lt`, `finKronecker`, `finKronecker_def`, `finKronecker_apply_finProdFinEquiv`, `finKronecker_apply`, `finKronecker_one`, `finKronecker_mul`, `finKronecker_transpose`, `finKronecker_conjTranspose`, `finKronecker_det`, `qubitKronecker`, `qubitKronecker_def`, `qubitKronecker_apply_split`, `qubitKronecker_apply`, `qubitKronecker_one`, `qubitKronecker_mul`, `qubitKronecker_transpose`, `qubitKronecker_conjTranspose`, `qubitKronecker_smul_left`, `qubitKronecker_smul_right`, `qubitKronecker_add_left`, `qubitKronecker_add_right`, `qubitKronecker_diagonal`, `qubitKronecker_det`, `qubitTensor`, `qubitTensor_zero`, `qubitTensor_succ`, `qubitTensor_one` …

**Literature-linked results**

- *theorem, exact match* — Binary indexing equivalences, Fin-indexed Kronecker and n-qubit tensor products, 2×2 Hadamard core, and Sylvester-Hadamard matrices H_{2^n}. (8 declarations; Horadam 2007; Hedayat & Wallis 1978)
- *theorem, exact match* — Kronecker determinant multiplicativity, Hadamard orthogonality H Hᵀ = 2ⁿ I, Hadamard maximal determinant |det H_{2^n}| = 2^{n 2^{n-1}}, and submatrix inverse identity. (6 declarations; Horadam 2007; Hedayat & Wallis 1978; Mitrouli 2014)

**Sources**: [Horadam 2007](https://doi.org/10.1515/9781400842902), *Hadamard Matrices and Their Applications*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*; [Hedayat & Wallis 1978](https://doi.org/10.1214/aos/1176344370), *Hadamard Matrices and Their Applications*; [Mitrouli 2014](https://doi.org/10.2478/spma-2014-0013), *Sylvester Hadamard matrices revisited*


### Weighted Gaussian Elimination and Asymptotic Block Positive Definiteness

`PaperLib.LinearAlgebra.Matrix.WeightedGaussElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/WeightedGaussElimination.lean) · 46 public theorems · 21 definitions · 1,246 lines

Flags: 3 formalization caveats

This module develops domain-agnostic weighted Gaussian (Schur) diagonalization for real symmetric block matrices of the form `Matrix.fromBlocks A Q Qᵀ P` with positive weights `σ : Fin k → ℝ` scaling the diagonal entries of `A` linearly, the off-diagonal entries of `A` bilinearly in `σ i * σ j`, and the cross block `Q` either linearly in `σ i` or in `Real.sqrt (σ i) * η`.

**Main definitions**

- `PaperLib.WeightedGauss.quadForm`: real quadratic form `dotProduct x (M.mulVec x)` of a square matrix.
- `PaperLib.WeightedGauss.schurComplement`: single-step Schur complement eliminating coordinate `0`.
- `PaperLib.WeightedGauss.schurStep`, `PaperLib.WeightedGauss.gaussElimState`, `PaperLib.WeightedGauss.gaussElimPivots`: single-step and iterated block Schur elimination on `Matrix.fromBlocks A Q Qᵀ P`.
- `PaperLib.WeightedGauss.gaussDiagThreshold`, `PaperLib.WeightedGauss.gaussCrossThreshold`, `PaperLib.WeightedGauss.gaussThreshold`: explicit positive smallness thresholds for weighted elimination.

**Main results**

- `PaperLib.WeightedGauss.quadForm_eq_pivot_add_schurComplement`: exact completing-the-square decomposition of `quadForm M x` via `schurComplement M`.
- `PaperLib.WeightedGauss.posDef_iff_schurComplement`: `M.PosDef ↔ 0 < M 0 0 ∧ (schurComplement M).PosDef`.
- `PaperLib.WeightedGauss.weightedGaussElimination`, `PaperLib.WeightedGauss.weightedGaussElimination_sqrt`: inductive weighted Gaussian elimination preserving pivot lower bounds, off-diagonal and cross-block scaling bounds, and bottom-right coercivity under linear and square-root cross scalings.
- `PaperLib.WeightedGauss.weightedBlockMatrix_posDef`, `PaperLib.WeightedGauss.weightedBlockMatrix_posDef_sqrt`: asymptotic positive definiteness of weighted symmetric block matrices under linear and square-root cross bounds.

**Literature-linked results**

- *theorem, narrower than source* — Completing-the-square Schur complement positive-definiteness equivalence and asymptotic positive definiteness of weighted symmetric block matrices. (7 declarations; Horn & Johnson 2013; Golub & Van Loan 2013)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Weighted Matrix Least Squares without Rank Assumptions

`PaperLib.LinearAlgebra.Matrix.WeightedLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/WeightedLeastSquares.lean) · 53 public theorems · 4 definitions · 993 lines

This module develops the theory of real weighted matrix least squares `min_G ∑ i, ∑ j, w i * (A j i - (G * B) j i) ^ 2` inside `namespace Matrix`, using the Moore–Penrose pseudoinverse `Matrix.pinv` from `PaperLib.LinearAlgebra.Matrix.GeneralizedInverse` so that every normal-equation, optimality, and minimum-norm result holds without any invertibility or full-rank assumption on the regressor matrix `B` or the weighted Gram matrix.

**Main declarations**

- `Matrix.weightedLeastSquaresObj`: weighted least-squares objective `∑ i : m, ∑ j : p, w i * (A j i - (G * B) j i) ^ 2`.
- `Matrix.weightedLeastSquaresGram`: weighted Gram matrix `B * Matrix.diagonal w * Bᵀ`.
- `Matrix.weightedLeastSquaresCross`: weighted cross-product matrix `A * Matrix.diagonal w * Bᵀ`.
- `Matrix.weightedLeastSquares`: closed-form pseudoinverse estimator `weightedLeastSquaresCross w A B * (weightedLeastSquaresGram w B).pinv`.
- `Matrix.weightedLeastSquaresGram_isHermitian`, `Matrix.weightedLeastSquaresGram_posSemidef`: symmetry and positive semidefiniteness of the weighted Gram matrix for nonnegative weights.
- `Matrix.mul_pinv_transpose_mul_self`: unconditional residual-vanishing normal identity `M * (Mᵀ * M).pinv * (Mᵀ * M) = M` (for the transposed companion `Matrix.transpose_mul_self_mul_pinv_mul_transpose`, see `PaperLib.NumericalAnalysis.LinearAlgebra.WeightedMinNorm`).
- `Matrix.weightedLeastSquares_mul_gram`: weighted normal equation `weightedLeastSquares w A B * weightedLeastSquaresGram w B = weightedLeastSquaresCross w A B` without rank assumptions.
- `Matrix.weightedLeastSquaresObj_eq_add`, `Matrix.isMinOn_weightedLeastSquares`, `Matrix.isMinOn_weightedLeastSquaresObj_iff`, `Matrix.isMinOn_weightedLeastSquaresObj_iff_entrywise`: Pythagorean objective decomposition, global optimality, and normal-equation characterizations.
- `Matrix.weightedLeastSquares_inner_sub_eq_zero`, `Matrix.norm_sq_eq_weightedLeastSquares_norm_sq_add`, `Matrix.norm_weightedLeastSquares_le_of_isMinOn`, `Matrix.norm_weightedLeastSquares_lt_of_isMinOn_of_ne`: Frobenius orthogonality and strict minimal Frobenius norm among all minimizers.
- `Matrix.weightedLeastSquares_eq_mul_inv`, `Matrix.unique_isMinOn_weightedLeastSquaresObj_of_isUnit`: specialization when the weighted Gram matrix is invertible.
- `Matrix.convexOn_weightedLeastSquaresObj`, `Matrix.continuous_weightedLeastSquaresObj`: global convexity (for nonnegative weights) and continuity of the objective.
- `Matrix.weightedLeastSquares_rank_deficient_fin_two_witness`, `Matrix.weightedLeastSquares_negative_weight_sharpness_witness`: concrete `Fin 2` rank-deficient and negative-weight sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Weighted Frobenius least-squares objective, weighted Gram and cross-product matrices, and minimum-norm pseudoinverse estimator. (4 declarations; Ben-Israel & Greville 2003; Golub & Van Loan 2013)
- *theorem, exact match* — Normal-equation optimality characterization without rank assumptions, Pythagorean Frobenius decomposition proving minimum-norm uniqueness of the Moore-Penrose solution, and unique classical solution when the Gram matrix is invertible. (7 declarations; Ben-Israel & Greville 2003; Golub & Van Loan 2013)

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Wielandt's Theorem, Entrywise Domination, Ellingham–Zha Bounds, and PSD Spectral Inequalities

`PaperLib.LinearAlgebra.Matrix.Wielandt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/Wielandt.lean) · 53 public theorems · 0 definitions · 1,154 lines

Reusable spectral-radius, phase-rigidity, row-sum eigenvalue, and Hermitian/PSD bounds over `ℝ` and `ℂ` extending `PaperLib.LinearAlgebra.Matrix.HMatrix` and `PaperLib.LinearAlgebra.Matrix.SmallGain`:

1. **Horn–Johnson Theorem 8.1.18 & entrywise modulus domination**: `Matrix.perronRoot_entrywiseAbs_le_of_norm_le`, `Matrix.toReal_spectralRadius_le_perronRoot_entrywiseAbs_le`, `Matrix.spectralRadius_le_spectralRadius_entrywiseAbs`, `Matrix.spectralRadius_entrywiseAbs_le_of_norm_le`, `Matrix.spectralRadius_le_spectralRadius_entrywiseAbs_le`, `Matrix.spectralRadius_le_spectralRadius_of_im_eq_zero_of_norm_le`, `Matrix.norm_le_perronRoot_of_mem_spectrum`, and `Matrix.norm_le_perronRoot_of_mulVec_eq_smul`.
2. **Wielandt's Theorem (Horn–Johnson Theorem 8.4.5 / Berman–Plemmons Theorem 2.14)**: entrywise-modulus and diagonal-unitary characterizations of `U.entrywiseAbs = 1`, forward phase-and-diagonal-unitary rigidity from an eigenvalue or eigenvector of modulus `perronRoot M` when `M` is irreducible, the converse spectral inclusion and spectral-radius equality, and full iff forms for eigenvalues and spectral radii.
3. **Ellingham–Zha Lemma 2.1 (Row-sum eigenvalue bounds)**: column-sum bracketing for nonnegative right eigenvectors of general real matrices and row-sum bracketing for nonnegative eigenvectors of real symmetric matrices (`Matrix.IsSymm.inf'_rowSum_le_of_mulVec_eq_smul_of_nonneg`, `Matrix.IsSymm.le_sup'_rowSum_of_mulVec_eq_smul_of_nonneg`, and `Matrix.IsSymm.mem_Icc_rowSum_of_mulVec_eq_smul_of_nonneg`).
4. **Complex Hermitian & PSD spectral radius and column-norm bounds**: unitary conjugation invariance of `spectrum`, `spectralRadius`, and `charpoly` (`Matrix.spectrum_conjStarAlgAut`, `Matrix.spectrum_conj_unitary`, `Matrix.spectralRadius_conjStarAlgAut`, `Matrix.spectralRadius_conj_unitary`, `Matrix.charpoly_conjStarAlgAut`, `Matrix.charpoly_conj_unitary`), Hermitian spectrum and spectral-radius formulas, PSD spectral radius attainment, and the PSD column-norm bound `Matrix.PosSemidef.sum_sq_norm_le_spectralRadius_mul_re_diag`.
5. **Concrete `Fin 2` non-vacuity and sharpness witnesses**: Wielandt phase-unitary equality witness, reducible sharpness counterexample, Ellingham–Zha strict-bracketing and nonsymmetric sharpness witnesses, and a singular complex `Fin 2` PSD witness.

**Main declarations**

- `Matrix.perronRoot_entrywiseAbs_le_of_norm_le`, `Matrix.toReal_spectralRadius_le_perronRoot_entrywiseAbs_le`, `Matrix.spectralRadius_le_spectralRadius_entrywiseAbs_le`, `Matrix.spectralRadius_le_spectralRadius_of_im_eq_zero_of_norm_le`, `Matrix.norm_le_perronRoot_of_mem_spectrum`, `Matrix.norm_le_perronRoot_of_mulVec_eq_smul`.
- `Matrix.entrywiseAbs_eq_one_iff_exists_diagonal_circle`, `Matrix.IsIrreducible.entrywiseAbs_eq_of_mulVec_eq_smul_of_norm_eq`, `Matrix.IsIrreducible.exists_diagonal_circle_eq_of_mulVec_eq_smul_of_norm_eq`, `Matrix.IsIrreducible.exists_diagonal_circle_eq_of_mem_spectrum_of_norm_eq`, `Matrix.IsIrreducible.mem_spectrum_of_eq_smul_conj_entrywiseAbs_eq_one`, `Matrix.IsIrreducible.mem_spectrum_and_norm_eq_perronRoot_iff`, `Matrix.IsIrreducible.mem_spectrum_iff_exists_entrywiseAbs_eq_one_of_norm_eq`, `Matrix.IsIrreducible.toReal_spectralRadius_eq_perronRoot_iff`.
- `Matrix.IsSymm.inf'_rowSum_le_of_mulVec_eq_smul_of_nonneg`, `Matrix.IsSymm.le_sup'_rowSum_of_mulVec_eq_smul_of_nonneg`, `Matrix.IsSymm.mem_Icc_rowSum_of_mulVec_eq_smul_of_nonneg`.
- `Matrix.spectrum_conjStarAlgAut`, `Matrix.spectrum_conj_unitary`, `Matrix.spectralRadius_conjStarAlgAut`, `Matrix.spectralRadius_conj_unitary`, `Matrix.charpoly_conjStarAlgAut`, `Matrix.charpoly_conj_unitary`, `Matrix.IsHermitian.spectrum_eq_image_univ`, `Matrix.IsHermitian.toReal_spectralRadius_eq_sup'_abs_eigenvalues`, `Matrix.PosSemidef.toReal_spectralRadius_eq_sup'_eigenvalues`, `Matrix.PosSemidef.toReal_spectralRadius_mem_spectrum`, `Matrix.PosSemidef.sum_sq_norm_le_spectralRadius_mul_re_diag`.
- `Matrix.wielandt_fin_two_witness`, `Matrix.wielandt_reducible_fin_two_sharpness`, `Matrix.ellinghamZha_fin_two_witness`, `Matrix.ellinghamZha_nonsymmetric_fin_two_sharpness`, `Matrix.posSemidef_singular_fin_two_witness`.

**Literature-linked results**

- *theorem, exact match* — Horn-Johnson entrywise modulus domination ρ(B) ≤ ρ(|B|) ≤ ρ(A) and Wielandt's theorem characterizing equality ρ(B) = ρ(A) for irreducible A via B = e^{iθ} D A D⁻¹ with unimodular diagonal D. (5 declarations; Wielandt 1950; Horn & Johnson 2013; Berman & Plemmons 1994)
- *theorem, exact match* — Ellingham-Zha / Frobenius min/max row- and column-sum eigenvalue enclosures for nonnegative eigenvectors and Hermitian / PSD spectral-radius identities. (5 declarations; Ellingham & Zha 2000; Horn & Johnson 2013)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Wielandt 1950](https://doi.org/10.1007/bf02230720), *Unzerlegbare, nicht negative Matrizen*; [Ellingham & Zha 2000](https://doi.org/10.1006/jctb.1999.1926), *The Spectral Radius of Graphs on Surfaces*


### Sherman–Morrison–Woodbury Matrix Inversion and Positive-Definite Capacitance Theory

`PaperLib.LinearAlgebra.Matrix.Woodbury` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/Woodbury.lean) · 78 public theorems · 1 definitions · 1,093 lines

General Sherman–Morrison–Woodbury matrix inversion theory across arbitrary rings, commutative rings, fields, star-ordered fields, and `RCLike` scalar fields (`ℝ` and `ℂ`), extending `Mathlib.LinearAlgebra.Matrix.Invertible`, `Mathlib.LinearAlgebra.Matrix.NonsingularInverse`, and `TauCeti.LinearAlgebra.Matrix.SchurComplement`.

**Main declarations**

- **Ring-general identities (`[Ring R]`)**: one-sided Woodbury and dual-capacitance inverse identities (`Matrix.add_mul_mul_mul_woodbury_eq_one`, `Matrix.woodbury_mul_add_mul_mul_eq_one`, `Matrix.capacitance_mul_woodburyDual_eq_one`, `Matrix.woodburyDual_mul_capacitance_eq_one`), push-through identities, bundled `Matrix.woodburyUnit`, inverse uniqueness, and `Matrix.isUnit_add_mul_mul_iff_of_mul_eq_one`.
- **Commutative-ring `Matrix.inv` & determinant API (`[CommRing R]`)**: generalized matrix determinant lemma (`Matrix.det_add_mul_mul_eq_mul_det`), `Matrix.isUnit_add_mul_mul_iff`, `Matrix.woodbury_inv_eq_sub_of_isUnit` (complementing Mathlib's `Matrix.add_mul_mul_inv_eq_sub`), dual capacitance inverses, and Searle push-through (`Matrix.one_add_mul_inv_mul_eq`).
- **Scaled, cleared-denominator & rank-one API (`[CommRing R]` / `[Field K]`)**: scaled updates `A₁ + c • (A₂ * A₄)`, cleared-denominator Tikhonov updates `A₁ + (μ / d) • (A₂ * A₄)` (valid for all `μ` including `0`), and Sherman–Morrison rank-one formulas over commutative rings and fields.
- **Hermitian positive-definite Woodbury & capacitance theory**: hypothesis-free `PosDef` Woodbury and rank-one inversion over star-ordered fields, plus `[RCLike 𝕜]` (`ℝ` and `ℂ`) capacitance positivity (`Matrix.PosSemidef.posDef_smul_one_add_smul_mul_conjTranspose`) and scaled Tikhonov inversion (`Matrix.PosDef.woodbury_inv_add_div_smul_conjTranspose_mul_self`).
- **Hua's matrix inversion identity**: commutative-ring invertibility equivalence and Hua formulas (`Matrix.isUnit_inv_sub_inv_iff`, `Matrix.hua_inv_eq`, `Matrix.hua_inv_eq'`) together with positive-definite difference preservation (`Matrix.PosDef.inv_sub_inv_posDef`, `Matrix.PosDef.sub_posDef_iff_inv_sub_inv_posDef`, `Matrix.PosDef.hua_inv_eq`, `Matrix.PosDef.hua_inv_eq'`).
- **Witnesses**: concrete `2 × 2` real and complex Hermitian `PosDef` Woodbury and Hua witnesses, plus `Fin 1` sharpness counterexamples refuting the literal `+` sign, singular capacitance, and singular difference omissions.

**Literature-linked results**

- *theorem, exact match* — Explicit two-sided unit inverse for A + U C V from invertible A, C, and capacitance matrix C⁻¹ + V A⁻¹ U over general rings. (1 declaration; Hager 1989; Henderson & Searle 1981; Horn & Johnson 2013)
- *theorem, exact match* — Sylvester/matrix determinant lemma, general Woodbury inversion formula, Hua's identity, Sherman-Morrison rank-one formula, positive-definite capacitance preservation, and Loewner order reversal of inversion. (11 declarations; Hager 1989; Henderson & Searle 1981; Zhang 2005; Horn & Johnson 2013)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Zhang 2005](https://doi.org/10.1007/b105056), *The Schur Complement and Its Applications*; [Hager 1989](https://doi.org/10.1137/1031049), *Updating the Inverse of a Matrix*; [Henderson & Searle 1981](https://doi.org/10.1137/1023004), *On Deriving the Inverse of a Sum of Matrices*


### Woodbury Matrix Inversion Identity and Positive-Definite Tikhonov Minimization

`PaperLib.LinearAlgebra.Matrix.WoodburyIdentity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/WoodburyIdentity.lean) · 15 public theorems · 2 definitions · 469 lines

Flags: 2 formalization caveats

General Woodbury matrix inversion over commutative rings and fields, together with symmetric positive-definite Tikhonov / Gauss–Newton capacitance positivity, Tikhonov Woodbury inversion, exact quadratic completion of squares, and closed-form global minimizer uniqueness over `ℝ`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Matrix.generalizedTikhonovObjective`: regularized generalized least-squares (Tikhonov / Gauss–Newton) quadratic objective functional over `ℝ`.
- `Matrix.tikhonovMinimizer`: closed-form global minimizer of `Matrix.generalizedTikhonovObjective` via the dual capacitance inverse.

**Main results**

- `Matrix.woodbury_inv`, `Matrix.isUnit_woodbury`, `Matrix.woodbury_inv_eq`: general Woodbury matrix inversion identity `(A + U * C * V)⁻¹ = A⁻¹ - A⁻¹ * U * (C⁻¹ + V * A⁻¹ * U)⁻¹ * V * A⁻¹` together with invertibility of `A + U * C * V` from invertibility of `A`, `C`, and `C⁻¹ + V * A⁻¹ * U`.
- `Matrix.posDef_inv_add_smul_transpose_mul`: positive definiteness of the Tikhonov normal-equation operator `K⁻¹ + lam⁻¹ • (Fᵀ * F)` when `K.PosDef` and `0 < lam`.
- `Matrix.posDef_mul_posDef_mul_transpose_add_smul`: positive definiteness of the dual capacitance operator `F * K * Fᵀ + lam • 1` when `K.PosDef` and `0 < lam`.
- `Matrix.tikhonov_woodbury_inv`: symmetric positive-definite Tikhonov / Gauss–Newton Woodbury identity `(K⁻¹ + lam⁻¹ • (Fᵀ * F))⁻¹ = K - K * Fᵀ * (F * K * Fᵀ + lam • 1)⁻¹ * F * K`.
- `Matrix.tikhonov_minimizer_eq`, `Matrix.tikhonov_minimizer_le`, `Matrix.tikhonov_minimizer_lt`, `Matrix.tikhonov_minimizer_unique`: exact quadratic completion of squares around `Matrix.tikhonovMinimizer` and strict global minimizer uniqueness.
- `Matrix.exists_tikhonov_woodbury_witness`: concrete `2 × 2` real positive-definite witness evaluating the Tikhonov Woodbury inverse, closed-form minimizer, and global minimum value.

**Literature-linked results**

- *theorem, exact match* — Generalized Tikhonov / MAP quadratic objective and dual Woodbury/Kalman closed-form minimizer. (2 declarations; Golub & Van Loan 2013; Hager 1989)
- *theorem, exact match* — Woodbury inversion formula, Tikhonov primal-dual equivalence, completion of squares, and uniqueness of the global minimizer. (6 declarations; Hager 1989; Henderson & Searle 1981; Golub & Van Loan 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hager 1989](https://doi.org/10.1137/1031049), *Updating the Inverse of a Matrix*; [Henderson & Searle 1981](https://doi.org/10.1137/1023004), *On Deriving the Inverse of a Sum of Matrices*


### Woodbury Updates for Moore–Penrose Pseudoinverses

`PaperLib.LinearAlgebra.Matrix.WoodburyPinv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/WoodburyPinv.lean) · 79 public theorems · 4 definitions · 1,362 lines

Flags: 1 formalization caveat

This module develops the Sherman–Morrison–Woodbury update theory for Moore–Penrose pseudoinverses of perturbed full-rank matrices `A + U * Vᴴ` (and real/trivial-star transpose variants `A + U * Vᵀ`) inside `namespace Matrix`:

1. **Partitioned Gram-update factors and capacitance corrections**: the `n × (r ⊕ r)` column-partitioned matrices `Matrix.woodburyPinvFactorX` (`[V | Aᴴ * U]`) and `Matrix.woodburyPinvFactorY` (`[(A + U * Vᴴ)ᴴ * U | V]`), together with the `n × n` column-space correction `Matrix.woodburyPinvCorrection` and the dual `m × m` row-space correction `Matrix.woodburyRowPinvCorrection`.
2. **Gram factorization, Sylvester determinant, block Schur complement, and capacitance invertibility**: the asymmetric rank-`2r` Gram update `(A + U * Vᴴ)ᴴ * (A + U * Vᴴ) = Aᴴ * A + X * Yᴴ`, the Sylvester determinant identity and bidirectional capacitance invertibility equivalence, the Woodbury inverse formula for `((A + U * Vᴴ)ᴴ * (A + U * Vᴴ))⁻¹`, the block negative Schur complement identities for `fromBlocks (-1) Yᴴ X (Aᴴ * A)`, and the full-column-rank equivalence `IsUnit (1 + Yᴴ * (Aᴴ * A)⁻¹ * X) ↔ (A + U * Vᴴ).rank = Fintype.card n`.
3. **Full-rank Woodbury pseudoinverse updates, `2r` rank bound, and Gram/thin-QR identities**: factored and expanded Woodbury pseudoinverse formulas for tall full-column-rank matrices `Matrix.pinv_add_mul_conjTranspose_eq_mul` and `Matrix.pinv_add_mul_conjTranspose`, the perturbation range inclusion `Matrix.range_pinv_add_mul_conjTranspose_sub_le`, the rank bound `((A + U * Vᴴ).pinv - A.pinv).rank ≤ 2 * Fintype.card r`, the dual fat-matrix full-row-rank theorem `Matrix.pinv_add_mul_conjTranspose_of_row_rank_eq_card`, nonsingular Gram-inverse identities `(Aᴴ * A)⁻¹ = A.pinv * Aᴴ.pinv` and `(A * Aᴴ)⁻¹ = Aᴴ.pinv * A.pinv`, and algebraic thin-QR identities when `A = Q * R₀` with `Qᴴ * Q = 1` and `IsUnit R₀`.
4. **Non-vacuity and sharpness witnesses**: a `3 × 2` real witness verifying exact rank preservation, exact pseudoinverse update, and sharp attainment of the `2r` rank bound (`rank = 2 = 2 * 1`); a genuinely complex `3 × 2` witness over `ℂ`; a dual `2 × 3` fat-matrix real witness; and a rank-deficient `3 × 2` sharpness counterexample demonstrating necessity of `(A + U * Vᵀ).rank = Fintype.card n` and singularity of the capacitance matrix.

**Main declarations**

- `Matrix.woodburyPinvFactorX`, `Matrix.woodburyPinvFactorY`, `Matrix.woodburyPinvCorrection`, `Matrix.woodburyRowPinvCorrection`.
- `Matrix.conjTranspose_add_mul_conjTranspose_mul_self`, `Matrix.transpose_add_mul_transpose_mul_self`, `Matrix.det_conjTranspose_add_mul_conjTranspose`, `Matrix.isUnit_woodburyPinv_capacitance_iff`, `Matrix.inv_conjTranspose_add_mul_conjTranspose_of_isUnit`, `Matrix.blockShear_neg_mul_fromBlocks_woodburyPinv`, `Matrix.blockShear_pos_mul_fromBlocks_woodburyPinv`, `Matrix.det_fromBlocks_woodburyPinv`, `Matrix.isUnit_fromBlocks_woodburyPinv_iff`, `Matrix.isUnit_woodburyPinv_capacitance_iff_rank_eq_card`, `Matrix.det_woodburyPinv_capacitance_ne_zero`, `Matrix.inv_conjTranspose_add_mul_conjTranspose`.
- `Matrix.pinv_add_mul_conjTranspose_eq_mul`, `Matrix.pinv_add_mul_conjTranspose`, `Matrix.pinv_add_mul_transpose_eq_mul`, `Matrix.pinv_add_mul_transpose`, `Matrix.range_pinv_add_mul_conjTranspose_sub_le`, `Matrix.rank_pinv_add_mul_conjTranspose_sub_le`, `Matrix.rank_pinv_add_mul_transpose_sub_le`, `Matrix.pinv_add_mul_conjTranspose_eq_mul_of_row_rank_eq_card`, `Matrix.pinv_add_mul_conjTranspose_of_row_rank_eq_card`, `Matrix.pinv_add_mul_transpose_of_row_rank_eq_card`, `Matrix.inv_conjTranspose_mul_self_of_rank_eq_card`, `Matrix.inv_self_mul_conjTranspose_of_rank_eq_card`, `Matrix.conjTranspose_mul_self_of_conjTranspose_mul_eq_one`, `Matrix.inv_conjTranspose_mul_self_of_conjTranspose_mul_eq_one_of_isUnit`, `Matrix.pinv_of_conjTranspose_mul_eq_one_of_isUnit`.
- `Matrix.woodbury_pinv_fin_three_two_real_witness`, `Matrix.woodbury_pinv_fin_three_two_complex_witness`, `Matrix.woodbury_pinv_fin_two_three_real_witness`, `Matrix.woodbury_pinv_rank_deficient_sharpness_witness`.

**Literature-linked results**

- *theorem, exact match* — Partitioned n × 2r Gram-update factors [V | Aᴴ U] and [Aᴴ U + V (Uᴴ U) | V] and column/row Woodbury pseudoinverse correction terms. (4 declarations; Meyer 1973; Ben-Israel & Greville 2003; Hager 1989)
- *theorem, exact match* — Full-rank equivalence with capacitance invertibility, exact Woodbury Moore-Penrose update (A + U Vᴴ)⁺ for full-column-rank and full-row-rank matrices, and rank bound on the pseudoinverse perturbation. (7 declarations; Meyer 1973; Ben-Israel & Greville 2003; Hager 1989)

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Meyer 1973](https://doi.org/10.1137/0124033), *Generalized Inversion of Modified Matrices*; [Hager 1989](https://doi.org/10.1137/1031049), *Updating the Inverse of a Matrix*


### Zelisko Groups, Stable-Range-1.5 Decompositions, and Bordered Completions

`PaperLib.LinearAlgebra.Matrix.ZeliskoGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/ZeliskoGroup.lean) · 18 public theorems · 5 definitions · 1,018 lines

For a square matrix $\Phi \in M_n(R)$ over an associative unital ring $R$, the **Zelisko group** (`Matrix.zeliskoGroup Φ : Subgroup (GL n R)`) is \[ \mathbf{G}_\Phi = \{ H \in \mathrm{GL}_n(R) \mid \exists S \in \mathrm{GL}_n(R),\; H \Phi = \Phi S \}. \] Over a commutative domain of stable range $1.5$, lifting the Vaserstein–Wheland factorization along nonzero principal quotients yields Shchedryk's three-factor decomposition $\mathrm{GL}_n(R) = \mathbf{G}_\Phi\,\mathrm{U}_n^{\mathrm{lw}}(R)\,\mathrm{U}_n^{\mathrm{up}}(R)$ for regular Smith-ordered diagonal matrices $\Phi$, and stable range $1.5$ is likewise characterized by $n \ge 3$ bordered unitriangular completions of unimodular rows. All results in this module are proved under standard Lean axioms.

**Main declarations**

- `Matrix.zeliskoGroup`, `Matrix.mem_zeliskoGroup_iff`, `Matrix.zeliskoGroup_mul_right_gl`, `Matrix.zeliskoGroup_mul_diagGL`, `Matrix.zeliskoGroup_coe_gl_eq_top`, `Matrix.zeliskoGroup_eq_top_of_isUnit`, `Matrix.mem_zeliskoGroup_diagonal_iff`, `Matrix.mem_zeliskoGroup_diagonal_chain_iff`, `Matrix.dvd_apply_of_mem_zeliskoGroup_diagonal_chain`, `Matrix.leftTransformSet`, `Matrix.mem_leftTransformSet_iff`, `Matrix.leftTransformSet_eq_rightCoset_image`, `Matrix.exists_gl_mul_eq_iff_exists_mem_zeliskoGroup`, `Matrix.rightRel_zeliskoGroup_iff_exists_gl_mul_eq`.
- `Matrix.exists_zeliskoGroup_mul_lowerUnitriangular_mul_upperUnitriangular_of_chain`, `Matrix.hasStableRangeOneHalf_of_gl_fin_two_zeliskoGroup_decomp`, `Matrix.hasStableRangeOneHalf_tfae_zeliskoGroup_decomp`.
- `Matrix.borderedUnitriangularMatrix`, `Matrix.det_borderedUnitriangularMatrix`, `Matrix.exists_gl_borderedUnitriangularMatrix_of_hasStableRangeOneHalf`, `Matrix.hasStableRangeOneHalf_iff_exists_gl_borderedUnitriangularMatrix`.

**Literature-linked results**

- *theorem, exact match* — Zelisko stabilizer subgroup G_Φ ≤ GL_n(R), left-equivalence transform set, and bordered unitriangular completion matrix. (3 declarations; Bovdi & Shchedryk 2018; Vaserstein & Wheland 1990)
- *theorem, exact match* — Coset characterization of left transforms, divisibility criterion for diagonal divisor chains, and TFAE equivalence of stable range 1.5 with Zelisko-group triangular decomposition and bordered unitriangular completion. (5 declarations; Bovdi & Shchedryk 2018; Vaserstein & Wheland 1990)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Bovdi & Shchedryk 2018](https://doi.org/10.1016/j.laa.2018.06.012), *Commutative Bezout domains of stable range 1.5*; [Vaserstein & Wheland 1990](https://doi.org/10.1016/0024-3795(90)90270-m), *Commutators and companion matrices over rings of stable rank 1*


### Fillmore's Zero-Diagonal Orthogonal Similarity Theorem

`PaperLib.LinearAlgebra.Matrix.ZeroDiagonalSimilarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/ZeroDiagonalSimilarity.lean) · 16 public theorems · 2 definitions · 542 lines

This module develops trace and symmetry preservation under orthogonal matrix conjugation, the existence of isotropic unit vectors for real symmetric trace-zero matrices, orthonormal basis extension to orthogonal matrices, and Fillmore's theorem (1969): a real symmetric matrix (and more generally any real square matrix) is orthogonally similar to a matrix with zero diagonal if and only if its trace is zero.

**Main declarations**

- `Matrix.IsSymm.mul_mul_transpose`: symmetry preservation under matrix congruence.
- `Matrix.IsSymm.conj_orthogonalGroup`, `Matrix.IsSymm.transpose_conj_orthogonalGroup`: symmetry preservation under orthogonal conjugation.
- `Matrix.trace_conj_orthogonalGroup`, `Matrix.trace_transpose_mul_mul_orthogonalGroup`: trace invariance under orthogonal conjugation.
- `Matrix.transpose_mul_mul_apply_self`: quadratic-form formula `(Qᵀ * A * Q) i i = Q.col i ⬝ᵥ A *ᵥ Q.col i`.
- `Matrix.exists_unitVec_dotProduct_mulVec_eq_zero`: every real symmetric trace-zero matrix on a nonempty finite index type admits an isotropic unit vector.
- `Matrix.exists_orthogonalGroup_col_eq`, `Matrix.exists_orthogonalGroup_col_zero_eq`: extending a unit vector to a prescribed column (in particular column `0`) of an orthogonal matrix.
- `Matrix.IsSymm.exists_orthogonalGroup_conj_diag_eq_zero`: Fillmore's theorem on `Fin n` by induction on dimension.
- `Matrix.IsSymm.trace_eq_zero_iff_exists_orthogonalGroup_diag_eq_zero`: Fillmore's theorem for real symmetric matrices over arbitrary finite index types `[Fintype ι] [DecidableEq ι]`.
- `Matrix.trace_eq_zero_iff_exists_orthogonalGroup_diag_eq_zero`: extension to arbitrary real square matrices via symmetric/skew-symmetric decomposition.
- `Matrix.finTwoSwapOrthogonal_mem_orthogonalGroup`, `Matrix.finTwoSwapOrthogonal_conj_diagonal`, `Matrix.exists_isSymm_diag_ne_zero_orthogonalGroup_conj_diag_eq_zero`, `Matrix.exists_isSymm_trace_ne_zero_not_exists_orthogonalGroup_diag_eq_zero`: nontrivial positive and sharpness witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Existence of isotropic unit vectors for traceless real symmetric matrices, column completion to O(n), and Fillmore's orthogonal zero-diagonal similarity theorem. (5 declarations; Fillmore 1969; Horn & Johnson 2013)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Fillmore 1969](https://doi.org/10.1080/00029890.1969.12000162), *On Similarity and the Diagonal of a Matrix*


### Quadratic Inequalities for Zero-Row-Sum Matrices

`PaperLib.LinearAlgebra.Matrix.ZeroRowSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/ZeroRowSum.lean) · 22 public theorems · 0 definitions · 461 lines

Exact orthogonal sum-of-squares decompositions, sharp quadratic column-sum inequalities, equality characterizations, skew-symmetry corollaries, and concrete low-dimensional witnesses for square zero-diagonal zero-row-sum matrices (`A : Matrix ι ι K`, generalizing Dragnev–Musin, Lemma 5.1) and rectangular cross-matrix pairs with zero row sums (`F : Matrix ι κ K`, `G : Matrix κ ι K`, generalizing Dragnev–Musin, Lemma 5.2).

**Main declarations**

- `Matrix.eq_zero_of_diag_zero_of_rowSum_zero_of_card_le_two`, `Matrix.sum_sq_add_transpose_eq_two_mul_sum_colSum_sq_of_card_eq_three`: low-dimensional cases.
- `Matrix.sum_sq_add_transpose_eq_of_diag_zero_of_rowSum_zero`, `Matrix.two_div_card_sub_two_mul_sum_colSum_sq_le_sum_sq_add_transpose`, `Matrix.one_div_card_sub_two_mul_sum_colSum_sq_le_sum_lt_sq_add_transpose`, `Matrix.sum_sq_add_transpose_eq_iff_of_diag_zero_of_rowSum_zero`: sharp `card ι - 2` bounds.
- `Matrix.add_transpose_eq_zero_of_sum_sq_eq_of_colSum_zero`, `Matrix.sum_sq_add_transpose_eq_two_div_card_sub_one_iff`: skew-symmetry & `card ι - 1` rigidity.
- `Matrix.sum_sq_add_transpose_rect_eq_of_rowSum_zero`, `Matrix.inv_card_mul_sum_colSum_sq_add_le_sum_sq_add_transpose_rect`, `Matrix.sum_sq_add_transpose_rect_eq_iff_of_rowSum_zero`: rectangular cross-matrix bounds.

**Literature-linked results**

- *theorem, exact match* — Orthogonal sum-of-squares identities, sharp quadratic column-sum inequalities with factors 2/(n-2) and 2/(n-1) (square) and 1/n (rectangular), and exact equality characterizations. (7 declarations; Horn & Johnson 2013; Bhatia 1997)

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Chung 1996](https://doi.org/10.1090/cbms/092), *Spectral Graph Theory*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*


